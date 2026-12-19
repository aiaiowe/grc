"""Consistency checks for the GRC data. Needs Python 3 and PyYAML."""
import datetime
import pathlib
import sys

import yaml

root = pathlib.Path(__file__).resolve().parent.parent
errors = []
today = datetime.date.today()

meta = yaml.safe_load((root / "controls/meta.yaml").read_text())
statuses = {s["key"] for s in meta["statuses"]}
evidence = {e["id"] for e in yaml.safe_load((root / "controls/evidence.yaml").read_text())}

control_ids = set()
for name in ("iso27001", "nist80053", "cyberessentials"):
    data = yaml.safe_load((root / f"controls/{name}.yaml").read_text())
    for group in data["groups"]:
        for c in group["controls"]:
            control_ids.add(c["id"])
            if c["status"] not in statuses:
                errors.append(f"{name} {c['id']}: unknown status {c['status']}")
            for ev in c.get("ev", []):
                if ev not in evidence:
                    errors.append(f"{name} {c['id']}: unknown evidence {ev}")
            if c["status"] in ("evidenced", "self") and not c.get("ev"):
                errors.append(f"{name} {c['id']}: status {c['status']} needs evidence")

nist_ids = {c.replace("(", "-").replace(")", "") for c in control_ids}
for r in yaml.safe_load((root / "risks/register.yaml").read_text()):
    rid = r.get("id", "?")
    for field in ("title", "owner", "risk", "likelihood", "impact", "treatment", "review"):
        if field not in r:
            errors.append(f"{rid}: missing {field}")
    if r.get("treatment") not in ("mitigate", "accept", "avoid", "transfer"):
        errors.append(f"{rid}: bad treatment {r.get('treatment')}")
    review = r.get("review")
    if isinstance(review, datetime.date):
        if review < today:
            errors.append(f"{rid}: review date {review} has passed")
        if (review - today).days > 92:
            errors.append(f"{rid}: review date {review} is more than 90 days ahead")
    rating = r.get("likelihood", 0) * r.get("impact", 0)
    if r.get("treatment") == "accept":
        if not r.get("rationale") or "accepted" not in r:
            errors.append(f"{rid}: an accepted risk needs a rationale and an accepted date")
        if rating >= 10 and isinstance(review, datetime.date) and (review - r["accepted"]).days > 30:
            errors.append(f"{rid}: rating {rating} is high; acceptance may last 30 days at most")
    for a in r.get("affects", []):
        if a not in control_ids and a not in nist_ids:
            errors.append(f"{rid}: affects unknown control {a}")

for e in errors:
    print(e, file=sys.stderr)
print(f"check-data: {len(errors)} problem(s)")
sys.exit(1 if errors else 0)
