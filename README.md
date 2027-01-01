<img src="assets/name.svg" width="100%" alt="Ozodjon">

**Ozodjon Yuldashev**, AI / Software Engineer from Samarkand, Uzbekistan. I build backend and AI services in TypeScript, JavaScript and Python and take each one from database schema to deployment and tests. My main focus is applied AI: LLM APIs, RAG, AI assistants, and agent-driven development where every result is verified by tests.

## Selected work

<img src="assets/tracx2.webp" width="100%" alt="TraCX2 on staged footage: a person puts an item into a bag and the system raises an alert, then a customer looks at goods and there is no alert">

**TraCX2** · research prototype that spots shoplifting on store cameras and sends the guard a clip<br>
Python, PyTorch, YOLOv8 pose, TensorRT, OpenCV, Prometheus, Grafana, Docker
- An alert normally needs two signals: a video model sees the hiding gesture, and the skeleton shows the palm in a pocket or bag. A very confident gesture can also raise it alone
- The video shows the system's own output on staged footage it was not trained on. Faces are blurred
- On the staged lab dataset it catches 85 of 92 thefts with 14 false alarms. On footage from other places it catches only 27 of 117, with 1 false alarm. Closing that gap needs real store data, and that is the current work
- 1229 automated checks

<sub>Footage: <a href="https://data.mendeley.com/datasets/r3yjf35hzr/1">Shoplifting Dataset (2022)</a>, M. A. Ansari and D. K. Singh, MNNIT Allahabad, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, cropped, recolored, faces blurred, overlay added</sub>

<a href="https://medqueue-demo.vercel.app"><img src="assets/medqueue.webp" width="100%" alt="MedQueue on three screens at once: the doctor calls the next patient, the waiting room screen changes, then the doctor gets free early and the patient's phone offers to come in now"></a>

**MedQueue UZ** · electronic queue SaaS for clinics · [live demo](https://medqueue-demo.vercel.app)<br>
TypeScript, Fastify 5, Socket.io, Prisma, PostgreSQL, Redis, Next.js 15. All people in the recording are fictional
- One click by the doctor updates the waiting room screen and the patient's phone. If a visit ends early, the free slot is offered to the next patient
- 25-model database and a pure queue engine with 100% line coverage ([source](https://github.com/vesterium/medqueue-queue-engine))
- Public API and HMAC-signed webhooks, staff audit log, patient consent, personal data export and deletion
- AI booking assistant in Telegram with a fallback model
- Offline mode for clinic screens, backups with restore checks, SMS alerts, 292 smoke checks against the live API

<p><a href="https://myfituz.expo.app"><img src="assets/myfit.webp" width="32%" alt="Screen recording of MyFit: a calorie plan is ready, then a dish is added to lunch and the daily total changes"></a> <a href="https://drive-pass-seven.vercel.app"><img src="assets/drivepass.webp" width="32%" alt="Screen recording of DrivePass+ with demo data: subscription, map of car washes, a selected car wash"></a> <a href="https://veripath-three.vercel.app"><img src="assets/veripath.webp" width="32%" alt="Screen recording of VeriPath: a student skills passport and a list of open practices"></a></p>

**MyFit** · calorie and workout tracker for iOS, Android and web · [open](https://myfituz.expo.app)<br>
TypeScript, React Native, Expo, NativeWind, Zustand, Supabase
- Food log by search, barcode, photo or plain text, with Uzbek dishes in the base
- Three languages, 750+ automated tests

**DrivePass+** · car wash subscription: app, API and two Telegram bots · [open](https://drive-pass-seven.vercel.app)<br>
TypeScript, React, Capacitor, Python, FastAPI, aiogram, PostgreSQL. The recording uses demo data

**VeriPath** · paid student practice with verified skills · [demo](https://veripath-three.vercel.app)<br>
TypeScript, Next.js, Prisma, PostgreSQL. All people and companies in the demo are fictional

<a href="https://thecooperate.uz/en"><img src="assets/thecooperate.webp" width="100%" alt="Screen recording of the TheCooperate site: the main page, learning directions and the digital certificate"></a>

**TheCooperate** · site, student journal and personal area of my own IT training center · [thecooperate.uz](https://thecooperate.uz/en)<br>
TypeScript, Next.js 16, Prisma 7, PostgreSQL
- Certificates are signed with Ed25519 and checked by QR code, so changing a name or a date breaks the signature
- Three languages, online lessons, grades, homework and applications in one admin panel

### More systems

**StroyControl** · money control for private construction, run from Telegram<br>
Python, aiogram, PostgreSQL with triggers and row-level security. The foreman reports expenses with photos, the client approves large ones. 220+ tests

**Opos** · loss prevention at the checkout: matches video with receipts<br>
Python, FastAPI, ONNX Runtime, RF-DETR, ffmpeg. Working MVP on a simulated checkout, not yet tested in a real store. 240+ tests

**WorkPulse AI** · shows from camera video who is at their workplace<br>
Python, FastAPI, YOLO pose, WebSocket, Next.js 15, Redis

**TradeOut** · ML research on Binance futures<br>
Python, LightGBM, CatBoost, pandas, Parquet
- Full pipeline: order book and trade collection, features, labeling, Purged K-Fold, backtest with real fees and funding
- 9 preregistered experiments on data since 2020. Result: no edge on public data. Found and fixed a labeling artifact behind a false AUC of 0.74: with fixed fees, the label tracked volatility, not price direction
- Execution module with a risk guard and kill switch, 239 tests, testnet only

**MARAKA OS** · backend and CRM for memorial ceremonies<br>
TypeScript, Fastify 5, PostgreSQL 16, Redis 7. Modular monolith with a transactional outbox. 160 tests

<a href="https://meridian-seat3d-eta.vercel.app"><img src="assets/meridian.webp" width="100%" alt="Screen recording of Meridian: picking the two best seats in a 3D cinema hall, then looking at the screen from row F, seat 8"></a>

**Meridian** · pick a cinema seat in 3D and see the screen from it before you pay · [try it](https://meridian-seat3d-eta.vercel.app)<br>
TypeScript, React, React Three Fiber, Vite. Demo: payments are emulated

**Soliq Yordamchi** · RAG bot for the Tax Code of Uzbekistan (MVP)<br>
Python, aiogram, FastAPI, pgvector, Claude API, local multilingual-e5 embeddings

**MODA POS / CRM Macho** · point of sale, inventory and CRM for clothing stores<br>
Python, FastAPI, PostgreSQL, React, Docker

Most repositories are private because they are client or product code. I am happy to walk through any of them on a call.

## Stack

| Area | Tools |
| --- | --- |
| Languages | TypeScript and JavaScript (primary), Python, SQL |
| Backend | FastAPI, Fastify, aiogram 3, grammY, Celery, Socket.io |
| AI and ML | Claude API, Gemini API, RAG with pgvector, PyTorch, YOLO, ONNX, LightGBM, CatBoost |
| Data | PostgreSQL, PostGIS, Prisma, Redis |
| Frontend and mobile | React, Next.js, React Native, Expo, Tailwind, Telegram Mini Apps |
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
