
from fastapi import FastAPI
from explore import fetch_issues

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to FirstPR!"}
@app.get("/issues")
def get_issues():
    issues = fetch_issues()

    return {
        "total": len(issues),
        "issues": issues
    }
