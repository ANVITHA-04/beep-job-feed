from flask import Flask, request, jsonify
from pathlib import Path

from jobfeed.feed import load, search

app = Flask(__name__)

DATA_FILE = Path(__file__).parent / "data" / "jobs.json"


@app.route("/jobs", methods=["GET"])
def get_jobs():
    jobs = load(DATA_FILE)

    city = request.args.get("city")
    role = request.args.get("q")

    results = search(
        jobs,
        city=city,
        role_contains=role,
        fresher_only=True
    )

    return jsonify({
        "count": len(results),
        "jobs": results
    })


if __name__ == "__main__":
    app.run(debug=True)