"""Check data/records.csv against data/schema.json and the METHOD.md selection rules.

Run from the repository root:  python3 tools/validate.py
Exits non-zero if any check fails. Standard library only.
"""
import csv
import json
import pathlib
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
schema = json.loads((ROOT / "data/schema.json").read_text())
fields = schema["fields"]
sep = schema["multi_value_separator"]
rows = list(csv.DictReader((ROOT / "data/records.csv").open()))
errors, notes = [], []

CODED = ["f1_position", "f2_discretion", "f3_reversibility", "f3_bearer",
         "f3_awareness", "f4_failure_mode", "f5_reach_failure", "f6_intervention_layer"]
MAX_VALUES = {"one": 1, "one_or_two": 2, "many": 99}

for r in rows:
    rid = r["record_id"]
    for k in CODED:
        vals = r[k].split(sep)
        limit = MAX_VALUES[fields[k]["cardinality"]]
        if len(vals) > limit:
            errors.append(f"{rid} {k}: {len(vals)} values, at most {limit} allowed")
        for v in vals:
            if v not in fields[k]["values"] and v != "unresolved":
                errors.append(f"{rid} {k}: '{v}' is not a permitted value")
    flag = r["model_performed_as_designed"]
    if flag not in fields["model_performed_as_designed"]["values"]:
        errors.append(f"{rid}: model_performed_as_designed '{flag}' not permitted")
    f4 = r["f4_failure_mode"].split(sep)
    if flag == "TRUE" and ({"false positive", "false negative"} & set(f4)):
        errors.append(f"{rid}: flag TRUE but F4 records a malfunction")
    if r["source_tier"] not in fields["source_tier"]["values"]:
        errors.append(f"{rid}: source tier '{r['source_tier']}' not permitted")
    if not list((ROOT / "records").glob(f"{rid}-*.md")):
        errors.append(f"{rid}: no record file in records/")
    if not (ROOT / "requests" / f"{rid}.md").exists():
        errors.append(f"{rid}: no request file in requests/")

# Spread rule (METHOD.md §2): no more than one third share a first F1 value or a sector.
n = len(rows)
for label, key in [("sector", lambda r: r["sector"]),
                   ("first F1 value", lambda r: r["f1_position"].split(sep)[0])]:
    for value, count in Counter(key(r) for r in rows).items():
        if count * 3 > n:
            errors.append(f"spread rule: {count} of {n} records share {label} '{value}'")

# Disconfirmation rule (METHOD.md §2): reported, not enforced, until the dataset is larger.
if not any(r["f4_failure_mode"].split(sep)[0] == "absence" for r in rows):
    notes.append("disconfirmation rule: no record yet has `absence` as its primary F4 value")
if not any("model" in r["f6_intervention_layer"].split(sep) for r in rows):
    notes.append("disconfirmation rule: no record yet has `model` in F6")
if not any("reached" in r["f5_reach_failure"].split(sep) for r in rows):
    notes.append("disconfirmation rule: no record yet records law reaching (`reached`)")

dist = Counter(r["model_performed_as_designed"] for r in rows)
print(f"{n} records · model_performed_as_designed: " +
      ", ".join(f"{k} {v}" for k, v in sorted(dist.items())))
for m in notes:
    print("note:", m)
for e in errors:
    print("FAIL:", e)
print("OK" if not errors else f"{len(errors)} problem(s)")
sys.exit(1 if errors else 0)
