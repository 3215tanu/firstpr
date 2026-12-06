
from flask import Flask, render_template, jsonify, request
from explore import fetch_issues
from matcher import process_issues

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/issues")
def get_issues():
    try:
        # Get filters from URL
        skill_level = request.args.get("skill_level", "beginner").lower()
        sort_by = request.args.get("sort_by", "best").lower()

        # Validate user inputs
        if skill_level not in ["beginner", "intermediate"]:
            skill_level = "beginner"

        if sort_by not in ["best", "newest", "fewest_comments"]:
            sort_by = "best"

        # Fetch GitHub issues
        issues = fetch_issues()

        # Filter and sort issues
        filtered_issues = process_issues(
            issues,
            skill_level=skill_level,
            sort_by=sort_by
        )

        return jsonify({
            "total": len(filtered_issues),
            "issues": filtered_issues
        })

    except Exception:
        app.logger.exception("Error while fetching GitHub issues")

        return jsonify({
            "error": "Unable to fetch GitHub issues. Please try again later."
        }), 500

if __name__ == "__main__":
    app.run(debug=True)
