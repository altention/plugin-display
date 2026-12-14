"""What each picture was drawn from: <picture>.png.source.json next to it, {"kind", "lang", "tool", "source"}.

The bot keeps it with the message and gives the source back when someone taps 📝 on the picture: it says
"<kind>，<tool> 做的" and puts the source in a ```<lang> block (or a file <name>.<lang>). kind is a few words in the
installation's language (locale/<language>.json, source.*), tool a name, lang a code block language. A source past SOURCE_MAX, or a PDF (no text to give back), has none.
"""
import json
import os
import re

from .kinds import MATH_ENVS, MERMAID_START, TABLE_RULE, split_segments
from .words import items, t

SOURCE_MAX = 64 * 1024  # bytes of source: past this the bot would not keep it
SUFFIX = ".source.json"
LANG = re.compile(r"^[A-Za-z0-9+-]{1,20}$")
MERMAID_KINDS = [("flowchart", "source.flowchart"), ("graph", "source.flowchart"), ("sequenceDiagram", "source.sequence"),
                 ("gantt", "source.gantt"), ("classDiagram", "source.class"), ("stateDiagram", "source.state"),
                 ("erDiagram", "source.er"), ("timeline", "source.timeline"), ("mindmap", "source.mindmap"),
                 ("pie", "source.pie"), ("journey", "source.journey"), ("gitGraph", "source.gitgraph"),
                 ("quadrantChart", "source.quadrant"), ("xychart", "source.chart"), ("sankey", "source.sankey")]
MATH_START = re.compile(r"^\s*(\$\$|\\\[|\\begin\{(%s)\*?\})" % MATH_ENVS)


def about(kind, lang, tool, source):
    return {"kind": kind, "lang": lang, "tool": tool, "source": source}


def mermaid_kind(text):
    m = MERMAID_START.match(text)
    word = m.group(3) if m else ""
    return t(next((k for w, k in MERMAID_KINDS if word.startswith(w)), "source.mermaid"))


def of_markdown(text):
    """A picture of Markdown blocks (display math, tables, ```mermaid; a --segments picture, or a doc that is
    nothing else): what it is, by its blocks. Anything else in it makes it a document."""
    parts = split_segments(text)
    if any(k == "text" for k, _ in parts):
        return about(t("source.doc"), "markdown", "markdown-it", text)
    blocks, lines, i = [], text.split("\n"), 0
    while i < len(lines):
        s = lines[i].strip()
        fence = re.match(r"^(```|~~~)\s*mermaid", s, re.I)
        if fence:
            j = next((k for k in range(i + 1, len(lines)) if lines[k].strip().startswith(fence.group(1))), len(lines))
            blocks.append(("mermaid", "\n".join(lines[i + 1:j])))
            i = j + 1
            continue
        if MATH_START.match(s):
            blocks.append(("math", None))
        elif s.startswith("|") and i + 1 < len(lines) and TABLE_RULE.match(lines[i + 1]):
            blocks.append(("table", None))
        i += 1
    names = {"math": (t("source.math"), "KaTeX", "latex"), "table": (t("source.table"), "markdown-it", "markdown")}
    kinds, tools = [], []
    for b, body in blocks:
        k, tool = (mermaid_kind(body), "Mermaid") if b == "mermaid" else names[b][:2]
        kinds += [k] if k not in kinds else []
        tools += [tool] if tool not in tools else []
    if not kinds:
        return about(t("source.doc"), "markdown", "markdown-it", text)
    if len(blocks) == 1 and blocks[0][0] == "mermaid":  # the diagram alone: its source, without the fence
        return about(kinds[0], "mermaid", "Mermaid", blocks[0][1])
    lang = names[blocks[0][0]][2] if len({b for b, _ in blocks}) == 1 else "markdown"
    named = kinds[0] if len(kinds) == 1 else t("source.and", rest=items(kinds[:-1]), last=kinds[-1])  # 甲、乙和丙
    return about(named[:40], lang, items(tools)[:40], text)


def of_input(kind, text, name=None, table=False, preamble=""):
    """What a picture of `kind` drawn from `text` is; None when there is no text to give back (pdf)."""
    if text is None or kind == "pdf":
        return None
    ext = os.path.splitext(name or "")[1].lower()
    if kind == "doc" and (table or ext in (".csv", ".tsv")):
        first = text.strip().split("\n", 1)[0]
        lang = ext[1:] if ext in (".csv", ".tsv") else "markdown" if "|" in first else "tsv" if "\t" in first else "csv"
        return about(t("source.table"), lang, "markdown-it", text)
    if kind == "doc":
        return of_markdown(text)
    if kind == "diagram":
        return about(mermaid_kind(text), "mermaid", "Mermaid", text)
    if kind == "image":
        svg = re.match(r"<\?xml[^>]*>\s*<svg|<svg[\s>]", text.lstrip()[:500], re.I) or ext == ".svg"
        return about("SVG", "svg", "Chrome", text) if svg else about(t("source.html"), "html", "Chrome", text)
    if kind == "tex":
        return about(t("source.latex"), "latex", "Tectonic", (preamble + "\n" if preamble else "") + text)
    fixed = {"chart": ("source.chart", "json", "Vega-Lite"), "graph": ("source.graphviz", "dot", "Graphviz"),
             "diff": ("source.diff", "diff", "diff2html"), "term": ("source.term", "ansi", "display"),
             "plot": ("source.plot", "python", "matplotlib")}
    k, lang, tool = fixed[kind]
    return about(t(k), lang, tool, text)


def path_of(picture):
    return picture + SUFFIX


def write(picture, info):
    """The sidecar of `picture`; none (and an old one gone) when there is no source or it is too long."""
    side = path_of(picture)
    if not info or len(info["source"].encode("utf-8")) > SOURCE_MAX:
        if os.path.lexists(side):
            os.remove(side)
        return
    assert LANG.match(info["lang"]) and 0 < len(info["kind"]) <= 40 and 0 < len(info["tool"]) <= 40, info
    with open(side, "w", encoding="utf-8") as f:
        json.dump(info, f, ensure_ascii=False)


def read(picture):
    try:
        with open(path_of(picture), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None
