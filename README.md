<picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" alt="Ozodjon Yuldashev, AI / Software Engineer" width="100%"></picture>

# Ozodjon Yuldashev

AI / Software Engineer from Samarkand, Uzbekistan. I build backend and AI services in TypeScript, JavaScript and Python and take each one from database schema to deployment and tests. My main focus is applied AI: LLM APIs, RAG, AI assistants, and agent-driven development where every result is verified by tests.

## Selected work

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/medqueue-dark.svg"><img src="assets/medqueue-light.svg" alt="Patients moving through an electronic queue" align="right" width="400"></picture>

### MedQueue UZ

Electronic queue SaaS for clinics · [live demo](https://medqueue-demo.vercel.app)<br>
TypeScript, Fastify 5, Socket.io, Prisma, PostgreSQL, Redis, Next.js 15
- 25-model database and a pure queue engine with 100% line coverage ([source](https://github.com/vesterium/medqueue-queue-engine))
- Public API and HMAC-signed webhooks, staff audit log, patient consent, personal data export and deletion
- AI booking assistant in Telegram with a fallback model
- Offline mode for clinic screens, backups with restore checks, SMS alerts, 292 smoke checks against the live API

<br clear="both">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tradeout-dark.svg"><img src="assets/tradeout-light.svg" alt="Market candles and volume" align="right" width="400"></picture>

### TradeOut

ML research on Binance futures<br>
Python, LightGBM, CatBoost, pandas, Parquet
- Full pipeline: order book and trade collection, features, labeling, Purged K-Fold, backtest with real fees and funding
- 9 preregistered experiments on data since 2020. Result: no edge on public data. Found and fixed a labeling artifact behind a false AUC of 0.74: with fixed fees, the label tracked volatility, not price direction
- Execution module with a risk guard and kill switch, 239 tests, testnet only

<br clear="both">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/soliq-dark.svg"><img src="assets/soliq-light.svg" alt="A page of the Tax Code becomes an answer" align="right" width="400"></picture>

### Soliq Yordamchi

RAG bot for the Tax Code of Uzbekistan (MVP)<br>
Python, aiogram, FastAPI, pgvector, Claude API, local multilingual-e5 embeddings

<br clear="both">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/modapos-dark.svg"><img src="assets/modapos-light.svg" alt="Cash register printing a receipt in a clothing store" align="right" width="400"></picture>

### MODA POS / CRM Macho

Point of sale, inventory and CRM for clothing stores<br>
Python, FastAPI, PostgreSQL, React, Docker

<br clear="both">

Most repositories are private because they are client or product code. I am happy to walk through any of them on a call.

## Stack

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg"><img src="assets/stack-light.svg" alt="Five layers: infrastructure, data, backend, AI and ML, frontend" width="100%"></picture>

| Area | Tools |
| --- | --- |
| Languages | TypeScript and JavaScript (primary), Python, SQL |
| Backend | FastAPI, Fastify, aiogram 3, grammY, Celery, Socket.io |
| AI and ML | Claude API, Gemini API, RAG with pgvector, LightGBM, CatBoost |
| Data | PostgreSQL, PostGIS, Prisma, Redis |
| Frontend | React, Next.js, Tailwind, Telegram Mini Apps |
| Infrastructure | Docker Compose, Linux, systemd, GitHub Actions, Vercel |
| Testing | pytest, vitest, Playwright, mypy strict |

## Background

- Founder and teacher at TheCooperate, an IT and AI training center in Samarkand (since 2026)
- Former instructor at IT Park: computer literacy, frontend, AI
- School 21: software engineering program (Python, SQL, Linux, DevOps)
- KIUT: Computer Science, 2nd year
- Languages: Uzbek, Russian, English (B2)

## Contact

[Telegram](https://t.me/the_cooperate) · [LinkedIn](https://www.linkedin.com/in/ozodjon-yuldashev-37baa4373/)
