#!/usr/bin/env python3
"""
Gera um SVG com o seu contribution graph do GitHub e o personagem
"Now Loading" do Suikoden II correndo por cima, "acendendo" os
quadrados conforme pisa neles.

Uso local (grid fake p/ preview):
    python generate.py

Uso real (puxa as contribuicoes do GitHub): defina GH_LOGIN e GITHUB_TOKEN.
No Actions o token padrao do workflow basta (ver suikoden.yml); local,
`GITHUB_TOKEN=$(gh auth token)` funciona.
"""
from __future__ import annotations

import base64
import json
import os
import pathlib
import random
import sys
import urllib.request

# --------- layout ---------
CELL = 11
GAP = 2
PITCH = CELL + GAP
ROWS = 7
COLS = 53
PAD_X = 12
PAD_TOP = 8   # suficiente para a cabeca do personagem nao ser cortada
GRID_W = COLS * PITCH - GAP
GRID_H = ROWS * PITCH - GAP
SVG_W = GRID_W + 2 * PAD_X
SVG_H = GRID_H + PAD_TOP + 12

# linha onde o personagem corre (0 = topo)
PATH_ROW = 3
RUN_DURATION = 7.0  # segundos para uma travessia completa

# --------- paleta (cores oficiais do GitHub) ---------
COLORS = {
    "light": ["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"],
    "dark":  ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"],
}
BG = {"light": "#ffffff", "dark": "#0d1117"}
FLASH = "#fff176"   # amarelo claro: contrasta com qualquer cor do grid
TITLE_COLOR = {"light": "#24292f", "dark": "#c9d1d9"}

LEVEL_MAP = {
    "NONE": 0,
    "FIRST_QUARTILE": 1,
    "SECOND_QUARTILE": 2,
    "THIRD_QUARTILE": 3,
    "FOURTH_QUARTILE": 4,
}

# --------- personagem (sprite ripado do Suikoden II em strip.png) ---------
# strip.png: 6 frames lado a lado do Riou correndo para a direita.
# Dimensoes sao lidas do proprio PNG, entao trocar o strip "soh funciona".
SPRITE_PATH = pathlib.Path(__file__).with_name("strip.png")
SPRITE_FRAMES = 6
# strip.png sai do build_sprite.py na resolucao nativa do jogo; exibido 1:1.
CHAR_SCALE = 1
FRAME_DUR = 0.09   # ~11 fps -> ciclo de ~0.54s


def _sprite_dims() -> tuple[int, int, bytes]:
    data = SPRITE_PATH.read_bytes()
    # Le largura/altura do IHDR do PNG (bytes 16..24)
    w = int.from_bytes(data[16:20], "big")
    h = int.from_bytes(data[20:24], "big")
    return w // SPRITE_FRAMES, h, data


SPRITE_FRAME_W, SPRITE_FRAME_H, _SPRITE_BYTES = _sprite_dims()
CHAR_W = SPRITE_FRAME_W * CHAR_SCALE
CHAR_H = SPRITE_FRAME_H * CHAR_SCALE

# posicao vertical: o personagem roda uma celula acima da path row
# para que os pes caiam DENTRO da path row
CHAR_Y = PAD_TOP + PATH_ROW * PITCH + CELL - CHAR_H + 2
START_X = -CHAR_W
END_X = SVG_W + 2
TRAVEL = END_X - START_X


def shadow() -> str:
    cx = CHAR_W // 2
    cy = CHAR_H - 4
    return (
        f'<ellipse cx="{cx}" cy="{cy}" rx="{CHAR_W//2 - 4}" ry="3" '
        f'fill="#ffffff" opacity="0.22"/>'
    )


def character() -> str:
    """
    O personagem e um <svg> aninhado de tamanho CHAR_W x CHAR_H. O strip
    inteiro (6 frames lado a lado) fica dentro dele, mas o aninhado
    recorta a sobra automaticamente. Para ciclar os frames, animamos o
    translate do <image>, nao o atributo x (mais confiavel entre renderers).
    """
    data = base64.b64encode(_SPRITE_BYTES).decode("ascii")
    strip_w = SPRITE_FRAME_W * SPRITE_FRAMES * CHAR_SCALE
    strip_h = SPRITE_FRAME_H * CHAR_SCALE
    # cada frame: -0, -CHAR_W, -2*CHAR_W, ...
    values = ";".join(f"{-i * CHAR_W},0" for i in range(SPRITE_FRAMES))
    key_times = ";".join(f"{i/SPRITE_FRAMES:.4f}" for i in range(SPRITE_FRAMES))
    cycle = FRAME_DUR * SPRITE_FRAMES

    nested = (
        f'<svg x="0" y="0" width="{CHAR_W}" height="{CHAR_H}" '
        f'viewBox="0 0 {CHAR_W} {CHAR_H}" overflow="hidden">'
        f'<g>'
        f'<animateTransform attributeName="transform" type="translate" '
        f'values="{values}" keyTimes="{key_times}" dur="{cycle:.3f}s" '
        f'calcMode="discrete" repeatCount="indefinite"/>'
        f'<image href="data:image/png;base64,{data}" '
        f'x="0" y="0" width="{strip_w}" height="{strip_h}" '
        f'preserveAspectRatio="none" '
        f'image-rendering="pixelated" '
        f'style="image-rendering:pixelated"/>'
        f'</g>'
        f'</svg>'
    )
    return (
        f'<g transform="translate({START_X},{CHAR_Y})">'
        f'<animateTransform attributeName="transform" type="translate" '
        f'values="{START_X},{CHAR_Y};{END_X},{CHAR_Y}" '
        f'dur="{RUN_DURATION}s" repeatCount="indefinite" calcMode="linear"/>'
        f"{shadow()}"
        f"{nested}"
        f"</g>"
    )


def grid_svg(grid: list[list[int]], theme: str) -> str:
    colors = COLORS[theme]
    parts = []
    for r in range(ROWS):
        for c in range(COLS):
            level = grid[r][c]
            base = colors[level]
            x = PAD_X + c * PITCH
            y = PAD_TOP + r * PITCH

            if r == PATH_ROW:
                # momento em que o centro do personagem cruza o centro da celula
                target_pos = x + CELL / 2 - CHAR_W / 2
                t_hit = (target_pos - START_X) / TRAVEL  # 0..1 do ciclo
                half_window = 0.012  # ~0.08s dentro de 7s
                t0 = max(0.0, t_hit - half_window)
                t1 = min(1.0, t_hit + half_window)
                values = f"{base};{base};{FLASH};{FLASH};{base};{base}"
                key_times = f"0;{t0:.5f};{t0 + 0.0001:.5f};{t1:.5f};{t1 + 0.0001:.5f};1"
                parts.append(
                    f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" '
                    f'rx="2" ry="2" fill="{base}">'
                    f'<animate attributeName="fill" values="{values}" '
                    f'keyTimes="{key_times}" dur="{RUN_DURATION}s" '
                    f'repeatCount="indefinite"/>'
                    f"</rect>"
                )
            else:
                parts.append(
                    f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" '
                    f'rx="2" ry="2" fill="{base}"/>'
                )
    return "".join(parts)


def build_svg(grid: list[list[int]], theme: str, login: str | None) -> str:
    _ = login  # placeholder caso queira voltar a mostrar um titulo
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 {SVG_W} {SVG_H}" width="{SVG_W}" height="{SVG_H}" '
        f'role="img" aria-label="Suikoden runner across GitHub contributions">'
        f'<rect width="100%" height="100%" fill="{BG[theme]}"/>'
        f"<g>{grid_svg(grid, theme)}</g>"
        f"{character()}"
        f"</svg>"
    )


def fake_grid() -> list[list[int]]:
    random.seed(0xC0FFEE)
    return [
        [random.choices([0, 1, 2, 3, 4], weights=[6, 3, 2, 2, 1])[0] for _ in range(COLS)]
        for _ in range(ROWS)
    ]


def fetch_grid(login: str, token: str) -> list[list[int]]:
    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar {
            weeks { contributionDays { contributionLevel weekday } }
          }
        }
      }
    }
    """
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": {"login": login}}).encode("utf-8"),
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "suikoden-runner",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.load(resp)
    if "errors" in payload:
        raise RuntimeError(payload["errors"])
    weeks = payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    recent = weeks[-COLS:]
    grid = [[0] * COLS for _ in range(ROWS)]
    for c, week in enumerate(recent):
        for day in week["contributionDays"]:
            r = int(day["weekday"])
            grid[r][c] = LEVEL_MAP.get(day["contributionLevel"], 0)
    return grid


def main() -> int:
    login = os.environ.get("GH_LOGIN")
    token = os.environ.get("GITHUB_TOKEN")
    outdir = os.environ.get("OUTDIR", "dist")
    os.makedirs(outdir, exist_ok=True)

    if login and token:
        grid = fetch_grid(login, token)
        print(f"grid de {login} carregado do GitHub", file=sys.stderr)
    else:
        grid = fake_grid()
        print("GH_LOGIN/GITHUB_TOKEN ausentes: usando grid fake.", file=sys.stderr)

    for theme in ("light", "dark"):
        svg = build_svg(grid, theme, login)
        suffix = "" if theme == "light" else "-dark"
        path = os.path.join(outdir, f"suikoden-run{suffix}.svg")
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg)
        print(f"wrote {path} ({len(svg)} bytes)")

    return 0


if __name__ == "__main__":
    sys.exit(main())
