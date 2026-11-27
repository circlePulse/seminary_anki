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


# ---------------------------------------------------------------- showing maps in a draft
import re as _re
from html.parser import HTMLParser as _HTMLParser


class _MD(_HTMLParser):
    """Turn a map's HTML into markdown that keeps its shape: lists become nested bullets, tables become tables (a
    spanned cell is repeated in each place it covers). Each line and cell opens with a left-to-right mark, so a line
    that starts with Arabic still reads left to right in the draft."""
    def __init__(self):
        super().__init__()
        self.out, self.line, self.depth, self.rows, self.cell, self.down = [], "", 0, None, None, {}

    def flush(self):
        if self.line.strip():
            self.out.append(self.line.rstrip())
        self.line = ""

    def fill(self):
        row = self.rows[-1]
        while len(row) in self.down:
            n, text = self.down.pop(len(row))
            if n > 1:
                self.down[len(row)] = (n - 1, text)
            row.append(text)

    def handle_starttag(self, t, a):
        if t == "div":
            self.flush()
        elif t == "ul":
            self.flush(); self.depth += 1
        elif t == "li":
            self.flush(); self.line = "  " * (self.depth - 1) + "- ‎"
        elif t == "table":
            self.flush(); self.out.append(""); self.rows, self.down = [], {}
        elif t == "tr":
            self.rows.append([])
        elif t in ("td", "th"):
            a = dict(a)
            self.cell, self.cspan, self.rspan = "", int(a.get("colspan", 1)), int(a.get("rowspan", 1))
        elif t == "br":
            if self.cell is not None:
                self.cell += " / "
            else:
                self.line += " / "

    def handle_endtag(self, t):
        if t in ("div", "ul"):
            self.flush()
            self.depth -= t == "ul"
            if t == "ul" and not self.depth:
                self.out.append("")
        elif t in ("td", "th"):
            text = "‎" + (_re.sub(r"\s+", " ", self.cell).strip() or " ")
            self.fill()
            for _ in range(self.cspan):
                if self.rspan > 1:
                    self.down[len(self.rows[-1])] = (self.rspan - 1, text)
                self.rows[-1].append(text)
            self.cell = None
        elif t == "tr":
            self.fill()
        elif t == "table":
            r, self.rows = self.rows, None
            self.out += ["| " + " | ".join(r[0]) + " |", "|" + "---|" * len(r[0])]
            self.out += ["| " + " | ".join(row) + " |" for row in r[1:]] + [""]

    def handle_data(self, x):
        if self.cell is not None:
            self.cell += x
        else:
            self.line += x if self.line.strip() else "‎" + x.lstrip()


def to_md(html):
    """A map card's text as markdown lines for a draft: deletions show as [c1: …]."""
    html = _re.sub(r'<div class="science">.*?</div>', "", html or "")
    html = _re.sub(r"\{\{c(\d+)::(.*?)\}\}", r"[c\1: \2]", html)
    p = _MD(); p.feed(html); p.flush()
    return p.out
