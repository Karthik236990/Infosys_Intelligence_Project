"""Collect raw text from the public source pages.

Respects robots.txt, waits between requests, and records every success or failure
in data/scrape_log.json. It never bypasses a block.

Usage: python scraper/scrape.py
"""
import io
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "pipeline"))
from curated_data import SOURCES  # noqa: E402

# SEC and many sites ask automated clients to identify themselves with a contact.
HEADERS = {"User-Agent": "InfosysIntelStudentProject/1.0 (educational use; karthikkumarlegala@gmail.com)"}
RAW = ROOT / "data" / "raw"
_robots = {}


def allowed(url):
    parts = urlsplit(url)
    base = f"{parts.scheme}://{parts.netloc}"
    if base not in _robots:
        parser = RobotFileParser()
        try:
            r = requests.get(base + "/robots.txt", headers=HEADERS, timeout=20)
            parser.parse(r.text.splitlines() if r.ok else [])
        except requests.RequestException:
            return False
        _robots[base] = parser
    return _robots[base].can_fetch(HEADERS["User-Agent"], url)


def extract_text(response):
    if "pdf" in response.headers.get("content-type", "") or response.url.endswith(".pdf"):
        return "\n".join(p.extract_text() or "" for p in PdfReader(io.BytesIO(response.content)).pages)
    soup = BeautifulSoup(response.text, "html.parser")
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    return soup.get_text("\n", strip=True)


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    log = []
    for key, (title, url) in SOURCES.items():
        entry = {"source": key, "title": title, "url": url,
                 "time": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        try:
            if not allowed(url):
                entry["status"] = "skipped: robots.txt unavailable or disallows"
            else:
                r = requests.get(url, headers=HEADERS, timeout=30)
                r.raise_for_status()
                text = extract_text(r)
                (RAW / f"{key}.txt").write_text(text, encoding="utf-8")
                entry.update(status="ok", characters=len(text))
        except Exception as exc:  # keep going; one bad source must not stop the run
            entry["status"] = f"failed: {type(exc).__name__}"
        print(f"{key:10} {entry['status']}")
        log.append(entry)
        time.sleep(2)
    (ROOT / "data" / "scrape_log.json").write_text(json.dumps(log, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
