# FirstPR – Open-Source Issue Matchmaker

FirstPR helps developers discover open and unassigned GitHub issues based on programming languages and skill levels.

## Project Goal

Make it easier for beginners and developers to find suitable open-source contribution opportunities and take their first step towards contributing to open-source projects.

## Features

- Fetch open GitHub issues using GitHub REST API.
- Find beginner-friendly issues.
- Filter issues using labels such as `good first issue`, `beginner`, and `easy`.
- Display issue titles, repository names, and URLs.
- Save fetched issue data in a JSON file.
- Handle errors during API requests.

## Tech Stack

- Python
- HTTPX
- GitHub REST API
- JSON

## Project Structure

- `main.py` – Main application file.
- `explore.py` – Fetches issues from GitHub.
- `matcher.py` – Filters beginner-friendly issues.
- `sample_issues.json` – Stores fetched issue data.

## Future Improvements

- Add programming language preferences.
- Add skill-level-based matching.
- Build a web interface using FastAPI and Jinja2.
- Add HTML and CSS for frontend design.

## Project Status

Core issue-fetching and beginner-friendly filtering functionality implemented.