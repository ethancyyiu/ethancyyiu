<h1>Hi there 👋</h1>

<p>I’m Ethan, a Data Science student at the University of Waterloo. I built Market Pulse because I wanted to see which skills actually show up in Canadian tech internships. Lately I’ve been training a model to spot troops in Clash Royale and testing whether simulated fruit fly brains can learn from each other.</p>

<p><a href="https://www.linkedin.com/in/ethan-yiu-74668b315">LinkedIn</a> · <a href="https://devpost.com/ethan-cy-yiu">Devpost</a> · <a href="mailto:ethan.cy.yiu@gmail.com">ethan.cy.yiu@gmail.com</a></p>

<h2>Projects</h2>

<h3><a href="https://github.com/ethancyyiu/Synapse">Synapse</a></h3>
<p>My team and I adapted Fly Hero to test whether two simulated fruit fly brains, each with roughly 6,900 neurons, could exchange useful advice through neural spikes. After a rule change and 48 rounds of adaptation, the taught learner averaged <strong>68 wins out of 72</strong> with the teacher disconnected, a gain of <strong>24.9 wins</strong> over the strongest control in each of 15 runs on average. We were a <strong>top-three finalist at HackPrinceton Fall ’26</strong>.</p>

<h3><a href="https://github.com/ethancyyiu/Job_trend_analyzer">Market Pulse</a></h3>
<p>I built a dashboard that tracks which skills employers ask for and what they pay across Canadian tech internships and co-ops. A Playwright pipeline collects job postings <strong>twice a day</strong>, and the dashboard showed <strong>1,631 postings in its trailing 30-day window</strong> on November 29, 2026. I built a resume matcher that filters jobs by skills and preferences before model ranking, and the pipeline saves <strong>seven-day Prophet forecasts</strong> so I can backtest them against new data.</p>

<h3><a href="https://github.com/ethancyyiu/Clash-Royale-Agent">Clash Royale Agent</a></h3>
<p>I built a computer vision pipeline that turns recorded matches into labeled data for training a YOLO11n troop detector. I wrote tools to review bounding boxes and split the dataset by whole match, keeping frames from the same match together. The v2 detector reached <strong>0.632 mAP50</strong> and <strong>57.1% enemy troop recall</strong> on its validation split, giving me a baseline for improving enemy detection.</p>

<h2>Open source</h2>
<p><strong>Scrapy</strong></p>

- [#8520](https://github.com/scrapy/scrapy/pull/8520) made `fetch` and `parse` accept URL schemes supported by configured download handlers.
- [#8390](https://github.com/scrapy/scrapy/pull/8390) fixed sitemap parsing so only links marked `rel="alternate"` are followed as alternates.
- [#8365](https://github.com/scrapy/scrapy/pull/8365) ensured spider contract hooks always run test cleanup after failures and added regression tests for pre- and post-hooks.

<!-- OPEN_SOURCE:START -->



<!-- OPEN_SOURCE:END -->

<h2>💻 Tech Stack</h2>

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white">
  <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-30363D?style=flat-square&amp;logo=javascript">
  <img alt="React" src="https://img.shields.io/badge/React-263A43?style=flat-square&amp;logo=react">
  <img alt="Three.js" src="https://img.shields.io/badge/Three.js-20252C?style=flat-square&amp;logo=threedotjs">
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-007A6D?style=flat-square&amp;logo=fastapi&amp;logoColor=white">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-4169A1?style=flat-square&amp;logo=postgresql&amp;logoColor=white">
  <img alt="Playwright" src="https://img.shields.io/badge/Playwright-267438?style=flat-square">
  <img alt="OpenCV" src="https://img.shields.io/badge/OpenCV-5145B4?style=flat-square&amp;logo=opencv&amp;logoColor=white">
  <img alt="YOLO11" src="https://img.shields.io/badge/YOLO11-5324AA?style=flat-square&amp;logo=ultralytics&amp;logoColor=white">
  <img alt="GitHub Actions" src="https://img.shields.io/badge/GitHub_Actions-244A8C?style=flat-square&amp;logo=githubactions&amp;logoColor=white">
  <img alt="C" src="https://img.shields.io/badge/C-555555?style=flat-square&amp;logo=c&amp;logoColor=white">
  <img alt="C++" src="https://img.shields.io/badge/C%2B%2B-00599C?style=flat-square&amp;logo=cplusplus&amp;logoColor=white">
  <img alt="Java" src="https://img.shields.io/badge/Java-A83232?style=flat-square">
  <img alt="SQL" src="https://img.shields.io/badge/SQL-46648E?style=flat-square">
  <img alt="R" src="https://img.shields.io/badge/R-276DC3?style=flat-square&amp;logo=r&amp;logoColor=white">
  <img alt="Supabase" src="https://img.shields.io/badge/Supabase-176F54?style=flat-square&amp;logo=supabase&amp;logoColor=white">
  <img alt="pandas" src="https://img.shields.io/badge/pandas-3C2963?style=flat-square&amp;logo=pandas&amp;logoColor=white">
  <img alt="NumPy" src="https://img.shields.io/badge/NumPy-315D8B?style=flat-square&amp;logo=numpy&amp;logoColor=white">
  <img alt="scikit-learn" src="https://img.shields.io/badge/scikit--learn-9C4B00?style=flat-square&amp;logo=scikitlearn&amp;logoColor=white">
  <img alt="TensorFlow" src="https://img.shields.io/badge/TensorFlow-A64A00?style=flat-square&amp;logo=tensorflow&amp;logoColor=white">
  <img alt="Keras" src="https://img.shields.io/badge/Keras-A9202A?style=flat-square&amp;logo=keras&amp;logoColor=white">
  <img alt="Prophet" src="https://img.shields.io/badge/Prophet-38536F?style=flat-square">
  <img alt="Recharts" src="https://img.shields.io/badge/Recharts-1D6B69?style=flat-square">
  <img alt="Excel" src="https://img.shields.io/badge/Excel-217346?style=flat-square">
  <img alt="Git" src="https://img.shields.io/badge/Git-A53523?style=flat-square&amp;logo=git&amp;logoColor=white">
  <img alt="Linux" src="https://img.shields.io/badge/Linux-50542B?style=flat-square&amp;logo=linux&amp;logoColor=white">
  <img alt="Render" src="https://img.shields.io/badge/Render-272534?style=flat-square&amp;logo=render&amp;logoColor=white">
  <img alt="Vercel" src="https://img.shields.io/badge/Vercel-151515?style=flat-square&amp;logo=vercel&amp;logoColor=white">
  <img alt="REST APIs" src="https://img.shields.io/badge/REST_APIs-365373?style=flat-square">
</p>
