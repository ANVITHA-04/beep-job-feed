
from flask import Flask, request, jsonify
from pathlib import Path

from jobfeed.feed import load, search

app = Flask(__name__)

DATA_FILE = Path(__file__).parent / "data" / "jobs.json"


# Homepage
@app.route("/", methods=["GET"])
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Beep Job Feed API</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 700px;
                margin: 50px auto;
                padding: 20px;
                background: #f4f6f9;
                color: #222;
            }
            .container {
                background: white;
                padding: 25px;
                border-radius: 12px;
            }
            a {
                display: block;
                margin: 15px 0;
                color: #2563eb;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Beep Job Feed API</h1>
            <p>Welcome! Explore fresher job opportunities.</p>

            <h3>Available API Endpoints</h3>

            <a href="/jobs">View all fresher jobs</a>

            <a href="/jobs?city=Pune">
                View fresher jobs in Pune
            </a>

            <a href="/jobs?city=Pune&q=analyst">
                Search Analyst jobs in Pune
            </a>

            <p>Use the API endpoints to filter jobs by city and role.</p>
        </div>
    </body>
    </html>
    """


# Jobs API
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
