# Project: goals, scope, non-goals

## Purpose

Give AI agents reliable access to the font open in FontLab 8. With it they can inspect a glyph, answer spacing and kerning questions, and make basic geometry and metadata changes for the person who designs the font.

## Design rule (binding since the start)

As of October 2026 there was only one MCP project for FontLab on GitHub which at the time was observed to be far from being useful and it reported false successes. This project has been initiated to fill that void of functionality. Therefore:
- Every failure gets a specific, honest message.
- No write is reported successful unless the listener re-read the state afterwards.
- Coordinates are called `verified` only when FontLab's own numbers agree.
- **A failed read is never reported as "empty", "missing" or "none".**
- A reply that could not check something says so (`unknown`, `unreadable`, "could not check whether another glyph holds it") instead of staying silent.

## Goals, in priority order

1. **Read any glyph accurately.** This covers outlines, element transforms, layers, widths, sidebearings and Unicode, checked against FontLab's bounding box and margins. What is proven and what is open: [WHAT-WORKS.md](WHAT-WORKS.md), [ROADMAP.md](ROADMAP.md) P1.
2. **Write geometry a designer needs:** widths, sidebearings, contours and components. Required by the user (2026-11-14): editing existing glyphs, from moving nodes to any kind of glyph manipulation (P2.2, [DECISIONS.md](DECISIONS.md)). What is built: [WHAT-WORKS.md](WHAT-WORKS.md).
3. **Read kerning cheaply.** Only the pairs the task needs, using FontLab's own effective values, class kerning included ([topics/kerning.md](topics/kerning.md)). A kerning scan may read every pair of a named glyph set, because only its flags reach the chat, at most 50 per list without the person's approval ([DECISIONS.md](DECISIONS.md), 2026-12-12; built so far: the collision list, server 0.119; the missed and inconsistent lists are not). Detecting glyph clashes is one of the agent's primary goals in kerning work (the user, 2026-12-12).
4. **Make new fonts usable by agents**: a create-font tool and a correct "is a font open" check (P0).
5. **Work the same with several fonts open.** The most desirable result: any operation runs without confusion when 2, 3 or more fonts are open. Where closing the other fonts is the only way to a goal, the tool says so, and that research has shown it to be a limitation of FontLab ([DECISIONS.md](DECISIONS.md), [topics/fonts-and-sync.md](topics/fonts-and-sync.md)).
6. **Replace legacy calls with modern ones.** Any legacy method that might have a chance to be safely replaced with a modern one should be replaced with a modern one. Each replacement is proven by the probe steps in [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §10, where the legacy calls in use are listed with their review state.
7. **Get FontLab's save question for every tool change.** FontLab does not treat API writes like GUI writes, so a font changed only through the tools can close without "Save changes to the font before closing?" and lose the work. Every such case is to be resolved. Where research shows that FontLab allows no way, the reply says so ([CURRENT-STATUS.md](CURRENT-STATUS.md)).
8. **Show tool-written kerning pairs in the KERNING panel at once.** How far this is proven: [topics/kerning.md](topics/kerning.md) §14, §17, and CK 1432 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Scope

- FontLab 8 on Windows. On macOS, setup, the connection and the tests ran live on 2026-11-30 (MC); all 29 tools have run there at least once, most on simple cases with one master; the code is kept macOS-compatible ([DECISIONS.md](DECISIONS.md)). Linux would need Wine and is not supported.
- FontLab 9 (FontLab's launch post dated 2026-11-05, read 2026-12-15) has its own AI layer, Aidus, in beta: a Chat that edits the open font through the person's own AI provider key, and a built-in MCP server for outside AI apps, off by default, whose calls skip Chat's confirmation dialogs. FontLab 8 does not get Aidus. Glyphbridge has not been run with FontLab 9. Other FontLab 8 MCP servers on GitHub (READMEs read the same day, not run): [dithilli/fontlab-mcp-server](https://github.com/dithilli/fontlab-mcp-server), the project the design rule above refers to, an alpha with no commit since October 2025; [rahulgajjar/fontlab-mcp](https://github.com/rahulgajjar/fontlab-mcp), macOS only, with saving, export and OpenType features but no manual kerning, kerning groups or components. Sources: [FontLab 9](https://www.fontlab.com/font-editor/fontlab-9/), [launch post](https://blog.fontlab.com/2026/11/05/fontlab-9/).
- Claude Desktop, Claude Code, ChatGPT Desktop, Antigravity and Grok Build's desktop app (one status call) as MCP clients. Any stdio MCP client should work.
- The current font: the one whose window is in front. Which tools are proven with two and three fonts: [topics/fonts-and-sync.md](topics/fonts-and-sync.md) (goal 5).

## Non-goals and hard limits

- **No saving, exporting or generating fonts.** The human font designer saves the font, if and when they want to (save policy, [DECISIONS.md](DECISIONS.md)).
- **Prefer small piece-by-piece of reads instead of whole-table or whole-font reads** where a few items is enough to answer the bigger question. Large reads need the person's approval. For a kerning scan the limit is on its reply, not its reads ([DECISIONS.md](DECISIONS.md), 2026-12-12).
- No direct FontLab access from the MCP server, and no network exposure of the listener.
- No TypeRig or other FontLab wrapper libraries. The project uses the FontLab API only, through probes ([FONTLAB-API-RULES.md](FONTLAB-API-RULES.md)).
- No feature-based (GPOS) or contextual kerning in the kerning tools. Kerning on fonts with several masters is in scope: what is built and what still refuses: [topics/kerning.md](topics/kerning.md) §8.

## Success criteria

- A reply is either confirmed by FontLab's numbers or clearly marked as unconfirmed.
- Every write is verified by a re-read, and no work in the font is lost by a tool.
- All test harnesses pass, and each live-proven scenario is recorded in its topic file and closed in [CHECKLIST.md](CHECKLIST.md).
- Workflow success test: a fresh agent session can resume from the repository's documents alone ([HOW-TO-GET-ORGANIZED.md](HOW-TO-GET-ORGANIZED.md)).

## People and roles

- **The user** (font designer and project owner) decides, approves builds, performs FontLab GUI steps, and reports FontLab's numbers.
- **AI agents** propose, build after approval, test, and keep the documents current ([AGENTS.md](../AGENTS.md)).
