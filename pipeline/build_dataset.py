"""Clean, validate, categorise and export the dataset (CSV, JSON, SQLite).

Usage: python pipeline/build_dataset.py
"""
import json
import re
import sqlite3
import unicodedata
from pathlib import Path

import pandas as pd

import curated_data as c

ROOT = Path(__file__).resolve().parents[1]
DATA, SITE, RAW = ROOT / "data", ROOT / "website", ROOT / "data" / "raw"


def clean(value):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", value)).strip() if isinstance(value, str) else value


def squash(value):
    """Letters and digits only, accents removed: tolerant matching against scraped text."""
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", value.lower())


def seniority(title, group):
    """Rule-based classification of designations."""
    t = title.lower()
    if group == "Founders":
        return "Founder"
    if "independent director" in t or "chairman" in t:
        return "Board"
    if "chief" in t or "ceo" in t:
        return "C-suite"
    return "Business / function head"


def frame(rows, cols):
    df = pd.DataFrame(rows, columns=cols).apply(lambda s: s.map(clean))
    df["source_url"] = df["source"].map(lambda k: c.SOURCES[k][1])
    return df


def check_against_raw(df, name_col):
    """Mark whether each name appears in the scraped text of its source."""
    def status(row):
        path = RAW / f"{row['source']}.txt"
        if not path.exists():
            return "from cited source, not auto-checked"
        found = squash(row[name_col]) in squash(path.read_text(encoding="utf-8"))
        return "matched in scraped text" if found else "from cited source, no automatic match"
    df["verification"] = df.apply(status, axis=1)
    return df


def main():
    DATA.mkdir(exist_ok=True)
    people = frame(c.PEOPLE, ["name", "designation", "group", "source"])
    people["seniority"] = [seniority(d, g) for d, g in zip(people.designation, people.group)]
    people = check_against_raw(people, "name")
    locations = check_against_raw(frame(c.LOCATIONS, ["city", "country", "region", "type", "latitude", "longitude", "source"]), "city")
    entities = check_against_raw(frame(c.ENTITIES, ["name", "relationship", "country", "focus", "year", "value", "source"]), "name")
    people["profile_url"] = people.name.map(c.PROFILES).fillna("")
    people["summary"] = [c.SUMMARIES.get(n, f"{n} is listed by Infosys sources as {d}.") for n, d in zip(people.name, people.designation)]
    overview = frame(c.OVERVIEW, ["field", "value", "source"])
    financials = pd.DataFrame(c.FINANCIALS, columns=["fiscal_year", "metric", "inr_crore"])
    sources = pd.DataFrame([(k, t, u, c.COLLECTED_ON) for k, (t, u) in c.SOURCES.items()],
                           columns=["source", "title", "url", "collected_on"])

    # Quality gates: stop the build if the data is wrong.
    assert not people.name.duplicated().any(), "duplicate person"
    assert not locations.duplicated(["city", "country"]).any(), "duplicate location"
    assert not entities.name.duplicated().any(), "duplicate entity"
    assert locations.latitude.between(-90, 90).all() and locations.longitude.between(-180, 180).all()
    for df in (people, locations, entities, overview):
        assert df.source_url.str.startswith("https://").all(), "record without a source"

    tables = {"overview": overview, "leadership": people, "locations": locations,
              "entities": entities, "financials": financials, "sources": sources,
              "services": pd.DataFrame(c.SERVICES, columns=["category", "offering"]),
              "industries": pd.DataFrame({"industry": c.INDUSTRIES}),
              "social_links": pd.DataFrame(c.SOCIAL, columns=["platform", "url"]),
              "shareholding_sep2026": pd.DataFrame(c.SHAREHOLDING, columns=["category", "percent"]),
              "data_gaps": pd.DataFrame({"gap": c.GAPS})}
    with sqlite3.connect(DATA / "infosys.db") as db:
        for name, df in tables.items():
            df.to_csv(DATA / f"{name}.csv", index=False, encoding="utf-8-sig")
            df.to_sql(name, db, if_exists="replace", index=False)

    payload = {name: df.to_dict(orient="records") for name, df in tables.items()}
    payload["collected_on"] = c.COLLECTED_ON
    payload["company_summary"] = c.COMPANY_SUMMARY
    text = json.dumps(payload, indent=2, ensure_ascii=False)
    (DATA / "infosys.json").write_text(text, encoding="utf-8")
    SITE.mkdir(exist_ok=True)
    (SITE / "data.js").write_text("window.DATA = " + text + ";\n", encoding="utf-8")
    for name, df in tables.items():
        print(f"{name:11} {len(df)} rows")


if __name__ == "__main__":
    main()
