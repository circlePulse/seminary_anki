"""Riyāḍ's chapter on the many pathways of good (the first under skill/references/riyad.md), its vocab, Arbaʿīn 13,
and the rest of al-Qudūrī's description of prayer through witr and the congregation, from the notes of 2026-11-30.
  python3 drafts/notes_2026-11-30.py OUTDIR    scratch decks in OUTDIR/x/, and the draft report
  python3 drafts/notes_2026-11-30.py --write   append to the four decks and apply the edits (after approval)"""
import json, os, re, sys
sys.path.insert(0, "skill/scripts")
from maps import ul, table, to_md
from wrap_arabic import wrap_field

W = sys.argv[1] == "--write"
bd = lambda s: f"<bdi>{s}</bdi>"
k = lambda n, s: "{{c%d::%s}}" % (n, s)
ar = lambda s: f'<div class="arabic">{s}</div>'
SESSION = "nov30"   # the date of the notes; the class dates aren't recorded
DECKS = ("riyad", "vocab", "arbaeen_ahadith", "quduri")
PFX = {"riyad": "riyad", "vocab": "voc", "arbaeen_ahadith": "arbh", "quduri": "qud"}
D_ = {n: json.load(open(f"decks/{n}.json")) for n in DECKS}
if any(c.get("session") == SESSION for d in D_.values() for c in d["cards"]):
    sys.exit("these cards were added on 2026-11-30; edit them in place instead")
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


def basic(f, b):
    return {"type": "basic", "front": f, "back": b}


def cloze(t):
    return {"type": "cloze", "text": t, "extra": ""}


def bidir(t, m):
    return {"type": "bidir", "term": t, "meaning": m}


# ================================================================ Riyāḍ · the many pathways of good
RCH = "riyad-turuq-al-khayr"
RSCI = "Riyāḍ al-Ṣāliḥīn · The many pathways of good"


def R(h, f, b, mine=False, extra=()):
    add("riyad", "riyad", basic(f, b), ["riyad", RCH, h, *extra], mine, RSCI)


# praying Fajr and ʿAṣr
R("fajr-asr", "What does the ḥadīth of praying Fajr and ʿAṣr promise?",
  "Paradise, to whoever prays those two prayers", mine=True)
R("fajr-asr", "Why does the ḥadīth of praying Fajr and ʿAṣr single out those two prayers?",
  "Fajr comes in the time of sleep, and ʿAṣr when people are busy finishing the day's work")
R("fajr-asr", "What does keeping to Fajr and ʿAṣr, at those hard times, show about a person?",
  "That their soul is free of laziness and loves worship")
R("fajr-asr", "The ḥadīth of praying Fajr and ʿAṣr names only two prayers. What does it assume about the rest?",
  "That the person prays them all. Someone who prays only those two shouldn't think the reward is his")

# every good deed is a ṣadaqah
R("good-deed", f"In the ḥadīth “every good deed is a ṣadaqah”, what is a good deed ({bd('مَعْرُوف')}), as "
  "al-Rāghib defined it?", "Any action whose goodness is known by reason or by the Sharīʿah")
R("good-deed", "What does the ḥadīth “every good deed is a ṣadaqah” show about what charity can be, and who can give it?",
  "It isn't limited to money and material things, or to the wealthy")
R("good-deed", "How hard is the ṣadaqah of “every good deed is a ṣadaqah” to give?",
  "Not hard at all: anyone can give it, in most circumstances, without hardship")
R("good-deed", "Which ḥadīth shows that charity isn't limited to wealth, or to the wealthy?",
  "“Every good deed is a ṣadaqah”", extra=("reverse",))

# planting a tree
R("planting", "In the ḥadīth of planting a tree, what becomes a ṣadaqah for the Muslim who planted it?",
  "Whatever is eaten from it, by people, animals or birds, and whatever is stolen from it, until the Day of Judgement")
R("planting", "The ḥadīth of planting a tree leads scholars to ask what the purest, most virtuous livelihood is. "
  "What are the views, and which is correct?",
  "Trade, craftsmanship, or agriculture; agriculture is the correct view", extra=("ikhtilaf",))
R("planting", "In the ḥadīth of planting a tree, the planter is “a Muslim”. What do scholars take from that?",
  "Reward in the hereafter is for Muslims alone")
R("planting", "Which ḥadīth shows that you are rewarded even for what is stolen from you, or what an animal destroys?",
  "Planting a tree", extra=("reverse",))

# Banū Salimah's move
R("banu-salimah", "What did Banū Salimah want to do, and what did the Prophet ﷺ tell them?",
  "To move closer to the masjid; he told them to stay in their homes, for their footsteps are recorded")
R("banu-salimah", "In another narration of Banū Salimah's move, what does each step to the masjid do?",
  "Raises you a rank")

# the man far from the masjid
R("far-from-masjid", "What happens in the ḥadīth of the man far from the masjid?",
  "He never missed a prayer. Told to buy a donkey to ride in the dark and the heat, he said he wanted his walk to the "
  "masjid and back recorded; the Prophet ﷺ said Allah had granted him all of it")
R("far-from-masjid", "What does the ḥadīth of the man far from the masjid show about the walk home?",
  "It is rewarded too, like the walk there")
R("far-from-masjid", f"The man far from the masjid was told to ride in the {bd('رَمْضَاء')}, the scorching heat. "
  "Why, some scholars say, is Ramaḍān called Ramaḍān?", "It burns away sins: it sets them ablaze")
R("far-from-masjid", "Which ḥadīth shows that the walk home from the masjid is rewarded, not only the walk there?",
  "The man far from the masjid", extra=("reverse",))
R("banu-salimah", "Which two ḥadīth in the chapter on the many pathways of good show that every step to the masjid is recorded?",
  "Banū Salimah's move, and the man far from the masjid", extra=("far-from-masjid", "reverse"))

# the forty deeds
R("forty-deeds", "In the ḥadīth of the forty deeds, which is the highest of them?", "Lending a she-goat for its milk")
R("forty-deeds", "What does the ḥadīth of the forty deeds promise someone who does one of them?",
  "Paradise, if they do it hoping for its reward and believing in what was promised for it")
R("forty-deeds", "Why didn't the Prophet ﷺ name the forty deeds, though he knew them?",
  "On purpose: people might have kept to those forty alone and left the other ways of good, which can't be counted")
R("forty-deeds", "When you lend a she-goat for its milk, what do you make the borrower the owner of?",
  "Its benefit, not the goat itself, so it must be returned. Another ḥadīth says anything lent must be returned")
R("forty-deeds", "What is a modern example of lending a she-goat for its milk, and what is the caveat?",
  "Lending a car for someone to drive to work; but there are levels, and not every giving is equal")
R("forty-deeds", "Which ḥadīth shows the Prophet ﷺ holding back a list on purpose, so people wouldn't limit the "
  "good they do?", "The forty deeds", extra=("reverse",))

# half a date
R("half-a-date", "What does the ḥadīth of half a date tell you to do?",
  "Shield yourself from the Fire, even by giving half a date in charity; and whoever can't, with a kind word")
R("half-a-date", "In the ḥadīth of half a date, how will Allah speak to each person?",
  "Directly, with no interpreter between them")
R("half-a-date", "In the ḥadīth of half a date, what will each person see around him?",
  "To his right and left, only the deeds he sent ahead; in front of him, only the Fire")
R("half-a-date", "Which ḥadīth shows that even a kind word can shield you from the Fire?", "Half a date",
  extra=("reverse",))

# the chapter's map (rule 6), after the chapter's own cards
add("riyad", "riyad-ov", cloze("<div>The many pathways of good: its ḥadīth, by the kind of good each shows</div>" + table(
    ["the good", "ḥadīth"],
    ["keeping up the prayers", k(1, "praying Fajr and ʿAṣr")],
    ["any good at all", k(2, "every good deed is a ṣadaqah")],
    ["one's livelihood", k(3, "planting a tree")],
    ["walking to the masjid", k(4, "Banū Salimah's move; the man far from the masjid")],
    ["lending", k(5, "the forty deeds")],
    ["giving, however little", k(6, "half a date")])),
    ["riyad", "riyad-overview", RCH], science="Riyāḍ al-Ṣāliḥīn › Big picture")

# ================================================================ vocab, the chapter's list
VSRC = "Vocabulary list supplied 2026-11-30"


def V(t, m, kind="verbs", extra=()):
    add("vocab", "vocab", bidir(t, m), ["vocab", kind, *extra, RCH], source=VSRC)


def P(*forms):   # a verb's paradigm: māḍī — muḍāriʿ — amr — maṣdar
    add("vocab", "vocab", cloze(ar(" — ".join([forms[0]] + [k(i, f) for i, f in enumerate(forms[1:], 1)]))),
        ["vocab", "verbs", "paradigm", RCH], source=VSRC)


def PL(sg, pl):   # a noun and its plural, in the deck's existing shape
    add("vocab", "vocab", cloze(ar(f"{k(2, sg)} (مُفْرَد) — {k(1, pl)} (جَمْع)")), ["vocab", "isms", "paradigm", RCH],
        source=VSRC)


V("كَفَّرَ", f"to expiate, to wipe out (a sin); also, to declare someone a disbeliever")
P("كَفَّرَ", "يُكَفِّرُ", "كَفِّرْ", "تَكْفِير")
V("اِقْتِصَار", "restricting oneself (to something)", "isms", ("masdar",))
P("اِقْتَصَرَ", "يَقْتَصِرُ", "اِقْتَصِرْ", "اِقْتِصَار")
V("غَرَسَ", "to plant (a tree)")
P("غَرَسَ", "يَغْرِسُ", "اِغْرِسْ", "غَرْس")
V("غَرْس", "a planted tree, a sapling", "isms")
PL("غَرْس", "أَغْرَاس")
V("رَزَأَ", "to take something from, to diminish (what someone has)")
P("رَزَأَ", "يَرْزَأُ", "اِرْزَأْ", "رُزْء")
V("أَتْلَفَ", "to destroy, to ruin")
P("أَتْلَفَ", "يُتْلِفُ", "أَتْلِفْ", "إِتْلَاف")
V("مُخْتَصّ بِـ", "exclusive to, belonging to (one group) alone", "isms")
V("اِنْتَقَلَ", "to move (from one place to another), to relocate")
P("اِنْتَقَلَ", "يَنْتَقِلُ", "اِنْتَقِلْ", "اِنْتِقَال")
V("الظَّلْمَاء", "pitch darkness; a dark night", "isms")
V("الرَّمْضَاء", "the scorching heat of sun-baked ground", "isms")
V("خُطْوَة", "a step, a footstep", "isms")
PL("خُطْوَة", "خُطًا، خُطُوَات")
V("مَنِيحَة", "an animal lent for its milk, then given back", "isms")
PL("مَنِيحَة", "مَنَائِح")
V("عَنْز", "a she-goat", "isms")
PL("عَنْز", "أَعْنُز، عِنَاز")
V("تَمْلِيك", "making someone the owner (of something), granting ownership", "isms", ("masdar",))
P("مَلَّكَ", "يُمَلِّكُ", "مَلِّكْ", "تَمْلِيك")

# ================================================================ Arbaʿīn 13
ASRC = "Arbaʿīn al-Nawawī — Ḥadīth 13, class notes to 2026-11-30"
H13_AR = "لَا يُؤْمِنُ أَحَدُكُمْ حَتَّى يُحِبَّ لِأَخِيهِ مَا يُحِبُّ لِنَفْسِهِ"


def A(f, b, tags=(), mine=False):
    add("arbaeen_ahadith", "arb", basic(f, b), ["arbaeen", "h13", *tags], mine, source=ASRC)


N = ("narrator", "anas")
A("Who narrates Arbaʿīn 13, on loving for your brother what you love for yourself?", "Anas ibn Mālik RA", N)
A("What was Anas ibn Mālik RA's kunyah?", "Abū Ḥamzah", N)
A("Between what ages did Anas ibn Mālik RA serve the Prophet ﷺ?", "From 10 to 20", N)
A("What title did Anas ibn Mālik RA earn by serving the Prophet ﷺ?",
  f"{bd('خَادِمُ رَسُولِ اللهِ ﷺ')}, the servant of the Messenger of Allah", N)
A("Who was Anas ibn Mālik RA's mother?", "Umm Sulaym RA, a famous female Companion", N)
A("How did Anas RA come to serve the Prophet ﷺ?",
  "When the Prophet ﷺ arrived after the hijrah and people brought him gifts, Umm Sulaym offered her son as his "
  "helper. He became part of the Prophet's ﷺ household", N)
add("arbaeen_ahadith", "arb", cloze(f"The Prophet ﷺ prayed that Allah increase Anas RA's {k(1, 'wealth and children')}, "
                                    f"give him {k(2, 'a long life')}, bless him, and {k(3, 'enter him into Paradise')}."),
    ["arbaeen", "h13", *N], source=ASRC)
A("How was the Prophet's ﷺ duʿāʾ for Anas RA answered in this world?",
  "He became very wealthy and lived a long, blessed life, with over a hundred children, grandchildren and "
  "great-grandchildren before he died", N)
A("In what year did Anas ibn Mālik RA die?", "93 AH", N)
A("Where did Anas ibn Mālik RA die?", "In Basra", N)
A("How many aḥādīth did Anas ibn Mālik RA narrate?", "2,286", N)
A("What do Anas RA's narrations tell us much of?",
  "The Prophet's ﷺ private life and habits, his travels, and above all his character", N)

A("What does the Prophet ﷺ say in Arbaʿīn 13?",
  "“None of you truly believes until he loves for his brother what he loves for himself.”", ("text",))
add("arbaeen_ahadith", "arb", cloze("Arbaʿīn 13:" + ar(f"{k(1, 'لَا يُؤْمِنُ أَحَدُكُمْ')} {k(2, 'حَتَّى يُحِبَّ لِأَخِيهِ')} "
                                                   f"{k(3, 'مَا يُحِبُّ لِنَفْسِهِ')}")),
    ["arbaeen", "h13", "matn"], source=ASRC)
A("Recite Arbaʿīn 13 in Arabic.", ar(H13_AR), ("matn", "recite"))

A("What relationship does Arbaʿīn 13 describe?",
  "The one meant to exist between Muslims: each wants for the other what he wants for himself")
A("In Arbaʿīn 13, what does “none of you truly believes” deny?",
  "The completeness of one's faith, not faith itself")
A("What kind of person does Arbaʿīn 13 ask you to be?",
  "Selfless: wanting for others what you want for yourself, without envy or ill will")
A("Whom did al-Nawawī say Arbaʿīn 13 also covers, and how?",
  "Non-Muslims: you should love for them to be guided to Islam")
A("What does the angel say when a Muslim makes duʿāʾ for another in his absence?",
  "Āmīn, and “the same for you”", mine=True)
A("What did the Prophet ﷺ say envy does to good deeds?", "It eats them away, as fire eats wood", ("envy",))
A("Why do scholars count envy among the very first sins?",
  "It was the first cause of disobedience to Allah: it's why Shayṭān refused to prostrate to Ādam", ("envy",))
A("What is one way to treat envy, from Arbaʿīn 13?", "Act on the ḥadīth: want for others what you want for yourself",
  ("envy",))
A("How do unity and mutual love come about, according to the notes on Arbaʿīn 13?",
  "By following the Qurʾān and the Sunnah, this ḥadīth included: for example, not constantly nitpicking and bashing "
  "others, in person or online")
A("What kind of competition does Arbaʿīn 13 rule out?", "Unhealthy competition in worldly things")
A(f"{bd('إِيثَار')} (īthār)", "putting others' needs before your own: selflessness, an expression of one's īmān",
  ("ithar", "terminology"))
A("What is īthār born from?", "Mercy, empathy and generosity", ("ithar",))
A("Why does a Muslim practise īthār?",
  "To earn Allah's reward and pleasure, and to act on the natural feelings Allah placed in us", ("ithar",))

# ================================================================ Qudūrī · the description of prayer, continued
QT = ["quduri", "salah"]


def Q(f, b, tags=("sifat-salah",), mine=False):
    add("quduri", "qud", basic(f, b), QT + list(tags), mine)


def QC(t, tags=("sifat-salah",), mine=False):
    add("quduri", "qud", cloze(t), QT + list(tags), mine)


def QD(t, m, tags=("sifat-salah",), mine=False):
    add("quduri", "qud", bidir(t, m), QT + list(tags) + ["terms"], mine)


# fixing the prayer
Q("What does missing a rukn or a sharṭ do to the prayer?", "Makes it invalid", ("sahw",))
QD(f"{bd('سُجُود السَّهْو')} (sujūd al-sahw)", "the prostration of forgetfulness: two sajdahs that make up for a "
   "wājib missed in the prayer", ("sahw",))
Q("How is sujūd al-sahw done?", "The tashahhud and a salām; then two sajdahs; then the tashahhud again", ("sahw",),
  mine=True)

# the arkān in Arabic
QC("<div>The six arkān of prayer, in al-Qudūrī's Arabic:</div>" + ar(
    f"{k(1, 'التَّحْرِيمَةُ')}، وَ{k(2, 'القِيَامُ')}، وَ{k(3, 'القِرَاءَةُ')}، وَ{k(4, 'الرُّكُوعُ')}، وَ{k(5, 'السُّجُودُ')}، "
    f"وَ{k(6, 'القَعْدَةُ الأَخِيرَةُ مِقْدَارَ التَّشَهُّدِ')}"), ("arkan", "enumeration"))

# the second rakʿah
Q("What is left out of the second rakʿah that was said in the first?", "The thanāʾ and the taʿawwudh")
Q("In the five daily prayers, when do the Ḥanafīs raise the hands?", "Only at the opening takbīr")

# the first sitting
QD(f"{bd('القَعْدَة الأُولَى')} (al-qaʿdah al-ūlā)", "the first sitting, after the second rakʿah's two sajdahs")
Q("How do the two sittings of the prayer differ in ruling?", "The first sitting is wājib; the final one is a rukn")
QD(f"{bd('الافْتِرَاش')} (iftirāsh)", "sitting on the left foot, laid flat, with the right foot upright and its toes "
   "toward the qiblah")
QD(f"{bd('التَّوَرُّك')} (tawarruk)", "sitting with one's bottom on the ground and both feet out to the right")
Q("For the Ḥanafīs, what is the sunnah way of sitting in prayer for each sex?", "Iftirāsh for men; tawarruk for women")
Q("Where do the hands rest in the sittings?",
  "On the thighs, fingers spread, so that the fingertips reach the tops of the kneecaps")
Q("Whose tashahhud do the Ḥanafīs recite?", "Ibn Masʿūd's")
QC("<div>The tashahhud of Ibn Masʿūd:</div>" + ar(
    f"{k(1, 'التَّحِيَّاتُ لِلَّهِ وَالصَّلَوَاتُ وَالطَّيِّبَاتُ')}، "
    f"{k(2, 'السَّلَامُ عَلَيْكَ أَيُّهَا النَّبِيُّ وَرَحْمَةُ اللهِ وَبَرَكَاتُهُ')}، "
    f"{k(3, 'السَّلَامُ عَلَيْنَا وَعَلَى عِبَادِ اللهِ الصَّالِحِينَ')}، "
    f"{k(4, 'أَشْهَدُ أَنْ لَا إِلَهَ إِلَّا اللهُ')}، {k(5, 'وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ')}"),
   ("tashahhud",), mine=True)
Q("Recite the tashahhud of Ibn Masʿūd.", ar(
    "التَّحِيَّاتُ لِلَّهِ وَالصَّلَوَاتُ وَالطَّيِّبَاتُ، السَّلَامُ عَلَيْكَ أَيُّهَا النَّبِيُّ وَرَحْمَةُ اللهِ وَبَرَكَاتُهُ، "
    "السَّلَامُ عَلَيْنَا وَعَلَى عِبَادِ اللهِ الصَّالِحِينَ، أَشْهَدُ أَنْ لَا إِلَهَ إِلَّا اللهُ، "
    "وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ"), ("tashahhud", "recite"), mine=True)
Q("How far does one recite in the first sitting?", "The tashahhud, to the end of the shahādah, and no further",
  ("tashahhud",))
Q("The final sitting must last as long as the tashahhud, and that is a rukn. What is the ruling on reciting the "
  "tashahhud itself?", "Wājib, in either sitting", ("tashahhud",))

# the last two rakʿahs
QC(f"In the last two rakʿahs: best, {k(1, 'al-Fātiḥah alone')}; less, {k(2, 'subḥān Allāh three times')}; least, "
   f"{k(3, 'silence for as long as that takes')}.")
Q("Al-Fātiḥah is wājib in the first two rakʿahs. What is it in the last two?", "Sunnah")

# the final sitting
QC(f"In the final sitting: {k(1, 'the tashahhud')}, wājib; {k(2, 'the ṣalāh on the Prophet ﷺ')}, sunnah; "
   f"{k(3, 'a duʿāʾ')}, sunnah; and then {k(4, 'the salām, to the right and then the left')}, wājib.")
Q("In the duʿāʾ of the final sitting, what may one ask for, and in what words?",
  "What only Allah can give, such as salvation, mercy and forgiveness; in words like the Qurʾān's, or the duʿāʾs "
  "that have come down to us")
Q("What duʿāʾ may not be made in the prayer, and where can it be made instead?",
  "Any that sounds like people's ordinary speech; it can be made after the prayer")
Q("What are the words of the salām that ends the prayer?", ar("السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللهِ"))

# the rulings of recitation
QC(f"When leading, the imam recites aloud in {k(1, 'Fajr')} and in {k(2, 'the first two rakʿahs of Maghrib and ʿIshāʾ')}, "
   f"and quietly in {k(3, 'the rest, including all of Ẓuhr and ʿAṣr')}.", ("qiraah",))
Q("How does someone praying alone recite in Fajr, Maghrib and ʿIshāʾ?",
  "As he chooses, aloud or quietly; aloud is better", ("qiraah",))
Q("What makes quiet recitation count as recitation?",
  "Moving the lips and tongue: going over the words in one's mind isn't recitation", ("qiraah",))
Q("What is the least recitation that fulfils the rukn, for Abū Ḥanīfah, and what do the Ṣāḥibān say?",
  "Any part of the Qurʾān that counts as Qurʾān, a complete expression. The Ṣāḥibān: three short verses or one long "
  "one", ("qiraah", "ikhtilaf"))
Q("What does al-Qudūrī say about set recitations for particular prayers?",
  "None is required for any prayer; and it is disliked to keep to one sūrah for a prayer and recite only that",
  ("qiraah",))
Q("For the Ḥanafīs, what does a follower do while the imam recites?",
  "He doesn't recite with tongue and lips, whether the prayer is loud or quiet; he may only go over it in his mind",
  ("qiraah", "jamaah"))
Q("For the Ḥanafīs, what is the ruling on a follower reciting behind the imam?", "Makrūh taḥrīman",
  ("qiraah", "jamaah"))
Q("Which verse do the Ḥanafīs say was revealed about the prayer, so that the follower doesn't recite?",
  ar("وَإِذَا قُرِئَ القُرْآنُ فَاسْتَمِعُوا لَهُ وَأَنْصِتُوا لَعَلَّكُمْ تُرْحَمُونَ") +
  "“When the Qurʾān is recited, listen to it and be silent, so that you may be shown mercy” (al-Aʿrāf 204)",
  ("qiraah", "jamaah"), mine=True)

# witr
W_ = ("witr",)
Q("What is the Ḥanafī ruling on witr?", "Wājib", W_)
Q("What is the ruling on the qunūt in witr, for the Ḥanafīs?", "Wājib", W_)
Q("What is recited in each rakʿah of witr?", "Al-Fātiḥah and another sūrah, in every rakʿah", W_)
QC(f"In witr, the Prophet ﷺ would recite {k(1, 'al-Aʿlā')}, then {k(2, 'al-Kāfirūn')}, then {k(3, 'al-Ikhlāṣ')}.", W_)
Q("What comes just before the qunūt in witr?", "A takbīr, with the hands raised", W_)
Q("Outside witr, when may there be a qunūt, for the Ḥanafīs?",
  "Only at a time of crisis for the ummah: the imam may make it in Fajr, for a limited time, about a month", W_)

# the congregation
J = ("jamaah",)
Q("What is the Ḥanafī ruling on praying in congregation, for men?",
  "Sunnah muʾakkadah, so stressed that it is almost wājib", J)
Q("Why does the Prophet's ﷺ displeasure with those who missed the congregation carry so much weight?",
  "He was lenient and merciful by default, so when he showed displeasure, it was significant", J)
Q("For whom do some schools, the Ḥanbalīs especially, make the congregation farḍ?",
  "Someone close enough to the masjid to hear the adhān", J + ("ikhtilaf",))
Q("Who has first claim to lead the prayer?", "An appointed imam; and in your own home, you", J + ("imamah",))
QC(f"With no appointed imam, the Ḥanafīs put forward {k(1, 'the most knowledgeable in fiqh')}; then "
   f"{k(2, 'the best reciter')}; then {k(3, 'the most pious')}; then {k(4, 'the eldest')}.", J + ("imamah",))
QD(f"{bd('أَقْرَأ')} (aqraʾ), in leading the prayer", "the best reciter, or the one who has memorised the most",
   J + ("imamah",))
QC(f"It is disliked for these to lead the prayer: {k(1, 'a slave')}, {k(2, 'a bedouin')}, {k(3, 'an open sinner')}, "
   f"{k(4, 'a blind man')}, and {k(5, 'a child born of zinā')}.", J + ("imamah",))
Q("Why is it disliked for a slave, a bedouin or a child born of zinā to lead the prayer?",
  "In that world they were unlikely to have had the chance to learn, so they most likely lacked knowledge; though "
  "there are many counter-examples", J + ("imamah",))
Q("Those whom it's disliked to have lead the prayer: when may they lead it after all?",
  "When one of them is the most knowledgeable or the best reciter, and is put forward", J + ("imamah",))
Q("What should the imam avoid with those he leads?", "Making the prayer long", J + ("imamah",))
Q("Someone joining another's prayer needs which two intentions?", "To pray that prayer, and to follow the imam", J)

# the prayer times: the note added on the twilight
Q("Why does Abū Ḥanīfah's end of Maghrib come later than the majority's?",
  "After sunset the sky is red, then white; he waits for the white to go too, until all the light is gone",
  ("times", "ikhtilaf"))

# big picture: witr, the Ḥanafīs and the Shāfiʿīs
add("quduri", "qud-ov", cloze("<div>Witr, Ḥanafī and Shāfiʿī:</div>" + table(
    ["", "Ḥanafī", "Shāfiʿī"],
    ["ruling", k(1, "wājib"), k(2, "sunnah")],
    ["rakʿahs", k(3, "three, with one salām at the end"), k(4, "split by a salām: two, then one")],
    ["qunūt", k(5, "before rukūʿ in the third rakʿah, all year"), k(6, "after rukūʿ, only in the second half of Ramaḍān")])),
    ["quduri", "quduri-overview", "salah", "witr", "ikhtilaf"], science="Qudūrī › Big picture")

# ================================================================ edits to existing cards (same ids, same cloze numbers)
TD = '<td style="padding: 6px 8px">'
TH = '<th style="padding: 6px 8px">'
EDITS = []   # (deck, id, field, old, new, why)


def edit(deck, cid, field, old, new, why):
    EDITS.append((deck, cid, field, old, new, why))


edit("riyad", "riyad-049", "text", "</table>",
     f"<tr>{TH}<i>chapters 8 to 12</i></th>{TD}<i>none memorised</i></td></tr>"
     f"<tr>{TH}{k(8, 'the many pathways of good (kathrat ṭuruq al-khayr)')}</th>{TD}none; its seven ḥadīth have "
     "their own map</td></tr></table>",
     "a row for the new chapter (c8), after a row marking the chapters with no notes")
edit("arbaeen_ahadith", "arbh-403", "text", "</table>",
     f"<tr>{TH}13</th>{TD}Anas ibn Mālik</td>{TD}{k(3, 'loving for your brother what you love for yourself')}</td></tr>"
     "</table>", "row 13 (c3)")
edit("quduri", "qud-435", "text", f'{TH}for example</th></tr>',
     f'{TH}for example</th>{TH}if one is missed</th></tr>', "a third column: what missing each level does (c5, c6)")
edit("quduri", "qud-435", "text", f"{TD}covering the ʿawrah; facing the qiblah; the time having entered</td></tr>",
     f"{TD}covering the ʿawrah; facing the qiblah; the time having entered</td>"
     f'<td rowspan="2" style="padding: 6px 8px">{k(5, "the prayer is invalid")}</td></tr>', "")
edit("quduri", "qud-435", "text", f"{TD}reciting al-Fātiḥah; standing up straight after rukūʿ</td></tr>",
     f"{TD}reciting al-Fātiḥah; standing up straight after rukūʿ</td>{TD}{k(6, 'sujūd al-sahw makes it up')}</td></tr>",
     "")
edit("quduri", "qud-435", "text", f"{TD}raising the hands at the opening takbīr; the thanāʾ; saying āmīn</td></tr>",
     f"{TD}raising the hands at the opening takbīr; the thanāʾ; saying āmīn</td>{TD}no sajdah is needed</td></tr>", "")
edit("quduri", "qud-414", "back", "One long verse of the same length",
     "One long verse of the same length, or two verses as long together", "the notes now add two verses of that length")
edit("quduri", "qud-354", "back", "At sunset, just before the whole disk disappears below the horizon",
     "At sunset, just before the whole disk disappears below the horizon, as people see it where they are: a valley "
     "and a mountain differ", "the valley-and-mountain note, which your notes put under ʿAṣr's end, moves here")
edit("quduri", "qud-355", "back", " It goes by what people see where they are, so a valley and a mountain differ.", "",
     "… and out of Maghrib's card")

# ---------------------------------------------------------------- ids, edits, decks, draft
by_id = {c["id"]: (n, c) for n, d in D_.items() for c in d["cards"]}
for deck, cid, field, old, new, _ in EDITS:
    c = by_id[cid][1]
    if c[field].count(old) != 1:
        sys.exit(f"{cid}: the text to replace isn't there exactly once")
    c[field] = c[field].replace(old, new)
for name, d in D_.items():
    pfx = PFX[name]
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
ncards = lambda c: (len(set(re.findall(r"\{\{c(\d+)::", c["text"]))) if c["type"] == "cloze"
                    else 2 if c["type"] == "bidir" else 1)
L = ["# Draft — Riyāḍ, its vocab, Arbaʿīn 13 and Qudūrī (2026-11-30)", "",
     "Status: **draft, awaiting approval.**", "",
     f"**{len(NEW)} new notes, {sum(ncards(c) for *_, c, _ in NEW)} review cards, and {len({e[1] for e in EDITS})} "
     "existing notes edited in place.** Cards marked *(mine)* go beyond your notes.", ""]
L += open("drafts/notes_2026-11-30_notes.md").read().rstrip("\n").split("\n") + [""]
SECTIONS = (("riyad", "Riyāḍ · The many pathways of good"), ("vocab", "Vocab · the chapter's list"),
            ("arb", "Arbaʿīn 13"), ("qud", "Qudūrī · the description of prayer, continued"),
            ("riyad-ov", "Big picture · new cards"), ("qud-ov", None))
for slug, title in SECTIONS:
    if title:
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
            L.append(f"- **{c['id']}**{tag} (cloze): " + re.sub(r"\{\{c(\d+)::(.*?)\}\}", r"[\2]", show(c["text"])))
    L.append("")
L += ["## Edits to existing cards", ""]
for cid in dict.fromkeys(e[1] for e in EDITS):
    deck, c = by_id[cid]
    why = "; ".join(e[5] for e in EDITS if e[1] == cid and e[5])
    if c["type"] == "cloze" and "<table" in c["text"]:
        L += [f"- **{cid}**: {why}. As it will read:", ""] + to_md(c["text"]) + [""]
    else:
        L.append(f"- **{cid}**: {why}. Now: {show(c['front'])} → {show(c['back'])}")
L.append("")
open("drafts/draft_2026-11-30.md", "w").write("\n".join(L) + "\n")
print(len(NEW), "notes,", sum(ncards(c) for *_, c, _ in NEW), "cards;", len(EDITS), "edits; draft written")
