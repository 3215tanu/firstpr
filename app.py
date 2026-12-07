
from flask import Flask, render_template, jsonify, request

from explore import fetch_issues
from matcher import process_issues

from database import (
    create_table,
    migrate_table,
    insert_issues,
    get_saved_issues
)

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/issues")
def get_issues():

    try:
        # Get filters from URL
        skill_level = request.args.get(
            "skill_level", "beginner"
        ).lower()

        sort_by = request.args.get(
            "sort_by", "best"
        ).lower()

        # Validate inputs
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

        # Save filtered issues in SQLite
        insert_issues(filtered_issues)

        # Read saved issues
        saved_issues = get_saved_issues()

        # Match database records with current results
        saved_by_url = {
            issue["html_url"]: issue
            for issue in saved_issues
        }

        database_issues = [
            saved_by_url[issue["html_url"]]
            for issue in filtered_issues
            if issue["html_url"] in saved_by_url
        ]

        return jsonify({
            "total": len(database_issues),
            "issues": database_issues
        })

    except Exception:

        app.logger.exception(
            "Error while fetching GitHub issues"
        )

        return jsonify({
            "error": "Unable to fetch GitHub issues. Please try again later."
        }), 500


if __name__ == "__main__":

    create_table()
    migrate_table()

    app.run(debug=True)
