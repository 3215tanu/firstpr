
import sqlite3
import json

def get_connection():
    connection = sqlite3.connect("firstpr.db")
    connection.row_factory = sqlite3.Row

    return connection

def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS issues (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            repository_url TEXT,
            html_url TEXT UNIQUE,
            language TEXT,
            beginner_score INTEGER,
            labels TEXT,
            comments INTEGER,
            repository_stars INTEGER,
            created_at TEXT
        )
    """)

    connection.commit()
    connection.close()

def migrate_table():
    connection = get_connection()
    cursor = connection.cursor()

    existing_columns = [
        row["name"]
        for row in cursor.execute("PRAGMA table_info(issues)").fetchall()
    ]

    new_columns = {
        "repository_url": "TEXT",
        "html_url": "TEXT",
        "beginner_score": "INTEGER",
        "labels": "TEXT",
        "repository_stars": "INTEGER",
        "created_at": "TEXT"
    }

    for column, data_type in new_columns.items():
        if column not in existing_columns:
            cursor.execute(
                f"ALTER TABLE issues ADD COLUMN {column} {data_type}"
            )

    connection.commit()
    connection.close()

    print("Database migration completed!")

def insert_issues(issues):
    connection = get_connection()
    cursor = connection.cursor()

    for issue in issues:

        repository = issue.get("repository_url", "").replace(
            "https://api.github.com/repos/", ""
        )

        labels = json.dumps(issue.get("labels", []))

        cursor.execute("""
            INSERT INTO issues
            (
                id, title, repository, url, language, score,
                comments, repository_url, html_url,
                beginner_score, labels, repository_stars, created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                title = excluded.title,
                repository = excluded.repository,
                url = excluded.url,
                language = excluded.language,
                score = excluded.score,
                comments = excluded.comments,
                repository_url = excluded.repository_url,
                html_url = excluded.html_url,
                beginner_score = excluded.beginner_score,
                labels = excluded.labels,
                repository_stars = excluded.repository_stars,
                created_at = excluded.created_at
        """, (
            issue.get("id"),
            issue.get("title"),
            repository,
            issue.get("html_url"),
            issue.get("language"),
            issue.get("beginner_score"),
            issue.get("comments"),
            issue.get("repository_url"),
            issue.get("html_url"),
            issue.get("beginner_score"),
            labels,
            issue.get("repository_stars"),
            issue.get("created_at")
        ))

    connection.commit()
    connection.close()

    print("Issues saved successfully!")

def get_saved_issues():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM issues")

    rows = cursor.fetchall()

    connection.close()

    saved_issues = []

    for row in rows:
        issue = dict(row)

        issue["labels"] = json.loads(issue["labels"] or "[]")

        saved_issues.append(issue)

    return saved_issues

if __name__ == "__main__":

    from explore import fetch_issues
    from matcher import process_issues

    create_table()
    migrate_table()

    # Fetch issues from GitHub
    issues = fetch_issues()

    # Filter issues
    filtered_issues = process_issues(
        issues,
        skill_level="beginner",
        sort_by="best"
    )

    # Save issues in SQLite
    insert_issues(filtered_issues)

    # Read saved issues
    saved_issues = get_saved_issues()

    print("Total saved issues:", len(saved_issues))

    for issue in saved_issues:
        print(issue["title"])