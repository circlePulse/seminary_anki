"""Ṣarf, brought in line with the user's restructured notes and two tests (the Fall 2026 final and the oral test), 2026-12-27.
  python3 drafts/sarf_redo_2026-12-27.py OUTDIR    scratch deck in OUTDIR/x/, and the draft report
  python3 drafts/sarf_redo_2026-12-27.py --write   write decks/sarf2.json and the lock (after approval)
Sections whose notes didn't change keep their cards. New cards go in after the card named by `at`."""
import json, os, re, sys
sys.path.insert(0, "skill/scripts")
from maps import ul, table, to_md
from wrap_arabic import wrap_field

W, SESSION = sys.argv[1] == "--write", "redo-dec27"
k = lambda n, s: "{{c%d::%s}}" % (n, s)
b = lambda s: f"<bdi>{s}</bdi>"
ol = lambda *items: "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"
D = json.load(open("decks/sarf2.json"))
by = {c["id"]: c for c in D["cards"]}
if any(c.get("session") == SESSION for c in D["cards"]):
    sys.exit("already written; edit the cards in place instead")
NEW, EDITS, FIELDS = [], [], ("front", "back", "term", "meaning", "text")


def add(card, at, big=False, mine=False, sec=None):
    """sec: a card id to take the section from, or (title, tag); by default the section of `at`."""
    for f in FIELDS:
        if f in card:
            card[f] = wrap_field(card[f])
    s = sec or at
    title, tags = ("Ṣarf › " + s[0], ["sarf", s[1]]) if isinstance(s, tuple) else (by[s]["science"], list(by[s]["tags"]))
    card.update(tier=1, session=SESSION, science="Ṣarf › Big picture" if big else title,
                tags=[t for t in tags if t != "sarf-overview"] + (["sarf-overview"] if big else []))
    NEW.append({"card": card, "at": at, "big": big, "mine": mine, "title": title})


B = lambda at, f, a, **o: add({"type": "basic", "front": f, "back": a}, at, **o)
T = lambda at, t, m, **o: add({"type": "bidir", "term": t, "meaning": m}, at, **o)
C = lambda at, t, **o: add({"type": "cloze", "text": t, "extra": ""}, at, **o)


def edit(cid, why, **f):
    for x in f:
        f[x] = wrap_field(f[x])
    EDITS.append((cid, why)); by[cid].update(f)


def grid(head, *rows):
    """A conjugation table, right to left: singular, dual, plural. One blank per row."""
    cell = ' class="arabic" style="padding: 4px 7px; font-size: 1.25em"'
    body = ""
    for n, (label, forms) in enumerate(rows, 1):
        two = len(forms) == 2
        tds = "".join(f"<td{cell}{' colspan=2' if two and i else ''}>{k(n, f)}</td>" for i, f in enumerate(forms))
        body += f'<tr><th style="padding: 4px 7px">{label}</th>{tds}</tr>'
    th = "".join(f'<th style="padding: 4px 7px">{h}</th>' for h in ("", "singular", "dual", "plural"))
    return f'<div>{head}</div><table dir="rtl" style="color: inherit; font-size: .8em"><tr>{th}</tr>{body}</table>'


WHO = ("he, they", "she, they (f)", "you (m)", "you (f)", "I, we")
full = lambda head, *rows: grid(head, *zip(WHO, rows))
command = lambda head, *rows: grid(head, *zip(("amr (m)", "amr (f)", "nahy (m)", "nahy (f)"), rows))

# ===================================================================== the method
M = ("0 · How to take apart any verb", "sarf-method")
C("srf-002", "<div>Taking apart any verb, step by step:</div>" + ol(
    k(1, "find its root and its bāb"), k(2, "name its ṣīghah"), k(3, "put the root on the wazn, to get the original form"),
    k(4, "explain the changes from the original form to the word you see"), k(5, "ask what else it could be")), big=True, sec=M)
C("+", "<div>The five things that name a ṣīghah:</div>" + table(["say its", "choices"],
    [k(1, "table"), "māḍī, muḍāriʿ, amr or nahy"], [k(2, "voice"), "maʿlūm or majhūl"], [k(3, "person"), "ghāʾib, mukhāṭab or mutakallim"],
    [k(4, "gender"), "mudhakkar or muʾannath"], [k(5, "number"), "wāḥid, tathniyah or jamʿ"]), big=True, sec=M)
B("+", "What do you take off a verb to find its root?", "Its prefixes, its suffixes and its added letters", sec=M)

# ===================================================================== sections 2 to 10
edit("srf-025", "true of the māḍī only; the muḍāriʿ has five", front="In the māḍī, which two صِيَغ have a pronoun that is مُسْتَتِر?")
edit("srf-094", "now also says these are the hidden pronouns",
     front="Which five muḍāriʿ forms carry no pronoun suffix, so that their pronoun is مُسْتَتِر?")
C("srf-098", "<div>One spelling, more than one ṣīghah:</div>" + ul(
    b("تَفْعَلُ") + ": " + k(1, "she, or you (m/s)"),
    b("تَفْعَلَانِ") + ": " + k(2, "they two (f), you two (m), or you two (f)"),
    b("فَعَلْتُمَا") + ": " + k(3, "you two (m), or you two (f)")), big=True, mine=True, sec="srf-098")
edit("srf-104", "the numbers your oral test uses", text=re.sub(r"\((\d)\) ", lambda m: f"(1{'abcdef'[int(m[1]) - 1]}) ", by["srf-104"]["text"]))
B("srf-107", "What does a verb of bāb فَتَحَ يَفْتَحُ need among its root letters?",
  "A throat letter, as the second or third: ذَهَبَ, فَتَحَ")
C("srf-127", full("The muḍāriʿ majhūl of فَتَحَ, “he is opened” and so on:",
    ("يُفْتَحُ", "يُفْتَحَانِ", "يُفْتَحُونَ"), ("تُفْتَحُ", "تُفْتَحَانِ", "يُفْتَحْنَ"), ("تُفْتَحُ", "تُفْتَحَانِ", "تُفْتَحُونَ"),
    ("تُفْتَحِينَ", "تُفْتَحَانِ", "تُفْتَحْنَ"), ("أُفْتَحُ", "نُفْتَحُ")), mine=True)
B("+", "The majhūl of شَاهَدَ, “he watched”, is شُوهِدَ. Where does its wāw come from?",
  "The alif: it can't follow a ḍammah, so it becomes a wāw", sec="srf-127")
edit("srf-145", "your notes now give لَا both the present and the future",
     text=by["srf-145"]["text"].replace("a future meaning", "a present or future meaning"))
edit("srf-160", "the same", text=by["srf-160"]["text"].replace("“will not”", "“does not”, “will not”"))
B("srf-151", "When does an أَمْر need a هَمْزَة الوَصْل at all?",
  "When dropping the prefix leaves a sākin letter at the start, as in اِفْتَحْ. If not, it needs none, as in عَلِّمْ and صِلْ", mine=True)
C("srf-156", command("The amr and nahy of فَتَحَ:", ("اِفْتَحْ", "اِفْتَحَا", "اِفْتَحُوا"), ("اِفْتَحِي", "اِفْتَحَا", "اِفْتَحْنَ"),
    ("لَا تَفْتَحْ", "لَا تَفْتَحَا", "لَا تَفْتَحُوا"), ("لَا تَفْتَحِي", "لَا تَفْتَحَا", "لَا تَفْتَحْنَ")), mine=True)
C("srf-168", "In family one, the ism al-fāʿil is on the pattern " + k(1, "فَاعِلٌ") + ", and the ism al-mafʿūl is on "
  + k(2, "مَفْعُولٌ") + ".", mine=True, sec="srf-167")

# ===================================================================== 11 nūn al-tawkīd
B("srf-200", "Why can't the light nūn of emphasis go on the duals and the feminine plurals?",
  "It is sākin, and it would come right after a sākin alif")
edit("srf-208", "now also asks what changed in each form", text="<div>With the heavy nūn of emphasis:</div>" + table(
    ["before", "after", "what changed"],
    [b("يَفْتَحُ"), k(1, b("يَفْتَحَنَّ")), k(6, "the last root letter's ḍammah becomes a fatḥah")],
    [b("يَفْتَحَانِ"), k(2, b("يَفْتَحَانِّ")), k(7, "the nūn of iʿrāb drops, but the alif stays")],
    [b("يَفْتَحُونَ"), k(3, b("يَفْتَحُنَّ")), k(8, "the nūn of iʿrāb and the wāw drop; the ḍammah stays")],
    [b("تَفْتَحِينَ"), k(4, b("تَفْتَحِنَّ")), k(9, "the nūn of iʿrāb and the yāʾ drop; the kasrah stays")],
    [b("يَفْتَحْنَ"), k(5, b("يَفْتَحْنَانِّ")), k(10, "its nūn stays, and an alif comes between the two nūns")]))
C("srf-208", "<div>The vowel before the heavy nūn of emphasis tells you the form:</div>" + ul(
    "a fatḥah: " + k(1, "one with no suffix, such as “he”"), "a ḍammah: " + k(2, "the masculine plural"), "a kasrah: " + k(3, "“you”, feminine singular")))
for f, a in (("تَكْتُبُ", "لَتَكْتُبَنَّ: “she will certainly write”, or “you (m/s) will certainly write”"),
             ("يَكْتُبْنَ", "لَيَكْتُبْنَانِّ: “they (f/p) will certainly write”"),
             ("تَكْتُبِينَ", "لَتَكْتُبِنَّ: “you (f/s) will certainly write”")):
    B("+", f"Make {f} emphatic with the heavy nūn, and translate it.", a, mine=True, sec="srf-207")

# ===================================================================== 12.0 mazīd overview
B("srf-210", "How many root letters can an Arabic verb have?", "Three, which is most verbs, or four, which is rare", mine=True)
NAMES = ["التَّفْعِيل", "المُفَاعَلَة", "الإِفْعَال", "التَّفَعُّل", "التَّفَاعُل", "الاِنْفِعَال", "الاِفْتِعَال", "الاِفْعِلَال", "الاِسْتِفْعَال"]
for i, n in enumerate(NAMES, 2):
    T("srf-213" if i == 2 else "+", f"بَاب {n}", f"bāb number {i}", sec="srf-213")
VERBS = [("عَلَّمَ", "يُعَلِّمُ", "a shaddah on the ʿayn"), ("شَاهَدَ", "يُشَاهِدُ", "an alif after the fāʾ"), ("أَكْرَمَ", "يُكْرِمُ", "a hamzah at the start"),
         ("تَعَلَّمَ", "يَتَعَلَّمُ", "a tāʾ, and a shaddah on the ʿayn"), ("تَبَادَلَ", "يَتَبَادَلُ", "a tāʾ, and an alif after the fāʾ"),
         ("اِنْكَسَرَ", "يَنْكَسِرُ", "hamzat al-waṣl and a nūn"), ("اِكْتَسَبَ", "يَكْتَسِبُ", "hamzat al-waṣl, and a tāʾ after the fāʾ"),
         ("اِحْمَرَّ", "يَحْمَرُّ", "hamzat al-waṣl, and a doubled lām"), ("اِسْتَخْدَمَ", "يَسْتَخْدِمُ", "hamzat al-waṣl, a sīn and a tāʾ")]
C("+", "<div>What each mazīd bāb adds to the root:</div>" + table(["", "“he” forms", "added"],
    *[[str(i), b(p) + "<br>" + b(q), k(i - 1, x)] for i, (p, q, x) in enumerate(VERBS, 2)]), big=True, sec="srf-213")

# ===================================================================== 16 mithāl
fr = lambda new, old: f"{b(new)}, from {b(old)}"
C("srf-361", "<div>What can happen to the wāw of a mithāl wāwī:</div>" + table(["change", "where", "example"],
    [k(1, "ḥadhf"), k(2, "the active muḍāriʿ, when the ʿayn has a kasrah"), fr("يَعِدُ", "يَوْعِدُ")],
    [k(1, "ḥadhf"), k(3, "the active muḍāriʿ of bāb fataḥa or samiʿa, with a throat letter as the ʿayn or lām"), fr("يَضَعُ", "يَوْضَعُ")],
    [k(1, "ḥadhf"), k(4, "some maṣdars, where a tāʾ marbūṭah replaces it"), fr("صِلَةٌ", "وَصْلٌ")],
    [k(5, "qalb, into a yāʾ"), "where it is sākin after a kasrah", fr("اِيجَلْ", "اِوْجَلْ")],
    [k(6, "idghām, into the tāʾ"), "in bāb al-iftiʿāl", fr("اِتَّسَعَ", "اِوْتَسَعَ")]), big=True, sec="srf-358")
B("srf-364", "The wāw of وَعَدَ, “he promised”, drops in يَعِدُ. Why does the majhūl, يُوعَدُ, keep it?", "Its ʿayn has a fatḥah there, not a kasrah")
B("+", "Which forms of a mithāl wāwī lose their wāw, and which table keeps it?",
  "The active muḍāriʿ and what is built from it, the amr and the nahy, lose it. The māḍī keeps it", sec="srf-364")
B("+", "Why is the amr of وَصَلَ, “he arrived”, just صِلْ?", "The amr is built from the muḍāriʿ, يَصِلُ, where the wāw has already dropped", sec="srf-364")
C("+", full("The muḍāriʿ of وَصَلَ, “he arrived”, after لَنْ:", ("لَنْ يَصِلَ", "لَنْ يَصِلَا", "لَنْ يَصِلُوا"), ("لَنْ تَصِلَ", "لَنْ تَصِلَا", "لَنْ يَصِلْنَ"),
    ("لَنْ تَصِلَ", "لَنْ تَصِلَا", "لَنْ تَصِلُوا"), ("لَنْ تَصِلِي", "لَنْ تَصِلَا", "لَنْ تَصِلْنَ"), ("لَنْ أَصِلَ", "لَنْ نَصِلَ")), mine=True, sec="srf-364")
C("+", command("The amr and nahy of وَهَبَ يَهَبُ, “to grant”:", ("هَبْ", "هَبَا", "هَبُوا"), ("هَبِي", "هَبَا", "هَبْنَ"),
    ("لَا تَهَبْ", "لَا تَهَبَا", "لَا تَهَبُوا"), ("لَا تَهَبِي", "لَا تَهَبَا", "لَا تَهَبْنَ")), mine=True, sec="srf-364")

# ===================================================================== 17 ajwaf
A = "srf-374"
C("srf-380", "<div>The tools that change an ajwaf, in the order you use them:</div>" + ol(
    k(1, "naql") + ": the weak letter gives its vowel to the letter before it; " + fr("يَقُولُ", "يَقْوُلُ"),
    k(2, "qalb") + ": the weak letter turns into the one that matches the vowel before it; " + fr("قَالَ", "قَوَلَ"),
    k(3, "ḥadhf") + ": two sākin letters meet, so the weak one drops; " + fr("لَمْ يَقُلْ", "يَقُولْ"),
    k(4, "the vowel fix") + ": after a drop in the māḍī, the first letter shows what is missing; " + fr("قُلْتُ", "قَلْتُ")), big=True, sec=A)
B("+", "What makes the weak letter of an ajwaf drop?", "A sukūn on the last root letter, which makes two sākin letters meet", sec=A)
C("+", "<div>Where the weak letter of an ajwaf drops:</div>" + ul(
    k(1, "the māḍī, from هُنَّ onward") + ": " + b("زُرْنَ"), k(2, "the two feminine plurals of the muḍāriʿ") + ": " + b("يَزُرْنَ"),
    k(3, "the no-suffix forms of the majzūm") + ": " + b("لَمْ يَزُرْ"), k(4, "the amr of أَنْتَ and أَنْتُنَّ") + ": " + b("زُرْ")), big=True, sec=A)
C("srf-381", "<div>When the weak letter drops from the māḍī, the first letter takes a new vowel:</div>" + table(["bāb", "vowel", "it shows", "example"],
    ["naṣara", k(1, "ḍammah"), k(4, "the missing wāw"), b("زُرْتُ") + ", I visited"],
    ["ḍaraba", k(2, "kasrah"), k(5, "the missing yāʾ"), b("قِسْتُ") + ", I measured"],
    ["samiʿa", k(3, "kasrah"), k(6, "the kasrah that was on the ʿayn"), b("نِمْتُ") + ", I slept"]), big=True, sec=A)
C("+", "How قَوَلْتُ becomes “I said”, step by step: by qalb " + k(1, "قَالْتُ") + ", then by ḥadhf " + k(2, "قَلْتُ") + ", then by the vowel fix " + k(3, "قُلْتُ") + ".", sec=A)
C("+", full("The māḍī of زَارَ, “he visited”:", ("زَارَ", "زَارَا", "زَارُوا"), ("زَارَتْ", "زَارَتَا", "زُرْنَ"), ("زُرْتَ", "زُرْتُمَا", "زُرْتُمْ"),
    ("زُرْتِ", "زُرْتُمَا", "زُرْتُنَّ"), ("زُرْتُ", "زُرْنَا")), mine=True, sec=A)
edit("srf-385", "now says how the kasrah gets there", back="The weak letter's kasrah moves to the fāʾ, and a wāw then becomes a yāʾ: قُوِلَ becomes قِيلَ, and بُيِعَ becomes بِيعَ")
edit("srf-396", "grown with the muḍāriʿ of samiʿa, the muḍāriʿ majhūl and the amr", text="<div>The ajwaf, form by form:</div>" + table(["", "from", "to", "by"],
    ["māḍī", b("قَوَلَ"), b("قَالَ"), k(1, "qalb")], ["māḍī, هُنَّ on", b("قَوَلْنَ"), b("قُلْنَ"), k(3, "qalb, then ḥadhf, then the vowel fix")],
    ["māḍī majhūl", b("قُوِلَ"), b("قِيلَ"), k(5, "naql, then qalb into a yāʾ")],
    ["muḍāriʿ, naṣara or ḍaraba", b("يَقْوُلُ"), b("يَقُولُ"), k(2, "naql")], ["muḍāriʿ, samiʿa", b("يَخْوَفُ"), b("يَخَافُ"), k(7, "naql, then qalb")],
    ["muḍāriʿ, feminine plural", b("يَقْوُلْنَ"), b("يَقُلْنَ"), k(4, "naql, then ḥadhf")], ["muḍāriʿ majhūl", b("يُقْوَلُ"), b("يُقَالُ"), k(7, "naql, then qalb")],
    ["amr", b("اُقْوُلْ"), b("قُلْ"), k(4, "naql, then ḥadhf")], ["ism al-fāʿil", b("قَاوِل"), b("قَائِل"), k(6, "qalb, into a hamzah")],
    ["ism al-mafʿūl", b("مَقْوُول"), b("مَقُول"), k(4, "naql, then ḥadhf")]))
C("srf-394", "The amr of زَارَ, “he visited”, step by step: اُزْوُرْ, by naql " + k(1, "اُزُورْ") + ", then without the hamzah it no longer needs "
  + k(2, "زُورْ") + ", then by ḥadhf " + k(3, "زُرْ") + ".", sec=A)
B("+", "The amr زُرْ, “visit”, has lost its wāw. Why does زُورُوا still have it?", "Its last root letter has a vowel, so two sākin letters don't meet", sec=A)
C("+", command("The amr and nahy of نَامَ, “he slept”:", ("نَمْ", "نَامَا", "نَامُوا"), ("نَامِي", "نَامَا", "نَمْنَ"),
    ("لَا تَنَمْ", "لَا تَنَامَا", "لَا تَنَامُوا"), ("لَا تَنَامِي", "لَا تَنَامَا", "لَا تَنَمْنَ")), mine=True, sec=A)
Z = ("17.1 · The ajwaf in the mazīd families", "sarf-ajwaf-mazid")
B("srf-390", "What happens to a weak ʿayn in families 2, 3, 5 and 6?", "Nothing: it acts like a strong letter, as in صَوَّرَ, “he formed”, and حَاوَلَ, “he tried”", sec=Z)
F = {4: ("أَجَابَ", "أَجَبْتُ", "يُجِيبُ", "أُجِيبَ", "يُجَابُ"), 7: ("اِنْقَادَ", "اِنْقَدْتُ", "يَنْقَادُ", "none", "none"),
     8: ("اِغْتَابَ", "اِغْتَبْتُ", "يَغْتَابُ", "اُغْتِيبَ", "يُغْتَابُ"), 10: ("اِسْتَفَادَ", "اِسْتَفَدْتُ", "يَسْتَفِيدُ", "اُسْتُفِيدَ", "يُسْتَفَادُ")}
C("+", "<div>The ajwaf in the mazīd families that change:</div>" + table([""] + [f"family {f}" for f in F],
    *[[label] + [(b(F[f][i]) if not i else k(n, F[f][i] if F[f][i] == "none" else b(F[f][i]))) for n, f in enumerate(F, 1)]
      for i, label in enumerate(("he did", "I did", "he does", "it was done", "it is done"))]), big=True, sec=Z)
B("+", "In an ajwaf, families 4 and 10 begin with naql, but families 7 and 8 go straight to qalb. Why?",
  "In 4 and 10 the letter before is sākin: أَجْوَبَ. In 7 and 8 it already has a fatḥah: اِغْتَيَبَ", mine=True, sec=Z)
C("+", full("The māḍī of أَجَابَ, “he answered”, family 4:", ("أَجَابَ", "أَجَابَا", "أَجَابُوا"), ("أَجَابَتْ", "أَجَابَتَا", "أَجَبْنَ"),
    ("أَجَبْتَ", "أَجَبْتُمَا", "أَجَبْتُمْ"), ("أَجَبْتِ", "أَجَبْتُمَا", "أَجَبْتُنَّ"), ("أَجَبْتُ", "أَجَبْنَا")), mine=True, sec=Z)
C("+", full("The muḍāriʿ of اِغْتَابَ, “he backbit”, family 8, after لَمْ:", ("لَمْ يَغْتَبْ", "لَمْ يَغْتَابَا", "لَمْ يَغْتَابُوا"), ("لَمْ تَغْتَبْ", "لَمْ تَغْتَابَا", "لَمْ يَغْتَبْنَ"),
    ("لَمْ تَغْتَبْ", "لَمْ تَغْتَابَا", "لَمْ تَغْتَابُوا"), ("لَمْ تَغْتَابِي", "لَمْ تَغْتَابَا", "لَمْ تَغْتَبْنَ"), ("لَمْ أَغْتَبْ", "لَمْ نَغْتَبْ")), mine=True, sec=Z)
B("+", "What changes in the maṣdar of an ajwaf in families 4 and 10?", "An alif drops, and a tāʾ marbūṭah replaces it: إِجَابَة, اِسْتِفَادَة", sec=Z)
B("+", "In families 7 and 8, an ajwaf's ism al-fāʿil and ism al-mafʿūl are both مُغْتَاب. What separates them?",
  "Only the original vowel: مُغْتَيِب for the doer, مُغْتَيَب for the one it is done to", sec=Z)
C("+", "<div>Ajwaf words that are two ṣiyagh at once:</div>" + ul(
    b("نَامُوا") + ": " + k(1, "“they slept”, or “sleep!” to a group"), b("نَامَا") + ": " + k(2, "“they two slept”, or “sleep!” to two"),
    b("قِسْنَ") + ": " + k(3, "“they (f) measured”, or “measure!” to women"), b("قُلْنَ") + ": " + k(4, "“they (f) said”, or “say!” to women")), big=True, sec=Z)

# ===================================================================== 18 practice
P = ("18 · Practice: taking verbs apart", "sarf-practice")
FAM = lambda r, f: f"{b(r)}, {f}"


def apart(word, root, sighah, original, changes):
    C("+", f"<div>Take apart {b(word)}:</div>" + ul("root and bāb: " + k(1, root), "ṣīghah: " + k(2, sighah), "original form: " + k(3, original),
      "changes: " + k(4, changes)), big=True, mine=True, sec=P)


C("srf-399", f"<div>Take apart {b('نَامُوا')}, which has two readings:</div>" + ul("root and bāb: " + k(1, FAM("ن و م", "samiʿa")),
    ("first reading: " + k(2, "māḍī maʿlūm, 3rd person masculine plural: “they slept”"), ["from " + k(3, f"{b('نَوِمُوا')}, by qalb")]),
    ("second reading: " + k(4, "amr, 2nd person masculine plural: “sleep!”"), ["from " + k(5, f"{b('اِنْوَمُوا')}, by naql, then qalb, and the hamzah goes")])),
  big=True, mine=True, sec=P)
apart("تُزَرْنَ", FAM("ز و ر", "naṣara"), "muḍāriʿ majhūl, 2nd person feminine plural: “you are visited”", f"{b('تُزْوَرْنَ')}, on {b('تُفْعَلْنَ')}",
      f"by naql {b('تُزَوْرْنَ')}, by qalb {b('تُزَارْنَ')}, by ḥadhf {b('تُزَرْنَ')}")
apart("قِسْ", FAM("ق ي س", "ḍaraba"), "amr, 2nd person masculine singular: “measure!”", f"{b('اِقْيِسْ')}, on {b('اِفْعِلْ')}",
      f"by naql {b('اِقِيسْ')}, without the hamzah {b('قِيسْ')}, by ḥadhf {b('قِسْ')}")
apart("تُحَاوِلُونَ", FAM("ح و ل", "family 3"), "muḍāriʿ maʿlūm, 2nd person masculine plural: “you try”", f"the same, on {b('تُفَاعِلُونَ')}",
      "none: in family 3 the weak letter acts like a strong one")
apart("أَجَبْتِ", FAM("ج و ب", "family 4"), "māḍī maʿlūm, 2nd person feminine singular: “you answered”", f"{b('أَجْوَبْتِ')}, on {b('أَفْعَلْتِ')}",
      f"by naql {b('أَجَوْبْتِ')}, by qalb {b('أَجَابْتِ')}, by ḥadhf {b('أَجَبْتِ')}")
apart("تُجَابُ", FAM("ج و ب", "family 4"), "muḍāriʿ majhūl, singular: “she is answered”, or “you (m) are answered”", f"{b('تُجْوَبُ')}, on {b('تُفْعَلُ')}",
      f"by naql {b('تُجَوْبُ')}, by qalb {b('تُجَابُ')}")
apart("زِيرَ", FAM("ز و ر", "naṣara"), "māḍī majhūl, 3rd person masculine singular: “he was visited”", f"{b('زُوِرَ')}, on {b('فُعِلَ')}",
      f"by naql {b('زِوْرَ')}, by qalb {b('زِيرَ')}")
apart("اُغْتِيبَ", FAM("غ ي ب", "family 8"), "māḍī majhūl, 3rd person masculine singular: “he was backbitten”", f"{b('اُغْتُيِبَ')}, on {b('اُفْتُعِلَ')}",
      "naql only: the kasrah moves to the tāʾ, and the yāʾ already matches it")
apart("يَسْتَجِبْنَ", FAM("ج و ب", "family 10"), "muḍāriʿ maʿlūm, 3rd person feminine plural: “they respond”", f"{b('يَسْتَجْوِبْنَ')}, on {b('يَسْتَفْعِلْنَ')}",
      f"by naql {b('يَسْتَجِوْبْنَ')}, by qalb {b('يَسْتَجِيبْنَ')}, by ḥadhf {b('يَسْتَجِبْنَ')}")
apart("أُجِبْنَ", FAM("ج و ب", "family 4"), "māḍī majhūl, 3rd person feminine plural: “they were answered”", f"{b('أُجْوِبْنَ')}, on {b('أُفْعِلْنَ')}",
      f"by naql {b('أُجِوْبْنَ')}, by qalb {b('أُجِيبْنَ')}, by ḥadhf {b('أُجِبْنَ')}")

# ===================================================================== retired: each is asked by a new card
RETIRE = {"srf-214": "the numbers, now both ways", "srf-359": "the table of changes to the wāw", "srf-377": "the list of tools",
          "srf-382": "the ajwaf, form by form (srf-396)", "srf-384": "the ajwaf, form by form (srf-396)", "srf-391": "where the weak letter drops", "srf-392": "the table of first-letter vowels",
          "srf-393": "where the weak letter drops", "srf-395": "the amr, step by step"}

n = max(int(i[4:]) for i in by)
cards = [c for c in D["cards"]]
last = None
for x in NEW:
    n += 1; x["card"]["id"] = f"srf-{n}"
    at = last if x["at"] == "+" else x["at"]
    cards.insert(next(i for i, c in enumerate(cards) if c["id"] == at) + 1, x["card"]); last = x["card"]["id"]
old = [c for c in D["cards"] if c["id"] in RETIRE]
D["cards"] = [c for c in cards if c["id"] not in RETIRE]
D["expected_count"] = len(D["cards"])
out = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
nc = lambda c: len(set(re.findall(r"\{\{c(\d+)::", c["text"]))) if c["type"] == "cloze" else 2 if c["type"] == "bidir" else 1
print(len(NEW), "new notes,", sum(nc(x["card"]) for x in NEW), "cards;", len(EDITS), "edited;", len(old), "retired;", len(D["cards"]), "in the deck")
if W:
    open("decks/sarf2.json", "w").write(out)
    L = json.load(open("ids.lock.json")); r = L["decks"]["sarf2"]
    r["ids"] = [i for i in r["ids"] if i not in RETIRE]
    for i in RETIRE: r.get("fp", {}).pop(i, None)
    json.dump(L, open("ids.lock.json", "w"), ensure_ascii=False, indent=1); sys.exit()
os.makedirs(f"{sys.argv[1]}/x", exist_ok=True)
open(f"{sys.argv[1]}/x/sarf2.json", "w").write(out)

show = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip().replace(" ,", ",").replace(" .", ".").replace(" :", ":").replace(" ?", "?").replace("[ ", "[").replace(" ]", "]")
def line(c, tag=""):
    if c["type"] == "basic": return [f"- **{c['id']}**{tag}: {show(c['front'])} → {show(c['back'])}"]
    if c["type"] == "bidir": return [f"- **{c['id']}**{tag} (both ways): {show(c['term'])} ↔ {show(c['meaning'])}"]
    if re.search("<table|<ul|<ol", c["text"]):
        t = c["text"].replace("<ol>", "<ul>").replace("</ol>", "</ul>")
        return ["", f"- **{c['id']}**{tag}:", ""] + to_md(t) + [""]
    return [f"- **{c['id']}**{tag}: " + re.sub(r"\{\{c\d+::(.*?)\}\}", r"[\1]", show(c["text"]))]


R = open("drafts/sarf_redo_2026-12-27_notes.md").read().rstrip("\n").replace("NNOTES", str(len(NEW))).replace("NCARDS", str(sum(nc(x["card"]) for x in NEW))).split("\n") if os.path.exists("drafts/sarf_redo_2026-12-27_notes.md") else []
R += ["", "# New cards", ""]; t0 = None
for x in NEW:
    if x["title"] != t0: t0 = x["title"]; R += ["", f"## {t0}", ""]
    R += line(x["card"], (" *(mine)*" if x["mine"] else "") + (" **[big picture]**" if x["big"] else ""))
R += ["", "# Corrected in place", ""]
for i, why in EDITS: R += line(by[i], f" ({why})")
R += ["", "# Retired", ""] + [l.rstrip() + f" — *now asked by: {RETIRE[c['id']]}*" if l.startswith("- **srf") else l for c in old for l in line(c)]
open("drafts/draft_2026-12-27_sarf.md", "w").write("\n".join(R) + "\n")
