"""Ḥafṣ nabr: the points left open on the chart, answered by the user on 2026-12-25 (hafs-098 to 100)."""
import json, sys
sys.path.insert(0, "skill/scripts")
from wrap_arabic import wrap_field
D = json.load(open("decks/hafs.json")); C = D["cards"]; S = "nabr-dec25b"
assert not any(c.get("session") == S for c in C), "already written"
base = {k: v for k, v in next(c for c in C if c["id"] == "hafs-095").items() if k not in ("id", "front", "back", "session")}
for i, (f, b) in enumerate([
    ("When you join وَقَالَا الحَمْدُ, “the two said, ‘All praise…’” (27:15), which letter takes the nabr?",
     "The lām of al- (lām al-maʿrifah)"),
    ("Why doesn't the qāf of الحَقّ, “the truth”, take nabr when you stop on it?",
     "It has qalqalah kubrā, the strongest qalqalah"),
    ("When you join ذَاقَا الشَّجَرَةَ, “the two tasted the tree” (7:22), which letter takes the nabr?",
     "The shīn, because the lām of al- merges into it"),
], 98):
    C.append({**base, "front": wrap_field(f), "back": wrap_field(b), "session": S, "id": f"hafs-{i:03d}"})
D["expected_count"] = len(C)
open("decks/hafs.json", "w").write(json.dumps(D, ensure_ascii=False, indent=1) + "\n")
