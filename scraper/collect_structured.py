"""Automated extraction of structured fields.

1. Wikidata public API: CEO, founders, headquarters, website, subsidiaries.
2. Official Infosys management-profiles page: executive profile links.
Output: data/auto_extracted.json. Compare it with the curated dataset before trusting it.

Usage: python scraper/collect_structured.py
"""
import json
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

from scrape import HEADERS, allowed

OUT = Path(__file__).resolve().parents[1] / "data" / "auto_extracted.json"
API = "https://www.wikidata.org/w/api.php"
PROPS = {"P169": "chief_executive", "P112": "founders", "P159": "headquarters",
         "P856": "website", "P355": "subsidiaries", "P2002": "x_username"}
PROFILE_PAGE = "https://www.infosys.com/about/management-profiles.html"


def api(**params):
    # The Wikidata Action API is the supported route for programmatic access.
    r = requests.get(API, params={**params, "format": "json"}, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return r.json()


def current_values(claims):
    """Skip deprecated and ended statements; prefer 'preferred' rank."""
    live = [c for c in claims if c.get("rank") != "deprecated" and "P582" not in c.get("qualifiers", {})
            and "datavalue" in c["mainsnak"]]
    best = [c for c in live if c.get("rank") == "preferred"] or live
    return [c["mainsnak"]["datavalue"]["value"] for c in best]


def parse_claims(claims):
    return {label: current_values(claims.get(pid, [])) for pid, label in PROPS.items()}


def parse_profile_links(html, base=PROFILE_PAGE):
    links = {}
    for a in BeautifulSoup(html, "html.parser").select("a[href*='/management-profiles/']"):
        name = a.get_text(" ", strip=True)
        if name:
            links[name] = urljoin(base, a["href"])
    return links


def from_wikidata():
    hit = api(action="wbsearchentities", search="Infosys", language="en", limit=1)["search"][0]
    entity = api(action="wbgetentities", ids=hit["id"], props="claims")["entities"][hit["id"]]
    data = parse_claims(entity["claims"])
    ids = [v["id"] for values in data.values() for v in values if isinstance(v, dict) and "id" in v]
    labels = {}
    for i in range(0, len(ids), 50):
        found = api(action="wbgetentities", ids="|".join(ids[i:i + 50]), props="labels", languages="en")
        labels.update({k: v.get("labels", {}).get("en", {}).get("value", k) for k, v in found["entities"].items()})
    return {k: [labels.get(v["id"], v["id"]) if isinstance(v, dict) else v for v in vals] for k, vals in data.items()}


def from_profile_page():
    if not allowed(PROFILE_PAGE):
        return {"error": "robots.txt unavailable or disallows"}
    r = requests.get(PROFILE_PAGE, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return parse_profile_links(r.text)


def main():
    result = {}
    for name, step in (("wikidata", from_wikidata), ("profile_links", from_profile_page)):
        try:
            result[name] = step()
        except Exception as exc:
            result[name] = {"error": f"{type(exc).__name__}"}
        print(name, "->", "failed" if "error" in result[name] else f"{len(result[name])} fields")
    OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
