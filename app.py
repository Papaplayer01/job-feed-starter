"""GET /jobs?city=Pune&q=analyst[&fresher=false]  ->  JSON list, newest first."""
import os
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

HERE = os.path.dirname(os.path.abspath(__file__))
JOBS = load(os.path.join(HERE, "data", "jobs.json"))

app = Flask(__name__)

@app.get("/jobs")
def jobs():
    fresher = request.args.get("fresher", "true").strip().lower() not in ("false", "0", "no")
    result = search(JOBS, city=request.args.get("city"), role_contains=request.args.get("q"), fresher_only=fresher)
    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
