# Submission: Infosys Company Intelligence Platform

1. **Live website URL:** https://github.com/Karthik236990/Infosys_Intelligence_Project
2. **GitHub repository:** https://github.com/Karthik236990/Infosys_Intelligence_Project/tree/main
3. **Dataset:** `data/` (CSV, `infosys.json`, `infosys.db`)
6. **Screenshots:** `screenshots/`

## 4. Scraping and automation
- `scrape.py` downloads each source page or PDF, checks robots.txt, waits 2 seconds between requests and logs every result.
- `collect_structured.py` extracts fields (CEO, founders, headquarters, subsidiaries, profile links) from the Wikidata API and the Infosys management page.
- `build_dataset.py` cleans text, classifies seniority, checks for duplicates, missing sources and invalid coordinates, then exports CSV, JSON and SQLite.
- GitHub Actions can run the whole sequence and deploy the site.

**Status, stated plainly:** the published records are curated from AI-assisted web research of the cited sources. They are not the output of the scraper. In the build environment outbound access was blocked, so both collectors logged failures there; only the parsers were tested, on sample input. _Update this paragraph with your own run results (see data/scrape_log.json and data/auto_extracted.json)._

## 5. AI tools and technologies
Claude (research, extraction from unstructured pages, categorisation design, summaries, code). Python, requests, BeautifulSoup, pypdf, pandas, SQLite, HTML, CSS, JavaScript, SVG, Playwright (screenshots), GitHub Actions.

## 7. Challenges and solutions
| Challenge | Solution |
|---|---|
| Facts change quickly (CEO Designate, new Vice-Chairman, new director) | Used dated 2026 filings and releases; stored a source link per record |
| Third-party sites disagree (for example on who is COO) | Preferred company and regulatory sources; recorded the COO as a gap |
| Leadership PDF has a jumbled multi-column layout | AI-assisted reading, kept only unambiguous name and title pairs |
| No outbound network in the build environment | Made collectors fail safely with a log, tested parsers offline |
| Verified LinkedIn URLs unavailable | Offered a clearly labelled LinkedIn search link; did not guess URLs |

## Data gaps
**Status, stated plainly:** the scraping and build pipeline was executed locally on Windows. `scrape.py` successfully fetched 13 of 22 sources (`f20`, `q2`, `fy26`, `res`, `hc`, `vc`, `anth`, `oai`, `q4ex`, `q1`, `share`, `bg_parekh`, `bg_cto`), while 8 URLs returned `HTTPError` (bot/rate-limit protection) and 1 (`bg_jurgens`) was skipped per `robots.txt`. `collect_structured.py` extracted 6 structured fields from the Wikidata API (`profile_links` failed due to corporate page blocking). `build_dataset.py` combined these outputs with the curated dataset to generate all 11 tables (`overview`, `leadership`, `locations`, `entities`, `financials`, `sources`, `services`, `industries`, `social_links`, `shareholding_sep2026`, and `data_gaps` [7]).
