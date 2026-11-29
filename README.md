<picture>
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/header-dark-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/header-light-still.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" alt="Ethan Yiu, University of Waterloo. Pulses travel along a schematic neural network." width="960">
</picture>

I'm Ethan, a Waterloo student. I build data tools and run experiments with learning systems. I like projects where I can trace a result back to the code or data that produced it.

[LinkedIn](https://www.linkedin.com/in/ethan-yiu-74668b315) · [Devpost](https://devpost.com/software/synapse-tcvspm) · [GitHub repositories](https://github.com/ethancyyiu?tab=repositories)

## Featured projects

### [Synapse](https://github.com/ethancyyiu/Synapse)

**HackPrinceton Fall ’26 top-three finalist.** We adapted Fly Hero to test whether two simulated fruit fly brains could exchange useful advice through neural spikes. After a rule change and 48 rounds of adaptation, the taught learner averaged **68 wins out of 72** with the teacher disconnected. Across 15 runs, it beat the strongest control in each run by **24.9 wins on average**. A digital channel carrying the same advice performed similarly.

[Protocol](https://github.com/ethancyyiu/Synapse/blob/main/docs/rule-switch-cohort-protocol.md) · [Saved results](https://github.com/ethancyyiu/Synapse/blob/main/data/rule_switch_cohort_summary.json) · [Demo](https://www.youtube.com/watch?v=DaJBrZxIHCU)

[<img src="assets/synapse-demo.webp" width="480" alt="Synapse demo preview showing the simulated brains side by side">](https://www.youtube.com/watch?v=DaJBrZxIHCU)

### [Market Pulse](https://github.com/ethancyyiu/Job_trend_analyzer)

I built a dashboard to see which skills show up in Canadian tech internships and co-ops. A Playwright pipeline collects postings **twice a day** and extracts skills and salary ranges into PostgreSQL. FastAPI serves the data to React. The overview showed **1,631 postings in its trailing 30-day window** when I captured it on November 29, 2026. The pipeline saves **seven-day Prophet forecast snapshots** for backtesting, and the resume matcher filters jobs by skills and preferences before model ranking.

[Live dashboard](https://marketpulsedata.vercel.app/) · [Pipeline schedule](https://github.com/ethancyyiu/Job_trend_analyzer/blob/main/.github/workflows/scraper.yml)

[<img src="assets/market-pulse.webp" width="560" alt="Market Pulse overview showing posting trends and in-demand skills">](https://marketpulsedata.vercel.app/)

### [Clash Royale Agent](https://github.com/ethancyyiu/Clash-Royale-Agent)

I'm building a vision pipeline that turns match footage into usable game state. I wrote tooling to review annotations, split data by whole match, and evaluate a YOLO11n troop detector. The **v2 checkpoint scored 0.632 mAP50** on its validation split. Enemy troop recall was **57.1%** on that split.

[Validation report](https://github.com/ethancyyiu/Clash-Royale-Agent/blob/8f65c6270c68ec3e66b3a12d2f445af69e6cc960/runs/troops-v2/evaluation.json) · [Annotation tooling](https://github.com/ethancyyiu/Clash-Royale-Agent/tree/main/annotations/matches07-10)

<details>
<summary>See an annotated match frame</summary>

<img src="assets/clash-annotation.webp" width="272" alt="A Clash Royale match frame with a troop marked by a human-reviewed bounding box">

</details>

## Open source

I’ve contributed to **Scrapy**'s command-line tools, sitemap parser, and spider contracts.

- [#8520](https://github.com/scrapy/scrapy/pull/8520) made `fetch` and `parse` accept URL schemes supported by configured download handlers.
- [#8390](https://github.com/scrapy/scrapy/pull/8390) made sitemap parsing follow only links marked `rel="alternate"`, so canonical links are skipped.
- [#8365](https://github.com/scrapy/scrapy/pull/8365) fixed spider contract hooks so test cleanup runs after errors or assertion failures. I added regression cases for both pre- and post-hooks.

### Recent merged PRs

<!-- OPEN_SOURCE:START -->

- 2026-11-27 · [scrapy/scrapy#8520](https://github.com/scrapy/scrapy/pull/8520) · Allow configured URL schemes in commands
- 2026-10-22 · [scrapy/scrapy#8390](https://github.com/scrapy/scrapy/pull/8390) · Only follow alternate sitemap links
- 2026-10-21 · [scrapy/scrapy#8365](https://github.com/scrapy/scrapy/pull/8365) · Ensure contract hook tests stop after failures

<!-- OPEN_SOURCE:END -->

<img src="assets/technologies.svg" width="398" alt="Python, JavaScript, React, PostgreSQL, and GitHub Actions">
