import json
import httpx
import certifi

url = "https://api.github.com/search/issues"

params = {
    
"q": 'is:issue is:open no:assignee label:"good first issue",beginner,easy',
    "per_page": 5
}

response = httpx.get(
    url,
    params=params,
    timeout=20,
    verify=certifi.where(),
    trust_env=False
)

print("Status Code:", response.status_code)
print("Response URL:", response.url)

data = response.json()
with open("sample_issues.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)

issues = data.get("items", [])

for index, issue in enumerate(issues, start=1):
    print("\nIssue:", index)
    print("Title:", issue["title"])
    print("Repository:", issue["repository_url"].replace(
        "https://api.github.com/repos/", ""
    ))
    print("Comments:", issue["comments"])
    print("URL:", issue["html_url"])

print("\nRemaining API requests:",
      response.headers.get("X-RateLimit-Remaining"))
for index, issue in enumerate(issues, start=1):
    print("\nIssue:", index)
    print("Title:", issue["title"])
    print("Comments:", issue["comments"])


