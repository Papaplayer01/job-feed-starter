# job-feed-starter

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.

## Run
    pip install pytest flask
    python -m pytest -q          # all tests pass
    PORT=5001 python app.py      # API on http://localhost:5001

## API
`GET /jobs?city=Pune&q=analyst` returns JSON, newest first.
Optional: `fresher=false` to include experienced roles.

See `NOTES.md` for what broke and what changed, and `ISSUE.md` for the original task.
