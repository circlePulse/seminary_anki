"""Ṣarf: the mithāl yāʾī and the ajwaf, from the notes of 2026-11-27 (the 11/10 class recording).
  python3 drafts/ajwaf_2026-11-27.py OUTDIR    scratch deck in OUTDIR/x/sarf2.json, and the draft report
  python3 drafts/ajwaf_2026-11-27.py --write   append to decks/sarf2.json (after approval; refuses twice)
New ids are appended (srf-372 on). The big-picture tree srf-331 gains its wāwī and yāʾī examples in place."""
import json, os, re, sys
sys.path.insert(0, "skill/scripts")
from maps import table, to_md
from wrap_arabic import wrap_field

W = sys.argv[1] == "--write"
bd = lambda s: f"<bdi>{s}</bdi>"
k = lambda n, s: "{{c%d::%s}}" % (n, s)
SESSION = "nov10"
deck = json.load(open("decks/sarf2.json"))
if any(c.get("session") == SESSION and "sarf-ajwaf" in c["tags"] for c in deck["cards"]):
    sys.exit("the ajwaf cards were added on 2026-11-27; edit them in place instead")
CRUMB = {"mithal-yai": "Ṣarf › 16.1 · The mithāl yāʾī", "ajwaf": "Ṣarf › 17 · The ajwaf", "ov": "Ṣarf › Big picture"}
NEW = []


def add(slug, card, mine=False):
    for f in ("front", "back", "term", "meaning", "text"):
        if f in card:
            card[f] = wrap_field(card[f])
    tags = ["sarf", "sarf-ajwaf" if slug == "ov" else f"sarf-{slug}"] + (["sarf-overview"] if slug == "ov" else [])
    card.update(tier=1, session=SESSION, science=CRUMB[slug], tags=tags)
    NEW.append((slug, card, mine))


B = lambda slug, f, b, mine=False: add(slug, {"type": "basic", "front": f, "back": b}, mine)
D = lambda slug, t, m, mine=False: add(slug, {"type": "bidir", "term": t, "meaning": m}, mine)
C = lambda slug, t, mine=False: add(slug, {"type": "cloze", "text": t, "extra": ""}, mine)

# ---------------------------------------------------------------- 16.1 · the mithāl yāʾī
D("mithal-yai", f"{bd('مِثَال يَائِيّ')} (mithāl yāʾī)",
  f"a mithāl whose first root letter is a yāʾ, such as {bd('يَقِنَ')}, the root of {bd('يُوقِنُ')}")
B("mithal-yai", f"Give the muḍāriʿ of {bd('يَسَرَ')}, from bāb ḍaraba.",
  f"{bd('يَيْسِرُ')}. The yāʾ stays, where a wāw in its place drops: {bd('وَعَدَ')} gives {bd('يَعِدُ')}", mine=True)

# ---------------------------------------------------------------- 17 · the ajwaf
D("ajwaf", f"{bd('مُعْتَلّ العَيْن')} (muʿtall al-ʿayn)", "another name for the ajwaf: a verb whose ʿayn is a weak letter")
D("ajwaf", f"{bd('أَجْوَف وَاوِيّ')} (ajwaf wāwī)", f"an ajwaf whose ʿayn is a wāw, such as {bd('قَالَ')}, from {bd('ق و ل')}")
D("ajwaf", f"{bd('أَجْوَف يَائِيّ')} (ajwaf yāʾī)", f"an ajwaf whose ʿayn is a yāʾ, such as {bd('بَاعَ')}, from {bd('ب ي ع')}")
C("ajwaf", f"The three changes to the weak letter of an ajwaf: {k(1, bd('قَلْب'))}, {k(2, bd('نَقْل'))} and "
  f"{k(3, bd('حَذْف'))}.")
D("ajwaf", f"{bd('إِبْدَال')} (ibdāl)", "another name for qalb: changing one letter into another")
D("ajwaf", f"{bd('نَقْل')} (naql)", "moving a weak letter's vowel back onto the sākin letter before it")
D("ajwaf", f"{bd('إِسْقَاط')} (isqāṭ)", "another name for ḥadhf: dropping a letter")
B("ajwaf", "When does the weak letter of an ajwaf become an alif?",
  f"When it has a vowel and a fatḥah comes before it: {bd('قَوَلَ')} becomes {bd('قَالَ')}, and {bd('بَيَعَ')} "
  f"becomes {bd('بَاعَ')}")
C("ajwaf", f"In the muḍāriʿ, naql turns {bd('يَقْوُلُ')} into {k(1, bd('يَقُولُ'))}, and {bd('يَبْيِعُ')} into "
  f"{k(2, bd('يَبِيعُ'))}.")
B("ajwaf", "Once naql leaves the weak letter sākin, what does it become?",
  f"The madd letter that matches the vowel before it: a wāw after a ḍammah ({bd('يَقُولُ')}), a yāʾ after a kasrah "
  f"({bd('يَبِيعُ')}), an alif after a fatḥah ({bd('يَخَافُ')})")
C("ajwaf", f"In bāb samiʿa, qalb follows the naql: {bd('يَخْوَفُ')}, then by naql {k(1, bd('يَخَوْفُ'))}, then by "
  f"qalb {k(2, bd('يَخَافُ'))}.")
B("ajwaf", "In the māḍī majhūl of an ajwaf, what happens to the weak letter and the fāʾ?",
  f"The weak letter becomes a yāʾ, and the fāʾ takes a kasrah: {bd('قُوِلَ')} becomes {bd('قِيلَ')}, and "
  f"{bd('بُيِعَ')} becomes {bd('بِيعَ')}")
B("ajwaf", "What does the weak letter become in the muḍāriʿ majhūl of an ajwaf?",
  f"An alif: {bd('يُقَالُ')}, {bd('يُبَاعُ')}", mine=True)
B("ajwaf", "What does the weak letter of an ajwaf become in the ism al-fāʿil?",
  f"A hamzah: {bd('خَاوِف')} becomes {bd('خَائِف')}, and {bd('قَاوِل')} becomes {bd('قَائِل')}")
B("ajwaf", f"Give the ism al-mafʿūl of {bd('قَالَ')}.", f"{bd('مَقُول')}, on the pattern {bd('مَفُول')}")
B("ajwaf", f"Give the ism al-mafʿūl of {bd('بَاعَ')}.", f"{bd('مَبِيع')}, on the pattern {bd('مَفِيل')}")
B("ajwaf", "In the ism al-mafʿūl of an ajwaf, what follows the naql?",
  f"Ḥadhf: two sākins meet, and one drops: {bd('مَقْوُول')} becomes {bd('مَقُول')}")
B("ajwaf", "In which forms of the māḍī does the weak letter of an ajwaf drop?",
  f"From {bd('هُنَّ')} on, where the lām is sākin: {bd('قُلْنَ')}, {bd('قُلْتَ')}, {bd('قُلْتُ')}", mine=True)
B("ajwaf", "When the weak letter drops from the māḍī of an ajwaf, when does the fāʾ take a ḍammah?",
  f"When the verb is wāwī from bāb naṣara: {bd('قُلْتُ')}. Otherwise it takes a kasrah: {bd('بِعْتُ')}, "
  f"{bd('خِفْتُ')}", mine=True)
B("ajwaf", "In which two forms of the muḍāriʿ does the weak letter of an ajwaf drop?",
  f"The feminine plurals: {bd('يَقُلْنَ')} for {bd('هُنَّ')}, and {bd('تَقُلْنَ')} for {bd('أَنْتُنَّ')}")
C("ajwaf", f"The muḍāriʿ of {bd('خَافَ')} for {bd('هُنَّ')}: {bd('يَخْوَفْنَ')}, by naql {k(1, bd('يَخَوْفْنَ'))}, by qalb {k(2, bd('يَخَافْنَ'))}, by ḥadhf "
  f"{k(3, bd('يَخَفْنَ'))}.")
B("ajwaf", f"Give the amr of {bd('قَالَ يَقُولُ')}.", f"{bd('قُلْ')}: with the lām sākin, the wāw drops", mine=True)

# ---------------------------------------------------------------- big picture
C("ov", "<div>The ajwaf, form by form:</div>" + table(
    ["", "from", "to", "by"],
    ["māḍī", bd("قَوَلَ"), bd("قَالَ"), k(1, "qalb")],
    ["muḍāriʿ", bd("يَقْوُلُ"), bd("يَقُولُ"), k(2, "naql")],
    [f"māḍī, {bd('هُنَّ')} on", bd("قَوَلْنَ"), bd("قُلْنَ"), k(3, "qalb, then ḥadhf")],
    ["muḍāriʿ, feminine plural", bd("يَقْوُلْنَ"), bd("يَقُلْنَ"), k(4, "naql, then ḥadhf")],
    ["māḍī majhūl", bd("قُوِلَ"), bd("قِيلَ"), k(5, "qalb, into a yāʾ")],
    ["ism al-fāʿil", bd("قَاوِل"), bd("قَائِل"), k(6, "qalb, into a hamzah")],
    ["ism al-mafʿūl", bd("مَقْوُول"), bd("مَقُول"), k(4, "naql, then ḥadhf")]))
B("ov", f"Which rule from nūn al-tawkīd explains why {bd('قَالَ')} loses its alif in {bd('قُلْتُ')}?",
  "Iltiqāʾ al-sākinayn: two sākins can't meet, so one gives way")

# srf-331, the tree of verbs by their root letters, gains its wāwī and yāʾī examples (no new deletions)
EDITS = {"srf-331": [(f"first, as in {bd('وَعَدَ')}", f"first, as in {bd('وَعَدَ')} (wāwī) or {bd('يَقِنَ')} (yāʾī)"),
                     (f"in the middle, as in {bd('قَالَ')}", f"in the middle, as in {bd('قَالَ')} (wāwī) or {bd('بَاعَ')} (yāʾī)")]}
for c in deck["cards"]:
    for old, new in EDITS.get(c["id"], []):
        assert c["text"].count(old) == 1, (c["id"], old)
        c["text"] = c["text"].replace(old, new)

n = max(int(c["id"].split("-")[1]) for c in deck["cards"])
for i, (_, card, _) in enumerate(NEW, 1):
    card["id"] = f"srf-{n + i:03d}"
    deck["cards"].append(card)
deck["expected_count"] = len(deck["cards"])
out = json.dumps(deck, ensure_ascii=False, indent=1) + "\n"
if W:
    open("decks/sarf2.json", "w").write(out)
    sys.exit()
os.makedirs(f"{sys.argv[1]}/x", exist_ok=True)
open(f"{sys.argv[1]}/x/sarf2.json", "w").write(out)

show = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()
L = ["# Draft — Ṣarf: the mithāl yāʾī and the ajwaf (2026-11-27)", "",
     "Status: **approved by the user and built on 2026-11-27.**", "",
     "From your notes of 2026-11-27, which follow the 11/10 class recording. The 11/12 recording is still unwatched.", ""]
L += open("drafts/ajwaf_guide.md").read().rstrip("\n").split("\n") + [""]
L += ["## The cards", "", f"{len(NEW)} new notes, appended as srf-{n + 1:03d} to srf-{n + len(NEW):03d}. Cards marked "
      "*(mine)* fill a gap in your notes; the rest follow them.", ""]
for slug, title in (("mithal-yai", "Ṣarf 16.1 · The mithāl yāʾī"), ("ajwaf", "Ṣarf 17 · The ajwaf"), ("ov", "Big picture")):
    L += [f"### {title}", ""]
    for s, c, mine in NEW:
        if s != slug:
            continue
        tag = " *(mine)*" if mine else ""
        if c["type"] == "basic":
            L.append(f"- **{c['id']}**{tag}: {show(c['front'])} → {show(c['back'])}")
        elif c["type"] == "bidir":
            L.append(f"- **{c['id']}**{tag} (both ways): {show(c['term'])} ↔ {show(c['meaning'])}")
        elif slug == "ov":
            L += [f"- **{c['id']}** (map, one card per number):", ""] + to_md(c["text"]) + [""]
        else:
            L.append(f"- **{c['id']}**{tag} (cloze): " + re.sub(r"\{\{c\d+::(.*?)\}\}", r"[\1]", show(c["text"])))
    L.append("")
L += ["Also: the big-picture tree srf-331 (verbs by their root letters) gains wāwī and yāʾī examples for the mithāl "
      "(وَعَدَ and يَقِنَ) and the ajwaf (قَالَ and بَاعَ). Its deletions don't change, so it keeps its history.", ""]
open("drafts/draft_2026-11-27_ajwaf.md", "w").write("\n".join(L) + "\n")
print(len(NEW), "notes; draft written")
