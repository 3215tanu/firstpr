
def get_label_names(issue):
    labels = issue.get("labels", [])

    label_names = []

    for label in labels:
        label_names.append(label["name"].lower())

    return label_names


def is_good_first_issue(issue):
    label_names = get_label_names(issue)

    beginner_labels = ["good first issue", "beginner", "easy"]

    for label in beginner_labels:
        if label in label_names:
            return True

    return False


def filter_issues(issues):
    good_issues = []
    seen_urls = set()

    for issue in issues:
        if is_good_first_issue(issue):
            issue_url = issue.get("html_url")

            if issue_url and issue_url not in seen_urls:
                good_issues.append(issue)
                seen_urls.add(issue_url)

    return good_issues