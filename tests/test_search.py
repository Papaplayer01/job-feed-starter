from jobfeed.feed import load, search, fresher_feed

JOBS = load("data/jobs.json")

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
    assert search(JOBS) == sorted(fresher_feed(JOBS), key=lambda j: (j["posted_on"], j["id"]), reverse=True)

def test_endpoint():
    from app import app
    r = app.test_client().get("/jobs?city=Pune&q=analyst")
    assert r.status_code == 200 and r.get_json() == search(JOBS, "Pune", "analyst")

def test_search_tolerates_minimal_dicts():
    jobs = [{"company": "A", "title": "Data Analyst", "city": "pune", "experience": "0-2 yrs"},
            {"company": "A", "title": "DATA ANALYST", "city": "Pune", "experience": "0-2 yrs"},
            {"company": "B", "title": "Lead", "city": "Pune", "experience": "5+ years"}]
    r = search(jobs, city="PUNE", role_contains="analyst")
    assert len(r) == 1 and r[0]["city"] == "Pune"
