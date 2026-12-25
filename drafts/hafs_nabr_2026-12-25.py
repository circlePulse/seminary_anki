"""Ḥafṣ: nabr, from the user's photographed chart (Notion, Hafs Ijazah › Nabr), 2026-12-25.
  python3 drafts/hafs_nabr_2026-12-25.py OUTDIR    scratch deck in OUTDIR/x/, and the draft report
  python3 drafts/hafs_nabr_2026-12-25.py --write   append to decks/hafs.json (after approval)"""
import json, os, re, sys
sys.path.insert(0, "skill/scripts")
from maps import ul, table, to_md
from wrap_arabic import wrap_field

W, SESSION = sys.argv[1] == "--write", "nabr-dec25"
k = lambda n, s: "{{c%d::%s}}" % (n, s)
D = json.load(open("decks/hafs.json"))
if any(c.get("session") == SESSION for c in D["cards"]):
    sys.exit("already written")
NEW = []


def add(card, group, big=False):
    for f in ("front", "back", "term", "meaning", "text"):
        if f in card:
            card[f] = wrap_field(card[f])
    card.update(science="Ḥafṣ › Big picture" if big else "تَجْوِيد", tier=1, session=SESSION,
                tags=["hafs", "hafs-nabr"] + (["hafs-overview"] if big else []), source="Ḥafṣ ijāzah — nabr chart, 2026-12-25")
    NEW.append((group, card, big))


B = lambda g, f, b: add({"type": "basic", "front": f, "back": b}, g)
T = lambda g, t, m: add({"type": "bidir", "term": f'<div class="arabic">{t}</div>', "meaning": m}, g)
C = lambda g, t, big=False: add({"type": "cloze", "text": t, "extra": ""}, g, big)

g = "Terms"
T(g, "النَّبْر", "extra pressure on a syllable or a letter, so that it sounds slightly louder than the letters next to it")
B(g, "In the language, before it was a tajwīd term, what does nabr mean?", "Raising the voice")
B(g, "How is the word minbar connected to nabr?", "Both are about being raised: nabr raises the voice, and the minbar is raised high")
T(g, "حال الوَقْف", "when stopping on a word")
T(g, "حال الوَصْل", "when joining a word to the next one")
T(g, "المَدّ اللازِم الكَلِمِيّ المُثَقَّل", "a madd letter followed by a letter with a shaddah in the same word, as in الضَّالِّين")
B(g, "Which phrase gathers the five qalqalah letters?", "قُطْبُ جَدٍّ")

g = "The whole picture"
C(g, "<div>Where nabr happens in the Qur'an:</div>" + ul(
    ("only when stopping:", [k(1, "a letter with a shaddah at the end of the word") + ": مُسْتَقَرّ",
                             k(2, "a hamzah at the end of the word, after a madd or līn letter") + ": السَّمَاء"]),
    ("both stopping and joining:", [k(3, "a wāw or yāʾ with a shaddah") + ": السَّيَّارَة",
                                    k(4, "madd lāzim kalimī muthaqqal") + ": الحَاقَّة"]),
    ("only when joining:", [k(5, "a līn wāw merging into a voweled wāw") + ": اتَّقَوا وَّءَامَنُوا",
                            k(6, "certain places where the alif of the dual drops") + ": وَقَالَا الحَمْدُ"])), big=True)
C(g, "<div>Where nabr would be expected, but there is none:</div>" + ul(
    k(1, "a final qalqalah letter with a shaddah, unless a madd lāzim comes before it") + ": الحَقّ",
    k(2, "a nūn or mīm with a shaddah, at the end of a word or after a madd letter") + ": لٰكِنّ",
    k(3, "a dual that can't be mistaken for the singular") + ": دَعَوَا اللَّهَ رَبَّهُمَا"), big=True)
C(g, "<div>When does each one take nabr?</div>" + table(
    ["", "nabr"],
    ["أَضَلّ", k(1, "only when stopping: a final shaddah")],
    ["النَّبِيّ", k(2, "both: a yāʾ with a shaddah")],
    ["الحَجّ", k(3, "never: a final qalqalah letter, with no madd lāzim before it")],
    ["شَيْء", k(4, "only when stopping: a hamzah after a līn letter")],
    ["الدَّوَابّ", k(5, "both: madd lāzim, so its qalqalah letter keeps the nabr")],
    ["اليَمّ", k(6, "never: it has a ghunnah")],
    ["ذَاقَا الشَّجَرَةَ", k(7, "only when joining: the alif of the dual drops")],
    ["الضَّالِّين", k(8, "both: madd lāzim")]), big=True)

g = "Why there is nabr"
C(g, "Stopping on مُسْتَقَرّ, “settled”, you give its rāʾ nabr so that " + k(1, "no letter drops out of the recitation")
  + ", and so the listener knows that " + k(2, "it would weigh two letters if you joined it on") + ".")
B(g, "Why does the hamzah of السَّمَاء, “the sky”, need nabr when you stop on it?",
  "It could be lost after the mouth has been busy with the madd letter")
C(g, "<div>Why a wāw or yāʾ with a shaddah, as in عَدُوّ, “an enemy”, takes nabr:</div>" + ul(
    k(1, "lengthening it would take the shaddah away, and so drop a letter"),
    k(2, "it could be confused with a madd or līn letter"),
    k(3, "the pressure shortens the letter's time, so the listener knows there is no madd")))
C(g, "<div>Why the lām of الضَّالِّين, “those astray”, takes nabr:</div>" + ul(
    k(1, "its merged sākin letter could come out weak after the mouth has been busy with the madd"),
    k(2, "the listener should know that it is really two letters")))
B(g, "In اتَّقَوا وَّءَامَنُوا (5:93), what could happen if the merged wāw had no nabr?", "A stretched līn letter would appear")
C(g, "<div>Why there is nabr when you join وَقَالَا الحَمْدُ, “the two said, ‘All praise…’” (27:15):</div>" + ul(
    k(1, "without it, the pronoun would seem to refer to one person"),
    "it tells the listener that " + k(2, "the alif of the dual has dropped") + ", to keep two sākin letters from meeting"))

g = "Why there is none"
B(g, "Why doesn't a nūn or mīm with a shaddah need nabr?", "It has a ghunnah, and the ghunnah does the job of nabr")
B(g, "In الطَّامَّة, “the great calamity”, what do you give the mīm instead of nabr?", "Its ghunnah at the fullest level")
B(g, "The alif of the dual drops in دَعَوَا اللَّهَ رَبَّهُمَا (7:189). Why is there no nabr?",
  "This dual, دَعَوَا, can't be mistaken for its singular, دَعَا")

n = max(int(c["id"][5:]) for c in D["cards"])
for _, c, _ in NEW:
    n += 1; c["id"] = f"hafs-{n:03d}"
D["cards"] += [c for _, c, _ in NEW]
D["expected_count"] = len(D["cards"])
out = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
nc = lambda c: len(set(re.findall(r"\{\{c(\d+)::", c["text"]))) if c["type"] == "cloze" else 2 if c["type"] == "bidir" else 1
print(len(NEW), "notes,", sum(nc(c) for _, c, _ in NEW), "cards")
if W:
    open("decks/hafs.json", "w").write(out); sys.exit()
os.makedirs(f"{sys.argv[1]}/x", exist_ok=True)
open(f"{sys.argv[1]}/x/hafs.json", "w").write(out)
show = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip().replace(" ,", ",").replace(" ،", "،")
R, last = ["# Draft: Ḥafṣ, nabr (2026-12-25)", "", "Status: **draft, awaiting approval.**", "",
           f"**{len(NEW)} notes, {sum(nc(c) for _, c, _ in NEW)} cards**, from the English chart. The square brackets are blanks: "
           "one card each, with the rest showing.", ""], None
for g, c, big in NEW:
    if g != last:
        R += ["", f"## {g}", ""]; last = g
    tag = f"- **{c['id']}**" + (" **[big picture]**" if big else "")
    if c["type"] == "basic": R.append(f"{tag}: {show(c['front'])} → {show(c['back'])}")
    elif c["type"] == "bidir": R.append(f"{tag} (both ways): {show(c['term'])} ↔ {show(c['meaning'])}")
    elif "<ul" in c["text"] or "<table" in c["text"]: R += ["", f"{tag}:", ""] + to_md(c["text"]) + [""]
    else: R.append(f"{tag}: " + re.sub(r"\{\{c\d+::(.*?)\}\}", r"[\1]", show(c["text"])))
open("drafts/draft_2026-12-25_hafs_nabr.md", "w").write("\n".join(R) + "\n")
