from fastapi import FastAPI
import os
from github_utils import clone_repo, list_files, read_file
from agent import analyze_code

app = FastAPI()

@app.get("/load_repo")
def load_repo(repo_url: str):
    path = clone_repo(repo_url)
    files = list_files(path)
    return {"files": files, "cwd": os.getcwd(), "path": path}

@app.get("/analyze")
def analyze(file_path: str):
    code = read_file(file_path)
    result = analyze_code(code)
    return {"analysis": result}