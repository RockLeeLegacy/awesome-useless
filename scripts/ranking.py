"""Print the editorial ranking only after the collection passes review."""
import json

if __package__:
    from .research import ROOT, validate
else:
    from research import ROOT, validate

WEIGHTS = dict(uselessness=50, creativity=15, absurdity=15,
               overengineering=10, popularity=5, mcp_potential=5)


def rank(data):
    validate(data)
    projects = data["projects"]
    if len(projects) != data["target"] or any(
        p["status"] != "verified" or any(
            isinstance(v, str) and not v.strip() for v in p.values()
        ) for p in projects
    ):
        raise ValueError("Ranking pending. Complete all 50 reviews first.")

    def key(p):
        scores = p["scores"]
        total = sum(scores[k] * weight for k, weight in WEIGHTS.items())
        return -total, -scores["uselessness"], -scores["absurdity"], p["repository"]

    return [(p["repository"], -key(p)[0] / 100) for p in sorted(projects, key=key)]


if __name__ == "__main__":
    try:
        results = rank(json.loads((ROOT / "data/projects.json").read_text(encoding="utf-8")))
    except ValueError as exc:
        raise SystemExit(str(exc))
    for position, (name, score) in enumerate(results, 1):
        print(f"{position:2}. {name}  {score:.2f}/10")
