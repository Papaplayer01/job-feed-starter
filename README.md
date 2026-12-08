# job-feed-starter

A small Python job feed for freshers. It cleans `data/jobs.json` (325 fictional posts), keeps the posts that suit freshers, and serves them as JSON.

## Project structure

    jobfeed/feed.py        core logic: load, normalize_city, min_years, is_fresher, dedupe, fresher_feed, search
    app.py                 Flask API: GET /jobs
    data/jobs.json         325 fictional job posts
    tests/test_feed.py     original tests (unchanged)
    tests/test_search.py   extra tests for search() and the API
    NOTES.md               what broke, what changed, what was thrown away
    ISSUE.md               the original task
    pytest.ini, conftest.py   make `pytest -q` work from any folder
Procfile, requirements.txt   deployment files (gunicorn app:app)

## Setup and run

    python3 -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    python -m pip install pytest flask
    python -m pytest -q              # all tests pass
    PORT=5001 python app.py          # API on http://localhost:5001

On macOS, port 5000 is used by AirPlay Receiver, so use another port such as 5001.

## API

    GET /jobs?city=Pune&q=analyst

(`GET /` returns a short JSON note pointing to `/jobs`.)

| Parameter | Meaning | Default |
|-----------|---------|---------|
| `city` | City filter. Case-insensitive, aliases work (`bangalore` finds Bengaluru). | no filter |
| `q` | Text searched inside the job title, case-insensitive. | no filter |
| `fresher` | `false` also returns experienced roles. | `true` |

The response is a JSON list, newest first (ties broken by id). Example:

    [{"city":"Pune","company":"Acme Labs","experience":"0-2 yrs","id":"J156",
      "posted_on":"2026-11-13","title":"Data Analyst","url":"https://jobs.example.com/156"}]

An unknown city or no match returns `[]`.

## Using search() from Python

    from jobfeed.feed import load, search
    jobs = load()
    search(jobs, city="Pune", role_contains="analyst")             # fresher posts only
    search(jobs, city="bangalore", fresher_only=False)             # all experience levels

Signature: `search(jobs, city=None, role_contains=None, fresher_only=True)`. It cleans the data, filters it, and returns a new list without changing the input.

## Rules the feed follows

- Fresher post: accepts 0 or 1 years. "Fresher", "Freshers welcome" and "Internship" count as 0. A range is judged on its lowest number ("0-2 yrs" is 0, "1-3 years" is 1, "2+ years" is not a fresher).
- Cities: case-insensitive aliases map Bangalore to Bengaluru, Gurgaon to Gurugram, Delhi to New Delhi and Navi Mumbai to Mumbai. Other cities are title-cased.
- Duplicates: the same company, title and city (ignoring case, spacing and city aliases) count as one post. The first one is kept and tracking params in the URL are ignored.
- Real data: 325 posts become 231 unique posts, of which 164 are fresher posts.
- The data is fictional and a few rows look odd (for example "Senior" titles with "0-2 yrs"). The experience field decides who counts as a fresher.

## Deploy (Render)

1. Push the repo to GitHub.
2. Create a new Web Service on render.com from the repo.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`
5. Test: `https://job-feed-starter-xeiu.onrender.com/jobs?city=Pune&q=analyst`

## Notes

The function names in `jobfeed/feed.py` are kept as they were in the starter. See `NOTES.md` for the bugs that were fixed.

## Live demo

https://job-feed-starter-xeiu.onrender.com/jobs?city=Pune&q=analyst
