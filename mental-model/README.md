# Glyphbridge for developers

Glyphbridge connects AI agents to **FontLab 8**, the font editor. An agent such as Claude can then inspect and change the font that is open: outlines, metrics, Unicode values and kerning. Its central promise is honesty: **a reply says only what FontLab itself confirms.** Anything that could not be checked is labelled `unverified` or `unknown`, never guessed.

## How it works, in one paragraph

FontLab's Python runs a small **listener** script inside FontLab. It answers HTTP requests on `127.0.0.1:8765` with raw FontLab facts. Separately, a normal **MCP server** process (`glyphbridge_mcp_server.py`) is started by the AI app. It turns those facts into tools, checks them, and adds instructions for the agent. The server never touches FontLab directly. Details: [ARCHITECTURE.md](ARCHITECTURE.md).

## Using it

End-user installation is in the repository's [README](../README.md). Developer setup, deployment and smoke tests are in [RUNBOOK.md](RUNBOOK.md). The tests run with the Python standard library only, because FontLab and the MCP SDK are stubbed: [tests/README.md](../tests/README.md).

## Goals

- An agent can **read any glyph accurately**: coordinates match FontLab's own numbers, or the reply says why not.
- An agent can **write the geometry a designer needs**, and every write is verified by reading it back.
- An agent can answer **spacing and kerning** questions from FontLab's own values, reading only the pairs it needs.
- The **person stays in control**: nothing is saved by a tool, destructive steps ask in FontLab, and large reads ask for approval.

Scope and non-goals: [PROJECT.md](PROJECT.md).

## Where to find things

| You want to know… | Read |
|---|---|
| where the project stands and what is next | [CURRENT-STATUS.md](CURRENT-STATUS.md) |
| what is already proven in FontLab | [WHAT-WORKS.md](WHAT-WORKS.md) |
| why something is the way it is | [DECISIONS.md](DECISIONS.md) |
| which scenarios are still unproven | [CHECKLIST.md](CHECKLIST.md) |
| what was seen but is not yet explained | [WATCH-POINTS.md](WATCH-POINTS.md) |
| the FontLab API traps that crash FontLab | [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) |
| how a subsystem works (reading, geometry, kerning, …) | `topics/`, listed in [MARKDOWN-MAP.md](MARKDOWN-MAP.md) |
| how AI agents are expected to work here | [AGENTS.md](../AGENTS.md) |
| the full history up to 2026-10-27 | [archive/](archive/README.md) |

## Status at a glance

Current releases: **listener 0.368 and server 0.212**, and installer 1.0.2 (`install.py`, [ROADMAP.md](ROADMAP.md) P8), tested mainly on fonts with one master, on Windows with FontLab 8.9.5. On macOS, with FontLab 8.4.2, setup, the connection and the 29 tools of that time ran on 2026-11-30, most of them on simple cases with one master.

- **Proven in FontLab:** reading outlines and element transforms, anchors, guides, OpenType features, line spacing, designer and legal fields, and a table of the whole font; comparing the masters of a font; finding drawing problems and missing characters; drawing one glyph as a large picture; showing an outline edit as a picture before it is made; writing widths, sidebearings and new contours (open ones included) into an empty glyph; moving, inserting and removing nodes in an existing outline (TrueType curves included), raising or lowering the same part of many letters with their accents, turning lines into curves and back, making nodes smooth, moving, scaling, slanting, rotating and mirroring a glyph or its contours, copying an outline, editing anchors, adding, removing, reversing and redrawing contours, and setting their start points; removing overlaps, adjusting stems and turning components into outlines through FontLab's own actions; building missing accented letters, and designing missing letters in the font's own style, drawn with TrueType curves where the font uses them (their export is not tested); measuring pairs, scanning for collisions, listing possibly forgotten kerning and drawing a line of glyphs as a picture; expanding element transforms; making a new font; reading kerning and kerning groups, and writing and removing kerning between two glyphs and for kerning classes; creating, changing, renaming and removing kerning groups; keeping the spacing of kerned pairs when sidebearings change; placing components, also beside what a glyph already holds, and removing them; a change count that survives a restart of the AI app.
- **Partly proven:** components (other transforms are open), work with several fonts open, and fonts with several masters (run live on two and three masters, the `master` parameter included; some cases are still refused, [topics/refusals.md](topics/refusals.md)).
- **Known limit:** FontLab's Edit > Undo takes back a tool's edit of one glyph only in that glyph's own window, open before the edit (§14). Repeated in the Font window, it can delete glyphs and kerning the tools added, and Redo does not help; `restore_lost_work` does ([topics/transforms-and-undo.md](topics/transforms-and-undo.md) §13, §15).

What each release changed: [CHANGELOG.md](CHANGELOG.md). The evidence and limits of each feature: [WHAT-WORKS.md](WHAT-WORKS.md). Where the work stands: [CURRENT-STATUS.md](CURRENT-STATUS.md).
