from datetime import datetime, timezone

def process_issues(issues, skill_level="beginner", sort_by="best"):

    filtered_issues = filter_issues(issues)

    if skill_level == "beginner":

        filtered_issues = [
            issue for issue in filtered_issues
            if issue["beginner_score"] >= 40
        ]

    elif skill_level == "intermediate":

        for issue in filtered_issues:

            issue["beginner_score"] = calculate_total_score(issue)

            if 6 <= issue.get("comments", 0) <= 15:
                issue["beginner_score"] = min(
                    issue["beginner_score"] + 5, 100
                )

        filtered_issues = [
            issue for issue in filtered_issues
            if issue["beginner_score"] >= 25
        ]

    if sort_by == "best":

        filtered_issues.sort(
            key=lambda issue: (
                issue["beginner_score"],
                issue.get("updated_at") or ""
            ),
            reverse=True
        )

    elif sort_by == "newest":

        filtered_issues.sort(
            key=lambda issue: issue.get("created_at") or "",
            reverse=True
        )

    elif sort_by == "fewest_comments":

        filtered_issues.sort(
            key=lambda issue: (
                issue.get("comments") or 0,
                -issue["beginner_score"]
            )
        )

    return filtered_issues

def get_label_names(issue):
    labels = issue.get("labels", [])

    label_names = []

    for label in labels:
        label_names.append(label.get("name", "").lower())

    return label_names


def is_good_first_issue(issue):
    label_names = get_label_names(issue)

    beginner_labels = ["good first issue", "help wanted"]

    for label in beginner_labels:
        if label in label_names:
            return True

    return False


def calculate_beginner_score(issue):
    score = 0

    label_names = get_label_names(issue)

    if "good first issue" in label_names:
        score += 30

    elif "help wanted" in label_names:
        score += 15

    return score

def calculate_freshness_score(issue):
    updated_at = issue.get("updated_at")

    if not updated_at:
        return 0

    try:
        updated_date = datetime.fromisoformat(
            updated_at.replace("Z", "+00:00")
        )

        current_date = datetime.now(timezone.utc)

        days = (current_date - updated_date).days

        if days < 0:
            return 0

        if days <= 7:
            return 20

        elif days <= 30:
            return 15

        elif days <= 90:
            return 8

        else:
            return 0

    except (ValueError, TypeError):
        return 0


def calculate_comments_score(issue):
    comments = issue.get("comments")

    if comments is None:
        return 0

    if comments == 0:
        return 10

    elif comments <= 5:
        return 15

    elif comments <= 10:
        return 8

    else:
        return 0

def calculate_stars_score(issue):
    stars = issue.get("repository_stars")

    if stars is None:
        return 0

    if 100 <= stars <= 20000:
        return 15

    elif 20000 < stars <= 50000:
        return 8

    elif stars < 100:
        return 5

    else:
        return 0

def calculate_clarity_score(issue):
    body = issue.get("body") or ""
    body_length = len(body)

    if 100 <= body_length <= 2000:
        return 10

    elif 20 <= body_length <= 99:
        return 4

    else:
        return 0

def calculate_description_score(issue):
    description = issue.get("repository_description")

    if description:
        return 5

    return 0

def calculate_repo_activity_score(issue):
    pushed_at = issue.get("repository_pushed_at")

    if not pushed_at:
        return 0

    try:
        pushed_date = datetime.fromisoformat(
            pushed_at.replace("Z", "+00:00")
        )

        current_date = datetime.now(timezone.utc)

        days = (current_date - pushed_date).days

        if 0 <= days <= 90:
            return 5

        return 0

    except (ValueError, TypeError):
        return 0   

def calculate_total_score(issue):
    score = 0

    score += calculate_beginner_score(issue)
    score += calculate_freshness_score(issue)
    score += calculate_comments_score(issue)
    score += calculate_stars_score(issue)
    score += calculate_clarity_score(issue)
    score += calculate_description_score(issue)
    score += calculate_repo_activity_score(issue)

    return min(score, 100)

def filter_issues(issues):
    good_issues = []
    seen_urls = set()

    for issue in issues:
        if is_good_first_issue(issue):
            issue_url = issue.get("html_url")

            if issue_url and issue_url not in seen_urls:
                issue["beginner_score"] = calculate_total_score(issue)
                good_issues.append(issue)
                seen_urls.add(issue_url)

    return good_issues
