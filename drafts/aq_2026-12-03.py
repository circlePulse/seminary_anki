"""Arbaʿīn 14 and Qudūrī's congregation (positions and rows), from the notes of 2026-12-03. The part on women
attending the congregation is held back: the user wrote "Don't card yet—going to finish next class".
  python3 drafts/aq_2026-12-03.py OUTDIR    scratch decks in OUTDIR/x/, and the draft report
  python3 drafts/aq_2026-12-03.py --write   append to the decks and apply the edit (after approval)"""
import json, os, re, sys
sys.path.insert(0, "skill/scripts")
from maps import to_md
from wrap_arabic import wrap_field

W = sys.argv[1] == "--write"
bd = lambda s: f"<bdi>{s}</bdi>"
k = lambda n, s: "{{c%d::%s}}" % (n, s)
SESSION = "dec03"   # the date of the notes (UTC); the Arbaʿīn class was 2026-12-02
PFX = {"arbaeen_ahadith": "arbh", "quduri": "qud", "vocab": "voc"}
D_ = {n: json.load(open(f"decks/{n}.json")) for n in PFX}
if any(c.get("session") == SESSION for d in D_.values() for c in d["cards"]):
    sys.exit("these cards were added on 2026-12-03; edit them in place instead")
NEW = []


def add(deck, section, card, tags, mine=False, source=None, science=None):
    for f in ("front", "back", "term", "meaning", "text"):
        if f in card:
            card[f] = wrap_field(card[f])
    card.update(tier=1, session=SESSION, tags=tags)
    if source:
        card["source"] = source
    if science:
        card["science"] = science
    NEW.append((deck, section, card, mine))


basic = lambda f, b: {"type": "basic", "front": f, "back": b}
cloze = lambda t: {"type": "cloze", "text": t, "extra": ""}
bidir = lambda t, m: {"type": "bidir", "term": t, "meaning": m}

# ================================================================ Arbaʿīn 14
ASRC = "Arbaʿīn al-Nawawī — Ḥadīth 14, class notes 2026-12-02"


def A(f, b, tags=(), mine=False):
    add("arbaeen_ahadith", "arb", basic(f, b), ["arbaeen", "h14", *tags], mine, ASRC)


A("Who narrates Arbaʿīn 14, on when a Muslim's blood becomes lawful?", "ʿAbdullāh ibn Masʿūd RA",
  ("narrator", "ibn-masud"))
A("What does the Prophet ﷺ say in Arbaʿīn 14?",
  "“The blood of a Muslim is not lawful except in one of three cases: the married person who commits zinā, a life "
  "for a life, and the one who leaves his religion and separates from the community.”", ("text",), mine=True)
A("What is Arbaʿīn 14 about?", "The sanctity of a Muslim's life: it can't be taken unjustly")
A("In Arbaʿīn 14, who decides which crimes remove a life's protection?",
  "Allah. It isn't subjective, a matter of anyone's thoughts or worldview")
A("Which objectives of the Sharīʿah does Arbaʿīn 14 serve?", "Protecting life, honour and wealth")
A("What is every human being entitled to, by default?", "A safe, secure, peaceful and free life")
A("How can someone forfeit his right to life?", "By a crime so heinous against society")
A("When a person's wellbeing and society's conflict, which does Islam generally prefer?", "Society's")
add("arbaeen_ahadith", "arb", cloze(
    f"Arbaʿīn 14's three cases: {k(1, 'the married person who commits zinā')}; {k(2, 'a life for a life')}; and "
    f"{k(3, 'the one who leaves his religion and separates from the community')}."), ["arbaeen", "h14"], source=ASRC)
A(f"{bd('الثَّيِّب')} (al-thayyib)", "someone married, or once married, whose marriage was consummated",
  ("terminology",))
A(f"{bd('الزِّنَا')} (zinā)", "unlawful sexual intercourse: adultery when married, fornication when not",
  ("terminology",))
A("What is the punishment for fornication, and for whom is it, by consensus?", "100 lashes, for the unmarried",
  ("hudud",))
A("What is the punishment for adultery?", "Stoning to death", ("hudud",))
A("Stoning isn't in the Qurʾān as we recite it. What are the two positions on where it comes from?",
  "The classical one: a verse whose recitation was abrogated but not its ruling. Another: it is a ruling from the "
  "nations before us", ("hudud",))
A("How did the Prophet ﷺ treat the Companion who confessed to adultery out of guilt?",
  "He turned away from him three times; only at the fourth was the punishment carried out", ("hudud",))
A("What did the Prophet ﷺ tell the woman who confessed to zinā while pregnant?",
  "To carry the baby and nurse it; only after her fourth confession was the punishment carried out", ("hudud",))
A("What do scholars derive from the Prophet ﷺ turning away those who confessed to zinā?",
  "Someone who commits zinā should repent to Allah, not confess", ("hudud",))
A("What are the only two ways zinā can be proven?",
  "A confession four separate times before the judge, or four credible male eyewitnesses who saw the act itself "
  "and testify to it", ("hudud",))
A("What happens to someone who accuses another of zinā without proof?", "He is lashed himself", ("hudud",))
A("How realistic is proving zinā by eyewitnesses?", "Effectively impossible", ("hudud",))
A("Before any punishment, what is meant to prevent zinā?", "All the rules for being with the opposite sex",
  ("hudud",))
A("Why must we never become desensitised to zinā, even where it is normal?",
  "It destroys individuals, families and societies", ("hudud",))
A("Who carries out the ḥadd punishments?", "The state, after the proper procedure; never vigilantes", ("hudud",))
A("What happens to someone convicted in court of premeditated murder?",
  "He is killed; or, if the victim's family forgives, they receive blood money", ("hudud",))
A("What is ridda, in the sense of Arbaʿīn 14?",
  "A public renunciation of Islam in an Islamic state: not a private crisis of faith but a political movement",
  ("ridda",))
A("What happens before the penalty for ridda is carried out?",
  "The person is detained, Islam is presented to him, his doubts are addressed, and he is given a chance to reconsider",
  ("ridda",))
A("To whom does the penalty for ridda not apply, besides someone who leaves Islam privately?", "Women", ("ridda",))
A("What of someone who leaves Islam privately?", "His matter is between him and Allah", ("ridda",))
A("How should a Muslim regard the Sharīʿah, according to the notes on Arbaʿīn 14?",
  "With pride and confidence: divinely revealed, the best and most just system of governance for all time. Every "
  "other law is human, and flawed")
add("vocab", "vocab", bidir("حَلَّ يَحِلُّ", "to be lawful, to be permitted"), ["vocab", "verbs", "arbaeen", "h14"],
    source="Arbaʿīn 14 vocab, class notes 2026-12-02")

# ================================================================ Qudūrī · the congregation
QT = ["quduri", "salah", "jamaah"]


def Q(f, b, tags=(), mine=False):
    add("quduri", "qud", basic(f, b), QT + list(tags), mine)


Q("Why is an all-female congregation disliked, for the Ḥanafīs?",
  "The woman leading must either stand in the row with them, or in front, and both are disliked")
Q("If women do pray in congregation, where does the woman leading stand?",
  "In the first row, with them: the same ruling as for those who can't cover their ʿawrah")
Q("Disliked as it is, how valid is an all-female congregation, and what do the Shāfiʿīs say?",
  "Valid, though disliked; the Shāfiʿīs allow it without dislike", ("ikhtilaf",))
Q("Where does a single follower stand?",
  "To the imam's right and slightly behind: the follower's toes at the imam's heels", ("positions",))
Q("Where does the imam stand when two people follow him?", "In front of them", ("positions",))
Q("With two or more followers and no room to stand behind, where do they stand?",
  "Level with the imam: to his right and left, or just to his right, as space allows", ("positions",))
Q("A second follower arrives while one stands beside the imam. What happens?",
  "Either the imam moves forward or the follower moves back", ("positions",))
Q("Behind whom may men not pray?",
  "A woman, or someone not mukallaf, such as a boy; the exception is tarāwīḥ", ("imamah",), mine=True)
add("quduri", "qud", cloze(f"The ideal order of the rows: {k(1, 'the men')}, then {k(2, 'the children')}, then "
                           f"{k(3, 'the khunthā mushkil')}, then {k(4, 'the women')}."), QT + ["positions"])
add("quduri", "qud", bidir(f"{bd('الخُنْثَى المُشْكِل')} (al-khunthā al-mushkil)",
                           "someone born with both male and female parts, whose sex can't be determined"),
    QT + ["positions", "terms"])
Q("What of departing from the ideal order of the rows?",
  "Without a valid reason it isn't good, though not necessarily wrong", ("positions",))
Q("In the same prayer behind the same imam, a woman stands next to a man with no barrier or gap. What happens?",
  "His prayer is invalid", ("positions",))

# ================================================================ big picture: arbh-403 gets row 14
TD, TH = '<td style="padding: 6px 8px">', '<th style="padding: 6px 8px">'
by_id = {c["id"]: c for d in D_.values() for c in d["cards"]}
c = by_id["arbh-403"]
assert c["text"].count("</table>") == 1
c["text"] = c["text"].replace("</table>", f"<tr>{TH}14</th>{TD}Ibn Masʿūd</td>"
                              f"{TD}{k(4, 'when a Muslim’s blood becomes lawful')}</td></tr></table>")

for name, d in D_.items():
    n = max(int(x["id"].split("-")[1]) for x in d["cards"])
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
L = ["# Draft — Arbaʿīn 14 and Qudūrī's congregation (2026-12-03)", "", "Status: **draft, awaiting approval.**", "",
     f"**{len(NEW)} notes, {sum(ncards(c) for *_, c, _ in NEW)} review cards**, and arbh-403 gets row 14. Cards marked "
     "*(mine)* go beyond your notes.", ""]
L += open("drafts/aq_2026-12-03_notes.md").read().rstrip("\n").split("\n") + [""]
for slug, title in (("arb", "Arbaʿīn 14"), ("vocab", "Vocab"), ("qud", "Qudūrī · the congregation")):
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
L += ["## Big picture: arbh-403, as it will read", ""] + to_md(by_id["arbh-403"]["text"]) + [""]
open("drafts/draft_2026-12-03_aq.md", "w").write("\n".join(L) + "\n")
print(len(NEW), "notes,", sum(ncards(c) for *_, c, _ in NEW), "cards; draft written")
