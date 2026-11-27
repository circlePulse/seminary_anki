"""Shared builder for the Ṣarf and Tasheel redo (2026-11-27). A spec calls d.section(...) then adds cards:
  d.P(old_id, **overrides)  port an old card (same type unless overridden); extras are dropped
  d.B(front, back) · d.D(term, meaning) · d.C(text)   new basic, two-way and cloze cards
Every card gets the section's location line in `science` (rendered above the field on every side), the deck tag
and a section tag. Ids are assigned in outline order by build.py, so Anki introduces cards section by section."""
import json, re, sys
sys.path.insert(0, "skill/scripts")
from wrap_arabic import wrap_field

OLD = {}
for _n in ("sarf", "nahw"):
    for _c in json.load(open(f"decks/{_n}.json"))["cards"]:
        OLD[_c["id"]] = _c

ar = lambda s: f'<div class="arabic">{s}</div>'
bd = lambda s: f"<bdi>{s}</bdi>"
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

    def _add(self, c, origin=None):
        for k in FIELDS[c["type"]]:
            c[k] = _finish(c[k])
        if c["type"] == "cloze":
            c["extra"] = ""
        c.update(tier=1, science=self.cur["crumb"], tags=[self.tag, f"{self.tag}-{self.cur['slug']}"])
        if origin:
            c["_from"] = origin
        self.cur["cards"].append(c)

    def B(self, front, back):
        self._add({"type": "basic", "front": front, "back": back})

    def D(self, term, meaning):
        self._add({"type": "bidir", "term": term, "meaning": meaning})

    def C(self, text):
        self._add({"type": "cloze", "text": text})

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
