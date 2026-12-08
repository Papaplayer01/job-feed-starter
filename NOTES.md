# NOTES
- Broke: `min_years` read the LAST number, so "0-2 yrs"/"1-3 years" were judged on 2/3 and freshers vanished from the feed.
- Broke: `normalize_city` alias lookup was case-sensitive ("bangalore" worked, "Bangalore"/"PUNE" didn't); `dedupe` compared raw strings, so case and city-alias variants slipped through.
- Also: bare `pytest -q` failed at collection (`No module named jobfeed`); added an empty root `conftest.py`. Tests untouched.
- Changed `min_years` to take the first number; `normalize_city` lower-cases for alias lookup and collapses spaces.
- Changed `dedupe` to key on lower-cased company + title + normalized city (url/utm params are not in the key): 325 posts -> 231 unique, 164 fresher.
- Added `search(jobs, city, role_contains, fresher_only=True)`: cleans, filters, returns newest first (ties by id). Added Flask `app.py`: `GET /jobs?city=&q=[&fresher=false]`.
- Added `tests/test_search.py`. Threw away: a case-only dedupe key (kept Bangalore/Bengaluru as separate posts, 249 left) and a frontend (one track only).
- Not done: deployment. Needs hosting creds; `Procfile` + `requirements.txt` are ready (`gunicorn app:app`).
