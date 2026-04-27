import git
import os

def clone_repo(repo_url, path="repo"):
    if not os.path.exists(path):
        git.Repo.clone_from(repo_url, path)
    return path

def list_files(repo_path):
    file_list = []
    for root, dirs, files in os.walk(repo_path):
        for file in files:
            file_list.append(os.path.join(root, file))
    return file_list

def read_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()