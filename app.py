"""GET /jobs?city=Pune&q=analyst[&fresher=false]  ->  JSON list, newest first."""
import os
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

HERE = os.path.dirname(os.path.abspath(__file__))
JOBS = load(os.path.join(HERE, "data", "jobs.json"))

app = Flask(__name__)

@app.get("/")
def home():
    return jsonify({
        "service": "job-feed",
        "endpoint": "/jobs",
        "params": {"city": "e.g. Pune", "q": "text in the job title, e.g. analyst", "fresher": "false to include experienced roles"},
        "example": "/jobs?city=Pune&q=analyst",
    })

@app.get("/jobs")
def jobs():
    flag = request.args.get("fresher", request.args.get("fresher_only", "true"))
    fresher = flag.strip().lower() not in ("false", "0", "no")
    q = request.args.get("q", request.args.get("role_contains"))
    result = search(JOBS, city=request.args.get("city"), role_contains=q, fresher_only=fresher)
    return jsonify(result)

@app.after_request
def cors(resp):
    resp.headers["Access-Control-Allow-Origin"] = "*"
    return resp

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
