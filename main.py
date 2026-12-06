
from explore import fetch_issues
from matcher import process_issues

# Step 1: Fetch GitHub issues
issues = fetch_issues()

# Step 2: Process issues
filtered_issues = process_issues(
    issues,
    skill_level="intermediate",
    sort_by="best"
)

# Step 3: Display matching issues
print("\n" + "=" * 55)
print("         FIRSTPR - MATCHED GITHUB ISSUES")
print("=" * 55)

print(f"\nTotal matching issues: {len(filtered_issues)}")

if not filtered_issues:
    print("\nNo beginner-friendly issues found.")

else:
    for index, issue in enumerate(filtered_issues, start=1):
        repository = issue["repository_url"].replace(
            "https://api.github.com/repos/", ""
        )

        print("\n" + "-" * 55)
        print(f"Issue #{index}")
        print("-" * 55)
        print("Title      :", issue["title"])
        print("Repository :", repository)
        print("Score      :", issue["beginner_score"])
        print("URL        :", issue["html_url"])
        print("Created At :", issue["created_at"])

print("\n" + "=" * 55)
print("             END OF RESULTS")
print("=" * 55)
