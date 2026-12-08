import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from matcher import (
    calculate_beginner_score,
    calculate_comments_score,
    calculate_stars_score,
    calculate_clarity_score,
    calculate_description_score,
    calculate_freshness_score,
    calculate_repo_activity_score,
    filter_issues,
    get_label_names,
    is_good_first_issue,
    calculate_total_score,
    process_issues
)


def test_good_first_issue_score():
    issue = {
        "labels": [
            {"name": "good first issue"}
        ]
    }

    result = calculate_beginner_score(issue)

    assert result == 30

def test_help_wanted_score():
    issue = {
        "labels": [
            {"name": "help wanted"}
        ]
    }

    result = calculate_beginner_score(issue)

    assert result == 15

def test_comments_score():
    issue = {"comments": 0}

    result = calculate_comments_score(issue)

    assert result == 10

def test_stars_score():
    issue = {"repository_stars": 1000}

    result = calculate_stars_score(issue)

    assert result == 15

def test_clarity_score():
    issue = {"body": "A" * 150}

    result = calculate_clarity_score(issue)

    assert result == 10

def test_description_score():
    issue = {"repository_description": "A project for beginners"}

    result = calculate_description_score(issue)

    assert result == 5

def test_comments_score_none():
    issue = {"comments": None}

    result = calculate_comments_score(issue)

    assert result == 0

def test_stars_score_none():
    issue = {"repository_stars": None}

    result = calculate_stars_score(issue)

    assert result == 0

def test_clarity_score_empty_body():
    issue = {"body": ""}

    result = calculate_clarity_score(issue)

    assert result == 0

def test_filter_issues():
    issues = [
        {
            "html_url": "https://github.com/test/repo/issues/1",
            "labels": [{"name": "good first issue"}],
            "comments": 0,
            "body": "A beginner friendly issue"
        }
    ]

    result = filter_issues(issues)

    assert len(result) == 1
    assert result[0]["html_url"] == issues[0]["html_url"]

def test_filter_issues_removes_duplicates():
    issue = {
        "html_url": "https://github.com/test/repo/issues/1",
        "labels": [{"name": "good first issue"}],
        "comments": 0,
        "body": "A beginner friendly issue"
    }

    issues = [issue.copy(), issue.copy()]

    result = filter_issues(issues)

    assert len(result) == 1

def test_process_issues_beginner():
    issues = [
        {
            "html_url": "https://github.com/test/repo/issues/1",
            "labels": [{"name": "good first issue"}],
            "comments": 0,
            "body": "A" * 150,
            "updated_at": "2026-12-08T10:00:00Z"
        }
    ]

    result = process_issues(issues, skill_level="beginner")

    assert len(result) == 1
    assert result[0]["beginner_score"] >= 40

def test_process_issues_rejects_low_score_beginner():
    issues = [
        {
            "html_url": "https://github.com/test/repo/issues/2",
            "labels": [{"name": "help wanted"}],
            "comments": 100,
            "body": ""
        }
    ]

    result = process_issues(issues, skill_level="beginner")

    assert len(result) == 0

def test_process_issues_intermediate():
    issues = [
        {
            "html_url": "https://github.com/test/repo/issues/3",
            "labels": [{"name": "help wanted"}],
            "comments": 8,
            "body": "A" * 150,
            "updated_at": "2026-12-08T10:00:00Z"
        }
    ]

    result = process_issues(issues, skill_level="intermediate")

    assert len(result) == 1
    assert result[0]["beginner_score"] >= 25

def test_process_issues_fewest_comments_sort():
    issues = [
        {
            "html_url": "https://github.com/test/repo/issues/4",
            "labels": [{"name": "good first issue"}],
            "comments": 5,
            "body": "A" * 150
        },
        {
            "html_url": "https://github.com/test/repo/issues/5",
            "labels": [{"name": "good first issue"}],
            "comments": 1,
            "body": "A" * 150
        }
    ]

    result = process_issues(
        issues,
        skill_level="beginner",
        sort_by="fewest_comments"
    )

    assert result[0]["comments"] == 1
    assert result[1]["comments"] == 5

def test_process_issues_newest_sort():
    issues = [
        {
            "html_url": "https://github.com/test/repo/issues/6",
            "labels": [{"name": "good first issue"}],
            "comments": 0,
            "body": "A" * 150,
            "created_at": "2026-12-01T10:00:00Z"
        },
        {
            "html_url": "https://github.com/test/repo/issues/7",
            "labels": [{"name": "good first issue"}],
            "comments": 0,
            "body": "A" * 150,
            "created_at": "2026-12-08T10:00:00Z"
        }
    ]

    result = process_issues(
        issues,
        skill_level="beginner",
        sort_by="newest"
    )

    assert result[0]["created_at"] == "2026-12-08T10:00:00Z"

def test_process_issues_best_sort():
    issues = [
        {
            "html_url": "https://github.com/test/repo/issues/8",
            "labels": [{"name": "help wanted"}],
            "comments": 0,
            "body": "A" * 150 ,
            "repository_stars": 1000
        },
        {
            "html_url": "https://github.com/test/repo/issues/9",
            "labels": [{"name": "good first issue"}],
            "comments": 0,
            "body": "A" * 150
        }
    ]

    result = process_issues(
        issues,
        skill_level="beginner",
        sort_by="best"
    )

    assert result[0]["beginner_score"] >= result[1]["beginner_score"]

def test_freshness_score_recent_issue():
    from datetime import datetime, timezone

    issue = {
        "updated_at": datetime.now(timezone.utc).isoformat()
    }

    result = calculate_freshness_score(issue)

    assert result == 20

def test_freshness_score_missing_date():
    issue = {"updated_at": None}

    result = calculate_freshness_score(issue)

    assert result == 0

def test_repo_activity_score_recent():
    from datetime import datetime, timezone

    issue = {
        "repository_pushed_at": datetime.now(timezone.utc).isoformat()
    }

    result = calculate_repo_activity_score(issue)

    assert result == 5

def test_repo_activity_score_missing_date():
    issue = {"repository_pushed_at": None}

    result = calculate_repo_activity_score(issue)

    assert result == 0

def test_freshness_score_invalid_date():
    issue = {"updated_at": "invalid-date"}

    result = calculate_freshness_score(issue)

    assert result == 0

def test_repo_activity_score_invalid_date():
    issue = {"repository_pushed_at": "invalid-date"}

    result = calculate_repo_activity_score(issue)

    assert result == 0

def test_filter_issues_removes_issue_without_url():
    issues = [
        {
            "labels": [{"name": "good first issue"}],
            "comments": 0,
            "body": "A" * 150
        }
    ]

    result = filter_issues(issues)

    assert len(result) == 0

def test_filter_issues_removes_non_beginner_issue():
    issues = [
        {
            "html_url": "https://github.com/test/repo/issues/10",
            "labels": [{"name": "bug"}],
            "comments": 0,
            "body": "A" * 150
        }
    ]

    result = filter_issues(issues)

    assert len(result) == 0

def test_get_label_names_lowercase():
    issue = {
        "labels": [
            {"name": "Good First Issue"},
            {"name": "HELP WANTED"}
        ]
    }

    result = get_label_names(issue)

    assert result == ["good first issue", "help wanted"]

def test_is_good_first_issue():
    issue = {
        "labels": [
            {"name": "good first issue"}
        ]
    }

    result = is_good_first_issue(issue)

    assert result is True

def test_is_good_first_issue_false():
    issue = {
        "labels": [
            {"name": "bug"}
        ]
    }

    result = is_good_first_issue(issue)

    assert result is False

def test_get_label_names_empty():
    issue = {}

    result = get_label_names(issue)

    assert result == []

def test_calculate_total_score():
    issue = {
        "labels": [{"name": "good first issue"}],
        "comments": 0,
        "repository_stars": 1000,
        "body": "A" * 150,
        "repository_description": "Beginner friendly project"
    }

    result = calculate_total_score(issue)

    assert result == 70

def test_comments_score_3():
    issue = {"comments": 3}
    assert calculate_comments_score(issue) == 15


def test_comments_score_8():
    issue = {"comments": 8}
    assert calculate_comments_score(issue) == 8


def test_comments_score_above_10():
    issue = {"comments": 15}
    assert calculate_comments_score(issue) == 0

def test_stars_score_below_100():
    issue = {"repository_stars": 50}
    assert calculate_stars_score(issue) == 5


def test_stars_score_above_20000():
    issue = {"repository_stars": 30000}
    assert calculate_stars_score(issue) == 8


def test_stars_score_above_50000():
    issue = {"repository_stars": 60000}
    assert calculate_stars_score(issue) == 0

def test_clarity_score_short_body():
    issue = {"body": "A" * 50}
    assert calculate_clarity_score(issue) == 4


def test_clarity_score_long_body():
    issue = {"body": "A" * 2500}
    assert calculate_clarity_score(issue) == 0

def test_freshness_score_15_days():
    from datetime import datetime, timedelta, timezone

    date = datetime.now(timezone.utc) - timedelta(days=15)

    issue = {"updated_at": date.isoformat()}

    assert calculate_freshness_score(issue) == 15


def test_freshness_score_60_days():
    from datetime import datetime, timedelta, timezone

    date = datetime.now(timezone.utc) - timedelta(days=60)

    issue = {"updated_at": date.isoformat()}

    assert calculate_freshness_score(issue) == 8


def test_freshness_score_above_90_days():
    from datetime import datetime, timedelta, timezone

    date = datetime.now(timezone.utc) - timedelta(days=120)

    issue = {"updated_at": date.isoformat()}

    assert calculate_freshness_score(issue) == 0

def test_repo_activity_score_old_date():
    from datetime import datetime, timedelta, timezone

    date = datetime.now(timezone.utc) - timedelta(days=120)

    issue = {
        "repository_pushed_at": date.isoformat()
    }

    result = calculate_repo_activity_score(issue)

    assert result == 0

def test_freshness_score_future_date():
    issue = {
        "updated_at": "2027-01-01T00:00:00Z"
    }

    assert calculate_freshness_score(issue) == 0