<div align="center">

<img width="100%" alt="Paulo Henrique · Web scraping · Data · Python" src="https://capsule-render.vercel.app/api?type=waving&color=0:6D28D9,100:DB2777&height=200&section=header&text=Paulo%20Henrique&fontSize=52&fontColor=ffffff&fontAlignY=36&desc=Web%20scraping%20%C2%B7%20Data%20%C2%B7%20Python&descAlignY=58&descSize=18&animation=fadeIn" />

<img alt="Web scraping and data in Python · Scrapers that prove they got everything · Brazilian public data" src="https://readme-typing-svg.demolab.com?font=Press+Start+2P&size=14&duration=3000&pause=1000&color=A855F7&center=true&vCenter=true&width=640&lines=Web+scraping+and+data+in+Python;Scrapers+that+prove+they+got+everything;Brazilian+public+data;Redis+%C2%B7+Kubernetes+%C2%B7+Playwright+%C2%B7+dbt" />

<a href="https://www.linkedin.com/in/paulo-henrique-4a849139"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" /></a>&nbsp;<a href="mailto:pauloh.gomes@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-6D28D9?style=for-the-badge&logo=gmail&logoColor=white" /></a>

</div>

**English** · [Português](README.pt-BR.md)

## 👋 Hi, I'm Paulo

I work with **web scraping and data in Python**, mostly on Brazilian public data.
What interests me most is knowing when a scraper has failed: a site changes a CSS class, the
pagination or a message, and the code keeps running and just returns less data.
My projects try to prove that the collection worked, not just assume it.

## 🚀 Projects

| Project | What it is | Stack |
|---|---|---|
| [**scraping-fleet**](https://github.com/Pauloh7/scraping-fleet) | Distributed scraper that proves it got everything. Workers share a queue and one adaptive pace per domain, and scale from 0 to 8 on Kubernetes. On a real gazette, 567 articles from 193 entities matched the codes in that day's PDF editions. [Results](https://pauloh7.github.io/scraping-fleet/). | Python, Redis Streams, MySQL, SQLAlchemy, Kubernetes, KEDA, Prometheus, Grafana |
| [**price-witness**](https://github.com/Pauloh7/price-witness) | Reads the prices of 23 Brazilian stores every day and records one only when two parts of the page agree on it. A block is never taken for a sold-out product. [Live prices](https://pauloh7.github.io/price-witness/). | Python, httpx, parsel, SQLite, GitHub Actions |
| [**CrawlerJus**](https://github.com/Pauloh7/CrawlerJus) | API for court case lookups at a Brazilian state court (TJRS). Rebuilds the site's authentication (proof of work plus a secret derived in its JavaScript) with plain HTTP requests, no browser. | FastAPI, Redis, PostgreSQL, LangGraph, Ollama |
| [**pipeline-vagas**](https://github.com/Pauloh7/pipeline-vagas) | Collects job postings from three sources, joins those repeated across sources and reads the requirements with an LLM. In the 11,874 postings of December 16, 2026, Gmail is the 2nd most requested skill counting jobs and the 509th counting companies: 1,440 of its 1,450 jobs come from one company. [Results](https://pauloh7.github.io/pipeline-vagas/). | Scrapy, DuckDB, dbt, Dagster, Claude / Llama |
| [**brokenpage**](https://github.com/Pauloh7/brokenpage) | Tests a scraper by damaging a saved page in many small ways and reporting each one that gave wrong data and no error. Python library and pytest fixture: `pip install brokenpage` ([PyPI](https://pypi.org/project/brokenpage/)). | Python, lxml, pytest |
| [**fingerprint-lab**](https://github.com/Pauloh7/fingerprint-lab) | Measures what 25 scraping clients and browsers reveal (TLS/JA3/JA4, HTTP/2 and JavaScript) against Chrome and Firefox opened by hand, and which fixes work. All against `localhost`. | Python, Playwright, Selenium, curl_cffi, nodriver, Camoufox, Puppeteer |

**More projects**

- [**sentinela-editais**](https://github.com/Pauloh7/sentinela-editais): collects procurement notices from 37 Brazilian city halls every day and checks each run against the portal's own export and the national procurement portal. [Live panel](https://pauloh7.github.io/sentinela-editais/) (Python, httpx, pytest, GitHub Actions).
- [**sensor-readout**](https://github.com/Pauloh7/sensor-readout): reports which browser APIs a bot-detection script reads and what changed between versions, even when the code is obfuscated (TypeScript, Playwright).
- [**extract-verdict**](https://github.com/Pauloh7/extract-verdict): small Ruby library that turns search-like pages into JSON and says whether the list can be trusted (Ruby, Nokogiri).
- [**JurisRAG**](https://github.com/Pauloh7/ai_legal_research): legal RAG with vector and lexical search over court decision summaries, with answers that cite their source. Runs locally. README in Portuguese (pgvector, Ollama, FastAPI).

## 🌱 Open source

- [Querido Diário](https://github.com/okfn-brasil/querido-diario) (Open Knowledge Brasil):
  scraper for the official gazettes of Parauapebas, Brazil ([PR #1616](https://github.com/okfn-brasil/querido-diario/pull/1616), open).

## 🛠️ Tools

<p align="center">
  <img alt="Python, FastAPI, Django, Docker, Kubernetes, Redis, MySQL, PostgreSQL, Selenium, Prometheus, Grafana, GitHub Actions, Git" src="https://skillicons.dev/icons?i=py,fastapi,django,docker,kubernetes,redis,mysql,postgres,selenium,prometheus,grafana,githubactions,git&perline=13" />
</p>

- **Scraping:** Scrapy · Playwright · Selenium · httpx · curl_cffi · BeautifulSoup · parsel
- **Data:** SQL Server · MySQL · PostgreSQL · SQLAlchemy · DuckDB · dbt · Dagster · Redis
- **AI:** RAG with pgvector · LangGraph · Ollama · Claude API
- **Engineering:** FastAPI · Docker · Kubernetes · Prometheus · Grafana · pytest · GitHub Actions

## 📊 GitHub

<p align="center">
  <img height="150" alt="GitHub stats" src="https://github-readme-stats.vercel.app/api?username=Pauloh7&show_icons=true&hide_rank=true&hide=stars,issues,contribs&theme=tokyonight&hide_border=true" />
  <img height="150" alt="Most used languages" src="https://github-readme-stats.vercel.app/api/top-langs/?username=Pauloh7&layout=compact&theme=tokyonight&hide_border=true" />
</p>

<p align="center">
  <img alt="Contribution streak" src="https://streak-stats.demolab.com?user=Pauloh7&theme=tokyonight&hide_border=true" />
</p>

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Pauloh7/Pauloh7/output-suikoden/dist/suikoden-run-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Pauloh7/Pauloh7/output-suikoden/dist/suikoden-run.svg" />
  <img alt="Riou, from Suikoden II, running across the contribution graph" src="https://raw.githubusercontent.com/Pauloh7/Pauloh7/output-suikoden/dist/suikoden-run.svg" />
</picture>
</p>

<img width="100%" alt="" src="https://capsule-render.vercel.app/api?type=waving&color=0:DB2777,100:6D28D9&height=110&section=footer" />
