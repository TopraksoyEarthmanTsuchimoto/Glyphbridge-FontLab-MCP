# Architecture

## Two processes, one local link

```
AI app (Claude Desktop, Claude Code, ChatGPT Desktop, Antigravity, …)
   │ MCP over stdio
glyphbridge_mcp_server.py      own venv, normal Python, MCP SDK v2 (mcp 2.2.0)
   │ HTTP + JSON, 127.0.0.1:8765 only
glyphbridge_fontlab_mcp_listener.py   inside FontLab 8 (embedded Python 3.11.3 in 8.9.5 on Windows, test 2045)
   │ FontLab Python API (legacy fgFont/fgGlyph + modern flGlyph/flLayer)
FontLab 8
```

1. **Listener** (`glyphbridge_fontlab_mcp_listener.py`, `VERSION` in the file). After FontLab opens it is started from FontLab's Scripting panel, or by itself 3 s after FontLab starts when its automatic start is on (0.244); once running, it restarts itself on `/restart` (0.235) and stops on `/shutdown` ([RUNBOOK.md](RUNBOOK.md)). It reports **raw FontLab facts only** and does not speak MCP.
   - FontLab gives background threads no CPU while it idles, so a `QTimer` polls a non-blocking socket every 25 ms on the main thread. Every `fontlab` call therefore runs on FontLab's main thread, and a long request keeps FontLab busy.
   - It imports `QMessageBox` from `PythonQt.QtGui`, falling back to `PythonQt.QtWidgets`.
   - While a FontLab dialog it opened is waiting for a click, nothing else is served, and other calls time out (live-verified).
   - It prints one short line per change, and a summary of reads, in FontLab's OUTPUT panel (written straight into its text box when started by itself, 0.244), built only from each request and its reply, naming the client that sent it and, once per new client, the program that started the server: [topics/server-and-endpoints.md](topics/server-and-endpoints.md) §4.
2. **Server** (`glyphbridge_mcp_server.py`, `SERVER_VERSION` in the file). A normal MCP server, launched over stdio by the AI app. It **never imports `fontlab`**. All interpretation lives here: curve rebuild, transform maths, verification, name rules, Unicode instructions, save-policy bookkeeping, and the `agent_instruction` texts.
   - `MIN_LISTENER_VERSION` is `(0, 82)`. Newer tools check the listener version they need before sending anything.
   - Request timeout: 5 s by default, longer for kerning reads and for dialogs that wait for a click.
   - Every request carries the app's own name and, read once at startup from the operating system, the file name of the program that started the server (`X-Glyphbridge-Client`, `X-Glyphbridge-Launcher`; v0.34, v0.35 / v0.36).
   - **Font headers.** Every listener reply that used a font names it in three headers: family and style, a short hash of its path, and the number of open fonts (`X-Glyphbridge-Font`, `-Font-Key`, `-Fonts-Open`; v0.113 / v0.38). The server adds `font` and `fonts_open` to each tool reply, and `font_note` when several fonts are open or the font in front changed. These headers never carry the path; `fontlab_status` and `get_current_font` do report it (test 273).
   - **Master headers** (listener 0.224 / server 0.100): a reply that read a master names it (`X-Glyphbridge-Master`, `-Masters`, and `-Master-Aligned`, `-Master-Layers` for glyphs aligned or given layers); the server adds `master`, `master_count` and, when it matters, `master_note` ([topics/masters.md](topics/masters.md) §7).
   - **Master check** (listener 0.225 / server 0.101): each tool call sends the masters already named to the agent (`X-Glyphbridge-Expect-Master`), and a write on such a font is refused once, with nothing changed, until FontLab's current master is among them ([topics/server-and-endpoints.md](topics/server-and-endpoints.md)).
   - **`master` parameter** (listener 0.233 / server 0.105): forty-seven tools (the two for missing letters since 0.205, nine of them since 0.279 / 0.141, `add_component` since 0.288 / 0.145, `remove_component` and `expand_transformation` since 0.290 / 0.146, the kerning group tools and `remove_kerning` since 0.292 / 0.147, six reading tools since server 0.155–0.172, `transform_glyph`, `shift_points` since server 0.189, `find_forgotten_kerning` since 0.193) send it in `X-Glyphbridge-Target-Master` to their routes only; `remove_overlaps` and `adjust_stems` (0.195) name it in the request. That master is used for the call and the master check is skipped; a write to a non-current master switches no layer (0.239 / 0.109) ([topics/masters.md](topics/masters.md) §7, §11).
   - **Masters that stop matching** (listener 0.294 / server 0.148): a structural edit on a font with several masters is compared with the other masters, before and after ([topics/masters.md](topics/masters.md) §21).
   - **One edit on every master** (`all_masters`, listener 0.297 / server 0.149; six more since 0.301 / 0.151, `transform_glyph`, `edit_anchors`, `copy_outline`): sixteen tools, all or nothing before the first change ([topics/masters-all-at-once.md](topics/masters-all-at-once.md)); `remove_overlaps` takes it too, but leaves out what it cannot clean and goes on.
   - Change log (listener 0.204 / server 0.85): each write carries a request ID and every request the server process's ID (`X-Glyphbridge-Request-Id`, `-Server-Run`); every reply names the listener run (`X-Glyphbridge-Run`). The listener logs what it executed; `finish_changes` compares that log with the server's own count: [topics/server-and-endpoints.md](topics/server-and-endpoints.md) §2.

Effect of the split: the AI app starts the server in its own Python with its own libraries. FontLab access stays in one small HTTP surface, so every FontLab call is easy to audit and can be tested with stubs.

## FontLab's two APIs and how Glyphbridge uses them

- **Legacy** objects (`fgFont`, `fgGlyph`, `fgLayer`) list glyphs, names, Unicode values and margins. They also provide `font.update()`.
- **Modern** objects (`flGlyph`, `flLayer`, `flShape`, `flPackage`) give the real element transforms, the drawing calls (`addContour`/`addShape`), `setSB` and `advanceWidth`, and the sync call `fontlab.Update(flGlyph)`.
- The bridge `fontlab.flGlyph(fgGlyph, fgFont)` leaks one native reference per construction. The listener therefore caches one wrapper per glyph and validates it before reuse, except where the legacy glyph id reads 0 (macOS, listener 0.226; Mac fork 0.223): there it builds one on each use: [topics/reading.md](topics/reading.md) §6.
- **Writes** go through the modern API. Right after each one the listener calls `Update(<flGlyph>)` (auto sync), so the legacy view catches up. A verified, synced glyph write also tells FontLab it changed (`notifyChangesApplied`), so FontLab asks to save on close; a verified delete does the same through one surviving glyph, and a kerning write that changed an entry through a glyph of a changed pair; such a kerning write also asks FontLab to refresh its KERNING panel (`notifyPackageContentUpdated`). A guard skips the legacy `font.update()` while any changed glyph might still be unsynced, because that call can throw unsynced work away: [topics/fonts-and-sync.md](topics/fonts-and-sync.md).
- **Reads** of a glyph with modern nodes use the modern layer only (listener 0.120): touching the legacy layer of a Power Brush glyph lets the next `font.update()` flatten it (F1, [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8l). Glyphs without modern nodes are read from the legacy layer, cross-checked with the modern margins: [topics/reading.md](topics/reading.md). The PostScript names come from the font package, where FontLab keeps what Font Info shows; the legacy `font.info` can disagree (listener 0.118, [topics/fonts-and-sync.md](topics/fonts-and-sync.md)); units per em and the vertical metrics too, for FontLab's current master (0.311).
- **Modern first** (2026-11-04, [DECISIONS.md](DECISIONS.md)): a legacy call is used only where the modern one is missing or proven worse. The legacy calls still in use, and why, are listed in [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §10; replacing them is goal 6 in [PROJECT.md](PROJECT.md).
- Some FontLab objects crash FontLab natively when used the wrong way, for example indexing a native object. Those rules are in [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md).

## Verification model

Each outline reply carries a status:
- `verified`: real transforms applied, and FontLab's bounding box and margins are reproduced within 0.05 (margins without the accents FontLab leaves out of them, server 0.153). On the modern route the vertical extent is checked against FontLab's own ink box, `inkBox()` (`y_extent_checked`, listener 0.121 / server 0.43).
- `calibrated`: transforms estimated from the bounding box.
- `unverified`: the coordinates are raw, and the reply says which coordinate space they are in.

On a glyph with components (server 0.50; since listener 0.286 / server 0.143 by the source's nodes, not only its box), an outer box that fits with and without the transforms is settled element by element (`element_boxes_checked`), and a component found behind its source makes the read `unverified` (`source_in_step`): [topics/reading.md](topics/reading.md).

Every write is reported as successful only after a re-read agrees. Drawings are compared node by node (`nodes_match`). Details: [topics/reading.md](topics/reading.md) §4 and [topics/geometry.md](topics/geometry.md).

## Tools (server) and routes (listener)

| Area | Tools | Listener routes | Details |
|---|---|---|---|
| status, font | `fontlab_status`, `get_current_font`, `get_font_info` ([reading](topics/reading.md)), `list_glyphs` | `/health`, `/version`, `/font/current`, `/font/info`, `/font/glyphs` | [server-and-endpoints](topics/server-and-endpoints.md) |
| new font | `create_font` | POST `/font/create` | [server-and-endpoints](topics/server-and-endpoints.md), [fonts-and-sync](topics/fonts-and-sync.md) §8k |
| reading | `get_glyph_table` (the whole font), `find_characters` (from its route), `get_compact_outlines` (several glyphs, from the outline route), `compare_masters` (the whole font, [masters](topics/masters.md) §22), `find_drawing_problems` ([drawing-problems](topics/drawing-problems.md)), `get_anchors_and_guides`, `get_opentype_features` (the whole font, [opentype](topics/opentype.md)), `get_design_measurements` (computed from the routes for the table, the font and the outline), `get_glyph_outline`, `get_glyph_width`, `get_glyph_sidebearings` | `/glyph/table`, `/glyph/masters`, `/glyph/drawing`, `/glyph/anchors`, `/font/features`, `/glyph/outline`, `/glyph/width`, `/glyph/sidebearings` | [reading](topics/reading.md) |
| `.notdef` | `check_notdef` (+ automatic checks) | `/font/notdef`, `/font/notdef/warn` | [notdef](topics/notdef.md) |
| names, Unicode | `create_glyph`, `delete_glyph`, `check_glyph_unicode`, `set_glyph_unicode` | `/glyph/create`, `/glyph/delete`, `/glyph/unicode` | [names-unicode](topics/names-unicode.md) |
| geometry | `set_glyph_width`, `set_glyph_sidebearings`, `draw_polygon`, `draw_path`, `move_nodes`, `add_contours`, `remove_contours` (a Yes/No in FontLab), `reverse_contours`, `set_start_point`, `insert_nodes`, `remove_nodes`, `convert_segments`, `set_smooth`, `replace_contours`, `transform_glyph`, `shift_points`, `edit_glyphs` (many glyphs, POST `/glyphs/edit`; `keep_spacing` also writes kerning, [kerning](topics/kerning.md) §21), `edit_anchors` (POST `/glyph/anchors/edit`), `copy_outline` (POST `/glyph/copy`) ([transforms-and-undo](topics/transforms-and-undo.md) §7–12) | `/glyph/width`, `/glyph/sidebearings`, `/glyph/polygon`, `/glyph/path`, `/glyph/move`, POST `/glyph/contours/add`, POST `/glyph/contours/remove`, POST `/glyph/contours/reverse`, POST `/glyph/contours/start`, POST `/glyph/nodes/insert`, POST `/glyph/nodes/remove`, POST `/glyph/nodes/convert`, POST `/glyph/nodes/smooth`, POST `/glyph/contours/replace`, POST `/glyph/transform`, POST `/glyphs/components/move` | [geometry](topics/geometry.md) |
| components | `add_component`, `remove_component` | POST `/glyph/component`, POST `/glyph/component/remove` | [reading](topics/reading.md) |
| accented letters | `build_accented_letters` (the server plans and draws, the listener builds the list; server 0.186, two accents 0.194) | GET `/glyph/table`, `/glyph/anchors`, `/glyph/drawing`, POST `/glyphs/build` | [accented-letters](topics/accented-letters.md) |
| FontLab's actions | `remove_overlaps`, `adjust_stems`, `components_to_outlines` | POST `/glyphs/actions` | [font-actions](topics/font-actions.md) |
| missing letters | `study_typeface`, `preview_new_glyph` (read only; pictures drawn by the server; 0.205) | GET `/glyph/table`, `/glyph/drawing`, `/font/current` | [missing-glyphs](topics/missing-glyphs.md) |
| lost work | `restore_lost_work` (the listener remembers added glyphs, kerning and groups, and says `lost_work` in any reply; server 0.200) | POST `/font/restore` | [transforms-and-undo](topics/transforms-and-undo.md) §15 |
| kerning | `get_kerning`, `set_kerning`, `get_kerning_groups`, `remove_kerning`; class sides `@name` in both writes; `rename_kerning_group`, `remove_kerning_group` (a Yes/No in FontLab), `create_kerning_group`, `change_kerning_group_members` | GET/POST `/kerning/pairs`, POST `/kerning/set`, GET/POST `/kerning/groups`, POST `/kerning/remove`, POST `/kerning/group/rename`, POST `/kerning/group/remove`, POST `/kerning/group/create`, POST `/kerning/group/members`; `@name` sides on both (the current or named master's table of the font in front; with several fonts open, matched by the font's id, else by path) | [kerning](topics/kerning.md) |
| picture | `preview_edit` (an outline edit as it would turn out, POST `/glyph/preview`; server 0.185, [geometry](topics/geometry.md)); `render_glyph_shape` (one glyph large, from the outline route; server 0.172, [reading](topics/reading.md)); `render_glyph_line` (reads only; a PNG of a line of glyphs drawn by the server from the outlines, the widths and the kerning, 'what if' values drawn only; server 0.117) | GET `/glyph/outline`, GET `/glyph/width`, POST `/kerning/pairs` | [spacing](topics/spacing.md) §8 |
| spacing | `measure_pair_spacing` (reads only; the gaps, the depth-limited mean and the suggested kerning computed by the server, server 0.114; default depth 12.5 % since 0.116; the suggestion rests on the smallest gaps since 0.126) | GET `/glyph/outline`, POST `/kerning/pairs` | [spacing](topics/spacing.md) |
| collisions | `scan_kerning_collisions` (reads only; every pair of a glyph set checked for a clash at its current kerning, ranked by letter-pair frequency per language, at most 50 flags a reply with a picture; server 0.119–0.120); `mark_intended_collisions` (marks kept in the font's `packageLib`; 0.120 / listener 0.246) | GET `/glyph/outline`, POST `/kerning/pairs`, GET/POST `/font/intended-collisions` | [spacing](topics/spacing.md) §9–10 |
| forgotten kerning | `find_forgotten_kerning` (reads only; server 0.193) | GET `/glyph/table`, GET `/glyph/outline`, POST `/kerning/pairs` | [spacing](topics/spacing.md) §11 |
| transforms | `expand_transformation` (preview first, the person's yes in chat; the recursive change mark) | POST `/glyph/expand` | [transforms-and-undo](topics/transforms-and-undo.md) |
| listener start | `set_listener_starts_with_fontlab` (a Yes/No in FontLab; the same setting as a Scripts-menu file) | GET/POST `/listener/starts-with-fontlab` | [server-and-endpoints](topics/server-and-endpoints.md) |
| save policy | `finish_changes` | POST `/changes` (the change log, read only; also for `fontlab_status`) | [server-and-endpoints](topics/server-and-endpoints.md) §2 |
| listener control | none | `/restart`, `/shutdown` | [RUNBOOK](RUNBOOK.md), [server-and-endpoints](topics/server-and-endpoints.md) |
| research | none | `/debug/...` probes, gated by `go=yes` where they change anything; also `/glyph/nodes` and `/font/nonempty`, which no tool calls | [server-and-endpoints](topics/server-and-endpoints.md) §3 |

Which version brought each tool and feature: [WHAT-WORKS.md](WHAT-WORKS.md); what each release changed: [CHANGELOG.md](CHANGELOG.md).

**Confirmation and gating:**
- `delete_glyph`, `remove_kerning_group`, `remove_contours` and `set_listener_starts_with_fontlab` ask a Yes/No question in FontLab.
- Reversible value writes are not gated, nor is `create_font`, which changes nothing that exists.
- Probes that construct objects or change UI state need `go=yes`.
- Environment switches: `GLYPHBRIDGE_PORT`, `GLYPHBRIDGE_MODERN`, `GLYPHBRIDGE_NOTDEF_WARN`.

## Repository layout

```
README.md, LICENSE, AGENTS.md, CLAUDE.md, CODEX.md, GEMINI.md, .mcp.json, .gitattributes, .gitignore
glyphbridge_mcp_server.py, glyphbridge_fontlab_mcp_listener.py   (root: tests read them from here)
Glyphbridge - start listener automatically every time FontLab starts (toggle on-off).py   (Scripts-menu file, 0.244)
install.py      the installer (v1.0.2; ROADMAP P8)
glyphbridge_letter_pairs.json   letter-pair counts the scan ranks by (scripts/build_letter_pairs.py; server 0.120)
tests/          run_all.py, five harnesses, expected_*.txt, README.md
scripts/        capture-fontlab.ps1, fontlab-window.ps1 (Windows; RUNBOOK.md), build_letter_pairs.py,
                kerning-research/, drawing-problems-research/, accent-research/,
                missing-glyph-research/ (research only)
icons/          the logo and LOGO.md
mental-model/   all other documentation (map: MARKDOWN-MAP.md)
venv/           local only, ignored by git
```

The FontLab-side copy of the listener lives in FontLab's user Scripts folder: `~/Documents/FontLab/FontLab 8/Scripts/` on Windows, `~/Library/Application Support/FontLab/FontLab 8/Scripts/` on macOS (MC 3000). `run_all.py` warns when it differs from the repository copy.

## Tests

- **The harnesses are print-based.** Each one runs the real scripts against stub `fontlab` / MCP modules and compares its output line by line with `expected_*.txt`. A change shows up as a diff, which is reviewed before `--update`.
- **Spy fakes and a static scan** guard the forbidden calls: no save, no whole-table kerning reads, no native subscripting.
- **Mutation testing:** new guard paths are mutation-tested. One asserted mutation at a time is applied to a throwaway copy, and the suite must fail. The runners are not committed.
- **Live tests** in FontLab are separate and recorded in [LIVE-TESTS.md](LIVE-TESTS.md) and [CHECKLIST.md](CHECKLIST.md).
