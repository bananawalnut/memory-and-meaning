"""Load instructor-authored contexts. The target concepts are deliberately easy."""
import csv
import re
from itertools import combinations
from pathlib import Path

path = Path(__file__).with_name("pilot.tsv")
with path.open(encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file, delimiter="\t"))
assert len(rows) == len({row["id"] for row in rows}) == 12
for row in rows:
    assert all(row.values())
    assert re.findall(r"[a-z]+", row["text"].lower()).count(row["lemma"]) == 1
train = [r for r in rows if r["lemma"] != "bank"]
test = [r for r in rows if r["lemma"] == "bank"]
for key in ["id", "lemma", "family"]:
    assert {r[key] for r in train}.isdisjoint({r[key] for r in test})
for name, group in [("train",train), ("held",test)]:
    pairs = [(a,b) for a,b in combinations(group,2) if a["lemma"]==b["lemma"]]
    agreements = sum(a["sense"] == b["sense"] for a,b in pairs)
    print(name,len(group),"contexts",len(pairs),"pairs",agreements,"same sense")
