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
`skill/references/card-design.md` §7. Courses not listed below have no big-picture cards yet: propose a first set
with that course's next batch.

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
| srf-331 | map (tree) | Verbs by their root letters: ṣaḥīḥ, mahmūz, muḍāʿaf and the five kinds of muʿtall | Sub-branches as taught, such as wāwī and yāʾī |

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
