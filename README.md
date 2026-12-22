<!--
  BEFORE PUBLISHING: two placeholders still need Ritwik's usernames.
    LEETCODE_USER  -> his LeetCode username (section 07; find and replace every one)
    TUF_USER       -> his takeUforward (Striver) username (section 07; find and replace every one)
  Replace both, then delete this note.

  Profile README for the repo reukendoy25/reukendoy25. v4, 22 Dec 2026.
  Every number comes from the merged CV and the portfolio's data file. The pictures in assets/ come in
  a light and a dark version; GitHub shows the one that matches the reader's theme. Animated ones stand
  still for readers who asked their system for reduced motion. stats-*, languages-* and contrib-* are
  redrawn daily by .github/workflows/cards.yml; the rest by scripts/static_cards.py.
  Three pieces are drawn by outside services, not by this repo: the streak card (streak-stats.demolab.com),
  the LeetCode card (leetcard.jacoblin.cool) and the Buy Me a Coffee button (cdn.buymeacoffee.com).
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img alt="Ritwik Chaturvedi. Metallurgy at IIT Kharagpur; I build machine learning systems end to end, and the product thinking around them. A Python prompt types what I am building, my M.Tech project and the roles I am open to, beside slices through a gyroid lattice." src="assets/hero-light.svg" width="100%">
</picture>

<p>
<a href="https://ritwik-chaturvedi.vercel.app"><b>ritwik-chaturvedi.vercel.app</b></a>
&nbsp;&middot;&nbsp;
<a href="https://www.linkedin.com/in/ritwik-chaturvedi-010606269/">LinkedIn</a>
&nbsp;&middot;&nbsp;
<a href="mailto:ritwikchaturvedi1@gmail.com">ritwikchaturvedi1@gmail.com</a>
&nbsp;&middot;&nbsp;
open to ML engineering and product roles
</p>

<p>
<a href="#01-now"><code>01 now</code></a>&nbsp;
<a href="#02-work"><code>02 work</code></a>&nbsp;
<a href="#03-results"><code>03 results</code></a>&nbsp;
<a href="#04-code"><code>04 code</code></a>&nbsp;
<a href="#05-journey"><code>05 journey</code></a>&nbsp;
<a href="#06-stack"><code>06 stack</code></a>&nbsp;
<a href="#07-practice"><code>07 practice</code></a>&nbsp;
<a href="#08-activity"><code>08 activity</code></a>&nbsp;
<a href="#09-contact"><code>09 contact</code></a>
</p>

### `01` now

I build machine learning systems end to end, from the model to the API it ships behind, and then work out what the business should do with them.

- **Building Draxel**, a job-search tool for the Indian market. Private while I build it.
- **M.Tech project:** a generative model that designs 3D-printable shape memory alloy lattices (gyroid, Schwarz P and diamond).
- **Studying:** final year of a five-year B.Tech (Hons.) + M.Tech in Metallurgical and Materials Engineering at IIT Kharagpur. CGPA 8.31, micro-specialisations in AI and in entrepreneurship.

### `02` work

Most of my internships had two halves, so each row has two lines: <code>1 engineering</code> for what I built, <code>2 product</code> or <code>2 strategy</code> for what I owned or decided.

<table>
<tr>
<td width="31%" valign="top"><b>NoBroker</b><br><sub>Bengaluru &middot; May&ndash;Jul 2026<br>ML Engineer + Business Strategy Intern</sub></td>
<td valign="top">
<code>1 engineering</code> A stacking ensemble (CatBoost and KNN under Ridge) that prices homes: 18.95% MAPE on 30K+ sales, 30 features including Uber H3 grids, grouped 5-fold validation. A RAG layer on ChromaDB, Groq and Sentence-Transformers explains each price; served with FastAPI, Docker and GitHub Actions. Cut a 16-second login to 2 seconds.<br>
<code>2 product</code> Owned the valuation product: RICE roadmap, north-star metric, unit economics. Priced listings went from 3.8% to 79.9%; error from 22.4% to 19%. Offered a pre-placement interview. <a href="https://reukendoy-nobroker-valuation.hf.space/login">Demo</a>
</td>
</tr>
<tr>
<td valign="top"><b>EY</b><br><sub>Gurugram, hybrid &middot; Jun&ndash;Sep 2025<br>Business Analyst Intern, Finance Transformation</sub></td>
<td valign="top">
<code>1 engineering</code> EV charging demand forecasting with an SVR + XGBoost blend: 6.43% MAPE on held-out days.<br>
<code>2 strategy</code> An 18-month GenAI roadmap with 5 use cases for a carmaker's finance team.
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
<code>1 engineering</code> Card fraud detection on 555K transactions where about 1% are fraud: XGBoost, ROC-AUC 0.97. An Isolation Forest trained with no fraud labels gave the best precision for a review queue.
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
<code>2 strategy</code> 2026, Strategy Track: a profitability framework at 89.1% accuracy, which found 23% of a 500K-account card portfolio misvalued.
</td>
</tr>
</table>

### `03` results

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/results-dark.svg">
  <img alt="Results: NoBroker listings priced 3.8% to 79.9%; NoBroker price error 22.4% to 19%; Groww GPU memory 28 GB to 4 GB; Groww routing under 5 ms; SBM card fraud ROC-AUC 0.97; EY EV demand forecast 6.43% MAPE; AmEx offer ranking MAP@7 0.5695; AmEx strategy track 89.1% accuracy." src="assets/results-light.svg" width="100%">
</picture>

### `04` code

<pre>
<a href="https://github.com/reukendoy25/Groww-Voice-Agent">Groww-Voice-Agent/</a>         python   voice in, voice out: Whisper, MiniLM, FAISS, 4-bit Mistral-7B
<a href="https://github.com/reukendoy25/EY-EV_Demand-Forecasting">EY-EV_Demand-Forecasting/</a>  python   daily EV charging demand: lag + Fourier features, SVR, XGBoost
<a href="https://github.com/reukendoy25/SBM-FX-ENGINE">SBM-FX-ENGINE/</a>             python   FX anomalies and next-day rates: Isolation Forest, LSTM, Flask
<a href="https://github.com/reukendoy25/NCAIR">NCAIR/</a>                     python   real-time vision on a CPU: face tracking, pose, YOLO
<a href="https://github.com/reukendoy25/SDE-Projects">SDE-Projects/</a>              c++      Go-Back-N file transfer over UDP; six CPU schedulers
draxel/                    private  job-search tool for the Indian market, in progress
</pre>

More projects, with the details behind each number, on [ritwik-chaturvedi.vercel.app](https://ritwik-chaturvedi.vercel.app).

### `05` journey

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/journey-dark.svg">
  <img alt="My route so far, on a latitude and longitude grid: Kolkata until 2008; Delhi 2008 to 2022, JEE Advanced 2022; Kharagpur from November 2022, IIT Kharagpur; Mumbai May to July 2024, NCAIR at IIT Bombay; New Delhi December 2024 to January 2025, State Bank of Mauritius project; Bengaluru May to July 2025, Groww; Gurugram June to September 2025, EY; Bengaluru May to July 2026, NoBroker; Kharagpur now." src="assets/journey-light.svg" width="100%">
</picture>

### `06` stack

```python
stack = {
    "languages":  ["Python", "SQL", "C++", "C"],
    "modelling":  ["PyTorch", "TensorFlow", "scikit-learn", "XGBoost", "LightGBM", "CatBoost", "Hugging Face"],
    "llm":        ["LangGraph", "LangChain", "FAISS", "ChromaDB", "RAG", "MCP"],
    "shipping":   ["FastAPI", "Docker", "GitHub Actions", "AWS", "MLflow", "DVC"],
    "product":    ["RICE", "unit economics", "north-star metrics"],
}
```

### `07` practice

<table>
<tr>
<td width="56%" valign="top">
<a href="https://leetcode.com/u/LEETCODE_USER/">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://leetcard.jacoblin.cool/LEETCODE_USER?theme=dark&font=Schibsted%20Grotesk&ext=heatmap">
  <img alt="LeetCode card for LEETCODE_USER: problems solved by difficulty, and a heatmap of daily submissions over the past year" src="https://leetcard.jacoblin.cool/LEETCODE_USER?theme=light&font=Schibsted%20Grotesk&ext=heatmap" width="100%">
</picture>
</a>
</td>
<td valign="top">
<b>Data structures and algorithms</b><br>
<sub>LeetCode for daily practice, and Striver's A2Z DSA sheet on takeUforward for the syllabus.</sub>
<br><br>
<a href="https://leetcode.com/u/LEETCODE_USER/"><code>leetcode</code></a>&nbsp;
<a href="https://takeuforward.org/profile/TUF_USER"><code>takeuforward</code></a>
</td>
</tr>
</table>

### `08` activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/contrib-dark.svg">
  <img alt="My GitHub contribution calendar for the past year, redrawn daily by a GitHub Action, with a line that sweeps across the weeks." src="assets/contrib-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=reukendoy25&card_width=880&border_radius=6&background=0C0E10&border=23272B&stroke=23272B&ring=E8EAEC&fire=E8EAEC&currStreakNum=E8EAEC&sideNums=E8EAEC&currStreakLabel=E8EAEC&sideLabels=8B939B&dates=8B939B">
  <img alt="GitHub contribution streak for reukendoy25: total contributions, current streak and longest streak" src="https://streak-stats.demolab.com/?user=reukendoy25&card_width=880&border_radius=6&background=FFFFFF&border=DFE2E5&stroke=DFE2E5&ring=0C0E10&fire=0C0E10&currStreakNum=0C0E10&sideNums=0C0E10&currStreakLabel=0C0E10&sideLabels=5B636B&dates=5B636B" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img alt="GitHub stats for reukendoy25, redrawn daily from the GitHub API" src="assets/stats-light.svg" width="49%">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/languages-dark.svg">
  <img alt="Share of code by language in the public repos of reukendoy25" src="assets/languages-light.svg" width="49%">
</picture>

### `09` contact

[ritwikchaturvedi1@gmail.com](mailto:ritwikchaturvedi1@gmail.com) &nbsp;&middot;&nbsp; [LinkedIn](https://www.linkedin.com/in/ritwik-chaturvedi-010606269/) &nbsp;&middot;&nbsp; [ritwik-chaturvedi.vercel.app](https://ritwik-chaturvedi.vercel.app)

Open to ML engineering and product roles. If something here helped you, a coffee keeps the side projects going.

<a href="https://buymeacoffee.com/reukendoy25"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me a Coffee" height="42"></a>

<details>
<summary><code>&gt;&gt;&gt; help(this_page)</code></summary>
<br>

Nothing here runs JavaScript: GitHub strips it. The moving parts are CSS keyframes inside plain SVG files, each drawn in a light and a dark version and switched with `<picture>`. Every animation stops for readers who ask their system for reduced motion. The lattice is a gyroid, cut at eight depths; the map is a latitude and longitude grid with each city placed to scale. A GitHub Action redraws the calendar, stats and languages cards every morning from GitHub's own API, using only the repo's built-in token; the code that draws them is in [`scripts/`](scripts). Three pieces come from outside services: the streak card ([github-readme-streak-stats](https://github.com/DenverCoder1/github-readme-streak-stats)), the LeetCode card ([LeetCode-Stats-Card](https://github.com/JacobLinCool/LeetCode-Stats-Card)) and the Buy Me a Coffee button.

</details>
