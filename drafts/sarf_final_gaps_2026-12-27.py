"""Ṣarf: five cards for the gaps the user's own answers to the Fall 2026 final showed (approved in chat, 2026-12-27). Run once."""
import json, sys
sys.path.insert(0, "skill/scripts")
from wrap_arabic import wrap_field
D = json.load(open("decks/sarf2.json")); C = D["cards"]; by = {c["id"]: c for c in C}; S = "final-dec27"
assert not any(c.get("session") == S for c in C), "already written"
NEW = [  # after, section taken from, front, back
 ("srf-406", "srf-127", "A muḍāriʿ starts with a ḍammah. How do you tell whether it is maʿlūm or majhūl?",
  "By the vowel before the last root letter: a kasrah is maʿlūm, as in يُعَلِّمُ, and a fatḥah is majhūl, as in يُعَلَّمُ"),
 ("srf-415", "srf-210", "Why do مَدَّ, “he stretched”, and قُلْ, “say”, still have three root letters?",
  "مَدَّ doubles its last one (م د د), and قُلْ has dropped its wāw (ق و ل)"),
 ("srf-460", "srf-374", "How do you recognise the māḍī majhūl of an ajwaf?", "It has a yāʾ where the active has an alif: قِيلَ, أُجِيبَ"),
 ("+", "srf-374", "The weak letter in سِيقَ, “he was driven”, looks like a yāʾ. How do you find the real root letter?",
  "From the muḍāriʿ: يَسُوقُ shows that it is a wāw"),
 ("srf-442", "srf-442", "What shows the voice of تُجِيبُ and تُجَابُ?", "The weak letter: with a yāʾ it is maʿlūm, and with an alif it is majhūl"),
]
n = max(int(i[4:]) for i in by); last = None
for at, sec, f, b in NEW:
    n += 1; s = by[sec]; title = s["science"]
    if "Big picture" in title: title = by["srf-441"]["science"]
    c = {"type": "basic", "front": wrap_field(f), "back": wrap_field(b), "tier": 1, "session": S, "science": title,
         "tags": [t for t in s["tags"] if t != "sarf-overview"] + ["sarf-final"], "id": f"srf-{n}"}
    C.insert(next(i for i, x in enumerate(C) if x["id"] == (last if at == "+" else at)) + 1, c); last = c["id"]
D["expected_count"] = len(C)
open("decks/sarf2.json", "w").write(json.dumps(D, ensure_ascii=False, indent=1) + "\n"); print(len(C), n)
