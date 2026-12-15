"""Everything new in the seminary notes from 2026-12-03 to 2026-12-15 (the UCI decks left out, as asked):
Arbaʿīn 15–18; Qudūrī from fixing the prayer through the nawāfil; Riyāḍ's review of sincerity, repentance and patience,
the rest of moderation in worship and the new chapter on adhering to the Sunnah; their vocab; and one Ṣarf line.
Ḥafṣ had no changes. Women attending the congregation is carded too, at the user's word (2026-12-15).
  python3 drafts/notes_2026-12-15.py OUTDIR    scratch decks in OUTDIR/x/, and the draft report
  python3 drafts/notes_2026-12-15.py --write   append to the decks and apply the edits (after approval)"""
import json, os, re, sys
sys.path.insert(0, "skill/scripts")
from maps import table, to_md
from wrap_arabic import wrap_field

W = sys.argv[1] == "--write"
bd = lambda s: f"<bdi>{s}</bdi>"
k = lambda n, s: "{{c%d::%s}}" % (n, s)
ar = lambda s: f'<div class="arabic">{s}</div>'
SESSION = "dec15"   # the day these were carded; the notes span 2026-12-04 to 12-14
PFX = {"arbaeen_ahadith": "arbh", "quduri": "qud", "riyad": "riyad", "vocab": "voc", "sarf2": "srf"}
D_ = {n: json.load(open(f"decks/{n}.json")) for n in PFX}
if any(c.get("session") == SESSION for d in D_.values() for c in d["cards"]):
    sys.exit("these cards were added on 2026-12-15; edit them in place instead")
NEW = []   # (deck, section, card, mine)


def add(deck, section, card, tags, mine=False, source=None, science=None):
    for f in ("front", "back", "term", "meaning", "text"):
        if f in card:
            card[f] = wrap_field(card[f])
    card.update(tier=1, session=SESSION, tags=list(tags))
    if source:
        card["source"] = source
    if science:
        card["science"] = science
    NEW.append((deck, section, card, mine))


basic = lambda f, b: {"type": "basic", "front": f, "back": b}
cloze = lambda t: {"type": "cloze", "text": t, "extra": ""}
bidir = lambda t, m: {"type": "bidir", "term": t, "meaning": m}

# ======================================================================== Arbaʿīn 15–18
ASRC = "Arbaʿīn al-Nawawī — Ḥadīth 15–18, class notes to 2026-12-14"


def A(h, f, b, tags=(), mine=False):
    add("arbaeen_ahadith", f"arb{h}", basic(f, b), ["arbaeen", f"h{h}", *tags], mine, ASRC)


def AC(h, t, tags=(), mine=False):
    add("arbaeen_ahadith", f"arb{h}", cloze(t), ["arbaeen", f"h{h}", *tags], mine, ASRC)


# ---- 15
H15 = ("مَنْ كَانَ يُؤْمِنُ بِاللهِ وَاليَوْمِ الآخِرِ", "فَلْيَقُلْ خَيْرًا أَوْ لِيَصْمُتْ", "فَلْيُكْرِمْ جَارَهُ", "فَلْيُكْرِمْ ضَيْفَهُ")
A(15, "Who narrates Arbaʿīn 15, on speaking well, the neighbour and the guest?", "Abū Hurayrah RA",
  ("narrator", "abu-hurayrah"))
A(15, "What does the Prophet ﷺ say in Arbaʿīn 15?",
  "“Whoever believes in Allah and the Last Day should say something good or keep silent; whoever believes in Allah "
  "and the Last Day should honour his neighbour; and whoever believes in Allah and the Last Day should honour his "
  "guest.”", ("text",))
AC(15, "Arbaʿīn 15:" + ar(f"{H15[0]} {k(1, H15[1])}، وَ{H15[0]} {k(2, H15[2])}، وَ{H15[0]} {k(3, H15[3])}"),
   ("matn",))
A(15, "Recite Arbaʿīn 15 in Arabic.", ar(f"{H15[0]} {H15[1]}، وَ{H15[0]} {H15[2]}، وَ{H15[0]} {H15[3]}"),
  ("matn", "recite"))
A(15, "In Arbaʿīn 15, where do these good traits come from?", "From the īmān in one's heart")
A(15, "Among what are the traits of Arbaʿīn 15 counted?",
  "The seventy-some branches of īmān: without them, one's faith is lacking")
A(15, "Why must someone who believes in Allah and the Last Day watch his tongue?",
  "He will be held to account for it: a small word can hurt badly or bring great joy, and the tongue can drag a "
  "person to Hell or lead him to Paradise", ("tongue",))
A(15, "What did the Prophet ﷺ say a word spoken without much thought can do?",
  "If it pleases Allah, raise a person by degrees; if it displeases Him, throw him into the Fire", ("tongue",))
A(15, "Nowadays, what else counts as speech in Arbaʿīn 15?", "What we type: all of it is recorded by the angels",
  ("tongue",))
AC(15, f"“Whoever can guarantee me what is between his {k(1, 'jaws')} and what is between his {k(2, 'legs')}, "
   "I will guarantee him Paradise.”", ("tongue",))
A(15, "What did the Prophet ﷺ say throws people on their faces into the Fire?", "The harvests of their tongues",
  ("tongue",))
AC(15, f"“A person's faith is not sound until {k(1, 'his heart')} is sound, and his heart is not sound until "
   f"{k(2, 'his tongue')} is sound.”", ("tongue",))
A(15, "When does a person reach the reality of faith?", "When he controls his tongue", ("tongue",))
A(15, "What does being good to one's neighbours include?",
  "Helping them and treating them kindly, and not annoying or harming them", ("neighbour",))
A(15, "What did the Prophet ﷺ tell Abū Dharr to do when cooking stew?",
  "Add more water, and share it with his neighbours", ("neighbour",))
A(15, "In our time and place, what else can good neighbourliness do?",
  "Change negative attitudes towards Islam and Muslims", ("neighbour",))
A(15, "Honouring a guest looks different from culture to culture. What is universal?",
  "Being welcoming, generous and pleasant, according to one's means", ("guest",))
A(15, "Whom did the Prophet ﷺ say has no good in him?",
  "Someone who isn't easygoing or kind, whom people aren't comfortable with")
A(15, "Who truly keeps the ties of kinship?",
  "Not the one who only returns what he gets, but the one who keeps them even when the other cuts them")

# ---- 16
A(16, "Who narrates Arbaʿīn 16, “do not become angry”?", "Abū Hurayrah RA", ("narrator", "abu-hurayrah"), mine=True)
A(16, "What happens in Arbaʿīn 16?",
  "A man asked the Prophet ﷺ for advice. He said: “Do not become angry.” The man asked again several times, and "
  "got the same answer", ("text",))
A(16, "Why does Arbaʿīn 16 matter so much?",
  "Controlling anger is a foundation of akhlāq: the evil it prevents and the good it brings are beyond imagining")
A(16, "In another version of Arbaʿīn 16, what kind of advice did the man ask for?",
  "Something light and easy, so that he could act on it")
A(16, "What did the man of Arbaʿīn 16 conclude when he thought it over?", "That anger gathers every evil")
A(16, "How do some scholars describe anger?",
  "A flame from Allah's fire that takes over hearts: whoever it overcomes leans to Shayṭān's nature, for he was "
  "created from fire", ("anger",))
AC(16, f"Two kinds of anger: {k(1, 'for the sake of Allah')}, which is good, as against injustice or an insult to "
   f"Islam; and {k(2, 'for the sake of the self')}, which is bad.", ("anger",))
A(16, "When is anger acceptable?",
  "Only at the right time, in the right place, for the right reasons and with the right intensity", ("anger",))
A(16, "Who is truly strong, the Prophet ﷺ said?", "The one who controls himself when angry", ("anger",))
A(16, "What does Allah give whoever swallows his anger though able to act on it?", "Security and faith", ("anger",))
AC(16, f"Ways to control anger: {k(1, 'remember the reward for patience and swallowing anger')}; "
   f"{k(2, 'keep silent')}; {k(3, 'seek refuge in Allah from Shayṭān')}; {k(4, 'change position, or leave')}; "
   f"{k(5, 'make wuḍūʾ')}; and {k(6, 'forgive and overlook')}.", ("anger",))
A(16, "A man asked how to avoid Allah's wrath. What did the Prophet ﷺ answer, and what does it show?",
  "“Do not become angry.” We receive from Allah as we treat people: whoever wants His mercy should be merciful",
  ("anger",))
A(16, f"{bd('حِلْم')} (ḥilm)", "staying calm when provoked", ("terminology",))

# ---- 17
A(17, "Who narrates Arbaʿīn 17, on doing everything with iḥsān?", "Shaddād ibn Aws RA, Abū Yaʿlā",
  ("narrator", "shaddad"))
A(17, "Which post did ʿUmar RA give Shaddād ibn Aws RA?", "Governor of Ḥimṣ", ("narrator", "shaddad"))
A(17, "What did Shaddād ibn Aws RA do after ʿUthmān RA was martyred?",
  "He withdrew from public life and devoted himself to worship", ("narrator", "shaddad"))
A(17, "What does the Prophet ﷺ say in Arbaʿīn 17?",
  "“Allah has prescribed iḥsān in all things. So if you kill, kill well; and if you slaughter, slaughter well. Let "
  "each of you sharpen his blade and spare suffering to the animal he slaughters.”", ("text",))
A(17, "What principle does Arbaʿīn 17 set out?",
  "Iḥsān in everything: excellence in all we do, great or small, in the dīn or the dunyā")
A(17, "Which two examples does Arbaʿīn 17 give of iḥsān?", "Killing on the battlefield, and slaughtering an animal")
A(17, "Iḥsān is obligatory. Which verse shows it?",
  "“Allah commands justice, iḥsān, and giving to relatives, and forbids what is shameful, blameworthy and "
  "oppressive” (al-Naḥl 90)", mine=True)
A(17, "What does Arbaʿīn 17 imply about taking on responsibilities?",
  f"Don't take on what you can't do with iḥsān: give everyone with a right their right ({bd('أَعْطِ كُلَّ ذِي حَقٍّ حَقَّهُ')})")
A(17, "Where does the Sharīʿah show animal rights?",
  "No needless suffering in slaughter, and no mistreatment: a woman will be punished for the cat she mistreated",
  ("animals",))

# ---- 18
A(18, "Who narrates Arbaʿīn 18, “be mindful of Allah wherever you are”?",
  "Abū Dharr RA (Jundub) and Muʿādh ibn Jabal RA", ("narrator",))
A(18, "How early did Abū Dharr RA accept Islam, and what was he known for?",
  "Fifth to accept it. He was held up as an example of honesty, and was the first to greet the Prophet ﷺ with salām",
  ("narrator", "abu-dharr"))
A(18, "What did the Prophet ﷺ say Muʿādh ibn Jabal RA knew best?", "What is ḥalāl and what is ḥarām",
  ("narrator", "muadh"))
A(18, "At what age did Muʿādh ibn Jabal RA accept Islam, and which expeditions did he join?", "At 18; all of them",
  ("narrator", "muadh"))
A(18, "What does the Prophet ﷺ say in Arbaʿīn 18?",
  "“Be mindful of Allah wherever you are; follow a bad deed with a good one and it will erase it; and treat people "
  "with good character.”", ("text",))
A(18, "Arbaʿīn 18 is a ḥadīth you have memorised already. Where?",
  "Riyāḍ al-Ṣāliḥīn 61, in the chapter on vigilance (riyad-023, riyad-024)", ("matn", "link"), mine=True)
A(18, "Around what two things do all of Islam's teachings revolve, and how does Arbaʿīn 18 cover them?",
  "The rights we owe the Creator and the rights we owe His creation: two of its commands are for the first, one "
  "for the second")
A(18, f"From which root does {bd('اتَّقَى')} come, and what does it mean?",
  f"{bd('و ق ي')}: to protect oneself, to make a shield", ("taqwa",))
A(18, "What is one shielding oneself from, with taqwā, and where does it begin?",
  "Allah's displeasure and anger; it begins with taking His existence and attributes to heart", ("taqwa",))
A(18, "What does Allah promise those who are mindful of Him, in al-Ṭalāq?",
  "A way out, and provision from where they don't expect; and Allah is enough for whoever trusts Him", ("taqwa",))
A(18, "What does “follow a bad deed with a good one” tell us about the people of taqwā?",
  "They aren't free of sin: what sets them apart is that they remember Allah at once and seek His forgiveness",
  ("taqwa",))
A(18, "In the verse on the people of taqwā who “commit a fāḥishah or wrong themselves”, what is each?",
  "A fāḥishah is a major sin; wronging oneself, a minor one", ("taqwa",))
A(18, "Every son of Ādam errs much. Who are the best of those who err?", "Those who repent again and again",
  ("taqwa",))
A(18, "What did the Prophet ﷺ say most brings people into Paradise?", "Taqwā and good character", ("akhlaq",))
A(18, "Who are the believers most complete in faith?", "Those with the best character", ("akhlaq",))

H18 = ("اتَّقِ اللهَ حَيْثُمَا كُنْتَ", "وَأَتْبِعِ السَّيِّئَةَ الحَسَنَةَ تَمْحُهَا", "وَخَالِقِ النَّاسَ بِخُلُقٍ حَسَنٍ")
AC(18, "Arbaʿīn 18:" + ar("، ".join(k(i, x) for i, x in enumerate(H18, 1))), ("matn",))
A(18, "Recite Arbaʿīn 18 in Arabic.", ar("، ".join(H18)), ("matn", "recite"))

# ---- vocab from Arbaʿīn
AV = "Arbaʿīn vocab, class notes to 2026-12-14"


def AVb(h, t, m, kind="verbs"):
    add("vocab", "vocab", bidir(t, m), ["vocab", kind, "arbaeen", f"h{h}"], source=AV)


def AVp(h, *f):
    add("vocab", "vocab", cloze(ar(" — ".join([f[0]] + [k(i, x) for i, x in enumerate(f[1:], 1)]))),
        ["vocab", "verbs", "paradigm", "arbaeen", f"h{h}"], source=AV)


AVb(15, "صَمَتَ", "to be silent, to keep quiet")
AVp(15, "صَمَتَ", "يَصْمُتُ", "اُصْمُتْ", "صَمْت")
AVb(15, "أُلْفَة", "familiarity, friendliness: being easy to get along with", "isms")
AVb(17, "أَحَدَّ", "to sharpen (a blade)")
AVp(17, "أَحَدَّ", "يُحِدُّ", "أَحِدَّ", "إِحْدَاد")
AVb(17, "شَفْرَة", "a blade", "isms")
add("vocab", "vocab", cloze(ar(f"{k(2, 'شَفْرَة')} (مُفْرَد) — {k(1, 'شِفَار')} (جَمْع)")),
    ["vocab", "isms", "paradigm", "arbaeen", "h17"], source=AV)
AVb(17, "أَرَاحَ", "to give rest, to spare suffering")
AVp(17, "أَرَاحَ", "يُرِيحُ", "أَرِحْ", "إِرَاحَة")

# ======================================================================== Riyāḍ
RV = "Vocabulary list supplied 2026-12-07"


def R(ch, sci, h, f, b, mine=False, extra=()):
    add("riyad", f"riyad-{ch}", basic(f, b), ["riyad", f"riyad-{ch}", h, *extra], mine,
        science=f"Riyāḍ al-Ṣāliḥīn · {sci}")


def RC(ch, sci, h, t, extra=()):
    add("riyad", f"riyad-{ch}", cloze(t), ["riyad", f"riyad-{ch}", h, *extra], science=f"Riyāḍ al-Ṣāliḥīn · {sci}")


S = ("ikhlas", "Sincerity")
R(*S, "definition", "What is ikhlāṣ?", "Intending only Allah's pleasure by one's words and deeds, not people's praise")
R(*S, "destroyed-army", "What happens in the ḥadīth of the destroyed army?",
  "An army will be destroyed. ʿĀʾishah asked about those in it who weren't fighting, such as traders; the Prophet ﷺ "
  "said they would be raised according to their intentions")
R(*S, "destroyed-army", "What warning does the ḥadīth of the destroyed army carry?",
  "To those who help oppressors, even if they don't do the evil themselves; though there's no blame on someone forced")
R(*S, "held-back", "What did the Prophet ﷺ say, on expeditions, of people left behind in Madīnah?",
  "Those who meant to come but were held back by a valid excuse had the full reward of those on the expedition")
R(*S, "held-back", "Which ḥadīth shows you can earn the full reward of a deed you were held back from?",
  "Those held back in Madīnah", extra=("reverse",))
R(*S, "heirs", "What is better than giving most of your estate away?",
  "Leaving your heirs self-sufficient")
R(*S, "heirs", "What reward is there for something small given for Allah's pleasure?",
  "It is always rewarded, even a morsel you put in your wife's mouth")
R(*S, "heirs", "Which ḥadīth shows that even feeding your wife earns reward?", "Leaving your heirs well off",
  extra=("reverse",))

T = ("tawbah", "Repentance")
R(*T, "prophets-istighfar", "How many times a day did the Prophet ﷺ seek forgiveness and repent?",
  "More than seventy times; in another ḥadīth, a hundred", mine=True)
R(*T, "lost-camel", "How happy is Allah with a servant's repentance?",
  "Happier than a man who lost his camel in the desert, thought he would die, and then found it")
R(*T, "sun-from-west", "Until when is repentance accepted?", "Until the sun rises from the west")
R(*T, "seeker", "What do the angels do for the seeker of knowledge?",
  "Lower their wings for him, pleased with what he seeks")
R(*T, "with-whom-you-love", "What did the Prophet ﷺ tell those who feared they couldn't keep up in good deeds?",
  "A person will be with those he loves")

P_ = ("sabr", "Patience")
RC(*P_, "chastity", f"Whoever seeks to be chaste, Allah {k(1, 'makes chaste')}; whoever seeks to be self-sufficient, "
    f"Allah {k(2, 'makes self-sufficient')}; whoever strives for patience, Allah {k(3, 'makes patient')}; and no one "
    f"is given anything {k(4, 'better and vaster than patience')}.")
R(*P_, "chastity", "What self-sufficiency does that ḥadīth mean?",
  "Not the false sense of needing no one, but the legitimate wish not to lean too much on others")
R(*P_, "amazing-believer", "Why is the believer's affair amazing?",
  "All of it is good, and only for him: in joy he is thankful, and in hardship patient, and both are good for him")
R(*P_, "first-strike", "When is patience truly tested?",
  "At the first strike of calamity. Patience later still counts, but the first reaction is the real test")
R(*P_, "taken-beloved", "What recompense does Allah promise a believer whose beloved He takes, and who seeks the "
  "reward?", "Only Paradise")

M = ("iqtisad", "Moderation in worship")
R(*M, "vow-to-fast", "In another narration, how did the Prophet ﷺ bring Ibn ʿAmr down on completing the Qurʾān?",
  "From once a month to every twenty days, then ten, then seven, and no faster")
R(*M, "vow-to-fast", "What is the seven-day limit on completing the Qurʾān meant to guide towards?",
  "Reflecting on the Qurʾān")
R(*M, "vow-to-fast", "How much should one recite, by the preferred opinion?",
  "As much as one can keep up consistently, whether energetic or not, so long as no duty is neglected")
R(*M, "vow-to-fast", "How should someone with public duties, such as leading or teaching, set his recitation?",
  "At an amount he can keep up without compromising those duties")
R(*M, "vow-to-fast", "How much did the salaf cut down their recitation?",
  "It varied with each one's circumstances, understanding and responsibilities")
R(*M, "vow-to-fast", "What does “your child has a right over you” make wājib on the father?",
  "Cultivating good character in his child and teaching him the religious duties he needs, before puberty; and on "
  "every guardian", extra=("children",))
R(*M, "vow-to-fast", "On whom else did al-Shāfiʿī and his school place a child's education?",
  "The mother, if there is no father", extra=("children",))
R(*M, "vow-to-fast", "Who pays for a child's education?",
  "The child, from his own wealth, such as an inheritance; if he has none, whoever must provide for him",
  extra=("children",))
R(*M, "vow-to-fast", "“There is no fasting for one who fasts continuously.” How can it be read?",
  "As a statement, or as a duʿāʾ against him")
R(*M, "vow-to-fast", "How did Dāwūd pray at night, and what came of it?",
  "He slept half the night, prayed a third, and slept a sixth; and he never fled when he met the enemy")
R(*M, "vow-to-fast", "How did the wife of the Companion who vowed to fast every day complain to his father?",
  "With praise that was really reproach: an excellent man, who hadn't shared her bed or uncovered her veil since she "
  "came. Her way of putting it shows her adab")
R(*M, "vow-to-fast", "What did the Prophet ﷺ advise the Companion who vowed to fast every day?",
  "To treat his wife kindly, and to be moderate in worship")
R(*M, "hanzalah", "What happens in the ḥadīth of Ḥanẓalah's fear?",
  "Ḥanẓalah feared he was a hypocrite: with the Prophet ﷺ, Paradise and Hell were as if before his eyes, but with his "
  "family and work he forgot much. Abū Bakr felt the same. The Prophet ﷺ said that if they stayed in that state, the "
  "angels would shake their hands; but there is a time for this and a time for that")
R(*M, "hanzalah", "Which ḥadīth shows there's a time for worship and remembrance, and a time for worldly duties?",
  "Ḥanẓalah's fear", extra=("reverse",))

SU = ("sunnah", "Adhering to the Sunnah")
R(*SU, "leave-me", "What happens in the ḥadīth “leave me with what I leave you”?",
  "The Prophet ﷺ told them not to ask about what he hadn't instructed: earlier nations were destroyed by excessive "
  "questions and disputing their prophets. What he forbids, avoid; what he commands, do as much as you can")
R(*SU, "leave-me", "How far must you carry out a command, or avoid a prohibition?", "As far as you are able")
RC(*SU, "leave-me", f"Excessive and hypothetical questions were forbidden because {k(1, 'they might bring a prohibition that causes hardship')}; "
   f"{k(2, 'the answer might be something the asker dislikes, and distress him')}; and "
   f"{k(3, 'they burdened the Prophet ﷺ')}.")
R(*SU, "leave-me", "“Leave me with what I leave you” is also in the Arbaʿīn. Which one?", "Arbaʿīn 9",
  mine=True, extra=("link",))
R(*SU, "farewell", "What happens in the ḥadīth of the farewell admonition?",
  "The Prophet ﷺ gave a moving admonition, and they asked for advice as from one bidding farewell. He said: taqwā; "
  "hear and obey even an Abyssinian slave in charge of you; whoever lives will see much disagreement, so hold to my "
  "Sunnah and that of the rightly guided caliphs, bite on it with your molars, and beware of new matters: every "
  "bidʿah is misguidance")
R(*SU, "farewell", "What does “bite on it with your molars” mean?",
  "Hold on with full seriousness, like someone clenching something in his teeth for fear it will be pulled away: the "
  "strongest grip there is")
R(*SU, "farewell", "What is a bidʿah, in the technical sense, according to Ibn Rajab?",
  "Something newly introduced with no foundation in the Sharīʿah")
R(*SU, "farewell", "Something new that has a foundation in the Sharīʿah: in what sense is it a bidʿah?",
  "Only linguistically, not technically")
R(*SU, "farewell", "When the salaf called some innovations good, in what sense did they mean bidʿah?",
  "The linguistic sense")
R(*SU, "farewell", "What did ʿUmar RA say of the congregational tarāwīḥ he established?",
  "“What an excellent bidʿah this is”")
R(*SU, "farewell", "Who added the first adhān of Jumuʿah, and why?",
  "ʿUthmān RA, for the people's need. ʿAlī RA kept it, and Muslims still do")
R(*SU, "farewell", "Why aren't microphones, or the lines on a masjid's carpet, a bidʿah?",
  "They are means to something already legislated, not new acts of worship; and means take the ruling of their ends")
R(*SU, "farewell", "Which ḥadīth says every religious innovation is misguidance?", "The farewell admonition",
  extra=("reverse",))
R(*SU, "farewell", "The farewell admonition is also in the Arbaʿīn. Which one?", "Arbaʿīn 28", mine=True,
  extra=("link",))


AY = ("ayat",)
R(*SU, "ayat", "What is the chapter on adhering to the Sunnah called in full?",
  "The command to preserve the Sunnah and its etiquettes", extra=AY)
R(*SU, "ayat", "What does al-Ḥashr 7 tell you to do with what the Messenger ﷺ brings?",
  "Take whatever he gives you, and abstain from whatever he forbids you", extra=AY)
R(*SU, "ayat", "Al-Najm 3–4, “he does not speak from his own desire”, shows that revelation is of two kinds. What are they?",
  "Recited revelation (waḥy matluww): the Qurʾān. Conveyed revelation (waḥy muballagh): the purified Sunnah", extra=AY)
R(*SU, "ayat", "Which verse shows that the Sunnah is revelation too?", "Al-Najm 3–4: “he does not speak from his own "
  "desire; it is only revelation revealed”", extra=AY + ("reverse",))
R(*SU, "ayat", "According to Āl ʿImrān 31, how does one show love for Allah, and what follows?",
  "By following the Prophet ﷺ: then Allah loves him and forgives his sins", extra=AY)
R(*SU, "ayat", "In “you have in the Messenger of Allah an excellent uswah” (al-Aḥzāb 21), what is an uswah, and "
  "for whom is he one?", "A righteous model to follow; for whoever hopes in Allah and the Last Day", extra=AY)
RC(*SU, "ayat", f"Al-Nisāʾ 65: they will not believe until they {k(1, 'make you judge in what they dispute among themselves')}, "
   f"then {k(2, 'find no discomfort in themselves over what you decide')}, and {k(3, 'submit fully')}.", extra=AY)
R(*SU, "ayat", "In al-Nisāʾ 65, what do shajara (what they dispute) and ḥaraj (discomfort) mean?",
  "Shajara: what became confusing and unclear to them. Ḥaraj: tightness, or doubt", extra=AY)
R(*SU, "ayat", "In al-Nisāʾ 59, “refer it to Allah and the Messenger”: what does that mean, the scholars said?",
  "Refer it to the Book and the Sunnah", extra=AY)
R(*SU, "ayat", "Which verse says that whoever obeys the Messenger ﷺ has obeyed Allah?", "Al-Nisāʾ 80",
  extra=AY + ("reverse",))
R(*SU, "ayat", "What does al-Shūrā 52–53 say the Prophet ﷺ guides to?", "A straight path: the path of Allah", extra=AY)
R(*SU, "ayat", "What does al-Nūr 63 warn those who go against his command of, and what does it show?",
  "A trial, or a painful punishment: so acting on the Sunnah is obligatory", extra=AY)
R(*SU, "ayat", "What does al-Aḥzāb 34 tell the Prophet's ﷺ wives to remember?",
  "What is recited in their houses of Allah's verses and the wisdom", extra=AY)

def RVb(t, m, kind="verbs", extra=()):
    add("vocab", "vocab", bidir(t, m), ["vocab", kind, *extra, "riyad-iqtisad"], source=RV)


def RVp(*f):
    add("vocab", "vocab", cloze(ar(" — ".join([f[0]] + [k(i, x) for i, x in enumerate(f[1:], 1)]))),
        ["vocab", "verbs", "paradigm", "riyad-iqtisad"], source=RV)


add("vocab", "vocab", bidir("أُسْوَة", "a model to follow, an example"), ["vocab", "isms", "riyad-sunnah"],
    source="Riyāḍ al-Ṣāliḥīn, p. 126, footnotes")
add("vocab", "vocab", bidir("حَرَج", "tightness, discomfort; also doubt"), ["vocab", "isms", "riyad-sunnah"],
    source="Riyāḍ al-Ṣāliḥīn, p. 126, footnotes")
add("vocab", "vocab", bidir("شَجَرَ بَيْنَهُمْ", "it was disputed among them, it became confused for them"),
    ["vocab", "verbs", "riyad-sunnah"], source="Riyāḍ al-Ṣāliḥīn, p. 126, footnotes")
RVb("إِرْشَاد", "guidance, directing someone (to what is right)", "isms", ("masdar",))
RVp("أَرْشَدَ", "يُرْشِدُ", "أَرْشِدْ", "إِرْشَاد")
RVb("الدَّوَام", "constancy, keeping something up", "isms", ("masdar",))
RVp("دَامَ", "يَدُومُ", "دُمْ", "دَوَام")
RVb("تَعَطَّلَ", "to be left idle, to fall into neglect")
RVp("تَعَطَّلَ", "يَتَعَطَّلُ", "تَعَطَّلْ", "تَعَطُّل")
RVb("إِخْلَال بِـ", "falling short in, neglecting (a duty)", "isms", ("masdar",))
RVp("أَخَلَّ", "يُخِلُّ", "أَخِلَّ", "إِخْلَال")

# ======================================================================== Ṣarf: the ajwaf's three models
add("sarf2", "sarf", cloze(f"The ajwaf's three verbs to memorise, one per bāb: {k(1, bd('قَالَ يَقُولُ'))} (naṣara), "
                           f"{k(2, bd('بَاعَ يَبِيعُ'))} (ḍaraba) and {k(3, bd('خَافَ يَخَافُ'))} (samiʿa)."),
    ["sarf", "sarf-ajwaf"], science="Ṣarf › 17 · The ajwaf")

# ======================================================================== Qudūrī
QT = ["quduri", "salah"]


def Q(f, b, tags=(), mine=False):
    add("quduri", "qud", basic(f, b), QT + list(tags), mine)


def QC(t, tags=(), mine=False):
    add("quduri", "qud", cloze(t), QT + list(tags), mine)


def QD(t, m, tags=()):
    add("quduri", "qud", bidir(t, m), QT + list(tags) + ["terms"])


SH = ("sahw",)
Q("When the imam forgets, what must his followers do?", "Make sujūd al-sahw with him", SH)
Q("When a follower forgets, who makes sujūd al-sahw?", "No one", SH)
Q("Someone forgets the first sitting and starts to rise. What does he do?",
  "If he is still nearer sitting, his knees not yet lifted, he sits back down. Otherwise he carries on and makes "
  "sujūd al-sahw: going back would break a rukn, the standing, for a wājib", SH)
add("quduri", "qud-ov", cloze("<div>He rises for a fifth rakʿah by mistake:</div>" + table(
    ["", "before the fifth's sajdah", "once he has made it"],
    ["he skipped the final sitting", k(1, "he goes back to sit, and makes sujūd al-sahw"),
     k(2, "the farḍ is void and turns voluntary: he adds a sixth")],
    ["he had sat it, then rose", k(3, "he goes back, and makes sujūd al-sahw"),
     k(4, "his farḍ is complete: he adds a sixth, and the two extra are nafl")])),
    QT + ["sahw", "quduri-overview"], science="Qudūrī › Big picture")
QC(f"Doubt over how many rakʿahs were prayed: if it is rare, {k(1, 'repeat the prayer')}; if it happens often, "
   f"{k(2, 'go by your strongest assumption')}; and with no idea at all, {k(3, 'build on the lower, certain number')}.",
   SH)

IM = ("jamaah", "imamah")
Q("What principle governs who may lead whom?", "The imam's state must be at least as strong as his followers'", IM)
QC(f"So, behind an imam in a weaker state: {k(1, 'someone in wuḍūʾ may not follow a maʿdhūr')}; "
   f"{k(2, 'a woman in purity may not follow one with istiḥāḍah')}; "
   f"{k(3, 'someone who can recite may not follow one who can’t recite enough to fulfil the rukn')}; and "
   f"{k(4, 'someone clothed may not follow one who is not')}.", IM)
QC(f"Not really exceptions: someone with {k(1, 'tayammum')} may lead those with wuḍūʾ, and someone who "
   f"{k(2, 'wiped his footgear')} may lead those who washed, since each fully replaces the other; and someone standing "
   f"may follow one sitting who {k(3, 'makes rukūʿ and sujūd')}, but not one who only gestures.", IM)
Q("For the Ḥanafīs, who may not follow whom, by the prayer each is praying?",
  "Someone praying a farḍ may not follow one praying nafl, nor one praying a different farḍ; but someone praying "
  "nafl may follow one praying a farḍ", IM)
Q("What do the Shāfiʿīs and Ḥanbalīs say about following an imam who prays a different prayer?",
  "All three cases are fine", IM + ("ikhtilaf",))
Q("A follower learns afterwards that his imam wasn't in a state of purity. What do the Ḥanafīs say?",
  "He must repeat the prayer; the other schools disagree", IM + ("ikhtilaf",))

WM = ("jamaah", "women")
Q("What does al-Qudūrī say about women attending the congregation?", "It is disliked", WM)
Q("For Abū Ḥanīfah, which prayers may an elderly woman attend without dislike, and what do the Ṣāḥibān say?",
  "Fajr, Maghrib and ʿIshāʾ; the Ṣāḥibān: all of them", WM + ("ikhtilaf",))
Q("What did ʿUmar RA wish about women and the masjid, as fitan spread?",
  "That they would pray at home; though his own wife still came to the masjid", WM)
Q("What did ʿĀʾishah RA say about women coming to the masjid in later times?",
  "That if the Prophet ﷺ had seen how things were, he would have told them not to come", WM)
Q("What is said of the reward for a woman praying at home, and how strong is the evidence?",
  "That it is greater; though the class noted the ḥadīth for it are weak", WM)
Q("How far have some scholars gone on women attending the masjid?",
  "Some valid opinions, past and present, prohibit it", WM)
Q("What is the class's position on women and the masjid today, and why?",
  "Keeping sisters away does more harm than good: where ḥarām is everywhere, they need tarbiyah, so the next "
  "generation is raised on the dīn", WM)
Q("Why can the ruling on women attending change, and what is Sh. Furhan's view?",
  "It rests on a rationale, and the rationale can change. Sh. Furhan holds that attending is actually encouraged in "
  "minority communities", WM)

MK = ("makruhat",)
QC(f"Disliked in prayer: {k(1, 'playing with one’s clothes, or fidgeting')}; {k(2, 'cracking the knuckles')}; "
   f"{k(3, 'interlocking the fingers')}; {k(4, 'hands on the hips')}; {k(5, 'sitting like a dog')}; and "
   f"{k(6, 'sitting cross-legged without an excuse')}.", MK)
Q("When may one move the pebbles where he prostrates?",
  "Only if he can't make sajdah on them, and then he levels them once", MK)
Q("Why is it disliked to drape a garment over the head or shoulders without putting the arms in the sleeves?",
  "It distracts, needing constant adjustment", MK)
Q("Why was rolling up the sleeves in prayer disliked?", "It was a sign of arrogance then, though hardly now", MK)
Q("Why shouldn't a man tie his hair back in prayer?", "His hair should prostrate with him", MK)
Q("Turning to look right or left is disliked. What actually breaks the prayer?",
  "Turning the chest away from the qiblah", MK)
Q("Returning a salām during prayer: what does each way do?",
  "By tongue, it breaks the prayer; by hand, it is disliked but doesn't", MK)
Q("What does eating or drinking in prayer do?", "Breaks it", MK)

BR = ("breaking",)
Q("Someone praying alone loses his wuḍūʾ without meaning to. What may he do?",
  "Leave, make wuḍūʾ and carry on where he stopped, if he did nothing else that breaks a prayer; though starting "
  "again is much better", BR)
Q("An imam loses his wuḍūʾ during the prayer. What does he do?",
  "Puts someone in his place, usually by drawing a man forward from the row behind, makes wuḍūʾ, and builds on his "
  "prayer", BR)
Q("Someone loses his wuḍūʾ in the final sitting, after the length of the tashahhud. What does he do?",
  "Makes wuḍūʾ and gives the salām", BR)
Q("At that point, someone breaks his wuḍūʾ on purpose, or speaks. What of his prayer?",
  "It is complete, since every rukn is done; but he must repeat it", BR)
Q("Someone has a wet dream while asleep in prayer, or goes mad, faints or laughs aloud. What must he do?",
  "Make wuḍūʾ, and ghusl if needed, and repeat the prayer", BR)
Q("What happens to someone's tayammum if he finds water during the prayer?", "It is lost", BR)
Q("What are the twelve issues, and how do Abū Ḥanīfah and the Ṣāḥibān differ over them?",
  "Twelve things that can happen after every rukn is done, before the salām: Abū Ḥanīfah says the prayer is void, "
  "the Ṣāḥibān that it is complete", BR + ("ikhtilaf",))
QC(f"Some of the twelve issues: {k(1, 'he sees water, after tayammum')}; {k(2, 'his time for wiping the footgear ends')}; "
   f"{k(3, 'he can now bow and prostrate, after praying by gestures')}; {k(4, 'he remembers a prayer he owed before this one')}; "
   f"{k(5, 'the sun rises during Fajr')}; and {k(6, 'ʿAṣr comes in during Jumuʿah')}.", BR + ("ikhtilaf",))
Q("What practical difference does the disagreement over the twelve issues make?",
  "None: the salām is wājib, so the prayer is repeated either way", BR + ("ikhtilaf",))

QA = ("qada",)
Q("What is the ruling on making up missed prayers, and on keeping them in order?", "Both are wājib", QA)
QC(f"The order of missed prayers is dropped {k(1, 'when one forgets')}; {k(2, 'when time is short and one fears missing the current prayer')}; "
   f"and {k(3, 'when they are many: six or more')}.", QA)
Q("You owe a missed prayer and a congregation is starting. What happens to the order?",
  "Nothing changes: a congregation is no reason to delay the make-up", QA)
Q("When should a missed prayer be made up?", "As soon as one remembers it", QA)
Q("Someone hasn't prayed for years. What do the majority say, and what does a minority say?",
  "The majority: estimate what was missed and make it up over a lifetime, as far as possible. A minority: repentance "
  "alone", QA + ("ikhtilaf",))
Q("Which sunnah prayers may be made up?", "Fajr's, it is so stressed, and the four before Ẓuhr", QA)

QC(f"Makrūh taḥrīman: praying {k(1, 'while the sun rises or sets, except that day’s ʿAṣr')}, or {k(2, 'when it is at its zenith')}; "
   f"nor a janāzah or a sajdah of recitation then. Makrūh tanzīhan, for voluntary prayers: {k(3, 'after Fajr until sunrise')}; "
   f"{k(4, 'after ʿAṣr until sunset')}; {k(5, 'after true dawn, besides Fajr’s two sunnah')}; and {k(6, 'before Maghrib')}.",
   ("times", "makruhat"))

NF = ("nawafil",)
QD(f"{bd('نَافِلَة')} (nāfilah), pl. {bd('نَوَافِل')}",
   "a voluntary prayer, something extra: either muʾakkadah or ghayr muʾakkadah", NF)
QC(f"The twelve rakʿahs of sunnah muʾakkadah: {k(1, 'two before Fajr')}; {k(2, 'four before Ẓuhr and two after')}; "
   f"{k(3, 'two after Maghrib')}; and {k(4, 'two after ʿIshāʾ')}.", NF)
QC(f"Sunnah ghayr muʾakkadah: {k(1, 'four before ʿAṣr, or two')}; {k(2, 'four before ʿIshāʾ')}; and "
   f"{k(3, 'four after ʿIshāʾ')}.", NF)
Q("How many rakʿahs of voluntary prayer by day may one pray with one salām?",
  "Two, or four; more than that is disliked", NF)
Q("How many rakʿahs of tahajjud may one pray with one salām, for Abū Ḥanīfah and for the Ṣāḥibān?",
  "Abū Ḥanīfah: up to eight, more being disliked. The Ṣāḥibān: no more than two", NF + ("ikhtilaf",))
Q("In which rakʿahs is recitation wājib, in a voluntary prayer and in witr?", "In every one of them", NF)
Q("Someone starts a voluntary prayer and then breaks it. What must he do?",
  "Make it up: for the Ḥanafīs, a voluntary act once begun must be made up if broken", NF)
Q("Someone breaks a four-rakʿah voluntary prayer in its second pair. How much does he make up?",
  "Two: each pair is a prayer of its own. Abū Yūsuf disagrees", NF + ("ikhtilaf",))
Q("Which prayers may be prayed sitting, with no excuse?", "Any voluntary prayer", NF)
Q("Someone begins a voluntary prayer standing, then sits. What do Abū Ḥanīfah and the Ṣāḥibān say?",
  "Abū Ḥanīfah: it is fine. The Ṣāḥibān: only with an excuse", NF + ("ikhtilaf",))
Q("How may one pray a voluntary prayer on a riding animal?",
  "Facing wherever it goes, with gestures of the head; outside the city, though the commentators agree it doesn't "
  "matter", NF)

# ======================================================================== edits to existing cards
EDITS = [
    ("qud-439", "meaning", "two sajdahs that make up for a wājib missed in the prayer",
     "two sajdahs that make up for forgetting a wājib, delaying it past its place, or adding something to the prayer",
     "your notes now add delaying a wājib, and adding something"),
    ("qud-440", "back", "The tashahhud and a salām; then two sajdahs; then the tashahhud again",
     "After the tashahhud of the final sitting: a salām to the right, Allāhu akbar, two sajdahs, the tashahhud again, "
     "and then both salāms", "your notes now give the full sequence, so it's no longer mine"),
]
TD, TH = '<td style="padding: 6px 8px">', '<th style="padding: 6px 8px">'
ROWS = [("15", "Abū Hurayrah", "speak well or keep silent; honour your neighbour and guest"),
        ("16", "Abū Hurayrah", "do not become angry"), ("17", "Shaddād ibn Aws", "iḥsān in all things"),
        ("18", "Abū Dharr and Muʿādh", "be mindful of Allah wherever you are")]
by_id = {c["id"]: c for d in D_.values() for c in d["cards"]}
for cid, field, old, new, _ in EDITS:
    assert by_id[cid][field].count(old) == 1, cid
    by_id[cid][field] = by_id[cid][field].replace(old, new)
by_id["qud-440"]["tags"] = [t for t in by_id["qud-440"]["tags"]]
a403 = by_id["arbh-403"]
assert a403["text"].count("</table>") == 1 and "{{c4::" in a403["text"] and "{{c5::" not in a403["text"]
a403["text"] = a403["text"].replace("</table>", "".join(
    f"<tr>{TH}{n}</th>{TD}{who}</td>{TD}{k(5 + i, on)}</td></tr>" for i, (n, who, on) in enumerate(ROWS)) + "</table>")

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
L = ["# Draft — the seminary decks, 2026-12-03 to 12-14 (2026-12-15)", "", "Status: **draft, awaiting approval.**", "",
     f"**{len(NEW)} new notes, {sum(ncards(c) for *_, c, _ in NEW)} review cards**, and 3 notes edited (qud-439, "
     "qud-440, and the arbh-403 map). Cards marked *(mine)* go beyond your notes.", ""]
L += open("drafts/notes_2026-12-15_notes.md").read().rstrip("\n").split("\n") + [""]
SECTIONS = [("arb15", "Arbaʿīn 15"), ("arb16", "Arbaʿīn 16"), ("arb17", "Arbaʿīn 17"), ("arb18", "Arbaʿīn 18"),
            ("riyad-ikhlas", "Riyāḍ · Sincerity (review)"), ("riyad-tawbah", "Riyāḍ · Repentance (review)"),
            ("riyad-sabr", "Riyāḍ · Patience (review)"), ("riyad-iqtisad", "Riyāḍ · Moderation in worship, continued"),
            ("riyad-sunnah", "Riyāḍ · Adhering to the Sunnah (new chapter)"), ("vocab", "Vocab"),
            ("sarf", "Ṣarf"), ("qud", "Qudūrī"), ("qud-ov", "Big picture · new")]
for slug, title in SECTIONS:
    L += [f"## {title}", ""]
    for deck, s, c, mine in NEW:
        if s != slug:
            continue
        tag = " *(mine)*" if mine else ""
        if c["type"] == "basic":
            L.append(f"- **{c['id']}**{tag}: {show(c['front'])} → {show(c['back'])}")
        elif c["type"] == "bidir":
            L.append(f"- **{c['id']}**{tag} (both ways): {show(c['term'])} ↔ {show(c['meaning'])}")
        elif "<table" in c["text"]:
            L += ["", f"- **{c['id']}**{tag} (one card per number):", ""] + to_md(c["text"]) + [""]
        else:
            L.append(f"- **{c['id']}**{tag} (cloze): " + re.sub(r"\{\{c(\d+)::(.*?)\}\}", r"[\2]", show(c["text"])))
    L.append("")
L += ["## Edits to existing cards", ""]
for cid, field, _, new, why in EDITS:
    L.append(f"- **{cid}**: {why}. Now: {show(new)}")
L += ["- **arbh-403**: rows 15 to 18 (c5 to c8). As it will read:", ""] + to_md(a403["text"]) + [""]
open("drafts/draft_2026-12-15.md", "w").write("\n".join(L) + "\n")
print(len(NEW), "notes,", sum(ncards(c) for *_, c, _ in NEW), "cards; draft written")
