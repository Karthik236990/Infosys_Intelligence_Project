"""Offline tests of the parsers using small sample inputs. Run: python tests/test_extractors.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scraper"))
from collect_structured import parse_claims, parse_profile_links  # noqa: E402


def claim(value, rank="normal", ended=False):
    return {"rank": rank, "mainsnak": {"datavalue": {"value": value}}, "qualifiers": {"P582": []} if ended else {}}


assert parse_claims({"P169": [claim({"id": "Q1"}, ended=True), claim({"id": "Q2"})]})["chief_executive"] == [{"id": "Q2"}]
links = parse_profile_links('<a href="/about/management-profiles/salil-parekh.html">Salil Parekh</a><a href="/x">No</a>')
assert links == {"Salil Parekh": "https://www.infosys.com/about/management-profiles/salil-parekh.html"}
print("all parser tests passed")
