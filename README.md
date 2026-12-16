<!--
  Profile README for the repo reukendoy25/reukendoy25. v3, 16 Dec 2026.
  Every number comes from the merged CV. The pictures in assets/ come in a light and a dark version;
  GitHub shows the one that matches the reader's theme. Animated ones stand still for readers who
  asked their system for reduced motion. stats-*, languages-* and contrib-* are redrawn daily by
  .github/workflows/cards.yml; the rest by scripts/static_cards.py.
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img alt="Ritwik Chaturvedi. Metallurgy at IIT Kharagpur; I build machine learning systems end to end, and the product thinking around them. A Python prompt types what I am building, my M.Tech project and the roles I am open to, beside slices through a gyroid lattice." src="assets/hero-light.svg" width="100%">
</picture>

<p>
<a href="#01-now"><code>01 now</code></a>&nbsp;
<a href="#02-journey"><code>02 journey</code></a>&nbsp;
<a href="#03-work"><code>03 work</code></a>&nbsp;
<a href="#04-results"><code>04 results</code></a>&nbsp;
<a href="#05-code"><code>05 code</code></a>&nbsp;
<a href="#06-stack"><code>06 stack</code></a>&nbsp;
<a href="#07-activity"><code>07 activity</code></a>&nbsp;
<a href="#08-contact"><code>08 contact</code></a>
</p>

### `01` now

Final year of a five-year B.Tech (Hons.) + M.Tech in Metallurgical and Materials Engineering at IIT Kharagpur, CGPA 8.26, with micro-specialisations in AI and in entrepreneurship. Most of my internships had two halves: build the model, then work out what the business should do with it. This page keeps them side by side as **1 engineering** and **2 product**.

Building **Draxel**, a job-search tool for the Indian market (private while I build it). M.Tech: a generative model that designs printable shape memory alloy lattices.

### `02` journey

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/journey-dark.svg">
  <img alt="My route so far, on a latitude and longitude grid: Kolkata until 2008; Delhi 2008 to 2022, JEE Advanced 2022; Kharagpur from November 2022, IIT Kharagpur; Mumbai May to July 2024, NCAIR at IIT Bombay; New Delhi December 2024 to January 2025, State Bank of Mauritius project; Bengaluru May to July 2025, Groww; Gurugram June to September 2025, EY; Bengaluru May to July 2026, NoBroker; Kharagpur now." src="assets/journey-light.svg" width="100%">
</picture>

### `03` work

<table>
<tr>
<td width="31%" valign="top"><b>NoBroker</b><br><sub>Bengaluru &middot; May&ndash;Jul 2026<br>ML Engineer + Business Strategy Intern</sub></td>
<td valign="top">
<code>1 engineering</code> A stacking ensemble (CatBoost, KNN, Ridge) that prices homes: 18.95% MAPE on 30K+ transactions, 30 features including Uber H3 grids. Listings with a price went from 3.8% to 79.9%; error from 22.4% to 19%. A RAG assistant on ChromaDB, Groq and Sentence-Transformers; shipped with FastAPI, Docker and GitHub Actions.<br>
<code>2 strategy</code> A RICE-scored roadmap, a north-star metric and the unit economics behind it. Offered a pre-placement interview.
</td>
</tr>
<tr>
<td valign="top"><b>EY</b><br><sub>Gurugram, hybrid &middot; Jun&ndash;Sep 2025<br>Business Analyst Intern, Finance Transformation</sub></td>
<td valign="top">
<code>1 engineering</code> EV charging demand forecasting with an SVR + XGBoost blend: 6.43% MAPE.<br>
<code>2 strategy</code> An 18-month GenAI roadmap with 5 use cases for finance transformation.
</td>
</tr>
<tr>
<td valign="top"><b>Groww</b><br><sub>Bengaluru, onsite &middot; May&ndash;Jul 2025<br>AI Engineer + Product Management Intern</sub></td>
<td valign="top">
<code>1 engineering</code> A 6-node LangGraph voice and support agent: cross-lingual routing under 5 ms, FAISS retrieval, and Mistral-7B in 4-bit NF4 that cut GPU memory 86%, from 28 GB to 4 GB, on one T4.<br>
<code>2 product</code> Go-to-market for 150+ mutual fund distributors (Rs 100 Cr+ AUM). A letter of recommendation from the CEO.
</td>
</tr>
<tr>
<td valign="top"><b>State Bank of Mauritius</b><br><sub>project, from New Delhi &middot; Dec 2024&ndash;Jan 2025</sub></td>
<td valign="top">
<code>1 engineering</code> Card fraud detection on 555K transactions where about 1% are fraud: XGBoost, ROC-AUC 0.97.
</td>
</tr>
<tr>
<td valign="top"><b>NCAIR, IIT Bombay</b><br><sub>Mumbai, in person &middot; May&ndash;Jul 2024<br>Vision Systems Research Intern</sub></td>
<td valign="top">
<code>1 engineering</code> Stereo depth and YOLOv3 object detection on a CPU only, at about 30 frames a second.
</td>
</tr>
<tr>
<td valign="top"><b>AmEx Campus Challenge</b><br><sub>an IIT Kharagpur competition &middot; 2025, 2026</sub></td>
<td valign="top">
<code>1 engineering</code> 2025: learning-to-rank for offers, MAP@7 0.5695.<br>
<code>2 strategy</code> 2026, Strategy Track: a profitability framework, 89.1% accuracy.
</td>
</tr>
</table>

### `04` results

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/results-dark.svg">
  <img alt="Results: NoBroker listings priced 3.8% to 79.9%; NoBroker price error 22.4% to 19%; Groww GPU memory 28 GB to 4 GB; Groww routing under 5 ms; SBM card fraud ROC-AUC 0.97; EY EV demand forecast 6.43% MAPE; AmEx offer ranking MAP@7 0.5695; AmEx strategy track 89.1% accuracy." src="assets/results-light.svg" width="100%">
</picture>

### `05` code

<pre>
<a href="https://github.com/reukendoy25/Groww-Voice-Agent">Groww-Voice-Agent/</a>         python   voice in, voice out: Whisper, MiniLM, FAISS, 4-bit Mistral-7B
<a href="https://github.com/reukendoy25/EY-EV_Demand-Forecasting">EY-EV_Demand-Forecasting/</a>  python   daily EV charging demand: lag + Fourier features, SVR, XGBoost
<a href="https://github.com/reukendoy25/SBM-FX-ENGINE">SBM-FX-ENGINE/</a>             python   FX anomalies and next-day rates: Isolation Forest, LSTM, Flask
<a href="https://github.com/reukendoy25/NCAIR">NCAIR/</a>                     python   real-time vision on a CPU: face tracking, pose, YOLO
<a href="https://github.com/reukendoy25/SDE-Projects">SDE-Projects/</a>              c++      Go-Back-N file transfer over UDP; six CPU schedulers
draxel/                    private  job-search tool for the Indian market, in progress
</pre>

### `06` stack

```python
stack = {
    "languages":  ["Python", "SQL", "C++"],
    "modelling":  ["PyTorch", "TensorFlow", "scikit-learn", "XGBoost", "LightGBM", "CatBoost", "Hugging Face"],
    "llm":        ["LangGraph", "LangChain", "FAISS", "ChromaDB"],
    "shipping":   ["FastAPI", "Docker", "GitHub Actions", "AWS", "MLflow", "DVC"],
}
```

### `07` activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/contrib-dark.svg">
  <img alt="My GitHub contribution calendar for the past year, redrawn daily by a GitHub Action, with a line that sweeps across the weeks." src="assets/contrib-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img alt="GitHub stats for reukendoy25, redrawn daily from the GitHub API" src="assets/stats-light.svg" width="49%">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/languages-dark.svg">
  <img alt="Share of code by language in the public repos of reukendoy25" src="assets/languages-light.svg" width="49%">
</picture>

### `08` contact

[ritwikchaturvedi1@gmail.com](mailto:ritwikchaturvedi1@gmail.com) &nbsp;&middot;&nbsp; [linkedin](https://www.linkedin.com/in/ritwik-chaturvedi-010606269/)

Open to ML engineering and product roles.

<details>
<summary><code>&gt;&gt;&gt; help(this_page)</code></summary>
<br>

Nothing here runs JavaScript: GitHub strips it. The moving parts are CSS keyframes inside plain SVG files, each drawn in a light and a dark version and switched with `<picture>`. Every animation stops for readers who ask their system for reduced motion. The lattice is a gyroid, cut at eight depths; the map is a latitude and longitude grid with each city placed to scale. A GitHub Action redraws the activity cards every morning from GitHub's own API, using only the repo's built-in token. The code that draws all of it is in [`scripts/`](scripts).

</details>
