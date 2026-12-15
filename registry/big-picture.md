# Big-picture cards

The user, 2026-11-27: "I love the 'big picture' cards. These should be things that are also continuously updated and
added to as I progress in the course."

So these are standing notes, not one-off cards. Each time a batch is carded:

1. **Extend the maps the batch touches.** The "grows with" column says what each one is waiting for. Edit the note in
   place, under the same id, and give each new deletion the next unused cloze number. Never renumber or remove an
   existing deletion: Anki keeps each card's history under its number.
2. **Add new big-picture cards** when the batch completes a new structure (a map), joins two sections (a link), or
   brings in a new kind of word worth placing on every map (a take-apart). Append them after the batch's own cards.
3. **List the changes in the draft** under "Big-picture updates", and **update this file** in the same commit.

The conventions and the HTML helpers are in `skill/scripts/maps.py`; the reasoning is in
`skill/references/card-design.md` §7. Every deck has big-picture cards (Ṣarf and Tasheel since the rebuild, the rest
since `drafts/bigpicture_2026-11-27.py`). A new course gets its first set with its first batch.

## Ṣarf (`sarf2`)

| id | kind | what it shows | grows with |
|---|---|---|---|
| srf-002 | map (list) | Everything that decides one exact verb form: root letters, bāb, tense, ṣīghah, voice, state | Stable; a new line only if the course adds another dimension of the verb |
| srf-074 | link | The two components the muḍāriʿ adds to the māḍī's two | Stable |
| srf-130 | map (table) | How the muḍāriʿ shows its state, for each group of endings | A new column if another group is taught, such as weak-ending verbs |
| srf-160 | map (table) | What each particle does to the muḍāriʿ: lam, lan, both kinds of lā, lām al-amr | A row for each further nāṣib or jāzim as it is taught |
| srf-161 | link | Which abwāb give an amr that begins with a ḍammah | Stable |
| srf-162 | take-apart | The phrase لَمْ يَكْتُبُوا (they did not write) | Stable |
| srf-219 | link (cloze) | What is built on the muḍāriʿ: the amr, the nahy, the mazīd's ism al-fāʿil and ism al-mafʿūl | A new item if the course builds anything else on it |
| srf-220 | link | The two derived nouns that every verb family has | Stable |
| srf-295 | take-apart | The phrase لَا تُكْرِمُوا (don't honour) | Stable |
| srf-318 | map (table) | The families of verbs: three or four root letters, with or without added letters | Any further abwāb taught, such as IX or more rubāʿī mazīd abwāb |
| srf-331 | map (tree) | Verbs by their root letters: ṣaḥīḥ, mahmūz, muḍāʿaf and the five kinds of muʿtall, with wāwī and yāʾī examples for the mithāl and the ajwaf (added 2026-11-27) | Wāwī and yāʾī examples for the nāqiṣ and lafīf as they are taught |
| srf-396 | map (table) | The ajwaf, form by form on قَالَ: which change (qalb, naql, ḥadhf) makes each form | Rows for the muḍāriʿ majhūl, the amr and the majzūm when class covers them |
| srf-397 | link | The ajwaf's ḥadhf has the same cause as nūn al-tawkīd's: iltiqāʾ al-sākinayn | Stable |

## Tasheel al-Naḥw (`nahw2`)

| id | kind | what it shows | grows with |
|---|---|---|---|
| nhw-097 | map (table) | The three kinds of kalimah: meaning, tense, signs | Stable |
| nhw-113 | map (table) | What kāna and inna do to a nominal sentence | A row for each further nāsikh as it is taught |
| nhw-165 | map (tree) | From a sound to a sentence: lafẓ down to the kinds of jumlah | The two remaining kinds of murakkab nāqiṣ (the notes promise "two more"), and any subdivision of the jumlah |
| nhw-203 | map (tree) | Every ism has a state: lafẓī (ẓāhir or muqaddar) or maḥallī | Stable |
| nhw-289 | map (list) | Which words are mabnī: every ḥarf, some verbs, and six kinds of ism | Further mabnī isms as they are taught |
| nhw-345 | map (table) | How a muʿrab ism's ending carries its state | The remaining categories in table 2.11 (p. 79), once the user sends it |
| nhw-346 | take-apart | The word القَاضِي in مَرَرْتُ بِالقَاضِي (I passed by the judge) | Stable |
| nhw-347 | take-apart | The word أَحْمَدَ in مَرَرْتُ بِأَحْمَدَ (I passed by Aḥmad) | Stable |
| nhw-351 | link | Of the kinds that are maʿrifah by nature, the ḍamīr, ishārah and mawṣūl are also mabnī; the ʿalam is muʿrab | Stable |
| nhw-353 | map (tree) | Kinds of feminine: ḥaqīqī, and ḥukmī (qiyāsī by a visible or hidden sign, or samāʿī) | A branch if more kinds or signs are taught |
| nhw-358 | link | Ṭalḥah is ghayr munṣarif: a name plus a tāʾ marbūṭah | Stable |
| nhw-359 | link | Mufrad's two senses: a single word, and singular in number | Stable |
| nhw-366 | map (table) | Plurals and isms like them: qillah, kathrah, jamʿ al-jamʿ, ism al-jamʿ, ism al-jins | A row for each further kind of plural taught |
| nhw-370 | link | A jamʿ al-jamʿ like aqāwīl has the shape of a muntahā al-jumūʿ, so it is ghayr munṣarif | Stable |

## Qudūrī (`quduri`)

| id | kind | what it shows | grows with |
|---|---|---|---|
| qud-433 | map (tree) | Fiqh's three categories, and the books of al-Qudūrī taught so far | A branch for each new book (kitāb) |
| qud-434 | map (tree) | Ṭahārah, and what removes each impurity: wuḍūʾ, footgear, ghusl, tayammum, ṭahūr water | New lines only if more purity rulings are taught |
| qud-435 | map (table) | The acts of prayer by level: shurūṭ, arkān, wājib, sunnah, and what missing each does (column added 2026-11-30) | Better examples as the description of prayer goes on |
| qud-504 | map (table) | Rising to a fifth rakʿah: skipped or sat the final sitting, before or after the fifth's sajdah | Stable |
| qud-487 | link (table) | Witr, Ḥanafī and Shāfiʿī: ruling, rakʿahs, qunūt | Stable |
| qud-436 | link | The taḥrīmah is in both the shurūṭ and the arkān lists | Stable |
| qud-437 | link | Kitāb al-ṭahārah serves the prayer's first condition | Stable |

## Arbaʿīn (`arbaeen_ahadith`, `arbaeen`)

| id | kind | what it shows | grows with |
|---|---|---|---|
| arbh-402 | map (table) | Ḥadīth 1–10 by narrator and subject | Complete |
| arbh-403 | map (table) | Ḥadīth 11 onward by narrator and subject (to 18) | A row for each new ḥadīth up to 20, then a new table for 21–30 |
| arbh-404 | map (list) | Ḥadīth Jibrīl's four questions, tied to Ḥadīth 3 | A line when a later ḥadīth details another part |
| arbh-405 | link | Ḥadīth 11 and Ḥadīth 6 both say to keep away from what is doubtful | Stable |
| arb-070 | map (table) | The history of ḥadīth, from the Companions' ṣaḥīfahs to al-Nawawī | Stable |

## Riyāḍ al-Ṣāliḥīn (`riyad`)

None: the user dropped Riyāḍ maps on 2026-11-30 (riyad-049 retired). See `skill/references/riyad.md` rule 6.

## Ḥafṣ (`hafs`)

| id | kind | what it shows | grows with |
|---|---|---|---|
| hafs-076 | map (list) | The four articulation areas and their parts | The letters of each area as they are taught |
| hafs-077 | map (table) | What produces a sākin letter, a voweled letter and a madd letter, and which has an approximate point | Stable |
| hafs-078 | map (table) | The three madd letters side by side: the vowel before, the tongue, the jaw and lips | Stable |

## World Religions II (`wrel`)

| id | kind | what it shows | grows with |
|---|---|---|---|
| wrel-357 | link | Every major East Asian tradition fails the "exclusivity" criterion | Stable |
| wrel-358 | map (table) | The traditions at a glance: founder and text | A row for each tradition the course adds |
| wrel-359 | map (table) | Mengzi, Gaozi, Xunzi and Zhu Xi on human nature | A row for any other thinker on the question |
| wrel-360 | map (list) | Buddhism: shared beliefs, the truths and the path, the branches | Schools as they are taught |

## Python (`pyth`)

| id | kind | what it shows | grows with |
|---|---|---|---|
| pyth-294 | map (list) | The five built-in collections compared | A line for any new collection type |
| pyth-295 | map (list) | Socket, then HTTP, then a web API | A layer for anything new in networking |
| pyth-296 | map (list) | Module, statement, expression, object | Stable |

## Vocabulary (`vocab`)

| id | kind | what it shows | grows with |
|---|---|---|---|
| voc-519 | link (table) | The user's own verbs sorted into Ṣarf's six abwāb (rows out of the usual order on purpose) | A row for ḥasiba yaḥsibu once a vocab verb from it appears |
| voc-520 | link (table) | The user's own verbs sorted into the mazīd abwāb (rows out of order on purpose) | Clearer examples as the lists grow |

