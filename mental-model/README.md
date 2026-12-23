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

Current releases: **listener 0.264 and server 0.133**, and installer 1.0.2 (`install.py`, [ROADMAP.md](ROADMAP.md) P8), tested mainly on fonts with one master; server 0.133 lets the newer edit tools work beside components (3230–3241); server 0.132 redraws contours in place (3211–3221); server 0.131 turns lines into curves and back and makes nodes smooth (3185–3202); server 0.129 inserts and removes nodes (3153–3174); server 0.127 reverses contours and sets their start points (3121–3126); server 0.126 bases the kerning suggestion on the pairs' closest gaps (as a script, 3104); server 0.123 creates kerning groups and changes their members (listener 0.248, V248 2960–2969); server 0.120 ranks the scan's collisions by how common each pair is in the font's languages and lets the person mark a clash as intended (as a script, 2916–2921); server 0.119 scans a glyph set for kerning collisions (as a script, 2897–2901); server 0.118 tells the person when a suggested kerning collides; server 0.117 draws a line of glyphs as a picture (a research build, run live in Claude Code and Claude Desktop, 2886–2887); server 0.114 measures glyph pairs and suggests kerning (PS 2834–2851, [topics/spacing.md](topics/spacing.md)); 0.239 writes other masters without switching; 0.244 starts the listener automatically with FontLab when turned on (2816–2820); 0.235 restarts itself on `/restart`; 0.226 merged the Windows line (0.225 / 0.101) with the Mac visit's builds, and 0.227 and 0.228 made 0.225's master check take effect; 0.228 ran live in MM3 (2193–2219). 0.229 adds research probes only; two of them ran live in DL4 (2328–2407). 0.231 adds research probes only, for writing to a master that is not current; they ran live on 0.232 (2456–2479). 0.230 / 0.103 left FontLab's legacy display refresh out of four tools (run live in V230, where `set_glyph_unicode` still flattened a Power Brush glyph); 0.232 / 0.104 bring it back and tell the person the risk, run live in V232 (2490–2503). On macOS, with FontLab 8.4.2, setup, the connection and all 29 tools (each at least once, most on simple cases with one master) ran on 2026-11-30, with the Mac fork's builds (listener 0.222 to Mac fork 0.224, server 0.99 and Mac fork 0.100; [CHANGELOG.md](CHANGELOG.md)).

- **Proven in FontLab:** reading outlines and element transforms; writing widths, sidebearings and new contours (open ones included) into an empty glyph; moving nodes in an existing outline, inserting and removing nodes, adding, removing and reversing contours, and setting their start points; expanding element transforms; making a new font; reading kerning and kerning groups, and writing and removing kerning between two glyphs and for kerning classes; creating, changing, renaming and removing kerning groups; placing components, also beside what a glyph already holds, and removing them; a change count that survives a restart of the AI app.
- **Partly proven:** components (other transforms are open), work with several fonts open, and fonts with several masters (run live on two masters, the `master` parameter included; several tools still refuse them, [topics/refusals.md](topics/refusals.md)).
- **Known limit:** FontLab's Edit > Undo does not take back a tool's edit, except an expansion by `expand_transformation`.

What each release changed: [CHANGELOG.md](CHANGELOG.md). The evidence and limits of each feature: [WHAT-WORKS.md](WHAT-WORKS.md). Where the work stands: [CURRENT-STATUS.md](CURRENT-STATUS.md).
