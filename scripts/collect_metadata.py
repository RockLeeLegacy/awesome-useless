"""Collect public GitHub metadata without executing upstream code."""
import argparse
import datetime
import json
import os
import urllib.request
import urllib.error
from pathlib import Path
if __package__:
    from .research import ROOT, validate
else:
    from research import ROOT, validate

def collect(repo):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "awesome-useless", "X-GitHub-Api-Version": "2022-11-28"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request("https://api.github.com/repos/" + repo, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as response:
        raw = json.load(response)
    if raw["full_name"].lower() != repo.lower():
        raise ValueError("Repository identity changed")
    return {"repository": repo, "observed_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "stars": raw["stargazers_count"], "forks": raw["forks_count"],
            "language": raw["language"], "license": (raw.get("license") or {}).get("spdx_id"),
            "archived": raw["archived"], "disabled": raw["disabled"],
            "pushed_at": raw["pushed_at"], "default_branch": raw["default_branch"]}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "data/metadata.json")
    args = parser.parse_args()
    data = json.loads((ROOT / "data/projects.json").read_text(encoding="utf-8"))
    validate(data)
    records, errors = [], []
    for project in data["projects"]:
        repo = project["repository"]
        try:
            records.append(collect(repo))
        except (OSError, ValueError, KeyError) as exc:
            errors.append({"repository": repo, "error": str(exc)})
            if isinstance(exc, urllib.error.HTTPError) and exc.code in (403, 429):
                break
    args.output.write_text(json.dumps({"records": records, "errors": errors}, indent=2) + "\n", encoding="utf-8")
    print(f"Collected {len(records)}/{len(data['projects'])} repositories")
    if errors:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
