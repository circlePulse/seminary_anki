#!/usr/bin/env python3
"""
Build a .apkg from an approved draft.

Usage:
    pip install genanki --break-system-packages
    python3 generate_deck.py cards.json [-o /mnt/user-data/outputs]

Input JSON:
{
  "course": "MNT-101",
  "topic": "lafz-division",
  "session": "sep03",
  "source": "lecture notes 2026-09-03",
  "expected_count": 12,
  "cards": [
    {"type": "bidir", "tier": 1, "term": "لَفْظ",
     "meaning": "any sound produced by a human", "tags": ["terminology"]},

    {"type": "cloze", "tier": 1,
     "text": "اللَّفْظ is either {{c1::مَوْضُوع::the assigned one}} or {{c2::مُهْمَل}}",
     "extra": "", "tags": ["spine"]},

    {"type": "basic", "tier": 2,
     "front": "On what basis is لَفْظ divided?",
     "back": "whether a meaning has been assigned to it", "tags": ["criterion"]}
  ]
}

Optional per-card keys:
  "id"       stable, never-reused (e.g. "nahw-023"). Makes the note GUID stable so
             a corrected deck re-imports as an UPDATE rather than a duplicate.
  "session"  e.g. "sep17". Overrides the file-level session for a card added in a
             later class. The session tag is what "cram last week" filters on, so a
             deck that grows across classes needs it per card.
  "science"  e.g. "نَحْو". Renders as a small label above the field. Required on any
             card whose subject term is shared across sciences — see
             references/shared-terms.md.

course / topic / session / source are applied to every card automatically;
per-card "source" overrides the file-level one. "expected_count" is checked
against the approved draft and is a hard failure if it disagrees.

Tier 2 notes are tagged `tier2`. Since 2026-10-06 the user keeps every card active,
so new cards are all tier 1, and the tag on older notes is only a label.
"""

import argparse
import datetime
import hashlib
import json
import os
import re
import sys

import genanki

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ids import (  # noqa: E402
    MODEL_BASIC, MODEL_BIDIR, MODEL_CLOZE,
    NAME_BASIC, NAME_BIDIR, NAME_CLOZE,
    STAGING_DECK_ID, STAGING_DECK_NAME,
)

# --------------------------------------------------------------------------
# Styling. Colours are declared once as custom properties and overridden in a
# single night-mode block. `.card` sets no color/background-color at all —
# Anki supplies both correctly per theme, and AnkiDroid inverts unspecified
# colours in night mode. No `prefers-color-scheme` query: it follows the OS,
# not Anki's theme, and mis-fires when they disagree.
# --------------------------------------------------------------------------
CSS = """
.card {
  --muted: #666;
  --rule: #ccc;
  --header-bg: #e8e8e8;
  --cloze: #1a5fd1;

  direction: ltr;
  font-family: 'Scheherazade New', 'Amiri', 'Traditional Arabic',
               'Geeza Pro', Arial, sans-serif;
  font-size: 20px;
  line-height: 1.6;
  text-align: center;
}

.nightMode, .card.night_mode {
  --muted: #aaa;
  --rule: #555;
  --header-bg: #333;
  --cloze: #7fb4ff;
}

/* the blank and the revealed answer, so a table card shows which cell was asked; bold is the non-colour cue */
.cloze { font-weight: bold; color: var(--cloze); }

.arabic { direction: rtl; font-size: 28px; line-height: 1.9; }
.transliteration { color: var(--muted); font-style: italic; font-size: .85em; }
.science { display: block; color: var(--muted); font-size: .62em; margin-bottom: 6px; }

/* code: monospace, indentation preserved, left-aligned, scrolls rather than wrapping.
   The card is centre-aligned by default and centred code with collapsed indentation
   is unreadable — in Python the indentation is the syntax. */
pre.code {
  font-family: 'SF Mono', Menlo, Consolas, 'DejaVu Sans Mono', monospace;
  font-size: .8em;
  line-height: 1.45;
  text-align: left;
  white-space: pre;
  overflow-x: auto;
  direction: ltr;
  border-left: 2px solid var(--rule);
  padding: .4em .8em;
  margin: .6em 0;
}
code { font-family: 'SF Mono', Menlo, Consolas, monospace; font-size: .85em; }
.source { color: var(--muted); font-size: .7em; margin-top: 1.2em; }

ul, ol { text-align: left; display: inline-block; }

table { border-collapse: collapse; margin: 10px auto; }
th, td { border: 1px solid var(--rule); padding: 8px 12px; text-align: center; }
th { background-color: var(--header-bg); }
td.arabic, th.arabic { direction: rtl; font-size: 22px; line-height: 1.9; }
"""

SRC = '<div class="source">{{Source}}</div>'

# Every side sits inside an element that states its direction outright. Some Anki clients put
# dir="auto" on the card's container, which takes the direction from the first strong letter
# and overrides the .card CSS: a card that opens with Arabic (a bare term, a paradigm, a science
# label) then flips right-to-left and scrambles every mixed line on it. An element's own dir
# attribute beats an ancestor's dir="auto"; the Arabic blocks inside keep their CSS rtl.
LTR = lambda html: f'<div dir="ltr">{html}</div>'

MODEL_BASIC_DEF = genanki.Model(
    MODEL_BASIC, NAME_BASIC,
    fields=[{"name": "Front"}, {"name": "Back"}, {"name": "Source"}],
    templates=[{
        "name": "Card 1",
        "qfmt": LTR("{{Front}}"),
        "afmt": LTR('{{FrontSide}}<hr id="answer">{{Back}}' + SRC),
    }],
    css=CSS,
)

MODEL_BIDIR_DEF = genanki.Model(
    MODEL_BIDIR, NAME_BIDIR,
    fields=[{"name": "Term"}, {"name": "Meaning"}, {"name": "Source"}],
    templates=[
        {"name": "Term to Meaning",
         "qfmt": LTR("{{Term}}"),
         "afmt": LTR('{{FrontSide}}<hr id="answer">{{Meaning}}' + SRC)},
        {"name": "Meaning to Term",
         "qfmt": LTR("{{Meaning}}"),
         "afmt": LTR('{{FrontSide}}<hr id="answer">{{Term}}' + SRC)},
    ],
    css=CSS,
)

MODEL_CLOZE_DEF = genanki.Model(
    MODEL_CLOZE, NAME_CLOZE,
    model_type=genanki.Model.CLOZE,
    fields=[{"name": "Text"}, {"name": "Extra"}, {"name": "Source"}],
    templates=[{
        "name": "Cloze",
        "qfmt": LTR("{{cloze:Text}}"),
        "afmt": LTR("{{cloze:Text}}<br>{{Extra}}" + SRC),
    }],
    css=CSS,
)

TAG_RE = re.compile(r"\s+")

_STOP = set("a an the of to in on for and or is are was were be been that this these "
            "those it its his her their with from as at by not no what which who whom "
            "how when where does do did there s t".split())


def _content_words(text):
    text = re.sub(r"<[^>]+>", " ", text).lower()
    text = re.sub(r"[^a-z\u0600-\u06ff ]", " ", text)
    return {w for w in text.split() if w not in _STOP and len(w) > 2}


def giveaway_ratio(front, back):
    """
    How much of the answer is already sitting on the question.

    A card must require retrieval: the back has to carry information the front
    does not. "Which hadith commands holding to the Sunnah?" -> "Hold on firmly
    to my Sunnah..." is a paraphrase, not a memory test, and it will always feel
    easy while teaching nothing.

    Lexical overlap is a proxy, not a verdict — "Which century was the golden
    age?" -> "The 200s, the 3rd century AH" scores high and is a perfectly good
    card. Flagged cards get looked at, not auto-rejected.
    """
    b = _content_words(back)
    if not b:
        return 0.0
    return len(_content_words(front) & b) / len(b)


def clean_tags(tags):
    """Anki tags are space-separated; spaces inside a tag silently split it."""
    return [TAG_RE.sub("-", t.strip()) for t in tags if t and t.strip()]


def label(text, science):
    """Prefix a field with its science, so shared terms can never be ambiguous."""
    if not science:
        return text
    return f'<div class="science">{science}</div>{text}'


def note_guid(course, card, i):
    """
    Stable GUID so a re-import UPDATES a note instead of duplicating it.
    Requires an explicit, never-reused `id` per card; without one the guid is
    derived from field content, and any edit to the text creates a second note.
    """
    cid = card.get("id")
    if cid:
        return genanki.guid_for(course, cid)
    return None


def validate(card, i):
    errs = []
    t = card.get("type")
    if t not in ("basic", "bidir", "cloze"):
        errs.append(f"card {i}: unknown type {t!r}")
        return errs
    if card.get("tier") not in (1, 2):
        errs.append(f"card {i}: tier must be 1 or 2")
    required = {"basic": ("front", "back"),
                "bidir": ("term", "meaning"),
                "cloze": ("text",)}[t]
    for f in required:
        if not str(card.get(f, "")).strip():
            errs.append(f"card {i}: missing {f!r}")
    for _k in ("front", "back", "text", "extra", "term", "meaning"):
        _v = card.get(_k) or ""
        for _blk in re.findall(r'<pre class="code">(.*?)</pre>', _v, re.S):
            if "<" in _blk or ">" in _blk:
                errs.append(f"card {i}: unescaped < or > inside a code block in {_k!r} — "
                            "the browser will swallow it as a tag; use &lt; and &gt;")
    if t == "cloze" and "{{c1::" not in card.get("text", ""):
        errs.append(f"card {i}: cloze text has no {{{{c1::...}}}} deletion")
    return errs


_DEMO = re.compile(
    r'\b(this|that|these|those|the above|the previous|the aforementioned|such)\s+'
    r'(ḥadīth|hadith|verse|āyah|ayah|definition|phrase|term|word|list|rule|ruling|'
    r'division|nullifier|concept|passage|text|reading|lecture|section|chapter|book|'
    r'sciences|narration|refusal|oversight|position|claim|principle)\b', re.I)
_BARE = re.compile(r'\b(call|calls|called|say|says|said)\s+it\b(?!\s+(on|to|in|with|as|by))', re.I)


_ARABIC = re.compile(r'[\u0600-\u06FF]')
_SCIENCE = re.compile(r'<div class="science">.*?</div>')
_LATIN = re.compile(r'[A-Za-z]')


def _unisolated_arabic(field):
    """
    Arabic and Latin on the same line, with the Arabic left unwrapped. The neutral
    characters between them resolve against the wrong run and render on the wrong
    side. Warning only — cards written before this rule are grandfathered. A field with
    one run wrapped and another left bare is still flagged: it is the bare run that
    breaks. `wrap_arabic.py` does the wrapping.
    """
    if not (_ARABIC.search(field) and _LATIN.search(field)):
        return False
    rest = re.sub(r'<bdi>.*?</bdi>|<span class="ar">.*?</span>|<div class="arabic">.*?</div>'
                  r'|<td class="arabic"[^>]*>.*?</td>|<th class="arabic"[^>]*>.*?</th>',
                  "", field, flags=re.S)
    return bool(_ARABIC.search(rest))


def _ltr_arabic_line(field):
    """
    A field that is entirely Arabic — a paradigm, a run of forms, an Arabic
    definition with blanks — left in the card's left-to-right flow. Per-run <bdi>
    isolates are laid out left to right, so the first form lands on the LEFT; and a
    blank at either end of a bare line drifts to the wrong side. The whole line
    belongs in one <div class="arabic">. A <table dir="rtl"> of td.arabic cells (the ṣarf
    ṣaghīr tables) sets its own direction, so it is exempt.
    """
    if not _ARABIC.search(field) or field.lstrip().startswith(('<div class="arabic">', '<table dir="rtl"')):
        return False
    bare = re.sub(r"\{\{c\d+::([^}]*?)(::[^}]*)?\}\}", r"\1", field)
    bare = re.sub(r"<[^>]+>", "", bare)
    if _LATIN.search(bare):
        return False
    return field.count("<bdi>") >= 2 or "{{c" in field or bool(re.search(r"[—–()\[\]]", bare))


def _split_arabic_phrase(field):
    """
    One Arabic phrase cut into several cloze deletions on a line that also holds
    Latin text, such as "The refined definition of فِقْه: {{c1::…}} {{c2::…}} {{c3::…}}".
    Each deletion is laid out as its own run in the card's left-to-right flow, so the
    pieces come out in reverse reading order (the user hit this on qud-014,
    2026-11-27). The Arabic belongs in one <div class="arabic"> after the label.
    Lists of separate items joined by Latin punctuation (",", "·", "→") are fine.
    """
    field = re.sub(r'<div class="arabic">.*?</div>|<table dir="rtl".*?</table>', " ", field, flags=re.S)
    for line in re.split(r"<br\s*/?>|</?div[^>]*>|</?li>|</?t[dhr][^>]*>", field):
        bare = re.sub(r"<[^>]+>|\{\{c\d+::|\}\}", "", line)
        if not _LATIN.search(bare):
            continue
        clozes = r"\{\{c\d+::(?:(?!\}\}).)*[\u0600-\u06FF](?:(?!\}\}).)*\}\}"
        if re.search(clozes + r"(?:\s|&nbsp;|[،؛])*" + clozes, line):
            return True
    return False


def orphan_reference(front):
    """
    Test 2: a card has to be answerable when it surfaces shuffled, months later,
    with nothing else on screen. "Why is THIS hadith half of knowledge?" names
    nothing — every hadith card in the deck would fit that front.

    Flags a demonstrative pointing at something the front never identifies.
    A quotation or a "Complete: …" prompt supplies its own referent, so those
    are exempt. Like the giveaway check, this is a prompt to look, not a verdict.
    """
    bare = re.sub(r'<[^>]+>', ' ', front)
    if '\u201c' in bare or '"' in bare or bare.strip().lower().startswith("complete"):
        return False
    return bool(_DEMO.search(bare) or _BARE.search(bare))


def payload(c, data):
    """
    Exactly what Anki will store for this card: notetype, fields, tags.
    The build and the change-detection both use this, so a hash can never
    disagree with what actually gets written.
    """
    tags = clean_tags([data["course"], c.get("session") or data["session"]]
                      + list(c.get("tags", [])))
    if c["tier"] == 2:
        tags.append("tier2")
    src = c.get("source") or data.get("source", "")
    sci = c.get("science")
    if c["type"] == "basic":
        fields = [label(c["front"], sci), c["back"], src]
    elif c["type"] == "bidir":
        # label both fields: either one can be the front
        fields = [label(c["term"], sci), label(c["meaning"], sci), src]
    else:
        fields = [label(c["text"], sci), c.get("extra", ""), src]
    return c["type"], fields, tags


def content_hash(kind, fields, tags):
    blob = json.dumps([kind, fields, sorted(tags)], ensure_ascii=False)
    return hashlib.sha1(blob.encode("utf-8")).hexdigest()[:16]


MODELS = {"basic": MODEL_BASIC_DEF, "bidir": MODEL_BIDIR_DEF, "cloze": MODEL_CLOZE_DEF}


def build(data, outdir, deck_name, delta=False, dry_run=False, delivered_path=None,
          resend=()):
    """
    Full build (default): every card. For a fresh collection or recovery.

    --delta: ONLY cards that are new or whose content changed since they were
    last delivered. Unchanged cards are left out of the package entirely, so
    Anki never touches them. This is the normal per-session deliverable.
    Delivered hashes are recorded in delivered.json once the package is written.

    resend: ids to include in a --delta build even though delivered.json says the
    user already has them — for a package that was built but never imported.
    """
    for key in ("course", "topic", "session", "cards"):
        if key not in data:
            sys.exit(f"cards.json is missing required key {key!r}")
    cards = data["cards"]
    expected = data.get("expected_count")
    if expected is not None and expected != len(cards):
        sys.exit(f"expected_count {expected} != {len(cards)} cards in file. "
                 "The draft and the transcription disagree — fix before generating.")
    errors = []
    for i, c in enumerate(cards, 1):
        errors += validate(c, i)
    if errors:
        sys.exit("\n".join(errors))

    delivered = {}
    if delta:
        if os.path.exists(delivered_path):
            delivered = json.load(open(delivered_path))
        prior = delivered.get(deck_name, {})
    unknown = sorted(set(resend) - {c.get("id") for c in cards})
    if unknown:
        sys.exit(f"--resend ids not in {deck_name}: {', '.join(unknown)}")

    selected, new_ids, changed_ids, resent_ids, hashes = [], [], [], [], {}
    for c in cards:
        kind, fields, tags = payload(c, data)
        h = content_hash(kind, fields, tags)
        hashes[c["id"]] = h
        if not delta:
            selected.append((c, kind, fields, tags))
        elif c["id"] not in prior:
            selected.append((c, kind, fields, tags)); new_ids.append(c["id"])
        elif prior[c["id"]] != h:
            selected.append((c, kind, fields, tags)); changed_ids.append(c["id"])
        elif c["id"] in resend:
            selected.append((c, kind, fields, tags)); resent_ids.append(c["id"])

    if delta:
        print(f"{deck_name}: {len(new_ids)} new, {len(changed_ids)} changed, "
              + (f"{len(resent_ids)} re-sent unchanged, " if resend else "")
              + f"{len(cards) - len(selected)} unchanged (left out)")
        if changed_ids:
            print(f"  changed: {', '.join(changed_ids[:12])}"
                  f"{' …' if len(changed_ids) > 12 else ''}")
        if not selected:
            print("  nothing to deliver")
            return None
        if dry_run:
            return None

    deck = genanki.Deck(STAGING_DECK_ID, STAGING_DECK_NAME)
    giveaways, orphans, bidi, ltr, split, counts = [], [], [], [], [], {"basic": 0, "bidir": 0, "cloze": 0, "tier2": 0}
    for c, kind, fields, tags in selected:
        deck.add_note(genanki.Note(MODELS[kind], fields, tags=tags,
                                   guid=note_guid(data["course"], c, None)))
        counts[kind] += 1
        counts["tier2"] += c["tier"] == 2
        if kind == "basic" and giveaway_ratio(c["front"], c["back"]) >= 0.45:
            giveaways.append(c["id"])
        if orphan_reference(fields[0]):
            orphans.append(c["id"])
        # the science label is its own block above the field, not part of the line
        unlabelled = [_SCIENCE.sub("", x) for x in fields]
        if any(_unisolated_arabic(x) for x in unlabelled):
            bidi.append(c["id"])
        if any(_ltr_arabic_line(x) for x in unlabelled[:2]):
            ltr.append(c["id"])
        if any(_split_arabic_phrase(x) for x in unlabelled[:2]):
            split.append(c["id"])

    os.makedirs(outdir, exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
    fname = (f"{data['course']}_{data['topic']}_update_{stamp}.apkg" if delta
             else f"{data['course']}_{data['topic']}_FULL.apkg")
    path = os.path.join(outdir, fname)
    genanki.Package(deck).write_to_file(path)

    if delta:
        delivered.setdefault(deck_name, {})
        for c, *_ in selected:
            delivered[deck_name][c["id"]] = hashes[c["id"]]
        json.dump(delivered, open(delivered_path, "w"), indent=1, sort_keys=True)

    print(f"  wrote {path}  ({len(selected)} notes: basic {counts['basic']}, "
          f"bidir {counts['bidir']}, cloze {counts['cloze']})")
    if counts["tier2"]:
        print(f"  {counts['tier2']} tagged tier2 — a label only: the user keeps every card "
              f"active, so do not tell them to suspend")
    if giveaways:
        print(f"  REVIEW (possible giveaway fronts): {', '.join(giveaways)}")
    if orphans:
        print(f"  REVIEW (front may not name what it refers to): {', '.join(orphans)}")
    if bidi:
        print(f"  BIDI — Arabic mixed with Latin and not wrapped in <bdi>: "
              f"{len(bidi)} note(s), e.g. {', '.join(bidi[:6])}")
    if ltr:
        print(f"  RTL — all-Arabic line not in <div class=\"arabic\"> (renders left to "
              f"right): {len(ltr)} note(s), e.g. {', '.join(ltr[:6])}")
    if split:
        print(f"  REVERSED — one Arabic phrase split into clozes on a left-to-right line, so the pieces "
              f"read backwards; put the Arabic in its own <div class=\"arabic\">: {', '.join(split)}")
    return path


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cards_json")
    ap.add_argument("-o", "--outdir", default="build")
    ap.add_argument("--delta", action="store_true",
                    help="only new/changed cards since last delivery (normal use)")
    ap.add_argument("--resend", default="",
                    help="with --delta: comma-separated ids to include even if "
                         "unchanged — for a package that was built but never imported")
    ap.add_argument("--dry-run", action="store_true",
                    help="with --delta: report what would ship, write nothing")
    a = ap.parse_args()
    root = os.path.dirname(os.path.dirname(os.path.abspath(a.cards_json)))
    with open(a.cards_json, encoding="utf-8") as fh:
        build(json.load(fh), a.outdir,
              deck_name=os.path.basename(a.cards_json)[:-5],
              delta=a.delta, dry_run=a.dry_run,
              resend=tuple(x.strip() for x in a.resend.split(",") if x.strip()),
              delivered_path=os.path.join(root, "delivered.json"))
