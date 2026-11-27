"""Big-picture cards for every deck besides Ṣarf and Tasheel (the user, 2026-11-27: "can you also add big picture
cards for the rest of the decks please").
  python3 drafts/bigpicture_2026-11-27.py OUTDIR    scratch decks in OUTDIR/x/, and the draft report
  python3 drafts/bigpicture_2026-11-27.py --write   append the cards to decks/*.json (after approval; refuses twice)
Each card is appended with its deck's next free id, reads "<Science> › Big picture" on its location line, and carries
<tag>-overview. The conventions are in skill/scripts/maps.py; registry/big-picture.md lists every map."""
import json, os, re, sys
sys.path.insert(0, "skill/scripts")
from maps import ul, table, to_md
from wrap_arabic import wrap_field

W = sys.argv[1] == "--write"
bd = lambda s: f"<bdi>{s}</bdi>"
k = lambda n, s: "{{c%d::%s}}" % (n, s)   # a cloze deletion, safe inside f-strings
div = lambda s: f"<div>{s}</div>"
code = lambda s: f"<code>{s}</code>"
SESSION = "bigpic-nov27"

# deck: (location-line science, deck tag, id prefix)
META = {"quduri": ("Qudūrī", "quduri", "qud"), "arbaeen_ahadith": ("Arbaʿīn", "arbaeen", "arbh"),
        "arbaeen": ("Arbaʿīn", "arbaeen", "arb"), "riyad": ("Riyāḍ al-Ṣāliḥīn", "riyad", "riyad"),
        "hafs": ("Ḥafṣ", "hafs", "hafs"), "wrel": ("World Religions", "wrel", "wrel"),
        "pyth": ("Python", "pyth", "pyth"), "vocab": ("Vocabulary", "vocab", "voc")}
D = {n: json.load(open(f"decks/{n}.json")) for n in META}
if any(c.get("session") == SESSION for d in D.values() for c in d["cards"]):
    sys.exit("these big-picture cards were added on 2026-11-27; edit them in place instead")
NEW = []   # (deck, card, what it ties together, what it grows with)


def add(deck, card, ties, grows):
    sci, tag, _ = META[deck]
    for f in ("front", "back", "text"):
        if f in card:
            card[f] = wrap_field(card[f])
    card.update(tier=1, session=SESSION, science=f"{sci} › Big picture", tags=[tag, f"{tag}-overview"])
    NEW.append((deck, card, ties, grows))


C = lambda deck, text, ties, grows="": add(deck, {"type": "cloze", "text": text, "extra": ""}, ties, grows)
B = lambda deck, front, back, ties, grows="Stable": add(deck, {"type": "basic", "front": front, "back": back}, ties, grows)

# ---------------------------------------------------------------- Qudūrī
C("quduri", div("Fiqh, and where the course is in it:") + ul(
    (f"{k(1, bd('عِبَادَات'))}: acts of worship", [
        f"{k(2, bd('كِتَاب الطَّهَارَة'))}: water, wuḍūʾ, ghusl, tayammum, wiping over footgear, ḥayḍ and nifās, "
        "impurities",
        f"{k(3, bd('كِتَاب الصَّلَاة'))}: the times, the adhān, the conditions and arkān of prayer, and how to pray"]),
    f"{bd('مُعَامَلَات')}: dealings between people",
    f"{bd('جِنَايَات')}: crimes and their penalties"),
  "fiqh's three categories, and the two books of al-Qudūrī taught so far", "A branch for each new book (kitāb)")
C("quduri", div("Ṭahārah, and what removes each impurity:") + ul(
    f"physical impurity ({bd('حَقِيقِيَّة')}): heavy ({bd('مُغَلَّظَة')}) or light ({bd('مُخَفَّفَة')})",
    (f"ritual impurity ({bd('حُكْمِيَّة')}):", [
        f"{bd('الحَدَث الأَصْغَر')}: removed by {k(1, bd('الوُضُوء'))}, in which the feet may instead be wiped over "
        f"{k(2, 'footgear (khuffs)')}",
        f"{bd('الحَدَث الأَكْبَر')}, from intercourse, ejaculation, {k(3, 'ḥayḍ or nifās')}: removed by "
        f"{k(4, bd('الغُسْل'))}",
        f"either one, when water can't be used: {k(5, bd('التَّيَمُّم'))}"]),
    f"the water for all of it must be {k(6, bd('طَهُور'))}: pure, and purifying"),
  "the whole of kitāb al-ṭahārah: impurity, wuḍūʾ, footgear, ghusl, ḥayḍ, tayammum, water",
  "New rows only if more purity rulings are taught")
C("quduri", div("The acts of prayer, by level:") + table(
    ["", "for example"],
    [k(1, "shurūṭ"), "covering the ʿawrah; facing the qiblah; the time having entered"],
    [k(2, "arkān"), "standing; bowing; the final sitting"],
    [k(3, "wājib"), "reciting al-Fātiḥah; standing up straight after rukūʿ"],
    [k(4, "sunnah"), "raising the hands at the opening takbīr; the thanāʾ; saying āmīn"]),
  "the four lists of the prayer's acts: its conditions, arkān, wājib acts and sunnahs",
  "Examples can be swapped as the description of prayer goes on; new levels get new rows")
B("quduri", "Which act of prayer do your notes list both among its shurūṭ and among its arkān?",
  "The taḥrīmah, the opening takbīr", "the shurūṭ list and the arkān list")
B("quduri", f"Which of the prayer's shurūṭ does the whole of {bd('كِتَاب الطَّهَارَة')} serve?",
  "Purity from ritual and physical impurity", "kitāb al-ṭahārah and the prayer's conditions")

# ---------------------------------------------------------------- Arbaʿīn ḥadīth
C("arbaeen_ahadith", div("The Arbaʿīn, 1–10:") + table(
    ["", "narrator", "on"],
    ["1", "ʿUmar", k(1, "actions are by intentions")],
    ["2", "ʿUmar", k(2, "Jibrīl's questions: islām, īmān, iḥsān and the Hour")],
    ["3", "Ibn ʿUmar", k(3, "Islam is built on five")],
    ["4", "Ibn Masʿūd", k(4, "creation in the womb, and what is written for each person")],
    ["5", "ʿĀʾishah", k(5, "innovation in the religion is rejected")],
    ["6", "al-Nuʿmān ibn Bashīr", k(6, "the lawful is clear, and the unlawful is clear")],
    ["7", "Tamīm al-Dārī", k(7, "the religion is naṣīḥah")],
    ["8", "Ibn ʿUmar", k(8, "commanded to fight the people until they testify")],
    ["9", "Abū Hurayrah", k(9, "what I forbid you, avoid; what I command you, do what you can")],
    ["10", "Abū Hurayrah", k(10, "Allah is good and accepts only what is good")]),
  "every ḥadīth from 1 to 10, by its narrator and subject", "Complete")
C("arbaeen_ahadith", div("The Arbaʿīn, 11 onward:") + table(
    ["", "narrator", "on"],
    ["11", "al-Ḥasan ibn ʿAlī", k(1, "leave what makes you doubt for what doesn't")],
    ["12", "Abū Hurayrah", k(2, "leaving what doesn't concern you")]),
  "every ḥadīth from 11 on", "A row for each new ḥadīth, up to 20; then a new table")
C("arbaeen_ahadith", div("Ḥadīth Jibrīl (Arbaʿīn 2) teaches the dīn through four questions:") + ul(
    f"{k(1, bd('الإِسْلَام'))}: the five pillars, which Arbaʿīn {k(2, '3')} also lists: the shahādah, prayer, zakāh, "
    "the fast of Ramaḍān and ḥajj",
    f"{k(3, bd('الإِيمَان'))}: belief in Allah, His angels, His books, His messengers, the Last Day, and the decree, "
    "its good and its bad",
    f"{k(4, bd('الإِحْسَان'))}: to worship Allah as if you see Him; and if you do not see Him, He truly sees you",
    "the Hour: the one asked knows no more about it than the one asking; then its signs"),
  "Ḥadīth 2 and Ḥadīth 3", "A line if a later ḥadīth details another part (as 3 does islām)")
B("arbaeen_ahadith", "Arbaʿīn 11 says to leave what makes you doubt. Which earlier ḥadīth also tells you to keep "
  "away from doubtful matters?", "Arbaʿīn 6, “the lawful is clear”: keeping away protects one's religion and honour",
  "Ḥadīth 11 and Ḥadīth 6")

# ---------------------------------------------------------------- Arbaʿīn introduction
C("arbaeen", div("From the Prophet ﷺ to the Arbaʿīn:") + table(
    ["", "what happened"],
    ["the Companions", k(1, "they kept ṣaḥīfahs, personal ḥadīth collections")],
    ["every generation after", "each added to the work of preserving the Sunnah"],
    ["the 3rd century AH, the golden age", k(2, "the six books were compiled: al-kutub al-sittah")],
    ["after them", k(3, "nearly every later collection traces back to them")],
    ["631–676 AH", k(4, "Imām al-Nawawī, who compiled the Arbaʿīn and Riyāḍ al-Ṣāliḥīn")]),
  "the introduction's history of ḥadīth, ending at the books you're studying", "Stable")

# ---------------------------------------------------------------- Riyāḍ al-Ṣāliḥīn
C("riyad", div("Riyāḍ al-Ṣāliḥīn so far: its chapters in order, and what you memorised from each") + table(
    ["chapter", "you memorised"],
    [k(1, "sincerity (ikhlāṣ)"), "7, from Abū Hurayrah"],
    [k(2, "repentance (tawbah)"), "16, from Abū Mūsā al-Ashʿarī"],
    [k(3, "patience (ṣabr)"), "25, from Abū Mālik al-Ashʿarī<br>29, from Usāmah<br>37, from Abū Saʿīd and Abū Hurayrah"],
    [k(4, "truthfulness (ṣidq)"), "54, from Ibn Masʿūd"],
    [k(5, "vigilance (murāqabah)"), "61, from Abū Dharr and Muʿādh<br>62, from Ibn ʿAbbās"],
    [k(6, "taqwā"), "71, from Ibn Masʿūd"],
    [k(7, "certainty and reliance on Allah (yaqīn, tawakkul)"),
     "80, from al-Barāʾ ibn ʿĀzib<br>82, from Umm Salamah<br>83, on leaving the house"]),
  "the book's chapters and the memorised ḥadīth", "A row for each new chapter")

# ---------------------------------------------------------------- Ḥafṣ
C("hafs", div("The four articulation areas, after Ayman Suwayd:") + ul(
    f"{k(1, bd('الجَوْف'))}: where the madd letters come from",
    f"{k(2, bd('الحَلْق'))}: in three parts: top, middle and bottom",
    (f"{k(3, bd('الفَم'))}: in four parts:", ["the upper palate", "the tongue", "the teeth", "the lips"]),
    f"{k(4, bd('الخَيْشُوم'))}: the nasal cavity"),
  "the four areas and the parts of each", "The letters of each area as they are taught")
C("hafs", div("What produces each kind of letter:") + table(
    ["", "produced by", "its articulation point"],
    ["a sākin letter", k(1, "a collision (qarʿ) of two parts of the speech organs"), "specific (muḥaqqaq)"],
    ["a letter with a vowel", k(2, "two parts of the speech organs separating (qalʿ)"), "specific (muḥaqqaq)"],
    ["a madd letter", k(3, "the vocal cords vibrating, the sound shaped by the mouth"),
     k(4, "approximate (muqaddar): the sound hits no particular organ")]),
  "how sound is made, and the specific and approximate articulation points", "Stable")
C("hafs", div("The three madd letters:") + table(
    ["", "after", "the tongue", "the jaw and lips"],
    [bd("ا"), "a fatḥah", k(1, "down"), k(2, "the jaw open")],
    [bd("و"), "a ḍammah", "a little back", k(3, "the lips rounded, like an O")],
    [bd("ي"), "a kasrah", k(4, "its middle rises, up and back"), k(5, "the lower jaw drops a little more")]),
  "the madd alif, wāw and yāʾ side by side", "Stable")

# ---------------------------------------------------------------- World Religions
B("wrel", "Which of the instructor's criteria for a religion does every major East Asian tradition fail?",
  "Exclusivity: they are inclusive", "the first lecture's criteria and the four traditions")
C("wrel", div("The traditions at a glance:") + table(
    ["", "founder", "text"],
    ["Confucianism<br>around 500 BCE", k(1, "Kongzi"), k(2, "the Analects")],
    ["Daoism<br>6th century BCE", k(3, "Laozi, by tradition"), k(4, "the Daodejing")],
    ["Buddhism<br>6th or 5th century BCE", k(5, "Siddhārtha Gautama"), "the Lotus Sutra, for some schools"],
    ["Shinto<br>no founding date", "none", "no major sacred text"]),
  "the four traditions side by side", "A row for each tradition the course adds")
C("wrel", div("Human nature, in Confucian thought:") + table(
    ["", "human nature is …"],
    ["Mengzi (4th century BCE)", k(1, "good: all humans have the potential, in the four sprouts")],
    ["Gaozi, his opponent", k(2, "neutral, like water that flows wherever it is led")],
    ["Xunzi (before 221 BCE)", k(3, "bad: there is no inborn guide, so people need ritual")],
    ["Zhu Xi (1130–1200 CE)", k(4, "good, as Mengzi said: it is principle (li), and evil comes from qi")]),
  "Mengzi, Gaozi, Xunzi and Zhu Xi on one question", "A row for any other thinker on human nature")
C("wrel", div("Buddhism:") + ul(
    "shared by every branch: samsara, karma and nirvana",
    f"the Four Noble Truths: life is suffering; its origin is desire; its cessation is achievable; and the way to it "
    f"is {k(1, 'the Eightfold Path')}",
    (f"two main branches: {k(2, 'Theravāda and Mahāyāna')}", [
        f"in Mahāyāna, the schools built on the Lotus Sutra: {k(3, 'Tiantai, Tendai and Nichiren')}"])),
  "Buddhism's shared beliefs, its truths and path, and its branches", "Schools as they are taught")

# ---------------------------------------------------------------- Python
C("pyth", div("Python's built-in collections:") + ul(
    f"{k(1, code('str'))}: characters · can't change · in order · repeats allowed",
    f"{k(2, code('tuple'))}: values of any type · can't change · in order · repeats allowed",
    f"{k(3, code('list'))}: values of any type · can change · in order · repeats allowed",
    f"{k(4, code('set'))}: values · can change · no order: only membership matters · no repeats",
    f"{k(5, code('dict'))}: keys mapped to values · can change · kept in insertion order · no repeated keys"),
  "strings, tuples, lists, sets and dictionaries side by side", "A row for any new collection type")
C("pyth", div("How a program talks to the web, layer by layer:") + ul(
    f"a {k(1, 'socket')}: one end of a connection, provided by the operating system",
    f"{k(2, 'HTTP')}: the protocol spoken over that connection to fetch documents: a request (verb, path, headers), "
    "then a response (status code, headers, body)",
    f"a web {k(3, 'API')}: a way for programs to ask a server questions over HTTP and get data back"),
  "sockets, HTTP and APIs", "A layer for anything new in networking")
C("pyth", div("How a Python program is built:") + ul(
    (f"a program is one or more {k(1, 'modules')}: files of Python code", [
        (f"a module is a series of {k(2, 'statements')}, which work by side effect: defining functions and classes, "
         "assigning, looping", [
            (f"statements contain {k(3, 'expressions')}, each of which evaluates to a value", [
                f"every value is an {k(4, 'object')}, which has a type and an ID"])])])),
  "modules, statements, expressions and objects", "Stable")

# ---------------------------------------------------------------- Vocabulary
C("vocab", div("Your verbs in the abwāb of family one. Which bāb is each pair from?") + table(
    ["bāb", "your verbs"],
    [k(1, bd("ضَرَبَ يَضْرِبُ")), bd("عَصَمَ يَعْصِمُ") + "<br>" + bd("قَصَدَ يَقْصِدُ")],
    [k(2, bd("كَرُمَ يَكْرُمُ")), bd("كَثُرَ يَكْثُرُ") + "<br>" + bd("فَقُهَ يَفْقُهُ")],
    [k(3, bd("فَتَحَ يَفْتَحُ")), bd("بَعَثَ يَبْعَثُ") + "<br>" + bd("صَدَعَ يَصْدَعُ")],
    [k(4, bd("نَصَرَ يَنْصُرُ")), bd("بَسَطَ يَبْسُطُ") + "<br>" + bd("بَلَغَ يَبْلُغُ")],
    [k(5, bd("سَمِعَ يَسْمَعُ")), bd("شَهِدَ يَشْهَدُ") + "<br>" + bd("قَلِقَ يَقْلَقُ")]),
  "the vocabulary verbs and Ṣarf's six abwāb", "A row for ḥasiba yaḥsibu once a vocab verb from it appears")
C("vocab", div("Your verbs in the mazīd abwāb. Which bāb is each from?") + table(
    ["bāb", "your verbs"],
    [k(1, bd("بَاب الاِسْتِفْعَال") + " (X)"), bd("اِسْتَحَقَّ يَسْتَحِقُّ") + "<br>" + bd("اِسْتَقَامَ يَسْتَقِيمُ")],
    [k(2, bd("بَاب التَّفْعِيل") + " (II)"), bd("صَلَّى يُصَلِّي") + "<br>" + bd("سَلَّمَ يُسَلِّمُ")],
    [k(3, bd("بَاب الاِفْتِعَال") + " (VIII)"), bd("اِعْتَمَدَ يَعْتَمِدُ") + "<br>" + bd("اِخْتَارَ يَخْتَارُ")],
    [k(4, bd("بَاب الإِفْعَال") + " (IV)"), bd("أَعَدَّ يُعِدُّ") + "<br>" + bd("أَكْرَهَ يُكْرِهُ")],
    [k(5, bd("بَاب التَّفَعُّل") + " (V)"), bd("تَحَمَّلَ يَتَحَمَّلُ") + "<br>" + bd("تَقَدَّمَ يَتَقَدَّمُ")],
    [k(6, bd("بَاب المُفَاعَلَة") + " (III)"), bd("عَامَلَ يُعَامِلُ") + "<br>" + bd("قَارَبَ يُقَارِبُ")],
    [k(7, bd("بَاب الاِنْفِعَال") + " (VII)"), bd("اِنْقَضَى يَنْقَضِي")],
    [k(8, bd("بَاب التَّفَاعُل") + " (VI)"), bd("تَطَاوَلَ يَتَطَاوَلُ")]),
  "the vocabulary verbs and Ṣarf's mazīd abwāb", "Stable; swap in clearer examples as the lists grow")

# ---------------------------------------------------------------- ids, decks and the draft
for deck, card, *_ in NEW:
    pfx = META[deck][2]
    n = max(int(c["id"].split("-")[1]) for c in D[deck]["cards"] if c["id"].startswith(pfx + "-"))
    card["id"] = f"{pfx}-{n + 1:03d}"
    D[deck]["cards"].append(card)
for name, d in D.items():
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
cards = lambda c: len(set(re.findall(r"\{\{c(\d+)::", c["text"]))) if c["type"] == "cloze" else 1
TITLE = {"quduri": "Qudūrī", "arbaeen_ahadith": "Arbaʿīn: the ḥadīth", "arbaeen": "Arbaʿīn: the introduction",
         "riyad": "Riyāḍ al-Ṣāliḥīn", "hafs": "Ḥafṣ ijāzah", "wrel": "World Religions II", "pyth": "Python",
         "vocab": "Vocabulary"}
L = ["# Draft — big-picture cards for the other decks (2026-11-27)", "",
     "Status: **approved by the user and built on 2026-11-27.**", "",
     f"**{len(NEW)} notes, {sum(cards(c) for _, c, *_ in NEW)} review cards**, in every deck except Ṣarf and Tasheel "
     "(which have theirs) and the four-card ammā baʿdu deck (nothing there to map).", "",
     "They work like the Ṣarf and Tasheel ones: a map puts a whole structure on one card and hides one piece per card; "
     "a link asks how two parts connect. Each reads “<Science> › Big picture” on its location line and carries the "
     "deck's overview tag. All are appended after the deck's existing cards, since everything they tie together has "
     "been taught. In each map below, [c1: …] is what the first card hides, [c2: …] the second, and so on; cells "
     "with the same number are hidden together.", "",
     "## Flags", "",
     "1. **Qudūrī, the taḥrīmah.** Your notes list it among both the shurūṭ and the arkān of prayer, so the link card "
     "asks for exactly that. The Ḥanafīs discuss which of the two it really is; the card takes no side.",
     "2. **World Religions, Buddhism.** Placing Tiantai, Tendai and Nichiren under Mahāyāna is mine (they are East "
     "Asian Mahāyāna schools); your notes say only that all three are based on the Lotus Sutra.",
     "3. **Python, dictionaries.** “Kept in insertion order” is mine: true since Python 3.7, but not in your notes.",
     "4. **Arbaʿīn, the subjects.** The one-line subject of each ḥadīth in the 1–10 table is my summary.",
     "5. **Vocabulary.** These two cards link your verbs to Ṣarf's abwāb. The rows are deliberately out of the usual "
     "order, so the vowels decide the answer, not the position. None of your verbs is from ḥasiba yaḥsibu yet, so "
     "it has no row.", ""]
for deck in META:
    mine = [(c, t, g) for d, c, t, g in NEW if d == deck]
    if not mine:
        continue
    L += [f"## {TITLE[deck]}", ""]
    for c, ties, grows in mine:
        L += [f"**{c['id']}** ({cards(c)} card{'s' if cards(c) > 1 else ''}): ties together {ties}. Grows with: {grows}.", ""]
        L += ([f"- ‎{show(c['front'])} → {show(c['back'])}", ""] if c["type"] == "basic" else to_md(c["text"]) + [""])
open("drafts/draft_2026-11-27_bigpicture.md", "w").write("\n".join(L) + "\n")
print(len(NEW), "notes,", sum(cards(c) for _, c, *_ in NEW), "cards; draft written")
