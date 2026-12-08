# NOTES
- Broke: `min_years` read the LAST number, so "0-2 yrs"/"1-3 years" were judged on 2/3 and freshers vanished from the feed.
- Broke: `normalize_city` alias lookup was case-sensitive ("bangalore" worked, "Bangalore"/"PUNE" didn't); `dedupe` compared raw strings, so case and city-alias variants slipped through.
- Also: bare `pytest -q` failed at collection (`No module named jobfeed`); added `conftest.py` + `pytest.ini`. Existing tests untouched.
- Changed `min_years` to take the first number; `normalize_city` lower-cases for alias lookup and collapses spaces.
- Changed `dedupe` to key on lower-cased company + title + normalized city (url/utm params not in the key): 325 posts -> 231 unique, 164 fresher.
- Added `search(jobs, city, role_contains, fresher_only=True)`: cleans, filters, returns newest first (ties by id). Added Flask `app.py`: `GET /jobs?city=&q=[&fresher=false]`.
- Added `tests/test_search.py`. Threw away: a case-only dedupe key (kept Bangalore/Bengaluru as separate posts) and a frontend (one track only).
- Data oddity: rows like "Senior ..." with "0-2 yrs" count as fresher; I followed the experience-field rule from the docstring.
- Not done: deployment. `Procfile` + `requirements.txt` are ready (`gunicorn app:app`).
