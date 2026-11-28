
from explore import fetch_issues
from matcher import filter_issues

# Step 1: Fetch GitHub issues
issues = fetch_issues()

# Step 2: Filter beginner-friendly issues
good_issues = filter_issues(issues)


# Step 3: Display matching issues
print("\n" + "=" * 55)
print("          FIRSTPR - BEGINNER FRIENDLY ISSUES")
print("=" * 55)

print(f"\nTotal matching issues: {len(good_issues)}")

if not good_issues:
    print("\nNo beginner-friendly issues found.")

else:
    for index, issue in enumerate(good_issues, start=1):
        repository = issue["repository_url"].replace(
            "https://api.github.com/repos/", ""
        )

        print("\n" + "-" * 55)
        print(f"Issue #{index}")
        print("-" * 55)
        print("Title      :", issue["title"])
        print("Repository :", repository)
        print("URL        :", issue["html_url"])

print("\n" + "=" * 55)
print("             END OF RESULTS")
print("=" * 55)










