"""Riyāḍ, from the notes of 2026-12-02: the last two items of "The many pathways of good" and the new chapter
"Moderation in worship", carded by skill/references/riyad.md (concepts first, no maps), with the chapter's vocab.
  python3 drafts/riyad_2026-12-02.py OUTDIR    scratch decks in OUTDIR/x/, and the draft report
  python3 drafts/riyad_2026-12-02.py --write   append to decks/riyad.json and decks/vocab.json (after approval)"""
import json, os, re, sys
sys.path.insert(0, "skill/scripts")
from wrap_arabic import wrap_field

W = sys.argv[1] == "--write"
bd = lambda s: f"<bdi>{s}</bdi>"
k = lambda n, s: "{{c%d::%s}}" % (n, s)
ar = lambda s: f'<div class="arabic">{s}</div>'
SESSION = "dec02"   # the date of the notes; the class dates aren't recorded
PFX = {"riyad": "riyad", "vocab": "voc"}
D_ = {n: json.load(open(f"decks/{n}.json")) for n in PFX}
if any(c.get("session") == SESSION for d in D_.values() for c in d["cards"]):
    sys.exit("these cards were added on 2026-12-02; edit them in place instead")
NEW = []   # (deck, section, card, mine)


def add(deck, section, card, tags, mine=False, science=None, source=None):
    for f in ("front", "back", "term", "meaning", "text"):
        if f in card:
            card[f] = wrap_field(card[f])
    card.update(tier=1, session=SESSION, tags=tags)
    if science:
        card["science"] = science
    if source:
        card["source"] = source
    NEW.append((deck, section, card, mine))


basic = lambda f, b: {"type": "basic", "front": f, "back": b}
cloze = lambda t: {"type": "cloze", "text": t, "extra": ""}
bidir = lambda t, m: {"type": "bidir", "term": t, "meaning": m}

# ================================================================ the many pathways of good, its last two items
KH, KHS = "riyad-turuq-al-khayr", "Riyāḍ al-Ṣāliḥīn · The many pathways of good"


def K(h, f, b, mine=False, extra=()):
    add("riyad", "khayr", basic(f, b), ["riyad", KH, h, *extra], mine, KHS)


K("praising-after-eating", "When is it sunnah not to say al-ḥamdu lillāh aloud after eating, and why?",
  "When those around you are still eating: so you don't discourage them from eating")
add("riyad", "khayr", cloze(
    f"Every Muslim owes a ṣadaqah. Having nothing, {k(1, 'he works with his hands, to benefit himself and give')}; "
    f"unable, {k(2, 'he helps someone in need and distress')}; unable again, {k(3, 'he enjoins what is good')}; and "
    f"failing that, {k(4, 'he holds back from evil, for that too is a ṣadaqah')}."),
    ["riyad", KH, "every-muslim-owes"], science=KHS)
K("every-muslim-owes", "How did Ibn Abī Jamrah explain the order of the ḥadīth “every Muslim owes a ṣadaqah”?",
  "Each step is what comes closest to the one before, or takes its place, for someone who can't do it; holding back "
  "from evil is the last of the levels")
K("every-muslim-owes", "Which ḥadīth shows that no Muslim is ever without a ṣadaqah he can give?",
  "“Every Muslim owes a ṣadaqah”: at the very least, he holds back from evil", extra=("reverse",))

# ================================================================ moderation in worship
IQ, IQS = "riyad-iqtisad", "Riyāḍ al-Ṣāliḥīn · Moderation in worship"


def M(h, f, b, mine=False, extra=()):
    add("riyad", "iqtisad", basic(f, b), ["riyad", IQ, h, *extra], mine, IQS)


# the three men
M("three-men", "What happens in the ḥadīth of the three men?",
  "They asked about the Prophet's ﷺ worship, found it little, and vowed to pray all night, fast every day and never "
  "marry. He said he fears Allah most, yet fasts and eats, prays and sleeps, and marries: whoever turns from his way "
  "is not of him")
M("three-men", "What assumption of the three men does the ḥadīth refute?",
  "That someone forgiven no longer needs to strive in worship: the Prophet ﷺ worshipped in moderation and still feared "
  "Allah more than they did")
M("three-men", "Why does moderation in worship outlast strictness?",
  "The overly strict will most likely tire and burn out, while the moderate can stay consistent; and the best deed is "
  "the one done consistently")
M("three-men", "What image did the Prophet ﷺ give of someone who overdoes worship?",
  "A traveller who exhausts his mount: he neither reaches his destination nor keeps his mount")
M("three-men", "How does another ḥadīth tell you to go deep into this firm dīn?", "With gentleness and moderation")
M("three-men", "In “whoever turns away from my Sunnah”, what does Sunnah mean?",
  "The Prophet's ﷺ way, not sunnah in the technical sense, as against what is obligatory")
M("three-men", "In the ḥadīth of the three men, what does “is not of me” mean?",
  "Not on my path. It doesn't mean leaving Islam")
M("three-men", "What practice was the Prophet ﷺ alluding to in the ḥadīth of the three men, and why did Allah "
  "criticise those who began it?", "Monasticism, which the Christians invented: they didn't fulfil what they had "
  "committed themselves to")
M("three-men", "As against monasticism, what is the way of the Prophet ﷺ?", "Pure monotheism, with ease and leniency")
M("three-men", "Why did the Prophet ﷺ leave fasting some days, sleep part of the night, and marry?",
  "To regain strength for fasting and for prayer; and marriage to curb desire, keep chaste and have children")
M("three-men", "What does the ḥadīth of the three men show about marriage?", "Its virtue: it encourages it")
M("three-men", "The three men asked the Prophet's ﷺ wives how he worshipped. What does that show?",
  "That one learns the practice of the righteous to follow it, and may learn it from women")
M("three-men", "When is it fine to tell someone of a good deed you've resolved to do?",
  "When you feel safe from showing off")
M("three-men", "Which ḥadīth shows that the one who fears Allah most still fasts and eats, prays and sleeps, and marries?",
  "The three men", extra=("reverse",))

# those who go to extremes
M("extremists", "What did the Prophet ﷺ say, three times, about those who go to extremes?", "They are destroyed")
M("extremists", f"{bd('المُتَنَطِّعُون')} (al-mutanaṭṭiʿūn)",
  "those who go to extremes: who delve too deep, and impose strictness where it isn't warranted", extra=("terms",))
add("riyad", "iqtisad", cloze(
    f"Going to extremes today: {k(1, 'in purification, with baseless doubts and endless ghusl')}; "
    f"{k(2, 'redoing the intention in ṣalāh, always thinking it broken')}; "
    f"{k(3, 'making the permissible needlessly hard')}; {k(4, 'rejecting easier scholarly views that are legitimate')}; "
    f"{k(5, 'refusing concessions, as in fasting against doctors’ advice')}; and "
    f"{k(6, 'worshipping to excess while neglecting family')}."), ["riyad", IQ, "extremists"], science=IQS)
M("extremists", "How can saying “ḥarām” too often harm children?",
  "It cheapens the word, and can turn them against the religion later")
M("extremists", "What goes wrong when “ḥarām” is used for a video game as readily as for killing?",
  "It puts them on one level, though even a bad video game is nowhere near as ḥarām as killing; the word loses its "
  "weight")
M("extremists", "What is wrong with seeing a nice home or car as against piety?",
  "It treats a permissible worldly enjoyment as contrary to piety; only ostentation, greed and attachment are the problem")
M("extremists", "How far can rejecting legitimate easier views go?", "Some won't even pray behind other Muslims")
add("riyad", "iqtisad", cloze(
    f"Three postures: {k(1, 'istiqāmah')}, uprightness and steadfastness; {k(2, 'waraʿ')}, a personal level of extra "
    f"caution; {k(3, 'tanaṭṭuʿ')}, going to extremes."), ["riyad", IQ, "extremists", "terms"], science=IQS)
M("extremists", "What leads someone with waraʿ to avoid something, and what does he not claim about it?",
  "What it might lead to, or the scholars' disagreement over it. He doesn't claim it's impermissible: “I prefer to stay "
  "away from it”, as with permissible films or a big sporting event")
M("extremists", "How is waraʿ different from tanaṭṭuʿ?",
  "Waraʿ is a caution one takes for oneself; tanaṭṭuʿ imposes strictness where it isn't warranted", mine=True)

# the religion is ease
M("religion-is-ease", "What does the ḥadīth “this religion is ease” say happens to anyone who overburdens himself "
  "with it?", "The religion overpowers him")
M("religion-is-ease", "What does the ḥadīth “this religion is ease” tell you to do instead?",
  "Aim for what is right and come as close as you can; rejoice in the reward; and draw strength from worship in the "
  "early morning, the late afternoon and part of the night")
M("religion-is-ease", "Why did the Prophet ﷺ call this religion ease?",
  "By comparison with the religions before it: Allah lifted from this ummah the heavy burdens of earlier nations")
M("religion-is-ease", "In what sense is the religion easy?",
  "Allah doesn't hold His servants to the outcome: all He asks is sincerity, correctness and effort")
M("religion-is-ease", "What does “aim for what is right, and come close” ask of you?",
  "To seek what is right between excess and negligence; and if you can't reach perfection, to do what comes close")
M("religion-is-ease", "What does the ḥadīth “this religion is ease” say to rejoice in?",
  "The reward of good deeds done constantly, even if they are few")
M("religion-is-ease", "What do the early morning, the late afternoon and part of the night stand for in this ḥadīth?",
  "A metaphor from travel: worship when you have energy, as a skilled traveller travels at those times, and you "
  "won't tire of it")
M("religion-is-ease", "What does another narration of “this religion is ease” repeat, and promise?",
  "“Moderation, moderation!”, and you will reach your destination")
M("religion-is-ease", "Which ḥadīth shows that Allah holds you to your effort, not to the outcome?",
  "“This religion is ease”", extra=("reverse",))

# ================================================================ vocab
VSRC = "Vocabulary list supplied 2026-12-02"
add("vocab", "vocab", bidir("المُنْبَتّ", "one cut off on a journey, having exhausted his mount"),
    ["vocab", "isms", IQ], source=VSRC)
add("vocab", "vocab", bidir("لَمَّحَ إِلَى", "to allude to, to hint at"), ["vocab", "verbs", IQ], True, source=VSRC)
add("vocab", "vocab", cloze(ar(f"لَمَّحَ — {k(1, 'يُلَمِّحُ')} — {k(2, 'لَمِّحْ')} — {k(3, 'تَلْمِيح')}")),
    ["vocab", "verbs", "paradigm", IQ], True, source=VSRC)

# ---------------------------------------------------------------- ids, decks, draft
for name, d in D_.items():
    n = max(int(c["id"].split("-")[1]) for c in d["cards"])
    for deck, _, card, _ in NEW:
        if deck == name:
            n += 1
            card["id"] = f"{PFX[name]}-{n:03d}"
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
ncards = lambda c: (len(set(re.findall(r"\{\{c(\d+)::", c["text"]))) if c["type"] == "cloze"
                    else 2 if c["type"] == "bidir" else 1)
L = ["# Draft — Riyāḍ: the end of the many pathways of good, and moderation in worship (2026-12-02)", "",
     "Status: **draft, awaiting approval.**", "",
     f"**{len(NEW)} notes, {sum(ncards(c) for *_, c, _ in NEW)} review cards.** Cards marked *(mine)* go beyond your "
     "notes.", ""]
L += open("drafts/riyad_2026-12-02_notes.md").read().rstrip("\n").split("\n") + [""]
for slug, title in (("khayr", "The many pathways of good, its last two items"), ("iqtisad", "Moderation in worship"),
                    ("vocab", "Vocab")):
    L += [f"## {title}", ""]
    for deck, s, c, mine in NEW:
        if s != slug:
            continue
        tag = " *(mine)*" if mine else ""
        if c["type"] == "basic":
            L.append(f"- **{c['id']}**{tag}: {show(c['front'])} → {show(c['back'])}")
        elif c["type"] == "bidir":
            L.append(f"- **{c['id']}**{tag} (both ways): {show(c['term'])} ↔ {show(c['meaning'])}")
        else:
            L.append(f"- **{c['id']}**{tag} (cloze): " + re.sub(r"\{\{c(\d+)::(.*?)\}\}", r"[\2]", show(c["text"])))
    L.append("")
open("drafts/draft_2026-12-02_riyad.md", "w").write("\n".join(L) + "\n")
print(len(NEW), "notes,", sum(ncards(c) for *_, c, _ in NEW), "cards; draft written")
