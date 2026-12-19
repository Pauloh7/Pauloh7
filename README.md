# Olá, sou o Paulo 👋

Trabalho com **web scraping e dados em Python**, com foco em dados públicos brasileiros.
O que mais me interessa é saber quando a coleta falhou: um site muda uma classe CSS,
a paginação ou uma mensagem, o código continua rodando e só passa a devolver menos dados.
Meus projetos tentam provar que a coleta deu certo, não só supor.

<!-- TODO (Paulo): uma linha sobre o trabalho atual, se quiser. Ex.: "Hoje trabalho com <área> na <empresa>." -->

## Projetos

| Projeto | O que é | Stack |
|---|---|---|
| [**sentinela-editais**](https://github.com/Pauloh7/sentinela-editais) | Coleta editais de licitação de prefeituras (portal Instar) e só diz "deu certo" quando prova: confere a listagem HTML com o CSV exportado pelo próprio portal e com o PNCP. Cada cidade termina como `ok`, `vazio_confirmado`, `suspeito` ou `erro`. | Python, httpx, pytest |
| [**pipeline-vagas**](https://github.com/Pauloh7/pipeline-vagas) | Pipeline de vagas: coleta (Ashby, Lever, Himalayas), deduplicação entre fontes, extração de requisitos com LLM e warehouse com modelagem dimensional, orquestrado por agenda diária. | Scrapy, DuckDB, dbt, Dagster, Claude / Llama |
| [**fingerprint-lab**](https://github.com/Pauloh7/fingerprint-lab) | Mede o que 25 clientes de scraping revelam (TLS/JA3/JA4, HTTP/2 e JavaScript) comparando com o navegador aberto à mão. Tudo contra `localhost`. | Python, Playwright, Selenium, curl_cffi, nodriver, Camoufox |
| [**CrawlerJus**](https://github.com/Pauloh7/CrawlerJus) | API de consulta processual do TJRS, com cache, retry e um agente de IA que decide quando consultar um processo. | FastAPI, Redis, PostgreSQL, LangGraph, Ollama |
| [**JurisRAG**](https://github.com/Pauloh7/ai_legal_research) | RAG jurídico: busca vetorial + lexical sobre ementas e respostas que citam a fonte usada. Roda local. | pgvector, Ollama, FastAPI |

## Open source

- [Querido Diário](https://github.com/okfn-brasil/querido-diario) (Open Knowledge Brasil):
  raspador de diários oficiais de Parauapebas/PA ([PR #1616](https://github.com/okfn-brasil/querido-diario/pull/1616), aberto).

## Ferramentas

- **Coleta:** Scrapy · Playwright · Selenium · httpx · curl_cffi · BeautifulSoup
- **Dados:** SQL Server · PostgreSQL · DuckDB · dbt · Dagster · Redis
- **IA:** RAG com pgvector · LangGraph · Ollama · API do Claude
- **Engenharia:** FastAPI · Docker · pytest · GitHub Actions

<!-- TODO (Paulo): seção de contato, quando tiver os links
## Contato

[LinkedIn](https://www.linkedin.com/in/SEU-USUARIO) · e-mail: SEU-EMAIL
-->
