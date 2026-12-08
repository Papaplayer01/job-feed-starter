import os
import pytest
from jobfeed.feed import load, search, fresher_feed, min_years, normalize_city, is_fresher, dedupe

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOBS = load(os.path.join(ROOT, "data", "jobs.json"))

def test_city_filter_is_case_and_alias_insensitive():
    assert search(JOBS, city="bangalore") == search(JOBS, city="BENGALURU")
    assert all(j["city"] == "Bengaluru" for j in search(JOBS, city="bangalore"))

def test_role_filter_and_newest_first():
    r = search(JOBS, city="Pune", role_contains="ANALYST")
    assert r and all("analyst" in j["title"].lower() for j in r)
    dates = [j["posted_on"] for j in r]
    assert dates == sorted(dates, reverse=True)

def test_fresher_only_flag():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))
    assert all(is_fresher(j) for j in search(JOBS))
    assert search(JOBS) == sorted(fresher_feed(JOBS), key=lambda j: (j["posted_on"], j["id"]), reverse=True)

def test_empty_filters_and_unknown_city():
    assert search(JOBS, city="", role_contains=None) == search(JOBS)
    assert search(JOBS, city="Atlantis") == []

def test_search_does_not_modify_input():
    before = [dict(j) for j in JOBS]
    search(JOBS, city="bangalore")
    assert JOBS == before

def test_search_tolerates_minimal_dicts():
    jobs = [{"company": "A", "title": "Data Analyst", "city": "pune", "experience": "0-2 yrs"},
            {"company": "A", "title": "DATA ANALYST", "city": "Pune", "experience": "0-2 yrs"},
            {"company": "B", "title": "Lead", "city": "Pune", "experience": "5+ years"}]
    r = search(jobs, city="PUNE", role_contains="analyst")
    assert len(r) == 1 and r[0]["city"] == "Pune"

def test_helpers_edge_cases():
    assert min_years("Freshers welcome") == 0 and min_years("0 to 1 year") == 0
    assert min_years("2+ years") == 2 and min_years("3-5 years") == 3
    assert min_years("Experienced") is None and min_years("") is None
    assert normalize_city("  navi   mumbai ") == "Mumbai" and normalize_city("DELHI") == "New Delhi"
    assert is_fresher({"experience": "1-3 years"}) and not is_fresher({"experience": "2+ years"})

def test_endpoint():
    pytest.importorskip("flask")
    from app import app
    c = app.test_client()
    r = c.get("/jobs?city=Pune&q=analyst")
    assert r.status_code == 200 and r.get_json() == search(JOBS, "Pune", "analyst")
    assert c.get("/jobs?fresher=false").get_json() == search(JOBS, fresher_only=False)
