"""Tasheel's review of the ism (definite and indefinite, gender, number) and the ajwaf's last additions, from the
notes of 2026-11-28.
  python3 drafts/review_2026-11-28.py OUTDIR    scratch decks in OUTDIR/x/, and the draft report
  python3 drafts/review_2026-11-28.py --write   append to decks/nahw2.json and decks/sarf2.json (after approval)"""
import json, os, re, sys
sys.path.insert(0, "skill/scripts")
from maps import ul, table, to_md
from wrap_arabic import wrap_field

W = sys.argv[1] == "--write"
bd = lambda s: f"<bdi>{s}</bdi>"
k = lambda n, s: "{{c%d::%s}}" % (n, s)
ar = lambda s: f'<div class="arabic">{s}</div>'
SESSION = "nov28"   # the date of the notes; the class date isn't recorded
D_ = {n: json.load(open(f"decks/{n}.json")) for n in ("nahw2", "sarf2")}
if any(c.get("session") == SESSION for d in D_.values() for c in d["cards"]):
    sys.exit("these cards were added on 2026-11-28; edit them in place instead")
CRUMB = {"review": "Naḥw › 19 · Review: definiteness, gender and number", "ajwaf": "Ṣarf › 17 · The ajwaf",
         "nahw-ov": "Naḥw › Big picture"}
NEW = []


def add(slug, card, mine=False):
    deck = "sarf2" if slug == "ajwaf" else "nahw2"
    for f in ("front", "back", "term", "meaning", "text"):
        if f in card:
            card[f] = wrap_field(card[f])
    tag = "sarf" if deck == "sarf2" else "nahw"
    tags = [tag, f"{tag}-{slug}"] if slug != "nahw-ov" else ["nahw", "nahw-review", "nahw-overview"]
    card.update(tier=1, session=SESSION, science=CRUMB[slug], tags=tags)
    NEW.append((deck, slug, card, mine))


B = lambda s, f, b, mine=False: add(s, {"type": "basic", "front": f, "back": b}, mine)
D = lambda s, t, m, mine=False: add(s, {"type": "bidir", "term": t, "meaning": m}, mine)
C = lambda s, t, mine=False: add(s, {"type": "cloze", "text": t, "extra": ""}, mine)

# ---------------------------------------------------------------- Ṣarf 17 · the ajwaf, the last line of the notes
B("ajwaf", "Of the ajwaf's changes, which is always applied last?", "Ḥadhf from iltiqāʾ al-sākinayn")

# ---------------------------------------------------------------- Naḥw 19 · definiteness
B("review", "When is an ism maʿrifah rather than nakirah?", "When it denotes something specific. Nakirah is the default")
C("review", "<div>The seven kinds of maʿrifah:</div>" + ul(
    ("maʿrifah by nature:", [k(1, "the ḍamīr"), k(2, "the ʿalam, a proper noun"), k(3, "the ism al-ishārah"),
                             k(4, "the ism mawṣūl")]),
    ("made maʿrifah:", [f"by {k(5, 'al-')}", f"by {k(6, 'being muḍāf to a maʿrifah')}", k(7, "the munādā")])))
D("review", f"{bd('عَلَم')} (ʿalam)", "a proper noun: the name of a particular person, place or thing")
B("nahw-ov", "Which of the kinds that are maʿrifah by nature are also mabnī?",
  "The ḍamīr, the ism al-ishārah and the ism mawṣūl. The ʿalam is muʿrab")

# ---------------------------------------------------------------- gender
D("review", f"{bd('مُذَكَّر')} (mudhakkar)", "masculine: an ism with no sign of taʾnīth")
C("nahw-ov", "<div>Kinds of feminine ism:</div>" + ul(
    f"{k(1, bd('حَقِيقِيّ'))}: a female, with a masculine counterpart",
    (f"{k(2, bd('حُكْمِيّ'))}: feminine by grammar alone, with no sex and no masculine counterpart", [
        (f"{k(3, bd('قِيَاسِيّ'))}: feminine by a sign of taʾnīth", [
            f"{k(4, bd('لَفْظِيّ'))}, a visible sign: a tāʾ marbūṭah, an alif maqṣūrah or an alif mamdūdah",
            f"{k(5, bd('تَقْدِيرِيّ'))}, a hidden sign that shows only in the taṣghīr: {bd('أَرْض')} gives "
            f"{bd('أُرَيْضَة')}"]),
        f"{k(6, bd('سَمَاعِيّ'))}: feminine by usage alone"])))
C("review", f"The visible signs of taʾnīth: {k(1, 'a tāʾ marbūṭah')}, {k(2, 'an alif maqṣūrah')} and "
  f"{k(3, 'an alif mamdūdah')}.")
B("review", f"Why is {bd('أَرْض')} feminine, though it shows no sign?",
  f"Its sign is hidden (taqdīrī): it appears in the taṣghīr, {bd('أُرَيْضَة')}")
B("review", "Name any three kinds of word that are always feminine.",
  "Any three of: names of females; words for the female sex; names of countries, cities, towns and tribes; parts of "
  "the body that come in pairs; names of winds; names of Jahannam; and sometimes the letters of the alphabet")
B("review", "Which two paired parts of the body are not feminine?", f"The cheek ({bd('خَدّ')}) and the eyebrow ({bd('حَاجِب')})")
B("nahw-ov", f"Why is {bd('طَلْحَة')} ghayr munṣarif, though it names a man?",
  "Two weak causes: it is a name (ʿalamiyyah), and it ends in a tāʾ marbūṭah, which counts as a sign of taʾnīth even on "
  "a man's name", mine=True)

# ---------------------------------------------------------------- number
B("nahw-ov", "Mufrad means a single word, as against the murakkab. What else does it mean?",
  "Singular in number, as against the muthannā and the jamʿ")
D("review", f"{bd('مُثَنًّى')} (muthannā), also {bd('تَثْنِيَة')}", "the dual: denoting two of something")
D("review", f"{bd('جَمْع')} (jamʿ)", "the plural: denoting more than two")
D("review", f"{bd('جَمْع مُذَكَّر سَالِم')} (jamʿ mudhakkar sālim)",
  f"the sound masculine plural: the singular kept whole, with {bd('ـُونَ')} or {bd('ـِينَ')} added, as in {bd('مُسْلِمُونَ')}",
  mine=True)
D("review", f"{bd('جَمْع مُؤَنَّث سَالِم')} (jamʿ muʾannath sālim)",
  f"the sound feminine plural: the singular with {bd('ـَات')} added, as in {bd('مُسْلِمَات')}", mine=True)
B("review", "What decides whether an ism takes the sound masculine plural or the sound feminine one?",
  "Generally, the gender of its singular, though there are exceptions")
B("review", "Give a masculine ism whose sound plural is the feminine one.", f"{bd('حَمَّام')}, a bath: {bd('حَمَّامَات')}",
  mine=True)
C("nahw-ov", "<div>Plurals, and isms like them:</div>" + table(
    ["", "what it is", "for example"],
    [k(1, "jamʿ qillah"), "a restricted plural, for 3 to 10, on four patterns", bd("أَفْعَال") + ": " + bd("أَقْوَال")],
    [k(2, "jamʿ kathrah"), "an unrestricted plural, on many patterns", bd("رِجَال")],
    [k(3, "jamʿ al-jamʿ"), "the plural of a plural", bd("أَقَاوِيل") + ", from " + bd("أَقْوَال")],
    [k(4, "ism al-jamʿ"), "singular in form, plural in meaning", bd("قَوْم")],
    [k(5, "ism al-jins"), "names a whole genus", bd("شَجَر")]))
C("review", "The four patterns of the jamʿ qillah:" + ar(f"{k(1, 'أَفْعُل')}، {k(2, 'أَفْعَال')}، {k(3, 'أَفْعِلَة')}، "
                                                         f"{k(4, 'فِعْلَة')}"))
B("review", "When is a sound plural a jamʿ qillah?", "When it has no al-")
B("review", "In which two shapes can a jamʿ al-jamʿ come?", f"The shape of a jamʿ muntahā al-jumūʿ ({bd('أَقَاوِيل')}), "
  f"or a sound plural ({bd('جِمَالَات')})")
B("nahw-ov", f"A jamʿ al-jamʿ such as {bd('أَقَاوِيل')} takes no tanwīn. Why?",
  "It has the shape of a jamʿ muntahā al-jumūʿ, a strong cause: it is ghayr munṣarif")
B("review", f"How can an ism al-jamʿ such as {bd('قَوْم')} be treated grammatically?",
  "As singular or as plural, depending on the context")
B("review", f"What is the plural of {bd('قَوْم')}?", bd("أَقْوَام"))
B("review", f"What is one tree, from the ism al-jins {bd('شَجَر')}?", f"{bd('شَجَرَة')}, with a tāʾ")
B("review", f"What is the plural of {bd('شَجَرَة')}?", bd("أَشْجَار"))
B("review", "Give a plural whose root differs from its singular's.", f"{bd('نِسَاء')}, the plural of {bd('امْرَأَة')}",
  mine=True)

# ---------------------------------------------------------------- ids, decks, draft
for name, d in D_.items():
    pfx = "nhw" if name == "nahw2" else "srf"
    n = max(int(c["id"].split("-")[1]) for c in d["cards"])
    for deck, _, card, _ in NEW:
        if deck == name:
            n += 1
            card["id"] = f"{pfx}-{n:03d}"
            d["cards"].append(card)
    d["expected_count"] = len(d["cards"])
    out = json.dumps(d, ensure_ascii=False, indent=1) + "\n"
    if W:
        open(f"decks/{name}.json", "w").write(out)
    else:
        os.makedirs(f"{sys.argv[1]}/x", exist_ok=True)
        open(f"{sys.argv[1]}/x/{name}.json", "w").write(out)
if W:
    sys.exit()

show = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()
cards = lambda c: (len(set(re.findall(r"\{\{c(\d+)::", c["text"]))) if c["type"] == "cloze"
                   else 2 if c["type"] == "bidir" else 1)
L = ["# Draft — Tasheel's review of the ism, and the ajwaf's last line (2026-11-28)", "",
     "Status: **approved by the user and built on 2026-11-28.**", "",
     f"**{len(NEW)} notes, {sum(cards(c) for *_, c, _ in NEW)} review cards.** Cards marked *(mine)* go beyond your "
     "notes; the big-picture ones link this review to earlier sections.", ""]
L += open("drafts/review_2026-11-28_notes.md").read().rstrip("\n").split("\n") + [""]
for slug, title in (("ajwaf", "Ṣarf 17 · The ajwaf"), ("review", "Naḥw 19 · Review: definiteness, gender and number"),
                    ("nahw-ov", "Big picture")):
    L += [f"## {title}", ""]
    for deck, s, c, mine in NEW:
        if s != slug:
            continue
        tag = " *(mine)*" if mine else ""
        if c["type"] == "basic":
            L.append(f"- **{c['id']}**{tag}: {show(c['front'])} → {show(c['back'])}")
        elif c["type"] == "bidir":
            L.append(f"- **{c['id']}**{tag} (both ways): {show(c['term'])} ↔ {show(c['meaning'])}")
        elif "<ul" in c["text"] or "<table" in c["text"]:
            L += ["", f"- **{c['id']}**{tag} (one card per number):", ""] + to_md(c["text"]) + [""]
        else:
            L.append(f"- **{c['id']}**{tag} (cloze): " + re.sub(r"\{\{c\d+::(.*?)\}\}", r"[\1]", show(c["text"])))
    L.append("")
open("drafts/draft_2026-11-28_review.md", "w").write("\n".join(L) + "\n")
print(len(NEW), "notes,", sum(cards(c) for *_, c, _ in NEW), "cards; draft written")
