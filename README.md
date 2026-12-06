# Infosys Company Intelligence Dashboard
Stage-X Space Data Analyst practical assessment. Not affiliated with Infosys.

## Run
    pip install -r requirements.txt
    python tests/test_extractors.py
    python scraper/scrape.py              # page and PDF text -> data/raw, data/scrape_log.json
    python scraper/collect_structured.py  # Wikidata API + profile links -> data/auto_extracted.json
    python pipeline/build_dataset.py      # CSV, JSON, SQLite, website/data.js
Then open `website/index.html`.

Before scraping, put your own email in `HEADERS` in `scraper/scrape.py`.

## Layout
`scraper/` collection, `pipeline/` cleaning and curated records, `data/` outputs, `website/` static dashboard,
`.github/workflows/` run and deploy on GitHub Actions (set Settings > Pages > Source to GitHub Actions).
