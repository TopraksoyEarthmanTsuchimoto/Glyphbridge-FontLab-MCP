# Scenario checklist (open rows)

Goal: an agent reads *any* glyph accurately and writes only what it can verify. A scenario counts as supported only when the tool's answer matches FontLab's own numbers. Until then the tool must say `unverified`, never guess.

This list holds the **open** scenarios only. Row numbers are those of the v11 matrix: the full matrix, including every DONE row and its evidence, is [archive/scenarios-checklist-v11.md](archive/scenarios-checklist-v11.md). When a row is proven, record the evidence in the topic file, delete the row here, and log the date in [archive/CHECKLIST-closed-rows.md](archive/CHECKLIST-closed-rows.md).

Status words: TODO, not started; PARTLY, some cases proven live and the rest named; stub-only, tested without FontLab only; optional and POSTPONED, by the user's decision. New rows since v11 are numbered from 81.

## How to test a scenario

1. Build a small reference glyph in a disposable font (Font > New Glyph… > Create Blank).
2. In FontLab, note 2–3 node readouts, the transform bar values and LSB/RSB.
3. Run `.\venv\Scripts\python.exe glyphbridge_mcp_server.py --check --outline NAME` and compare.
4. Add the captured case to `tests/` and record the result. Do not save after a live write test unless that save test was agreed ([DECISIONS.md](DECISIONS.md)); otherwise quit FontLab without saving.

## Kerning

Reading: none open, the K-series is done ([LIVE-TESTS.md](LIVE-TESTS.md)).

| # | Scenario | Status |
|---|---|---|
| 81 | Write a kerning pair (KW) | PARTLY: glyph : glyph pairs set, re-read and saved (544–577); marked, so FontLab asks on close, since 0.134 / 0.54 (718–721); shown in the KERNING panel at once since 0.136 / 0.56 (738–748); Edit > Undo does not cover it (563). Open: the panel refresh on a font with thousands of pairs (untimed), an exception over a class on a real font, writes with several saved fonts, multi-master beyond one pair written with `master` (MP3 2615–2620) ([topics/kerning.md](topics/kerning.md) §13, §14) |
| 86 | Remove glyph : glyph kerning pairs (`remove_kerning`) | PARTLY: the research probe removed a pair in both forms and an exception over a class (KD 1381–1390, KDC 1391–1397); the product tool (listener 0.192 / server 0.76) live RK 1398–1402: an exception over a class with its class value again, two no-entry cases, the panel at once. Open: the save question for a removal alone, Edit > Undo, other masters and several fonts ([topics/kerning.md](topics/kerning.md) §16) |
| 87 | Write and remove class kerning entries | PARTLY: by probe (listener 0.193), each kind set, applied on screen, and removed (CW 1409–1417); the product tools (0.194 / 0.78) live CK 1420–1432a. Open: the mark for a class write alone, Edit > Undo, other masters, several fonts ([topics/kerning.md](topics/kerning.md) §17) |
| 88 | Rename and remove kerning groups (`rename_kerning_group`, `remove_kerning_group`) | PARTLY: by probe (listener 0.199, GE–GK 1505–1545); the product tools (0.200 / 0.82) live GT 1546–1576: renames, removals with `keep` and `delete`, a No, the refusals, the panels at once. Open: the save question for a group edit alone (Demo mode), Edit > Undo, a Kerning both group, other masters, a saved font beside others ([topics/kerning.md](topics/kerning.md) §19) |
| 96 | Create kerning groups and change their members (`create_kerning_group`, `change_kerning_group_members`) | PARTLY: by probe (listener 0.247, 2938–2953) and FontLab's GUI (2956–2959); the tools (0.248 / 0.123) as a script, V248 2960–2969: create, add, move, keep, both refusals; their OUTPUT lines (2975); a both group by probe (2970–2975); through MCP in Claude Code, a both group included (MT 2976–2987); the catch-up check reads an added glyph since 0.249 (V249 2988–2990). Open: the Claude Desktop chat, an empty member list (gated probe), the save question for a group edit alone (Demo mode), Edit > Undo, other masters |

## Sync, fonts and agent level

| # | Scenario | Status |
|---|---|---|
| 53 | Auto sync not yet proven for: multi-layer (11), quadratic (43), big glyphs (42) | PARTLY |
| 57 | No font open: every route answers `open: false` (`CountFonts()`, listener 0.105) | PARTLY: every read route proven, after closing the only font (227) and in a freshly started FontLab (244); writes with no font open: one create refused (227), the rest stub-only (T12) |
| 63 | Several fonts open: which one the tools address | PARTLY: with two fonts every tool but `move_nodes` follows the font in front, and every reply names it; a new font's first glyph gets its layer beside another font since 0.150 (evidence and the list: [topics/fonts-and-sync.md](topics/fonts-and-sync.md)). Open: two unsaved fonts with the same name (322–324, 832–835; the change reports tell them apart since server 0.97, FC 1945–1951, but a switch between them is not noticed); with three fonts, `draw_path`, the later tools but `create_font`, `get_kerning` and the reads other than `list_glyphs` and `get_glyph_width` (317–331); a switch during one call; `construct_named&mark=yes` beside two fonts marked only the new font (914) |
| 62 | Modern glyph creation without `font.update()` | TODO, low priority (T6) |
| 22 | Layer-name derivation when glyphs disagree, or when none has a layer | stub-only |
| 91 | Start the listener automatically every time FontLab starts (P7) | PARTLY: built and run live on Windows, from the Scripts menu and through the tool (listener 0.244 / server 0.113, 2805–2826; [WHAT-WORKS.md](WHAT-WORKS.md)). Open: macOS |
| 92 | Installer v1.0 (P8) | PARTLY: stub-tested; on Windows a dry run, a run on copies of the configs a real refusal of a running app, GitHub's ZIP and a fresh venv from it (INS 2827–2833; 1.0.1's output order 2833). Open: a write to a live config (Grok Build), macOS, a first install on a clean account |
| 93 | Measure a pair and suggest kerning (`measure_pair_spacing`) | PARTLY: server 0.114–0.116 run live PS 2834–2851 and V116 2862, one run each: straight and cubic pairs as predicted, two masters, Arial's quadratic outlines; default depth 12.5 % since 0.116 ([topics/spacing.md](topics/spacing.md)). Text mode run live (2886c); 0.118's collision sentence followed in Claude Desktop's chat (2889). Open: components on the modern route, a composite refused on the older route, an italic font (its profile check passed on all of Arial Italic's letters, through the scan's code, R5 2891), tuning on more fonts |
| 94 | Draw a line of glyphs as a picture (`render_glyph_line`) | PARTLY: server 0.117 stub-tested and run as a script, byte-identical to R4 (2885); in a new Claude Code session the agent received it and the person saw it in the Code tab (2887, 2887b, Gabriola); in Claude Desktop's chat it shows inside the tool result (2886; the clash not described unasked). ChatGPT Desktop keeps a tool's picture in a folded tool-result card (the scan's, 2932–2935; this tool not run there). With 0.122's `picture_note`, ChatGPT pointed to the pictures in the scan result, unasked, but did not say the card is folded (2936). Open: other AI apps, several masters, a composite on the modern route |
| 95 | Scan a glyph set for collisions (`scan_kerning_collisions`) | PARTLY: server 0.119 stub-tested and run as a script on six installed fonts (R5 2890–2896, V119 2897–2901), on the current master and a named one ([topics/spacing.md](topics/spacing.md) §9). Ranking by language and intended marks (server 0.120 / listener 0.246) run as a script, V120 2916–2921. Run in ChatGPT Desktop's Work mode, with marks and an unmark (CG 2926–2935); FontLab's save question after a mark alone held (SQ 2923–2925). Open: other AI apps' chats, a composite on the older route, a set near 300 glyphs, the marks on several masters and across File > Save |

## Reading gaps

| # | Scenario | Status |
|---|---|---|
| 8, 49 | Component (composite) glyphs | PARTLY (P1.1), one master: one or two components and a shared source read correctly (606–636), labelled with the source since 0.128 / 0.49; an accent inside its base `verified` element by element and one behind its source `unverified` since 0.130 / 0.50 (651–653). Open: other masters ([topics/reading.md](topics/reading.md)) |
| 9 | Element reference | TODO |
| 10 | Component with its own transform | PARTLY: offset (608) and horizontal scale with offset (611, 656); rotation 90° and 30°, a rectangle and a curve (768–771); slant, mirroring, vertical scale TODO |
| 11 | Multiple layers or masters | PARTLY (T7): two masters, straight contours, MM 2046–2062: reads and writes use the current master's layer; each write changed that master only; the gaps (no master named, not synced, no layer for a new glyph) are in [topics/masters.md](topics/masters.md). design d's first build run live MM2 2149–2184 ([topics/masters.md](topics/masters.md) §7); the master check before a write run live MM3 2185–2219 (listener 0.228). Curves and components run once (MM4 2747–2766). Open: the `remove_*` tools (`delete_glyph` and `set_glyph_unicode` run once, DU 2697–2714), `expand_transformation`; three masters; extra layers that are not masters (a glyph opened in the glyph window holds a service layer `#instance`, FI 2480–2488; none on one master, IN1 2509); a write to a master that is not current (by probe, the MR10 repeat 2456–2479; built in 0.233 / 0.105, run live MP1–MP3 2514–2624; the outline read checks that layer since 0.236 / 0.108 (V236); since 0.239 / 0.109 such a write switches no layer and left FontLab's master, the selected glyph included (NW 2670–2689)) |
| 12c, 12d, 12e | Rotation, mirroring, combined transform on real data | PARTLY: rotation of components `verified` (768–771); mirroring and a combined transform TODO (T11), simulated only |
| 13 | Two elements with different transforms | PARTLY: two components, one with an offset and one without (631, 633, 636), one rotated and one not (771); two different non-identity transforms TODO |
| 14 | Power Brush glyph with an element transform | PARTLY: an offset (dx −142, set by `setSB`) read `verified`, FontLab's Elements panel Δ=(-142,0) (T4, 145g, 260), and on the modern route (515); scale and rotation not tested |
| 6, 50 | Open contours, read | PARTLY: server 0.46 reads them from the modern layer, live `verified` for a straight and a cubic open contour drawn in FontLab's GUI (584, 585; [topics/reading.md](topics/reading.md) §8e); open: a quadratic open contour (stub only), the legacy route |
| 15, 40, 51 | A real designed letter (Arial `O`, `S`, `g`, `eacute`), read-only | TODO (P1.5), under about 150 nodes each |
| 4 | Back To PS Curves round trip | TODO |
| 5 | The "To Line" route itself (straight polygons already read back) | PARTLY |
| 16 | Other empty glyphs (e.g. `space`): zero layers like `.notdef`? | PARTLY: Arial's `space` has one empty layer (`Regular`, 0 nodes), unlike the layerless `.notdef` of a File > New Font font; API and Layers panel agree (1405–1408, one run). A glyph made with Font > New Glyph… > Create Blank has a modern layer, width 500 (1471–1473, one run). Times New Roman's `space` also has one empty `Regular` layer (0 contours and nodes; SP 1726–1727, one run; [topics/notdef.md](topics/notdef.md)). Open: other imported fonts |
| 18 | `.notdef` remainders: explicit `check_notdef` through Claude, a drawn `.notdef`, a missing `.notdef` | PARTLY: a drawn `.notdef`: `draw_path`, 3 contours, layer created, verified (926, one run); `check_notdef` through Claude Code (SD 1602). Open: a missing `.notdef`, not run |

## Writing gaps

| # | Scenario | Status |
|---|---|---|
| 28 | Draw an open contour | PARTLY: `draw_path` with `"closed": false` (listener 0.126 / server 0.47) draws open straight and cubic contours, alone or with closed ones, `verified` (586–603); unchanged after a save and reopen (755–764); FontLab's export drops them silently (779–791). Open: quadratic, other export settings ([topics/geometry.md](topics/geometry.md) §8g) |
| 82 | `create_glyph` in a font with components, then Add Component on the new glyph | PARTLY: FontLab crashes on a glyph with no layer (612–618); fixed for one master in 0.127 / 0.48 (620, 767: two runs); `layer_note` seen live (691a); open: multi-master (`create_glyph` gives a layer per master since 0.224, 2161–2163; Add Component never tried on such a glyph; [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §9) |
| 83 | Edit a component's source: do the glyphs using it follow? | PARTLY: GUI edits yes (639, 643, 652, 655); `set_glyph_sidebearings` one of five (638, 638b, 640, 648, 653); a missed glyph reads `unverified` since 0.130 / 0.50 (651, 653; [topics/reading.md](topics/reading.md)). Open: whether the other tool edits of the source reach it (`move_nodes`, drawing) |
| 85 | Place and remove components by tool (P2.7) | PARTLY, one master: `add_component` into an empty and a non-empty target, single and list forms, and `remove_component` are live-proven (AC, AC2, RC, TL, NB–NB3; [WHAT-WORKS.md](WHAT-WORKS.md)). Open: its auto-layer refusal live, its restore after a failure, other transforms, other masters; two recipe-built components became contours unexplained (1059) ([topics/reading.md](topics/reading.md)) |
| 30 | Several separate shapes in one glyph | PARTLY (P2.2): built in listener 0.215 / server 0.94, run live MS 1857–1895 (straight contours, one master): the three edit tools on a plain shape beside a component moved by an offset, on two plain shapes, `add_contours` on components only; a component's contour and a scaled component refused ([WHAT-WORKS.md](WHAT-WORKS.md)); its two findings fixed in 0.216 / 0.95, run live MS2 1896–1906. Open: curves, a rotated or mirrored component, a Power Brush shape or a plain shape with an element transform beside (stub only). Earlier: refused live (WX 1688, AD2 1684, RX5 1802–1804); by probe ED8 1815–1827; FontLab's Rectangle tool made a second contour, not a shape (1022a) |
| 31 | Draw into, or edit, an existing outline | PARTLY: `move_nodes`, `add_contours` and `remove_contours` run live on straight, cubic and open contours, `verified` (evidence: [topics/geometry.md](topics/geometry.md)). Open: redrawing contours, Power Brush glyphs ([topics/geometry.md](topics/geometry.md)) |
| 43 | `draw_path` in a quadratic font | TODO, low (T8) |
| 39 | Smooth gate leftovers: very short handles, zero-length handle on a non-smooth node | optional (P2.5) |
| 89 | Expand an element transform (FontLab's Element > Expand Transformation) | PARTLY: by probe (listener 0.218): `shape.applyTransform()` expands as the GUI does, plain straight shapes, one master; scale, offset, slant and rotation; nodes rounded to whole units in the API and the GUI alike (XT–XT4 1952–1981; [topics/transforms-and-undo.md](topics/transforms-and-undo.md)). The tool (listener 0.221 / server 0.98) live XT5 1982–2024: scaled, rotated and slanted, and cubic shapes (control points rounded too), beside an offset component, a list of three, `verified`; components, Power Brush and a stale transform refused; a list of two expanded in one call, counted as one change (XT6 2032–2035). Open: expanding components (decompose?), several transformed shapes in one glyph, quadratic outlines; FontLab's save question after an expansion alone (not isolated, XT5) |
| 90 | Edit > Undo and Redo of a tool's edit | PARTLY: `expand_transformation` (listener 0.221 / server 0.98, the recursive mark): Undo reversed its expansion and Redo restored it (XT5 1990, 1991, one run). By probe: with the change mark recorded recursively (listener 0.220) Undo reversed an API expansion and Redo restored it (1973, 1974, one run); the standard mark lets Undo reverse nothing (1962, 1970); a mark on the shape alone lets Undo damage the outline (1977). Open: Undo after an expansion of several glyphs; every other write kind |

## Last block (by the user's decision)

| # | Scenario | Status |
|---|---|---|
| 17, 42, 64 | Large glyphs: 1980-node request, 2001-node refusal, read 1000+ nodes, time of `Update` against the 5 s timeout | POSTPONED |

Rows closed since v11: [archive/CHECKLIST-closed-rows.md](archive/CHECKLIST-closed-rows.md).
