#!/usr/bin/env python3
"""
Gera strip.png (6 frames do Riou correndo para a direita) a partir do sheet
do spriters-resource. Uso:  python build_sprite.py <sheet.png|webp> [saida.png]

O sheet original tem 815x2942. Se vier reduzido (ex.: colado no chat), ele e
reampliado para 815x2942 antes de recortar.
"""
import sys
from collections import deque

from PIL import Image, ImageOps

ORIG_W, ORIG_H = 815, 2942
BAND = (0, 0, 220, 55)        # faixa do topo com a corrida para a esquerda
N_FRAMES = 6
KEY_DIST = 130                # distancia ao magenta abaixo disso = fundo
CLEAN_DIST = 230              # pixels assim longe do magenta definem a paleta
MIN_COMPONENT = 6             # componentes menores que isso sao lixo
PALETTE_COLORS = 14
MAGENTA = (255, 0, 255)


def magenta_dist(p):
    r, g, b = p[:3]
    return ((255 - r) ** 2 + g ** 2 + (255 - b) ** 2) ** 0.5


def key_out(img, exact):
    """exact=True: sheet original sem perda, so o magenta puro e fundo."""
    px = img.load()
    w, h = img.size
    for y in range(h):
        for x in range(w):
            p = px[x, y]
            if (p[:3] == MAGENTA) if exact else (magenta_dist(p) < KEY_DIST):
                px[x, y] = (0, 0, 0, 0)
    return img


def seg_dist2(p, c):
    """Distancia^2 de p ao segmento c->MAGENTA (mistura de c com o fundo)."""
    d = [MAGENTA[i] - c[i] for i in range(3)]
    v = [p[i] - c[i] for i in range(3)]
    dd = sum(x * x for x in d) or 1
    t = max(0.0, min(1.0, sum(v[i] * d[i] for i in range(3)) / dd))
    return sum((v[i] - t * d[i]) ** 2 for i in range(3))


def decontaminate(img):
    """Troca cada pixel pela cor da paleta que, misturada a magenta, o explica."""
    px = img.load()
    w, h = img.size
    clean = [px[x, y][:3] for y in range(h) for x in range(w)
             if px[x, y][3] and magenta_dist(px[x, y]) > CLEAN_DIST]
    sample = Image.new("RGB", (len(clean), 1))
    sample.putdata(clean)
    pal_img = sample.quantize(PALETTE_COLORS, method=Image.MEDIANCUT,
                              dither=Image.Dither.NONE)
    flat = pal_img.getpalette()[: PALETTE_COLORS * 3]
    palette = [tuple(flat[i:i + 3]) for i in range(0, len(flat), 3)]
    cache = {}
    for y in range(h):
        for x in range(w):
            p = px[x, y]
            if not p[3]:
                continue
            key = p[:3]
            if key not in cache:
                cache[key] = min(palette, key=lambda c: seg_dist2(key, c))
            px[x, y] = cache[key] + (255,)
    return img


def components(img):
    px = img.load()
    w, h = img.size
    seen = set()
    comps = []
    for sy in range(h):
        for sx in range(w):
            if (sx, sy) in seen or px[sx, sy][3] == 0:
                continue
            comp, q = [], deque([(sx, sy)])
            seen.add((sx, sy))
            while q:
                x, y = q.popleft()
                comp.append((x, y))
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1):
                        n = (x + dx, y + dy)
                        if (0 <= n[0] < w and 0 <= n[1] < h and n not in seen
                                and px[n][3]):
                            seen.add(n)
                            q.append(n)
            comps.append(comp)
    return comps


def frame_boxes(band):
    """Colunas vazias separam os frames; junta pedacos ate ter N_FRAMES."""
    px = band.load()
    w, h = band.size
    used = [any(px[x, y][3] for y in range(h)) for x in range(w)]
    runs, start = [], None
    for x, u in enumerate(used + [False]):
        if u and start is None:
            start = x
        elif not u and start is not None:
            runs.append([start, x])
            start = None
    runs = [r for r in runs if r[1] - r[0] >= 4]

    # frames encostados viram um grupo largo: corta na coluna com menos pixels
    def density(x):
        return sum(1 for y in range(h) if px[x, y][3])
    while len(runs) < N_FRAMES:
        widths = sorted(b - a for a, b in runs)
        median = widths[len(widths) // 2]
        i = max(range(len(runs)), key=lambda k: runs[k][1] - runs[k][0])
        a, b = runs[i]
        if b - a < 1.5 * median:
            break
        lo, hi = a + (b - a) // 3, b - (b - a) // 3
        cut = min(range(lo, hi), key=density)
        runs[i:i + 1] = [[a, cut], [cut, b]]
    if len(runs) < N_FRAMES:
        raise SystemExit(f"achei {len(runs)} frames, esperava {N_FRAMES}: {runs}")
    return runs[:N_FRAMES]


def main():
    src = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else "strip.png"
    sheet = Image.open(src).convert("RGBA")
    exact = sheet.size == (ORIG_W, ORIG_H)
    if not exact:
        sheet = sheet.resize((ORIG_W, ORIG_H), Image.LANCZOS)
    band = key_out(sheet.crop(BAND), exact)

    # tira lixo solto antes de separar os frames
    px = band.load()
    for comp in components(band):
        if len(comp) < MIN_COMPONENT:
            for p in comp:
                px[p] = (0, 0, 0, 0)

    runs = frame_boxes(band)
    frames = [band.crop((a, 0, b, band.height)) for a, b in runs]

    # paleta unica para todos os frames (cor consistente entre quadros)
    fw = max(f.width for f in frames)
    joined = Image.new("RGBA", (fw * N_FRAMES, band.height), (0, 0, 0, 0))
    for i, f in enumerate(frames):
        joined.paste(f, (i * fw + (fw - f.width) // 2, 0))
    if not exact:
        joined = decontaminate(joined)

    # corta a altura no que e usado por algum frame
    bbox = joined.getbbox()
    top, bottom = bbox[1] - 1, bbox[3] + 1
    joined = joined.crop((0, max(0, top), joined.width, min(joined.height, bottom)))

    # espelha cada frame (ele corre para a esquerda no sheet)
    strip = Image.new("RGBA", joined.size, (0, 0, 0, 0))
    for i in range(N_FRAMES):
        f = joined.crop((i * fw, 0, (i + 1) * fw, joined.height))
        strip.paste(ImageOps.mirror(f), (i * fw, 0))
    strip.save(out)
    print(f"{out}: {strip.size}, frame {fw}x{strip.height}, runs={runs}")


if __name__ == "__main__":
    main()
