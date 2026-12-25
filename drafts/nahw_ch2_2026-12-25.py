"""Tasheel chapter 2, redone from the user's restructured notes (2026-12-25), and chapter 1's corrections.
Every old chapter 2 card is retired ("don't worry about id; I need to relearn this"); chapter 1 is edited in place.
  python3 drafts/nahw_ch2_2026-12-25.py OUTDIR    scratch deck in OUTDIR/x/, and the draft report
  python3 drafts/nahw_ch2_2026-12-25.py --write   rewrite decks/nahw2.json and the lock (after approval)"""
import json, os, re, sys
sys.path.insert(0, "skill/scripts")
from maps import ul, table, to_md
from wrap_arabic import wrap_field

W = sys.argv[1] == "--write"
SESSION = "redo-dec25"
k = lambda n, s: "{{c%d::%s}}" % (n, s)
ar = lambda s: f'<div class="arabic">{s}</div>'
ol = lambda *items: "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"
D = json.load(open("decks/nahw2.json"))
if any(c.get("session") == SESSION for c in D["cards"]):
    sys.exit("chapter 2 was already redone; edit the cards in place instead")
# Old chapter 2 cards that stay, because the new set doesn't cover what they ask (the user, 2026-12-25: "if there are
# old cards whose content is no longer in the notes, they stay right?"). Each moves to the section named here.
STAY = {"irab": [188], "mabni": [212, 213], "munsarif": [300, 321, 322, 323, 324, 325, 326, 328], "endings": [340, 362, 363],
        "review": [357, 365], "number": [370]}
STAYS = {f"nhw-{n}": slug for slug, ns in STAY.items() for n in ns}
CH2 = {f"nhw-{n}" for n in range(185, 376)} - set(STAYS)   # the old chapter 2 cards to retire
NEW, SEC, CUR = [], [], [None, None]   # cards; (slug, title) in order; the current section


def section(slug, title):
    CUR[:] = [slug, title]
    SEC.append((slug, title))


def add(card, mine=False, big=False, at=None):
    for f in ("front", "back", "term", "meaning", "text"):
        if f in card:
            card[f] = wrap_field(card[f])
    slug, title = CUR
    if at is None:
        card.update(science="Naḥw › Big picture" if big else f"Naḥw › {title}",
                    tags=["nahw", "nahw-ch2", f"nahw-{slug}"] + (["nahw-overview"] if big else []))
    card.update(tier=1, session=SESSION)
    NEW.append({"card": card, "slug": slug, "mine": mine, "big": big, "at": at})


B = lambda f, b, **o: add({"type": "basic", "front": f, "back": b}, **o)
T = lambda t, m, **o: add({"type": "bidir", "term": t, "meaning": m}, **o)
C = lambda t, **o: add({"type": "cloze", "text": t, "extra": ""}, **o)
WORD = lambda w, m, **o: T(ar(w), m, **o)


def three(head, q1, q2, q3, **o):
    C(f"<div>{head}</div>" + ol(f"Muʿrab or mabnī? {q1}", f"Its state? {q2}", f"How does it show it? {q3}"), big=True, **o)


# ===================================================================== 11
section("questions", "11 · Three questions for any word")
C("<div>The three questions to ask of any word, in order:</div>" + ol(
    k(1, "Is it muʿrab or mabnī?"), k(2, "What is its state?"), k(3, "How does it show that state?")), big=True)
B("Where does a word's state come from?", "Its job in the sentence, not its ending")
B("How do you describe زَيْدٌ in جَاءَ زَيْدٌ, “Zayd came”?", "Marfūʿ with a visible ḍammah")
B("How do you describe الفَتَى in جَاءَ الفَتَى, “the young man came”?",
  "Marfūʿ with a hidden ḍammah: it is muʿrab, but its alif can't carry the sign")
B("How do you describe هٰذَا in جَاءَ هٰذَا, “this one came”?",
  "In the place of rafʿ, فِي مَحَلِّ رَفْعٍ: it is mabnī, so it has no sign at all")

# ===================================================================== 12
section("irab", "12 · Muʿrab and mabnī: states and signs")
B("What does Tasheel call the core of naḥw?", "Al-muʿrab wa-l-mabnī: the words that change and the words that don't")
T("مُعْرَب (muʿrab)", "a word whose ending changes because of outside factors")
T("مَبْنِيّ (mabnī)", "a word whose ending stays the same, whatever comes before it")
B("From which verb does the word muʿrab come?", "أَعْرَبَ يُعْرِبُ")
C("<div>Muʿrab or mabnī, by kind of word:</div>" + table(
    ["", "muʿrab or mabnī?"],
    ["ism", k(1, "muʿrab by default; a few families are mabnī")],
    ["fiʿl", k(2, "only the muḍāriʿ is muʿrab, and not in all its forms")],
    ["ḥarf", k(3, "always mabnī, and it never has a state")]), big=True)
C("<div>Three sets of names, not to be mixed:</div>" + table(
    ["state: the word's job", "sign on a muʿrab word", "fixed ending of a mabnī word"],
    ["rafʿ", k(1, "ḍammah"), k(1, "mabnī ʿalā al-ḍamm")],
    ["naṣb", k(2, "fatḥah"), k(2, "mabnī ʿalā al-fatḥ")],
    ["jarr", k(3, "kasrah"), k(3, "mabnī ʿalā al-kasr")],
    ["jazm", k(4, "sukūn"), k(4, "mabnī ʿalā al-sukūn")]), big=True)
T("أَنْوَاع الإِعْرَاب (anwāʿ al-iʿrāb)", "the four states: rafʿ, naṣb, jarr and jazm")
T("أَنْوَاع البِنَاء (anwāʿ al-bināʾ)", "the four fixed endings: ḍamm, fatḥ, kasr and sukūn")
B("What is wrong with calling a word “mabnī ʿalā al-rafʿ”?",
  "Rafʿ is a state, a job. A fixed ending is only a sound, so it is mabnī ʿalā al-ḍamm")
C("What a word is called in each state: in rafʿ, " + k(1, "marfūʿ") + "; in naṣb, " + k(2, "manṣūb") + "; in jarr, "
  + k(3, "majrūr") + "; in jazm, " + k(4, "majzūm") + ".")
B("Which state belongs to isms only?", "Jarr")
B("Which state belongs to fiʿls only?", "Jazm")
T("عَلَامَات الإِعْرَاب (ʿalāmāt al-iʿrāb)", "the signs that show a word's state")
T("بِالحَرَكَات (bi-l-ḥarakāt)", "showing the state by a vowel sign: ḍammah, fatḥah, kasrah or sukūn")
T("بِالحُرُوف (bi-l-ḥurūf)", "showing the state by a letter that changes: wāw, alif or yāʾ")
B("In جَاءَ أَبُوكَ, “your father came”, what is the sign of rafʿ?", "The wāw, and only the wāw: it shows its state by a letter")

# ===================================================================== 13
section("lafzi", "13 · Lafẓī and maḥallī")
B("إِعْرَاب لَفْظِيّ (iʿrāb lafẓī)", "a muʿrab word's own ending carries the state, whether or not you can hear it")
B("إِعْرَاب مَحَلِّيّ (iʿrāb maḥallī)", "a mabnī word's place in the sentence has a state, though its ending never changes")
B("إِعْرَاب ظَاهِر (iʿrāb ẓāhir)", "visible: you can hear the sign on the ending")
B("إِعْرَاب مُقَدَّر (iʿrāb muqaddar)", "hidden: the sign is there, but the ending can't carry it")
C("<div>How a word holds its state:</div>" + ul(
    (f"{k(1, 'lafẓī')}: on its own ending, because it is muʿrab", [
        f"{k(2, 'ẓāhir')}: you hear the sign, as in جَاءَ زَيْدٌ",
        f"{k(3, 'muqaddar')}: the ending can't carry it, as in جَاءَ الفَتَى"]),
    f"{k(4, 'maḥallī')}: by its position only, because it is mabnī, as in جَاءَ هٰذَا"), big=True)
B("Neither الفَتَى nor هٰذَا shows its state. What question tells you which is muqaddar and which maḥallī?",
  "Is the word mabnī? الفَتَى isn't: it has a sign that can't be pronounced (muqaddar). هٰذَا is: it has no sign, only "
  "a position (maḥallī)")
B("Why do we give a mabnī ism a state at all, when its ending can't show one?",
  "Every ism in a sentence needs a state, so we describe its position")
C("<div>Five kinds of word hide a sign:</div>" + table(
    ["the word", "hidden in", "for example"],
    [k(1, "ism maqṣūr: ends in an alif"), "rafʿ, naṣb, jarr", k(1, "الفَتَى")],
    [k(2, "an ism joined to “my” yāʾ"), "rafʿ, naṣb, jarr", k(2, "كِتَابِي")],
    [k(3, "ism manqūṣ: ends in a yāʾ after a kasrah"), "rafʿ, jarr", k(3, "القَاضِي")],
    [k(4, "a muḍāriʿ ending in an alif"), "rafʿ, naṣb", k(4, "يَسْعَى")],
    [k(5, "a muḍāriʿ ending in a wāw or yāʾ"), "rafʿ", k(5, "يَدْعُو")]), big=True)
B("Some books divide iʿrāb into lafẓī, taqdīrī and maḥallī. What do lafẓī and taqdīrī mean there?",
  "Lafẓī is only the visible kind (our ẓāhir), and taqdīrī is the hidden kind (our muqaddar)")
B("What do we say of a ḥarf's iʿrāb, since it never has a state?",
  "لَا مَحَلَّ لَهُ مِنَ الإِعْرَابِ: it has no place in iʿrāb")

# ===================================================================== 14
section("fil-irab", "14 · Which verbs are muʿrab")
C("<div>Which verbs are mabnī, and which are muʿrab:</div>" + ul(
    f"always mabnī: {k(1, 'the māḍī')} and {k(2, 'the amr')}",
    (f"muʿrab: {k(3, 'the muḍāriʿ')}, with {k(4, 'rafʿ')} as its default, except", [
        f"with the feminine plural nūn, يَكْتُبْنَ: {k(5, 'mabnī ʿalā al-sukūn')}",
        f"with the nūn of emphasis attached directly, لَيَكْتُبَنَّ: {k(6, 'mabnī ʿalā al-fatḥ')}"])), big=True)
C("<div>How the muʿrab muḍāriʿ shows its state:</div>" + table(
    ["the ending", "rafʿ", "naṣb", "jazm"],
    ["sound", "ḍammah", "fatḥah", "sukūn"],
    ["an alif", k(1, "hidden ḍammah"), k(1, "hidden fatḥah"), k(2, "the alif drops")],
    ["a wāw or yāʾ", k(3, "hidden ḍammah"), k(4, "fatḥah"), k(5, "the last letter drops")],
    ["the nūn of iʿrāb", k(6, "the nūn stays"), k(7, "the nūn drops"), k(7, "the nūn drops")]), big=True)
B("Which forms of the muḍāriʿ end in the nūn of iʿrāb?",
  "The duals, the masculine plurals, and “you” feminine singular")
T("نُون الوِقَايَة (nūn al-wiqāyah)", "the nūn of protection, between a verb and the speaker's yāʾ")
B("Why is there a nūn in ضَرَبَنِي, “he hit me”?",
  "The speaker's yāʾ needs a kasrah before it, and a verb can't take one there. The nūn carries it instead")

# ===================================================================== 15
section("mabni", "15 · Why some isms are mabnī")
B("Isms are muʿrab by default. Why are some of them mabnī?",
  "They resemble a ḥarf: in dependence, in form, or in meaning")
B("Why is الَّذِي mabnī?", "It resembles a ḥarf in dependence: it needs another word, its ṣilah, to complete its meaning")
B("Why are pronouns such as تُ and نَا mabnī?", "They resemble a ḥarf in form: they have fewer than three letters")
B("Why is a question word such as مَتَى mabnī?", "It resembles a ḥarf in meaning: it does the job of one, asking a question")
C("<div>The eight families of mabnī isms:</div>" + ol(
    k(1, "pronouns") + ": هُوَ", k(2, "relative isms") + ": الَّذِي", k(3, "pointing isms") + ": هٰذَا",
    k(4, "isms with verb meanings") + ": آمِينَ", k(5, "sound isms") + ": أُفّ",
    k(6, "some time and place words") + ": إِذَا", k(7, "stand-in words") + ": كَمْ",
    k(8, "compound numbers") + ": أَحَدَ عَشَرَ"), big=True)

# ===================================================================== 16
section("damair", "16 · Mabnī isms: pronouns")
T("ضَمِير مُنْفَصِل (ḍamīr munfaṣil)", "a pronoun that stands alone")
T("ضَمِير مُتَّصِل (ḍamīr muttaṣil)", "a pronoun attached to a word")
C("<div>The five groups of pronouns:</div>" + table(
    ["state", "separate", "attached"],
    [k(1, "rafʿ"), "هُوَ, he", "the tāʾ in نَصَرْتُ, I helped"],
    [k(2, "naṣb"), "إِيَّاكَ, you", "the kāf in نَصَرَكَ, he helped you"],
    [k(3, "jarr"), k(4, "none: always attached"), "the kāf in لَكَ, for you"]), big=True)
T("ضَمِير بَارِز (ḍamīr bāriz)", "a visible pronoun: it is written in the wording")
T("ضَمِير مُسْتَتِر (ḍamīr mustatir)", "a hidden pronoun: it is understood from the verb")
C("Where the subject pronoun is hidden: in the māḍī, " + k(1, "he and she") + "; in the muḍāriʿ, "
  + k(2, "he, she, you (masculine singular), I and we") + "; in the amr, " + k(3, "you (masculine singular)") + ".")
B("In نَصَرَتْ, “she helped”, what is the tāʾ?", "Only the mark of the feminine. The pronoun, she, is hidden")
B("What makes ḍamīr al-shaʾn different from a normal pronoun?",
  "It opens a sentence and is explained by what comes after it. A normal pronoun refers back to something already "
  "mentioned")
B("In قُلْ هُوَ اللَّهُ أَحَدٌ (112:1), what kind of pronoun is هُوَ?", "Ḍamīr al-shaʾn")
B("In فَإِنَّهَا لَا تَعْمَى الأَبْصَارُ (22:46), what kind of pronoun is the هَا?",
  "Ḍamīr al-qiṣṣah: the same thing as ḍamīr al-shaʾn, but feminine")
T("ضَمِير الفَصْل (ḍamīr al-faṣl)", "the separating pronoun: it comes between a mubtadaʾ and a definite khabar")
B("In أُولٰئِكَ هُمُ المُفْلِحُونَ (2:5), what does the pronoun هُمُ do?",
  "It adds emphasis, and shows that المُفْلِحُونَ is the khabar, not a ṣifah")

# ===================================================================== 17
section("mawsul", "17 · Mabnī isms: relative isms")
T("اِسْم مَوْصُول (ism mawṣūl)", "a relative ism: it can't be a complete part of a sentence without its ṣilah")
T("صِلَة (ṣilah)", "the statement after an ism mawṣūl that completes its meaning, generally a jumlah khabariyyah")
T("عَائِد (ʿāʾid)", "the pronoun inside the ṣilah that refers back to the ism mawṣūl")
B("What is the ṣilah's place in iʿrāb?", "It has none")
B("In which two ways can the ʿāʾid appear?", "Visible (bāriz) or hidden (mustatir)")
C("<div>Taking apart رَأَيْتُ الَّذِي أُخْتُهُ طَبِيبَةٌ, “I saw the one whose sister is a doctor”:</div>" + ul(
    "الَّذِي: " + k(1, "the ism mawṣūl") + ", " + k(2, "in the place of naṣb, as the mafʿūl bihi"),
    "أُخْتُهُ طَبِيبَةٌ: " + k(3, "the ṣilah"), "the ـهُ of أُخْتُهُ: " + k(4, "the ʿāʾid")), big=True)
RTL = '<div class="arabic"><table dir="rtl" style="color: inherit">%s</table></div>'
th, td = (lambda s, a="": f'<th class="arabic"{a}>{s}</th>'), (lambda s, a="": f'<td class="arabic"{a}>{s}</td>')
tr = lambda *c: "<tr>" + "".join(c) + "</tr>"
HEAD = tr(th(""), th("مُفْرَد"), th("مُثَنًّى"), th("جَمْع"))
C(RTL % (HEAD + tr(th("مُذَكَّر"), td(k(1, "الَّذِي")), td(k(2, "اللَّذَانِ / اللَّذَيْنِ")), td(k(3, "الَّذِينَ")))
         + tr(th("مُؤَنَّث"), td(k(4, "الَّتِي")), td(k(5, "اللَّتَانِ / اللَّتَيْنِ")), td(k(6, "اللَّاتِي / اللَّوَاتِي")))))
B("Which relative isms change their ending with the state?",
  "The duals: اللَّذَانِ and اللَّتَانِ in rafʿ, اللَّذَيْنِ and اللَّتَيْنِ in naṣb and jarr. أَيٌّ and أَيَّةٌ are normally muʿrab too")
B("Without vowels, how does the spelling tell اللذين, the dual, from الذين, the plural?",
  "The dual is written with two lāms, the plural with one")
B("Which relative isms are used for every gender and number?", "مَنْ and مَا")
B("How are the relative isms مَنْ and مَا divided?", "مَنْ is for intelligent beings, مَا for non-intelligent ones")
B("As relative isms, what do أَيٌّ and أَيَّةٌ mean?", "أَيٌّ means الَّذِي, and أَيَّةٌ means الَّتِي")
B("In الضَّارِبُ, “the one who hits”, what is the al-?",
  "An ism mawṣūl, not simply “the”: it does this before an ism fāʿil or ism mafʿūl")

# ===================================================================== 18
section("ishara", "18 · Mabnī isms: pointing isms")
C(RTL % (tr(th("لِلْقَرِيبِ", " colspan=4")) + HEAD
         + tr(th("مُذَكَّر"), td(k(1, "هٰذَا")), td(k(2, "هٰذَانِ / هٰذَيْنِ")), td(k(3, "هٰؤُلَاءِ"), " rowspan=2"))
         + tr(th("مُؤَنَّث"), td(k(4, "هٰذِهِ")), td(k(5, "هَاتَانِ / هَاتَيْنِ")))))
C(RTL % (tr(th("لِلْبَعِيدِ", " colspan=4")) + HEAD
         + tr(th("مُذَكَّر"), td(k(1, "ذٰلِكَ")), td(k(2, "ذَانِكَ / ذَيْنِكَ")), td(k(3, "أُولٰئِكَ"), " rowspan=2"))
         + tr(th("مُؤَنَّث"), td(k(4, "تِلْكَ")), td(k(5, "تَانِكَ / تَيْنِكَ")))))
T("القَرِيب (al-qarīb), of pointing isms", "the near ones, such as هٰذَا")
T("البَعِيد (al-baʿīd), of pointing isms", "the far ones, such as ذٰلِكَ")
B("Which pointing isms change their ending with the state?",
  "The duals: an alif in rafʿ (هٰذَانِ), a yāʾ in naṣb and jarr (هٰذَيْنِ), and the others likewise")
B("Which near pointing isms write out the alif after the hāʾ, instead of a small dagger alif?",
  "Only the feminine duals: هَاتَانِ and هَاتَيْنِ")
B("Which far pointing isms have a dagger alif?", "ذٰلِكَ and أُولٰئِكَ")
B("Which letter of أُولٰئِكَ is written but silent?", "The wāw")
B("Which part of هٰذَا and ذٰلِكَ is the actual ism ishārah?", "ذَا: the rest is added before or after it")
B("What is the هَا at the start of هٰذَا?", "A ḥarf of tanbīh, for getting attention; it isn't part of the ism ishārah")
B("What is the kāf at the end of ذٰلِكَ?", "Ḥarf al-khiṭāb, for addressing someone; it isn't a pronoun")
B("ذٰلِكَ can become ذٰلِكُمْ. What does the ending match?",
  "The people being spoken to, here a group; not the thing pointed at")
B("What does the lām in ذٰلِكَ mark?", "Distance")

# ===================================================================== 19
section("asma-afal", "19 · Mabnī isms: verb meanings and sounds")
T("أَسْمَاء الأَفْعَال (asmāʾ al-afʿāl)", "isms that have the meaning of a fiʿl but don't accept its signs")
B("How did the grammarians class words like هَيْهَاتَ, which fit neither the ism nor the fiʿl?",
  "As isms that carry a tense")
B("After an ism fiʿl with a māḍī meaning, what is the noun?", "Its fāʿil, so it is marfūʿ")
B("In an ism fiʿl with an amr meaning, where is the doer, and what state is the object in?",
  "The doer is a hidden “you”; any object is manṣūb")
for w, m in (("هَيْهَاتَ", "it is far off, far from happening"), ("شَتَّانَ", "how different they are"),
             ("سَرْعَانَ", "how quickly it happened"), ("آمِينَ", "answer, accept"),
             ("رُوَيْدَ", "go easy, give respite"), ("بَلْهَ", "leave it"), ("دُونَكَ ، هَا", "take it"),
             ("عَلَيْكَ", "hold on to it"), ("حَيَّ ، حَيَّهَلْ", "come to it, hurry to it"), ("هَيْتَ", "come"),
             ("هَلُمَّ", "come, or bring"), ("صَهْ", "be quiet"), ("مَهْ", "stop that"),
             ("فَقَطْ", "only, that's enough")):
    WORD(w, f"{m} (an ism fiʿl)")
B("Which words for “come” and “give” do most grammarians count as verbs, not as asmāʾ al-afʿāl?",
  "تَعَالَ and هَاتِ")
T("أَسْمَاء الأَصْوَات (asmāʾ al-aṣwāt)", "sound isms: words that stand for sounds")
for w, m in (("أُحْ أُحْ", "the sound of coughing"), ("أُفّ", "a sound of pain, discomfort or annoyance"),
             ("بَخْ", "a sound of happiness or pleasure"), ("نَخْ", "the sound for making a camel sit"),
             ("غَاقْ", "the caw of a crow")):
    WORD(w, m)

# ===================================================================== 20
section("zuruf", "20 · Mabnī isms: time and place words")
C("<div>The word ẓarf has three meanings:</div>" + ol(
    k(1, "a word that means a time or place"), k(2, "in Ṣarf, a derived ism on a pattern of time or place"),
    k(3, "another name for the mafʿūl fīhi")))
T("ظَرْف زَمَان (ẓarf zamān)", "a word of time: it answers “when?”")
T("ظَرْف مَكَان (ẓarf makān)", "a word of place: it answers “where?”")
B("Name a ẓarf that isn't mabnī.", "يَوْم, day: it is muʿrab")
B("What is a mabnī ẓarf's usual job, and so its usual place?", "Mafʿūl fīhi, so it is usually in the place of naṣb")
for w, m in (("إِذْ", "when (in the past)"), ("إِذَا", "when (in the future), or if"),
             ("مَتَى", "when? or, as a conditional, whenever"), ("أَيَّانَ", "when? usually about the future"),
             ("كَيْفَ", "how? asking about a state or condition"), ("أَمْسِ", "yesterday"),
             ("قَطُّ", "never (in the past)"),
             ("عَوْضُ", "never (in the future)"), ("حَيْثُ", "where, followed by a sentence"),
             ("أَيْنَ", "where? or, as a conditional, wherever"), ("لَدَى ، لَدُنْ", "close in meaning to عِنْدَ: at, with, from")):
    WORD(w, m)
B("إِذْ can come before a muḍāriʿ, and إِذَا before a māḍī. What time does each still give?",
  "إِذْ gives the past, and إِذَا the future, whatever verb follows")
B("Besides “when”, what two things can إِذْ show?", "Suddenness (fujāʾiyyah), or a reason, “because” (taʿlīliyyah)")
B("Both مَتَى and إِذَا can set a condition and its result. How do they differ?",
  "مَتَى makes both verbs majzūm; إِذَا makes neither")
B("What does قَطُّ emphasise, and what does عَوْضُ?", "قَطُّ, a negated māḍī; عَوْضُ, a negated muḍāriʿ")
B("مُنْذُ can be a ẓarf. How do we class it instead?", "As a ḥarf of jarr")
for w, m in (("قَبْلَ", "before"), ("بَعْدَ", "after"), ("قُدَّامَ", "in front of"), ("خَلْفَ", "behind"),
             ("تَحْتَ", "under"), ("فَوْقَ", "above")):
    WORD(w, m)
C("<div>A directional word, of place or time, needs a muḍāf ilayhi. What happens to it decides the ending:</div>" + table(
    ["the muḍāf ilayhi is", "so the word is"],
    ["mentioned:<br>بَعْدَ الصَّلَاةِ", k(1, "muʿrab: a fatḥah, or a kasrah after a ḥarf of jarr")],
    ["left out, but understood:<br>مِنْ بَعْدُ", k(2, "mabnī ʿalā al-ḍamm")],
    ["left out, and not intended:<br>قَبْلًا", k(3, "muʿrab, with tanwīn")]), big=True)
B("In لِلَّهِ الأَمْرُ مِنْ قَبْلُ وَمِنْ بَعْدُ (30:4), why are قَبْلُ and بَعْدُ mabnī?",
  "They are waiting for a muḍāf ilayhi that is understood but left out, so they depend on another word, just like a ḥarf")
WORD("عِنْدَ", "at, with")
B("Why does عِنْدَ never take the fixed ḍamm of قَبْلُ and بَعْدُ?", "It always keeps its muḍāf ilayhi")

# ===================================================================== 21
section("kinayat", "21 · Mabnī isms: stand-in words and compound numbers")
T("الكِنَايَات (al-kināyāt)", "stand-in words: isms that stand in for something left unnamed")
C("The stand-in words كَمْ and كَذَا stand for " + k(1, "an unspecified amount") + "; كَيْتَ and ذَيْتَ stand for "
  + k(2, "unspecified words or events") + ".")
C("<div>Kam and kadhā:</div>" + table(
    ["", "its job", "the noun after it"],
    ["kam al-istifhāmiyyah", k(1, "asks “how many?”"), k(2, "singular and manṣūb:<br>كَمْ كِتَابًا قَرَأْتَ")],
    ["kam al-khabariyyah", k(3, "exclaims “so many!”"), k(4, "majrūr, singular or plural:<br>كَمْ كِتَابٍ قَرَأْتُ")],
    ["kadhā", k(5, "states an unnamed amount"), k(6, "singular and manṣūb:<br>عِنْدِي كَذَا دِرْهَمًا")]), big=True)
B("How does the noun after كَمْ tell you which kam it is?", "Naṣb means a question, and jarr an exclamation")
WORD("كَيْتَ وَكَيْتَ", "such and such: قَالَ كَيْتَ وَكَيْتَ, he said such and such")
T("المُرَكَّب البِنَائِيّ (al-murakkab al-bināʾī)", "the compound numbers, 11 to 19")
B("What is the ending of أَحَدَ عَشَرَ, eleven, fixed on?", "Both parts are mabnī ʿalā al-fatḥ")
B("Which number from 11 to 19 has a muʿrab part, and how does it change?",
  "Twelve. Its first part changes like a dual: اِثْنَا in rafʿ, اِثْنَيْ in naṣb and jarr")

# ===================================================================== 22
section("munsarif", "22 · Munṣarif and ghayr munṣarif")
T("مُنْصَرِف (munṣarif)", "a muʿrab ism that takes tanwīn and all three vowels, such as كِتَابٌ")
T("غَيْر مُنْصَرِف (ghayr munṣarif), also المَمْنُوع مِنَ الصَّرْف",
  "a muʿrab ism that takes neither tanwīn nor a kasrah, such as أَحْمَدُ")
B("What does ṣarf mean in المَمْنُوع مِنَ الصَّرْف?", "Tanwīn, not the science of Ṣarf")
B("With which sign does a ghayr munṣarif ism show jarr?", "A fatḥah: مَرَرْتُ بِأَحْمَدَ")
B("When is an ism ghayr munṣarif?", "Only when a cause makes it so. The default is munṣarif")
B("In which two cases does a ghayr munṣarif ism take its kasrah back?",
  "With al-, as in فِي المَسَاجِدِ; and as a muḍāf, as in فِي أَحْسَنِ تَقْوِيمٍ (95:4)")
B("How many causes make an ism ghayr munṣarif?", "One strong cause, or two weak ones: a strong cause counts as two")
B("How is being ghayr munṣarif a separate question from having a hidden sign?",
  "A hidden sign is about whether you can hear it. Ghayr munṣarif is about whether the word accepts tanwīn and kasrah")
B("الفَتَى and الذِّكْرَى both end in an alif maqṣūrah. How do you tell which one is ghayr munṣarif?",
  "Take off the al-: فَتًى gets tanwīn, so it is munṣarif; ذِكْرَى never does")
C("The two strong causes: " + k(1, "being a jamʿ muntahā al-jumūʿ") + ", and " + k(2, "ending in the alif of femininity") + ".")
T("جَمْع مُنْتَهَى الجُمُوع (jamʿ muntahā al-jumūʿ)",
  "the ultimate plural: a broken plural shaped like مَفَاعِل or مَفَاعِيل")
C("<div>After its alif, a jamʿ muntahā al-jumūʿ has one of these:</div>" + ul(
    k(1, "two voweled letters") + ": مَسَاجِدُ", k(2, "one letter with a shaddah") + ": دَوَابُّ",
    k(3, "three letters, the middle one sākin") + ": مَفَاتِيحُ"))
B("أَسَاتِذَةٌ, teachers, has the shape of an ultimate plural. Why does it take tanwīn?",
  "It ends in a tāʾ marbūṭah, and that makes it munṣarif")
T("أَلِف مَقْصُورَة (alif maqṣūrah)", "a final alif with no hamzah after it, as in ذِكْرَى and حُبْلَى")
T("أَلِف مَمْدُودَة (alif mamdūdah)", "a final alif followed by a hamzah, as in صَحْرَاء and حَمْرَاء")
B("عُلَمَاء, scholars, isn't a name and isn't feminine by biology. Why is it ghayr munṣarif?",
  "It ends in an alif mamdūdah, and the alif of femininity is a strong cause in any word")
B("مَدْرَسَةٌ ends in a sign of femininity. Why does it take tanwīn?",
  "A tāʾ marbūṭah isn't a strong cause. It only works together with being a name")
B("How must two weak causes pair up?", "One from the meaning, being a name or an adjective, with one from the form")
T("العَلَمِيَّة (al-ʿalamiyyah)", "being a proper name: a weak cause of meaning")
T("الوَصْفِيَّة (al-waṣfiyyah)", "being an adjective: a weak cause of meaning")
C("<div>The six weak causes of form, and what each can pair with:</div>" + table(
    ["cause", "pairs with", "for example"],
    [k(1, "leaving an original form (al-ʿadl)"), (k(7, "a name or an adjective"), 3, "rows"), "عُمَر، ثُلَاث"],
    [k(2, "the pattern of a verb (wazn al-fiʿl)"), "أَحْمَد، أَكْبَر"],
    [k(3, "an extra alif and nūn"), "عُثْمَان، سَكْرَان"],
    [k(4, "being feminine (al-taʾnīth)"), (k(8, "a name only"), 3, "rows"), "فَاطِمَة، زَيْنَب"],
    [k(5, "being non-Arab (al-ʿujmah)"), "إِبْرَاهِيم، يُوسُف"],
    [k(6, "being a compound (al-tarkīb)"), "بَعْلَبَكّ، حَضْرَمَوْت"]), big=True)
B("العَدْل (al-ʿadl), as a cause", "the word is said to have left its original form")
B("وَزْن الفِعْل (wazn al-fiʿl), as a cause", "the word is on the pattern of a verb")
B("التَّأْنِيث (al-taʾnīth), as a cause", "the word is feminine, by its tāʾ marbūṭah or by its meaning only")
B("العُجْمَة (al-ʿujmah), as a cause", "the word is a non-Arab name")
B("التَّرْكِيب (al-tarkīb), as a cause", "the word is two words fused into one name")
B("Why is مُحَمَّدٌ munṣarif, though it is a name?", "Being a name is only one weak cause, and it has no cause of form beside it")
for w, m in (("أَحْمَد", "It is a name, on the pattern of a verb"),
             ("أَكْبَر", "It is an adjective, on the pattern of a verb"),
             ("طَلْحَة", "It is a name, and it ends in a tāʾ marbūṭah, though it names a man"),
             ("زَيْنَب", "It is a name, and it is feminine by its meaning"),
             ("إِبْرَاهِيم", "It is a name, and it is non-Arab"),
             ("عُثْمَان", "It is a name, with an extra alif and nūn"),
             ("أُخَر", "It is an adjective, “others”, that has left its original form"),
             ("مَفَاتِيح", "One strong cause: it is a jamʿ muntahā al-jumūʿ")):
    B(f"Why is {w} ghayr munṣarif?", m)
B("Why do نُوحٌ and لُوطٌ take tanwīn, though they are non-Arab names?",
  "A non-Arab name of three letters with a sākin middle stays munṣarif")
B("How is هِنْد treated, a feminine name of three letters with a sākin middle?", "Either way: munṣarif or ghayr munṣarif")
B("What must be true of the alif and nūn for them to count as a cause?", "They must be extra, not part of the root")
B("سَكْرَان is ghayr munṣarif, but سَيْفَانٌ, tall and slim, isn't. What makes the difference?",
  "The feminine. سَيْفَان adds a tāʾ marbūṭah, سَيْفَانَة; سَكْرَان doesn't, it has سَكْرَى")
B("Why did the grammarians say that عُمَر came from عَامِر?",
  "عُمَر never takes tanwīn, yet shows only one cause, being a name. Leaving an original form gave it a second")
B("What does the adjective ثُلَاث stand for, showing its change of form (al-ʿadl)?", "“Three, three”: three at a time")

# ===================================================================== 23
section("endings", "23 · How each muʿrab ism shows its state")
C("<div>How each type of ism shows its state:</div>" + table(
    ["type", "rafʿ", "naṣb", "jarr"],
    ["ṣaḥīḥ, or a broken plural:<br>رَجُلٌ، رِجَالٌ", "ḍammah", "fatḥah", "kasrah"],
    ["sound feminine plural:<br>مُسْلِمَاتٌ", k(1, "ḍammah"), k(1, "kasrah"), k(1, "kasrah")],
    ["ghayr munṣarif:<br>عُمَرُ", k(2, "ḍammah"), k(2, "fatḥah"), k(2, "fatḥah")],
    ["the six isms, muḍāf:<br>أَخُوكَ", k(3, "wāw"), k(3, "alif"), k(3, "yāʾ")],
    ["dual:<br>رَجُلَانِ", k(4, "alif"), k(4, "yāʾ"), k(4, "yāʾ")],
    ["sound masculine plural:<br>مُسْلِمُونَ", k(5, "wāw"), k(5, "yāʾ"), k(5, "yāʾ")],
    ["maqṣūr, or joined to “my”:<br>الهُدَى، كِتَابِي", k(6, "hidden"), k(6, "hidden"), k(6, "hidden")],
    ["manqūṣ:<br>القَاضِي", k(7, "hidden"), k(7, "fatḥah"), k(7, "hidden")],
    ["sound masculine plural with “my”:<br>مُسْلِمِيَّ", k(8, "hidden wāw"), k(8, "yāʾ"), k(8, "yāʾ")]).replace("6px 8px", "6px 5px"), big=True)
B("رَجُلَيْنِ and مُسْلِمِينَ both end in a yāʾ and nūn. How do you tell the dual from the plural?",
  "By the vowel before the yāʾ: a fatḥah in the dual, a kasrah in the plural")
B("Which words take the dual's endings without being duals of a noun?",
  "اِثْنَانِ and اِثْنَتَانِ, two; and كِلَا and كِلْتَا, both, when attached to a pronoun")
B("Which words take the sound masculine plural's endings without being one?",
  "أُولُو, possessors of; and the tens from عِشْرُونَ, 20, to تِسْعُونَ, 90")
T("الاِسْم الصَّحِيح (al-ism al-ṣaḥīḥ), in Naḥw", "an ism that doesn't end in a ḥarf ʿillah")
B("How does ṣaḥīḥ in Naḥw differ from ṣaḥīḥ in Ṣarf?", "In Naḥw only the last letter matters")
T("القَائِم مَقَامَ الصَّحِيح (al-qāʾim maqām al-ṣaḥīḥ)",
  "an ism ending in a wāw or yāʾ after a sukūn, such as ظَبْيٌ: easy to pronounce, so it acts like a ṣaḥīḥ")
T("الأَسْمَاء السِّتَّة المُكَبَّرَة (al-asmāʾ al-sittah al-mukabbarah)",
  "six isms, not diminutive, that show their state by letters when they are muḍāf")
C("<div>The six isms:</div>" + ol(
    f"father: {k(1, 'أَب')}", f"brother: {k(2, 'أَخ')}", f"in-law: {k(3, 'حَم')}", f"mouth: {k(4, 'فَم')}",
    f"a thing left unnamed: {k(5, 'هَن')}", f"possessor of: {k(6, 'ذُو')}"))
B("What does mukabbarah mean, of the six isms?", "Not diminutive (muṣaghghar)")
C("<div>The six isms, by what they are joined to:</div>" + table(
    ["", "signs", "for example"],
    ["muḍāf to anything but “my” yāʾ", k(1, "letters: wāw, alif, yāʾ"), k(1, "أَبُوكَ، أَبَاكَ، أَبِيكَ")],
    ["muḍāf to “my” yāʾ", k(2, "hidden"), "أَبِي"],
    ["not muḍāf", k(3, "ḍammah, fatḥah, kasrah"), k(3, "أَبٌ، أَبًا، أَبٍ")]))
B("Besides being muḍāf and not diminutive, what must one of the six isms be to take letters?", "Singular")
B("What must happen to فَم, mouth, before it takes letters as its signs?", "Its mīm drops: فُوكَ, فَاكَ, فِيكَ", mine=True)
B("Which of the six isms is always muḍāf?", "ذُو, possessor of")
B("What is the plural of ذُو, and how does it show its state?", "أُولُو; like the sound masculine plural")
T("الاِسْم المَقْصُور (al-ism al-maqṣūr)", "an ism that ends in alif maqṣūrah, such as الفَتَى")
B("Why does an ism maqṣūr hide all three signs?", "An alif can't carry any vowel")
T("الاِسْم المَنْقُوص (al-ism al-manqūṣ), in Naḥw", "an ism that ends in a yāʾ after a kasrah, such as القَاضِي")
B("Why does an ism manqūṣ hide its ḍammah and kasrah, but show its fatḥah?",
  "On its yāʾ, a ḍammah or kasrah is heavy, and a fatḥah is light")
C("<div>The yāʾ of the ism manqūṣ:</div>" + table(
    ["state", "nakirah", "with al-, or muḍāf"],
    ["rafʿ", k(1, "it drops:<br>قَاضٍ"), k(2, "it stays:<br>القَاضِي")],
    ["naṣb", k(3, "it returns, with an alif:<br>قَاضِيًا"), k(4, "it takes a fatḥah:<br>القَاضِيَ")],
    ["jarr", k(1, "it drops:<br>قَاضٍ"), k(2, "it stays:<br>القَاضِي")]))
B("What does the tanwīn of قَاضٍ tell you about its state?", "Nothing: قَاضٍ is its form in both rafʿ and jarr")

# ---- the three questions, put to work: one word from each part of the chapter
three("Three questions on أَحْمَدَ in مَرَرْتُ بِأَحْمَدَ, “I passed by Aḥmad”:",
      k(1, "Muʿrab, but ghayr munṣarif: a name on the pattern of a verb"), k(2, "Jarr, after بِ"),
      k(3, "A visible fatḥah, in place of the kasrah"), mine=True)
three("Three questions on القَاضِي in مَرَرْتُ بِالقَاضِي, “I passed by the judge”:",
      k(1, "Muʿrab: an ism manqūṣ"), k(2, "Jarr, after بِ"),
      k(3, "A hidden kasrah: it is too heavy on the yāʾ"), mine=True)
three("Three questions on أَبُوكَ in جَاءَ أَبُوكَ, “your father came”:",
      k(1, "Muʿrab: one of the six isms, and muḍāf"), k(2, "Rafʿ: it is the fāʿil"), k(3, "A visible wāw"), mine=True)
three("Three questions on مُسْلِمَاتٍ in رَأَيْتُ مُسْلِمَاتٍ, “I saw Muslim women”:",
      k(1, "Muʿrab: a sound feminine plural"), k(2, "Naṣb: it is the mafʿūl bihi"),
      k(3, "A visible kasrah, in place of the fatḥah"), mine=True)
three("Three questions on the kāf in نَصَرَكَ, “he helped you”:",
      k(1, "Mabnī: a pronoun"), k(2, "Naṣb: it is the mafʿūl bihi"),
      k(3, "It doesn't: it is only in the place of naṣb"), mine=True)
three("Three questions on يَدْعُ in لَمْ يَدْعُ, “he didn't call”:",
      k(1, "Muʿrab: a muḍāriʿ with neither of the two nūns that make it mabnī"), k(2, "Jazm, after لَمْ"),
      k(3, "Its last letter, the wāw, has dropped"), mine=True)

# ===================================================================== 24
section("review", "24 · Review: definiteness and gender")
T("نَكِرَة (nakirah)", "an indefinite ism: the default")
T("مَعْرِفَة (maʿrifah)", "a definite ism: it refers to something specific")
C("<div>The seven types of maʿrifah:</div>" + ul(
    ("definite by nature:", [k(1, "the ḍamīr, a pronoun"), k(2, "the ʿalam, a proper name"), k(3, "the ism ishārah"),
                              k(4, "the ism mawṣūl")]),
    ("made definite:", [k(5, "with al- added"), k(6, "muḍāf to a maʿrifah"), k(7, "the munādā, the one being called")])))
T("عَلَم (ʿalam)", "a proper name")
B("Of the four isms that are definite by nature, which one is muʿrab?", "The ʿalam. The other three are mabnī families",
  big=True)
T("مُذَكَّر (mudhakkar)", "masculine: an ism without any sign of femininity")
T("مُؤَنَّث (muʾannath)", "feminine")
C("<div>Isms that are always feminine:</div>" + ul(
    k(1, "names of females, and words that mean a female"), k(2, "names of countries, cities, towns and tribes"),
    k(3, "parts of the body found in pairs, except the cheek and the eyebrow"), k(4, "names of the types of winds"),
    k(5, "names of Jahannam"), k(6, "sometimes, letters of the alphabet")))
C("<div>Types of feminine words:</div>" + ul(
    f"{k(1, 'ḥaqīqī')}: literally female, with a male counterpart",
    (f"{k(2, 'ḥukmī')}: no male counterpart, but treated as feminine", [
        (f"{k(3, 'qiyāsī')}: there is a sign", [
            f"{k(4, 'lafẓī')}: the sign is visible",
            f"{k(5, 'taqdīrī')}: the sign appears only in the diminutive"]),
        f"{k(6, 'samāʿī')}: no sign; the Arabs simply used it that way"])), big=True)
C("<div>The three visible signs of femininity:</div>" + ul(
    k(1, "a tāʾ marbūṭah") + ", even in a man's name", k(2, "an alif maqṣūrah") + " that isn't from the root",
    k(3, "an alif mamdūdah") + ": an alif that isn't from the root, then a hamzah"))
B("أَرْض, earth, shows no sign of femininity. How do we know it is feminine by a hidden one?",
  "A tāʾ marbūṭah appears in its diminutive: أُرَيْضَة")
B("Generally, what gender is a sound plural?", "The gender of its singular, with some exceptions")

# ===================================================================== 25
section("number", "25 · Review: singular, dual, plural and numbers")
T("مُفْرَد (mufrad), also وَاحِد, in number", "singular")
B("Mufrad means singular in number. What else does it mean in Naḥw?", "A single word, as against the murakkab", big=True)
T("مُثَنًّى (muthannā), also تَثْنِيَة", "dual: two of something")
T("جَمْع (jamʿ)", "plural: three or more")
C("<div>Types of plurals:</div>" + table(
    ["type", "meaning"],
    [k(1, "jamʿ qillah"), "a restricted plural, for 3 to 10"],
    [k(2, "jamʿ kathrah"), "an unrestricted plural, on many patterns"],
    [k(3, "jamʿ al-jamʿ"), "the plural of a plural"],
    [k(4, "ism al-jamʿ"), "a singular ism that conveys a plural meaning: قَوْم"],
    [k(5, "ism al-jins"), "an ism for a whole kind: شَجَر"]), big=True)
C("The four patterns of the jamʿ qillah:" + ar("، ".join(k(i, w) for i, w in enumerate(
    ["أَفْعُل", "أَفْعَال", "أَفْعِلَة", "فِعْلَة"], 1))))
B("When does a sound plural count as a jamʿ qillah?", "When it has no al-")
B("Which two shapes can a jamʿ al-jamʿ take?", "A muntahā al-jumūʿ, or a normal sound plural")
B("How can an ism al-jamʿ such as قَوْم be treated?", "As singular or as plural, depending on the context")
B("What is the plural of قَوْم, a people?", "أَقْوَام")
B("From شَجَر, trees as a kind, how do you say one tree, and several trees?", "شَجَرَة and أَشْجَار")
B("Give a plural that doesn't share its singular's root letters.", "نِسَاء, women, from اِمْرَأَة", mine=True)
C("<div>A number and the noun it counts:</div>" + table(
    ["number", "its own gender", "the counted noun"],
    ["3 to 10", k(1, "the opposite of the noun's singular"), k(2, "plural and majrūr")],
    ["11 to 99", "depends on the number", k(3, "singular and manṣūb")],
    ["100 and 1,000", k(4, "no change"), k(5, "singular and majrūr")]), big=True)
B("Why does the number have a tāʾ marbūṭah in أَرْبَعَةُ بُيُوتٍ, four houses, but not in أَرْبَعُ سَيَّارَاتٍ, four cars?",
  "From 3 to 10 the number takes the opposite gender: بَيْت is masculine, and سَيَّارَة feminine")

# ===================================================================== chapter 1: the corrections
by = {c["id"]: c for c in D["cards"]}
EDITS = [
    ("nhw-082", "meaning", "non-causative — a <bdi>حَرْف</bdi> that causes no change in the state of the word after it, such as "
     "<bdi>هَلْ</bdi> and <bdi>وَ</bdi>", "examples added"),
    ("nhw-124", "c4", ("type — proper or not", "definiteness: maʿrifah or nakirah"), "“type, proper or not” is now definiteness"),
    ("nhw-131", "front", "When must the <bdi>صِفَة</bdi> of a <bdi>مُضَاف</bdi> be <bdi>مَعْرِفَة</bdi>, and why?",
     "a muḍāf isn't always maʿrifah, only when its muḍāf ilayhi is"),
    ("nhw-131", "back", "When the <bdi>مُضَاف إِلَيْهِ</bdi> is <bdi>مَعْرِفَة</bdi>: that makes the <bdi>مُضَاف</bdi> "
     "<bdi>مَعْرِفَة</bdi> too, and a <bdi>صِفَة</bdi> must match", ""),
    ("nhw-156", "meaning", "desire — wishing for something impossible or very unlikely, with <bdi>لَيْتَ</bdi>",
     "the old definition, wanting what you don't deserve, is replaced"),
    ("nhw-157", "meaning", "hope — wanting something you think is possible, with <bdi>لَعَلَّ</bdi>", "laʿalla added"),
    ("nhw-158", "meaning", "calling out to someone, as in <bdi>يَا زَيْدُ</bdi>, O Zayd",
     "“exclamation” is gone: that is al-taʿajjub"),
]
for cid, field, new, _ in EDITS:
    c = by[cid]
    if isinstance(new, tuple):
        assert c["text"].count(new[0]) == 1, cid
        c["text"] = c["text"].replace(*new)
    else:
        assert field in c, (cid, sorted(c))
        c[field] = new
C1 = lambda after, f, b: add({"type": "basic", "front": f, "back": b, "science": by[after]["science"],
                              "tags": list(by[after]["tags"])}, at=after)
CUR[:] = ["ch1", ""]
C1("nhw-128", "What do a dual and a sound masculine plural drop when they become a مُضَاف?", "Their final nūn")
C1("nhw-135", "How does the alif lām change the meaning between هٰذَا الكِتَابُ and هٰذَا كِتَابٌ?",
   "With it, a phrase: “this book”. Without it, a full sentence: “this is a book”")

# ===================================================================== assemble
old2 = [c for c in D["cards"] if c["id"] in CH2]
stay = [c for c in D["cards"] if c["id"] in STAYS]
keep = [c for c in D["cards"] if c["id"] not in CH2 and c["id"] not in STAYS]
TITLE = dict(SEC)
for c in stay:   # same id and wording, under the new section
    slug, big = STAYS[c["id"]], "nahw-overview" in c["tags"]
    c["science"] = "Naḥw › Big picture" if big else f"Naḥw › {TITLE[slug]}"
    c["tags"] = ["nahw", "nahw-ch2", f"nahw-{slug}"] + (["nahw-overview"] if big else [])
n = max(int(c["id"].split("-")[1]) for c in D["cards"])
for x in [x for x in NEW if x["at"] is None] + [x for x in NEW if x["at"]]:
    n += 1
    x["card"]["id"] = f"nhw-{n}"
for x in NEW:
    if x["at"]:
        keep.insert([c["id"] for c in keep].index(x["at"]) + 1, x["card"])
body = []
for slug, _ in SEC:
    body += [x["card"] for x in NEW if x["at"] is None and x["slug"] == slug] + [c for c in stay if STAYS[c["id"]] == slug]
D["cards"] = keep + body
D["expected_count"] = len(D["cards"])
out = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
if W:
    open("decks/nahw2.json", "w").write(out)
    L = json.load(open("ids.lock.json"))
    r = L["decks"]["nahw2"]
    r["ids"] = [i for i in r["ids"] if i not in CH2]
    for i in CH2:
        r.get("fp", {}).pop(i, None)
    json.dump(L, open("ids.lock.json", "w"), ensure_ascii=False, indent=1)
    print("written;", len(old2), "retired")
    sys.exit()
os.makedirs(f"{sys.argv[1]}/x", exist_ok=True)
open(f"{sys.argv[1]}/x/nahw2.json", "w").write(out)

show = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s.replace("</li>", " / "))).strip().rstrip("/ ")
nc = lambda c: (len(set(re.findall(r"\{\{c(\d+)::", c["text"]))) if c["type"] == "cloze" else 2 if c["type"] == "bidir" else 1)
ch2 = [x for x in NEW if x["at"] is None]


def line(x):
    c, tag = x["card"], " *(mine)*" if x["mine"] else ""
    if x["big"]:
        tag += " **[big picture]**"
    if c["type"] == "basic":
        return [f"- **{c['id']}**{tag}: {show(c['front'])} → {show(c['back'])}"]
    if c["type"] == "bidir":
        return [f"- **{c['id']}**{tag} (both ways): {show(c['term'])} ↔ {show(c['meaning'])}"]
    if any(t in c["text"] for t in ("<table", "<ul", "<ol")):
        return ["", f"- **{c['id']}**{tag} (one card per number):", ""] + to_md(c["text"].replace("<ol>", "<ul>").replace("</ol>", "</ul>")) + [""]
    return [f"- **{c['id']}**{tag} (cloze): " + re.sub(r"\{\{c\d+::(.*?)\}\}", r"[\1]", show(c["text"]))]


R = ["# Draft — Tasheel chapter 2, redone; chapter 1 corrected (2026-12-25)", "", "Status: **approved by the user and built on 2026-12-25.**", "",
     f"**Chapter 2: {len(ch2)} new notes, {sum(nc(x['card']) for x in ch2)} cards**, replacing {len(old2)} old notes "
     f"({sum(nc(c) for c in old2)} cards). {len(stay)} old notes stay. **Chapter 1: {len({e[0] for e in EDITS})} cards corrected and "
     f"{len(NEW) - len(ch2)} added.**", ""]
R += open("drafts/nahw_ch2_2026-12-25_notes.md").read().rstrip("\n").split("\n") + ["", "# Chapter 2", ""]
for slug, title in SEC:
    R += [f"## {title}", ""] + [l for x in ch2 if x["slug"] == slug for l in line(x)] + [""]
R += ["## Old cards that stay", ""] + [l for c in stay for l in line({"card": c, "mine": False, "big": "nahw-overview" in c["tags"]})] + [""]
R += ["# Chapter 1", "", "## Corrected in place", ""]
for cid in dict.fromkeys(e[0] for e in EDITS):
    c = by[cid]
    why = next(e[3] for e in EDITS if e[0] == cid)
    now = show(c.get("text") or (c.get("front") or c.get("term")) + " → " + (c.get("back") or c.get("meaning")))
    R.append(f"- **{cid}** ({why}): " + re.sub(r"\{\{c\d+::(.*?)\}\}", r"[\1]", now))
R += ["", "## Added", ""] + [l for x in NEW if x["at"] for l in line(x)] + [""]
open("drafts/draft_2026-12-25_nahw_ch2.md", "w").write("\n".join(R) + "\n")
print(len(ch2), "chapter 2 notes,", sum(nc(x["card"]) for x in ch2), "cards; retiring", len(old2), "notes,",
      sum(nc(c) for c in old2), "cards;", len(NEW) - len(ch2), "chapter 1 notes added")
