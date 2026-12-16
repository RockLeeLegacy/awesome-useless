"""Validate the candidate database and generate its Markdown ledger."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("repository", "url", "author", "category", "behavior", "license_evidence", "integration_idea", "observed_on", "status", "stars", "forks", "language", "license", "dependencies", "maintenance", "reuse_eligibility", "skills_idea", "scores")
SCORES = {"uselessness", "creativity", "absurdity", "overengineering", "popularity", "mcp_potential"}

def validate(data):
    if data["schema_version"] != 1 or data["target"] != 50:
        raise ValueError("Unsupported schema or target")
    seen = set()
    for p in data["projects"]:
        if set(p) != set(FIELDS):
            raise ValueError("Invalid project fields")
        repo = p["repository"]
        if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo) or repo.lower() in seen:
            raise ValueError("Invalid or duplicate repository: " + repo)
        seen.add(repo.lower())
        if p["url"] != "https://github.com/" + repo or p["author"] != repo.split("/")[0]:
            raise ValueError("Repository identity mismatch")
        if p["status"] not in ("candidate", "verified"):
            raise ValueError("Invalid status")
        for field in ("stars", "forks"):
            if p[field] is not None and (type(p[field]) is not int or p[field] < 0):
                raise ValueError("Invalid " + field)
        scores = p["scores"]
        if scores is not None and (set(scores) != SCORES or any(type(v) is not int or not 1 <= v <= 10 for v in scores.values())):
            raise ValueError("Invalid scores")
        if p["status"] == "verified" and any(p[k] is None for k in FIELDS):
            raise ValueError("Incomplete verified project")

def cell(value):
    return str(value).replace("|", "&#124;").replace("\n", " ").replace("\r", " ")

def render(data):
    lines = ["# Research ledger", "", "Generated from projects.json. Candidate entries are not final rankings.", "", "| Repository | Category | Documented behavior | License evidence | Integration idea |", "| --- | --- | --- | --- | --- |"]
    for p in data["projects"]:
        values = [f"[{p['repository']}]({p['url']})", p["category"], p["behavior"], p["license_evidence"], p["integration_idea"]]
        lines.append("| " + " | ".join(map(cell, values)) + " |")
    lines += ["", *[n + "\n" for n in data["notes"]], "## Progress", "", f"- Documented candidates: {len(data['projects'])}/{data['target']}.", f"- Fully verified entries: {sum(p['status'] == 'verified' for p in data['projects'])}/{data['target']}."]
    return "\n".join(lines) + "\n"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = json.loads((ROOT / "data/projects.json").read_text(encoding="utf-8"))
    validate(data)
    path = ROOT / "data/research.md"
    output = render(data)
    if args.check:
        if path.read_text(encoding="utf-8") != output:
            raise SystemExit("Ledger out of date; regenerate it.")
    else:
        path.write_text(output, encoding="utf-8")
    print("Validated", len(data["projects"]), "projects")

if __name__ == "__main__":
    main()
