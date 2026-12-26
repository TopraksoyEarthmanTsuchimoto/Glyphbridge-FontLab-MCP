# Markdown map

Every Markdown file in the repository, its role and, for core files, its word budget. When a file is added, moved or archived, update this map and the links that point to the file ([AGENTS.md](../AGENTS.md)). Eight files are named README.md (the root, `mental-model/`, `mental-model/archive/`, `tests/`, four under `scripts/`). Where a file name is used more than once, link text names the file by its path from the repository root, with `/README.md` for the root one.

## Startup core files (read at the start of every session)

| File | Role | Word budget |
|---|---:|---:|
| [AGENTS.md](../AGENTS.md) | rules and working agreements for every agent | 2,000 |
| [CLAUDE.md](../CLAUDE.md) | imports AGENTS.md, plus Claude-only notes | 300 |
| [CODEX.md](../CODEX.md) | Codex-only notes; Codex loads AGENTS.md by itself and reads this file because AGENTS.md says so | 500 |
| [GEMINI.md](../GEMINI.md) | Antigravity-only notes; Antigravity loads AGENTS.md and this file by itself | 500 |
| [mental-model/README.md](README.md) | introduction for outside developers | 1,000 |
| [PROJECT.md](PROJECT.md) | goals, scope, non-goals, design rule | 1,000 |
| [ARCHITECTURE.md](ARCHITECTURE.md) | processes, APIs, verification model, tools, layout | 2,600 |
| [CURRENT-STATUS.md](CURRENT-STATUS.md) | where the project stands and what comes next | 8,000 |
| [DECISIONS.md](DECISIONS.md) | active decisions with dates and reasons | 19,000 (active part) |
| [MARKDOWN-MAP.md](MARKDOWN-MAP.md) | this map | 1,750 |
| [CHECKLIST.md](CHECKLIST.md) | open scenarios | 3,400 |

Not core, but budgeted: the root [/README.md](../README.md), the end-user install guide, 2,200; [WATCH-POINTS.md](WATCH-POINTS.md) 5,000; [WORK-MODES.md](WORK-MODES.md) 750; [WHAT-WORKS.md](WHAT-WORKS.md) 9,250; [GLOSSARY.md](GLOSSARY.md) 600; [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) 12,000; each file in `topics/` 6,000, `topics/fonts-and-sync.md` 9,000, `topics/reading.md` 9,000, `topics/masters.md` 6,500, `topics/kerning.md` 8,250, `topics/geometry.md` 7,500, `topics/server-and-endpoints.md` 9,000, `topics/masters-all-at-once.md` 2,000 (a file that agents read whole has a budget; a log such as LIVE-TESTS.md or CHANGELOG.md does not).

**Reference totals:** 42,500 words including the root README and icons/LOGO.md, and 40,050 for the startup core files. These are reference figures, not caps. The guide's starting budgets totalled 8,500 and 8,000. Every budget change, with its date and reason: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Budget history", which also holds this map's earlier history text, and "Budget changes since 2026-11-13", moved there from DECISIONS.md on 2026-11-20).

## Linked files (read when the task needs them; no budget unless noted)

| File | Role |
|---|---|
| [icons/LOGO.md](../icons/LOGO.md) | the current logo artwork and brand color (budget 250) |
| [WHAT-WORKS.md](WHAT-WORKS.md) | what is live-proven and which version each feature needs; read on the trigger in AGENTS.md (budget 9,250) |
| [HOW-TO-GET-ORGANIZED.md](HOW-TO-GET-ORGANIZED.md) | the workflow guide this repository follows |
| [WATCH-POINTS.md](WATCH-POINTS.md) | what was seen but is not yet explained or settled, and how an entry is settled or dropped (budget 5,000) |
| [GLOSSARY.md](GLOSSARY.md) | the project's short codes and terms, one line each, with a link to each one's home (budget 600) |
| [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) | hard rules for FontLab API calls, the proven calls and the legacy calls in use, and dead ends not to retry |
| [RUNBOOK.md](RUNBOOK.md) | machine setup, restart rules, PowerShell conventions, re-verify steps, ready commands |
| [WORK-MODES.md](WORK-MODES.md) | supervised and autonomous mode: what an agent does without asking, what stops it (budget 750) |
| [LIVE-TESTS.md](LIVE-TESTS.md) | every numbered live test in full, the K- and T-series and the later series |
| [ROADMAP.md](ROADMAP.md) | work items P0–P8 and LAST; known limits |
| [EDITING-IMPROVEMENTS.md](EDITING-IMPROVEMENTS.md) | the ranked list of 7 improvements for editing existing fonts (2026-12-25), each with its status |
| [CHANGELOG.md](CHANGELOG.md) | one entry per release of the two scripts |
| [LESSONS.md](LESSONS.md) | incidents and method lessons |
| [topics/server-and-endpoints.md](topics/server-and-endpoints.md) | every server tool and listener route, switches, save policy mechanics; finished research probes: [archive/server-and-endpoints-research.md](archive/server-and-endpoints-research.md) |
| [topics/reading.md](topics/reading.md) | how a glyph is read: kinds, transforms, layers, bridge, stale view, modern-first route, the component API by name; research: [archive/reading-research.md](archive/reading-research.md) |
| [topics/notdef.md](topics/notdef.md) | the `.notdef` check and notice |
| [topics/names-unicode.md](topics/names-unicode.md) | glyph creation, names, Unicode |
| [topics/geometry.md](topics/geometry.md) | width, sidebearings, polygons, curves, layer guard, v8 live record; research: [archive/geometry-research.md](archive/geometry-research.md) |
| [topics/fonts-and-sync.md](topics/fonts-and-sync.md) | new fonts, unsynced layers, guard, auto sync, GUI refresh; research: [archive/fonts-and-sync-research.md](archive/fonts-and-sync-research.md) |
| [topics/opentype.md](topics/opentype.md) | the OpenType feature code and classes: what FontLab gives, how `get_opentype_features` reads it |
| [topics/kerning.md](topics/kerning.md) | how kerning is read and written; the research behind it is in [archive/kerning-research.md](archive/kerning-research.md) |
| [topics/masters.md](topics/masters.md) | fonts with several masters: which layer the tools use, what a write changes, and where replies and checks fall short (MM, live); research: [archive/masters-research.md](archive/masters-research.md) |
| [topics/masters-all-at-once.md](topics/masters-all-at-once.md) | `all_masters`: one edit on every master in one call, what it refuses, what it does not know |
| [topics/spacing.md](topics/spacing.md) | `measure_pair_spacing`: how a pair is measured, the suggested kerning, the default depth and its benchmark (PS, live); research for a kerning scan, collisions and pictures (R1–R6); the built scans, `scan_kerning_collisions` and `find_forgotten_kerning` |
| [topics/kerning-research.md](topics/kerning-research.md) | proposing kerning: offline research on installed fonts (its rounds and predictions), live reads (3100, 3102–3106), the accent rule; design (a), the suggestion, built (server 0.126) |
| [scripts/kerning-research/README.md](../scripts/kerning-research/README.md) | how to rerun the kerning research scripts; not part of the product |
| [topics/drawing-problems.md](topics/drawing-problems.md) | `find_drawing_problems`: its rules, the scan of installed fonts behind them, what was checked; [how to rerun the scan](../scripts/drawing-problems-research/README.md) |
| [topics/accented-letters.md](topics/accented-letters.md) | `build_accented_letters`: how it places an accent or borrows one, the offline research behind it, FontLab's own placement; [how to rerun it](../scripts/accent-research/README.md) |
| [topics/missing-glyphs.md](topics/missing-glyphs.md) | drawing missing glyphs as the designer would: the research, what was dropped, the planned design; nothing built; [how to rerun it](../scripts/missing-glyph-research/README.md) |
| [topics/refusals.md](topics/refusals.md) | every case a tool refuses or no tool supports yet: which tools refuse it, which handle it, what would lift it |
| [topics/font-actions.md](topics/font-actions.md) | `remove_overlaps`, `adjust_stems` and `components_to_outlines`: FontLab's own actions, how they are previewed and carried out, the research behind them |
| [topics/transforms-and-undo.md](topics/transforms-and-undo.md) | expanding an element transform (GUI and API, rounding), FontLab's history states, Edit > Undo and Redo of the tools' edits, `restore_lost_work`; what FontLab's own transforms do to a whole glyph; the tools for transforms, many glyphs and anchors |
| [tests/README.md](../tests/README.md) | the test harnesses (kept in `tests/` by decision) |
| `local/LOCAL-MACHINE.md` (not in the repository) | this computer's facts: FontLab version, Demo mode, test files |

## Archive

[archive/](archive/README.md) holds snapshots and retired material; its README says what belongs there and how to move something in. Each archive file records, with dates, what was moved there and when.
- [archive/milestone-summary-v11.md](archive/milestone-summary-v11.md): the last chat-era hand-off (listener 0.95 / server 0.31, 2026-10-27), unchanged except for personal details.
- [archive/scenarios-checklist-v11.md](archive/scenarios-checklist-v11.md): the full 80-row scenario matrix of v11 with its DONE rows and evidence, verbatim.
- [archive/CHECKLIST-closed-rows.md](archive/CHECKLIST-closed-rows.md): checklist rows closed since v11, with dates and tests, and open rows as they stood before a trim.
- [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md): superseded decisions, entries moved or merged out of DECISIONS.md that are still in force, and the budget history.
- [archive/WATCH-POINTS-settled.md](archive/WATCH-POINTS-settled.md): watch points settled or dropped, one line each.
- [archive/refusals-retired-rows.md](archive/refusals-retired-rows.md): rows of the refusal register that no tool refuses any more, with dates and the run that closed them.
- [archive/CURRENT-STATUS-resume-2026-11-10.md](archive/CURRENT-STATUS-resume-2026-11-10.md): text moved out of CURRENT-STATUS.md: finished "Resume here" items, earlier "Last verified" lines and, since 2026-12-16, the test-number list.
- [archive/MAC-SESSION-PLAN-visit-2026-11-30.md](archive/MAC-SESSION-PLAN-visit-2026-11-30.md): the plan of the Mac visit (MC 3000–3084, 2026-11-30 to 2026-12-01), archived on 2026-12-03 with its progress line.
- [archive/DL4-PLAN-rounds-2026-12-04.md](archive/DL4-PLAN-rounds-2026-12-04.md): the plan of the DL4 research rounds (listener 0.229, 2328–2407), archived on 2026-12-04 with a note of what ran.
- [archive/MR10-PLAN-run-2026-12-05.md](archive/MR10-PLAN-run-2026-12-05.md): the plan of MR10, writing to a master that is not current (listener 0.231; run 2431–2435, then again as 2456–2479 on 0.232), archived on 2026-12-05 with a note of what ran.
- [archive/MP1-PLAN-runs-2026-12-07.md](archive/MP1-PLAN-runs-2026-12-07.md): the plans of MP1, MP2 and MP3, the live runs of the `master` parameter (2514–2624), archived on 2026-12-07 with a note of what ran.
- [archive/ROADMAP-finished-items.md](archive/ROADMAP-finished-items.md): finished ROADMAP items moved word for word: P0.3's design record and P0.4 (2026-12-03).
- [archive/kerning-research.md](archive/kerning-research.md), [archive/server-and-endpoints-research.md](archive/server-and-endpoints-research.md), [archive/fonts-and-sync-research.md](archive/fonts-and-sync-research.md), [archive/reading-research.md](archive/reading-research.md), [archive/geometry-research.md](archive/geometry-research.md): the research record moved word for word on 2026-11-26 out of the topic file it belongs to (`topics/kerning.md` for `kerning-research.md`, not `topics/kerning-research.md`), under its section numbers.
- [archive/masters-research.md](archive/masters-research.md): sections 8 and 10 of `topics/masters.md`, moved word for word on 2026-12-24.
- [archive/WHAT-WORKS-and-others-full-texts-2026-12-23.md](archive/WHAT-WORKS-and-others-full-texts-2026-12-23.md): passages of WHAT-WORKS.md, FONTLAB-API-RULES.md and mental-model/README.md as they stood before the tidy-up of 2026-12-23, and texts and old version-table rows of WHAT-WORKS.md moved on 2026-12-24.
- [archive/listener-history-to-v0.95.md](archive/listener-history-to-v0.95.md) and [archive/server-history-to-v0.31.md](archive/server-history-to-v0.31.md): the old module docstrings with the full version history.

## Where the sections of milestone summary v11 went

Older notes refer to sections by number ("section 8p"). The linked files keep those numbers as headings.

| v11 section | Live file |
|---|---|
| header (status, what changed v8–v11) | CURRENT-STATUS, DECISIONS, WATCH-POINTS; history only in the archive |
| §0 design rule | PROJECT |
| §1 architecture | ARCHITECTURE; operational part in RUNBOOK |
| §2, §3 | topics/server-and-endpoints |
| §4, §5, §6, §8e, §8i, §8n | topics/reading |
| §7 | topics/notdef |
| §8 | topics/names-unicode |
| §8b, §8c, §8d, §8g, §8h, §8j | topics/geometry |
| §8k, §8l, §8m, §8o, §8f | topics/fonts-and-sync |
| §8p | topics/kerning |
| §9, §10 | FONTLAB-API-RULES |
| §11, §14 work items | ROADMAP |
| §12 | AGENTS (agreements), LESSONS (incidents), DECISIONS |
| §13, Appendix A | RUNBOOK |
| §14 K- and T-series | LIVE-TESTS |
| §15 hand-off | replaced by the session procedure in AGENTS; archive only |
