---
name: display
description: When a reply posted to Discord holds what Discord cannot show - display formulas, derivations and step-by-step maths (matrices, eigenvalues, gradients), comparisons of several options across several criteria, tables with CJK text or many columns, data charts, flowcharts/sequence/Gantt diagrams, long diffs, coloured terminal output, SVG/HTML/PDF. Also for explaining an architecture or how messages go back and forth (handshakes, request flows) - instead of ┌─┐ ──▶ boxes or → ← lines in a code block (CJK never aligns), draw one Mermaid picture - and when asked what a PDF page, HTML card or page looks like (picture first, any claude.ai Artifact link after). Draw only that piece; the rest stays a normal message (--segments posts them in order). Also when the user says "make it a picture", "can't read the formula", "the table is broken" (「轉成圖」「公式看不懂」「表格跑掉」「画像にして」「表が崩れる」), and for when Discord's own formatting is enough (short ```diff, trees, small ASCII tables). Not for plain text or inline symbols (x², α, ≤).
---

# Showing in Discord what Discord cannot show

Discord does not typeset LaTeX, has no tables, draws no pictures, and a message holds at most 2000 characters.

Reply in the installation's language as usual: this file being in English does not change the language you write in.

## Principle: draw only the piece that cannot be shown

- The **text of the answer stays a Discord message**: narration, lists, bold, code blocks, conclusions. Only standalone formulas, derivations, tables, charts and flowcharts become **small pictures**, each under the text that talks about it.
- **Do not draw the whole answer as one picture** (the text is in the picture too: on a phone it must be zoomed to read, and it cannot be copied). Draw the whole thing only when the user asks for it, or when it is a document whose layout is the point (a handout, a report).
- Simple inline symbols go in the text as Unicode: x², xᵢ, α, β, σ, θ, ∇, ∂, Σ, ∫, ≤, ≥, ≠, ≈, →, ⇒, ×, ·, √, ∞, ℝ. **Leave no `$…$` in the text** (Discord shows it as written). Fractions, stacked sub- and superscripts and anything that does not fit on one line go on their own line as `$$…$$` and are drawn.

## First pick the format

**What Discord can already show goes straight in the message (no picture):**
- Things the user will copy (commands, paths, IDs, setting values): on an iPad or a phone only **the whole message's raw text** can be copied with a long press (a code block is copied with its ```), so post **each one alone as a plain-text message**: `altention dc post "$DCBOT_CHANNEL" "the item"`, with nothing else in the message - no explanation, prompt or ```. Post these first; the final reply then says what each one is. Code only to be read, not copied, goes in a code block as usual.
- Ordinary code: a ```language block (Discord colours it). Over about 40 lines, attach it as a file (`altention dc post "$DCBOT_CHANNEL" --file the-file "what it is"`).
- Short changes (up to about 30 lines): a ```diff block, other lines starting with a space. Red and green show only on desktop; on an iPad or a phone it is white text, so it must read by the leading `+` and `-` alone; one that needs the colours to be clear becomes a picture. Copying takes the `+` and `-` along, so code the user will paste somewhere does not go in a diff. Changes over 30 lines (refactors, moves) are drawn with `diff`, not put in a ```diff block.
- Tree structures (folders, decision trees): a code block drawn with `├──` and `└──`; CJK text on the right does not break the alignment.
- **Do not draw boxes-and-arrows diagrams in a code block** (architecture, flowcharts, connections enclosed in `┌─┐`, `│`, `└─┘`, `──▶`): the right edge of a box lines up only if every line has the same width, and CJK characters are not a whole multiple of a Latin character's width, so it is always crooked in Discord, worse on a phone. **The same goes for a sequence laid out with arrows in a code block**: a `|` on each side and `→`, `←` going back and forth for a handshake or request flow reads only when aligned, and any line with CJK text goes crooked. Use `diagram` instead (a Mermaid flowchart; a sequenceDiagram for back-and-forth in order) to draw one small picture, with the explanation and lists under it as text. For phones, a flowchart defaults to `TD` (vertical); use `LR` only for 3 nodes or fewer (a long horizontal chain shrinks the text past reading on a phone).
- Small tables (5 columns or fewer, only Latin letters and digits): a code block aligned with spaces. **Any CJK text: draw it** (CJK characters have uneven widths in a code block and never line up).

**What to draw:**
- Standalone formulas, derivations, matrices, chemical formulas (`\ce{H2O}`)
- Tables with CJK text or more than 5 columns. Users mostly read on a phone and a picture is at most 720 wide, so many columns make tiny text: over 6 columns, split into two tables, or attach a CSV and draw only the key columns
- Data charts (line, bar, scatter, heatmap)
- Flowcharts, sequence diagrams, state diagrams, ER diagrams, Gantt charts, timelines, mind maps; dependency graphs, architecture, how components connect (any size: whatever you would draw with boxes is this)
- Long code diffs (30 lines or more), or when the user wants side by side
- Coloured terminal output (test results, logs): an ```ansi block has colours only on desktop, iPad and phone show white text; when the colours matter, draw it
- SVG, HTML pages, a few pages of a PDF
- When the user asks what a PDF, picture or page **looks like**: draw that page with `pdf` (or `image`), post it, then explain in text; words alone are not enough.
- HTML the user wants to **see the effect of** in Discord (cards, pages, styles): write it as .html, draw it with `image` and post the picture. This comes before publishing a claude.ai Artifact: with only a link, nothing shows in Discord. When it needs interaction (toggles, hover), post the picture first, then the link.

A big table (dozens of rows or more) or data the user will use: attach a CSV, with at most one picture of the first rows.

## An answer with formulas, tables or flowcharts: `--segments` (the default)

Write the whole answer as one Markdown file, as you normally would (text, `$$…$$`, tables, ```mermaid mixed together), then:

```
~/altention/plugins/display/bin/display answer.md --segments --post "$DCBOT_CHANNEL"
```

- It posts in order, in several messages. Discord puts a message's text **above** its pictures, so: each piece of text goes in one message with the pictures **right after it** (text on top, pictures below; several pictures in a row all go in that message, moving to the next only past 10 pictures or 8 MB); a picture with no text before it, and text after the last picture, are each a message of their own. It reads as: the words leading to a formula → the formula → the next words → the next formula …, so write in the usual order. Formulas in a row become one picture; text over 1900 characters is split by itself.
- **Do not repeat what was already posted**: neither the last piece nor the final reply says "the two pictures above show…" or "short version:", and does not list each piece's point again. The last piece says what comes after the last picture, as long as it needs. The **final reply** is only a sentence or two of conclusion or next step, at most two lines, e.g. "Ask again if you want to tune TIME_WAIT in detail." When items to copy were posted first, the final reply says what each one is, as above, without the two-line limit.
- When the text still holds formula markup (`$x$`, `$O(n)$`, `$$…$$` in the middle of a line, `\(…\)`) it stops, posts nothing, and lists which ones: fix them by the principle above and run it again. Prices (`$5`) do not count.
- Without `--post` it only prints how it would post (one line per message: the first line of the text after `（文字）`, then the paths of the pictures under it), to check first. `（文字）` is printed by the program: recognise it, do not copy it to the user.
- Tables are at most 720 wide (still readable on a phone): long hashes, URLs and paths wrap inside the cell.
- Charts (Vega-Lite), DOT, `tex` and `plot` are not in `--segments`: post the text first with `altention dc post "$DCBOT_CHANNEL" "that text"`, then draw that picture on its own and post it (below).

## Drawing one on its own

```
~/altention/plugins/display/bin/display the-file --post "$DCBOT_CHANNEL" --caption "one line on what it shows"
```

- Posting back to your own channel is always `"$DCBOT_CHANNEL"` (a conversation the bot opens has it: this channel's ID): with a name, the bot looks up the whole server's channel list for every message, Discord allows only a few lookups a minute, and a few posts in a row stall for nearly a minute. `--post` with nothing after it is also `$DCBOT_CHANNEL`. When `$DCBOT_CHANNEL` is empty (a conversation connected with /attach has none), write this channel's ID or name wherever `"$DCBOT_CHANNEL"` is written. Write another channel's ID only when posting there (`altention dc read --map` finds it). Posting to your own channel does not come back to you.
- The explanation goes in `--caption`: the explanation and the picture are one message (text on top, picture below), not a separate message first. A long document is split into several pictures; the caption goes with the first, the rest are marked (2/3)…
- The kind is told from the file extension and the content; add `--kind` when it cannot tell or to choose (below). Read stdin with `-`, short input with `-e '…'` (single quotes when it holds `$`).
- Without `--post` it only prints the picture paths (one per line).
- The final text reply gives the conclusion as usual; do not paste the same source again (give the source only when the user asks, in a code block).

## How to write each input

**`doc` (.md, .txt, .csv; also `--kind math` and `table`)**: Markdown.
- Inline formulas `$...$` or `\(...\)`; on their own line `$$...$$`, `\[...\]`, or `\begin{align*}...\end{align*}` directly (equation, gather, multline, alignat work too). Anything KaTeX supports works (matrices, cases, `\mathbb`, `\operatorname`, `\ce`); `\newcommand` does not, so expand it.
- A price `$5` (`$` followed by a digit or a space) is not taken as a formula; for a lone `$` write `\$`. A `$` inside code blocks and `` `inline code` `` is left alone.
- Tables are Markdown `|` tables (the second row `|---|--:|:-:|` sets left, right, centre), with formulas allowed in cells. CSV/TSV goes in a .csv/.tsv file, or on stdin with `--kind table` (it does not guess).
- ```mermaid blocks are drawn inside the document.
- HTML tags are shown as written, never run.

**`chart` (.json)**: one Vega-Lite spec, with the data written in `data.values` (no files or URLs). Colours, fonts and the dark background are applied for you.

```json
{"title": "Training loss", "data": {"values": [{"step": 1, "loss": 2.3, "model": "A"}, {"step": 2, "loss": 1.1, "model": "A"}]},
 "mark": {"type": "line", "point": true},
 "encoding": {"x": {"field": "step", "type": "quantitative", "axis": {"tickMinStep": 1}},
              "y": {"field": "loss", "type": "quantitative"}, "color": {"field": "model"}}}
```

Lots of data, computed with numpy/pandas, or a scientific figure (subplots, error bands, log axes): write a matplotlib script instead and use `--kind plot` (below).

**`diagram` (.mmd)**: Mermaid source (flowchart, sequenceDiagram, gantt, timeline, mindmap, classDiagram, erDiagram, stateDiagram-v2…). Quote node text that has brackets or special characters: `A["value of f(x)"]`.

**`graph` (.dot, .gv)**: Graphviz DOT (`digraph { a -> b }`). For dependency graphs with many nodes that need automatic layout; colours and fonts are applied for you.

**`diff` (.diff, .patch)**: a unified diff (`git diff` output), drawn red and green like GitHub. One column by default; side by side with `--side-by-side` (very wide: only for short lines).

**`term` (.log, .ansi)**: terminal output with ANSI colour codes. To keep the colours, ask for them when producing the output (`--color=always` and the like: `pytest --color=yes`, `git -c color.ui=always diff`).

**`image` (.svg, .html)**: an SVG or HTML page turned into a PNG. HTML runs in a sandbox: it cannot read this machine's files, reach the network or go to another page, so images must be embedded (data:). It looks as in a browser (white when no background is set), 1000 wide by default, at most 2000; a long page is cut into several pictures, and anything past 5000 is not drawn (stderr says so): split a very long page yourself, or turn it into a PDF and use `pdf`.

**`pdf`**: pages of a PDF, `--pages 2-4` (the first three by default, at most 20 at a time).

**`tex` (.tex)**: only for what KaTeX cannot do (tikz, `tabular`, other packages). The input is the body of a LaTeX document (what goes inside `\begin{document}`); packages with `--preamble '\usepackage{tikz}'`. The first run on a machine downloads TeX packages (a few minutes), then about 2-5 seconds a picture. It runs in a sandbox: no files outside its temporary folder can be read (`\input` only of what is in the document). When this machine has no sandbox it says 「不畫 tex」 ("not drawing tex"): use `doc` (KaTeX) instead.

**`plot` (.py)**: a matplotlib script. Leave the figure when done (no `plt.close()`, `savefig` or `show`); one picture per figure. Dark background, colours and CJK fonts are applied for you.

## When something goes wrong

The program prints these messages in Chinese. They are printed by the program: recognise them, and do not copy the Chinese to the user; tell the user in the installation's language.

- `畫不出來：…` ("cannot draw: …") or `公式錯誤：…` ("formula error: …"): says which expression and what is wrong (an undefined command, an unmatched `$`, a Mermaid/DOT syntax error). Fix it and run again. What KaTeX really does not support goes to `--kind tex`.
- `這台畫 … 還缺…` ("this machine still lacks … to draw …"): each line is something missing and how to get it. One that says 「跑 … --setup …」 ("run … --setup …") you run as it says (tectonic and plot are not installed up front but on first use, so it takes a moment; tools live in `~/.cache/altention-display`, no sudo). System tools that need sudo or brew (Chrome, poppler, a CJK font, python3-venv) you do not install yourself: pass that line on to the user. `--check` shows everything.
- A picture too wide to read: `--width 520` (documents default to 720).

## Background

Dark by default (Discord's dark theme background, `#2b2d31`); under the light theme it reads as a dark card, still clear. When the user wants white, add `--theme light`.
