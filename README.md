# FirstPR – Open-Source Issue Matchmaker

FirstPR is a beginner-friendly web application that helps developers discover open and unassigned GitHub issues based on programming languages and skill levels.

The goal is to make open-source contribution easier by helping developers find suitable issues for their first contribution.

## Features

- Fetch open GitHub issues using the GitHub REST API.
- Identify beginner-friendly issues using GitHub labels.
- Match issues based on Beginner and Intermediate skill levels.
- Calculate a beginner-friendly score for each issue.
- Filter issues by programming language.
- Search issues by title and repository information.
- Sort issues by:
  - Best Match
  - Newest
  - Fewest Comments
- Display repository information, stars, comments, labels, and issue age.
- Store issue information in an SQLite database.
- Display issues through a responsive web interface.
- Handle API and application errors.

## Tech Stack

**Backend**
- Python
- Flask
- HTTPX

**Frontend**
- HTML
- CSS
- JavaScript

**Database**
- SQLite

**API**
- GitHub REST API

## Project Structure

```text
FirstPR/
│
├── static/
│   ├── style.css
│   └── script.js
│
├── templates/
│   └── index.html
│
├── app.py
├── main.py
├── explore.py
├── matcher.py
├── database.py
├── requirements.txt
├── sample_issues.json
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/3215tanu/firstpr.git
```

2. Navigate to the project folder:

```bash
cd firstpr
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment (Windows):

```bash
.venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
python app.py
```

7. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## How It Works

1. Fetches open GitHub issues through the GitHub REST API.
2. Filters issues using beginner-friendly labels.
3. Calculates scores based on issue and repository information.
4. Matches issues according to the selected skill level.
5. Saves issue information in SQLite.
6. Displays matching issues on the frontend.
7. Allows users to search, filter, and sort the results.

## Future Improvements

- Add user authentication and profiles.
- Allow users to save favorite GitHub issues.
- Add more programming language filters.
- Improve issue recommendations based on user preferences.
- Add automated tests.

## Project Status

Core functionality implemented. Flask backend, GitHub API integration, SQLite database, issue matching, search, filtering, sorting, and frontend integration are working.

## Author

**Tanu Tiwari**

GitHub: [3215tanu](https://github.com/3215tanu)

## 📸 Project Preview


![FirstPR Homepage](https://raw.githubusercontent.com/3215tanu/firstpr/main/Screenshot/homepage.png)
