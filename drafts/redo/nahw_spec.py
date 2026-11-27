"""Tasheel al-Naḥw, rebuilt in outline order (2026-11-27). P() ports an old nahw-NNN (or sarf-NNN) card."""
from redo_lib import Deck, ar, bd, ul, table

k = lambda n, s: "{{c%d::%s}}" % (n, s)   # a cloze deletion, safe inside f-strings

d = Deck("Naḥw", "nahw")
P, B, D, C = d.P, d.B, d.D, d.C

# ------------------------------------------------------------------------------------------------ 0
d.section("0", "The map", "map",
          "Arabic has many language sciences; seminary studies three. Ṣarf gives us the words, naḥw tells us what to "
          "do with them, and together they give correct Arabic; balāghah adds the subtleties of the best "
          "construction. Naḥw's subject is the word (kalimah) and the sentence (kalām), and it teaches two things: how "
          "to join words into a correct sentence, and the state (iʿrāb) of a word's last letter. Some terms mean "
          "different things in naḥw and ṣarf, so always ask which science a term belongs to.")
P("nahw-001"); P("nahw-002"); P("nahw-003")
P("nahw-005"); P("nahw-006")
P("nahw-008")
P("nahw-009")
P("nahw-010")
P("nahw-011")
C("The objectives of studying naḥw, ṣarf and balāghah: immediate, {{c1::to speak, listen, read and write Arabic}}; mid-term, "
  "{{c2::to understand the Qurʾān, ḥadīth and Islamic texts, and act on them}}; ultimate, {{c3::the pleasure of Allah}}.")
P("nahw-015")

# ------------------------------------------------------------------------------------------------ 1
d.section("1", "From lafẓ to kalimah", "kalimah",
          "Any sound a person makes is lafẓ. If a meaning has been assigned to it (waḍʿ: entering it in the "
          "dictionary) it is mawḍūʿ; if not, muhmal. A meaningful utterance is either a single word (mufrad, also "
          "called kalimah) or a compound of two or more words (murakkab, section 7). The kalimah has three types, ism, "
          "fiʿl and ḥarf, which the next sections take in turn.")
P("nahw-016"); P("nahw-017"); P("nahw-018")
P("nahw-020")
P("nahw-023"); P("nahw-024")
P("nahw-025")
P("nahw-026")

# ------------------------------------------------------------------------------------------------ 2
d.section("2", "The ism", "ism",
          "Naḥw uses the classical definition: an ism is a word understood by itself, with no tense. That is wider "
          "than “noun”: it takes in adjectives, pronouns, adverbs and some prepositions, and most Arabic words are "
          "isms. An ism shows itself by twelve signs; it can be definite (al-) or indefinite (tanwīn) but never both "
          "at once; and it is jāmid, maṣdar or mushtaqq.")
P("nahw-027"); P("nahw-028"); P("nahw-029")
B("Give two kinds of word the classical ism includes that English wouldn't call nouns.",
  "Any two of: adjectives, pronouns, adverbs, some prepositions")
P("nahw-031"); P("nahw-032")
P("nahw-033")
P("nahw-034"); P("nahw-035"); P("nahw-036")
P("nahw-109")
P("nahw-110"); P("nahw-111")
B("What can tanwīn indicate about an ism?", "That it is indefinite (nakirah)")
B("What does alif-lām indicate about an ism?", "That it is definite (maʿrifah)")
P("nahw-113")
P("nahw-114"); P("nahw-115"); P("nahw-116")
P("nahw-117"); P("nahw-118"); P("nahw-119")
P("nahw-120")
B("How does مَنْسُوب differ from مَنْصُوب?",
  f"{bd('مَنْسُوب')}, with a sīn: a noun turned into an adjective, a sign of an ism. {bd('مَنْصُوب')}, with a ṣād: the naṣb state")
C("The ism has three types: {{c1::جَامِد}}, {{c2::مَصْدَر}} and {{c3::مُشْتَقّ}}.")
P("nahw-038"); P("nahw-039"); P("nahw-041")
P("nahw-040")
P("nahw-043"); P("nahw-044")

# ------------------------------------------------------------------------------------------------ 3
d.section("3", "The fiʿl", "fil",
          "A fiʿl is also understood by itself, but it has a tense: past, present or future. It can never take tanwīn "
          "or al-, and it is always mushtaqq, derived from the maṣdar. It shows itself by nine signs, and it comes as "
          "the māḍī, the muḍāriʿ or the amr; the nahy is technically a form of the muḍāriʿ.")
P("nahw-045"); P("nahw-046")
P("nahw-047")
P("nahw-049")
P("nahw-121"); P("nahw-122"); P("nahw-123")
B("A word ends in a tāʾ. How does the kind of tāʾ tell you whether it's an ism or a fiʿl?",
  f"A tāʾ marbūṭah (ة) marks an ism; a tāʾ al-taʾnīth, a sākin ت as in {bd('فَتَحَتْ')}, marks a fiʿl")
P("nahw-064", text="The fiʿl has three types: {{c1::المَاضِي}}, {{c2::المُضَارِع}} and {{c3::الأَمْر}}.")
P("nahw-065"); P("nahw-066"); P("nahw-067")
P("nahw-069")

# ------------------------------------------------------------------------------------------------ 4
d.section("4", "Kāna and her sisters", "kana",
          "Kāna and her sisters (al-afʿāl al-nāqiṣah, “the incomplete verbs”) enter a nominal sentence: the mubtadaʾ "
          "stays in rafʿ and is now called the verb's ism; the khabar goes into naṣb as its khabar. They fall into "
          "meaning groups: kāna (was), ṣāra (became), five verbs for a time of day that can also just mean "
          "“became”, mā dāma (as long as), four verbs meaning “always”, and laysa (not). Used as ordinary verbs, "
          "they are called tāmmah.")
P("nahw-191")
P("nahw-192")
P("nahw-194")
P("nahw-195")
P("nahw-196")
P("nahw-197")
C("Kāna's sisters for a time of day: {{c1::أَصْبَحَ}}, the morning; {{c2::أَمْسَى}}, the evening; {{c3::أَضْحَى}}, "
  "mid-morning; {{c4::ظَلَّ}}, the daytime; {{c5::بَاتَ}}, the night.")
B("Besides happening at a time of day, what can aṣbaḥa, amsā, aḍḥā, ẓalla and bāta all mean?", "Became")
P("nahw-203")
P("nahw-204")
P("nahw-205")
P("nahw-206")
P("nahw-207")
P("nahw-208")

# ------------------------------------------------------------------------------------------------ 5
d.section("5", "The ḥarf", "harf",
          "A ḥarf is a word whose meaning only comes out when it is joined to an ism or fiʿl, so it always sits inside "
          "a phrase. Its sign is that it takes none of the other two's signs. A ḥarf is either ʿāmil, changing the "
          "iʿrāb of the word after it, or ghayr ʿāmil. Two families of ʿāmil particles come up: the ḥurūf al-jarr, "
          "which put the ism after them into jarr (learn their meanings), and inna and her sisters (section 6).")
P("nahw-051"); P("nahw-052")
P("nahw-124")
P("nahw-071"); P("nahw-072")
P("nahw-146")
for n in range(147, 160):
    P(f"nahw-{n:03d}")
C("<div>The three kinds of kalimah:</div>" + table(
    ["", bd("اِسْم"), bd("فِعْل"), bd("حَرْف")],
    ["meaning", "by itself", "by itself", "{{c1::only with another word}}"],
    ["tense", "{{c2::none}}", "{{c3::past, present or future}}", "—"],
    ["signs", "twelve", "nine", "{{c4::neither one's}}"]), ov=True)

# ------------------------------------------------------------------------------------------------ 6
d.section("6", "Inna and her sisters", "inna",
          "Inna and her five sisters are particles that resemble verbs (al-ḥurūf al-mushabbahah bi-l-fiʿl). Like "
          "kāna they enter a nominal sentence and change it (both are nawāsikh), but in reverse: the mubtadaʾ goes "
          "into naṣb as the particle's ism, and the khabar stays in rafʿ as its khabar. Memorise the whole list, with "
          "meanings.")
P("nahw-160"); P("nahw-161")
P("nahw-163")
B("What do inna and her sisters do to the mubtadaʾ and khabar?", "They put the mubtadaʾ in naṣb and leave the khabar in rafʿ")
P("nahw-165")
P("nahw-166")
B("Lan and inna are both called “nāṣib”. What does each put in naṣb?",
  "Lan: a muḍāriʿ verb. Inna and her sisters: the mubtadaʾ of a nominal sentence")
P("nahw-168")
for n in range(169, 175):
    P(f"nahw-{n:03d}")
P("nahw-175")
C("<div>What kāna and inna do to a nominal sentence:</div>" + table(
    ["", "the mubtadaʾ", "the khabar"],
    ["on its own", "marfūʿ", "marfūʿ"],
    [f"after {bd('كَانَ')} or a sister (verbs)", "{{c1::marfūʿ, as kāna's ism}}", "{{c1::manṣūb, as kāna's khabar}}"],
    [f"after {bd('إِنَّ')} or a sister (particles)", "{{c2::manṣūb, as inna's ism}}", "{{c2::marfūʿ, as inna's khabar}}"]),
  ov=True)

# ------------------------------------------------------------------------------------------------ 7
d.section("7", "The murakkab: incomplete phrases", "murakkab",
          "A murakkab is two or more words (from rakkaba, to assemble). It is either incomplete (nāqiṣ, also ghayr "
          "mufīd), a phrase that isn't a sentence, or complete (tāmm, also mufīd): a sentence, covered in section 8. "
          "Three incomplete phrases are taught so far: the descriptive (tawṣīfī: a ṣifah describing a mawṣūf), the "
          "possessive (iḍāfī: muḍāf and muḍāf ilayhi) and the demonstrative (ishārī: an ism al-ishārah and what it "
          "points to). Two more come later.")
P("nahw-054"); P("nahw-055")
P("nahw-058"); P("nahw-059")
B("What is the other name for a murakkab nāqiṣ?", "Ghayr mufīd")
B("What is the other name for a murakkab tāmm?", "Mufīd")
C("The kinds of murakkab nāqiṣ taught so far: {{c1::التَّوْصِيفِيّ}}, {{c2::الإِضَافِيّ}} and {{c3::الإِشَارِيّ}}, "
  "with two more to come.")
P("nahw-128"); P("nahw-129"); P("nahw-130"); P("nahw-131")
P("nahw-133"); P("nahw-134"); P("nahw-135")
P("nahw-136"); P("nahw-137"); P("nahw-138"); P("nahw-139")
P("nahw-140"); P("nahw-141"); P("nahw-142"); P("nahw-143")

# ------------------------------------------------------------------------------------------------ 8
d.section("8", "The jumlah", "jumlah",
          "A complete murakkab is a sentence: lafẓun mawḍūʿun murakkabun tāmmun. A sentence that can be true or "
          "false is khabariyyah, a statement; one that can't (a question, a command, a wish) is inshāʾiyyah, of which "
          "there are ten kinds. A khabariyyah sentence is nominal, starting with an ism (mubtadaʾ and khabar, both "
          "marfūʿ), or verbal, starting with a fiʿl (fiʿl and fāʿil, the fāʿil marfūʿ). In both, one part is the "
          "musnad, giving the information, and the other the musnad ilayhi, what it is about.")
P("nahw-062")
P("nahw-076"); P("nahw-077")
P("nahw-079")
D(bd("جُمْلَة اِسْمِيَّة"), "a nominal sentence: it begins with an ism")
D(bd("جُمْلَة فِعْلِيَّة"), "a verbal sentence: it begins with a fiʿl")
P("nahw-081"); P("nahw-082"); P("nahw-083"); P("nahw-084"); P("nahw-085")
P("nahw-086")
P("nahw-087")
B("What can serve as the khabar of a nominal sentence?", "An ism, a fiʿl, or even a complete sentence")
B("How many khabars may a nominal sentence have?", "More than one")
P("nahw-090"); P("nahw-091")
C("The ten kinds of jumlah inshāʾiyyah (1–5): {{c1::الأَمْر}}, {{c2::النَّهْي}}, {{c3::الاِسْتِفْهَام}}, "
  "{{c4::التَّمَنِّي}}, {{c5::التَّرَجِّي}}.")
C("The ten kinds of jumlah inshāʾiyyah (6–10): {{c1::النِّدَاء}}, {{c2::العَرْض}}, {{c3::القَسَم}}, "
  "{{c4::التَّعَجُّب}}, {{c5::العُقُود}}.")
for n in range(94, 102):
    P(f"nahw-{n:03d}")
P("nahw-103")
P("nahw-104")
C("<div>From a sound to a sentence:</div>" + ul(
    ("lafẓ: any sound a person utters", [
        f"{bd('مُهْمَل')}: no meaning assigned",
        (f"{k(1, bd('مَوْضُوع'))}: a meaning assigned", [
            f"{bd('مُفْرَد')}, the kalimah: ism, fiʿl or ḥarf",
            (f"{k(2, bd('مُرَكَّب'))}: two or more words", [
                f"{bd('نَاقِص')}: a phrase, such as tawṣīfī, iḍāfī or ishārī",
                (f"{k(3, bd('تَامّ'))}: a sentence, the jumlah", [
                    f"{bd('خَبَرِيَّة')}: can be true or false; ismiyyah or fiʿliyyah",
                    f"{k(4, bd('إِنْشَائِيَّة'))}: can't be; ten kinds"])])])])), ov=True)

# ------------------------------------------------------------------------------------------------ 9
d.section("9", "Side note: the ḥurūf qamariyyah", "qamariyyah",
          "A side note from chapter 1: the fourteen “moon letters”, before which the lām of al- is pronounced. The "
          "phrase أَبْغِ حَجَّكَ وَخَفْ عَقِيمَهْ contains all of them.")
P("nahw-105"); P("nahw-106"); P("nahw-107"); P("nahw-108")

# ------------------------------------------------------------------------------------------------ 10
d.section("10", "The pronouns", "damair",
          "A ḍamīr is a word used in place of a name. Each has a separate form (munfaṣil, standing alone) and an "
          "attached form (muttaṣil, joined to a word). The chart runs through person, gender and number; the duals "
          "share their forms across genders, and the first person has only two.")
P("nahw-176")
for n in range(177, 189):
    P(f"nahw-{n:03d}")
P("nahw-189"); P("nahw-190")

# ------------------------------------------------------------------------------------------------ 11
d.section("11", "Muʿrab and mabnī", "irab",
          "This is the core of naḥw. A word whose ending changes with outside factors, the words that govern it, is "
          "muʿrab; one whose ending never changes is mabnī. Every ism has iʿrāb, a fiʿl sometimes does, and a ḥarf "
          "never does. There are four states (rafʿ, naṣb, jarr, jazm), shown by vowels or by letters. When a word "
          "shows no state, ask whether it is mabnī: a muʿrab word's state is only hidden (muqaddar), while a mabnī "
          "word has a state only through its position (maḥallī).")
B("Which topic does Tasheel call the core of naḥw?", "Al-muʿrab wa-l-mabnī: which words change their ending, and which don't")
P("sarf-134"); P("sarf-133")
B("What causes iʿrāb, the change at the end of a muʿrab word?", "External factors: the words that govern it, its ʿawāmil")
B("Iʿrāb is the maṣdar of which verb?", "أَعْرَبَ يُعْرِبُ")
P("sarf-132", text="{{c1::All}} أَسْمَاء have إِعْرَاب (a mabnī one only by its position); {{c2::no}} حُرُوف do; "
  "and {{c3::some but not all}} أَفْعَال do")
B("What are the four anwāʿ al-bināʾ, the endings a mabnī word can be fixed on?", "Sukūn, fatḥah, kasrah and ḍammah")
B("What are the four anwāʿ al-iʿrāb?", "Rafʿ, naṣb, jarr and jazm")
C("The sign of each state: rafʿ, {{c1::a ḍammah}}; naṣb, {{c2::a fatḥah}}; jarr, {{c3::a kasrah}}; jazm, "
  "{{c4::a sukūn}}. Each can be replaced by a substitute, such as a letter.")
D(f"{bd('بِالحَرَكَات')} (bi-l-ḥarakāt)", "iʿrāb shown by vowel signs: ḍammah, fatḥah, kasrah or sukūn")
D(f"{bd('بِالحُرُوف')} (bi-l-ḥurūf)", "iʿrāb shown by letters, such as و or ا: only the changing letter is the sign")
B("Which iʿrāb state belongs only to the ism?", "Jarr")
B("Which iʿrāb state belongs only to the fiʿl?", "Jazm")
P("nahw-215"); P("nahw-216"); P("nahw-217")
P("nahw-218"); P("nahw-219")
C("<div>Every ism has a grammatical state, held in one of two ways:</div>" + ul(
    (f"{k(1, bd('إِعْرَاب لَفْظِيّ'))}: on a muʿrab word's own ending", [
        f"{k(2, bd('ظَاهِر'))}: the ending shows it, as in {bd('جَاءَ زَيْدٌ')}",
        f"{k(3, bd('مُقَدَّر'))}: the ending can't show it, as in {bd('جَاءَ الفَتَى')}"]),
    f"{k(4, bd('إِعْرَاب مَحَلِّيّ'))}: by its position only, for a mabnī word, as in {bd('جَاءَ هٰذَا')}"), ov=True)
P("nahw-227")
P("nahw-220"); P("nahw-221")
P("nahw-222")
B("Which verbs are mabnī?", "The māḍī, the amr, and the muḍāriʿ's two feminine plurals")
P("nahw-223")
P("nahw-224", back=f"It resembles a ḥarf in dependence: it needs other words, its {bd('صِلَة')}, to complete its meaning")
P("nahw-225", back="They resemble a ḥarf in form: each is built of fewer than three letters")
D(bd("الشَّبَه الافْتِقَارِيّ"), "resembling a ḥarf in dependence: needing other words to complete the meaning")
D(bd("الشَّبَه الوَضْعِيّ"), "resembling a ḥarf in form: being built of fewer than three letters")
P("nahw-228"); P("nahw-229")

# ------------------------------------------------------------------------------------------------ 12
d.section("12", "Mabnī isms: special pronouns and relatives", "mawsul",
          "Pronouns are mabnī. Two special ones: ḍamīr al-shaʾn (feminine: al-qiṣṣah) points ahead to the sentence "
          "that follows instead of back, and ḍamīr al-faṣl stands between mubtadaʾ and khabar for emphasis. The "
          "relative pronouns (al-asmāʾ al-mawṣūlah, “who, which”) are mabnī too: one can't form a part of the "
          "sentence alone, but needs a ṣilah, a clause with a pronoun (the ʿāʾid) referring back to it. Memorise the "
          "chart; only its duals change with iʿrāb.")
B("What is ḍamīr al-shaʾn?",
  "A pronoun that refers ahead, to the sentence that follows, rather than back to something already mentioned")
B("How does ḍamīr al-qiṣṣah differ from ḍamīr al-shaʾn?", "Only in gender: it is the feminine form")
P("nahw-231")
P("nahw-232"); P("nahw-233"); P("nahw-234")
P("nahw-235")
B("Which relative pronouns are muʿrab?",
  f"Only the duals: {bd('اللَّذَانِ')} and {bd('اللَّتَانِ')} in rafʿ, {bd('اللَّذَيْنِ')} and {bd('اللَّتَيْنِ')} in naṣb and jarr. The rest are mabnī")
B("Which relative pronouns serve every gender and number?", "مَنْ and مَا")
B("How are مَنْ and مَا divided?", f"{bd('مَنْ')} is for intelligent beings; {bd('مَا')} for non-intelligent ones")
P("nahw-237")
P("nahw-238")

# ------------------------------------------------------------------------------------------------ 13
d.section("13", "Mabnī isms: demonstratives", "ishara",
          "Demonstratives (asmāʾ al-ishārah) point at something. Their core is ذَا: the hā in front is a particle that "
          "calls attention (ḥarf tanbīh), and the kāf at the end of the far forms is a particle of address (ḥarf "
          "al-khiṭāb) that can change with who is addressed. There is a near and a far set for each gender and "
          "number; only the duals change with iʿrāb. Watch the spelling: several are written with a small dagger alif.")
P("nahw-239"); P("nahw-240")
B("Which demonstratives are muʿrab?",
  f"Only the duals: {bd('هٰذَانِ')} and {bd('هَاتَانِ')} in rafʿ, {bd('هٰذَيْنِ')} and {bd('هَاتَيْنِ')} in naṣb and jarr, and the far ones likewise. The rest are mabnī")
P("nahw-241"); P("nahw-242")
B("What is the core of every ism al-ishārah?", f"{bd('ذَا')}: prefixes and suffixes are added to it")
P("nahw-244")
B("What is the كَ of ذٰلِكَ called?", f"{bd('حَرْف الخِطَاب')}: the particle of address")
B("How can the ḥarf al-khiṭāb change?",
  f"With the person addressed: {bd('ذٰلِكُمْ')} for a group, as in {bd('ذٰلِكُمُ اللهُ رَبُّكُمْ')} (6:102)")

# ------------------------------------------------------------------------------------------------ 14
d.section("14", "Mabnī isms: verb-nouns and sound-words", "asma-afal",
          "Some isms have a verb's meaning, even a tense, but take none of a verb's signs, so grammarians classed "
          "them as isms: asmāʾ al-afʿāl (verb-nouns, like آمِينَ, “answer!”). Asmāʾ al-aṣwāt are words that stand for "
          "sounds. Both are mabnī.")
P("nahw-246")
B("What does an ism fiʿl carry that other isms don't?", "A tense, like a verb")
B("Why is an ism fiʿl still classed as an ism?", "It takes none of a verb's signs, so puzzled grammarians made it an ism with a tense")
for n in range(248, 260):
    P(f"nahw-{n:03d}")
P("nahw-260"); P("nahw-261"); P("nahw-262"); P("nahw-263")

# ------------------------------------------------------------------------------------------------ 15
d.section("15", "Mabnī isms: ẓurūf", "zuruf",
          "Ẓarf means “container” and has three senses: any word meaning a time or place; ṣarf's ism al-ẓarf; and the "
          "role of mafʿūl fīh. This section covers words of time (ẓarf zamān) or place (ẓarf makān) that are mabnī, "
          "though not every ẓarf is: yawm is muʿrab. They usually serve as the mafʿūl fīh. Directional ones like "
          "qabla need a muḍāf ilayhi; when it is obvious and dropped, they are built on a ḍammah.")
C("Ẓarf has three meanings: {{c1::a word meaning a time or place}}; {{c2::a derived ism on a time-or-place pattern, "
  "ṣarf's ism al-ẓarf}}; and {{c3::the mafʿūl fīh}}.")
B("Which ẓurūf does the chapter on the mabnī cover?",
  f"Words of time or place that are mabnī; not every ẓarf is, since {bd('يَوْم')} is muʿrab")
B("What role do these ẓurūf usually play in a sentence?", "The mafʿūl fīh")
P("nahw-284"); P("nahw-285")
P("nahw-266")
D(bd("إِذِ الفُجَائِيَّة"), "idh of suddenness: “when suddenly”")
D(bd("إِذِ التَّعْلِيلِيَّة"), "idh of cause: “because”")
P("nahw-268"); P("nahw-269"); P("nahw-270")
P("nahw-271"); P("nahw-272")
P("nahw-273")
P("nahw-274"); P("nahw-275")
B("What does a directional ẓarf like قَبْلَ need after it?", "A muḍāf ilayhi")
B("A directional ẓarf's obvious muḍāf ilayhi is left out. What is the ẓarf built on?",
  f"A ḍammah: {bd('لِلَّهِ الأَمْرُ مِنْ قَبْلُ وَمِنْ بَعْدُ')} (30:4)")
for n in range(277, 284):
    P(f"nahw-{n:03d}")

# ------------------------------------------------------------------------------------------------ 16
d.section("16", "Mabnī isms: kināyāt", "kinayat",
          "Kināyāt stand in for something left unnamed: kam and kadhā for an amount, kayta and dhayta for words or "
          "events. Kam can ask (kam al-istifhāmiyyah, “how many?”) or exclaim (kam al-khabariyyah, “how many a …!”).")
P("nahw-286")
P("nahw-287")
D(bd("كَمِ الاِسْتِفْهَامِيَّة"), f"kam that asks how many: {bd('كَمْ كِتَابًا قَرَأْتَ؟')}, “how many books did you read?”")
D(bd("كَمِ الخَبَرِيَّة"), f"kam that exclaims: {bd('كَمْ كِتَابٍ قَرَأْتُ!')}, “how many a book I've read!”")
P("nahw-289"); P("nahw-290")
B("What do kam and kadhā stand in for?", "An unnamed amount")
B("What do kayta and dhayta stand in for?", "Unnamed words or events")
C("<div>Which words are mabnī:</div>" + ul(
    "every ḥarf",
    "of the verbs: the māḍī, the amr, and a muḍāriʿ with nūn al-niswah or a directly joined nūn al-tawkīd",
    ("of the isms, those that resemble a ḥarf:", [
        "{{c1::pronouns}}", "{{c2::relatives}}", "{{c3::demonstratives}}",
        "{{c4::verb-nouns and sound-words}}", "{{c5::some ẓurūf}}", "{{c6::kināyāt}}"]))
  + "<div>Every other ism is muʿrab.</div>", ov=True)

# ------------------------------------------------------------------------------------------------ 17
d.section("17", "Munṣarif and ghayr munṣarif", "munsarif",
          "Most muʿrab isms are munṣarif: they take tanwīn and all three endings. Some are ghayr munṣarif (mamnūʿ min "
          "al-ṣarf, where ṣarf means tanwīn): they never take tanwīn or a kasrah, so their jarr shows as a fatḥah, "
          "unless they have al- or are muḍāf. An ism becomes ghayr munṣarif through one strong cause (the jamʿ "
          "muntahā al-jumūʿ, or a final alif of taʾnīth) or two weak causes: one of meaning (being a name or a "
          "descriptor) plus one of form.")
B("When is an ism ghayr munṣarif?", "Only when a cause makes it so; otherwise it is munṣarif")
P("nahw-293"); P("nahw-294")
P("nahw-295")
P("nahw-296")
P("nahw-297")
P("nahw-298")
P("nahw-299")
P("nahw-300"); P("nahw-301"); P("nahw-302")
B("Which sign of femininity is a strong cause on its own?", "The alif of taʾnīth")
D(f"{bd('أَلِف مَقْصُورَة')} (alif maqṣūrah)", f"a final alif with no hamzah after it: {bd('ذِكْرَى')}, {bd('حُبْلَى')}")
D(f"{bd('أَلِف مَمْدُودَة')} (alif mamdūdah)", f"a final alif followed by a hamzah: {bd('صَحْرَاء')}, {bd('حَمْرَاء')}")
P("nahw-304"); P("nahw-305")
P("nahw-306")
P("nahw-307"); P("nahw-308")
P("nahw-309")
P("nahw-310")
P("nahw-311"); P("nahw-312")
P("nahw-313")
D(bd("الأَلِف وَالنُّون الزَّائِدَتَان"), "an added alif and nūn at the end, as a weak cause of form")
P("nahw-314")
D(bd("وَزْن الفِعْل"), "being on a verb's pattern, as a weak cause of form")
P("nahw-315")
P("nahw-316"); P("nahw-317")
for n in range(318, 328):
    P(f"nahw-{n:03d}")

# ------------------------------------------------------------------------------------------------ 18
d.section("18", "Muʿrab isms by their ending", "endings",
          "Tasheel also sorts muʿrab isms by how their ending carries iʿrāb. A ṣaḥīḥ ism (in naḥw: not ending in a "
          "weak letter) shows its vowels normally, and so does one ending in a wāw or yāʾ after a sukūn, which is "
          "treated as ṣaḥīḥ. The six nouns (أَبٌ and the rest) show iʿrāb with long letters when muḍāf. The maqṣūr, "
          "ending in alif maqṣūrah, hides all its vowels; the manqūṣ, ending in a yāʾ after a kasrah, hides some, and "
          "loses its yāʾ when indefinite. The book's table 2.11 has the remaining categories.")
C("Categories of muʿrab ism in your notes: {{c1::al-ism al-ṣaḥīḥ}}, {{c2::al-ism al-qāʾim maqām al-ṣaḥīḥ}}, "
  "{{c3::al-asmāʾ al-sittah al-mukabbarah}}, {{c4::al-ism al-maqṣūr}} and {{c5::al-ism al-manqūṣ}}.")
D(bd("الاِسْم الصَّحِيح"), "an ism that doesn't end in a weak letter")
B("How does ṣaḥīḥ in naḥw differ from ṣaḥīḥ in ṣarf?",
  "In naḥw, an ism that doesn't end in a weak letter. In ṣarf, a verb with no hamzah, doubled letter or weak letter "
  "among its root letters")
D(bd("الاِسْم القَائِم مَقَامَ الصَّحِيح"),
  f"an ism ending in a wāw or yāʾ after a sukūn, such as {bd('دَلْو')} and {bd('ظَبْي')}: it takes its vowels like a ṣaḥīḥ ism")
D(bd("الأَسْمَاء السِّتَّة المُكَبَّرَة"), "six nouns, not in diminutive form, that show their iʿrāb with long letters when muḍāf")
C("The six nouns: {{c1::أَبٌ}}, {{c2::أَخٌ}}, {{c3::حَمٌ}}, {{c4::هَنٌ}}, {{c5::فُو}} and {{c6::ذُو}}.")
B("Why are the six nouns called mukabbarah?", "They aren't in the diminutive (muṣaghghar) form")
C("The six nouns' iʿrāb: when not muḍāf, {{c1::by vowels: أَبٌ، أَبًا، أَبٍ}}; when muḍāf to the speaker's yāʾ, "
  "{{c2::hidden: أَبِي}}; when muḍāf to anything else, {{c3::by long letters: أَبُو، أَبَا، أَبِي}}.")
D(bd("الاِسْم المَقْصُور"), f"an ism ending in an alif maqṣūrah, such as {bd('الفَتَى')}")
D(bd("الاِسْم المَنْقُوص"), f"in naḥw: an ism ending in a yāʾ after a kasrah, such as {bd('القَاضِي')}")
B("How does the manqūṣ of naḥw differ from the nāqiṣ verb of ṣarf?",
  "The naḥw manqūṣ is an ism ending in a yāʾ after a kasrah. The ṣarf nāqiṣ is a verb whose third root letter is weak")
B("When is the yāʾ of an ism manqūṣ written and kept?", f"When the word is maʿrifah, with al- or as a muḍāf: {bd('القَاضِي')}")
B("In the rule for the manqūṣ's yāʾ, what does maʿrifah mean?", "Having al-, or being muḍāf")
B("What happens to the yāʾ of an indefinite manqūṣ in rafʿ and jarr?", f"It drops, and the tanwīn goes on the letter before it: {bd('قَاضٍ')}")
B("In which state does an indefinite manqūṣ get its yāʾ back?", f"Naṣb, with an alif after it: {bd('قَاضِيًا')}")
C("<div>How a muʿrab ism's ending carries its state:</div>" + table(
    ["", "example", "its state shows"],
    ["ṣaḥīḥ, and the ism treated as ṣaḥīḥ", bd("كِتَابٌ، دَلْوٌ"), "in its vowels, all visible"],
    ["the six nouns, muḍāf (not to the speaker's yāʾ)", bd("أَبُوكَ"), "{{c1::in long letters: و، ا، ي}}"],
    ["maqṣūr", bd("الفَتَى"), "{{c2::never: all three states are hidden}}"],
    ["manqūṣ", bd("القَاضِي"), "{{c3::only in naṣb: rafʿ and jarr are hidden}}"]), ov=True)
C(f"<div>Placing {bd('القَاضِي')} in {bd('مَرَرْتُ بِالقَاضِي')}:</div>" + ul(
    f"after {bd('بِ')}, its state is {k(1, 'jarr')}",
    f"it ends in a yāʾ after a kasrah, so it is {k(2, bd('مَنْقُوص'))}",
    f"so its iʿrāb is {k(3, bd('مُقَدَّر'))}"), ov=True)
C(f"<div>Placing {bd('أَحْمَدَ')} in {bd('مَرَرْتُ بِأَحْمَدَ')}:</div>" + ul(
    f"after {bd('بِ')}, its state is jarr",
    f"two weak causes: it is a name, and it is {k(1, 'on a verb’s pattern, ' + bd('أَفْعَلُ'))}; so it is "
    f"{k(2, 'ghayr munṣarif')}",
    f"so its jarr shows as {k(3, 'a fatḥah')}, and it has no tanwīn"), ov=True)
