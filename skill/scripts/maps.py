"""Big-picture cards: the HTML helpers, and the rules for keeping them current.

The user, 2026-11-27: "I love the 'big picture' cards. These should be things that are also continuously updated and
added to as I progress in the course."

A big-picture card shows how the pieces of a subject fit together. There are three kinds:
  map         a whole structure on one cloze note, as a tree (ul) or a table, with one piece hidden per card, so every
              review shows the whole structure;
  link        one question that joins two sections ("what is the amr built from?");
  take-apart  one word or phrase placed on every map at once, with one dimension hidden per card.

Conventions:
  - science field: "<Science> › Big picture", e.g. "Ṣarf › Big picture" (the location line on the card);
  - tags: the deck tag, the section tag and "<deck tag>-overview" (sarf-overview, nahw-overview), so the user can
    gather every map in a filtered deck;
  - placement: right after the sections the card ties together, never before its pieces are taught. In an
    append-only deck, that means the card is appended with the batch that completes it;
  - the cloze extra stays empty, as on every cloze.

Keeping a map current as the course grows:
  - edit the note in place, under the same id;
  - a deletion keeps its number for life, because Anki attaches each card's review history to its cloze number. New
    branches, rows or cells take the next unused number; never renumber an existing deletion, and never remove one
    (a removed number leaves an empty card in Anki);
  - registry/big-picture.md lists every big-picture card and what it is expected to grow with. Check it whenever a
    batch is carded, and update it in the same commit.
"""

_PAD = ' style="padding: 6px 8px"'


def ul(*items, top=True):
    """A tree for a map card: each item is a string, or a (string, [children]) pair. Nested lists are blocks, so the
    tree keeps its shape inside the card's centred, inline-block outer list."""
    lis = "".join(f"<li>{i[0]}{ul(*i[1], top=False)}</li>" if isinstance(i, tuple) else f"<li>{i}</li>" for i in items)
    # a narrow indent per level, so a deep tree still fits a phone screen
    return (f'<ul style="padding-left: 1.3em">{lis}</ul>' if top
            else f'<ul style="display: block; padding-left: 1.1em">{lis}</ul>')


def table(head, *rows):
    """A grid for a map card: the first row and the first cell of every row are headers. A cell given as (text, n)
    spans n columns, and (text, n, "rows") spans n rows. Smaller type and padding than the ṣarf ṣaghīr tables, so a
    four-column map fits a phone (check the widest card at 330px). The table inherits the text colour, as those
    tables do: some clients don't pass the card's colour into a table, which leaves dark text on the dark-mode
    background."""
    def td(c):
        if not isinstance(c, tuple):
            return f"<td{_PAD}>{c}</td>"
        return f'<td {"rowspan" if c[2:] else "colspan"}="{c[1]}"{_PAD}>{c[0]}</td>'
    th = "".join(f"<th{_PAD}>{h}</th>" for h in head)
    body = "".join(f"<tr><th{_PAD}>{r[0]}</th>" + "".join(td(c) for c in r[1:]) + "</tr>" for r in rows)
    return f'<table style="color: inherit; font-size: .85em"><tr>{th}</tr>{body}</table>'
