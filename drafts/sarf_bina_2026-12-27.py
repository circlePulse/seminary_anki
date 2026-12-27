"""Ṣarf: the māḍī majhūl of bāʿa in full, once the user confirmed their class says biʿna (2026-12-27). Run once."""
import json, re, sys
sys.path.insert(0, "skill/scripts")
from wrap_arabic import wrap_field
D = json.load(open("decks/sarf2.json")); C = D["cards"]; by = {c["id"]: c for c in C}; S = "redo-dec27b"
assert not any(c.get("session") == S for c in C), "already written"
meta = {"tier": 1, "session": S, "science": by["srf-374"]["science"], "tags": list(by["srf-374"]["tags"])}
# the table is laid out like the other conjugation tables (srf-436), with this verb's forms
rows = [["بِيعَ", "بِيعَا", "بِيعُوا"], ["بِيعَتْ", "بِيعَتَا", "بِعْنَ"], ["بِعْتَ", "بِعْتُمَا", "بِعْتُمْ"], ["بِعْتِ", "بِعْتُمَا", "بِعْتُنَّ"], ["بِعْتُ", "بِعْنَا"]]
forms = iter(f for r in rows for f in r)
t = re.sub(r"\{\{c(\d)::(?:<bdi>)?[^}]*?(?:</bdi>)?\}\}", lambda m: "{{c%s::%s}}" % (m[1], next(forms)), by["srf-436" if "زَارَتَا" in by["srf-436"].get("text", "") else "srf-437"]["text"])
assert next(forms, None) is None
t = "<div>The māḍī majhūl of بَاعَ, “it was sold” and so on:</div>" + t[t.index("<table"):]
new = [{"type": "cloze", "text": wrap_field(t), "extra": "", **meta},
       {"type": "basic", "front": wrap_field("From هُنَّ onward, how does the māḍī majhūl of بَاعَ, “he sold”, compare with its active?"),
        "back": wrap_field("They look the same: بِعْنَ is “they (f) sold” or “they (f) were sold”"), **meta}]
n = max(int(i[4:]) for i in by); at = next(i for i, c in enumerate(C) if c["id"] == "srf-385")
for j, c in enumerate(new, 1):
    c["id"] = f"srf-{n + j}"; C.insert(at + j, c)


def rep(cid, a, b):
    x = by[cid]["text"]; assert x.count(a) == 1, (cid, x.count(a)); by[cid]["text"] = x.replace(a, b)


rep("srf-448", "“they (f) measured”, or “measure!” to women", "“they (f) measured”, “they (f) were measured”, or “measure!” to women")
rep("srf-448", "two ṣiyagh at once", "more than one ṣīghah")
x = by["srf-396"]["text"]; r = re.search(r"<tr><th[^>]*>muḍāriʿ, naṣara or ḍaraba", x).start()
P = ' style="padding: 6px 8px"'
by["srf-396"]["text"] = x[:r] + (f"<tr><th{P}>māḍī majhūl, <bdi>هُنَّ</bdi> on, of a yāʾī</th><td{P}><bdi>بُيِعْنَ</bdi></td><td{P}><bdi>بِعْنَ</bdi></td>"
                                f"<td{P}>{{{{c4::naql, then ḥadhf}}}}</td></tr>") + x[r:]
D["expected_count"] = len(C)
open("decks/sarf2.json", "w").write(json.dumps(D, ensure_ascii=False, indent=1) + "\n")
print([c["id"] for c in new], len(C))
