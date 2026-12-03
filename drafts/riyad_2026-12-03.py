"""Riyāḍ, from the notes of 2026-12-03: five more ḥadīth of "Moderation in worship", with their vocab.
  python3 drafts/riyad_2026-12-03.py OUTDIR    scratch decks in OUTDIR/x/, and the draft report
  python3 drafts/riyad_2026-12-03.py --write   append to decks/riyad.json and decks/vocab.json (after approval)"""
import json, os, re, sys
sys.path.insert(0, "skill/scripts")
from wrap_arabic import wrap_field

W = sys.argv[1] == "--write"
bd = lambda s: f"<bdi>{s}</bdi>"
k = lambda n, s: "{{c%d::%s}}" % (n, s)
ar = lambda s: f'<div class="arabic">{s}</div>'
SESSION = "dec03r"   # the date of the notes; the class dates aren't recorded
PFX = {"riyad": "riyad", "vocab": "voc"}
D_ = {n: json.load(open(f"decks/{n}.json")) for n in PFX}
if any(c.get("session") == SESSION for d in D_.values() for c in d["cards"]):
    sys.exit("these cards were added on 2026-12-03; edit them in place instead")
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

# ================================================================ moderation in worship, continued
IQ, IQS = "riyad-iqtisad", "Riyāḍ al-Ṣāliḥīn · Moderation in worship"


def M(h, f, b, mine=False, extra=()):
    add("riyad", "iqtisad", basic(f, b), ["riyad", IQ, h, *extra], mine, IQS)


def MC(h, t, extra=()):
    add("riyad", "iqtisad", cloze(t), ["riyad", IQ, h, *extra], science=IQS)


# Zaynab's rope
M("zaynabs-rope", "What happens in the ḥadīth of Zaynab's rope?",
  "The Prophet ﷺ found a rope tied between two pillars of the masjid, for Zaynab to hold when she tired in prayer. He "
  "had it untied: pray while you have energy, and when you're exhausted, sleep")
M("zaynabs-rope", "What does the ḥadīth of Zaynab's rope say about the spirit in which to worship?",
  "With energy and enthusiasm, in moderation; excess is forbidden")
M("zaynabs-rope", "In the ḥadīth of Zaynab's rope, how did the Prophet ﷺ remove what was wrong?",
  "By hand and by word: he had the rope untied, and said why")
M("zaynabs-rope", "What does the ḥadīth of Zaynab's rope show about women and the masjid?",
  "That they may pray voluntary prayers there")
M("zaynabs-rope", "Which ḥadīth tells you to pray while you have energy, and to sleep when you're exhausted?",
  "Zaynab's rope", extra=("reverse",))

# the drowsy worshipper
M("drowsy", "What does the ḥadīth of the drowsy worshipper tell him to do, and why?",
  "To sleep until the drowsiness leaves him: praying drowsy, he doesn't know what he's saying, and may curse himself "
  "when he meant to ask forgiveness")
M("drowsy", "What may a drowsy person do, besides sleep, before he prays?",
  "Whatever drives the drowsiness away, such as eating or making wuḍūʾ")
M("drowsy", "Which prayers does the ḥadīth of the drowsy worshipper cover, and what does it not change?",
  "Obligatory and voluntary, by night and by day; but it doesn't lift the obligatory prayer times")
M("drowsy", "What does the ḥadīth of the drowsy worshipper encourage in prayer?",
  "Humility, a heart free of distraction, and energy; and avoiding what is disliked in acts of obedience")
MC("drowsy", f"Like praying drowsy, it is disliked to pray {k(1, 'when food has been served and you are hungry')}; "
   f"{k(2, 'while holding back the urge to relieve yourself')}; and to make {k(3, 'pointless movements')} in it, even "
   "ones that aren't ḥarām and don't break it.")
M("drowsy", "Following the ḥadīth of the drowsy worshipper, what is disliked in wuḍūʾ?",
  "Using too much water, and washing a limb more than three times")
M("drowsy", "Following the ḥadīth of the drowsy worshipper, what is disliked in fasting?",
  "Delaying the ifṭār for no need, hoping for more reward; and singling out Friday to fast")
M("drowsy", "Which ḥadīth warns that someone praying may curse himself when he meant to ask forgiveness?",
  "The drowsy worshipper", extra=("reverse",))

# the Prophet's prayer and sermon
M("moderate-sermon", "How long were the Prophet's ﷺ prayers and his sermons?",
  "Moderate, both: neither too long nor too short")

# Salmān and Abū al-Dardāʾ
M("salman", "What happens in the ḥadīth of Salmān and Abū al-Dardāʾ?",
  "Salmān, made his brother in Islam, found Abū al-Dardāʾ fasting every day and praying all night, with no interest in "
  "the world. He made him eat, and sleep until the last part of the night, then told him to give each its due: his "
  "Lord, himself and his family. The Prophet ﷺ said Salmān spoke the truth")
M("salman", "In the ḥadīth of Salmān and Abū al-Dardāʾ, what did Umm al-Dardāʾ's rough clothes show?",
  "That she had stopped wearing anything for adornment, since her husband had no interest in the world")
M("salman", "What does the ḥadīth of Salmān and Abū al-Dardāʾ show about discouraging recommended acts?",
  "It is allowed, if you fear they will lead to burnout and to neglecting rights and responsibilities")
MC("salman", f"The ḥadīth of Salmān and Abū al-Dardāʾ also shows: {k(1, 'brotherhood for the sake of Allah, with visits and staying the night')}; "
   f"{k(2, 'that one may speak to a non-maḥram woman, and ask about something of real benefit that seems none of one’s concern')}; "
   f"{k(3, 'sincere advice: pointing out what someone may not see')}; {k(4, 'the virtue of praying in the last part of the night')}; "
   f"and {k(5, 'that a wife may beautify herself for her husband, and has a right to his good treatment')}.")
M("salman", "Which ḥadīth shows that your Lord, your self and your family each have a right over you?",
  "Salmān and Abū al-Dardāʾ", extra=("reverse",))

# the vow to fast every day
M("vow-to-fast", "What happens in the ḥadīth of the vow to fast every day?",
  "A Companion swore to fast every day and pray every night. The Prophet ﷺ said he couldn't keep it up, and brought "
  "him down: three days a month; he asked for more, so every third day; then every other day, the fast of Dāwūd, with "
  "nothing beyond it. In old age he wished he had taken the concession")
M("vow-to-fast", "Why is fasting three days a month like fasting a lifetime?", "Every good deed is rewarded tenfold")
M("vow-to-fast", "What is the fast of Dāwūd, and how did the Prophet ﷺ rank it?",
  "Fasting every other day: the most balanced fast (in a narration, the best), with nothing beyond it")
M("vow-to-fast", "In the ḥadīth of the vow to fast every day, who has a right over you?",
  "Your body, your eyes, your wife and your guest")
M("vow-to-fast", "What did the Companion who vowed to fast every day wish in his old age?",
  "That he had taken the Prophet's ﷺ concession of three days a month: he found it hard to leave what he had taken on")
M("vow-to-fast", "What does the ḥadīth of the vow to fast every day show about the Prophet ﷺ?",
  "His gentleness and compassion: he guided his ummah to what benefits them and what they can keep up, and forbade "
  "excess he feared would tire them, or make them give it up, wholly or in part")
M("vow-to-fast", "Which ḥadīth shows that fasting every other day is the most a person should take on?",
  "The vow to fast every day", extra=("reverse",))

# ================================================================ vocab
VSRC = "Vocabulary list supplied 2026-12-03"


def V(t, m, kind="verbs", extra=()):
    add("vocab", "vocab", bidir(t, m), ["vocab", kind, *extra, IQ], source=VSRC)


def P(*f):
    add("vocab", "vocab", cloze(ar(" — ".join([f[0]] + [k(i, x) for i, x in enumerate(f[1:], 1)]))),
        ["vocab", "verbs", "paradigm", IQ], source=VSRC)


V("فَتَرَ", "to slacken, to tire, to flag")
P("فَتَرَ", "يَفْتُرُ", "اُفْتُرْ", "فُتُور")
V("كَسِلَ", "to be lazy, to grow sluggish")
P("كَسِلَ", "يَكْسَلُ", "اِكْسَلْ", "كَسَل")
V("تَنَفَّلَ", "to pray voluntary prayers")
P("تَنَفَّلَ", "يَتَنَفَّلُ", "تَنَفَّلْ", "تَنَفُّل")
V("نَعَسَ", "to feel drowsy, to doze")
P("نَعَسَ", "يَنْعُسُ", "اُنْعُسْ", "نُعَاس")
V("النُّعَاس", "drowsiness", "isms", ("masdar",))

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
L = ["# Draft — Riyāḍ: moderation in worship, continued (2026-12-03)", "",
     "Status: **draft, awaiting approval.**", "",
     f"**{len(NEW)} notes, {sum(ncards(c) for *_, c, _ in NEW)} review cards.** Cards marked *(mine)* go beyond your "
     "notes.", ""]
L += open("drafts/riyad_2026-12-03_notes.md").read().rstrip("\n").split("\n") + [""]
for slug, title in (("iqtisad", "Moderation in worship, continued"), ("vocab", "Vocab")):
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
open("drafts/draft_2026-12-03_riyad.md", "w").write("\n".join(L) + "\n")
print(len(NEW), "notes,", sum(ncards(c) for *_, c, _ in NEW), "cards; draft written")
