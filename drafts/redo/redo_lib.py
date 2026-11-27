"""Shared builder for the Ṣarf and Tasheel redo (2026-11-27). A spec calls d.section(...) then adds cards:
  d.P(old_id, **overrides)  port an old card (same type unless overridden); extras are dropped
  d.B(front, back) · d.D(term, meaning) · d.C(text)   new basic, two-way and cloze cards
Every card gets the section's location line in `science` (rendered above the field on every side), the deck tag
and a section tag. Ids are assigned in outline order by build.py, so Anki introduces cards section by section."""
import json, re, sys
sys.path.insert(0, "skill/scripts")
from wrap_arabic import wrap_field

OLD = {}
for _n in ("sarf", "nahw"):   # the old decks, retired to decks/retired/ when the rebuild was delivered (2026-11-27)
    for _c in json.load(open(f"decks/retired/{_n}.json"))["cards"]:
        OLD[_c["id"]] = _c

ar = lambda s: f'<div class="arabic">{s}</div>'
bd = lambda s: f"<bdi>{s}</bdi>"


def ul(*items, top=True):
    """A tree for a map card: each item is a string, or a (string, [children]) pair. Nested lists are blocks, so the
    tree keeps its shape inside the card's centred, inline-block outer list."""
    lis = "".join(f"<li>{i[0]}{ul(*i[1], top=False)}</li>" if isinstance(i, tuple) else f"<li>{i}</li>" for i in items)
    # a narrow indent per level, so a deep tree still fits a phone screen
    return (f'<ul style="padding-left: 1.3em">{lis}</ul>' if top
            else f'<ul style="display: block; padding-left: 1.1em">{lis}</ul>')


_PAD = ' style="padding: 6px 8px"'


def table(head, *rows):
    """A grid for a map card: the first row and the first cell of every row are headers. A cell given as (text, n)
    spans n columns, and (text, n, "rows") spans n rows. Smaller type and padding than the ṣarf ṣaghīr tables, so a
    four-column map fits a phone. The table inherits the text colour, as those tables do: some clients don't pass the
    card's colour into a table, which leaves dark text on the dark-mode background."""
    def td(c):
        if not isinstance(c, tuple):
            return f"<td{_PAD}>{c}</td>"
        return f'<td {"rowspan" if c[2:] else "colspan"}="{c[1]}"{_PAD}>{c[0]}</td>'
    th = "".join(f"<th{_PAD}>{h}</th>" for h in head)
    body = "".join(f"<tr><th{_PAD}>{r[0]}</th>" + "".join(td(c) for c in r[1:]) + "</tr>" for r in rows)
    return f'<table style="color: inherit; font-size: .85em"><tr>{th}</tr>{body}</table>'
_AR = re.compile(r"[؀-ۿ]")
_LAT = re.compile(r"[A-Za-zĀ-ſḀ-ỿ]")
FIELDS = {"basic": ("front", "back"), "bidir": ("term", "meaning"), "cloze": ("text",)}


def _finish(v):
    """Wrap Arabic for direction: mixed lines get <bdi> runs; a field that is wholly Arabic becomes one RTL block."""
    if not v:
        return v
    v = wrap_field(v)
    bare = re.sub(r"<[^>]+>", "", re.sub(r"\{\{c\d+::(.*?)(?:::[^}]*)?\}\}", r"\1", v))
    if _AR.search(bare) and not _LAT.search(bare) and not v.lstrip().startswith(("<div", "<table")):
        v = ar(re.sub(r"</?bdi>", "", v))
    return v


class Deck:
    def __init__(self, science, tag):
        self.science, self.tag, self.sections, self.ported = science, tag, [], set()

    def section(self, num, title, slug, guide):
        self.cur = {"num": num, "title": title, "slug": slug, "guide": guide, "cards": [],
                    "crumb": f"{self.science} › {num} · {title}"}
        self.sections.append(self.cur)

    def _add(self, c, origin=None, ov=False):
        for k in FIELDS[c["type"]]:
            c[k] = _finish(c[k])
        if c["type"] == "cloze":
            c["extra"] = ""
        tags = [self.tag, f"{self.tag}-{self.cur['slug']}"] + ([f"{self.tag}-overview"] if ov else [])
        c.update(tier=1, science=f"{self.science} › Big picture" if ov else self.cur["crumb"], tags=tags)
        if origin:
            c["_from"] = origin
        if ov:
            c["_ov"] = True
        self.cur["cards"].append(c)

    # ov=True marks a big-picture card: a map or a link between sections. Its location line reads "Big picture",
    # and the extra tag <deck>-overview lets the user gather every map in a filtered deck.
    def B(self, front, back, ov=False):
        self._add({"type": "basic", "front": front, "back": back}, ov=ov)

    def D(self, term, meaning):
        self._add({"type": "bidir", "term": term, "meaning": meaning})

    def C(self, text, ov=False):
        self._add({"type": "cloze", "text": text}, ov=ov)

    def P(self, old, **ov):
        o = OLD[old]
        t = ov.pop("type", o["type"])
        c = {"type": t}
        for k in FIELDS[t]:
            c[k] = ov.pop(k, None) or o.get(k) or ""
        assert not ov, (old, ov)
        assert all(c[k] for k in FIELDS[t]), (old, "empty field")
        self.ported.add(old)
        self._add(c, origin=old)
