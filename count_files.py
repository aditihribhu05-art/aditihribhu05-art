import os
import re
import urllib.request
import json

USERNAME = "aditihribhu05-art"
REPOS = ["TRISHUL", "MAYA"]
TOKEN = os.environ.get("GH_TOKEN")

EXTENSIONS = {
    "C": (".c",),
    "C++": (".cpp", ".cxx", ".cc"),
    "Java": (".java",),
    "Python": (".py",),
    "HTML": (".html", ".htm"),
    "CSS": (".css",),
    "JavaScript": (".js",)
}

counts = {lang: 0 for lang in EXTENSIONS}

def get_repo_tree(repo):
    for branch in ["main", "master"]:
        url = f"https://api.github.com/repos/{USERNAME}/{repo}/git/trees/{branch}?recursive=1"
        req = urllib.request.Request(url)
        if TOKEN:
            req.add_header("Authorization", f"token {TOKEN}")
        try:
            with urllib.request.urlopen(req) as res:
                return json.loads(res.read().decode()).get("tree", [])
        except Exception:
            continue
    return []

for repo in REPOS:
    for item in get_repo_tree(repo):
        if item.get("type") == "blob":
            path = item.get("path", "").lower()
            for lang, exts in EXTENSIONS.items():
                if path.endswith(exts):
                    counts[lang] += 1

table = "| Language | Total Files |\n| :--- | :---: |\n"
for lang, total in counts.items():
    table += f"| **{lang}** | {total} |\n"

with open("README.md", "r", encoding="utf-8") as f:
    content = f.read()

new_content = re.sub(
    r"<!-- START_COUNT -->.*?<!-- END_COUNT -->",
    f"<!-- START_COUNT -->\n{table}<!-- END_COUNT -->",
    content,
    flags=re.DOTALL
)

with open("README.md", "w", encoding="utf-8") as f:
    f.write(new_content)
