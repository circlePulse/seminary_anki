# Plan — full redo of the Ṣarf and Tasheel al-Naḥw decks (paused 2026-11-26)

Status: **paused by the user** until they finish their next group of notes. The IOK Arabic Todos show the class
recordings of 11/03, 11/05, 11/10, 11/12, 11/17 and 11/19 not yet watched, and the Notion notes stop at the 11/10
naḥw clarification. **On resuming:** re-fetch the IOK Arabic page (`3cd737ec4b8a80e8b1f0e33ad63d1837`), fold any new
material into the outlines below, then draft.

## What the user asked for, in their words

- "I want to do a full review. I'm getting confused by a lot of the new concepts. Can you start with Sarf. I'm fine
  that the review is reset." Then: "just go ahead and do Sarf and Tasheel."
- "One of the problems with the previous deck is it felt that cards were not in the context of the whole subject."

## Design (the fix for "no context")

1. **A location line on every card.** Put a breadcrumb in each card's `science` field, such as "Ṣarf › 6 · Iʿrāb of
   the muḍāriʿ". The generator already renders `science` above the front of a basic card, both sides of a two-way
   card and the text of a cloze, so this needs no generator change. It also meets the shared-terms rule, because it
   always names the science. Name the section, never the answer, and check fronts against their breadcrumb by
   hand: the giveaway lint strips the label, so it won't catch a leak.
2. **Learning order.** Fresh ids are numbered in outline order, so Anki introduces new cards map first, then
   definitions, then rules, then drills, section by section.
3. **Map cards opening each section:** what the section is, what its parts are, and how it connects to the last.
4. **Study guide in the draft:** a short plain-English overview of each section, so the user can read the subject
   end to end.
5. **Every rule in HANDOFF applies:**
   - One fact per card.
   - No binary fronts.
   - No two-option clozes that give the answer away.
   - Hints are not synonyms of the answer.
   - Clozes carry no extra.
   - Every term, definition and translation is tested by its own card or a cloze deletion.
   - Order clozes for sequences the notes give in order.
   - Leech fixes: short single-idea deletions, splits, "any three of", "whose definition is this?".
   - Arabic layout: `<bdi>`, `div.arabic`, RTL tables.
   - The user's own layout for anything visual.
6. **No duplicates.** The old decks test many facts two or three times: a two-way card, a basic card and a cloze
   for the same term (for example sarf-004–007, 010–013, 015–017, 019–021, 077/078, 103/104, 105–107; nahw-016–022,
   023/024, 058–060, 070–073, 076–078). In the redo, each fact is tested once.

## The user's standing requests in Notion (carry all of them)

- **Ṣarf, wazn and ṣīghah:** "The wazn is the pattern, the SeeGhah is the actual entry on the table."
- **Ṣarf, mazīd abwāb:** "for each baab, make tests for all the derived patterns mentioned, passive and active.
  Make sure to mention the masdar name of the baab. Make the cards reversible, with only one question asked per
  card … AND make Cloze cards (ensuring correct text direction) for the Sarf Sagheer based on the image I gave."
  - The old two-way pattern cards do this: bāb plus form on one side, the pattern on the other. They are sarf-228–244,
    254–261, 263–270, 272–279, 281–286, 288–295, 297–304, 306–313 and 315–322.
  - So do the ṣarf ṣaghīr table clozes: sarf-245, 246, 262, 271, 280, 287, 296, 305, 314 and 323.
  - Port both sets nearly verbatim.
- **Ṣarf, ism al-ālah and ism al-ẓarf:** "memorize singular, dual, plural charts for each". The ālah chart is sarf-247;
  check whether a ẓarf chart exists.
- **Ṣarf, nūn al-tawkīd:** "Memorize chart" (sarf-219).
- **Naḥw, kāna and her sisters:** "DO NEED TO MEMORIZE THESE, FIND A WAY TO DO IT THAT'S NOT OVERWHELMING OR A LEECH".
  The old answer was two-way cards plus a group cloze for the four "always" verbs (nahw-195–206).
- **Naḥw, ḥurūf al-jarr:** "DON'T NEED TO MEMORIZE ALL, JUST HAVE BIDIR CARDS FOR MEANING" (nahw-147–159).
- **Naḥw, inna and her sisters:** "DO NEED TO MEMORIZE THE ENTIRE LIST" (nahw-168 cloze, nahw-169–174 meanings).
- **Naḥw, pronoun chart:** "ADD TESTS TO THE ANKI CARDS FOR THIS CHART" (nahw-177–188).
- **Naḥw, relative pronouns:** "memorize the chart for 'asmaa' a'lmawsoolah" (nahw-235).
- **Naḥw, demonstratives:** "add qareeb and ba'eed, both male and female; point out which ones have implied vs
  explicit alif" (nahw-239–242).

## Outlines (to be updated with the new notes)

### Ṣarf

0. The map: what ṣarf is (it gives the words; naḥw says what to do with them). Its two halves are the verb and the
   derived noun.
1. Foundations of the verb:
   - Its two components: the fiʿl and the ḍamīr.
   - Person, gender and number terms.
   - Attached and separate pronouns; mustatir and bāriz.
   - Ṣīghah and ṣiyagh; the 14 ṣiyagh and their names (sarf-033–046 as two-way cards).
   - Wazn on fāʾ-ʿayn-lām, and wazn versus ṣīghah.
   - The root-letter names: fāʾ, ʿayn and lām al-kalimah.
2. The māḍī: the chart (sarf-051–064), the four look-alike tāʾ forms, and the silent alif after a wāw.
3. The muḍāriʿ:
   - Ḥāl and istiqbāl; habitual and continuous.
   - The four components of a ṣīghah.
   - The chart (sarf-081–094).
   - The five forms with no suffix; nūn al-niswah; nūn al-iʿrāb.
4. The six abwāb of the thulāthī mujarrad: their order and vowel patterns (sarf-109–120).
5. Voice: maʿlūm and majhūl; the past and present passive rules; the notes on Forms II–VI.
6. Iʿrāb of the muḍāriʿ:
   - Muʿrab versus mabnī among verbs.
   - Its three states and what triggers each.
   - The three categories of ṣiyagh.
   - Drills (sarf-145–160).
7. Negation: muthbat and manfī; mā, lam, lā and lan (time, and ʿāmil or not).
8. Command and prohibition: the amr (3 steps, plus the hamzat al-waṣl vowel); lām al-amr; the nahy; lā nāhiyah
   versus lā nāfiyah.
9. Derived nouns:
   - Ism al-fāʿil and ism al-mafʿūl.
   - Al-ṣifah al-mushabbahah.
   - Ism al-mubālaghah.
   - Ism al-tafḍīl.
   - Ism al-ẓarf.
   - Ism al-ālah, with its charts.
10. Nūn al-tawkīd: thaqīlah and khafīfah, iltiqāʾ al-sākinayn, the rules, the chart, and lām al-tawkīd.
11. Thulāthī mazīd fīh:
    - Review terms.
    - Naming by maṣdar, and Roman numerals.
    - Majhūl, amr, and the ism fāʿil and mafʿūl built with mīm.
    - Each bāb (II, III, IV, V, VI, VII, VIII, X), with its two-way pattern cards and ṣarf ṣaghīr table.
    - The two tāʾ rules of V and VI; no majhūl in VII.
12. Rubāʿī: its two kinds, bāb al-faʿlalah and bāb al-tafaʿlul, with patterns and tables.
13. Irregular verbs:
    - The three letter groups.
    - Ṣaḥīḥ versus sālim.
    - Mahmūz, muḍāʿaf, and the kinds of muʿtall.
    - Mahmūz: its division, takhfīf/tashīl, ḥadhf, and the four amr verbs.

### Tasheel al-Naḥw

0. The map: the three sciences, the definition of naḥw, its subject matter and objectives, and why the science
   matters for shared terms.
1. Chapter 1 §1.2, the kalimah:
   - Lafẓ (mawḍūʿ or muhmal); mufrad and murakkab.
   - Ism: definitions, rules, definiteness, its 12 signs, and its three types.
   - Fiʿl: definitions, its 9 signs, and its types.
   - Kāna and her sisters.
   - Ḥarf: definition, ʿāmil and ghayr ʿāmil, the ḥurūf al-jarr, and inna and her sisters.
2. The murakkab:
   - Nāqiṣ: tawṣīfī, iḍāfī and ishārī.
   - Tāmm: the jumlah khabariyyah (ismiyyah or fiʿliyyah; musnad and musnad ilayhi) and the 10 inshāʾiyyah types.
   - The side note on the ḥurūf qamariyyah.
3. §1.6, the pronoun chart.
4. Chapter 2, muʿrab and mabnī:
   - Anwāʿ al-bināʾ and anwāʿ al-iʿrāb.
   - The ʿalāmāt and the four states.
   - Lafẓī (ẓāhir or muqaddar) versus maḥallī.
   - Ḥarf and fiʿl; the two resemblances; nūn al-wiqāyah.
5. The mabnī isms:
   - Ḍamāʾir (shaʾn and qiṣṣah; faṣl).
   - Mawṣūl, with its chart, ṣilah, ʿāʾid, man and mā, ayy and ayyah, and al- before a participle.
   - Ishārah, with its charts, the alif spellings, dhā, hā al-tanbīh and kāf al-khiṭāb.
   - Asmāʾ al-afʿāl and asmāʾ al-aṣwāt.
   - Ẓurūf.
   - Kināyāt.
6. The muʿrab ism:
   - Munṣarif and ghayr munṣarif.
   - The strong causes and the weak causes (meaning and form).
   - The kasrah returning; the tanwīn test.
   - Practice (nahw-318–327).

## Corrections already known (keep them on the new cards and say so in the draft)

- **Al-afʿāl al-khamsah:** the notes give the name to the five forms with no suffix. In the grammar books it names the
  five forms ending in nūn al-iʿrāb (yafʿalāni, tafʿalāni, yafʿalūna, tafʿalūna, tafʿalīna). Card the standard usage
  and flag it (old sarf-096).
- **Lam and lan:** they put the verb in jazm and naṣb respectively; the notes say only that both are ʿāmil (old sarf-169).
- **Earlier Notion corrections are already in the notes:** 2026-11-06 (IOK Arabic list), 2026-11-09 (takhfīf follows
  the vowel before the hamzah) and 2026-11-10 (the naḥw clarification).

## Retiring the old decks (the mechanics)

- Ids are append-only, and `check_ids.py` fails if a locked id vanishes. So:
  - Move `decks/sarf.json` and `decks/nahw.json` to `decks/retired/`, keeping their names in the lock.
  - Teach `check_ids.py` to load `decks/retired/*.json` as reserved: present for the lock and the duplicate check,
    but outside builds, `build.sh`, the gloss index and the direction check.
- New deck files get new names (for example `sarf2.json` and `nahw2.json`, with `topic` still "sarf" and
  "tasheel"). New id prefixes `srf-` and `nhw-`, so no old id is ever reused. Update `registry/courses.json`, the
  HANDOFF counts table and `registry/notion.md`.
- **The pending audit** (`drafts/audit_2026-11-17.py`) touches sarf and nahw cards: the cleared extras, the sarf-219
  label, and new cards from sarf-204, nahw-224/225/235/239. Drop those parts once the old decks are retired, since
  the redo absorbs them.
- **In Anki:** only old Ṣarf and Naḥw notes carry the course tag `ARB-201`. Give the new cards a new session tag
  (for example `redo-dec`), and have the user delete `tag:ARB-201 -tag:redo-dec` in the Browser. That works whether
  they delete before or after importing.
