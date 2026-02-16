# Climate Technology Data Pipeline

Theme: renewable energy adoption, carbon markets, sustainable tech.

## How to run the pipeline

1. Install dependencies: `pip install -r alberabbas_25280010_requirements.txt`
2. Kaggle: place credentials at `~/.kaggle/kaggle.json`
3. From project root: `python alberabbas_25280010_run_pipeline.py`

Pipeline runs extract → load raw → process → write processed data. Outputs: `data/raw/` and `data/processed/`.

## Pipeline structure

- **Orchestrator:** `alberabbas_25280010_run_pipeline.py` runs the full flow (extract, load, process).
- **Extract + load (raw):** Three modules each expose `extract_api()` and `load_data()`:
  - `alberabbas_25280010_extract_kaggle.py` — Kaggle API, writes under `data/raw/kaggle/`
  - `alberabbas_25280010_extract_yfinance.py` — yfinance, writes `data/raw/yfinance/prices.csv`
  - `alberabbas_25280010_extract_hn.py` — Hacker News API, writes `data/raw/hackernews/top_stories.json`, `new_stories.json`
- **Process:** `alberabbas_25280010_process_data.py` reads `data/raw/`, merges and normalizes per source, writes CSV and JSON to `data/processed/`.

See `alberabbas_25280010_pipeline_architecture.png` for a diagram.

## Data sources: parameters and assumptions

| Source | Parameters | Assumptions |
|--------|------------|-------------|
| Kaggle | Datasets: `patricklford/global-co-emissions`, `ahmeduzaki/wind-and-solar-energy-production-dataset`. No config file; credentials from `~/.kaggle/kaggle.json`. | Two datasets only. CSVs from downloaded zip are processed; non-CSV files ignored. |
| Yahoo Finance | Tickers: NEE, ICLN. Start date: 2020-01-01. End: day of run. | Two stocks only. Uses yfinance cache; may hit "database is locked" if cache is in use. |
| Hacker News | Endpoints: topstories, newstories. Keywords: renewable, solar, wind, carbon, emissions, sustainability, clean energy, green energy, carbon market, cap and trade, sustainable tech, cleantech, ESG, net zero, renewable energy. Max 200 story IDs per endpoint. Base URL: `https://hacker-news.firebaseio.com/v0`. | Only stories whose title contains at least one keyword are kept. Rate delay 0.05 s between item requests. |

Processed output: one combined table per source (with source labels). CSV for analysis, JSON for semi-structured use.
