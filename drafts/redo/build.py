"""Build the redone Ṣarf and Tasheel decks.
  python3 drafts/redo/build.py OUTDIR     scratch decks in OUTDIR/x/ (sarf2.json, nahw2.json) and the draft report
  python3 drafts/redo/build.py --write    write decks/sarf2.json and decks/nahw2.json (after approval)"""
import json, os, re, sys
sys.path.insert(0, "drafts/redo")
import sarf_spec, nahw_spec
from redo_lib import OLD

W = sys.argv[1] == "--write"
# Ids are assigned by position below, so a second --write after any edit to a spec would renumber cards that are
# already in Anki. Once the decks exist, edit decks/sarf2.json and decks/nahw2.json directly and append new ids.
if W and any(os.path.exists(f"decks/{n}.json") for n in ("sarf2", "nahw2")):
    sys.exit("sarf2/nahw2 were built on 2026-11-27; edit decks/*.json directly and append ids instead")
SESSION = "redo-nov27"
SPECS = [("sarf2", "srf", sarf_spec.d, "sarf", "IOK Arabic — Ṣarf, class notes to 2026-11-27 (rebuilt deck)"),
         ("nahw2", "nhw", nahw_spec.d, "tasheel", "IOK Arabic — Tasheel al-Naḥw, class notes to 2026-11-27 (rebuilt deck)")]

decks, idmap = {}, {}
for name, pfx, d, topic, source in SPECS:
    cards, n = [], 0
    for s in d.sections:
        for c in s["cards"]:
            n += 1
            c["id"] = f"{pfx}-{n:03d}"
            cards.append({k: v for k, v in c.items() if not k.startswith("_")} | {"id": c["id"]})
    deck = {"course": "ARB-201", "topic": topic, "session": SESSION, "source": source,
            "expected_count": len(cards), "cards": cards}
    decks[name] = (d, deck)
    idmap.update({c["_from"]: c["id"] for s in d.sections for c in s["cards"] if c.get("_from")})
    out = json.dumps(deck, ensure_ascii=False, indent=1) + "\n"
    if W:
        open(f"decks/{name}.json", "w").write(out)
    else:
        os.makedirs(f"{sys.argv[1]}/x", exist_ok=True)
        open(f"{sys.argv[1]}/x/{name}.json", "w").write(out)
    print(name, len(cards), "notes in", len(d.sections), "sections")

# which old card each carried-over card came from (old id → new id), for notes that cite the retired ids
json.dump(dict(sorted(idmap.items())), open("drafts/redo/id_map.json", "w"), indent=0)
if W:
    sys.exit()

# ---------------------------------------------------------------- the draft
from html.parser import HTMLParser


class _MD(HTMLParser):
    """Turn a map card's HTML into markdown that keeps its shape: lists become nested bullets, tables become tables.
    Each line and cell opens with a left-to-right mark, so a line that starts with Arabic still reads left to right."""
    def __init__(self):
        super().__init__()
        self.out, self.line, self.depth, self.rows, self.cell = [], "", 0, None, None

    def flush(self):
        if self.line.strip():
            self.out.append(self.line.rstrip())
        self.line = ""

    def handle_starttag(self, t, a):
        if t == "div":
            self.flush()
        elif t == "ul":
            self.flush(); self.depth += 1
        elif t == "li":
            self.flush(); self.line = "  " * (self.depth - 1) + "- \u200e"
        elif t == "table":
            self.flush(); self.out.append(""); self.rows, self.down = [], {}
        elif t == "tr":
            self.rows.append([])
        elif t in ("td", "th"):
            a = dict(a)
            self.cell, self.cspan, self.rspan = "", int(a.get("colspan", 1)), int(a.get("rowspan", 1))
        elif t == "br":
            if self.cell is not None:
                self.cell += " "
            else:
                self.line += " / "

    def handle_endtag(self, t):
        if t in ("div", "ul"):
            self.flush()
            self.depth -= t == "ul"
            if t == "ul" and not self.depth:
                self.out.append("")   # end the list, so a line after it isn't read as part of the last item
        elif t in ("td", "th"):
            text = "\u200e" + (re.sub(r"\s+", " ", self.cell).strip() or " ")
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

    def fill(self):
        """Put in the cells that a rowspan above carries down into this row, up to the next free column."""
        row = self.rows[-1]
        while len(row) in self.down:
            n, text = self.down.pop(len(row))
            if n > 1:
                self.down[len(row)] = (n - 1, text)
            row.append(text)

    def handle_data(self, x):
        if self.cell is not None:
            self.cell += x
        else:
            self.line += x if self.line.strip() else "\u200e" + x.lstrip()


def md(v):
    v = re.sub(r'<div class="science">.*?</div>', "", v or "")
    v = re.sub(r"\{\{c(\d+)::(.*?)\}\}", r"[c\1: \2]", v)
    p = _MD(); p.feed(v); p.flush()
    return p.out


def show(v):
    v = re.sub(r'<div class="science">.*?</div>', "", v or "")
    v = re.sub(r"\{\{c\d+::(.*?)(?:::[^}]*)?\}\}", r"[\1]", v)
    v = re.sub(r"</t[dh]>\s*<t[dh][^>]*>", " · ", v)
    v = re.sub(r"</tr>\s*<tr>", " / ", v)
    v = re.sub(r"<br\s*/?>", " / ", v)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", v)).strip()

L = ["# Draft — the rebuilt Ṣarf and Tasheel decks (2026-11-27)", "",
     "Status: **approved by the user and built on 2026-11-27.**", "",
     "## What changed, and why", "",
     "- **Every card shows where it sits.** A small location line above each card names the science, the section "
     "and its title, for example “Ṣarf › 7 · The muḍāriʿ's three states”. It names the section, never the answer.",
     "- **Cards arrive in learning order.** The ids follow the outline, so Anki introduces each section's map and "
     "definitions before its rules and drills.",
     "- **Big-picture cards show how the pieces fit together.** Each one puts a whole structure on a single card, a "
     "tree or a table, and hides one piece of it; or it asks how one section connects to another. Their location "
     "line reads “Big picture”, and they carry a tag of their own (sarf-overview, nahw-overview), so you can gather "
     "them in a filtered deck. Each comes right after the sections it ties together. They are listed in full under "
     "“The big-picture cards” below.",
     "- **Each fact is tested once.** The old decks often tested a term three ways: a two-way card, a basic card and "
     "a cloze. Those duplicates are gone. The big-picture cards are the exception, on purpose: they reuse facts to "
     "show where each one sits.",
     "- **Every rule applies:** one fact per card; no binary fronts or giveaway pairs; no cloze extras; every term "
     "tested; short deletions; look-alikes told apart.",
     "- **Your Notion requests are kept:**",
     "  - The bāb patterns are two-way cards, plus a ṣarf ṣaghīr table cloze for each bāb.",
     "  - The charts to memorise are clozes: nūn al-tawkīd, ism al-ālah, the pronouns, the relative pronouns and "
     "the demonstratives.",
     "  - Kāna's sisters are grouped by meaning, so the list isn't a leech.",
     "  - The ḥurūf al-jarr are meanings only; inna's sisters are the full list.",
     "- **This study guide:** the paragraph under each section heading explains the section in plain English. Read it "
     "top to bottom for the whole subject.", "",
     "## Replacing the old decks in Anki (after approval)", "",
     f"1. In the Browser, search `tag:ARB-201 -tag:{SESSION}`. This finds every old Ṣarf and Naḥw note and nothing else.",
     "2. Select all, and delete them.",
     "3. Import the two new packages.", "",
     "The search leaves the new cards out, so the order of deleting and importing doesn't matter. The old decks stay "
     "archived in the repo, with their ids burned, so nothing old can come back by accident.", "",
     "## Corrections and flags", "",
     "1. **Al-afʿāl al-khamsah.** Your notes give the name to the five muḍāriʿ forms with no suffix. In the grammar "
     "books it names the five forms ending in nūn al-iʿrāb (yafʿalāni, tafʿalāni, yafʿalūna, tafʿalūna, tafʿalīna). "
     "The card follows the books. Worth checking with your teacher.",
     "2. **Lam and lan.** These cards say lam makes the muḍāriʿ majzūm and lan makes it manṣūb. Your notes say only "
     "that both are ʿāmil.",
     "3. **Iftiʿāl merging.** Your “iwtasaʿa → intasaʿa → ittasaʿa” has a slip in the middle step. The wāw turns into a "
     "tāʾ (اِتْتَسَعَ), and then the two tāʾs merge (اِتَّسَعَ). The card uses that.",
     "4. **The six nouns.** Your list ends “dhū/ulū”. The sixth noun is ذُو (owner of). أُولُو is its plural, inflected "
     "like a sound masculine plural, and isn't one of the six. فَمٌ counts as one of the six only in its form فُو, "
     "without the mīm.",
     "5. **Which words take a wazn.** Your notes say “all words can be put on this pattern”. Not quite: ṣarf weighs "
     "only inflected nouns and conjugated verbs. Ḥurūf (such as فِي), mabnī nouns (such as هٰذَا) and foreign names "
     "aren't weighed. The card says so.",
     "6. **Table 2.11.** Your note sends “the rest of the categories” to table 2.11, page 79, which isn't in Notion. "
     "Send it, or add it to the page, and I'll card it.",
     "7. **Additions of mine, so you can check them:**",
     "   - The 6 + 6 + 2 split of the 14 ṣiyagh.",
     "   - The 5 + 2 + 7 split of the muḍāriʿ endings.",
     "   - The throat letters (ء ه ع ح غ خ).",
     "   - قَالَ as the example of an alif from a wāw.",
     "   - The hamzah examples (سُئِلَ, يَسْأَلُ, مُؤْمِن, قَرَأَ, جَرُؤَ, شَاطِئ, جُزْء, تَسَاءَلُونَ, قَائِل, هَيْئَة).",
     "   - دَلْو and ظَبْي for the ism treated as ṣaḥīḥ.",
     "   - قَاضٍ and قَاضِيًا for the indefinite manqūṣ.", ""]

L += ["## The big-picture cards", "",
      "In each map below, [c1: …] marks what the first card hides, [c2: …] the second, and so on. Cells with the same "
      "number are hidden together.", ""]
for name, (d, deck) in decks.items():
    for s in d.sections:
        for c in s["cards"]:
            if not c.get("_ov"):
                continue
            L.append(f"**{c['id']}**, after {d.science} {s['num']} · {s['title']}:")
            L.append("")
            if c["type"] == "basic":
                L += [f"- \u200e{show(c['front'])} → {show(c['back'])}", ""]
            else:
                L += md(c["text"]) + [""]

total = 0
for name, (d, deck) in decks.items():
    total += len(deck["cards"])
    title = "Ṣarf" if name == "sarf2" else "Tasheel al-Naḥw"
    L += [f"# {title}: {len(deck['cards'])} notes", ""]
    for s in d.sections:
        L += [f"## {d.science} {s['num']} · {s['title']}", "", s["guide"], ""]
        for c in s["cards"]:
            tag = "" if c.get("_from") else " *(new)*"
            if c.get("_ov") and c["type"] == "cloze":
                L.append(f"- **{c['id']}** *(big picture)*: {md(c['text'])[0]} (in full under “The big-picture cards”)")
                continue
            tag = " *(big picture)*" if c.get("_ov") else tag
            if c["type"] == "basic":
                L.append(f"- **{c['id']}**{tag}: {show(c['front'])} → {show(c['back'])}")
            elif c["type"] == "bidir":
                L.append(f"- **{c['id']}**{tag} (both ways): {show(c['term'])} ↔ {show(c['meaning'])}")
            else:
                L.append(f"- **{c['id']}**{tag} (cloze): {show(c['text'])}")
        L.append("")
    old_ids = sorted(i for i in OLD if i.startswith(name[:-1] + "-") and i not in d.ported)
    L += [f"### Old {title} cards not carried over ({len(old_ids)})", "",
          "Each is a duplicate of a card above, or has been rewritten or split into new cards above: " + ", ".join(old_ids) + ".", ""]
L.insert(4, f"The rebuilt decks have **{total} notes**: {len(decks['sarf2'][1]['cards'])} Ṣarf and "
            f"{len(decks['nahw2'][1]['cards'])} Tasheel.")
L.insert(5, "")
open("drafts/draft_2026-11-27_redo.md", "w").write("\n".join(L) + "\n")
print("draft written,", total, "notes")
