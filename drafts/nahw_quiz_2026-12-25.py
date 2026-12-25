"""Seven Tasheel chapter 2 cards from the gaps the user's chapter 2 quiz showed (approved in chat, 2026-12-25).
Usage: python3 drafts/nahw_quiz_2026-12-25.py OUTDIR | --write"""
import json, os, sys
S = "quiz-dec25"
Q, D, I, E = (("Naḥw › 11 · Three questions for any word", "nahw-questions"),
    ("Naḥw › 16 · Mabnī isms: pronouns", "nahw-damair"), ("Naḥw › 18 · Mabnī isms: pointing isms", "nahw-ishara"),
    ("Naḥw › 23 · How each muʿrab ism shows its state", "nahw-endings"))
b = lambda s: f"<bdi>{s}</bdi>"
def basic(after, sec, front, back): return after, {"type": "basic", "front": front, "back": back, **meta(sec)}
def cloze(after, sec, text): return after, {"type": "cloze", "text": text, "extra": "", **meta(sec)}
def meta(sec): return {"science": sec[0], "tags": ["nahw", "nahw-ch2", sec[1], "nahw-quiz"], "tier": 1, "session": S}
NEW = [
 basic("nhw-380", Q, "A word's state gives you the vowel of its sign. What does its ending tell you?",
       "Only whether that vowel is visible or hidden"),
 cloze("nhw-421", D, "The two types of visible pronoun (ḍamīr bāriz): {{c1::munfaṣil, standing alone}}, and {{c2::muttaṣil, attached to a word}}."),
 basic("nhw-448", I, f"Why is {b('ذَانِكَ')} written with a full alif, when {b('ذٰلِكَ')} has only a dagger alif?",
       "Its alif is the dual's sign of rafʿ, and that is always written in full"),
 basic("nhw-576", E, f"How do you describe {b('الفَتَى')} in {b('رَأَيْتُ الفَتَى')}, “I saw the young man”?",
       "Manṣūb with a hidden fatḥah: an alif can't carry any vowel"),
 basic("nhw-580", E, f"How do you describe {b('القَاضِي')} in {b('جَاءَ القَاضِي')}, “the judge came”?",
       "Marfūʿ with a hidden ḍammah: it is too heavy on the yāʾ"),
 basic("+", E, f"How do you describe {b('القَاضِيَ')} in {b('رَأَيْتُ القَاضِيَ')}, “I saw the judge”?",
       "Manṣūb with a visible fatḥah: it is light enough for the yāʾ"),
 basic("+", E, f"How do you describe {b('قَاضٍ')} in {b('مَرَرْتُ بِقَاضٍ')}, “I passed by a judge”?",
       f"Majrūr with a hidden kasrah, on the yāʾ that dropped. The kasrah you see belongs to the ḍād: it is there in {b('جَاءَ قَاضٍ')} too"),
]
RAW = open("decks/nahw2.json").read(); TAIL = "\n" if RAW.endswith("\n") else ""
d = json.loads(RAW); cards = d["cards"]
assert not any(c.get("session") == S for c in cards), "already written"
n = max(int(c["id"][4:]) for c in cards); last = None
for after, c in NEW:
    n += 1; c["id"] = f"nhw-{n}"
    at = last if after == "+" else after
    cards.insert(next(i for i, x in enumerate(cards) if x["id"] == at) + 1, c); last = c["id"]
out = "decks/nahw2.json" if sys.argv[1] == "--write" else os.path.join(sys.argv[1], "nahw2.json")
d["expected_count"] = len(cards)
with open(out, "w") as f: f.write(json.dumps(d, ensure_ascii=False, indent=1) + TAIL)
print(out, len(cards), n)
