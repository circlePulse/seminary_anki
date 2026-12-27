# Handoff

Read this first, then `skill/SKILL.md` in full, then `registry/courses.json`.

## GitHub is the source of truth

This project runs in a **Claude Code cloud session**. The workspace you are in is
**ephemeral** — it is discarded when the session ends, and only files explicitly
delivered to the user survive it.

So the remote at `github.com/circlePulse/seminary_anki` is the source of truth, and
this is the whole discipline:

> **Pull at the start of every session. Push at the end of every session.**
> Work that is not pushed is lost when the session ends, silently.

That is not a best practice here, it is the only persistence there is. If a push
fails — auth, conflict, anything — **say so loudly and do not end the session
quietly.** The user needs to know the work did not survive. This project has already
lost five weeks once to an unpushed workspace; the difference now is that you have
git and credentials and can actually close the loop.

The three files that matter most — `ids.lock.json`, `delivered.json`, `decks/*.json`
— are plain text and are committed. Everything in `build/` is regenerable and stays
gitignored.

## Seeding the remote: done

Done on 2026-09-30. The zip's history is on `main`. **Never force-push again.** Every
session starts with `git pull` and ends with a normal push.

## What this is

Turning class notes into Anki decks. Two institutions — IOK Seminary (Arabic,
ḥadīth, fiqh) and UCI (Python, religious studies). Notes live in Notion;
`registry/courses.json` maps each course to its deck file, id prefix, Notion
location, and which domain packs to read. `registry/notion.md` maps the Notion pages
themselves: page ids, how each page is laid out, and what is still uncarded.

Current state: **3,577 notes across 10 decks.**

| deck | notes | course |
|---|---|---|
| vocab | 578 | VOCAB |
| quduri | 551 | HDT-201 |
| arbaeen_ahadith | 520 | HDT-201 |
| sarf2 | 456 | ARB-201 |
| wrel | 360 | RELSTD-5B |
| nahw2 | 443 | ARB-201 |
| pyth | 296 | ICS-H32 |
| hafs | 100 | QRN-HAFS |
| arbaeen | 74 | HDT-201 |
| riyad | 199 | HDT-202 |

The four ammā baʿdu notes (arb2-001–004) were a deck of their own, `arbaeen2`, until 2026-11-27, when the user
asked why; they now sit in `arbaeen` with their ids, session tag and source unchanged, so nothing changed in Anki.

Retired, not counted: `sarf` (346) and `nahw` (327), replaced by `sarf2` and `nahw2` on 2026-11-27. Their files are in
`decks/retired/`. `check_ids.py` still locks their ids, so none is ever reused, but nothing builds, indexes or
direction-checks them. Older entries below that cite sarf-NNN or nahw-NNN mean those retired cards;
`drafts/redo/id_map.json` gives the new id of each card that was carried over.

## The session loop

1. The user says something terse — "now python", "check sarf notes", "Arbaeen
   Hadith 3". That means: fetch that Notion page, work out what is new since the last
   pass, and card it.
2. Read the domain packs for that course before drafting.
3. Edit `decks/X.json`. Ids are append-only — see below. **Then update the big-picture cards** the batch touches,
   and add any it completes (`registry/big-picture.md`; the user wants them kept current as the course goes on).
4. `python3 skill/scripts/generate_deck.py decks/X.json --delta`
5. **Deliver the delta `.apkg`, and only that.** In a cloud session anything left in
   `build/` is discarded, so it must be handed over explicitly or it does not exist.
   One file per changed deck, with its counts. See the delivery rules below.
6. `./build.sh` to regenerate the registry.
7. **Commit and push.** Confirm the push succeeded before ending the session.

## Three files you cannot afford to lose

- **`ids.lock.json`** — every card id ever assigned, with a content fingerprint. A
  note's Anki GUID derives from `(course, id)`. Change an id and the note stops being
  an update and becomes a **duplicate**, orphaning that note's review history with no
  way to recover it. Ids are append-only; a deleted card burns its id forever.
  `check_ids.py` fails the build when a large fraction of a deck's ids start pointing
  at different cards, which is the signature of a positional renumber.
- **`delivered.json`** — the content hash of every note as last handed over. This is
  what makes delta delivery possible.
- **`decks/*.json`** — the source. Never rebuild a deck from Notion, from an `.apkg`,
  or from the conversation.

These are the only things here that cannot be regenerated, and in a cloud session
they exist only in the commit you push. An unpushed change to `ids.lock.json` is the
worst possible thing to lose: the next session would reassign ids, and every note
would import as a duplicate with its review history orphaned.

## What to hand the user: delta packages, nothing else

`--delta` builds a package containing only notes that are **new or whose content
changed** since `delivered.json`. Unchanged notes are left out of the file entirely,
so Anki cannot touch them.

The rules, all of which came from getting it wrong:

- **One `.apkg` per deck that actually changed. Nothing else.** Not the deck JSON,
  not `ids.lock.json`, not `delivered.json`, not the repo zip. Those belong in the
  commit, not in the user's downloads.
- **A deck reporting `0 new, 0 changed` is not delivered and not mentioned.** Say
  nothing about decks that did not move.
- **Never hand over a full deck for a routine update.** `--full` exists for a fresh
  collection or a recovery, and nothing else. A full deck rewrites every note on
  import: one such import reported 138 notes updated when 8 had actually changed, and
  the user was right to object.
- **State the counts with each file** — how many new, how many changed — so the
  number Anki reports on import is never a surprise.
- **A package that was built but never imported** is recovered with
  `generate_deck.py decks/X.json --delta --resend id1,id2,…`. That puts the named cards
  back into a delta even though `delivered.json` records them as delivered.
- **If an earlier delta for the same deck has not been imported yet, say so.**
  Deltas are cumulative only against `delivered.json`, not against each other: a
  package built today does not contain what yesterday's package held.

A session that produces five decks' worth of work hands over five files. A session
that changes one deck hands over one. The user has pushed back on volume more than
once, and both times was objecting to files that had no reason to exist.

## Hard rules, each from a real failure

0. **Never split one list across several notes** (the user, 2026-12-16). A list such as the fourteen sunnah muʾakkadah of wuḍūʾ is one note with one deletion per item (c1, c2, c3…), so each card asks one item with the rest of the list visible. Splitting it into notes by range (1–5, 6–9, 10–14) made the user recall a correct item only to find it was on another note's card: "I end up thinking of something correct, but it's in another card arbitrarily." Don't hide a whole list on one card either ("I don't want to memorize all 10 at once"), and don't card only some of a list's items.
1. **Every card must be self-contained.** "Why is *this* ḥadīth half of knowledge?"
   fits every ḥadīth in the deck. 18 cards shipped with this defect before it was
   caught. Now linted at build time.
2. **The back must contain information the front doesn't.** "Which ḥadīth commands
   holding to the Sunnah?" → "Hold on firmly to my Sunnah…" is a paraphrase wearing a
   question mark. Feels easy, gets graded Good, teaches nothing. Now linted.
3. **No binary-choice fronts.** "Explicitly or implicitly typed?" is a coin flip and
   makes self-grading meaningless.
4. **An Arabic phrase cut into several clozes goes in its own `<div class="arabic">`, after the English label.**
   On one left-to-right line, each deletion becomes its own run and the pieces read backwards: the user hit it on
   qud-014, the definition of fiqh (2026-11-27). Five cards were fixed (qud-014, nhw-018, nhw-136, nhw-169, voc-192),
   and the build now flags the pattern (`REVERSED — …`). A list of separate words joined by Latin punctuation is fine.
5. **Isolate inline Arabic in `<bdi>`; put all-Arabic lines in `<div class="arabic">`.** Bare Arabic in an English sentence makes the
   neutral characters around it — punctuation, parentheses, cloze delimiters — resolve
   RTL and render on the wrong side. See `skill/references/arabic.md`. Do not force
   `direction: rtl` on `<bdi>`; it defaults to `dir=auto` and that is the point. The templates
   wrap every side in `<div dir="ltr">`, because some Anki clients auto-detect the card's direction
   from its first letter. On 2026-10-13 that flipped 450 notes that open with Arabic. Never remove
   the wrapper. A template change reaches the user only in a package holding one note of each
   notetype (`--resend`; see `skill/references/notetypes.md`).
6. **Flag, don't guess.** The user's notes contain transcription slips — *prompt
   injection* for code injection, *kebob_case* for snake_case, a verb form that does
   not exist. Correct mechanical slips and say so; never silently resolve a
   substantive ambiguity.
7. **Every card is active.** The user said so on 2026-10-06. Draft nothing as Tier 2,
   and never tell them to suspend anything. The 22 older `tier2` notes keep the tag as a
   label only.
8. **Filenames carry a timestamp to the minute.** Two deliveries for the same deck on
   the same day once overwrote each other before the user had imported the first.
9. **In chat replies and draft prose, open every paragraph and list item with an English word.** The Claude
   app sets a block's direction from its first strong letter, and a whole list from its first item's. On
   2026-10-14 a reply whose bullets opened with Arabic rendered right to left throughout ("it's all
   backwards"). Inside a line, keep Arabic words apart with English, such as a gloss in parentheses:
   `مُرُوءَة (decorum) or سُمْعَة (reputation)`. Never join them with only a comma or an arrow, because
   Arabic–punctuation–Arabic becomes one right-to-left run and reverses the order. Write "your مروؤ is now
   مُرُوءَة", not "مروؤ → مُرُوءَة".

## Pending

- **Riyāḍ has its own card rules (the user, 2026-11-30):** "the general idea is not memorization of specific wording
  or narrations. The idea is to remember the lessons and benefits, and the general idea of the different narrations."
  So: one gist card per ḥadīth, no narrators, numbers or wording (except ḥadīth on the memorization Todos), a card per
  lesson, reverse cards only for each ḥadīth's main lesson, and a map per chapter. The full list is in
  `skill/references/riyad.md`, which `registry/courses.json` lists as a pack for HDT-202.
- **Big-picture cards are standing notes, kept current (the user, 2026-11-27):** "I love the 'big picture' cards.
  These should be things that are also continuously updated and added to as I progress in the course." With every
  batch, extend the maps it touches (edit in place; new deletions take the next unused cloze number, existing ones
  never change) and add maps, links or take-apart cards for what it completes. The list of cards and what each is
  waiting for is `registry/big-picture.md`; the conventions and HTML helpers are in `skill/scripts/maps.py`. Every deck
  has them since 2026-11-27 (23 more, from `drafts/bigpicture_2026-11-27.py`); a new course gets its first set with
  its first batch.
- **Tasheel chapter 2 was redone on 2026-12-25** from the user's restructured notes: nhw-376–612, plus 17 older cards
  the new set doesn't cover (the user: old cards whose content is no longer in the notes stay). The other 174 old
  chapter 2 cards were retired from the deck and the lock, and sent in a package that tags them `delete-me`. Chapter 1:
  six cards corrected, nhw-613–614 added. Table 2.11 is no longer missing (nhw-560). Script and record:
  `drafts/nahw_ch2_2026-12-25.py`, `drafts/draft_2026-12-25_nahw_ch2.md`.
- **Seven cards came from the user's chapter 2 quiz on 2026-12-25** (nhw-615–621, tag `nahw-quiz`): bāriz splitting into
  munfaṣil and muttaṣil, the full alif of dhānika, and naming the hidden or visible vowel on a maqṣūr and a manqūṣ. All 74
  questions were checked against the notes and cards; the first was the only concept missing from both, and it and the
  kasrah on qāḍin were added to Notion. Script: `drafts/nahw_quiz_2026-12-25.py`.
- **Ṣarf was matched to the user's restructured notes and two tests on 2026-12-27** (the Fall 2026 final and the oral test):
  srf-400–460 added, eight cards corrected or extended in place, nine retired (sent in a `delete-me` package). Sections
  whose notes didn't change kept their cards. The practice words (srf-449–458) follow the final's format but avoid its own
  words, so the user can still test themselves with it. Eleven edits were made to the Ṣarf notes in Notion.
  The user's class says biʿna, not buʿna, in the māḍī majhūl of an ajwaf yāʾī from hunna on: the same as the active
  (srf-459–460, `drafts/sarf_bina_2026-12-27.py`). The same forms of a wāwī verb (qulna or qilna) are not settled, so
  no card gives them. The user's own answers to the final then gave five more (srf-461–465, tag `sarf-final`): telling the
  voice apart, the real root letter, and why there are always three. Their two main habits to fix: not starting from the
  original form, and misreading the voice. Script and record: `drafts/sarf_redo_2026-12-27.py`, `drafts/draft_2026-12-27_sarf.md`.
- **`--dry-run` skips the card checks** (REVIEW, BIDI, REVERSED). Before calling a draft clean, build it for real into a
  scratch folder. Batches from 2026-12-02 to 12-15 were only dry-run; their flags were read on 2026-12-25, and two
  vague fronts fixed (riyad-113, riyad-156).
- **Ṣarf and Tasheel were rebuilt on 2026-11-27, and the user approved and was sent both packages.** `sarf2`
  (srf-, 371 notes) and `nahw2` (nhw-, 347) replace `sarf` and `nahw`. The user asked for it because "cards were not
  in the context of the whole subject". So:
  - Every card carries a location line in `science`, such as "Ṣarf › 7 · The muḍāriʿ's three states".
  - Ids follow the outline, so new cards arrive in learning order.
  - Each fact is tested once.
  - 19 big-picture cards (the user: "some more cards with an overview to see how all the pieces fit together"):
    maps (a tree or table with one piece hidden per card), links between sections, and take-apart cards that place
    one word on every map. They read "Big picture" and carry `sarf-overview` or `nahw-overview`. Each sits right
    after the sections it ties together, never earlier, since a map is unanswerable before its pieces.
  - In Anki the user deletes `tag:ARB-201 -tag:redo-nov27`: every old Ṣarf and Naḥw note, and nothing else. Not yet
    confirmed done.
  - **Add to these decks by editing `decks/sarf2.json` and `decks/nahw2.json`, appending new ids (srf-372, nhw-348,
    …).** `drafts/redo/build.py` assigns ids by position, so it must never write again; it refuses once the decks
    exist.
  - Carded since (2026-11-27, evening): the mithāl yāʾī and the ajwaf, srf-372–397, from the 11/10 recording
    (`drafts/draft_2026-11-27_ajwaf.md`). The user said they were confused by the section; the draft opens with a
    one-page explanation (`drafts/ajwaf_guide.md`). Five cards fill gaps in the notes and are marked as Claude's.
  - Carded 2026-11-28: Tasheel's review of the ism (nhw-348–375: definiteness, gender, number, with maps and links)
    and srf-398 (ḥadhf is always applied last), from `drafts/draft_2026-11-28_review.md`. The user read the notes'
    "the plural mirrors the gender of the singular" as being about the sound plural, and it is carded that way.
  - Open: the book's ajwaf/mithāl tables aren't in Notion ("See tables"). The notes' ḥadhf
    line for the muḍāriʿ is cut off. The 11/12 recording is still unwatched. Four corrections are flagged in the draft
    (`drafts/draft_2026-11-27_redo.md`): al-afʿāl al-khamsah, the iftiʿāl middle step, the six nouns, and which words
    take a wazn.

- **Ḥafṣ nabr, 2026-12-25** (hafs-079–100), from the user's photographed chart. The user settled two points the chart
  leaves open: the nabr in the dual verses is on the lām of al- (lām al-maʿrifah), not on the letter before the
  dropped alif, and on the shīn in al-shajarah (7:22), where that lām merges; and final qalqalah
  letters take none because they have qalqalah kubrā (hafs-098 to 100). The ṣifāt of hamza and ha
  are on the Notion page but not carded.
- **Ḥafṣ ijāzah (QRN-HAFS, deck `hafs`), new 2026-11-17.** The whole Notion page is carded
  (75 notes, to the al-jawf section). The user rejected the anatomical drawings (side view of
  the head, tongue from above) as "horrendous": **the only diagram is the teeth**, equal squares
  along the arch of the upper jaw (`drafts/tajwid_diagrams.py`). The main articulation areas
  follow Ayman Suwayd's four-area grouping (jawf, ḥalq, fam, khayshūm): don't add Ibn
  al-Jazarī's five. Ikhtilās and ishmām are carded as mistakes with their exceptions noted
  (taʾmannā, 12:11; ishmām when stopping on a ḍammah). Open: the hard palate is vowelled
  al-ṣulb; the notes' "salbu" may mean the teacher says al-ṣalb, so match it if the user says so.

- **162 fields still need `<bdi>` wrapping** — cards written before rule 4 was recorded.
  `skill/scripts/wrap_arabic.py decks/X.json` does it (report only; add `--write`), and
  refuses to write unless stripping the tags back out leaves the text byte-identical.
  **Sarf is done** (139 fields, 2026-10-02, after the user hit a scrambled sarf-080); the old sarf and nahw were
  retired on 2026-11-27, and their rebuilds are fully wrapped. Still to do, as of 2026-11-27: quduri 105, arbaeen 40, arbaeen_ahadith 10,
  riyad 4, vocab 3 (the 2026-11-27 audit wrapped the clozes it re-sent). These are lower than first counted because a field whose only Arabic
  is ﷺ no longer counts. Each deck shows a large delta afterwards, which is correct.
  Offered to the user; do these only on their go-ahead.
  **Mixed lines only.** A line that is entirely Arabic (a paradigm, a singular/plural
  pair, an Arabic definition with blanks) goes in one `<div class="arabic">`, never
  per-run `<bdi>`. Per-run isolates in the LTR card put the مَاضِي on the left; 101
  cards were fixed for exactly this on 2026-10-01. The build now warns (`RTL — …`).
- **Notetypes are still named `Seminary Basic` / `Bidirectional` / `Cloze`** and now
  hold Python and religious-studies cards. Renaming is one line under the pinned ids.
- **`qud-051`–`qud-104`** carry session tag `sep09`, which is wrong; the real class
  date was never recorded.
- **The 2026-09-30 batch carries placeholder session tags.** The Ḥadīth 2 body
  (arbh-111–158) and the repentance cards (riyad-005–010) are tagged `sep30`, but their
  class dates are unknown. The user said this can be fixed later.
- **Ḥadīth 3's cards (arbh-052–110) show Ḥadīth 1's source line.** The deck-level
  `source` was never updated when Ḥadīth 3 was added. Fixing it re-sends all 59 as
  changed, so it waits for the user's go-ahead.
- **Carded to 2026-12-15 (all seminary pages; UCI decks not updated).** Arbaʿīn to Ḥadīth 18, Qudūrī to the
  nawāfil and doubt over rakʿahs, Riyāḍ to Ḥadīth 157 of "Adhering to the Sunnah" (158 is still empty). Ḥafṣ: no
  changes since 2026-11-17. The p. 126 photo in Riyāḍ was replaced in Notion by Claude, at the user's request, with
  notes on the chapter's verses. Record: `drafts/draft_2026-12-15.md`.
- **Gloss collision: "to write"** — صَنَّفَ (voc-007) and كَتَبَ (voc-186). Suggested
  fix: voc-007 becomes "to author, to compose (a book)". Awaiting the user.
- **The vocabulary lists now follow the Riyāḍ class through the book.** The user confirmed on 2026-10-14
  that the 10-06 list (voc-193–230) is Bāb al-Ṣabr, tagged `riyad-sabr`. The 10-13 and 10-14 lists
  (voc-231–323) are Bāb al-Ṣidq, tagged `riyad-sidq`. The 10-21 lists are Bāb al-Murāqabah (`riyad-muraqabah`) and
  Bāb al-Taqwā (`riyad-taqwa`). The 10-27 list is Bāb al-Yaqīn wa-l-Tawakkul (`riyad-tawakkul`, voc-447–463). Words from the Qaṣaṣ class are tagged `qasas` (voc-396–406); the user now heads
  them separately. The older `riyad-qasas` tag (voc-064–133) mixes the two classes. Tag the next list by its
  chapter, and ask if it isn't obvious from the words.
- **Calculus II and Tazkiyah are on hold.** The user said "don't do calculus or tazkiya yet" on 2026-10-14.
  Calculus II now has a *Review* section of formulas, and Tazkiyah has never been carded. Neither has a deck.
  Don't card or draft either until the user asks.
- **Ḥadīth 5 (arbh-223–246) has two points the user was asked to check with the teacher.** First, the notes say
  ʿĀʾishah RA moved in during year 2 AH, while most sources say Shawwāl of year 1. Second, the notes say she lived
  "40 years" after the Prophet ﷺ, but 57 − 11 AH is 46, so the card says "more than forty". Its matn, in
  `texts/arbaeen_h05.md`, was supplied by Claude from the standard text, not from the user's copy.
- **Ḥadīth 6 (arbh-247–266) has two points for the user to check.** First, the notes say al-Nuʿmān ibn Bashīr RA
  was killed in 56 AH, but the sources say 64 or 65 AH, so the card says that. Second, the translation in
  `texts/arbaeen_h06.md` is Claude's and unchecked, and arbh-263 rests on it. Its matn was supplied by Claude from
  the standard text. The page's "DON'T START YET" note had been left by mistake; Claude removed it on 2026-10-22,
  at the user's request.
- **World Religions 10/15–10/20 (wrel-192–284) departs from the notes in four places, by design.** The user
  approved the draft with each one flagged. wrel-202 gives Zhu Xi's actual view of human nature (with Mengzi),
  where the notes say he took none. wrel-223 says the Enigmatic Female's gate is the root of Heaven and earth,
  where the notes say a thread. wrel-248 adds Daodejing 42's step from the two to the three. wrel-266 finishes
  a sentence that breaks off ("lead people astray"). The Daodejing chapter numbers on the backs are Claude's;
  the notes give only chapter 4.
- **Ṣarf ṣaghīr cloze tables (approved 2026-10-23, "Looks perfect").** Each is a table of the class pattern
  (صَرَّفَ يُصَرِّفُ تَصْرِيفًا …), with the fixed words greyed and one blank per form. sarf-245 is tafʿīl on
  صَرَّفَ, and sarf-246 is mufāʿalah on قَاتَلَ, with both maṣdars at the user's word (its fiʿāl maṣdar is c10). The
  design is in `drafts/draft_2026-10-23_sarf-saghir.md`, and `saghir()` in `drafts/sarf_saghir_template.py` and
  the 10-23 author script builds one from the forms. Family one's six abwāb were offered the same tables, with
  no answer yet.
- **Cloze answers are now highlighted (2026-10-23).** The CSS has a `.cloze` rule, bold and blue, so a table card
  shows which cell was asked. It reached the user in the 10-23 ṣarf package, which holds all three notetypes.
- **Ḥadīth 7 (arbh-271–302) rests partly on Claude's translation.** The translation is in `texts/arbaeen_h07.md`
  and the user hasn't checked it; arbh-281 rests on it. Its matn was supplied by Claude from the standard text.
- **Ḥadīth 9 and 10 (arbh-327–358) were carded 2026-11-06.** Their translations, in `texts/arbaeen_h09.md` and
  `h10.md`, are Claude's and unchecked. The user's to-do: an Arbaʿīn 1–10 test on 11/18, no memorisation needed.
- **Ḥadīth 8 (arbh-303–326, voc-464–471) is complete, carded 2026-10-28.**
  The translation in `texts/arbaeen_h08.md` is Claude's and unchecked; arbh-306 rests on it.
- **Qudūrī's wuḍūʾ cards follow the teacher's categories, not al-Qudūrī's headings (2026-11-12).** Fourteen sunan
  muʾakkadah on three list cards (tah-027, qud-154, qud-167), and wiping the neck as the one mustaḥabb action
  (qud-166). Al-Qudūrī's "mustaḥabb" heading survives only on qud-165, as an oversight. Open point for the user's
  teacher: al-Hidāyah and Kanz also count beginning with the right as mustaḥabb, but the notes say only the neck.
- **An .apkg can't reset scheduling on cards the user already has.** Import updates a note's fields and tags but
  keeps its cards' history. When the user wants to relearn edited cards, keep the ids, add a one-off tag (here
  `relearn-nov12`), and tell them to search that tag in the browser and choose Forget (Reset in some versions).
- **Naḥw's munṣarif and ghayr munṣarif cards (nahw-292–327, 2026-11-10) explain as well as test.** The user was
  lost in the section and asked for clarification in the cards and in Notion. What ghayr munṣarif does, the kasrah
  returning with al- or iḍāfah, every example, the diagnosis cards and the Nūḥ exception are Claude's; the
  strong/weak and meaning/form framework is the teacher's. The Notion section was expanded in place the same day.
- **Python memory cards carry inline-SVG diagrams (approved 2026-11-09).** The Python page's CLAUDE note asks for
  visual examples on all memory topics. `mem()` in `drafts/memory_diagram_template.py` draws names on the left,
  objects on the right and an arrow per reference; a dashed arrow is an old binding. The SVG uses currentColor,
  so it follows light and dark mode and needs no media file. pyth-262–269 use it.
- **Ṣarf's irregular verbs (sarf-324–346, 2026-11-09):** نَاقِص, مِثَال and صَحِيح carry the صَرْف science label, since
  nāqiṣ also names kāna's sisters in naḥw; sarf-339 contrasts the two senses. The example verbs and the
  four amr forms are Claude's.
- **Riyāḍ 80 and 83: their duʿāʾs were carded on 2026-11-03** (riyad-031–035), from the to-do "Memorize specifically
  the duas in 80, 82, 83". 82 was already carded, and riyad-035 contrasts 82 with 83, which open alike. The texts
  are Claude's, added to `texts/riyad_memorisation.md`.
- **Riyāḍ memorisation cards were delivered on 2026-10-27** (riyad-011–030, with sarf-247 for the ālah chart).
  They cover both to-do lists, and each ḥadīth has a phrase-by-phrase cloze and a recitation card. The texts are
  Claude's, in `texts/riyad_memorisation.md`. The user approved ("looks good to build") without answering the
  draft's five check points: 7's وَأَعْمَالِكُمْ, 82's أَزِلَّ against the online أَذِلَّ, where 82's duʿāʾ starts,
  62's first narration, and Arbaʿīn Ḥadīth 2 staying uncarded. Fix any card that differs from their copy.
- **voc-218 حَسَبَ is carded as "according to"**, which is unconfirmed: the verb حَسَبَ يَحْسُبُ, "to count",
  fits the same vowels and would collide with أَحْصَى (voc-009).
- **The 2026-10-13 vocabulary list (voc-231–291) carries four readings the user hasn't confirmed.** الها was
  read as أَلْهَى, بوصل as يُوصِلُ, يقلق as قَلِقَ يَقْلَقُ, and قوط as قُوت (it could be القُوط, the Goths, or قَطُّ).
  The user answered "looks good" without addressing them.
- **The derived-noun chart is the ism al-ālah chart, carded as sarf-247, delivered 2026-10-27.** It's mifʿal, mifʿalah and
  mifʿāl with their duals and plurals. **How Notion images open now:** the
  container can't reach `prod-files-secure.s3.us-west-2.amazonaws.com`. Instead, get a signed URL with
  `notion-get-file-download-urls` and pass it straight to the `web-fetch` agent; the URL lasts five minutes. The
  harness saves the raw bytes under the session's `tool-results/`, and Read shows the PNG. HEIC photos are untested.
- **The demonstrative charts (nahw-239, nahw-240) were built by Claude** (2026-11-03), per the CLAUDE note asking
  for near and far, both genders, and which alifs are implied. They're flagged for checking against the class.
- **The relative-pronoun chart (nahw-235) was built by Claude** (2026-10-24). The notes say "memorize the chart
  for asmaa’ al-mawsoolah" but the chart isn't on the page. It's flagged for checking against the class's, above
  all the feminine plural: the card gives اللَّاتِي and اللَّوَاتِي, and some charts add اللَّائِي.
- **The nūn al-tawkīd chart (sarf-219) was built by Claude** from the rules in the notes, on فَتَحَ. The
  notes say "memorize chart" but contain none. It's flagged for checking against the teacher's chart.
- **Ḥadīth 2's matn is deliberately uncarded.** The user doesn't need to memorise it.
- **Ḥadīth 4's matn is saved in `texts/arbaeen_h04.md`** for reference (2026-10-07). The
  user doesn't need to memorise it, so don't card it. They are writing the class notes in
  Notion and will say when to scan. Card the notes then, not the matn. Cards may quote
  the matn where a note needs it.
  **Carded 2026-10-07 (arbh-159–199)**, from the notes plus the English translation, which
  the user asked to have carded as if it were notes. The notes had no translation, so Claude
  wrote one; it is in the same file and the user hasn't checked it. The 9 cards sourced "the
  text in translation" rest on it. Do the same for later ḥadīth unless told otherwise.
- **The Sep 24 "front names nothing" fix may never have reached the user's Anki.** On
  2026-09-30 they still saw "this ḥadīth" on Ḥadīth 1 cards. The 9 Ḥadīth 1 cards were
  re-sent with `--resend`. The other 9 from that fix (arb-038, qud-087, qud-109,
  qud-179, qud-185, tah-030, nahw-012/013/014, wrel-044) are unconfirmed. Re-send
  them the same way if the user sees the old wording.
- **Ḥadīth 3's matn was supplied from memory**, not from the notes, and is flagged on
  its own card for checking against the user's copy.

## Working style the user expects

- **Cloze cards carry no extra; every term gets tested (the user, 2026-11-17).** "As a rule
  cloze cards shouldn't have extras, it's just confusing", said of hafs-010, whose extra listed
  four Arabic terms; then "avoid extras in cloze cards because it's too much information; make
  sure that in one way or another, terms, definitions, translations and stuff like that either
  have their own card or are a cloze." So: leave `extra` empty, and every term, definition or
  translation that appears on a card (including a gloss in brackets on a back) must also be
  tested, by its own card (two-way for a term and its meaning) or as a cloze deletion. Clozes
  covering several terms one by one are fine; for paired terms (muḥaqqaq/muqaddar), use two-way
  cards, since one visible deletion gives the other away. Done for the Ḥafṣ deck: hafs-058 to
  hafs-061 (the mouth's four parts) and hafs-062 to hafs-070 (iʿjām, muḥaqqaq, muqaddar, qarʿ,
  qalʿ, the līn letters, madd ṭabīʿī, taqlīl, imālah). A sequence the notes give in order also
  gets one cloze testing the order, one deletion per item and no extra (hafs-071 to hafs-075:
  throat, palate, middle of the tongue, edge of the tongue, teeth). **Applied to every older deck on 2026-11-27**, with the user's go-ahead
  ("might as well go for the audit now"): all 302 remaining cloze extras cleared (vocab 231, quduri 24, wrel 15,
  arbaeen_ahadith 13, riyad 12, pyth 7), 9 labels moved into the cloze text, and 41 new cards for what the extras held
  (voc-501–518, arbh-395–401, qud-431–432, wrel-356, riyad-036–048). Record: `drafts/draft_2026-11-17c_audit.md`.
  No deck now has a cloze extra.
- **A visual source gets a visual card (the user, 2026-11-18).** Given a diagram of al-Shaykhān,
  al-Ṭarafān, al-Ṣāḥibān and al-Thalāthah, text answers drew "it should be visual, like what I gave
  you, not text". qud-386 to qud-389 now answer with that diagram (`drafts/hanafi_imams_diagram.py`).
  Follow the user's own layout; don't invent anatomy-style drawings (see the Ḥafṣ entry).
- **Leeches: fix the card, not the learner (the user, 2026-11-21).** "There are some crazy leeches
  in the cards about Nasihah." The causes were long deletions bundling two or three ideas, lists of
  near-synonyms in arbitrary groups, two questions on one card, long list answers, and two cards
  with near-identical answers. Fixed by `drafts/nasihah_2026-11-21.py`: one short idea per
  deletion, splits, core-only or "any three of" answers, and "whose definition is this?" to tell
  look-alikes apart. Never change a card's type (an import can't switch an existing note's type)
  and never remove an id; tag rewritten cards `relearn-<date>` so the user can Forget and unsuspend them.
- **One fact per card (the user, 2026-11-12).** They asked "why is this combined" about arbh-355, which joined a
  comparison and an unrelated ruling with "and". It was split (arbh-359). Only join two asks when the second
  can't stand without the first. Other joined fronts from the 11-03 to 11-06 batches may need the same.
- **Keep token use low (the user, 2026-10-27).** The memorisation turn cost far too much. Take the cheapest
  correct path:
  - Use texts and facts you already know, and flag them. Don't download references to verify them.
  - Render one sample image for a new card design, and none for designs already approved.
  - Grep narrowly, keep tool output short, and don't re-read what's in context. Use the web-fetch agent
    only when an image is the only source.
  - Keep reasoning and status messages short.
Terse requests, answered by doing the work. They will say directly when something is
wrong, and they are usually right. They do not want the whole deck re-sent, options
laid out, or work they did not ask for. They do want to be told when their own notes
contain an error, and they want judgement calls surfaced rather than made silently.
