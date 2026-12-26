# Settled and dropped watch points

Watch points that were settled or dropped, one line each, in the order they were recorded. Moved from [WATCH-POINTS.md](../WATCH-POINTS.md) on 2026-11-10 and still added to. A settled fact lives in the file its line names.

- 2026-12-26: "Undo of a tool write" (2026-11-15, MN 1023) settled for edits of one glyph by UB 4580–4595 and RW 4631, 4632: with recursive marks since listener 0.354, Edit > Undo and Redo work in the glyph's own window, `set_glyph_width` included ([topics/transforms-and-undo.md](../topics/transforms-and-undo.md) §14). Undo after an expansion of several glyphs stays open in [WATCH-POINTS.md](../WATCH-POINTS.md).
- 2026-12-15: "The change counter outlives sessions" settled by TO 1580 (and on macOS 3009, 3081): the Code tab's calls go to the server Claude Desktop starts, which outlives Code sessions; since server 0.85 the listener's change log names earlier changes as `other_changes` ([topics/server-and-endpoints.md](../topics/server-and-endpoints.md) §2, §4).
- 2026-12-15: "`setSB` as an element offset on a plain contour" (638) dropped: it no longer matters for the tools, since listener 0.242 writes a layer of plain shapes from its nodes and never calls `setSB` there ([topics/geometry.md](../topics/geometry.md) §8c); why FontLab's `setSB` did it stays unexplained.
- 2026-12-15: "One `.notdef` warning for all unsaved fonts" (375, 376) dropped: its premise no longer holds, since listener 0.203 remembers a noted font by its package `fgId`, not its path ([DECISIONS.md](../DECISIONS.md), 2026-11-21 and 2026-11-24; [topics/notdef.md](../topics/notdef.md)); two new fonts in one listener run were not run live for it.
- 2026-12-12: "A resumed session got a new tool" (2834) settled by 2863: after a full restart of Claude Desktop a resumed Claude Code session gets new tools but keeps the old descriptions of changed ones, while its calls run the new code ([CLAUDE.md](../../CLAUDE.md), [LIVE-TESTS.md](../LIVE-TESTS.md)).
- 2026-12-07: "A write with `master` to FontLab's current glyph moves the current master" (MO1 2590c) dropped: it no longer matters for the tools, since listener 0.239 switches no layer for a master that is not current (NW 2670–2689, a current but unselected glyph included, 2687). Whether a switch on a current, unselected glyph moves FontLab's master was never run with a control.
- 2026-12-06: "A named-master outline read reports mismatched metrics" (MP2 2561) settled: the read compares the named layer's nodes with FontLab's glyph-level sidebearings and advance width, which follow the glyph's active layer; the reversed control flipped them (MO1 2592, 2596), and the named layer's own `advanceWidth` and `inkBox()` matched its nodes (2593, 2595) ([topics/masters.md](../topics/masters.md) §7; [LIVE-TESTS.md](../LIVE-TESTS.md)).
- 2026-12-06: in the controlled serial `draw_polygon` pair, FontLab's current master moved when the target glyph was selected and stayed `Regular` when it was not (MP2 2558–2559): with `Regular` current, the call on unselected `mp2_g` left it current, while the same call on selected `mp2_h` changed the title to `"Unnamed: Bold"`; both calls restored the glyph's active layer to `Regular` ([topics/masters.md](../topics/masters.md) §7; [LIVE-TESTS.md](../LIVE-TESTS.md)).
- 2026-12-04: the closed-tab question of "Which GUI step arms a Power Brush glyph" (DL's `dl1_a`) settled: a brush glyph whose tab was closed before the GUI work in another glyph was flattened by the next `delete_glyph` (DL3 2321–2326, with FontLab's own delete before it as the control; [topics/fonts-and-sync.md](../topics/fonts-and-sync.md) §8l). Which GUI step arms it stays open in [WATCH-POINTS.md](../WATCH-POINTS.md).
- 2026-12-03: "A later delete flattens a Power Brush glyph" (DL 937–953) settled in part: FontLab's own GUI work in another glyph (Create Blank, a brush stroke, the first glyph's tab behind) arms the glyph, and the next `font.update()` of `delete_glyph` or `create_glyph` flattens it, with no tool read (DL2 2223–2296; [topics/fonts-and-sync.md](../topics/fonts-and-sync.md) §8l). Ruled out: a rebuild of the listener's modern object, an inactive tab alone, reads with deletes between them. Which GUI step arms it stays open in [WATCH-POINTS.md](../WATCH-POINTS.md).
- 2026-12-03: "Font tab icons differ" (MM3 at 2211, added by a side chat) settled: the icon beside a font tab's title shows one master (four squares) or several (bars), and follows the addition and removal of a master at once (TI 2220–2222, with a control; [topics/masters.md](../topics/masters.md) §1). The title's behaviour stays open in [WATCH-POINTS.md](../WATCH-POINTS.md)
- 2026-11-28: "FontLab's current master splits" (MR3 2085–2088) settled: repeated with a control in MR5 (2106, 2111) and MM2 (2181, control 2184): selecting a glyph moves FontLab's master to that glyph's active layer, and a glyph aligned by a tool write no longer splits it ([topics/masters.md](../topics/masters.md) §1, §6, §7).
- 2026-11-27: "The legacy view after a master switch" (MM 2054, 2060b) settled: on a font with two masters the legacy view kept showing `Bold`, after a master switch, with the glyph open in an editor and after `font.update()` (MR 2074, 2076a; MR2 2079a; [topics/masters.md](../topics/masters.md) §1); still open there: whether it shows the master added last or a layer by position.
- 2026-11-26: "`fonts_changed` names a shared font name once" (1942, 1944) settled by design: server 0.97 lists each changed font as an object, same-named fonts apart with `same_name`, times and `in_front` (the user's choice of Option 2), run live FC 1945–1951 ([topics/server-and-endpoints.md](../topics/server-and-endpoints.md) §2, [LIVE-TESTS.md](../LIVE-TESTS.md)); in that run the agent named both fonts with their times.

- 2026-11-24: "The client gives up while a FontLab dialog waits" (GT 1566–1576, TO 1577–1582, TO2 1583–1587) settled: both parts of the chosen fix are built and run live, self-closing dialogs (listener 0.203 / server 0.83, SD 1599–1617) and the change count in the listener (listener 0.204 / server 0.85, CL 1618–1634) ([topics/server-and-endpoints.md](../topics/server-and-endpoints.md) §2, [DECISIONS.md](../DECISIONS.md) 2026-11-21 and 2026-11-24); the user's choice.

- 2026-11-24: "`changes_by_font` absent: empty log or unreadable?" (CL 1618) settled by design: server 0.86 answers `[]` for an empty record and `"unknown"` when the record cannot be read ([topics/server-and-endpoints.md](../topics/server-and-endpoints.md) §2, [CHANGELOG.md](../CHANGELOG.md)); the user's choice B. Not yet run live.

- 2026-11-20: "What `flPackage.isEqual` compares" (PK 930, 931) dropped: the product no longer uses it ([FONTLAB-API-RULES.md](../FONTLAB-API-RULES.md), [LESSONS.md](../LESSONS.md)); the user's choice.

- 2026-11-20: "Answering from an earlier reply" (T2 254, 254b) dropped: an agent-behaviour note with no way to settle it; the user's choice.

- 2026-11-20: "A fractional width written through the API" (AW 1449, AW2 1451–1455) merged into the open entry "Fractional widths and FontLab's two reads": since listener 0.197 / server 0.80 `set_glyph_width` writes whole units only; the user's choice.

- 2026-11-20: "`remove_kerning`'s instruction on `no entry` predates class sides" (CK 1430; also the revert and restore sentences for a class pair, 1421, 1429, and the OUTPUT line) settled by listener 0.195 / server 0.79: run live CK2 1434–1436a, a glyph-only control unchanged (1435) ([LIVE-TESTS.md](../LIVE-TESTS.md), [CHANGELOG.md](../CHANGELOG.md)).

- 2026-11-18: "`add_component` judges 'empty' by the active layer only" (NB 1353) settled in part: since listener 0.187 / server 0.74 every target needs exactly one layer, the active one, and `cpqt5` was refused with either layer active, nothing changed (1355, 1356, [LIVE-TESTS.md](../LIVE-TESTS.md)). Its open question, the `verified` read of such a glyph, stays in [WATCH-POINTS.md](../WATCH-POINTS.md).

- 2026-11-17: "A source name with an underscore dropped from a recipe" settled by the approved plan: the likely cause, a recipe of several glyphs reading `a_b` as a ligature of its parts (one run, 1234), is guarded since listener 0.175 / server 0.69, which refuse such a list; run live AC3 1237–1239. What is left open (a second run of 1234; why the single form places such a glyph) is in [topics/reading.md](../topics/reading.md).

- 2026-11-17: "FontLab 8.9.5 against 8.4.2" dropped: 8.4.2 is no longer used ([CURRENT-STATUS.md](../CURRENT-STATUS.md), Environment). No difference was seen in the writes run on 8.9.5 from 2026-11-01 to 2026-11-09 (190–683, [LIVE-TESTS.md](../LIVE-TESTS.md)).

- 2026-11-17: "Arial's `kern` feature against its table" (K11) dropped: GPOS kerning is a non-goal ([PROJECT.md](../PROJECT.md)). 1,417 `pos` lines against 1,370 table entries, while the 20 pairs compared agreed ([topics/kerning.md](../topics/kerning.md) §11).

- 2026-11-17: "Two 'no font' states" (852) dropped: the tools decide by `CountFonts()` ([topics/fonts-and-sync.md](../topics/fonts-and-sync.md) §8k), so neither state affects them. `CurrentFont()` returned FontLab's placeholder font at the start of a FontLab run and nothing later in the same run.

- 2026-11-17: "Guessing where a kerning value comes from" (K5, K8) dropped: since 0.104 / 0.33 the reply names the `source`, and the Desktop agent in 223 reported it without guessing ([topics/kerning.md](../topics/kerning.md)).

- 2026-11-17: "The component `buildAuto()` placed" (1041b, 1041c) settled in [topics/reading.md](../topics/reading.md) "Components: placing one through the API": after `autoLayer = False` FontLab showed a normal component (1042–1042b); of the differences seen, the flat fill and the icon before the name are how any unselected component looks.

- 2026-11-12: "The client name is the app's own claim" moved to [topics/server-and-endpoints.md](../topics/server-and-endpoints.md) §4: a recorded fact (236–242), not an open question.

- 2026-11-12: "`updated_fg_glyphs` after a write" dropped: no tool depends on it. The probe's list went from 0 to 4 ids after the width write on `testglyph2` and held 1 id after the width write on `A` (T4: 145b, 145e, [LIVE-TESTS.md](../LIVE-TESTS.md)); not predicted, not explained.

- 2026-11-12: "Two GUI events" (2026-11-09) dropped: neither repeated. Editing X, Y and width of a component together changed nothing and left its source glyph in front, while each field alone worked; and one Font > New Glyph added no glyph.

- 2026-11-12: the evidence of six entries moved to their topic files under the rule "an entry holds what is open and what would settle it" ([DECISIONS.md](../DECISIONS.md)); the entries stay open.

- 2026-11-11: "Brush fractions at load" settled and moved to [topics/reading.md](../topics/reading.md) §8p: a `.vfc` is rebuilt like a `.vfj` (809–812), the brush size changes the fractions (820), and FontLab's panels round sidebearings down (820, 827).

- 2026-11-10: "Tool descriptions after two restarts" settled: at the start of a new Claude Code session the `set_kerning` description was the 0.57 text, with no icon note, so a new session shows it; a session reopened from the sidebar had kept the old text. The Desktop chat's copy was not checked.

- 2026-11-10: "The hover after a kerning mark" settled for use: the icon needed one in 719, 722, 723, 725 and 726 and not in 724; with the panel refresh after the mark it was blue at once in 748–753 ([DECISIONS.md](../DECISIONS.md)). No control with the refresh off, so the cause is inferred.

- 2026-11-03: "A Power Brush glyph flattened by `create_glyph`" (F1, 332–416) settled and moved to [topics/fonts-and-sync.md](../topics/fonts-and-sync.md) §8l: a `get_glyph_outline` read followed by `create_glyph` flattens it, with one font open.

- 2026-11-09: "The package's change flags stay false" settled: `isChanged` and `hasChanges` of the package do not follow the icon that goes with the save question (657–659, 553–556), [topics/server-and-endpoints.md](../topics/server-and-endpoints.md) §2.

- 2026-11-03: "Arial on this PC" (4651 glyphs, kerning unchanged) moved to [topics/kerning.md](../topics/kerning.md): a recorded difference, not an open question.

- 2026-11-03: "`get_kerning` needs exactly one open font" moved out: it is a known limit ([ROADMAP.md](../ROADMAP.md) P0.5, [topics/kerning.md](../topics/kerning.md)), not an open observation; lifted for saved fonts in listener 0.112 / server 0.37 (265–268).
- Anchors under route B (2026-12-07): settled by AN 2725, the route moves them ([topics/masters.md](../topics/masters.md) §11); what stays open is in the entry on anchors and guides.
- Anchors and guides under `setSB` (2026-12-07): settled by AN2 2734–2739, the third argument moves them ([topics/geometry.md](../topics/geometry.md) §8c); fixed in listener 0.241.
- Which way FontLab turns the handles of a corner made smooth (2026-12-23, 3181): settled by 3190, along the line through the two old handles ([topics/geometry.md](../topics/geometry.md)).
- Group ids with the Classes panel closed (2026-12-23, 3306–3315): settled by 3327, FontLab applies the group on screen while the ids lag; the tools read the master's groups since listener 0.272 ([topics/kerning.md](../topics/kerning.md) §10).
- An emptied shape stays on a font with several masters (2026-12-23, 3588–3590): settled by 3594–3597, `layer.removeShape` takes it away; in `remove_contours` since listener 0.300 ([topics/geometry.md](../topics/geometry.md)). Why FontLab's sync leaves it there was not established.
- Accented glyphs read `unverified` (2026-12-12, 2872, 2875): settled by OV 3614–3625, FontLab leaves accents out of the sidebearings; read `verified` since server 0.153 ([topics/reading.md](../topics/reading.md), "Components: accents").
- Which components FontLab leaves out of the sidebearings (2026-12-23, OV 3614–3621): settled by ACC 3630–3632 and 3639–3641, the accent's own glyph name decides, not its shape, its Unicode value or the composite's name; a master that is not current counts the accent ([topics/reading.md](../topics/reading.md), "Components: accents").
- A guide with a formula reads as an object (2026-12-25, before 4054): settled by GF 4062–4068, `expression({})` on FontLab's `flExpression` gives the text; read in the tools since listener 0.327 ([topics/transforms-and-undo.md](../topics/transforms-and-undo.md) §6).
- A Unicode value set to 0 is not removed (2026-12-25, 4261): settled by UC 4271–4313, `glyph.unicodes = []` removes it as FontLab itself does; in `set_glyph_unicode` since listener 0.339 / server 0.187 ([topics/names-unicode.md](../topics/names-unicode.md)). What an export makes of a leftover U+0000 was not looked at.
