"""Discover entry-level technical jobs in India. Only public listings go to stdout."""
import concurrent.futures
import html
import json
import re
import sys
import urllib.request
from urllib.parse import urlsplit

GREENHOUSE = "stripe razorpay postman rubrik twilio elastic cloudflare mongodb databricks okta phonepe".split()
LEVER = "trackmind meeshotechnologies browserstack".split()
INDIA = r"\b(india|hyderabad|bengaluru|bangalore|chennai|pune|gurugram|gurgaon|noida|delhi|mumbai|kochi|kolkata|ahmedabad)\b"
TECH = r"\b(software|developer|python|frontend|backend|full[ -]?stack|web development|qa|sdet|quality assurance|test engineer|machine learning|ai engineer|data (analyst|scientist|engineer)|programmer|application development|systems? engineer|engineer trainee)\b"
ENTRY = r"\b(junior|associate|trainee|graduate|entry[ -]level|fresher|intern(ship)?|apprentice|engineer (i|1)|sde[ -]?(i|1))\b"
SENIOR = r"\b(sr|senior|staff|principal|lead|manager|director|architect|ii|iii|iv|sales|marketing|recruiter|non[ -]technical)\b"

def matches(title, location, description):
    t, loc, d = (s.lower() for s in (title, location, description))
    if not re.search(INDIA, loc) or re.search(r"\bindiana\b", loc):
        return False
    if not re.search(TECH, t) or re.search(SENIOR, t):
        return False
    return bool(re.search(ENTRY, t) or re.search(
        r"\b(freshers?|new grad(uates?)?|entry[ -]level|0\s*(?:to|[-–])\s*[123]\s*years?)\b", d))

def board(name):
    gh = name in GREENHOUSE
    url = (f"https://boards-api.greenhouse.io/v1/boards/{name}/jobs?content=true"
           if gh else f"https://api.lever.co/v0/postings/{name}?mode=json")
    with urllib.request.urlopen(url, timeout=20) as response:
        data = json.load(response)
    rows = data["jobs"] if gh else data
    results = []
    for row in rows:
        title = row["title" if gh else "text"]
        location = (row["location"]["name"] if gh else row["categories"].get("location")) or ""
        body = re.sub("<[^>]*>", " ", html.unescape(row.get("content" if gh else "descriptionPlain") or ""))
        link = row["absolute_url" if gh else "hostedUrl"]
        if urlsplit(link).scheme == "https" and matches(title, location, body):
            results.append(dict(key=f"{name}:{row['id']}", title=title, location=location, url=link))
    return results

def shortlist(rows, seen):
    unique = {r["key"]: r for r in rows if r["key"] not in seen}
    return sorted(unique.values(), key=lambda r: ("hyderabad" not in r["location"].lower(), r["key"]))

def main():
    seen = set(json.load(open(sys.argv[1], encoding="utf8"))) if len(sys.argv) > 1 else set()
    rows, checked = [], []
    with concurrent.futures.ThreadPoolExecutor(5) as pool:
        tasks = {pool.submit(board, name): name for name in GREENHOUSE + LEVER}
        for task in concurrent.futures.as_completed(tasks):
            try:
                rows.extend(task.result())
                checked.append(tasks[task])
            except Exception as exc:
                print(tasks[task], str(exc)[:120], file=sys.stderr)
    if not checked:
        raise SystemExit("No job boards responded")
    print(json.dumps({"checked": sorted(checked), "jobs": shortlist(rows, seen)}, indent=2))

if __name__ == "__main__":
    main()
