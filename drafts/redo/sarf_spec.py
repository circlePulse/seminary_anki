"""Ṣarf, rebuilt in outline order (2026-11-27). P() ports an old sarf-NNN card; B/D/C are new or rewritten."""
from redo_lib import Deck, ar, bd, ul, table

k = lambda n, s: "{{c%d::%s}}" % (n, s)   # a cloze deletion, safe inside f-strings

d = Deck("Ṣarf", "sarf")
P, B, D, C = d.P, d.B, d.D, d.C

# ------------------------------------------------------------------------------------------------ 0
d.section("0", "The map", "map",
          "Ṣarf studies the shapes of words. Almost every Arabic word is a root, usually three letters, poured into "
          "a pattern (wazn), and the pattern carries meaning. The course follows the verb first: who does the action "
          "(its 14 forms), when (māḍī or muḍāriʿ), whether the doer is named (active or passive), its grammatical "
          "state, negation and command. Then it turns to the nouns derived from the same roots (ism al-fāʿil and the "
          "rest), the bigger verb families (mazīd fīh, rubāʿī), and verbs whose roots hold a hamzah, a doubled letter "
          "or a weak letter.")
B("In this course, what are both verbs and derived nouns built from?", "The maṣdar")
C("<div>Everything that decides one exact verb form:</div>" + ul(
    "its {{c1::root letters}}",
    "its {{c2::bāb}}, which sets the vowels and any added letters",
    "its {{c3::tense}}: māḍī, muḍāriʿ or amr",
    "its {{c4::ṣīghah}}: person, gender and number",
    "its {{c5::voice}}: maʿlūm or majhūl",
    "and, for the muḍāriʿ only, its {{c6::state}}: marfūʿ, manṣūb or majzūm")
  + f"<div>For example, {bd('يُنْصَرُ')} is {bd('ن ص ر')} · {bd('نَصَرَ يَنْصُرُ')} · muḍāriʿ · {bd('هُوَ')} · majhūl · "
    "marfūʿ.</div>", ov=True)

# ------------------------------------------------------------------------------------------------ 1
d.section("1", "Root letters, wazn and ṣīghah", "wazn",
          "Every word ṣarf studies (an inflected noun or a conjugated verb) can be measured against the model verb "
          "فَعَلَ. Its three letters name the positions in any "
          "root: the first root letter is the fāʾ, the second the ʿayn, the third the lām. A word's wazn is its shape "
          "written on those letters. A ṣīghah is one filled-in entry in a conjugation table: a real verb with a real "
          "pronoun. The wazn is the mould; the ṣīghah is what comes out of it. A full conjugation has 14 ṣiyagh.")
C("A root's letters are named after فَعَلَ: the first is the {{c1::fāʾ al-kalimah}}, the second the "
  "{{c2::ʿayn al-kalimah}}, and the third the {{c3::lām al-kalimah}}.")
D(f"{bd('وَزْن')} (wazn)", "a word's pattern, written on the letters ف ع ل")
B("Which words does ṣarf measure on ف ع ل?", "Inflected nouns and conjugated verbs (not ḥurūf, and not mabnī nouns)")
D(f"{bd('صِيغَة')} (ṣīghah), plural {bd('صِيَغ')}", "one entry in a conjugation table: the verb with a particular pronoun")
P("sarf-248")
P("sarf-025")

# ------------------------------------------------------------------------------------------------ 2
d.section("2", "The verb's parts: fiʿl and ḍamīr", "damir",
          "Every conjugated verb has two parts: the fiʿl, which carries the meaning, and the ḍamīr, the pronoun that "
          "says who does it. The pronoun encodes person (ghāʾib, mukhāṭab, mutakallim), gender (mudhakkar, "
          "muʾannath) and number (mufrad, muthannā, jamʿ). Combining them gives the 14 ṣiyagh, each with its own "
          "name. Most pronouns are visible suffixes (bāriz); in huwa and hiya the pronoun is hidden inside the verb "
          "(mustatir).")
P("sarf-002")
P("sarf-003")
P("sarf-004"); P("sarf-005"); P("sarf-006")
P("sarf-008"); P("sarf-009")
P("sarf-010"); P("sarf-011"); P("sarf-012")
P("sarf-014")
P("sarf-015"); P("sarf-016")
P("sarf-018")
P("sarf-019"); P("sarf-020")
P("sarf-026"); P("sarf-027"); P("sarf-028")
P("sarf-029")
P("sarf-030")
P("sarf-031")
B("How do person, gender and number add up to the 14 ṣiyagh?",
  "Six third-person forms, six second-person forms and two first-person forms")
for n in range(33, 47):
    P(f"sarf-{n:03d}")
P("sarf-047"); P("sarf-048")

# ------------------------------------------------------------------------------------------------ 3
d.section("3", "The māḍī", "madi",
          "The māḍī is the past tense. Its 14 forms add the pronoun suffixes to the end of the verb. The tables use "
          "فَتَحَ (to open) as the model. Two traps: four forms look identical without vowels (فعلت), and a wāw "
          "pronoun at the end is always followed by a silent alif.")
P("sarf-066")
B("The conjugation tables use فَتَحَ as their model verb. What does it mean?", "To open")
for n in range(51, 65):
    P(f"sarf-{n:03d}")
P("sarf-065")
P("sarf-067", front="Which four māḍī forms look identical without vowels?")
P("sarf-068")
P("sarf-069")

# ------------------------------------------------------------------------------------------------ 4
d.section("4", "The muḍāriʿ", "mudari",
          "The muḍāriʿ covers both the present and the future. Each of its forms has four components: the fiʿl, the "
          "ḍamīr, the prefix (ḥarf al-muḍāriʿ) and the ʿalāmat al-iʿrāb that shows its state. By their endings the 14 "
          "forms split into three groups, which matter again in section 7: five have no suffix, the two feminine "
          "plurals end in nūn al-niswah, and the other seven end in nūn al-iʿrāb.")
P("sarf-070")
P("sarf-071"); P("sarf-072")
P("sarf-074"); P("sarf-075")
P("sarf-076", text="Each ṣīghah of the muḍāriʿ has four components, in order: {{c1::الفِعْل}}, {{c2::الضَّمِير}}, "
  "{{c3::حَرْف المُضَارِع}} and {{c4::عَلَامَة الإِعْرَاب}}.")
B("A māḍī form has two components and a muḍāriʿ form has four. Which two does the muḍāriʿ add?",
  "Ḥarf al-muḍāriʿ, the prefix, and ʿalāmat al-iʿrāb, the sign of its state", ov=True)
P("sarf-077", meaning="the prefix of a muḍāriʿ verb")
P("sarf-078")
P("sarf-079")
P("sarf-080")
for n in range(81, 95):
    P(f"sarf-{n:03d}")
B("By their endings, how do the 14 muḍāriʿ forms divide?",
  "Five have no suffix; two, the feminine plurals, end in nūn al-niswah; seven end in nūn al-iʿrāb")
P("sarf-095", front="Which five muḍāriʿ forms carry no pronoun suffix?", back="هُوَ، هِيَ، أَنْتَ، أَنَا، نَحْنُ")
B("In the grammar books, which five muḍāriʿ forms are called al-afʿāl al-khamsah?",
  f"The five ending in nūn al-iʿrāb: {bd('يَفْعَلَانِ، تَفْعَلَانِ، يَفْعَلُونَ، تَفْعَلُونَ، تَفْعَلِينَ')}")
P("sarf-097"); P("sarf-098")
P("sarf-100")

# ------------------------------------------------------------------------------------------------ 5
d.section("5", "The six abwāb of family one", "abwab",
          "A thulāthī mujarrad verb (family one) has only its three root letters in the huwa form; families two and up "
          "(mazīd fīh) add letters and come in section 12. Within family one, verbs fall into six abwāb according to "
          "the vowel on the ʿayn in the māḍī and in the muḍāriʿ. Each bāb is named by a model verb, and their order of "
          "commonality must be memorised.")
P("sarf-105"); P("sarf-106")
D(f"{bd('بَاب')} (bāb), plural {bd('أَبْوَاب')}", "a category of verbs that share a pattern")
P("sarf-104")
P("sarf-108")
P("sarf-109")
P("sarf-112", back="نَصَرَ يَنْصُرُ")
P("sarf-113", back="ضَرَبَ يَضْرِبُ")
P("sarf-114", back="فَتَحَ يَفْتَحُ")
P("sarf-115", back="سَمِعَ يَسْمَعُ")
P("sarf-116", back="كَرُمَ يَكْرُمُ")
P("sarf-117", back="حَسِبَ يَحْسِبُ")
P("sarf-118")
P("sarf-120")

# ------------------------------------------------------------------------------------------------ 6
d.section("6", "Active and passive", "majhul",
          "A verb is maʿlūm (active) when its doer is mentioned, and majhūl (passive) when the doer is left out and the "
          "verb is attributed to the object. The passive changes vowels only, by two fixed rules: one for the past, "
          "one for the present.")
B("What are a verb's two voices?", "Active and passive")
P("sarf-125"); P("sarf-126")
B("What makes a verb maʿlūm?", "Its doer (fāʿil) is mentioned")
B("What is the full name of the maʿlūm verb?", f"{bd('فِعْلٌ مَعْلُومٌ فَاعِلُهُ')}: the verb whose doer is known")
B("What makes a verb majhūl?", "Its doer isn't mentioned, and the verb is attributed to the direct object")
B("What is the full name of the majhūl verb?", f"{bd('فِعْلٌ مَجْهُولٌ فَاعِلُهُ')}: the verb whose doer is unknown")
P("sarf-127"); P("sarf-128")
P("sarf-146"); P("sarf-145"); P("sarf-147"); P("sarf-149")
P("sarf-159"); P("sarf-160")

# ------------------------------------------------------------------------------------------------ 7
d.section("7", "The muḍāriʿ's three states", "irab",
          "Of the verb's tenses only the muḍāriʿ is muʿrab: its ending changes with its grammatical state. It is "
          "marfūʿ by default, manṣūb after a ḥarf nāṣib (such as lan) and majzūm after a ḥarf jāzim (such as lam). "
          "How the change shows depends on the three groups from section 4.")
B("Of the verb's tenses, which one is muʿrab?", "The muḍāriʿ")
C("The muḍāriʿ has three states: {{c1::مَرْفُوع}}, the default; {{c2::مَنْصُوب}}, after a ḥarf nāṣib; and "
  "{{c3::مَجْزُوم}}, after a ḥarf jāzim.")
C("<div>How the muḍāriʿ shows its state:</div>" + table(
    ["", f"the five with no suffix: the lām's vowel<br>{bd('يَفْتَحُ')}", f"the seven with nūn al-iʿrāb<br>{bd('يَفْتَحَانِ')}",
     f"the two feminine plurals<br>{bd('يَفْتَحْنَ')}"],
    ["marfūʿ", "{{c1::ḍammah}}", "the nūn stays", ("{{c5::no change in any state}}", 3, "rows")],
    ["manṣūb", "{{c2::fatḥah}}", ("{{c4::the nūn drops}}", 2, "rows")],
    ["majzūm", "{{c3::sukūn}}"]), ov=True)
B("Why don't the two feminine plurals change with the muḍāriʿ's state?", "They are considered mabnī")
for n in (148, 150, 151, 152, 153, 154, 155, 156, 157, 158):
    P(f"sarf-{n:03d}")

# ------------------------------------------------------------------------------------------------ 8
d.section("8", "Negation", "nafy",
          "A verb is muthbat (affirmative) or manfī (negated). The māḍī is negated with mā. The muḍāriʿ has four "
          "negating particles, which differ in two ways: the time they give (lam a past meaning, lā a future one, lan "
          "an emphatic future) and whether they change the verb's state (lam and lan do: they are ʿāmil).")
P("sarf-161"); P("sarf-162")
B("How is the māḍī negated?", "With مَا before it")
P("sarf-165")
B("Of the four particles that negate the muḍāriʿ, which two are ʿāmil?", "لَمْ and لَنْ")

# ------------------------------------------------------------------------------------------------ 9
d.section("9", "Command and prohibition", "amr",
          "The amr commands the person spoken to, so it exists only for the mukhāṭab; it is built from the muḍāriʿ in "
          "three steps. To command a third person (“let him …”) Arabic uses lām al-amr, and to forbid it uses lā "
          "al-nāhiyah; both make the verb majzūm. A lā that leaves the verb unchanged only negates.")
B("For which person is the amr formed?", "Only the second person, the mukhāṭab")
P("sarf-171")
B("What is the amr of تَنْصُرُ?", "اُنْصُرْ")
B("What is the amr of تَنْصُرُونَ?", "اُنْصُرُوا")
P("sarf-172")
B("How is a command given to a third person: “let him …”?", f"With lām al-amr before the muḍāriʿ: {bd('لِيَنْصُرْ')}, “let him help”")
B("What vowel does lām al-amr normally take?", "A kasrah")
P("sarf-174")
P("sarf-175")
P("sarf-176")
B("What do you call a لَا that makes the muḍāriʿ majzūm, as a prohibition?", "لَا النَّاهِيَة")
B("A لَا comes before a muḍāriʿ and leaves it unchanged. What kind of لَا is it?", f"{bd('لَا النَّافِيَة')}: it only negates")
B("How do لَا تَنْصُرْ and لَا تَنْصُرُ differ in meaning?",
  f"{bd('لَا تَنْصُرْ')}: “don't help”, a prohibition. {bd('لَا تَنْصُرُ')}: “you don't help” or “you won't help”, a negation")
C("<div>What each particle does to the muḍāriʿ:</div>" + table(
    ["", "meaning", "the muḍāriʿ becomes"],
    [bd("لَمْ"), "“did not”", "{{c1::majzūm}}"],
    [bd("لَنْ"), "“will never”", "{{c2::manṣūb}}"],
    [bd("لَا النَّافِيَة"), "“will not”", "{{c3::unchanged: marfūʿ}}"],
    [bd("لَا النَّاهِيَة"), "“don't!”", "{{c1::majzūm}}"],
    [bd("لَام الأَمْر"), "“let him …”", "{{c1::majzūm}}"]), ov=True)
B("Which two abwāb of family one give an amr that begins with اُ?",
  f"{bd('نَصَرَ يَنْصُرُ')} and {bd('كَرُمَ يَكْرُمُ')}: the ʿayn of their muḍāriʿ has a ḍammah, as in {bd('اُنْصُرْ')}",
  ov=True)
C(f"<div>Taking apart {bd('لَمْ يَكْتُبُوا')}:</div>" + ul(
    f"root {bd('ك ت ب')}, bāb {k(1, bd('نَصَرَ يَنْصُرُ'))}",
    f"tense: muḍāriʿ, given a past meaning by {bd('لَمْ')}",
    f"ṣīghah: {k(2, bd('هُمْ'))}",
    f"state: {k(3, 'majzūm')}, shown by {k(4, 'the dropped nūn')}"), ov=True)

# ------------------------------------------------------------------------------------------------ 10
d.section("10", "Derived nouns", "mushtaqq",
          "From the maṣdar, ṣarf derives nouns by pouring the root into set patterns, each with a meaning: the doer "
          "(ism al-fāʿil), the one acted on (ism al-mafʿūl), a lasting quality (al-ṣifah al-mushabbahah), an intense "
          "doer (ism al-mubālaghah), comparison (ism al-tafḍīl), the time or place (ism al-ẓarf) and the tool (ism "
          "al-ālah). Apart from the first two, their own patterns come only from family-one verbs. All of them behave "
          "grammatically like any ism.")
C("Ṣarf's derived nouns, in the order taught: {{c1::ism al-fāʿil}} and {{c2::ism al-mafʿūl}}, "
  "{{c3::al-ṣifah al-mushabbahah}}, {{c4::ism al-mubālaghah}}, {{c5::ism al-tafḍīl}}, {{c6::ism al-ẓarf}} and "
  "{{c7::ism al-ālah}}.")
P("sarf-178")
P("sarf-179")
P("sarf-180"); P("sarf-181")
P("sarf-182")
B("How does the fāʿil differ from the ism al-fāʿil?",
  "The fāʿil is a naḥw role: the doer in a verbal sentence. The ism al-fāʿil is a ṣarf pattern: a derived noun "
  "that names the doer")
P("sarf-184")
P("sarf-185")
P("sarf-186")
P("sarf-187")
P("sarf-193")
P("sarf-194")
P("sarf-195")
P("sarf-196")
P("sarf-197")
P("sarf-188")
P("sarf-199")
P("sarf-200")
P("sarf-189")
P("sarf-201")
P("sarf-202")
P("sarf-203")
P("sarf-192")
P("sarf-190")
P("sarf-204")
P("sarf-247")
P("sarf-198")
B("An unvowelled word fits both a place pattern and a tool pattern. Which reading should you try first, and why?",
  f"The {bd('اِسْم الظَّرْف')}: it is more common than the {bd('اِسْم الآلَة')}")
P("sarf-191")

# ------------------------------------------------------------------------------------------------ 11
d.section("11", "Nūn al-tawkīd", "tawkid",
          "Nūn al-tawkīd is a nūn added to the end of a verb for emphasis, often with a lām of emphasis in front, and "
          "it limits the verb to the future. It comes heavy (with a shaddah) or light (without). Adding it puts two "
          "sukūns side by side; the rules here are how each form resolves that, and the chart must be memorised.")
P("sarf-205")
D(bd("نُون التَّوْكِيد الثَّقِيلَة"), f"the heavy nūn of emphasis, with a shaddah: {bd('لَيَفْتَحَنَّ')}")
D(bd("نُون التَّوْكِيد الخَفِيفَة"), f"the light nūn of emphasis, without a shaddah: {bd('لَيَفْتَحَنْ')}")
P("sarf-206"); P("sarf-207")
B("What is nūn al-tawkīd al-khafīfah mostly used for?", "Flow")
P("sarf-210"); P("sarf-211")
P("sarf-212")
for n in range(213, 219):
    P(f"sarf-{n:03d}")
P("sarf-219")

# ------------------------------------------------------------------------------------------------ 12
d.section("12.0", "Mazīd fīh: the overview", "mazid",
          "Families two and up (thulāthī mazīd fīh) add letters (ḥurūf zāʾidah) to the three root letters, and each "
          "added pattern shifts the meaning. Each family, or bāb, is named after its maṣdar written on ف ع ل, and "
          "also has a Roman numeral. Their passives follow family one's rules; their ism al-fāʿil and ism al-mafʿūl "
          "start with a mīm; and many form the amr without a hamzat al-waṣl. For each bāb you drill every pattern "
          "both ways, then its ṣarf ṣaghīr table.")
P("sarf-220"); P("sarf-221")
P("sarf-223")
P("sarf-224"); P("sarf-225")
C("The mazīd abwāb taught, by number: II {{c1::بَاب التَّفْعِيل}}, III {{c2::بَاب المُفَاعَلَة}}, IV "
  "{{c3::بَاب الإِفْعَال}}, V {{c4::بَاب التَّفَعُّل}}, VI {{c5::بَاب التَّفَاعُل}}, VII {{c6::بَاب الاِنْفِعَال}}, "
  "VIII {{c7::بَاب الاِفْتِعَال}} and X {{c8::بَاب الاِسْتِفْعَال}}.")
P("sarf-226"); P("sarf-227")
P("sarf-130"); P("sarf-131")
C("Built on the muḍāriʿ: {{c1::the amr}}, by dropping its prefix; {{c2::the nahy}}, with لَا before it and the ending "
  "majzūm; and, in the mazīd fīh, {{c3::the ism al-fāʿil and the ism al-mafʿūl}}, by turning its prefix into مُ.", ov=True)
B("Which two derived nouns have their own patterns in every verb family, not only family one?",
  "The ism al-fāʿil and the ism al-mafʿūl", ov=True)

BAB = [("12.1", "II · bāb al-tafʿīl", "tafil", "صَرَّفَ", "تَصْرِيف", range(228, 236), [245]),
       ("12.2", "III · bāb al-mufāʿalah", "mufaala", "قَاتَلَ", "مُقَاتَلَة and قِتَال", range(236, 245), [246]),
       ("12.3", "IV · bāb al-ifʿāl", "ifaal", "أَكْرَمَ", "إِكْرَام", range(254, 262), [262]),
       ("12.4", "V · bāb al-tafaʿʿul", "tafaul", "تَقَبَّلَ", "تَقَبُّل", range(263, 271), [271]),
       ("12.5", "VI · bāb al-tafāʿul", "tafaaul", "تَقَابَلَ", "تَقَابُل", range(272, 280), [280])]
for num, title, slug, model, masdar, pats, tbl in BAB:
    d.section(num, f"Mazīd › {title}", slug,
              f"Every derived pattern of this bāb, drilled both ways, then its ṣarf ṣaghīr table with the model verb "
              f"{model} (maṣdar {masdar}).")
    for n in pats:
        P(f"sarf-{n:03d}")
    for n in tbl:
        P(f"sarf-{n:03d}")

d.section("12.6", "Mazīd › V and VI: the two tāʾ rules", "taa-rules",
          "Bāb al-tafaʿʿul and bāb al-tafāʿul both begin with a tāʾ, and two things can happen to it: in a muḍāriʿ "
          "that already starts with tāʾ, one of the two tāʾs can drop; and when the verb's fāʾ is a letter like ز or "
          "د, the tāʾ can merge into it.")
P("sarf-249"); P("sarf-250")

for num, title, slug, model, masdar, pats, tbl, pre in [
        ("12.7", "VII · bāb al-infiʿāl", "infiaal", "اِنْفَطَرَ", "اِنْفِطَار", range(281, 287), [287], [251]),
        ("12.8", "VIII · bāb al-iftiʿāl", "iftiaal", "اِجْتَنَبَ", "اِجْتِنَاب", range(288, 296), [296], []),
        ("12.9", "X · bāb al-istifʿāl", "istifaal", "اِسْتَنْصَرَ", "اِسْتِنْصَار", range(297, 305), [305], [])]:
    d.section(num, f"Mazīd › {title}", slug,
              f"Every derived pattern of this bāb, drilled both ways, then its ṣarf ṣaghīr table with the model verb "
              f"{model} (maṣdar {masdar})." + (" Bāb al-infiʿāl has no passive." if pre else ""))
    for n in pre:
        P(f"sarf-{n:03d}")
    for n in pats:
        P(f"sarf-{n:03d}")
    for n in tbl:
        P(f"sarf-{n:03d}")
C(f"<div>Taking apart {bd('لَا تُكْرِمُوا')}:</div>" + ul(
    f"root {bd('ك ر م')}, {k(1, bd('بَاب الإِفْعَال') + ', IV')}",
    f"ṣīghah: {k(2, bd('أَنْتُمْ'))}",
    "voice: maʿlūm. In bāb IV the prefix takes a ḍammah in both voices; the kasrah before the last letter shows it "
    "is active",
    f"state: majzūm, shown by the dropped nūn, so this {bd('لَا')} is {k(3, bd('لَا النَّاهِيَة') + ': “don’t honour”')}"),
  ov=True)

# ------------------------------------------------------------------------------------------------ 13
d.section("13", "Rubāʿī verbs", "rubai",
          "A rubāʿī verb has four root letters; the fourth counts as a second lām. Some repeat a pair of letters "
          "(زَلْزَلَ), others have four different letters (بَعْثَرَ). The bare rubāʿī is bāb al-faʿlalah (model "
          "بَعْثَرَ), and the one with added letters taught in class is bāb al-tafaʿlul (model تَسَرْبَلَ).")
P("sarf-222")
P("sarf-252")
B("Which bāb is the rubāʿī mujarrad?", f"{bd('بَاب الفَعْلَلَة')}: {bd('فَعْلَلَ')}")
B("Which bāb of the rubāʿī mazīd fīh is taught in class?", f"{bd('بَاب التَّفَعْلُل')}: {bd('تَفَعْلَلَ')}")
for n in list(range(306, 314)) + [314] + list(range(315, 323)) + [323]:
    P(f"sarf-{n:03d}")
C("<div>The families of verbs:</div>" + table(
    ["", "no added letters<br>(mujarrad)", "added letters<br>(mazīd fīh)"],
    ["three root letters<br>(thulāthī)", "{{c1::family one: the six abwāb}}", "{{c2::the numbered abwāb, II to X}}"],
    ["four root letters<br>(rubāʿī)", f"{k(3, bd('بَاب الفَعْلَلَة'))}", f"{k(4, bd('بَاب التَّفَعْلُل'))}"]), ov=True)

# ------------------------------------------------------------------------------------------------ 14
d.section("14", "Irregular verbs", "irregular",
          "For ṣarf, the letters fall into three groups: the hamzah, the weak letters (ا و ي) and the sound rest. A "
          "verb whose root letters are all sound is ṣaḥīḥ. Irregular verbs have a hamzah (mahmūz), a repeated letter "
          "(muḍāʿaf) or a weak letter (muʿtall) among their roots, and the muʿtall splits by where its weak letter "
          "sits. The mahmūz's hamzah can be lightened or dropped; sections 15 and 16 cover the hamzah in writing and "
          "the mithāl.")
P("sarf-324")
P("sarf-325")
P("sarf-326")
P("sarf-327")
P("sarf-329"); P("sarf-331"); P("sarf-332")
P("sarf-334"); P("sarf-335"); P("sarf-336"); P("sarf-337"); P("sarf-338")
C("<div>Verbs by their root letters:</div>" + ul(
    f"{bd('صَحِيح')}: all sound, as in {bd('نَصَرَ')}",
    ("irregular:", [
        f"{k(1, bd('مَهْمُوز'))}: a hamzah, as in {bd('أَكَلَ')}",
        f"{k(2, bd('مُضَاعَف'))}: the second and third the same, as in {bd('مَدَّ')}",
        (f"{k(3, bd('مُعْتَلّ'))}: a weak letter", [
            f"{k(4, bd('مِثَال'))}: first, as in {bd('وَعَدَ')}",
            f"{k(5, bd('أَجْوَف'))}: in the middle, as in {bd('قَالَ')}",
            f"{k(6, bd('نَاقِص'))}: last, as in {bd('دَعَا')}",
            f"{k(7, bd('لَفِيف مَقْرُون'))}: two, side by side, as in {bd('طَوَى')}",
            f"{k(8, bd('لَفِيف مَفْرُوق'))}: two, apart, as in {bd('وَقَى')}"])])), ov=True)
P("sarf-339")
B("Which weak letter is never a root letter?", "The alif")
B("An alif stands where a root letter should be. What is it really?",
  f"A wāw or yāʾ that has changed into an alif, as in {bd('قَالَ')} (from ق و ل)")
P("sarf-330")
P("sarf-340")
P("sarf-341")
B("When must a hamzah be lightened?", f"When two hamzahs meet and the second is sākin: {bd('أَأْمَنَ')} becomes {bd('آمَنَ')}")
B("What is the ruling on lightening a single sākin hamzah?", f"It is optional: {bd('رَأْس')} can be read {bd('رَاس')}")
P("sarf-343")
P("sarf-345")
P("sarf-346")

# ------------------------------------------------------------------------------------------------ 15
d.section("15", "The hamzah", "hamzah",
          "The alif is not really a letter: it is a lengthened fatḥah, always after a fatḥah and never carrying a "
          "vowel. So any alif-shaped letter with a vowel on it is a hamzah. A hamzah is waṣl (pronounced only when "
          "speech starts with it) or qaṭʿ (always pronounced). In writing, a hamzah sits on an alif, a wāw, a dotless "
          "yāʾ, or on the line by itself; which one depends on its place in the word and on a ranking of vowels.")
B("What is the alif, as opposed to the hamzah?",
  "A lengthened fatḥah, not a letter of its own: it always follows a fatḥah and never carries a vowel")
B("A letter shaped like an alif carries a vowel. What is it really?", "A hamzah")
D(f"{bd('هَمْزَة الوَصْل')} (hamzat al-waṣl)",
  "the connecting hamzah: pronounced at the start of speech, silent when another letter comes before it")
D(f"{bd('هَمْزَة القَطْع')} (hamzat al-qaṭʿ)", "the cutting hamzah: the regular hamzah, always pronounced")
C("A hamzah can be written {{c1::on its own, on the line}}, {{c2::on an alif}}, {{c3::on a wāw}} or "
  "{{c4::on a dotless yāʾ}}.")
B("Where is a hamzah at the start of a word written?", "On an alif: above it, or below it when the hamzah has a kasrah (إ)")
C("For a middle hamzah, its own vowel and the vowel before it compete. From strongest to weakest: {{c1::kasrah}}, "
  "{{c2::ḍammah}}, {{c3::fatḥah}}, {{c4::sukūn}}.")
C("The winning vowel decides a middle hamzah's seat: kasrah, {{c1::a yāʾ}}; ḍammah, {{c2::a wāw}}; fatḥah, "
  "{{c3::an alif}}; sukūn, {{c4::on its own}}.")
B(f"Where does the hamzah of {bd('سُئِلَ')} sit, and why?", "On a yāʾ: its own kasrah beats the ḍammah before it")
B(f"Where does the hamzah of {bd('يَسْأَلُ')} sit, and why?", "On an alif: its own fatḥah beats the sukūn before it")
B(f"Where does the hamzah of {bd('مُؤْمِن')} sit, and why?", "On a wāw: the ḍammah before it beats its own sukūn")
B("How is a hamzah at the end of a word written?",
  f"By the vowel of the letter before it: {bd('قَرَأَ')}, {bd('جَرُؤَ')}, {bd('شَاطِئ')}; on the line after a sukūn, as in {bd('جُزْء')}")
B("A middle hamzah follows an alif or wāw of madd. Where is it written?", f"On its own, on the line, as in {bd('تَسَاءَلُونَ')}")
B("A middle hamzah after an alif of madd has a kasrah. Where is it written?", f"On a yāʾ, as in {bd('قَائِل')}")
B("A middle hamzah comes right after a yāʾ. Where is it written?", f"On a yāʾ, as in {bd('هَيْئَة')}")

# ------------------------------------------------------------------------------------------------ 16
d.section("16", "The mithāl wāwī", "mithal",
          "A mithāl has a weak first root letter. When that letter is a wāw (a mithāl wāwī, like وَعَدَ), three "
          "things can happen to it: it can drop (ḥadhf), change into another letter (qalb), or merge into the letter "
          "after it (idghām). Each happens only in particular places.")
D(f"{bd('مِثَال وَاوِيّ')} (mithāl wāwī)", f"a mithāl whose first root letter is a wāw, such as {bd('وَعَدَ')}")
C("Three things can happen to the wāw of a mithāl wāwī: {{c1::ḥadhf}}, {{c2::qalb}} and {{c3::idghām}}.")
D(f"{bd('قَلْب')} (qalb)", "changing one letter into another")
D(f"{bd('إِدْغَام')} (idghām)", "merging one letter into the one after it")
B("In the muḍāriʿ maʿlūm of a mithāl wāwī with a kasrah on its ʿayn, what happens to the wāw?",
  f"It drops: {bd('يَوْعِدُ')} becomes {bd('يَعِدُ')}")
B("Which two abwāb put a kasrah on the ʿayn of the muḍāriʿ?", f"{bd('ضَرَبَ يَضْرِبُ')} and {bd('حَسِبَ يَحْسِبُ')}")
B("In a mithāl wāwī from bāb fataḥa or samiʿa, what makes the wāw drop from the muḍāriʿ?",
  f"A throat letter as its ʿayn or lām: {bd('يَوْضَعُ')} becomes {bd('يَضَعُ')}")
D(f"{bd('حَرْف حَلْقِيّ')} (ḥarf ḥalqī)", "a throat letter: one whose makhraj is in the throat")
B("Which letters are the throat letters?", "ء ه ع ح غ خ")
B("What happens to the wāw in some maṣādir of a mithāl wāwī?",
  "It drops, a tāʾ marbūṭah is added at the end, and the ʿayn takes a kasrah")
C("Maṣādir that drop their wāw: {{c1::صِلَة}} from وَصْل; {{c2::عِدَة}} from وَعْد; {{c3::جِهَة}} from وَجْه.")
B("When does the wāw of a mithāl wāwī change into a yāʾ?", f"When it is sākin after a kasrah: {bd('اِوْجَلْ')} becomes {bd('اِيجَلْ')}")
B("When does a sākin yāʾ change into a wāw?", f"When it comes after a ḍammah: {bd('يُيْقِنُ')} becomes {bd('يُوقِنُ')}")
B("In bāb al-iftiʿāl, what happens to a first root letter that is a wāw or yāʾ?",
  f"It changes into a tāʾ, which merges with the bāb's tāʾ: {bd('اِوْتَسَعَ')} → {bd('اِتْتَسَعَ')} → {bd('اِتَّسَعَ')}")
