
import json

with open("sample_issues.json", "r", encoding="utf-8") as file:
    data = json.load(file)

issues = data.get("items", [])

print("Total issues fetched:", len(issues))

if issues:
    print("\nFirst issue title:", issues[0]["title"])
    print("First issue labels:", issues[0]["labels"])

def get_label_names(issue):
    labels = issue.get("labels", [])

    label_names = []

    for label in labels:
        label_names.append(label["name"].lower())

    return label_names

if issues:
    print("\nFirst issue label names:", get_label_names(issues[0]))
else:
    print("No issues found.")


def is_good_first_issue(issue):
    label_names = get_label_names(issue)

    beginner_labels = ["good first issue", "beginner", "easy"]

    for label in beginner_labels:
        if label in label_names:
            return True

    return False

print("\nIs first issue good for beginners?",
      is_good_first_issue(issues[0]))

good_issues = []

for issue in issues:
    if is_good_first_issue(issue):
        good_issues.append(issue)

print("\nTotal beginner-friendly issues:", len(good_issues))

for issue in good_issues:
    print("\nTitle:", issue["title"])
    print("URL:", issue["html_url"])
 