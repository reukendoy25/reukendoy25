<!--
  Profile README for reukendoy25/reukendoy25. v5, 23 Dec 2026.
  Numbers come from the portfolio's checked content (src/data.ts) and from the public repos.
  Pictures: scripts/profile_cards.py draws the header, the result tiles and the stack chips;
  scripts/static_cards.py draws the journey map. Every picture has a light and a dark file, switched with <picture>.
-->

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/header-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/header-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img alt="Ritwik Chaturvedi. Ask me for the code or the strategy deck. I make both. Final year at IIT Kharagpur, B.Tech + M.Tech in Metallurgical and Materials Engineering, CGPA 8.31." src="assets/header-light.svg" width="100%">
</picture>

**[ritwik-chaturvedi.vercel.app](https://ritwik-chaturvedi.vercel.app)** &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/ritwik-chaturvedi-010606269/) &nbsp;·&nbsp; [LeetCode](https://leetcode.com/u/Ritwik2512/)<br>
<sub>Open to ML engineering and product roles.</sub>

<sub><a href="#01-now"><code>01 now</code></a>&nbsp; <a href="#02-work"><code>02 work</code></a>&nbsp; <a href="#03-projects"><code>03 projects</code></a>&nbsp; <a href="#04-code"><code>04 code</code></a>&nbsp; <a href="#05-stack"><code>05 stack</code></a>&nbsp; <a href="#06-journey"><code>06 journey</code></a>&nbsp; <a href="#07-elsewhere"><code>07 elsewhere</code></a></sub>

### `01` now

<img src="assets/draxel-orb.png" width="20" height="20" align="top" alt="Draxel logo">&nbsp; **Draxel**, a job-search tool for the Indian market. Private while I build it.

**M.Tech project:** a generative model that designs 3D-printable shape memory alloy lattices: gyroid, Schwarz P and diamond.

**Final year** of a five-year B.Tech (Hons.) + M.Tech in Metallurgical and Materials Engineering at IIT Kharagpur. CGPA 8.31, with micro-specialisations in AI and in entrepreneurship.

### `02` work

Most of my internships had two halves: what I built, and what I owned or decided. Each place below keeps both, with one result on top.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/work/price-dark.svg">
  <img alt="79.9% of listings priced, up from 3.8%. NoBroker, 2026." src="assets/work/price-light.svg" width="320">
</picture>

**NoBroker** · ML Engineer + Business Strategy Intern · Bengaluru, May–Jul 2026<br>
<code>build</code> A stacked model (CatBoost and KNN under Ridge) prices homes at 18.95% mean error across 30K+ sales, checked with grouped 5-fold validation. 30 features, including Uber H3 hexagons. A retrieval layer on ChromaDB explains each price; served with FastAPI and Docker. Cut a 16-second login to 2 seconds.<br>
<code>own</code> The valuation product: RICE roadmap, north-star metric, unit economics. Price error fell from 22.4% to 19%. Offered a pre-placement interview.<br>
<sub>[case study](https://ritwik-chaturvedi.vercel.app/#work/price) · [live demo](https://reukendoy-nobroker-valuation.hf.space/login) · code is private</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/work/voice-dark.svg">
  <img alt="GPU memory down 86%, from 28 GB to 4 GB. Groww, 2025." src="assets/work/voice-light.svg" width="320">
</picture>

**Groww** · AI Engineer + Product Management Intern · Bengaluru, May–Jul 2025<br>
<code>build</code> A Hindi and English support voice agent: Whisper speech-to-text, MiniLM intent routing in under 5 ms, FAISS retrieval feeding Mistral-7B in 4-bit NF4 on one T4 GPU, and VADER sentiment that hands upset callers to a person.<br>
<code>own</code> Go-to-market for 150+ mutual fund distributors managing Rs 100 Cr+, built on 21 years of NIFTY data. A letter of recommendation from the CEO.<br>
<sub>[code](https://github.com/reukendoy25/Groww-Voice-Agent) · [case study](https://ritwik-chaturvedi.vercel.app/#work/voice) · [go-to-market](https://ritwik-chaturvedi.vercel.app/#work/mfd)</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/work/ev-dark.svg">
  <img alt="6.43% mean error on held-out days. EY, 2025." src="assets/work/ev-light.svg" width="320">
</picture>

**EY** · Business Analyst Intern, Finance Transformation · Gurugram, hybrid, Jun–Sep 2025<br>
<code>build</code> Daily EV charging demand: 30-day lags and Fourier terms, SVR and XGBoost tuned on time-ordered splits and blended by Nelder-Mead. 6.43% mean error on held-out days.<br>
<code>own</code> An 18-month GenAI roadmap with 5 use cases for a carmaker's finance team, mapped across a 7-stage value chain.<br>
<sub>[code](https://github.com/reukendoy25/EY-EV_Demand-Forecasting) · [case study](https://ritwik-chaturvedi.vercel.app/#work/ev) · [roadmap](https://ritwik-chaturvedi.vercel.app/#work/auto)</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/work/fraud-dark.svg">
  <img alt="ROC-AUC 0.97 on 555K card transactions. State Bank of Mauritius, 2025." src="assets/work/fraud-light.svg" width="320">
</picture>

**State Bank of Mauritius** · Fraud detection project · from New Delhi, Dec 2024–Jan 2025<br>
<code>build</code> Card fraud on 555K+ transactions where 1 in 100 is fraud: undersampling plus SMOTE, 14 engineered features, XGBoost at ROC-AUC 0.97.<br>
<code>found</code> An Isolation Forest trained with no fraud labels gave higher precision (0.58 against 0.49), the better pick for a review queue.<br>
<sub>[case study](https://ritwik-chaturvedi.vercel.app/#work/fraud)</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/work/vision-dark.svg">
  <img alt="About 30 frames a second of stereo depth on a plain CPU. NCAIR, IIT Bombay, 2024." src="assets/work/vision-light.svg" width="320">
</picture>

**NCAIR, IIT Bombay** · Vision Systems Research Intern · Mumbai, May–Jul 2024<br>
<code>build</code> Stereo depth and YOLOv3 detection on a CPU with no GPU, plus face tracking and a sitting-pose check. Under Prof. Asim Tewari.<br>
<code>research</code> Mapped each detected face onto the disparity map to read its distance from two cameras.<br>
<sub>[code](https://github.com/reukendoy25/NCAIR) · [case study](https://ritwik-chaturvedi.vercel.app/#work/vision)</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/work/amex-dark.svg">
  <img alt="23% of a 500K-account card portfolio found misvalued. AmEx Campus Challenge, 2026." src="assets/work/amex-light.svg" width="320">
</picture>

**AmEx Campus Challenge** · an IIT Kharagpur competition · 2025 and 2026<br>
<code>strategy</code> 2026 Strategy Track: a model at 89.1% accuracy sorted a 500K-account card portfolio by real value. 23% was misvalued, and interest was about 80% of revenue.<br>
<code>build</code> 2025: ranked offers for 46,550 customers with a LightGBM classifier feeding an XGBoost ranker. MAP@7 0.5695.<br>
<sub>[strategy case](https://ritwik-chaturvedi.vercel.app/#work/amex-st) · [ranking case](https://ritwik-chaturvedi.vercel.app/#work/amex-ds)</sub>

### `03` projects

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/work/lattice-dark.svg">
  <img alt="2.53 times faster sampling than 50-step DDIM. M.Tech project, 2026." src="assets/work/lattice-light.svg" width="320">
</picture>

**Generating lattices with a model** · M.Tech project, IIT Kharagpur<br>
A 3D U-Net trained with flow matching on voxel lattices proposes new triply periodic minimal surfaces, the light and stiff lattices a 3D printer can make. 20 sampling steps.<br>
<sub>[case study, with shapes to try](https://ritwik-chaturvedi.vercel.app/#work/lattice)</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/work/nl2sql-dark.svg">
  <img alt="17 metrics every SQL plan is checked against. IIT Kharagpur, 2026." src="assets/work/nl2sql-light.svg" width="320">
</picture>

**Ask-in-English analytics** · Inter Hall Data Analytics, IIT Kharagpur<br>
Hall administrators ask in plain English and get checked SQL answers. An NL-to-SQL agent on FastAPI validates every plan against a registry of 17 metrics, so it cannot invent SQL. A 14,920-row PostgreSQL star schema; AWS EC2 behind Nginx, GitHub Actions CI/CD.<br>
<sub>[case study](https://ritwik-chaturvedi.vercel.app/#work/nl2sql)</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/work/udp-dark.svg">
  <img alt="Files arrive byte-exact through 30% packet loss. C++, 2025." src="assets/work/udp-light.svg" width="320">
</picture>

**Reliable delivery over UDP** · C++<br>
TCP-style in-order delivery rebuilt on raw UDP sockets: Go-Back-N with a sliding window, cumulative ACKs and a 14-byte header. A lossy-channel test checks every transfer with SHA-256 at 5 to 30% loss.<br>
<sub>[code](https://github.com/reukendoy25/SDE-Projects) · [case study](https://ritwik-chaturvedi.vercel.app/#work/udp)</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/work/scheduler-dark.svg">
  <img alt="1.2 ticks mean response time with MLFQ. C++, 2025." src="assets/work/scheduler-light.svg" width="320">
</picture>

**CPU scheduler simulator** · C++<br>
FCFS, SJF, STCF, Priority, Round Robin and a multi-level feedback queue, raced on the same jobs. STCF gives the best turnaround (12.2 ticks), MLFQ the best response (1.2 ticks).<br>
<sub>[code](https://github.com/reukendoy25/SDE-Projects) · [case study](https://ritwik-chaturvedi.vercel.app/#work/scheduler)</sub>

More, with the details behind each number, on **[ritwik-chaturvedi.vercel.app](https://ritwik-chaturvedi.vercel.app)**.

### `04` code

- [**Groww-Voice-Agent**](https://github.com/reukendoy25/Groww-Voice-Agent) <sub>Python</sub><br>Hindi and English support calls: Whisper in, MiniLM intent routing, FAISS and 4-bit Mistral-7B answers, XTTS out, behind a FastAPI WebSocket server.
- [**EY-EV_Demand-Forecasting**](https://github.com/reukendoy25/EY-EV_Demand-Forecasting) <sub>Python</sub><br>Daily EV charging demand from public EIA price data: lag and Fourier features, SVR and XGBoost, a Streamlit dashboard.
- [**SDE-Projects**](https://github.com/reukendoy25/SDE-Projects) <sub>C++</sub><br>Go-Back-N file transfer over UDP, and a simulator for six CPU schedulers.
- [**NCAIR**](https://github.com/reukendoy25/NCAIR) <sub>Python</sub><br>Real-time vision on a CPU: face tracking, a sitting-pose check, object speed, YOLO.
- [**SBM-FX-ENGINE**](https://github.com/reukendoy25/SBM-FX-ENGINE) <sub>Python</sub><br>FX anomalies and next-day rates: Isolation Forest, an LSTM, FinBERT, behind a Flask API.

### `05` stack

**Languages**<br>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/python-dark.svg"><img src="assets/chips/python-light.svg" height="24" alt="Python"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/sql-dark.svg"><img src="assets/chips/sql-light.svg" height="24" alt="SQL"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/cpp-dark.svg"><img src="assets/chips/cpp-light.svg" height="24" alt="C++"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/c-dark.svg"><img src="assets/chips/c-light.svg" height="24" alt="C"></picture>

**Modelling**<br>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/scikit-learn-dark.svg"><img src="assets/chips/scikit-learn-light.svg" height="24" alt="scikit-learn"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/xgboost-dark.svg"><img src="assets/chips/xgboost-light.svg" height="24" alt="XGBoost"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/lightgbm-dark.svg"><img src="assets/chips/lightgbm-light.svg" height="24" alt="LightGBM"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/catboost-dark.svg"><img src="assets/chips/catboost-light.svg" height="24" alt="CatBoost"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/pytorch-dark.svg"><img src="assets/chips/pytorch-light.svg" height="24" alt="PyTorch"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/tensorflow-dark.svg"><img src="assets/chips/tensorflow-light.svg" height="24" alt="TensorFlow"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/keras-dark.svg"><img src="assets/chips/keras-light.svg" height="24" alt="Keras"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/hugging-face-dark.svg"><img src="assets/chips/hugging-face-light.svg" height="24" alt="Hugging Face"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/pandas-dark.svg"><img src="assets/chips/pandas-light.svg" height="24" alt="pandas"></picture>

**LLM systems**<br>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/langchain-dark.svg"><img src="assets/chips/langchain-light.svg" height="24" alt="LangChain"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/langgraph-dark.svg"><img src="assets/chips/langgraph-light.svg" height="24" alt="LangGraph"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/faiss-dark.svg"><img src="assets/chips/faiss-light.svg" height="24" alt="FAISS"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/chromadb-dark.svg"><img src="assets/chips/chromadb-light.svg" height="24" alt="ChromaDB"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/mcp-dark.svg"><img src="assets/chips/mcp-light.svg" height="24" alt="MCP"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/rag-dark.svg"><img src="assets/chips/rag-light.svg" height="24" alt="RAG"></picture>

**Shipping**<br>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/fastapi-dark.svg"><img src="assets/chips/fastapi-light.svg" height="24" alt="FastAPI"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/docker-dark.svg"><img src="assets/chips/docker-light.svg" height="24" alt="Docker"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/github-actions-dark.svg"><img src="assets/chips/github-actions-light.svg" height="24" alt="GitHub Actions"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/aws-s3-and-ec2-dark.svg"><img src="assets/chips/aws-s3-and-ec2-light.svg" height="24" alt="AWS S3 and EC2"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/cloudflare-dark.svg"><img src="assets/chips/cloudflare-light.svg" height="24" alt="Cloudflare"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/mlflow-dark.svg"><img src="assets/chips/mlflow-light.svg" height="24" alt="MLflow"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/dvc-dark.svg"><img src="assets/chips/dvc-light.svg" height="24" alt="DVC"></picture> &nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/git-dark.svg"><img src="assets/chips/git-light.svg" height="24" alt="Git"></picture>

**Product**<br>
RICE &nbsp;&nbsp; MoSCoW &nbsp;&nbsp; unit economics &nbsp;&nbsp; north-star metrics &nbsp;&nbsp; Pyramid Principle &nbsp;&nbsp; market sizing

### `06` journey

Born in Kolkata, school in Delhi, IIT Kharagpur from 2022; internships in Mumbai, New Delhi, Bengaluru and Gurugram.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/journey-dark.svg">
  <img alt="My route so far, on a latitude and longitude grid: Kolkata until 2008; Delhi 2008 to 2022, JEE Advanced 2022; Kharagpur from November 2022, IIT Kharagpur; Mumbai May to July 2024, NCAIR at IIT Bombay; New Delhi December 2024 to January 2025, State Bank of Mauritius project; Bengaluru May to July 2025, Groww; Gurugram June to September 2025, EY; Bengaluru May to July 2026, NoBroker; Kharagpur now." src="assets/journey-light.svg" width="100%">
</picture>

### `07` elsewhere

**[ritwik-chaturvedi.vercel.app](https://ritwik-chaturvedi.vercel.app)** &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/ritwik-chaturvedi-010606269/) &nbsp;·&nbsp; [LeetCode](https://leetcode.com/u/Ritwik2512/) &nbsp;·&nbsp; [takeUforward](https://takeuforward.org/profile/Reukendoy25)

Also: Google Gemini Ambassador finalist (2026) · HSBC × HKU case challenge semi-finalist · Accenture Strategy Connect S4 semi-finalist · Overnite Coding Challenge finalist, Kshitij 2024 · McKinsey Forward (2025) · NISM-XV research analyst certification.

<details>
<summary><sub>about this page</sub></summary>
<br>

<sub>Plain Markdown and SVG: GitHub runs no scripts here. Each picture comes in a light and a dark file, switched with `<picture>`, and the header has a narrower version for phones. In the stack, each logo and its name are one small picture, so a line never breaks between them. The lattice behind the name is eight slices through a gyroid that fade into each other; it stands still for readers who ask their system for less motion. The code that draws the pictures is in [`scripts/`](scripts). Fonts: Martian Mono and Schibsted Grotesk (SIL Open Font License). Technology marks belong to their owners and are shown unchanged; the Git logo is by Jason Long, CC BY 3.0. Full list in [`assets/CREDITS.md`](assets/CREDITS.md).</sub>

</details>
