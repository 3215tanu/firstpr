
import json
import httpx
import certifi


def fetch_issues():
    url = "https://api.github.com/search/issues"

    params = {
        "q": 'is:issue is:open no:assignee label:"good first issue",beginner,easy',
        "per_page": 5
    }

    try:
        response = httpx.get(
            url,
            params=params,
            timeout=20,
            verify=certifi.where(),
            trust_env=False
        )

        response.raise_for_status()

    except httpx.ConnectError:
        print("Error: Unable to connect to GitHub.")
        return []

    except httpx.TimeoutException:
        print("Error: Request timed out. Try again.")
        return []

    except httpx.HTTPStatusError as e:
        print("HTTP Error:", e.response.status_code)
        return []

    except httpx.RequestError as e:
        print("Request Error:", e)
        return []

    print("Status Code:", response.status_code)
    print("Response URL:", response.url)

    try:
        data = response.json()
    except ValueError:
        print("Error: Invalid JSON response from GitHub.")
        return []

    with open("sample_issues.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    issues = data.get("items", [])

    repo_cache = {}

    # Fetch repository details
    for issue in issues:
        repo_url = issue["repository_url"]

        if repo_url in repo_cache:
            repo_data = repo_cache[repo_url]

        else:
            try:
                repo_response = httpx.get(
                    repo_url,
                    timeout=20,
                    verify=certifi.where(),
                    trust_env=False
                )

                repo_response.raise_for_status()
                repo_data = repo_response.json()

                repo_cache[repo_url] = repo_data

            except (httpx.RequestError, httpx.HTTPStatusError, ValueError):
                repo_data = {}

        issue["language"] = repo_data.get("language") or "Unknown"
        issue["repository_stars"] = repo_data.get("stargazers_count")
        issue["repository_description"] = repo_data.get("description")
        issue["repository_pushed_at"] = repo_data.get("pushed_at")

    # Print issue details
    for index, issue in enumerate(issues, start=1):
        print("\nIssue:", index)
        print("Title:", issue["title"])
        print("Repository:", issue["repository_url"].replace(
            "https://api.github.com/repos/", ""
        ))
        print("Comments:", issue["comments"])
        print("Stars:", issue.get("repository_stars"))
        print("URL:", issue["html_url"])

    print("\nRemaining API requests:",
          response.headers.get("X-RateLimit-Remaining"))


    return issues
