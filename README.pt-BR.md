<div align="center">

<img width="100%" alt="Paulo Henrique · Web scraping · Dados · Python" src="https://capsule-render.vercel.app/api?type=waving&color=0:6D28D9,100:DB2777&height=200&section=header&text=Paulo%20Henrique&fontSize=52&fontColor=ffffff&fontAlignY=36&desc=Web%20scraping%20%C2%B7%20Dados%20%C2%B7%20Python&descAlignY=58&descSize=18&animation=fadeIn" />

<img alt="Web scraping e dados em Python · Coleta que prova que deu certo · Dados públicos brasileiros" src="https://readme-typing-svg.demolab.com?font=Press+Start+2P&size=14&duration=3000&pause=1000&color=A855F7&center=true&vCenter=true&width=560&lines=Web+scraping+e+dados+em+Python;Coleta+que+prova+que+deu+certo;Dados+p%C3%BAblicos+brasileiros;Scrapy+%C2%B7+Playwright+%C2%B7+dbt+%C2%B7+DuckDB" />

<a href="https://www.linkedin.com/in/paulo-henrique-4a849139"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" /></a>&nbsp;<a href="mailto:pauloh.gomes@gmail.com"><img alt="E-mail" src="https://img.shields.io/badge/E--mail-6D28D9?style=for-the-badge&logo=gmail&logoColor=white" /></a>

</div>

[English](README.md) · **Português**

## 👋 Olá, sou o Paulo

Trabalho com **web scraping e dados em Python**, com foco em dados públicos brasileiros.
O que mais me interessa é saber quando a coleta falhou: um site muda uma classe CSS,
a paginação ou uma mensagem, o código continua rodando e só passa a devolver menos dados.
Meus projetos tentam provar que a coleta deu certo, não só supor.

## 🚀 Projetos

| Projeto | O que é | Stack |
|---|---|---|
| [**scraping-fleet**](https://github.com/Pauloh7/scraping-fleet) | Coleta distribuída que prova que trouxe tudo. Os workers dividem uma fila e um ritmo por domínio que se ajusta sozinho, e escalam de 0 a 8 no Kubernetes. Num diário oficial real, 567 matérias de 193 entidades bateram com os códigos dos PDFs do dia. [Resultados](https://pauloh7.github.io/scraping-fleet/pt.html). | Python, Redis Streams, MySQL, SQLAlchemy, Kubernetes, KEDA, Prometheus, Grafana |
| [**price-witness**](https://github.com/Pauloh7/price-witness) | Lê todo dia os preços de 23 lojas brasileiras e só registra um preço quando duas partes da página concordam. Um bloqueio nunca é confundido com produto esgotado. [Preços no ar](https://pauloh7.github.io/price-witness/) (em inglês). | Python, httpx, parsel, SQLite, GitHub Actions |
| [**CrawlerJus**](https://github.com/Pauloh7/CrawlerJus) | API de consulta processual do TJRS. Refaz a autenticação do site (prova de trabalho e um segredo calculado no JavaScript dele) só com requisições HTTP, sem navegador. | FastAPI, Redis, PostgreSQL, LangGraph, Ollama |
| [**pipeline-vagas**](https://github.com/Pauloh7/pipeline-vagas) | Coleta vagas de três fontes, junta as repetidas entre fontes e lê os requisitos com um LLM. Nos 11.874 anúncios de 16/12/2026, Gmail é a 2ª habilidade mais pedida contando vagas e a 509ª contando empresas: 1.440 das 1.450 vagas que o pedem são de uma só empresa. [Resultados](https://pauloh7.github.io/pipeline-vagas/pt.html). | Scrapy, DuckDB, dbt, Dagster, Claude / Llama |
| [**brokenpage**](https://github.com/Pauloh7/brokenpage) | Testa um scraper estragando uma página salva de várias pequenas formas e mostra cada uma que gerou dado errado e nenhum erro. Biblioteca Python e fixture do pytest: `pip install brokenpage` ([PyPI](https://pypi.org/project/brokenpage/)). | Python, lxml, pytest |
| [**fingerprint-lab**](https://github.com/Pauloh7/fingerprint-lab) | Mede o que 25 clientes de scraping e navegadores revelam (TLS/JA3/JA4, HTTP/2 e JavaScript), comparando com o Chrome e o Firefox abertos à mão, e quais correções funcionam. Tudo contra `localhost`. | Python, Playwright, Selenium, curl_cffi, nodriver, Camoufox, Puppeteer |

**Mais projetos**

- [**sentinela-editais**](https://github.com/Pauloh7/sentinela-editais): coleta todo dia editais de licitação de 37 prefeituras e confere cada execução com a exportação do próprio portal e com o PNCP. [Painel no ar](https://pauloh7.github.io/sentinela-editais/) (Python, httpx, pytest, GitHub Actions).
- [**sensor-readout**](https://github.com/Pauloh7/sensor-readout): mostra quais APIs do navegador um script de detecção de bots lê e o que mudou entre versões, mesmo com o código ofuscado (TypeScript, Playwright).
- [**extract-verdict**](https://github.com/Pauloh7/extract-verdict): biblioteca pequena em Ruby que transforma páginas de busca em JSON e diz se a lista é confiável (Ruby, Nokogiri).
- [**JurisRAG**](https://github.com/Pauloh7/ai_legal_research): RAG jurídico com busca vetorial e lexical sobre ementas e respostas que citam a fonte usada. Roda local (pgvector, Ollama, FastAPI).

## 🌱 Open source

- [Querido Diário](https://github.com/okfn-brasil/querido-diario) (Open Knowledge Brasil):
  raspador de diários oficiais de Parauapebas/PA ([PR #1616](https://github.com/okfn-brasil/querido-diario/pull/1616), aberto).

## 🛠️ Ferramentas

<p align="center">
  <img alt="Python, FastAPI, Django, Docker, Kubernetes, Redis, MySQL, PostgreSQL, Selenium, Prometheus, Grafana, GitHub Actions, Git" src="https://skillicons.dev/icons?i=py,fastapi,django,docker,kubernetes,redis,mysql,postgres,selenium,prometheus,grafana,githubactions,git&perline=13" />
</p>

- **Coleta:** Scrapy · Playwright · Selenium · httpx · curl_cffi · BeautifulSoup · parsel
- **Dados:** SQL Server · MySQL · PostgreSQL · SQLAlchemy · DuckDB · dbt · Dagster · Redis
- **IA:** RAG com pgvector · LangGraph · Ollama · API do Claude
- **Engenharia:** FastAPI · Docker · Kubernetes · Prometheus · Grafana · pytest · GitHub Actions

## 📊 GitHub

<p align="center">
  <img height="150" alt="Estatísticas do GitHub" src="https://github-readme-stats.vercel.app/api?username=Pauloh7&show_icons=true&hide_rank=true&hide=stars,issues,contribs&theme=tokyonight&hide_border=true" />
  <img height="150" alt="Linguagens mais usadas" src="https://github-readme-stats.vercel.app/api/top-langs/?username=Pauloh7&layout=compact&theme=tokyonight&hide_border=true" />
</p>

<p align="center">
  <img alt="Sequência de contribuições" src="https://streak-stats.demolab.com?user=Pauloh7&theme=tokyonight&hide_border=true" />
</p>

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Pauloh7/Pauloh7/output-suikoden/dist/suikoden-run-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Pauloh7/Pauloh7/output-suikoden/dist/suikoden-run.svg" />
  <img alt="Riou, de Suikoden II, correndo pelo gráfico de contribuições" src="https://raw.githubusercontent.com/Pauloh7/Pauloh7/output-suikoden/dist/suikoden-run.svg" />
</picture>
</p>

<img width="100%" alt="" src="https://capsule-render.vercel.app/api?type=waving&color=0:DB2777,100:6D28D9&height=110&section=footer" />
