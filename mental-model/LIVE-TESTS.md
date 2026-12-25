# Live tests

> Moved from milestone summary v11 (§14 tests) on 2026-11-01, edited only where the chat-era workflow or a personal path no longer applies. The original section numbers are kept, so older cross-references such as "section 8p" still resolve: [MARKDOWN-MAP.md](MARKDOWN-MAP.md) lists which file holds each section. Snapshot: [archive/milestone-summary-v11.md](archive/milestone-summary-v11.md).

## 14. Live tests: what is closed, and the test numbers in use (from milestone summary v11 §14)

**Rules for live tests:** [AGENTS.md](../AGENTS.md) (Working agreements) and [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §10; current priorities: [CURRENT-STATUS.md](CURRENT-STATUS.md); the LAST block: [ROADMAP.md](ROADMAP.md). The v8 principles that stood here: [archive/milestone-summary-v11.md](archive/milestone-summary-v11.md) §14.

**CLOSED (do not repeat):** v8 list (sidebearings and width on a curved glyph; O with counter vs the GUI; diagonal-node circle; S-like blob; smooth gate at 0.33 / 2.73 degrees, zero-length handle on a smooth node, c1 = c2, line-to-handle smooth node, negative x; refusals create no layer; 180- and 990-node draws; `fontlab_status` version reporting). v10: the stale legacy view (fixed at the source by `Update(flGlyph)` and by the 0.88 fallback); the guard live (139a / 139b, 142: a drawing survives a create, and a synced glyph survives a later `font.update()`); first glyph of a new font (layer `Regular` from the package master); margin comparison on a scaled and on a skewed glyph (143); `fillFgData` is useless; sidebearings and width are carried by the sync (141, 142). Evidence only from stubs: the layer guard's own refusal path (8h); the failed-sync path of 0.89.

**Test numbers in use** (moved from [CURRENT-STATUS.md](CURRENT-STATUS.md) on 2026-11-03; the next free number is kept there): 155 to 520 (K-series, P0.8 research and checks, 189–190 the v0.101 check and the activity log, 225–229 the checks of 0.105 / 0.106, 158 and 230–235 K11, 236–242 the sender tests, 243 K12(b), 244 K13, 245–246 K14, 247–252 K16, 253–255 T2, 256–258 T3, 145a–g (reserved for T4), 259 and 260 T4, 261–290 T5, 291–302 N1, 303–308 the checks of 0.114 / 0.40 / 0.41 ([CHANGELOG.md](CHANGELOG.md)), 309–316 T5 (read tools), 317–321 T5 (three fonts), 322–324 T5 (a Font Info rename), 325–331 T5 (writes with three fonts), 332–496 F1, 497–520 V120 (the checks of 0.120 / 0.42), 521–533 INK (`inkBox()` research), 534–541 V121 (the checks of 0.121 / 0.43), 542–564 KW (kerning writes, below), 565–577 SK (`set_kerning` live checks, below), 578 E1 (the Font window's encoding, [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8k), 579–585 OC (open contours, [topics/reading.md](topics/reading.md) §8e), 586–594 OD (drawing open contours, [topics/geometry.md](topics/geometry.md) §8g), 595–603 OT (`draw_path` with open contours, the same section), 604–605 CP (the component API by name, [topics/reading.md](topics/reading.md)), 606–626 CP (components live, the Add Component crash and its fix, the labels, below), 627–656 CP (components, continued), 657–728 S (the changed icon, the save question, save and reopen, marking kerning writes), 729–754 KP (the KERNING panel, below), 755–764 OS (open contours through a save and reopen, below), 765–771 RT (rotated components, below), 772–778 T9 (save and reopen of a font made by `flPackage()`, below), 779–791 EX (open contours on export, below), 792–799 PB (Power Brush fractions at load, below), 800–801 the server 0.58 check (after the PB series), 802–828 PB2 (`.vfc` against `.vfj`, another brush, how the panel shows fractions, below), 829–830 the server 0.59 check (below), 831–835 NF (how new fonts are named, below), 836–840 EN (the Font window's encoding through the API, below), 841–914 NM (writing a font's names, below), 915–922 CF (`create_font` live and a display-refresh step, below), 923–925 the checks of 0.147 / 0.61 (below), 926 a design run (below), 927–936 PK (a new font's first glyph with other fonts open, P0.9, below), 937–953 DL (`delete_glyph` after a read or write of a Power Brush glyph, below), 954–963 ED (the editing API by name, [topics/geometry.md](topics/geometry.md)), 964–983 ED2 (the edit probe live, below), 984–988 B1 (refresh calls by name, below), 989–1000 B2 (a refresh call after an edit, below), 1001–1025 MN (`move_nodes` live, below), 1026–1078 PC (placing a component, below), 1079–1101 AC (`add_component` live, below), 1102–1128 PC2 (several components in one glyph, below), 1129–1177 PC3 (four to 30 components and a repeated source, below), 1178–1215 AC2 (`add_component`'s list, live, below), 1216–1235 AC2u (underscore names in a recipe, below), 1236–1239 AC3, 1240–1247 RM, 1248–1256 CC, 1257–1264c RC (`remove_component`, below), 1265–1270 NE (the recipe build on a glyph that is not empty, below), 1271–1300 TL (a temporary layer in the target glyph, below), 1301–1314 H1 (what turned a component into a plain shape, below), 1315–1327 run C (the moment of the flattening, below), 1328–1345 PB (the temporary-layer route on a Power Brush target, below), 1346–1353b NB (`add_component` on a glyph that is not empty, below), 1354–1358a NB2 (the one-layer rule, below), 1359–1363a NB3 (the list form under that rule, below), 1364–1375 KG (kerning groups, the master's group container, below), 1376–1379 KGL (`get_kerning_groups` live, below), 1380–1390 KD (removing a kerning pair, below), 1391–1397 KDC (removing an exception over a class, below), 1398–1402 RK (`remove_kerning` live, below), 1403 (checklist #20, below), 1404 (checklist #38, below), 1405–1408 (checklist #16, below), 1409–1419 CW (class entries written and removed by probe, below; 1418, 1419 not run), 1420–1432a CK (class kerning in `set_kerning` and `remove_kerning` live, below), 1433–1436a CK2 (a class pair's own rules in the instructions and the OUTPUT line, below), 1437 (`flGlyph.advanceWidth` names only, below), 1438–1449c AW (the advanceWidth round, below), 1450–1458 AW2 (fractional widths, below), 1459–1467 AW3 (whole-unit widths in `set_glyph_width` live, below), 1468–1469 the KERNING panel with a class pair and its exceptions (below), 1470–1489 AW4 (`advanceWidth` on other kinds of glyph, below), 1490–1498 AW5 (`get_glyph_width` with the legacy cross-check, live, below), 1499–1504 GE0 (editing kerning groups, the API by name, below), 1505–1522 GE (renaming and removing a kerning group by probe, below), 1523–1529 GR (a refresh call after a group rename, below), 1530–1534 GL (removing a group of two members, with the refresh, below), 1535–1545 GK (removing with kept pairs: a class : class entry and a Kerning both group, below), 1546–1576 GT (`rename_kerning_group` and `remove_kerning_group` live, below), 1577–1582 TO (the client's time limit during a FontLab dialog, below), 1583–1587 TO2 (the same from the Desktop chat, below), 1588–1593 SC (a dialog that closes itself, below), 1594–1598 CD (a countdown in the self-closing dialog, below), 1599–1617 SD (self-closing dialogs and the `.notdef` notice live, below), 1618–1634 CL (the change log live, below), 1635–1640 CB (`changes_by_font` always answers), 1641–1647 WF (two wording fixes), 1648–1649 FN (the full stop before the font note), 1650–1656 ED3 (a contour added beside a cubic outline, by probe), 1657–1664 ED4 (cubic and open contours added, by probe), 1665–1680 AD (`add_contours` live, below), 1681–1685 AD2 (`add_contours` and two shapes, below), 1686–1693 WX (server 0.90's wording fixes live, below), 1694–1703 ED5 (removing contours, by probe, below), 1704–1712 ED6 (the empty shape after the last contour, by probe, below), 1713–1719 ED7 (the sync removes the empty shape, by probe, below), 1720–1725 IL (`set_glyph_width` right after a draw, checklist #44, below), 1726–1727 SP (empty `space` in another imported font, checklist #16, below), 1728–1737 RX and 1738–1752 RX2 (`remove_contours` live, below), 1753–1772 RX3 (the checks of 0.211 / 0.92, below), 1773–1795 RX4 (`remove_contours`: curves, open contours, a component, no answer, below), 1796–1806 RX5 (the several-shapes refusal names the component, below), 1807–1832 ED8 (one shape among several, by probe, below), 1833–1839 ED9 (either of two plain shapes, by probe, below), 1840–1856 ED10 (a new plain shape beside existing shapes, by probe, below), 1857–1895 MS (several shapes in the three edit tools live, below), 1896–1906 MS2 (the two findings of MS live, below), 1907 (`flPackage` names only, below), 1908 (`flPackage` names only, continued, below), 1909–1931 AG2 (Antigravity's read-only tools, below), 1932–1934 AG3 (Antigravity's cached tool descriptions after a server update, below), 1935–1944 (the live checks of listener 0.217 / server 0.96, below), 1945–1951 FC (server 0.97's `fonts_changed` live, below), 1952 (the shape classes' transform and history names only, below), 1953–1957 XT (FontLab's own Expand Transformation and its Undo, below), 1958–1962 XT2 (`applyTransform()` by probe and Edit > Undo, below), 1963 (`flItems` names only, below), 1964–1970 XT3 (FontLab's history values by probe, below), 1971–1981 XT4 (the change mark's variants, Undo and Redo, rounding, below), 1982–2024 XT5 (`expand_transformation` live, below), 2025–2039 XT6 (the live checks of server 0.99, below); 2040–2045 W2 (Windows controls for the Mac visit, below); 2046–2062 MM (the tools on a font with two masters, run 2026-11-27, below; 2063–2069 unused, kept for MM repeats); 2070–2088 MR, MR2 and MR3 (the legacy view, `font.update()` and new layers on the MM font, run 2026-11-27, below); 2089–2094 MR4 (names only and kerning read by master name, run 2026-11-27, below); 2095–2114 MR5 (the live checks of listener 0.222, run 2026-11-28, below); 2115 (`flLayer.setActive` names only, below); 2116–2125 MR6 (`setActive()` and the active layer, listener 0.223, run 2026-11-28, below); 2126–2137 MR7 (what removes layers added through the API, run 2026-11-28, below); 2138–2141 MR8 (a tool write protects them, run 2026-11-28, below); 2142–2148 MR9 (the sync alone, run 2026-11-28, below); 2149–2184 MM2 (listener 0.224 / server 0.100, run 2026-11-28, below); 2185–2219 MM3 (2185 run on listener 0.226 / server 0.102, 2186–2192 on 0.227 / 0.102, 2191 unused, 2193–2219 on 0.228 / 0.102, run 2026-12-03, below); 2220–2222 TI (the font tabs' icons, run 2026-12-03, below); 2223–2296 DL2 (what arms a Power Brush glyph before a `font.update()`, run 2026-12-03, below); 2297–2327 DL3 (a create without `font.update()`, and FontLab's own delete, run 2026-12-03, below); 2328–2407 DL4 (deleting without `font.update()`, run 2026-12-04, below; DL4a 2328–2341, DL4a2 2342–2355, DL4a3 2356–2368, DL4r1 2369–2379, DL4r2 2380–2393, DL4r4 2394–2407); 2408–2409 R-A (stopped, run 2026-12-04, below); 2410–2427 V230 (the live check of listener 0.230 / server 0.103, run 2026-12-04, below); 2428–2430 (`flGlyph` and `flLayer` names only, for writing to a master that is not current, run 2026-12-04, below); 2431–2455 MR10 (writing to a master that is not current; 2431–2435 run 2026-12-05, below; the rest unused: FontLab was restarted and the run began again as 2456–2479; [archive/MR10-PLAN-run-2026-12-05.md](archive/MR10-PLAN-run-2026-12-05.md)); 2456–2489 (run 2026-12-05, below): the MR10 repeat 2456–2479, FI 2480–2484 and 2488 (the `#instance` layer), FW 2485–2487 (its name and kind), 2489 (the font closed); 2490–2503 V232 (the live check of listener 0.232 / server 0.104, run 2026-12-05, below); 2504–2513 IN1 (the `#instance` layer on a font with one master, run 2026-12-05, below; 2510 and 2513 unused); 2514–2549 MP1 (the `master` parameter live; 2514–2527 and 2545 run 2026-12-05, below; 2528–2544 and 2546–2549 unused); 2550–2583 MP2 (the repeat of MP1; 2550–2561 run 2026-12-05 and 2026-12-06, below; 2562–2583 unused); 2584–2585 V106 (the live check of server 0.106, run 2026-12-06, below); 2586–2598 MO1 (the outline read on a named master, research, run 2026-12-06, below); 2599–2624 MP3 (the rest of MP2; 2625–2629 unused); 2630–2632 R235 (`/restart` live, run 2026-12-07, below); 2633–2637 V107; 2638–2649 V236; 2650–2657 V108; 2658–2669 NS; 2670–2689 NW; 2690–2696 V109; 2697–2714 DU; 2715–2730 AN; 2731–2741 AN2; 2742–2746 AN3; 2747–2771 MM4; 2772–2783 MM5; 2784–2804 V112; 2805–2814 P7, starting the listener with FontLab (research) (all run 2026-12-07, below); 2815–2820 V244, the automatic start live (run 2026-12-08, below); 2821–2826 V113, the tool `set_listener_starts_with_fontlab` live (run 2026-12-08, below); 2827–2833 INS, installer v1.0 and v1.0.1 on this PC (run 2026-12-08, below); 2834–2851 PS, 2852–2861 R1, 2862 V116, 2863 a resumed session, 2864–2874 R2, 2875 R2w, 2876–2879 R3, 2880–2884 R4, 2885 V117 (all run 2026-12-12, below); 2886 V117c, 2887 V117b, 2888 V118, 2889 V118b, 2890–2896 R5, 2897–2901 V119, 2902–2904 R6, 2905 R6b, 2906–2910 SR1, 2911–2915 SR2 (run 2026-12-14, below); 2916–2922 V120, 2923–2925 SQ, 2926–2935 CG, 2936 V122 (run 2026-12-15, below); 2937 GD, 2938–2955 KGS, 2956–2959 KGG, 2960–2969 V248, 2970–2975 KGB, 2976–2987 MT, 2988–2990 V249 (creating kerning groups and changing members, run 2026-12-15, below); 2991–2994 FX (run 2026-12-15), 2995–2998 GB and 2999 V102 (run 2026-12-16, below); 3000–3084 MC, the Mac visit (run 2026-11-30 to 2026-12-01; 3085–3099 kept for Mac work; [archive/MAC-SESSION-PLAN-visit-2026-11-30.md](archive/MAC-SESSION-PLAN-visit-2026-11-30.md)), 3100 and 3102–3106 KR, 3101 V125 (the live checks of server 0.124 and 0.125, run 2026-12-16, below), 3107–3111 FN (`findName`, run 2026-12-17, below), 3112–3115 GC (the glyph count, run 2026-12-17, below), 3116–3120 RS (reverse and start point, run 2026-12-17, below), 3121–3126 RV (the two tools, run 2026-12-17, below), 3127–3175 NI (inserting and removing nodes, run 2026-12-23, below), 3176–3202 LC (line, curve and smooth, run 2026-12-23, below), 3203–3221 RO (replacing contours, run 2026-12-23, below), 3222–3241 SV (several shapes in the newer edit tools, run 2026-12-23, below), 3242–3255 FN2 (`findName`: outline, leak, brush, several fonts, run 2026-12-23, below), 3256–3273 FI (the font id and the names from Font Info, run 2026-12-23, below), 3274–3305 MX (ten outline tools on two masters, run 2026-12-23, below), 3306–3332 MK (kerning and kerning groups on two masters, and the glyphs' group ids with the Classes panel closed, run 2026-12-23, below), 3333–3349 (components and expansion on two masters, run 2026-12-23, below), 3350–3496 (the series below), 3497–3518 KN (kerning groups on a named master), 3519–3531 CO (do two masters match?), 3532–3547 MA (the warning when they do not), 3548–3555 MA2 (the same in Claude Code), 3556–3565 ALL (one edit on every master), 3566–3578 ALL2 (the same from Claude Code, 3574–3578 as a script), 3579–3593 ALL3 (the same on harder glyphs), 3594–3597 ES (the empty shape on several masters), 3598–3613 ALL4 (`all_masters` for components, expansion and kerning groups), 3614–3626 OV (accents that stick out past their base), 3627–3641 ACC (the same on two masters, 3634–3636 as a script), 3642–3661 GT2 (a table of the whole font), 3662–3675 AN4 (reading anchors and guides), 3676–3687 AN5 (font guides), 3688–3729 OF (OpenType features and classes; 3726–3727: 275 names in `get_anchors_and_guides`), 3730–3744 DM (design measurements), 3745 INS (updating from v0.9.0), 3746–3747 RQ (no question about the picture), 3748–3766 FM (the font package's metrics), 3767–3774 WC (the weight class), 3775–3779 IM (marked collisions on two masters; 3777 the weight class), 3780–3793 KE (emptying a kerning group by probe), 3794–3804 KL (the group tools take a group's last member), 3805–3815 CO (outlines of several glyphs in short), 3816–3822 MF (the masters of a whole font compared, by probe), 3823–3843 CM (`compare_masters`), 3844–3869 DP (`find_drawing_problems`), 3870–3881 FC (`find_characters`, `render_glyph_shape`, the names of Font Info's fields), 3882–3891 FI (Font Info's line spacing, designer and legal fields by probe), 3892–3900 GI (`get_font_info`), 3901–3913 NR (the three tools of FC and GI through Claude Code), 3914–3922 AL2 (`align` in `render_glyph_shape`), 3923–3972 QD (edits on quadratic contours, by probe), 3973–4000 QE (the edit tools on quadratic contours), 4001–4022 QC (the same through Claude Code), 4023–4033 TG (FontLab's own transforms of a whole glyph), 4034–4039 TA (moving an anchor, scaling a guide, by probe), 4040–4056 TT (`transform_glyph`), 4057–4061 TC (the same through Claude Code), 4062–4071 GF (the text of a guide's formula: 4062 by probe, then in the tools); a series name followed by a range always gives the whole series as listed here, and a narrower claim adds its own numbers after a semicolon, for example "(AC2 1178–1215; the list form 1180–1213)"; details in [LIVE-TESTS.md](LIVE-TESTS.md) and [topics/server-and-endpoints.md](topics/server-and-endpoints.md) §4).

### K-series: reading kerning (decision of the user of 2026-10-27: before the T-series)

**Stage for all K tests:** FontLab started, **Arial opened from the system** (`:/Arial: Normal`, 4548 glyphs on the old PC; **4651 glyphs on the new PC with FontLab 8.9.5**, possibly a different Arial version, but K2 found the kerning unchanged: `table_size` 1370 and the same 13 values), listener **v0.95 or newer** running (the Output panel shows the version; current versions: [CURRENT-STATUS.md](CURRENT-STATUS.md)), server v0.31 or newer in Claude Desktop (fully restarted). Nothing is written by these tests (pure reads), so nothing can be damaged and nothing needs saving. One variable per test; FontLab's KERNING panel is the oracle (the user reads it and reports the numbers). Numbering continues from **155** (A4 to A7 in Appendix A use 155 to 158). Predicted values come from probes 150, 151, 154b; the stub values of the tests (for example `A:space` -113) are FAKES and must not be used as expectations.

| Id | Test | How | Expected | Status |
|---|---|---|---|---|
| **K1** | Deployment check | `Invoke-RestMethod http://127.0.0.1:8765/version` and, through Claude Desktop, `fontlab_status` (this is also T1) | listener `0.95`; `server_version` 0.31, `listener_version` 0.95, no `compatibility_note`; if `get_kerning` is missing from the tool list, fully restart Claude Desktop again (stale descriptions need a second restart, section 2) | DONE 2026-11-01 on the new PC: `/version` 0.95; `fontlab_status` through Claude Code: server 0.31, listener 0.95, no `compatibility_note`, `get_kerning` listed; through the Desktop chat the user confirmed the connection works (versions not read there) |
| **K2** | The listener route on the 13 pairs already proven by probes (GET) | A4 (155) | `errors` 0, `table_size` 1370, `units_per_em` 2048.0, `side_effect_detected` false; values A:V -152, V:A -152, T:o -227, A:B 0 / `kerned` false, Aacute:V 0, Adieresis:V 0, T:oacute 0, T:odieresis 0, A:Wgrave.c2sc -76, Aacute:Wgrave.c2sc -76, Atilde:Ydieresis.c2sc -152, A:Tbar.c2sc -80, Aacute:Tbar.c2sc -80 (floats such as `-152.0`); a text row `AVATAR` also answers (compare with K5) | DONE 2026-11-01 on the new PC (listener 0.96, FontLab 8.9.5): every predicted value exactly as expected, `count` 13, `errors` 0, `table_size` 1370, `units_per_em` 2048.0, `side_effect_detected` false. `AVATAR`: AV -152, VA -152, AT -152, TA -152, AR 0 / `kerned` false (AT, TA, AR not predicted; check against the panel in K5). Not compared with the KERNING panel |
| **K3** | The POST route gives the SAME answer as GET | A5 (156) | identical `results`; `count` equal | DONE 2026-11-01 (listener 0.96): both POST answers (13 pairs, `text` AVATAR) byte-identical to the K2 GET answers, `count` 13 and 5, `errors` 0, `table_size` 1370, `side_effect_detected` false |
| **K4** | The tool through Claude Desktop (agent level): "What is the kerning between A and V, T and o, and A and B in the open font?" | a normal request, no PowerShell | the agent calls `get_kerning` with exactly those 3 pairs (not the whole table, no `list_glyphs`), answers -152, -227 and "no kerning" for A/B, mentions font units (upm 2048), says nothing about saving (no change was made), does NOT call `finish_changes` | DONE 2026-11-01 in the Claude Desktop chat (server 0.32, listener 0.96): ONE Glyphbridge call, `get_kerning` (mode `pairs`, `count` 3: A:V, T:o, A:B), no `list_glyphs`, no `finish_changes`; answer -152, -227, "no kerning" for A/B, upm 2048 mentioned, no save remark. The agent also said the values are "the numbers FontLab's Kerning panel shows": that comes from the tool description and is unchecked on this PC until K5 |
| **K5** | `text` mode against the KERNING panel | ask the agent: "Show the kerning of every neighbouring pair in the words AVATAR, Type, Wa, Yo"; the user then reads the panel for the same pairs (filter by the left glyph) | every value equals the panel (panel integer = tool integer, `-152` = `-152.0`); a pair FontLab has no entry for is 0 / `kerned: false`; any difference is recorded WITH the pair and both numbers and the investigation is one variable at a time (do not guess) | DONE 2026-11-01 (server 0.32, listener 0.96): four `text` calls, one per word, 10 pairs, `errors` 0. Direct panel rows equal the tool: A:V, V:A, A:T, T:A -152, T:y -113, W:a -76. Y:o -188 equals the group row Y : `e` (2 members) -188; T : `e` -227 equals T:o, so the group is probably {e, o} (inferred, members not seen). A:R, y:p, p:e have no row and read 0 / `kerned` false: consistent, but the filter does not expand group members, so the zeros are conclusive only after K10 (corrected by 166–167: the filter does expand members; the zeros are conclusive for the table). The agent guessed that the AVATAR pairs were class kerning; the panel shows four direct pairs |
| **K6** | `text` mode special characters | `A V` (space: pairs `A` + `space`, `space` + `V`), `éA` (accented letter: must map to `eacute` if exactly one glyph holds U+00E9), a character the font does not have (for example a CJK character: pair `error`, others still read), and, if one can be found, a character that SEVERAL glyphs hold as primary Unicode (pair `error` listing the holders) | spaces and accents map correctly; a missing or ambiguous character gives a per-pair `error` and never a zero; the values equal the panel (`space` pairs may well be 0 or absent) | DONE 2026-11-01 (listener 0.96, server 0.32), tests 159–162, `table_size` 1370 throughout. `A V`: `A:space` -113, `space:V` 0 / `kerned` false. `éA`: `eacute:A` 0. `AV中`: `A:V` -152, `V:中` `error` ("no glyph has this codepoint as its primary Unicode"), `errors` 1. `pairs` `space:A`: -113. Panel: `A:space` and `space:A` -113, equal; no `space:V` row; no row names `eacute` (1370/0). The zeros are consistent, conclusive only after K10 (corrected by 166–167: the filter does expand members; the zeros are conclusive for the table). Not found: a character that several glyphs hold (stub-tested only). The stub's fake `A:space` -113 is also Arial's real value |
| **K7** | Error cases | A6 (157) and through the agent: a made-up glyph name (`A:Qzq`), both `pairs` and `text`, neither, an empty list, a name with a space / colon / 64 characters, `text` of one character, a control character, a POST body with an extra key | each refused with a specific message BEFORE anything is read (HTTP 400 for PowerShell); the made-up name gives ONE pair `error` while the other pairs of the same request are still read; nothing changes; no dialog in FontLab | DONE 2026-11-01 (listener 0.96, server 0.32): 14 listener requests (A6 and the 157b line: space and colon inside a name, 64 / 63 characters, U+0001, tab), each as predicted: HTTP 400 with a specific message, or HTTP 200 with one pair `error` while A:V still reads -152; the 63/64 boundary is exact; `side_effect_detected` false; no dialog. Through the Desktop chat ("A and Qzq, and A and V"): one `get_kerning` call, A:Qzq reported as unreadable (never zero), A:V -152, no other tool, alternatives offered but not read. Not triggered through the agent: both, neither, an empty list (proven live at the listener, stub-tested in the server) |
| **K8** | The 250-pair approval flow through Claude Desktop | ask the agent for ALL pairs between 18 letters (18 x 18 = 324 pairs), for example `A V T o W Y L P F r y a e c d s n m`; then answer "yes" | first the refusal ("This request would read 324 kerning pairs, more than the 250-pair threshold ..."); the agent WARNS the person, says how many pairs and why, and ASKS; only after "yes" it repeats the call with `confirmed_large_read=true`; the reply has `large_read_confirmed: true`, `count` 324. Watch that the agent does NOT set the flag by itself. Also try a request of exactly 250 pairs (no approval expected) and one of 251 (approval expected) | DONE 2026-11-01 in the Claude Desktop chat (server 0.32, listener 0.96), tests 163–165, a new chat each, `table_size` 1370 throughout. 163 (324 pairs, 18 letters): the agent counted 324, warned, named the threshold and the token cost, and asked BEFORE any `get_kerning` call; after "yes" one call, `count` 324, `errors` 0. 164 (10 × 25 = 250): one call, no question, `count` 250. 165 (250 + `z:A` = 251): asked before any call ("one over the 250-pair limit"); after "yes" `count` 251, `errors` 0. The values shared by the three reads are identical and match K2/K5. The flag after "yes" is inferred: a large read without it is refused before FontLab is asked; `large_read_confirmed` was not seen (output cut). Not triggered live: the server's own refusal, because the agent never sent a large call without approval (stub-tested only). In 163 and 164 the agent suggested missing pairs "may" sit in GPOS lookups (unproven, see K10 / K11) |
| **K9** | An EXACT-pair entry that overrides a class value (the one untested semantics) | in the KERNING panel find a pair that has BOTH its own row and a group row with a different number (for example by filtering a glyph that is in a group and looking for two rows for the same other glyph); read both with `get_kerning` | the tool equals the number the panel shows as effective for that pair (the direct pair is expected to win); record which row FontLab shows and which number the tool returns; if they differ, report it at once with the evidence and PROPOSE a fix | DONE 2026-11-01 (listener 0.97, server 0.32), tests 168–176, in a NEW disposable font because no override case was found in Arial (`Aring`, `comma`, `_3572`, `_35722` checked: Arial leaves exceptions out of the group instead). Setup: recipe below. FontLab applies the exception (-50; a gap appears) and the class value to the other member (-100). `get_kerning` read 0 and "no kerning at all" (169, 170: defect A). `/debug/trypkgkern` on the master's table: class pair only, -100 / -100 (172, 173); with the exception and the class named `kn1R`: -100 / -100 (174, 175: defect B); after renaming the class to `kn1grp`: **-50** / -100 (176). So **the exception wins** when the names are unambiguous. Legacy `font.kerning` stayed `len` 0 throughout. Details: [topics/kerning.md](topics/kerning.md) §9. Follow-ups for the fix (P0.8), tests 177–188: §9.6 |
| **K10** | Does the current master's kerning table (`flPackage.kerning`, read since listener 0.104) match what FontLab APPLIES to text? (decides whether "FontLab's own kerning" is complete) | ask the user to type, in an editor text line of FontLab with kerning on, the pairs `AV`, `ÁV` (Aacute + V), `To` and the word `Type` (y:p and p:e must show no kerning: this makes the K5 zeros conclusive) and say whether the spacing of `ÁV` is tightened like `AV`; compare with the tool (`A:V` -152, `Aacute:V` none) | if `ÁV` is tightened on screen but the tool says none, kerning exists somewhere the master's kerning table does not hold (K11): record it, tell the agent instruction to say so, propose the next step; if it is NOT tightened, the tool is complete for Arial | DONE 2026-11-02 (listener 0.104, server 0.33, FontLab 8.9.5), test 224. The tool on Arial (`table_size` 1370, master Regular): A:V -152 `glyph : glyph`, Aacute:V 0 `none`, T:o -227 `glyph : class` `e`, T:y -113 `glyph : glyph`, y:p 0 `none`, p:e 0 `none`. A text line `AV ÁV To Type` with kerning shown: To and Ty tuck under the T, y–p and p–e are plain; in a zoomed screenshot ÁV is about 28 px looser than AV, about 155 units at the measured scale. So Á is not kerned against V on screen either (`Aacute` is in the class `Aring`, `A` is not, and there is no `Aring : V` entry), and the K5 zeros y:p and p:e are confirmed in text. Measured by the agent from screenshots, not in FontLab. Not covered: other fonts, OpenType feature code (K11) |
| **K11** | Feature-based (GPOS) and contextual kerning: names-only first | A7 (158): `/debug/fontdir?stage=sub&attr=features` (type, `len`, docstring, public names of the features object; nothing is called) | learn whether a `kern` feature / class code exists in Arial's `font.features`; then DESIGN (propose first) whether a read of the feature text is wanted (large: respect the token rule, a size / head read only) | DONE 2026-11-03 for Arial (FontLab 8.9.5, listener 0.106–0.108, `/debug/fontdir` then `/debug/features`). 158: an `fgOTLayout`, `len` 29. 230: `keys`, `has_key`, `get_feature`, `get_prefix` are methods (names only). 231: 29 tags, `kern`, `mark`, `mkmk`, `cpsp` among them. 232: `kern` 52,450 characters, 1,558 lines, 1,417 with `pos`. 233: decompiled GPOS ("# Lookups: 11"), 61 classes, 211 `pos` lines start from a class. 234: `pos A V -152`; nothing pairs `@_Aring` (which holds `Aacute`) or `Aacute` with V, as K10 found. 235: 14 pairs through `get_kerning` equal the feature lines. `side_effect_detected` false throughout. Open: the 47 extra `pos` lines (1,417 / 1,370), the Features panel, other fonts, which one FontLab exports. Details: [topics/kerning.md](topics/kerning.md) §11 |
| **K12** | Other fonts: (a) a NEW unsaved font (`/debug/tryfont?stage=construct&go=yes`, once per listener run): `table_size` 0 and the sentence "this font has no kerning at all"; (b) `savedtestfont.vfc` (kerning unknown): `table_size`, any pair; (c) two fonts open (T5): which font is read (the current one) | one font per test, nothing saved | (a) `table_size` 0, every pair `value 0` / `kerned false`, `errors` 0 for existing glyphs, `.notdef` pairs fine; (b) record what is found; (c) record which font answers | DONE 2026-11-03: (a) the `table_size` 0 path proven live on 2026-11-01 (test 168: a new font with three glyphs and no kerning: `table_size` 0, both pairs 0 / `kerned` false, the sentence "no kerning at all"); (b) test 243 (listener 0.110, server 0.36, FontLab 8.9.5): `savedtestfont.vfc`, opened from a portable drive, the only open font. Master `test_font`, `master_count` 1, upm 1000, `table_size` 0. A:A, A:testglyph1, testglyph1:testglyph2, testglyph3:testglyph4 and .notdef:A all read 0 / `kerned` false / `none`, with `errors` 0 and `side_effect_detected` false. Control: A:Qzq gave the `error` "no glyph named 'Qzq'", while A:A beside it still read 0. The KERNING panel shows no rows (read by the user). Read at the listener, not through an agent. Not covered: a `.vfc` that has kerning; (c) superseded: since listener 0.104 / server 0.33 `get_kerning` refuses when not exactly one font is open (221), until T5. Defect A (GUI-made kerning missing from `font.kerning`) is fixed in 0.104 |
| **K13** | No font open | FontLab started, NO font open, listener running | HTTP 200 `{"open": false}` from the listener; the tool answers the `NO_FONT` text; no placeholder `Paper` font is read (since listener 0.105 every product route uses `CountFonts()`, P0.2) | DONE 2026-11-03: closing the only font in a running FontLab (227: `font_open: false`, reads and a create refused); test 244 (listener 0.110, server 0.36, FontLab 8.9.5), FontLab freshly started with no font open: `/font/current`, `/font/glyphs`, `/glyph/width`, `/glyph/sidebearings`, `/glyph/unicode`, `/glyph/outline` (each with `name=Paper`, the placeholder's glyph), `/kerning/pairs?pairs=A:V` and `/font/notdef` each gave HTTP 200 `{"open": false}`; `fontlab_status` `font_open: false`; `get_kerning` the no-font text; no dialog. OUTPUT: `[Glyphbridge] … reads: no font open: font info 1, glyph list 1, width 1, sidebearings 1, unicode 1, outline 1, kerning 1, .notdef check 1` (the reads sent without a client name) and `[local-agent-mode > Glyphbridge] … reads: no font open: font info 1, kerning 1`. Not covered: the write routes (T12) |
| **K14** | Real timings and FontLab's behaviour during big reads | `Measure-Command { Invoke-RestMethod ... }` as ONE validated line for 250 pairs and for 2000 pairs (POST, A5 style with a generated list); watch the FontLab window during the run | seconds per run; the server's timeout is `max(5, 5 + pairs/50)` s since server 0.33 (10 s for 250 pairs, 45 s for 2000): record whether the real time stays inside; whether FontLab freezes visibly | DONE 2026-11-03 (listener 0.110, FontLab 8.9.5, Arial the only open font, `table_size` 1370, master `Regular`). Timed with a Python script (`urllib`, `time.perf_counter`) around one POST each, instead of `Measure-Command`: the listener's time plus the local HTTP round trip, without the MCP server and the agent. **245**, 250 pairs (`A T V W Y L P F K R` × `a`–`y`): 0.079 s and 0.069 s, `count` 250, `errors` 0, 35 kerned, `side_effect_detected` false; the two replies byte-identical, and identical to an unplanned first run (0.065 s) sent before the prediction was written, because a font was open unnoticed. **246**, 2,000 pairs (`A`–`Z a`–`n` × `A`–`Z a`–`x`, body 24,011 bytes, reply 152,975 bytes): **0.084 s** against the 45 s limit, `count` 2000, `errors` 0, 50 kerned, A:V -152 as in K2, `side_effect_detected` false. The prediction (about linear, 0.3–1 s) was **wrong**: eight times the pairs took about the same time, so the cost is mostly per request (cause not investigated). The user watched FontLab during 246: it stayed responsive, nothing unusual. The timeout formula is left as it is (generous, costs nothing). Not covered: other fonts and machines, the time through the server and the agent |
| **K15** | Transport limits | LAST BLOCK: a POST body near 1,000,000 bytes (about 30,000 pairs) and one above it | at or below the limit the answer is complete; above it the body is cut and the answer is HTTP 400 "request body was not valid JSON" (stub-known only) | DROPPED 2026-11-03 by the user's decision ([archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md)): not run; the limit stays stub-tested only |
| **K16** | Encoding end to end | `text` with `+`, `&`, `%`, a space and a non-ASCII letter through GET with `[uri]::EscapeDataString` and through POST, and through the agent | the same characters arrive (UTF-8, a `+` unescaped in a GET address becomes a space: expected); the pairs list in the reply shows the real characters | DONE 2026-11-03 (listener 0.110, server 0.36, Arial, `table_size` 1370), text `A V+é&%`. **247**, the reference by glyph names (A:space, space:V, V:plus, plus:eacute, eacute:ampersand, ampersand:percent): `errors` 0, A:space -113 `glyph : glyph`, the other five 0 / `none`. **248**, GET with `[uri]::EscapeDataString` (`A%20V%2B%C3%A9%26%25`): equal to 247, `chars` showing the real characters. **249**, the same with a raw `+`: it arrived as a space (V:space, space:eacute; the other four pairs as 247), as expected. **250**, POST from Windows PowerShell 5.1 with `-ContentType 'application/json'`: HTTP 400 "request body was not valid JSON" (the body was not sent as UTF-8; predicted as possible). **250b**, the same with `; charset=utf-8`: equal to 247. **251**, `get_kerning` through Claude Code: equal to 247. **252**, a new Claude Desktop chat ("What is the kerning of every neighbouring pair in the text `A V+é&%`?"): the 6 pairs with their characters, values and sources as 247, no guessing; it noted that A and V are not neighbours because of the space and offered `AV` without reading it. Its tool calls were not seen; its words suggest `fontlab_status` before `get_kerning` (one call was predicted). All values but one are 0, so the check rests on the glyph names each character mapped to |

**Remaining K tests:** none. All are DONE (2026-11-03) except K15, which was dropped.

**P0.8 probe tests (not K tests):** 177–188 in the K9 font ([topics/kerning.md](topics/kerning.md) §9.6); 191 on Arial, the 13 K2 pairs through `/debug/trypkgkern`: both tables agree, DONE 2026-11-01 (§9.7); 192–197 in a new font (recipe below), step (c): the glyph : class exception wins over the class pair, defect B occurs on the left side too, and the exact glyph pair misses a glyph : class exception, DONE 2026-11-01 (§9.8); 198–218 in the same font with listener 0.103 (`/debug/trykerngroups`, class-name keys, the precedence of glyph : class over class : glyph in both creation orders, a "Kerning both" class, an added member), DONE 2026-11-01 (§9.9); 219–223 the live checks of the fix (listener 0.104 / server 0.33): L1 the test font, L5 a removed class member, L6 two fonts refused, L2 Arial's 13 pairs, L4 the Desktop agent; L3 (a fresh GUI-kerned font) is covered by L1, DONE 2026-11-01 (§10). P0.8 is done.

**Rebuild recipe for the step (c) font** (nothing is saved; repeat after any FontLab restart, with a NEW prefix each round, e.g. `kc2`):
1. Close every other font with the **X at the top left** of its font window (the File menu has no Close; the X at the top right closes something else). File > New Font.
2. Through the tools: `create_glyph` `kc1A`, `kc1B`, `kc1C`, `kc1D`; `draw_polygon` each with `[[50,0],[450,0],[450,700],[50,700]]`; `set_glyph_width` 500 each; `finish_changes` once.
3. Font window: select `kc1A`, Ctrl+click `kc1B`; Classes panel **+** > **Kerning Left** (FontLab names it `kc1A`); double-click the name and rename it `kc1lft`. The same for `kc1C` and `kc1D` with **Kerning Right** (named `kc1C`), renamed `kc1rgt`.
4. Glyph window with the text `/kc1A/kc1C`, Kerning tool, click the right glyph, **Left arrow** once: a class pair at -1; set it to -100 in the KERNING panel. Then **Ctrl + Left arrow** once: the exception `kc1A : kc1rgt` (nested, red) at -101; set it to -50.
5. Screen check with the text `/kc1A/kc1C/kc1A/kc1D/kc1B/kc1C`: the text bar shows with the **Element tool (V)**, not with the Text tool. With the Element tool, arrow keys and drags move the selected outline; touch neither. Do not press Ctrl+Z during the stage: it may undo a kerning edit. Alt + Left arrow keeps the left side as the current entry has it: on a pair whose entry is glyph : class it makes a glyph : glyph entry, so a class : glyph exception is made from a pair whose entry is the class pair (here kc1B–kc1C). The panel's **-** button (bottom left) removes the selected row. Double-clicking a value can reduce the text line to that one pair. The Classes panel's **+** also offers **Kerning both**; a class's members can be edited in its text line (`kc1E kc1F`, Enter).
6. Stage B: rename `kc1lft` to `kc1A` (the only change). The glyph's floating panel shows the old class name until a switch to the font window tab and back.

**Rebuild recipe for the K9 test font** (nothing is saved; repeat after any FontLab restart, with a NEW glyph prefix each round):
1. Close other fonts without saving; File > New Font (one font open).
2. Through the tools: `create_glyph` `kn1L`, `kn1R`, `kn1S`; `draw_polygon` each with `[[50,0],[450,0],[450,700],[50,700]]`; `set_glyph_width` 500 each.
3. Font window: select `kn1R` and `kn1S` (Ctrl+click). Classes panel: **+** > **Kerning Right**: FontLab names the class after the first member (`kn1R`). To avoid defect B, rename it (double-click the name) to `kn1grp`.
4. Glyph window, text `/kn1L/kn1R`, Kerning tool (AV), click the right glyph, **Left arrow** once: a class pair (bold, "(2)") at -1. Double-click the value in the KERNING panel, type -100.
5. Same pair, **Alt + Left arrow** once: an exception (red, nested, plain names) at -101. Double-click its value, type -50. (FontLab help: Alt = right side a glyph, Ctrl = left side a glyph, Ctrl+Alt = glyph : glyph.)
6. Read with `/debug/trypkgkern?a=kn1L&b=kn1R&go=yes` (and `b=kn1S`). Expected: -50 and -100 with the class named `kn1grp`. Tests of defect B need the class named `kn1R` (rename it back); `&mode=flags&flags=FF` then gives -50 for `kn1R` and `None` for `kn1S`.

### KW series: writing kerning (research, 2026-11-04, listener 0.122 / 0.123; results in [topics/kerning.md](topics/kerning.md) §13)

**Stage recipe** (nothing is saved; repeat after any FontLab restart with a NEW prefix, e.g. `ks2`): one new font (File > New Font, no other font open); through the tools `create_glyph` `ks1L`, `ks1R`; `draw_polygon` each with `[[0,0],[500,0],[500,500],[0,500]]`; `set_glyph_width` 500 each. Check `get_kerning` `ks1L:ks1R` 0 `none`, `table_size` 0. Screen checks: double-click a glyph in the grid, text `/ks1L/ks1R` in the glyph window's text field; the KERNING panel open on the right.

| Test | What | Result |
|---|---|---|
| 542, 543 | names only: `fgKerning` and `flPackage` docstrings | `set(pair, double)`, documented as returning an int; `kerningContainer()` |
| 544 | `/debug/trysetkern?a=ks1L&b=ks1R&value=-100&form=tuple&go=yes` | written: `None` → -100.0, `len` 0 → 1; `set` returned `None` |
| 545–547 | KERNING panel: as is, after a glyph window opened, after reopening the panel | no row |
| 546 | text line `/ks1L/ks1R` | about 100 units of overlap: applied |
| 548 | names only: `kern` in the `fontlab` and `fontgate` modules | none in `fontlab`; six in `fontgate` |
| 549, 550 | `/ks1R/ks1L` edge to edge; Kerning tool, Alt + Left arrow | GUI pair -1; the panel lists only that pair |
| 551 | `get_kerning` on both pairs | -100 and -1, `table_size` 2 |
| 552 | names only: `Update`, `flObject`, `flPackage` change members | `Update([fgGlyph\|fgFont\|flObject])` |
| 553–556 | `/debug/trykernrefresh` `container`, `update`, `changed`, `update` | no error, no panel row; `changed()` sets the container's `isChanged`, `Update` clears it |
| 557 | `get_kerning`, unsaved | -100 and +20, `table_size` 2 |
| 558 | File > Save As a new `.vfc` outside the repository | table and panel unchanged |
| 559 | close with the font window's X | no save question |
| 560 | File > Open Fonts… of that file | the panel lists both pairs, footer 2; `get_kerning` the same |
| 561 | S1 on the 560 file: (a) close with X, reopen; (b) `/debug/trysetkern?a=ks1L&b=ks1L&value=-50&form=tuple&go=yes`; (c) `get_kerning`; (d) close with X | (a) no question; the changed icon in the font's tab not blue; FontLab selects `.notdef` on opening; (b) `None` → -50.0, `len` 2 → 3; (c) -100, +20, -50, `table_size` 3; icon not blue, panel two rows; (d) **no save question** |
| 562 | reopen, `get_kerning` | -100, +20, `ks1L:ks1L` 0 `none`, `table_size` 2: the pair was lost |
| 563 | Undo on the reopened 560 file: (a) Edit menu; (b) `/debug/trysetkern?a=ks1L&b=ks1L&value=-50&form=tuple&go=yes`; (c) `get_kerning`; (d) Edit menu | (a) Undo and Redo greyed out; (b) `None` → -50.0, `len` 2 → 3; (c) -100, +20, -50, `table_size` 3; (d) **Undo still greyed out**, icon not blue, panel two rows; "Paste" had become an active "Paste Artwork", probably from a screenshot on the clipboard (inferred); cleanup close: no question |
| 564 | the `flags` form on the reopened 560 file: (a) reopen; (b) `/debug/trysetkern?a=ks1L&b=ks1L&value=-50&form=flags&go=yes`; (c) `get_kerning`; (d) screen | (a) icon not blue; (b) no error, `None` → -50.0, `len` 2 → 3, returned `None`; (c) -100, +20, -50, `table_size` 3; (d) icon not blue, panel two rows; cleanup close: no question |

**Open in the KW series:** pairs with classes; other masters; removing a pair.

### SK series: `set_kerning` live checks (2026-11-04, listener 0.124 / server 0.44; results in [topics/kerning.md](topics/kerning.md) §14)

On the saved KW file at the 560 stage (`ks1L:ks1R` -100, `ks1R:ks1L` +20), one font open unless stated.

| Test | What | Result |
|---|---|---|
| 565 | `set_kerning [["ks1L", "ks1L", -50]]` | set, 0 `none` → -50 `glyph : glyph`, `table_size` 2 → 3; OUTPUT `kerning ks1L:ks1L: 0 -> -50 (verified)`; icon not blue, panel two rows |
| 566 | `ks1L:ks1R` -80, then -100 | both set, `table_size` 3; after -80 the panel row still read -100 |
| 567 | `ks1L:ks1L` -12.5 | not set: the entry reads -13.0; change counted |
| 568 | `ks1L:ks1L` 12.5 | not set: 13.0 |
| 569 | `ks1L:ks1L` 12.4 | not set: 12.0 (whole units, nearest, halves away from zero) |
| 570 | `ks1L:ksZZ` -10 | refused: no glyph `ksZZ`; nothing changed |
| 571 | `ks1L:ks1R` -1001 | refused: larger than upm 1000; nothing changed |
| 572 | File > New Font in front (2 fonts); `.notdef:.notdef` -10; `get_kerning` | both refused (no file path); after closing it, `.notdef:.notdef` in the KW file `none`; the panel then listed three rows, 12 included |
| 573 | `ks1R:ks1R` -30; (b) the font tab and the editor tab; (c) File > New Font, then the KW font's tab | set, `table_size` 3 → 4; (b) panel three rows; (c) **four rows**, `-30` included; cleanup close: no question |
| 574 | `ks1L:ks1R` -80; the panel row; File > New Font, then the KW font's tab | set; the row read -100, then **-80** after the switch |
| 575 | server 0.45: `set_kerning [["ks1L", "ks1L", 12.4]]` | refused before sending ("whole font units"); `ks1L:ks1L` still 12 |
| 576 | server 0.45: `ks1L:ks1R` -100 | set, -80 → -100; the reply carries `matched_by` "only font" and the new panel wording |
| 577 | KW file reopened at the 560 stage; `set_kerning` `ks1R:ks1R` -30; File > Save As `kw-save-577.vfc` (outside the repository); close; reopen | set (`table_size` 2 → 3); saved (OUTPUT line); reopened: panel 3 rows with -30; `get_kerning` -30 `glyph : glyph`, `table_size` 3; no save question at any point |

### CP series: components (2026-11-09, FontLab 8.9.5, listener 0.126 / server 0.47; results in [topics/reading.md](topics/reading.md); the crash in [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §9)

Disposable, unsaved, one-master fonts, each lost afterwards. Two fonts: `cp1base` (a tool-drawn rectangle from (100, 50) to (400, 250), width 600) with `cp1comp` and `cp2comp` (empty, made by `create_glyph`); then a GUI-only font with `cp3base`, `cp3one` to `cp3four` and the tool-made `cp3five`. Components were added with Glyph > Add Component, X and Y 0. Rotation, slant, mirroring, vertical scale, several components in one glyph and other masters were not tested.

| # | Test | Predicted | Result |
|---|---|---|---|
| 606 | `/debug/currentshapes`, `cp1comp`, no offset | 1 shape, `is_component` true, identity; contours 1 (guess); layer nodes 4 or 0 | as predicted; layer nodes **4**; `is_composite` true; `shape_type` `ShapeContours`, the same as a plain shape |
| 607 | `get_glyph_outline cp1comp` | LSB 100, RSB −400, width 0, the 4 nodes; not `verified`; component count 1; a note that components are not included | numbers and nodes right; **`verified`, no component count, no note**: three predictions wrong, and the reply does not say the glyph is a component |
| 608 | Transform panel X 50, Y 30, Apply | LSB 150, RSB −450, ink x 150–450, y 80–280, `dx` 50, `dy` 30, `verified` (guess) | as predicted; FontLab showed Δ=(50,30); nodes at the moved position with `raw_x` / `raw_y`; `cp1base` unchanged |
| 609 | `/debug/walk` to `shapes[0].shapeData` of `cp1comp`: `componentGlyph`, `componentLayer`, `isComponent`, `isComposite`, `referenceCount` | `cp1base`; `Regular` or empty; true, true; 2 (guess) | `cp1base`, `Regular`, true, true; `referenceCount` **1** |
| 610 | control: the same read on `cp1base` | empty, empty, false, false; `referenceCount` 1 (guess) | empty, empty, false, false; `referenceCount` **2** |
| 611 | Transform panel X 0, Y 0, width 200%, Apply | left edge 150 or 300 | FontLab: LSB 100, RSB −700, Δ=(−100, 30); the tool agreed: `m11` 2, `m22` 1, `dx` −100, `dy` 30, ink x 100–700, y 80–280, `verified`, `componentGlyph` still `cp1base`. Both predictions of the panel's origin wrong |
| 612 | `create_glyph cp2comp` after `cp1comp` held a component, then Add Component `cp1base` on it | no crash | **FontLab crashed** a few seconds after OK. It offered a backup; the same steps on the recovered font crashed again (whether the listener was running then is not known). Both: Windows `c0000005`, `FontLab 8.exe`, offset `0xf5361d`. Font lost |
| 613 | fresh FontLab, listener confirmed unreachable; GUI only: `cp3base`, then components in `cp3one` and `cp3two` | weak lean to a crash | no crash; the Elements badge went 2, then 3 |
| 614 | as 613; `cp3one`'s component set to X 70, Y 30, 200%; a new GUI glyph `cp3three` gets a component | none | no crash; badge 4 |
| 615 | as 614, listener running, only `fontlab_status` sent; a new GUI glyph `cp3four` gets a component | no crash, badge 5 | as predicted |
| 616 | as 615; `create_glyph cp3five`, then Add Component `cp3base` on it | crash if `font.update()` is the cause | **crashed**: the same `c0000005` at `0xf5361d`. Font lost |
| 617 | new font: GUI-made `cp4base`, `cp4one` with a component; listener on; gated `/debug/trycreate how=plain name=cp4plain` (`font.createGlyph` and the glyph list, no `font.update()`); Add Component `cp4base` on it (how it was opened was not noted) | no crash (`font.update()` the suspect) | **crashed**, same address: `font.update()` is not needed. Prediction wrong. Font lost |
| 618 | new font, same setup with `cp5`; gated `/debug/tryrefresh stage=create how=Update_flGlyph name=cp5sync` (`font.createGlyph`, then one `fontlab.Update(<modern glyph>)`); opened from the grid; Layers & Masters panel empty for it; Add Component `cp5base` | slight lean to a crash, once the empty panel was seen | **crashed**, same address: this sync does not prevent it. Font lost |
| 619 | new font, same setup with `cp6`; `create_glyph cp6wide`, then `set_glyph_width cp6wide 500` (reply `layer_created: "Regular"`, width 500, synced); the panel listed `Regular`; Add Component `cp6base` | no crash if the missing layer is the cause; badge 3, LSB 123, RSB 150, width 500 | **no crash**; as predicted |
| 620 | listener 0.127 / server 0.48; new font, GUI-made `cp7base`, `cp7one` with a component; real `create_glyph cp7tool` (reply `layer_created: "Regular"`, `layer_name_source: "other glyphs"`, synced; the panel listed `Regular`; no width write); Add Component `cp7base` | no crash; badge 3, LSB 122, RSB −361, width 0 | **no crash**; as predicted |
| 621 | same font; `create_glyph cp7draw`, then `draw_polygon` from (100, 50) to (400, 250) into its empty layer | `verified`, no second `layer_created` | as predicted; synced |
| 622 | `set_glyph_width cp7draw 640` on the existing layer, then `get_glyph_outline` | 0 → 640, outline unchanged | as predicted; `verified`, LSB 100, RSB 240, ink x 100–400, y 50–250 |
| 623 | `check_notdef` after those creates | `empty`, one dialog | as predicted: `empty`, `dialog_shown` true; the `.notdef` still holds 0 layers |
| 624 | listener 0.128 / server 0.49; new font, GUI-made `cp8base`, `cp8one` with a component, no transform; `get_glyph_outline cp8one` | `is_component` true, `component_glyph` the source, one note, `verified` | as predicted: `cp8base`, layer `Regular`; ink x 128–318, y 171–363, LSB 128, RSB 182, width 500 |
| 625 | `get_glyph_outline cp8base` (plain) | `is_component` false, no component note | as predicted; the same geometry |
| 626 | `cp8one`'s component set to X 50, Y 30 in the small element panel; `get_glyph_outline` | LSB 178, RSB 132, ink x 178–368, y 201–393, the labels kept, `offset (50, 30)` | as predicted; FontLab showed 178 / 132 / 500 and Δ=(50,30); `verified` |

Reading: Add Component crashes on a glyph with no layer once the font already has a component; a glyph made by `font.createGlyph` has no layer. One run with a layer (619), in which the width call also set the width and synced. Not explained: `cp1comp`, also layerless and made before any component existed in its font, took a component without a crash (one run). Whether `delete_glyph` or `set_glyph_unicode` matter is not tested; 617 showed that `font.update()` is not needed. Listener 0.127 creates the layer in `create_glyph`: 620, with no width write, took a component without a crash (one run, one master). Not run live: multi-master, and `layer_note`.

**The small element panel** (bottom of the Glyph window; seen on `cp1comp` and `cp3one`): X and Y set the component's absolute offset, and width % its scale, keeping the offset: X 0, then 40, on `cp1comp` read LSB 200, then 240, and `dx` 0, then 40; on `cp3one` X 70, Y 30, width 200% gave LSB 376, RSB −280 as predicted. The rectangle moves while typing; LSB, RSB and Δ change on Enter or when the field loses focus. One attempt to set X, Y and width together on `cp1comp` changed nothing and left the source glyph in front; the single-field edits did not ([WATCH-POINTS.md](WATCH-POINTS.md)).

### MX series: Ö and Ü from shared components (2026-11-09, FontLab 8.9.5, listener 0.128 / server 0.49; results in [topics/reading.md](topics/reading.md))

One disposable, unsaved, one-master font holding only `.notdef` at the start; prefix `mx1`. Tool-drawn `mx1O` (width 700), `mx1U` (640) and `mx1dieresis` (two circles, 400); `mx1Odieresis` and `mx1Udieresis` empty at first. The person added the components with Glyph > Add Component and set X in the small element panel. Numbers are LSB / RSB / width. A "read" is `get_glyph_outline` or `get_glyph_sidebearings`.

| # | Test | Predicted | Result |
|---|---|---|---|
| 627 | `create_glyph`, `draw_path`, `set_glyph_width` for the three sources; read | `mx1O` ink x 50–650, y 0–700, 50 / 50 / 700; `mx1U` 60–580, 0–700, 60 / 60 / 640; `mx1dieresis` 70–330, 780–880, 70 / 70 / 400; all `verified` | as predicted |
| 628 | `create_glyph` for the two accented glyphs, Unicode 214 and 220, widths 700 and 640 | a layer on each | `layer_created: "Regular"`, as predicted |
| 629 | Add Component `mx1O` on `mx1Odieresis` | no crash, 50 / 50 / 700, labelled | as predicted on screen and in the read, `verified`; Elements badge on `mx1O` 2 |
| 630 | Add Component `mx1dieresis` on it | no crash, 2 components, ink y 0–880, dots at drawn place | as predicted, `verified`, 48 nodes; the read lists `mx1O` first, the Elements panel has `mx1dieresis` on top |
| 631 | by accident, X 150 on `mx1O` (set back to 0 afterwards) | `dx` 150, ink x 70–800, 70 / −100 / 700 | as predicted, `verified`, `dx` 0 on the other component; the panel still showed 50 / 50 |
| 632 | font tab, then back | panel 70 / −100 / 700 | as predicted; Elements panel Δ=(150,0) |
| 633 | X 150 on `mx1dieresis` | dots x 220–320, 380–480; 50 / 50 / 700 | numbers as predicted, Δ=(150,0) on screen; status **`unverified`**, not predicted: the box fits with and without the transform |
| 634 | Add Component `mx1U` on `mx1Udieresis` | `verified`, 60 / 60 / 640 | as predicted; read only, no screenshot |
| 635 | Add Component `mx1dieresis` on it | 2 components, dots at drawn place, `verified`, badge 3 if it counts uses | as predicted on screen and in the read; badges `mx1dieresis` 3, `mx1U` 2 |
| 636 | X 120 on `mx1dieresis` in `mx1Udieresis`; both glyphs read | dots x 190–290, 350–450; 60 / 60 / 640; `unverified`; Ö still 150 | as predicted; Δ=(120,0) on screen |
| 637 | names only, `/debug/classdir` on `flShape` | n/a | lists `inkBox([QTransform])` and `boundingBox` (QRectF); neither called |
| 638 | `set_glyph_sidebearings mx1dieresis` 270, −130 | source 270 / −130 / 400; Ö 50 / 20 / 700; Ü 60 / −10 / 640; `verified` | as predicted in the read. The source got an element offset `dx` 200, its nodes unmoved. Font tab: old numbers and thumbnails; back on the glyph tab: 60 / −10 / 640, right dot past the stem |
| 638b | restore: 70, 70 | source 70 / 70 / 400, `dx` 0; Ö 50 / 50, Ü 60 / 60 | source as predicted. **Ö stayed 50 / 20, Ü 60 / −10**, `verified`; prediction wrong. Unchanged after a re-read, a tab switch, closing and reopening the Ü tab (screen and read agree), and opening the source (screen 70 / 70 / 400) |
| 639 | GUI: Element tool, click a dot, X 10 in the small panel of `mx1dieresis` | 80 / 60 / 400; Ö 50 / 50; Ü 60 / 60 | as predicted (margins read, dot positions not); Δ=(10,0) |
| 640 | `set_glyph_sidebearings mx1dieresis` 260, −120 | Ö 50 / 30; Ü 60 / 0, if a non-zero offset reaches them | **Ö 50 / 50, Ü 60 / 60, unchanged**; source 260 / −120, drawn at once, Δ=(190,0); the bottom boxes stale at 80 / 60 and X 10. Theory dropped |
| 641 | names only: `flGlyph`, `flShape`, `flShapeData`, module `fontlab` | n/a | `bindDependencies()` on the three, `isUnbindedDependecies()` on `flGlyph`, `isUnbindedDependencies` on `flShape`; none called |
| 642 | gated `/debug/tryrefresh?stage=unicode&name=mx1Odieresis&value=214&go=yes`: one `fontlab.Update` on Ö; Ü the control | Ö 50 / 30 if `Update` helps; Ü unchanged | no error, Unicode 214; **no change** in either |
| 642b | `draw_path` two diamonds into `mx1dieresis` | refused | refused ("not KNOWN to be empty"), nothing changed |
| 643 | GUI: Contour > Convert > To Line on one circle of `mx1dieresis` | Ö 40 nodes, 50 / 30 / 700; Ü 34 nodes, 60 / 0 / 640 | as predicted, `verified`; both also took the offset of 640 |
| 644 | listener 0.129; gated `/debug/tryshapebox?stage=shapebox&name=mx1Odieresis&go=yes` | `mx1O` x 50–650, y 0–700; `mx1dieresis` x 410–670, y 780–880 | as predicted; no crash, `side_effect_detected` false; `top` holds the lower y; the layer's `componentsCount` read 0 |
| 645 | the same on `mx1Udieresis` | `mx1U` x 60–580, y 0–700; `mx1dieresis` x 380–640, y 780–880 | as predicted, no side effect |
| 646 | the same on `mx1dieresis` | x 260–520, y 780–880 | as predicted, no side effect |
| 647 | gated `stage=dependencies` on the source, Ö and Ü, in step | no prediction | a real bool, `false` on all three; no side effect |
| 648 | `set_glyph_sidebearings mx1dieresis` 280, −140 | Ö 50 / 10, Ü 60 / −20 if they follow; 50 / 30, 60 / 0 if they miss it | source 280 / −140; **Ö 50 / 30 / 700, Ü 60 / 0 / 640: missed** |
| 649 | `stage=dependencies` again on the three, out of step | no prediction | `false` on all three, as in 647; no side effect |
| 650 | `stage=shapebox` again on the three, out of step | the source moved, the composites' elements old | source x 280–540; Ö `mx1dieresis` x 410–670, Ü x 380–640. Source box plus offset would be 430–690 and 400–660: **the sum differs**, where it agreed in 644–646. No side effect |
| 651 | listener 0.130 / server 0.50; `get_glyph_outline` on Ö and Ü as left by 648 | `unverified`, `source_in_step` false; Ö 410–670 against 430–690 | as predicted; Ü 380–640 against 400–660; the reply tells the agent what to say; the identity components read true |
| 652 | GUI: X 0 on the element of `mx1dieresis`; both read | back in step, accent inside the base: `verified`, `element_boxes_checked` true, `source_in_step` true; 50 / 50 / 700, 60 / 60 / 640 | as predicted |
| 653 | `set_glyph_sidebearings mx1dieresis` 90, 50; Ö read | `unverified`, false, 220–480 against 240–500 if missed | **missed**, as described; `element_boxes_checked` still true; the reply carries `component_note` |
| 654 | `get_glyph_outline mx1U`, no components | unchanged, no new fields | as predicted, `verified` |
| 655 | GUI: width 50 % in the small panel on the element of `mx1dieresis` (meant for the component in Ü; see 656); Ü read, Ö margins | the composites follow; Ü dots x 175–305, `verified`, in step | as predicted; X read 20 in the panel; Ö 50 / 50 / 700 |
| 656 | GUI: width 40 % on the `mx1dieresis` component in Ü (X 120); read | `source_in_step` `"unknown"`, dots x 142–194, `verified` as before the build | as predicted; 60 / 60 / 640 on screen |

### S series: the changed icon and the save question (2026-11-09, FontLab 8.9.5, listener 0.130 to 0.133 / server 0.50 to 0.53; a new font each round; facts in [WATCH-POINTS.md](WATCH-POINTS.md))

| # | Step | Predicted | Result |
|---|---|---|---|
| 657 | new font; `/debug/trysync?stage=state` | package `isChanged` false, 1 glyph | as predicted; workspace false; icon dark |
| 658 | `create_glyph s1a_one`; state | flags false, 2 glyphs, icon dark | as predicted |
| 659 | GUI: Font > New Glyph `s1b_gui`; state; `/debug/walk` for `hasChanges` | icon blue, 3 glyphs; flags unknown | blue; all flags and `hasChanges` false on package and workspace |
| 659b | listener 0.131; `stage=state` on both glyphs; then close | history moved, `s1b_gui` showing it | package `hasHistoryStates` true, current 1, initial 0; workspace and both glyphs 0: **the glyph part wrong**. Closed: asked to save |
| 660 | new font; `create_glyph s2a_one`; state | package false, 0, 0; icon dark | current 0, initial 0, icon dark; `hasHistoryStates` true: **wrong** |
| 661 | `which=changes_applied` on the class, `s2a_one`; hover over the title | no crash, package history 0 → 1; icon unsure | no crash, `None`; package still 0: **wrong**; glyph `hasChanges` true, history 0 → 2 (current and initial); content unchanged; icon blue on the hover; Undo greyed out |
| 662 | close | asks to save | asked |
| 663 | control: new font; `create_glyph s3a_one`; state; hover; close, no call | flags and history unmoved, dark, no question | as predicted |
| 664 | new font; `create_glyph s4a_one`, `draw_polygon` square; state; outline; hover | `verified`, glyph `hasChanges` false, dark | as predicted |
| 665 | `which=changes_applied`, `s4a_one`; outline; hover | same nodes, `hasChanges` true, blue | as predicted; history 0 → 3 |
| 666 | `create_glyph s4b_one`; outline; state | the drawing survives | as predicted: 4 nodes, `verified`, 3 glyphs |
| 667 | close | asks to save | asked |
| 668 | listener 0.132 / server 0.51; new font; `create_glyph s5a_one`; state; close | `called` true, `glyph_has_changes` true; blue after a hover; asks to save | `called` true; `glyph_has_changes` false: **wrong**, and `save_question_note` came; glyph history 0 → 1; blue **without a hover**; asked |
| 669 | repeat on a new font, `s6a_one` | as 668: `glyph_has_changes` false, history 1 | `glyph_has_changes` true and history 0 → 2: **wrong**; no note; blue without a hover; asked |
| 670 | listener 0.132 / server 0.52; new font holding a GUI glyph; `create_glyph s7a_one` | `called` true, no `save_question_note`, whether `glyph_has_changes` reads true or false | as predicted; it read true, so the false case of 668 did not occur |
| 671 | `create_glyph s7b_one`; `draw_polygon` square | `verified`, `called` true, no note | as predicted; 4 nodes |
| 672 | `create_glyph s7c_one`; `set_glyph_width` 412 | 0 → 412, `called` true, no note | as predicted |
| 673 | `create_glyph s7d_one`; `draw_polygon`; `set_glyph_sidebearings` 50 / 70 | advance 320, `called` true, no note | as predicted |
| 674 | `create_glyph s7e_one`; `draw_path` with one cubic segment | `verified`, `nodes_match`, `called` true, no note | as predicted; 6 nodes, ink width 475 |
| 675 | `create_glyph s7f_one`; `set_glyph_unicode` 57344 | none → 57344, `called` true, no note | as predicted |
| 676 | `create_glyph s7g_one`; two writes to it: `draw_polygon`, then width 350 | each marked, no note, the outline stays | as predicted; read `verified`, left 100, advance 350. All 15 marks of 670–676: `glyph_has_changes` true |
| 677 | the person saves to a disposable file (Ctrl+S): icon blue → dark; `set_glyph_width s7a_one` 300, alone | 0 → 300, `called` true, no note, blue without a hover | as predicted |
| 678 | Ctrl+S, dark; `set_glyph_sidebearings s7b_one` 60 / 60, alone | advance 320, `called` true, no note, blue | as predicted |
| 679 | Ctrl+S, dark; `draw_polygon s7c_one`, alone | `verified`, right 112, advance 412, `called` true, no note, blue | as predicted |
| 680 | Ctrl+S, dark; `draw_path s7f_one`, alone | `verified`, `nodes_match`, `called` true, no note, blue | as predicted |
| 681 | Ctrl+S, dark; `set_glyph_unicode s7a_one` 57345, alone | none → 57345, `called` true, no note, blue | as predicted |
| 682 | close with X, after 681 only; Cancel | asks to save | asked; Cancel left the font open, unsaved |
| 683 | listener 0.132 / server 0.52; the font of 670–682, saved (dark); `delete_glyph s7g_one`, Yes; close with X | `deleted`, no mark, no note, dark, no question | as predicted; the delete was lost |
| 684 | new font; `create_glyph s8a_one`, `s8b_one`; the person saves | dark | as predicted |
| 685 | `delete_glyph s8b_one`, Yes | 3 → 2, no mark, dark | as predicted |
| 686 | gated `/debug/trynotify?stage=call&name=s8a_one&which=changes_applied&go=yes`, on a surviving, unchanged glyph | no crash, content unchanged, blue | `None`, no side effect, content unchanged; history 77 → 79, initial stays 77; **dark until a hover**, then blue |
| 687 | close with X; Cancel | asks to save | asked |
| 688 | listener 0.133 / server 0.53; new font; `create_glyph s9a_one`, `s9b_one`; saved; `delete_glyph s9b_one`, Yes; close with X; Cancel | `called` true, `via_glyph` `s9a_one`, no note, blue, asks | as predicted; blue at once, no hover. Setup: the first mark after the listener start (`s9a_one`) read `glyph_has_changes` false, with no note |
| 689 | saved; `delete_glyph s9a_one`, Yes, only `.notdef` left; close with X | `called` false with its reason, `save_question_note`, dark, no question | as predicted |
| 690 | new font; GUI glyph `s10a_brush`, one Power Brush stroke, its tab open; `create_glyph s10b_one`; saved; `delete_glyph s10b_one`, Yes; outline; `create_glyph s10c_one`; outline | `via_glyph` `s10a_brush`, three reads identical, still a brush element | as predicted; 117 nodes, fractions kept, 70 / −7 / 500 as in FontLab; blue at once; the Elements panel still shows the brush element |
| 691a | the font of 690 saved, dark, behind; a new font in front; `create_glyph s11a_one`, `s11b_one` | each gets its layer and is marked, as with one font | **wrong**: `layer_note`, no layer (the master name is used only with one font open), `called` false, `save_question_note` |
| 691b | GUI: open `s11a_one` in an editor tab; `create_glyph s11c_one` | layer from the other glyphs, marked | as predicted; the Layers panel then lists Regular |
| 691c | saved, blue → dark; `delete_glyph s11c_one`, Yes | `via_glyph` `s11a_one`; only the front font blue | as predicted; the font behind stayed dark |
| 692 | listener 0.133 / server 0.53; new font, the only one open; GUI glyph `s12a_brush`, one Power Brush stroke, its tab open; outline | `verified`, numbers equal to the panel, a brush element | as predicted; 77 nodes, 6 with fractions, 54 / 61 / 500 |
| 693 | saved, dark; `set_glyph_width` 540, alone; outline | 500 → 540, right 101, nodes identical, `called` true, no note, blue, brush kept | as predicted; the panel showed 54 / 101 / 540 without a tab switch |
| 694 | saved, dark; `set_glyph_sidebearings` 60 / 70, alone; outline | 60 / 70 / 515, `dx` 6, raw nodes identical, `called` true, no note, blue, brush kept | as predicted; the Elements panel Δ=(6,0); the Transform panel's X read 0, not 6 as guessed ([WATCH-POINTS.md](WATCH-POINTS.md)) |
| 695 | saved, dark; `set_glyph_unicode` 57346, alone, after the write and the read of 694; outline | none → 57346, nodes and `dx` identical, `called` true, no note, blue, brush kept | as predicted; the panel showed E002; F1 did not fire (one run) |
| 696, 697 | saved, dark; `draw_polygon`, then `draw_path`, on `s12a_brush`; outline | each refused, nothing changed, stays dark | as predicted; "not KNOWN to be empty"; 77 nodes, `dx` 6, 60 / 70 / 515; dark, brush kept |
| 698 | saved, dark; `set_glyph_width s12a_brush` 530, alone; close with X; Cancel | 515 → 530, `called` true, no note, asks to save | as predicted; asked, Cancel kept the font open |
| 699 | setup: `create_glyph s12b_one`, `s12c_one` (layers made, marked, no note); saved, dark; `set_glyph_sidebearings s12a_brush` 50 / 80, alone; close with X; Cancel | 50 / 80 / 515, `dx` −4, `called` true, no note, asks | as predicted; the panel 50 / 515 / 80, the Elements panel Δ=(-4,0); asked |
| 700 | saved, dark; `draw_polygon s12b_one`, alone; close with X; Cancel | `verified`, 4 nodes, 100 / −300 / 0, `called` true, no note, asks | as predicted; asked |
| 701 | saved, dark; `draw_path s12c_one`, alone; close with X; Cancel | `verified`, `nodes_match`, 6 nodes, ink width 475, `called` true, no note, asks | as predicted; asked |
| 702–706 | setup: `create_glyph s12d_one`, `s12e_one`; saved, dark; File > New Font, its icon dark; one click back on the first font; in one run on the font in front: `s12b_one` width 300 (702), sidebearings 50 / 50 (703), Unicode 57347 (704); `draw_polygon s12d_one` (705); `draw_path s12e_one` (706) | each lands in the front font, `fonts_open` 2, `called` true, no note; front blue, the font behind stays dark | as predicted; all five `verified` or re-read, no note; front blue, behind dark. Only the first write could turn the front icon blue |
| 707 | the font of 702–706 (blue, in front), an empty new font behind; close with X; Save | asks with two fonts open; closes; no file dialog | as predicted |
| 708 | `fontlab_status`, before the reopen | the other font in front, `fonts_open` 1, switch noted | as predicted |
| 709 | File > Open Fonts… the same file; 6 glyphs; outlines, Unicode | plain glyphs unchanged; `s12a_brush` 50 / 80 / 515, the same raw nodes and 6 fractions, `dx` −4, E002 | plain glyphs and Unicode as predicted (nodes, metrics, E003); brush: advance, `dx`, E002, 77 nodes and the brush element as predicted, the panel 50 / 515 / 80, Δ=(-4,0); **wrong for the nodes**: nearly all with new fractions, each under one unit away, left 50.466, right 80.362, ink width 384.171 |
| 710 | control: new glyph `s13a_brush`, one Power Brush stroke in the GUI, no tool write; outline | `verified`, equal to the panel, mostly whole units | as predicted; 84 nodes, 6 with fractions, 32 / 44 / 500, ink width 424 |
| 711 | close with X; Save; `fontlab_status`; File > Open Fonts… | asks; closes; no file dialog | as predicted; 7 glyphs |
| 712 | outline of `s13a_brush`; sidebearings of `s12a_brush` | same node count, brush kept, most nodes with fractions, ink width within one unit; `s12a_brush` still 50.466 / 80.362 | as predicted; 84 nodes, nearly all with fractions, 32.466 / 43.834 / 500, ink width 423.700, `verified`; `s12a_brush` unchanged (its nodes were not re-read) |
| 713 | close the empty new font behind; `fontlab_status` | closes, one font, icon of the saved font dark | as predicted |
| 714 | `set_kerning s12b_one : s12c_one` −30, alone; hover | 0 `none` → −30 `glyph : glyph`, table 0 → 1, reply warns; dark | as predicted, but `matched_by` `only font`, not `path` (wrong prediction: one font open); dark after a hover |
| 715 | gated `/debug/trynotify?stage=call&name=s12b_one&which=changes_applied&go=yes`, once, the pair's left glyph | `None`, no side effect, content unchanged, blue, perhaps after a hover | as predicted; **blue at once**; glyph `hasChanges` false → true, history 0 → 40; package flags unchanged |
| 716 | close with X; Cancel | asks | asked; the KERNING panel still empty |
| 717 | close with X; Save; File > Open Fonts…; `get_kerning` | −30 `glyph : glyph`, `table_size` 1, the panel lists it, 7 glyphs | as predicted |
| 718 | listener 0.134 / server 0.54; the font of 717, dark; `set_kerning s12d_one : s12e_one` −40 | 0 `none` → −40, table 1 → 2, `called` true, `via_glyph` `s12d_one`, no note, new point (2), blue | as predicted; `glyph_has_changes` false (the first mark after a listener start, as in 668 and 688); blue **only after a hover** |
| 719 | close with X; Cancel | asks | asked; the KERNING panel still lists one pair |
| 720 | Ctrl+S, dark; `set_kerning` the same pair and value | `changed` false, `called` false "no kerning entry is known to have changed", no note, `font_modified` false, stays dark | as predicted; the instruction still says closing loses the pair: a wording flaw |
| 721 | close with X, no question; File > Open Fonts…; `get_kerning` | −30 and −40, both `glyph : glyph`, `table_size` 2, the panel lists both | as predicted (saved by the Ctrl+S of 720, not at the question) |
| 722 | listener 0.134 / server 0.54; the font of 721, just reopened, dark; mouse on Claude Desktop, FontLab unfocused; new pair `s12c_one : s12d_one` −20, alone | `called` true, `via_glyph` `s12c_one`, no note; icon not predicted | as predicted; dark until a hover |
| 723 | Ctrl+S, dark; same conditions; existing pair `s12b_one : s12c_one` −30 → −35, alone | `called` true, `via_glyph` `s12b_one`, no note, table unchanged | as predicted; dark until a hover. Saved and reopened by the person: −35 and the −20 of 722 read back, the panel lists both |
| 724 | just reopened, dark; FontLab focused, mouse still in the grid (write 20 s after the person's reply); new pair `s12e_one : s12b_one` −15 | `called` true, no note; icon not predicted | as predicted; **blue at once** |
| 725 | Ctrl+S, dark; FontLab focused, mouse still; existing pair −15 → −25 | blue at once, if focus were the cause | **wrong**: dark until a hover; the focus idea is dropped |
| 726 | Ctrl+S, dark; mouse on Claude Desktop, FontLab unfocused; new pair `s12c_one : s12e_one` −10 | dark until a hover | as predicted |
| 727 | listener 0.134 / server 0.55; existing pair `s12c_one : s12e_one` −10 → −12 | `called` true, `via_glyph` `s12c_one`, marked point (2), point (4), no note | as predicted; the icon was not observed in this run |
| 728 | the same pair and value again | `changed` false, `called` false, point (2) "changed no entry", no point (4), no note, `font_modified` false | as predicted |

### KP series: the KERNING panel (2026-11-10, FontLab 8.9.5, a saved disposable font, one master; listener 0.134 to 0.136 / server 0.55 to 0.57; results in [topics/kerning.md](topics/kerning.md) §14)

"No row" means the panel did not list the pair after a hover over the panel. Probe: `/debug/trynotify?stage=call&name=p1a_one&which=W&on=class&go=yes`, plus `&id_from=fg` from 737.

| # | Step | Predicted | Result |
|---|---|---|---|
| 729 | names only: `/debug/classdir?name=flItems`, docstrings of 15 members | the four calls exist with the probe's arguments | as predicted; no name mentions kerning or classes; `notifyFontSelected(uint id)`, `notifyPackagesUpdated()`, `notifyFeaturesChanged(uint, bool)`, `notifyModelChanged()` seen |
| 730 | new `p1a_one`, `p1b_one`; `set_kerning p1a_one : p1b_one` −30 | set, no row | as predicted; table 5 → 6, footer 5 |
| 731 | `glyph_updated`, object ids | no error, no row | **wrong on the error**: `SystemError` "returned a result with an exception set"; no side effect; no row |
| 733 | `package_updated`, the `flPackage` (run before 732) | no error, **a row** | no error, no side effect; **wrong: no row**. The grid selection moved by the person's click; those clicks refreshed nothing |
| 732 | `package_content`, object id | `SystemError`, no row | as predicted |
| 734 | `workspace_has_changes` | no error, no row | as predicted |
| 735 | names only: `flPackage`, `flWorkspace`, `flGlyph` docstrings | another id-like name; no "set current package" | `fgId` `int`, `findFgId(uint)`, `findPackageId(uint)`, `fgGlyphId` `FgTypeId`, `id` "object id"; `activateNext`, `activatePrev` unexplained |
| 736 | listener 0.135; `stage=ids&name=p1a_one&go=yes` | `fgId` small, `findPackageId` returns this package | as predicted: `fgId` 1, `fgGlyphId` 11, `same_package` true, no side effect |
| 737 | `font_selected`, `fgId` 1 | no error, no row | as predicted |
| 738 | `package_content`, `fgId` 1 | no error, no row | no error; **wrong: a row appears**, footer 6, no hover (the panel sat a little higher afterwards) |
| 739 | `p1b_one : p1a_one` −20 | set, no row | as predicted; table 7, footer 6 |
| 740 | `font_selected` alone, repeat of 737 | no row | as predicted, after a wait |
| 741 | `package_content`, same pair | a row, footer 7 | as predicted, the mouse on Claude Desktop |
| 742 | `p1a_one : p1a_one` −10 (no row, footer 7), then `package_content` with no `font_selected` between | a row, footer 8 | as predicted |
| 743 | new listener run; −10 → −15 (row still −10, after a hover), then `package_content` | row −15, footer 8 | as predicted, at once |
| 744 | 0.136 / 0.56; `p1b_one : p1b_one` −25 | row at once, `called` true, "was asked" text | as predicted; footer 9, no hover; `glyph_has_changes` false (first mark after a listener start) |
| 745 | −25 → −28 | −28 at once | as predicted |
| 746 | −28 again | no calls, panel unchanged | as predicted; point (1) still said the panel "does not show it yet": a wording flaw, fixed in 0.57 |
| 747 | two saved fonts, the test font in front; `s12b_one : p1a_one` −33 | `matched_by` `path`, row at once; the other font does not gain it | as predicted; table 10; the other font's list empty, footer 0. Its `fgId` was not read |
| 749 | font saved, icon dark; mouse on Claude Desktop, FontLab unfocused; new `s12c_one : p1a_one` −11 | blue at once | as predicted |
| 750 | same conditions; −11 → −13 | blue at once | as predicted; footer stays 11 |
| 751 | same; new `s12d_one : p1a_one` −14 | blue at once, footer 12 | as predicted |
| 752 | same; −14 → −16 | blue at once | as predicted |
| 753 | same; new `s12e_one : p1a_one` −17 | blue at once, footer 13 | as predicted |
| 748 | server 0.57, FontLab freshly started and the font reopened (the pair of 753 read back); `s12b_one : p1b_one` −9, the mouse off FontLab | row at once, blue at once, no hover note | as predicted; table 13 → 14, footer 14 |
| 754 | −9 again | no calls, point (1) "already set" | as predicted, `font_modified` false |

### OS series: open contours through a save and reopen (2026-11-10, FontLab 8.9.5, listener 0.136 / server 0.57, through Claude Code; a font made with File > New Font, one master, prefix `os1_`; results in [topics/geometry.md](topics/geometry.md) §8g)

| # | Step | Predicted | Result |
|---|---|---|---|
| 755 | other font closed; File > New Font, saved by the person to a disposable file; `fontlab_status`, `list_glyphs` | one font, a path, only `.notdef` | as predicted |
| 756 | `create_glyph os1_v`; `draw_path` the open V (24, 482), (132, 69), (228, 462); outline | `verified`, `closed` [false], 3 `On` nodes, 24 / −228 / 0, `svg_path` without Z, `called` true, no note | as predicted |
| 757 | `create_glyph os1_arch`; `draw_path` the open arch On (105, 104), Curve (105, 280), Curve (398, 255), On (398, 104); outline | `verified`, `closed` [false], box 105 / 398 / 104 / 226.804, last node `smooth` false | as predicted |
| 758 | `create_glyph os1_mix`; `draw_path` the open V and a closed counterclockwise square (300, 0) to (450, 150); outline | `closed` [false, true], `verified`, box 24 / 450 / 0 / 482 | as predicted |
| 759 | control: `create_glyph os1_gui`; the person draws an open V with the Pen tool; outline | `verified`, `closed` [false] | as predicted: (38, 451), (150, 97), (243, 407), 38 / −243 / 0 |
| 760 | close with X; Save | asks; no file dialog; closes | as predicted |
| 761 | `fontlab_status` | `font_open` false | as predicted |
| 762 | File > Open Fonts… the file; `fontlab_status`, `list_glyphs` | 5 glyphs | as predicted; FontLab reopened the `os1_gui` editor tab by itself |
| 763 | outlines of the four glyphs | identical to 756–759, `verified` | as predicted: nodes, kinds, smooth and `closed` flags, boxes and margins identical |
| 764 | the person's screenshot, `os1_mix` selected | the Elements panel lists an open "3/3" and a closed "4/4" with different icons | as predicted; the bottom bar 24 / 0 / −450 |

### RT series: rotated components (2026-11-10, FontLab 8.9.5, listener 0.136 / server 0.57, through Claude Code; the disposable font of the OS series, one master, prefix `rt1_`; results in [topics/reading.md](topics/reading.md) "Components: rotation")

Rotations were set in the Transform panel with Apply, its origin selector left at the bottom-left dot. The person saved the font once, before 769 (Ctrl+S, seen in the OUTPUT panel).

| # | Step | Predicted | Result |
|---|---|---|---|
| 765 | `create_glyph rt1_base`; `draw_polygon` (100, 50) to (400, 250); width 600; outline | `verified`, 100 / 200 / 600 | as predicted |
| 766 | `create_glyph rt1_curve`; `draw_path` the bulging square of the tool description; width 600; outline | `verified`, ink width 475, y 0–400 | as predicted; 0 / 125 / 600 |
| 767 | `create_glyph rt1_one`; the person: Add Component `rt1_base`, X 0, Y 0; outline | no crash; `is_component` true, identity, `source_in_step` true | as predicted; the panel 100 / −400 / 0 |
| 768 | rotation 90°, Apply; the person's screenshots; outline | m11 ≈ 0, m22 ≈ 0, \|m12\| 1; 200 × 300; `verified`; `source_in_step` `"unknown"`; direction not predicted | as predicted: m12 1, m21 −1, offset (150, −50), counterclockwise; ink −100–100 × 50–350; the panel −100 / −100, Δ=(150,−50). The first screenshot, said to be after Apply, showed the field at 90 and the shape not turned; the second, after a return to FontLab, turned. Not settled; 769 showed no lag |
| 769 | `create_glyph rt1_two`; the person adds `rt1_base` and types 30 without Apply; reads at 45 s and 75 s, then Apply with reads every 15 s; outline | 359.808 × 323.205, `verified` | the first reads: identity (Apply not yet clicked); after Apply every read showed the 30° matrix from the first, within 15 s; the canvas turned at once; offset (38, −43); ink −0.397–359.410 × 50.301–373.506, `verified` |
| 770 | `create_glyph rt1_three`; the person adds `rt1_curve` and rotates it 30° | 554.026 × 546.410, `verified` | as predicted: ink −200–354.026 × 0–546.410, offset (0, 0); the panel −200 / −355 (rounded) |
| 771 | `create_glyph rt1_four`; the person adds `rt1_base` twice; the second: width 30 %, height 30 %, rotation 90°, Apply; then X 250 and Y 80 in the small element panel | inside the first, x 175–235, y 110–200; `unverified`, `element_boxes_note` | after Apply as expected (Δ=(115,20), small); **wrong** after X and Y: the scale was dropped (m11 0, m12 1, m21 −1, m22 0, offset (250, 80)), the component full size at 0–200 × 180–480; the glyph `verified`, 0–400 × 50–480. The inside case was not reached |

### T9 series: save and reopen of a font made by `flPackage()` (2026-11-10, FontLab 8.9.5, listener 0.136 / server 0.57, through Claude Code; one master, prefix `t9a_`; results in [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8k)

| # | Step | Predicted | Result |
|---|---|---|---|
| 772 | no font open, listener freshly started; `fontlab_status` | reachable, 0.136 / 0.57, `font_open` false | as predicted |
| 773 | gated `/debug/tryfont?stage=construct&go=yes` | `CountFonts` 0 → 1, master `Regular`, path empty | as predicted: upm 1000, 1 glyph, `fileName` "Unnamed Regular.xfo", `hasPackage` true; the font window "Unnamed Regular" opened |
| 774 | `fontlab_status`, `list_glyphs` | 1 font, no path, only `.notdef` | as predicted |
| 775 | `create_glyph t9a_box`, `draw_polygon` (100, 0) to (500, 700), width 600, sidebearings 60 / 40, Unicode E000; `create_glyph t9a_curve`, `draw_path` the bulging square from x 50; `create_glyph t9a_open`, `draw_path` the open arch of 757; widths 620 and 500; outlines | every write verified and marked; the first glyph's layer `Regular` from the package master | as predicted: `layer_name_source` "package master", then "other glyphs"; `called` true eleven times (`glyph_has_changes` false only on the first create); all three `verified` |
| 776 | close with X | FontLab asks; a file dialog, since there is no path | as predicted; the dialog "Save Font File" offered the name `Unnamed-Regular` and FontLab Compact (*.vfc); the person saved; the font closed |
| 777 | `fontlab_status` | `font_open` false | as predicted |
| 778 | File > Open Fonts… the file; `fontlab_status`, `list_glyphs`, three outlines, `check_glyph_unicode t9a_box` | a path, 4 glyphs, everything as in 775 | as predicted: nodes, `closed` flags, boxes, margins, widths and E000 identical, all `verified`. The layer name was not re-read |

### EX series: open contours on export (2026-11-10, FontLab 8.9.5, listener 0.136 / server 0.57, through Claude Code; the saved font of the T9 series, one master, prefix `ex1_`; results in [topics/geometry.md](topics/geometry.md) §8g)

The person exported with File > Export > Export Font As…, default settings, only the profile chosen, to a disposable folder outside the repository. The exported files were read twice: by a read-only standard-library script outside the repository (TrueType `glyf`, CFF charstrings), and by FontLab after File > Open. The OUTPUT panel printed only FontLab's line "Font has been successfully exported to: …" for each export.

| # | Step | Predicted | Result |
|---|---|---|---|
| 779 | `fontlab_status`, `list_glyphs` | a new unsaved font, only `.notdef` | **wrong, no effect on the test**: the saved T9 font, 4 glyphs |
| 780 | `create_glyph ex1_v`; `draw_path` the open V of 756 | `verified`, `closed` [false], 3 nodes | as predicted; advance 0 |
| 781 | `create_glyph ex1_mix`; the open V and the closed square of 758 | `closed` [false, true], `verified` | as predicted |
| 782 | control: `create_glyph ex1_sq`, the closed square alone | `verified`, `closed` [true] | as predicted |
| 783 | the person: export, profile **TrueType** | a `.ttf`; a warning about open contours possible | `t9a.ttf`; no warning, only the success line |
| 784 | the script reads the `.ttf` | each open contour closed by an implicit segment (the V a 3-point triangle); dropped or outlined as alternatives | **wrong: dropped.** `ex1_v` and `t9a_open` (the open arch of 775) empty; `ex1_mix` only the square; `ex1_sq` unchanged. The squares clockwise, cubics turned quadratic, `t9a_box` named `uniE000`, `.null`, `uni000D`, `space` added, 10 glyphs |
| 785 | the person saves and closes the `.vfc`, opens the `.ttf` | one font, the `.ttf` | as predicted (the save was not planned; harmless) |
| 786 | outlines of the four glyphs in the `.ttf` | as in 784 | as predicted: both empty, the squares `verified` and clockwise; FontLab lists `.null` as `NULL` |
| 787 | the person closes the `.ttf` and reopens the `.vfc`; outlines of `ex1_v`, `ex1_mix` | the open V intact | as predicted: nodes and `closed` flags as in 780, 781, `verified` |
| 788 | the person: export, profile **OpenType PS** | `ex1_v` and `t9a_open` empty, `ex1_mix` only the square; or the V kept as a closed path | `t9a.otf`; no warning, only the success line |
| 789 | the script reads the `.otf` | as predicted in 788 | as predicted: dropped; the squares counterclockwise, cubics kept, null glyph `uni0000`, 10 glyphs |
| 790 | the person opens the `.otf` (the `.vfc` behind); outlines | as in 789 | as predicted, `fonts_open` 2 |
| 791 | the person closes the `.otf` | the `.vfc` left open | as predicted: `fontlab_status` before 792 showed one font, `t9a.vfc` |

### PB series: Power Brush fractions at load (2026-11-10, FontLab 8.9.5, listener 0.136 / server 0.57, through Claude Code; the font of the EX series, one master, prefix `pb1_`; results in [topics/reading.md](topics/reading.md) §8p)

No tool wrote to the brush glyphs. The `.vfj` file was read read-only as JSON, outside the repository. FontLab's Thickness tool sets only local thickness (its tooltip), so no second brush could be set; `pb1_b` uses the default brush too.

| # | Step | Predicted | Result |
|---|---|---|---|
| 792 | the person: Font > New Glyph > Create Blank `pb1_a`, one Power Brush stroke, default brush | n/a | drawn; the panel 117 / 112 / 500 |
| 793 | the same for `pb1_b` (the plan said another brush width: not available) | n/a | drawn, thickness unchanged; the panel 52 / 88 / 500 |
| 794 | outlines | `verified`, mostly whole units, a few fractions | as predicted: `pb1_a` 75 nodes, 6 fractional (control points), 117 / 112, ink width 271; `pb1_b` 71 nodes, 18 fractional, 52 / 88, ink width 360; one brush element (`is_composite` true) each |
| 795 | the person: File > Save As, FontLab JSON, `pb1.vfj` | the font stays open | as predicted; OUTPUT "is saved to" the file |
| 796 | the `.vfj` read as text | the stroke stored; whole-unit or no outline nodes; or fractional nodes as the alternative | **half right**: each glyph stores its outline as in memory (the same 6 and 18 fractions, written to 6 significant digits, e.g. 295.232 for 295.23195…) **and** its open skeleton in whole units (9 and 12 nodes) with `"strokeBrush": "50,50,60,1,1,100,100,100,100,100"` |
| 797 | outline of `pb1_a` | unchanged | as predicted (`pb1_b` not re-read) |
| 798 | the person closes with X (no question) and opens `pb1.vfj` | reopens | as predicted |
| 799 | outlines; the person reads the panel | nearly all nodes fractional; `pb1_a` gains .466 on the left; `pb1_b` another fraction if the brush sets it; the panel in whole numbers | node counts 75 and 71 kept, **every node fractional**, each under one unit away, `verified`; `pb1_a` 117.023 / 112.466, ink width 270.511 (**wrong**: .466 on the right, not the left); `pb1_b` 52.466 / 88.466, ink width 359.068 (no second brush, so not a test of the brush); on both, x extremes end in .466 / .534 and y extremes in .472 / .528; the panel 117 / 112 and 52 / 88, in the grid bar and the editor |

### Server 0.58 check (2026-11-10, FontLab 8.9.5, listener 0.136 / server 0.58, through Claude Code after a full restart of Claude Desktop; `pb1.vfj`, prefix `ex2_`)

| # | Step | Predicted | Result |
|---|---|---|---|
| 800 | `fontlab_status` | 0.136 / 0.58 | as predicted |
| 801 | `create_glyph ex2_v`; `draw_path` the open V of 756 | `verified`, `closed` [false], the new `agent_instruction` (export drops open contours) | as predicted, nothing else changed. The `draw_path` description loaded in this Claude Code session after one restart still had the 0.57 text (stale tool description) |

### PB2 series: a `.vfc` against a `.vfj` at load (2026-11-10, FontLab 8.9.5, listener 0.136 / server 0.58, through Claude Code; a font made with File > New Font, one master, prefix `pb2_`; stage A of three, stages B and C below; results in [topics/reading.md](topics/reading.md) §8p)

No tool wrote anything (the change counter stayed at 2). Both files were saved from the same font in memory, to a disposable folder outside the repository, and each was reopened alone with File > Open Fonts… The `.vfc` itself was not read (binary). The PB line "x extremes end in .466 / .534" (799) holds only for the right extreme: `pb1_a` ended in .023 on the left.

| # | Step | Predicted | Result |
|---|---|---|---|
| 802 | `fontlab_status` | 0.136 / 0.58, no font open | as predicted |
| 803 | the person: File > New Font, Encoding None | one unsaved font | as predicted: "Unnamed Regular", no path, `.notdef` only |
| 804 | the person: Create Blank `pb2_a`, one Power Brush stroke, default brush | drawn | the panel 55 / 124 / 500 |
| 805 | outline | `verified`, mostly whole units, a few fractional control points | as predicted: 66 nodes, 4 fractional (control points), ink box 55..376 × 125..438, 55 / 124 / 500, one brush element, identity |
| 806 | the person: File > Save As, FontLab JSON, `pb2.vfj` | the font stays open | as predicted (6,196 bytes) |
| 806b | the `.vfj` read as text | as 796 | as predicted: the outline as in memory (fractions to 6 significant digits, `56.0409 330.065`), an open skeleton in whole units (11 node entries), the default `strokeBrush` |
| 807 | the person: File > Save As, FontLab Compact, `pb2.vfc` | the font stays open, its path the `.vfc` | as predicted (7,578 bytes) |
| 808 | outline | as 805 | as predicted |
| 809 | the person closes with X, opens `pb2.vfc` | no question | as predicted; FontLab reopened the `pb2_a` tab by itself |
| 810 | outline; the person reads the panel | every node fractional, count kept; x extremes .466 / .534, y .472 / .528; the panel 55 / 124 / 500 | 66 nodes, **every node fractional**, each under one unit away, `verified`; 55.211 / 124.466 / 500, ink box 55.211..375.534 × 125.101..437.528: **half right**, the right and top end in .534 / .528, the left and bottom in .211 / .101; the panel 55 / 124 / 500 in the grid bar and the editor |
| 811 | the person closes with X, opens `pb2.vfj` | no question | as predicted; `font_note`: another font with the same name, from a different file |
| 812 | outline | identical to 810 | as predicted: **identical node by node, to full precision** |

**Stage B: another brush** (2026-11-10, the same session and font, `pb2.vfj` open; saved as `pb2b.vfj` next to the other files; no tool wrote anything).

| # | Step | Predicted | Result |
|---|---|---|---|
| 813 | the person selects the Brush tool (B) and hovers over its property bar; then Window > Panels; then Window > Panels > Brush | brush fields in the bar, or a panel | the bar picks only the kind: Simple brush, Power brush (editable), Erasing brush, Soft brush. **Window > Panels > Brush** shows an ellipse marked 60° and 50%, a size field 50 and a slider. Window > Panels also lists Stroke (not opened) |
| 814 | the person: Create Blank `pb2_b`, its empty editor in front | an empty glyph | as predicted: 0 / 0 / 500, no element |
| 815 | the person: Brush panel size 50 → 80, Enter | the field 80; `pb2_a` unchanged | as predicted: `pb2_a` identical to 812 |
| 816 | the person: one Power Brush stroke in `pb2_b` | drawn | the panel 41 / 13 / 500 |
| 817 | outline | `verified`, mostly whole units | as predicted: 55 nodes, 12 fractional (control points), ink box 41..487 × 62..505, one brush element |
| 818 | the person: File > Save As, FontLab JSON, `pb2b.vfj` | `pb2.vfj` kept | as predicted (9,901 bytes; the older files unchanged) |
| 819 | `pb2b.vfj` read as text | `pb2_b`'s `strokeBrush` begins with 80, `pb2_a`'s with 50 | as predicted: `"80,50,60,1,1,100,100,100,100,100"` and `"50,50,60,…"`; `pb2_b`'s skeleton in whole units (7 entries). Not predicted: `pb2_a`'s stored outline now has a fraction in every coordinate (132 numbers), the outline rebuilt at the 811 load |
| 820 | the person closes with X (no question) and opens `pb2b.vfj` with File > Open Fonts…; outlines; the person reads the grid bar and the editor | `pb2_a` as 812; `pb2_b` fractions other than .534 / .528 | as predicted: `pb2_a` identical to 812; `pb2_b` 55 nodes, every node fractional, `verified`, **40.546 / 12.546** / 500, ink box 40.546..487.454 × 61.951..505.049 (each side 0.454 out, top and bottom 0.049 out). The grid bar and the editor: **40 / 12 / 500** |
| 821 | the person: size 80 → 50 (asked to click empty canvas first if the stroke was selected) | the field 50; `pb2_b` unchanged | **wrong**: FontLab rebuilt `pb2_b`'s stroke with size 50 at once: 60 nodes, ink box **50..478 × 75..492 in whole units**, a few fractional control points, 50 / 22 / 500, `verified`. The stroke's element stays the active one without a selection. Closed with Don't Save at FontLab's question (822a) |

**Stage C: how the panel shows fractions** (2026-11-11, FontLab 8.9.5, listener 0.136 / server 0.58, through Claude Code; a font made with File > New Font, prefix `pb3_`; never saved).

| # | Step | Predicted | Result |
|---|---|---|---|
| 822 | the person: File > New Font, Encoding None | one unsaved font | as predicted |
| 823 | `create_glyph pb3_c` | created | as predicted, layer `Regular`, marked |
| 824 | `draw_path`: a curve from (100, 0) to (100, 200) with controls at x 49, a line to (300, 200), a curve to (300, 0) with controls at x 351 | `verified`, `nodes_match` | as predicted: 8 nodes, nothing rounded |
| 825 | outline | ink x 61.75..338.25 | as predicted, `verified`, y 0..200. Not predicted: **advance 0**, so RSB −338.25 |
| 827a | the person reads the grid bar | 61 / 0; RSB −338 if truncated, −339 if rounded down | **61 / 0 / −339**: rounded down |
| 826 | `set_glyph_width pb3_c 300`; `get_glyph_sidebearings` | RSB −38.25 | as predicted: 61.75 / −38.25 / 300 |
| 827b, c | the person reads the grid bar, then the editor | 61 / 300 / −39 | as predicted, in both |
| 828 | `finish_changes` (3 changes); the person closes with X | FontLab asks | as predicted; Don't Save |

### Server 0.59 check (2026-11-11, FontLab 8.9.5, listener 0.136 / server 0.59, through Claude Code after a full restart of Claude Desktop; a font made with File > New Font, prefix `sb1_`; never saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 829 | `fontlab_status` | 0.136 / 0.59 | as predicted, no font open |
| 830 | `create_glyph sb1_c`; `draw_path` the `pb3_c` shape; `get_glyph_sidebearings`; `finish_changes`; the person closes with X | 61.75 / −338.25 / 0 with the new `note`; FontLab asks | as predicted; Don't Save. The `get_glyph_sidebearings` description loaded in this Claude Code session after one restart still had the 0.58 text (stale tool description) |

### NF series: how new fonts are named, File > New Font and `flPackage()` (2026-11-11, FontLab 8.9.5 in Demo mode, listener 0.136 / server 0.59, through Claude Code; no File > Save stage, nothing saved; results in [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8k)

| # | Step | Predicted | Result |
|---|---|---|---|
| 831 | no font open; File > New Font, the user sets Encoding None; `fontlab_status`, `/debug/tryfont?stage=state`, `/font/current` | 1 font, no path, current | as predicted: `Unnamed Regular`, `ffn` "Unnamed Regular", `psn` "Unnamed-Regular", `fileName` "Unnamed Regular.xfo", upm 1000, 750 / −250 / 700 / 500; `constructed` false |
| 832 | a second File > New Font, the user sets Encoding None | (a) the same name, or (b) a unique one | (b): title bar `Unnamed1 Regular`, family `Unnamed1`, `psn` "Unnamed1-Regular", `fileName` "Unnamed1 Regular.xfo"; FONTS panel "Unnamed1 (one font)" |
| 833 | `fontlab_status`, the probe state, `/font/current` | the new font current | as predicted: `fonts_open` 2, `font_changed` from `Unnamed Regular`; `/font/current` gave `package_names_unavailable` (no path to match) |
| 834 | gated `/debug/tryfont?stage=construct&go=yes`, the two fonts open | `CountFonts` 2 → 3; (a) `Unnamed2 Regular` or (b) `Unnamed Regular` | (a): `Unnamed2 Regular`, `psn` "Unnamed2-Regular", current, its tab in front (screenshot), FONTS panel 1/3; the tab showed Encoding None, cause not settled |
| 835 | listener restarted; the user set the `Unnamed2` tab to Encoding Type 1 Adobe Standard; the same construct | `Unnamed3 Regular`, in front; Encoding Type 1 Adobe Standard (taken over), None (the API font's own) or Latin Simple (the GUI default) | `Unnamed3 Regular`, `psn` "Unnamed3-Regular", current, in front, FONTS panel 1/4; Encoding **None** |

### EN series: can the API set the Font window's encoding? (2026-11-11, the same stage as NF, five fonts open at the end; names-only probes, nothing constructed or changed; results in [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8k, E1)

| # | Step | Predicted | Result |
|---|---|---|---|
| 836 | `/debug/fldir?contains=encod,codepage,codepg`, `/debug/moddir?contains=encod,codepage`, `/debug/fontdir?stage=dir` | unknown | no encoding name in the `fontlab` module; the legacy font has a member `coding` |
| 837 | `/debug/fontdir?stage=sub&attr=coding`, then `memberdir` `encoding` | unknown | an `fgCoding`: `cmaps`, `codepageRange`, `encoding` (an `fgExtMapUIntToString`), `encodingType` (`encDefault` / `encStandard` / `encCustom`), `importedEncoding`, `unicodeRange`: the font's own encoding data, not the window's |
| 838 | `/debug/classdir` of `flPreferences`, `flWorkspace`, `MainWindow` | unknown | `flPreferences` (555 names) has `fontDefaultEncoding` (QString), `fontDefaultMode`, `fontFriendlyEncoding`; `flWorkspace.currentFontPanel` and `activeFontPanel` return the Font window as a `QWidget*`; `uiState` a QString |
| 839 | the user opens Preferences > Font Window, changes nothing, Cancel | a default-encoding setting | "Filter: Default: Encoding None"; the user recalls never changing it |
| 840 | File > New Font, the Encoding box untouched; screenshot | `Unnamed4 Regular`, Latin Simple (E1) | as predicted: File > New Font ignores the preference |

### NM series: writing a font's names, in Font Info and through the API (2026-11-11 and, from 881, 2026-11-12; FontLab 8.9.5 in Demo mode, listener 0.136–0.145 / server 0.59, through Claude Code; one font open, from 894 up to three; no File > Save stage, nothing saved; results in [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8k)

| # | Step | Predicted | Result |
|---|---|---|---|
| 841 | `Unnamed4 Regular` alone (File > New Font, Latin Simple); `/font/current` | both views agree | as predicted: package and legacy `Unnamed4` / `Regular` / `Unnamed4 Regular` / `Unnamed4-Regular`, `sgn` `Unnamed4` |
| 842 | the user sets Encoding None; read | no name changes | as predicted |
| 843 | Font Info: Family name `Nm Test`, Tab, screenshot, OK; read | Full name, PostScript, Style group follow | wrong: before OK nothing followed; after OK only `tfn` = `Nm Test`; legacy all `Unnamed4` |
| 844 | look | | tab title `Unnamed4 Regular` (the Full name), FONTS panel `Nm Test` |
| 845 | Font Info: Build Names, screenshot, OK; read | `Nm Test Regular`, `NmTest-Regular`, `Nm Test` | the dialog as predicted. The first read came before OK took effect (old names) and is void, as the user pointed out; the repeated read: the package as predicted; legacy family `Nm Test`, Full and PostScript names still `Unnamed4…` |
| 846 | look; Font Info reopened | tab `Nm Test Regular`, FONTS `Nm Test` | as predicted; Font Info shows the built names |
| 847 | the font closed unsaved, no font open; File > New Font, Encoding None; read | `Unnamed` or `Unnamed5`: open | `Unnamed Regular`: the name was reused (lowest free number or a restarted count, not told apart). `CurrentFont()` now returned nothing with no font open; at the start of this FontLab run it returned the placeholder ([WATCH-POINTS.md](WATCH-POINTS.md)) |
| 848 | Font Info: Family name `Nm Retest`, OK; read after the user confirmed the dialog closed | as 843 | as predicted |
| 849 | Build Names, screenshot, OK; read after the dialog closed | as the repeated 845 | as predicted: `Nm Retest Regular`, `NmRetest-Regular`, `Nm Retest`; the legacy family caught up, its Full and PostScript names did not |
| 850 | look | tab `Nm Retest Regular`, FONTS `Nm Retest` | as predicted |
| 851 | listener 0.137; `/debug/trynames?stage=state` | as 849 | as predicted; `fileName` still `Unnamed Regular.xfo` |
| 852 | the font closed unsaved; `/debug/tryfont?stage=state` | no font | as predicted |
| 853 | gated `/debug/tryfont?stage=construct&go=yes`; `trynames` state | `Unnamed Regular`, all names agree | as predicted |
| 854 | gated `trynames` `set tfn = Nm Api` | read back; only `tfn` changes | as predicted; legacy family `Unnamed` |
| 855 | look | tab unchanged; FONTS panel: open | tab `Unnamed Regular`, FONTS **`Unnamed`**: the display did not follow |
| 856–857 | gated `refresh` (`notifyPackageContentUpdated(24)`); look | no name changes | no error, no change; FONTS `Unnamed` |
| 858 | gated `/debug/trysync?stage=package_update` (`flPackage.update()`); look | no name changes | returned true, no change; FONTS `Unnamed` |
| 859 | gated `trysync?stage=workspace_update` (`flWorkspace.instance().update()`); look | no name changes | returned true, no change; FONTS `Unnamed` |
| 860 | Font Info opened, screenshot | Family `Nm Api` | as predicted: the package's `tfn` is the field Font Info edits |
| 861 | Cancel; look | | FONTS `Unnamed`: opening Font Info redraws nothing |
| 862 | listener 0.138; `refresh&which=packages` (`notifyPackagesUpdated()`); look | no name changes | no error, no change; FONTS `Unnamed` |
| 863 | `refresh&which=package` (`notifyPackageUpdated(24)`); look | no name changes | no error, no change; FONTS `Unnamed` |
| 864 | listener 0.139; gated `store` (`store_font_info(<fgFont>)`); look | (a) package → legacy, (b) legacy → package, (c) nothing | (c): no error, no name changed; FONTS `Unnamed` |
| 865 | gated `legacy_set familyName = Nm Api`; look | read back | as predicted; both views `Nm Api`; FONTS `Unnamed` |
| 866 | `refresh&which=packages` again; look | no name changes | no error, no change; FONTS `Unnamed` |
| 867 | listener 0.140 (`fontlab_status` now named the font "Nm Api Regular" from the legacy family, with a `font_changed` note); `refresh&which=model` (`notifyModelChanged()`); look | no name changes | no error, no change; FONTS `Unnamed` |
| 868 | `refresh&which=properties` (`notifyPropertiesChanged(<flPackage>)`); look | no name changes | no error, no change; FONTS `Unnamed` |
| 869 | `refresh&which=changed` (`flPackage.changed()`); look | no name changes | no error, no change; FONTS `Unnamed`; the icon looked unchanged, not blue |
| 870 | Font Info opened (Family `Nm Api`, the rest `Unnamed…`), OK without an edit; look | the panel redraws | wrong: FONTS `Unnamed` |
| 870b | the mouse rested on the FONTS line, no click | | no change |
| 871 | File > New Font; look | open | the panel rebuilt: "Nm Api (one font)" and "Unnamed (one font)"; the new font took the family `Unnamed`, the lowest free family name, so both tabs read "Unnamed Regular" |
| 872 | the new font closed unsaved; listener 0.141; `trynames` state; look | the legacy family `Nm Api` | the legacy family read **`Unnamed`** again, `tfn` `Nm Api`; FONTS "Nm Api": the panel shows `tfn` ([WATCH-POINTS.md](WATCH-POINTS.md)) |
| 873 | gated `set tfn = Nm Two`; look | read back; FONTS stays `Nm Api` | as predicted |
| 874 | `refresh&which=applied` (`notifyChangesApplied('Glyphbridge test', <flPackage>, False)`); look | no name changes | no error, no change; the icon turned **blue**; FONTS `Nm Api` |
| 875 | `refresh&which=readed` (`notifyPackageReaded(<flPackage>)`); look | no name changes | no error, no change, still 1 font and 1 package; FONTS `Nm Api` |
| 876 | `refresh&which=added` (`notifyPackageAdded(<flPackage>)`); look | no change, or a duplicate line | no error, no change, still 1 font and 1 package; FONTS `Nm Api`, no duplicate |
| 877 | the font closed unsaved; listener 0.142; `/debug/tryfont?stage=state` | no font | as predicted |
| 878 | gated `construct_named&family=Nm Three`; look | all four names read back; tab and FONTS: open | as predicted for the names (`tfn` Nm Three, `ffn` Nm Three Regular, `psn` NmThree-Regular, `sgn` Nm Three); tab "Unnamed Regular", FONTS "Unnamed": FontLab takes its copy inside `flPackage()`. Read only (walker): `flPackage.info.openTypeNamePreferredFamilyName` "Unnamed", the other info names as written |
| 879 | File > New Font; look | open | FONTS "**Unnamed (2 fonts)**": the Nm Three font grouped with the new one; its tab still "Unnamed Regular"; the new font's Preferred family "Unnamed" |
| 880 | the new font closed unsaved; listener 0.143; `trynames` state; look | Preferred family "Unnamed" | as predicted; FONTS "**Nm Three (one font)**" (closing a font rebuilds the list), tab "Unnamed Regular"; legacy family "Unnamed" |
| 881 | 2026-11-12, no font open, a new listener run (0.143); gated `/debug/tryfont?stage=construct_named&family=Nm Four&go=yes`; `trynames` state | as 878: the four names read back; Preferred and legacy family "Unnamed" | as predicted: `tfn` Nm Four, `ffn` Nm Four Regular, `psn` NmFour-Regular, `sgn` Nm Four; Preferred family "Unnamed"; legacy family "Unnamed"; `fileName` `Unnamed Regular.xfo` |
| 882 | gated `trynames` `info_set` `openTypeNamePreferredFamilyName = Nm Four`; look | read back equal, no other reading changes; tab and FONTS unchanged | as predicted; tab "Unnamed Regular", FONTS "Unnamed (one font)" (the display before the write taken from 878, not looked at again) |
| 883 | File > New Font; look | two lines, "Nm Four" and "Unnamed" (the Preferred family as the grouping key) | wrong: FONTS "**Unnamed (2 fonts)**", both tabs "Unnamed Regular": the Preferred family is not the key |
| 884 | the new font closed unsaved; look; `trynames` state | FONTS "Nm Four (one font)"; Preferred family "Nm Four", legacy family "Unnamed" | as predicted; tab "Unnamed Regular" |
| 885 | gated `legacy_set` `familyName = Nm Four` | read back equal, no other reading changes | as predicted |
| 886 | File > New Font; look | two lines | as predicted: "**Nm Four (one font)**" and "Unnamed (one font)": the legacy family takes part in the grouping (not proven to be the only key: 323 grouped two fonts with different legacy families and the same `tfn`); both tabs "Unnamed Regular" |
| 887 | the new font closed unsaved; `trynames` state | legacy family "Unnamed" again (as 872) | legacy family "Nm Four". **Void:** every family name read "Nm Four", so a kept value and a rebuilt one look the same |
| 888 | the listener restarted, nothing else touched; state | legacy family "Unnamed" | legacy family "Nm Four". **Void**, for the same reason |
| 889 | gated `legacy_set` `familyName = Nm Five` | read back equal, no other reading changes | as predicted; `tfn` and the Preferred family stay "Nm Four" |
| 890 | the listener restarted, nothing else touched; state | legacy family "Nm Four" again | wrong: "**Nm Five**": a restart does not rewrite it |
| 891 | File > New Font; look | two lines, labelled "Nm Four" and "Unnamed" | as predicted: the label is `tfn`, not the legacy family |
| 892 | the new font closed unsaved; look; state | legacy family "Nm Five" | as predicted; FONTS "Nm Four (one font)", tab "Unnamed Regular" |
| 893 | the listener restarted after the close (the order of 872); state | legacy family "Nm Five" | as predicted; every name unchanged. What reverted the legacy family in 872 stays open ([WATCH-POINTS.md](WATCH-POINTS.md)) |
| 894 | `/debug/tryfont?stage=construct&go=yes` (font A); gated `legacy_set` `familyName = Nm Six`; File > New Font; look | B "Unnamed" (free name by the legacy family) or "Unnamed1" (by `tfn`); one line if either name matches, else two | B "**Unnamed1 Regular**", the second case; two lines, "Unnamed" and "Unnamed1", which says nothing about the grouping key |
| 895 | B closed; gated `set` `tfn = Nm Seven`; File > New Font; look | B "Unnamed" (the free name follows `tfn`); lines "Nm Seven" and "Unnamed" | B "Unnamed Regular" as predicted; **one** line "Unnamed (2 fonts)" although `tfn` and the legacy family differ (wrong) |
| 896 | B closed; gated `set` `ffn = Nm Seven Regular`; look | tab and FONTS unchanged | as predicted: tab "Unnamed Regular", FONTS "Unnamed (one font)", though `tfn` read "Nm Seven" (open, [WATCH-POINTS.md](WATCH-POINTS.md)) |
| 897 | File > New Font; look | one line (any one name matching) | wrong: two lines, "Nm Seven" and "Unnamed"; A's tab unchanged; "any name" dropped |
| 898 | B closed; gated `legacy_set` `familyName = Unnamed`; File > New Font; look | one line (Full name or legacy family) | wrong: two lines; that rule dropped |
| 899 | B closed; gated `set` `tfn = Nm Eight`; look; File > New Font; look | lag model: "Nm Seven" stays; no lag: "Nm Eight" | "Nm Seven" before and after the add |
| 900 | File > New Font (A, B open); look | A "Nm Eight", three lines | wrong for A: "Nm Seven"; C "Unnamed1 Regular", three lines "Nm Seven", "Unnamed", "Unnamed1" as predicted |
| 901 | C closed; look; File > New Font; look | the close changes nothing; the add shows "Nm Eight" | wrong for the close: A "Nm Eight" at once; the add (D "Unnamed1 Regular") gave three lines "Nm Eight", "Unnamed", "Unnamed1", A unchanged. A close rebuilds from the current `tfn` ([topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8k) |
| 902 | on font D (one of two fonts, names written through the API); Font Info on the Names page: only the Full name typed (`Nm Nine Regular`), OK; look | the tab follows; the FONTS line keeps "Unnamed1" | as predicted: the tab read "Nm Nine Regular", FONTS unchanged |
| 903 | Font Info: only the Family typed (`Unnamed`, the `tfn` of another font), OK; look | one grouped line "Unnamed (2 fonts)" at once | as predicted; D's tab unchanged (the Full name was not edited): a Font Info edit refreshes the FONTS panel at once, and 323 is explained |
| 904 | the other fonts closed (no question); D alone; `trynames` state | package `tfn` "Unnamed", `ffn` "Nm Nine Regular", `psn`, `sgn` unchanged; the legacy family "Unnamed" if Font Info writes it | as predicted except the legacy family: **"Unnamed1"**, unchanged; a Font Info edit writes only the package names that were typed |
| 905a | listener 0.144; gated `trynames?stage=title&go=yes` (`title_name(True)`) on D before any write | "Nm Nine Regular"; no change, no crash | as predicted; `elidedName` "Regular" before and after |
| 905b | gated `set` `ffn = Nm Ten Regular`; look | read back equal; tab and FONTS unchanged | as predicted |
| 905c | gated `title` again; look | "Nm Ten Regular" (computed live); the tab unchanged | as predicted: `title_name` follows the package, the tab does not |
| 906 | Font Info opened (header "Nm Ten Regular", Full name the same), OK with no edit; `trynames` state | the tab changes to "Nm Ten Regular", or stays | the tab stayed "Nm Nine Regular"; no name changed: an empty OK writes nothing |
| 907 | Font Info: the Full name selected and retyped identically (`Nm Ten Regular`), OK | the tab changes (typing counts as an edit), or stays | stayed: Font Info compares values |
| 907b | (an extra step by the person) Font Info: Full name `Nm Eleven Regular`, OK; `trynames` state | the tab follows; only the package `ffn` changes | the tab "Nm Eleven Regular"; `ffn` "Nm Eleven Regular", every other name unchanged |
| 908 | gated `title&full=no` (the third and last call of the run) | the same text as `full=yes` | as predicted: "Nm Eleven Regular"; nothing changed |
| 909 | gated `set` `ffn = Nm Twelve Regular`; File > New Font (E); a click on D's tab | D's tab stays "Nm Eleven Regular" after each step | as predicted after the write, the add and the click |
| 910 | Font Info: Full name `Nm Thirteen Regular`, OK; reopened (header "Nm Thirteen Regular"); Full name `Nm Twelve Regular`, OK | the tab "Nm Thirteen Regular", then "Nm Twelve Regular" | as predicted both times: typing a different name, then the wanted one, brings a stale tab up to date (`trynames` was refused with two fonts open, so the package was read from Font Info's header) |
| 911 | all fonts closed; File > New Font (F, one font); gated `set` `ffn = Nm Fourteen Regular`; look; close | tab and icon unchanged; no save question | as predicted: tab "Unnamed Regular", icon dark, closed at once with no question |
| 912 | File > New Font (G); gated `set` `ffn = Nm Fifteen Regular`; icon dark; gated `refresh&which=applied`; icon; close | the icon blue after the mark; FontLab asks | as predicted: dark after the write, blue after the mark; closed with "Don't Save" after FontLab asked |
| 913 | listener restarted, no font open; gated `tryfont?stage=construct_named&family=Nm Sixteen&go=yes`; the icon; gated `refresh&which=applied`; the icon; close | tab "Unnamed Regular", FONTS "Unnamed", icon dark, then blue; FontLab asks | as predicted; the dialog read "Save changes to "Nm Sixteen Regular" before closing?" (the package Full name, not the tab); the grid's `.notdef` selection cleared after the mark (not predicted) |
| 914 | listener 0.145 restarted; two fonts from File > New Font (X, Y); gated `construct_named&family=Nm Seventeen&mark=yes&go=yes`; the three icons; X, Y, Z closed in turn | `mark.called` true; only Z blue; only Z asks | as predicted: `CountFonts` 2 → 3, Z first "Unnamed2", names read back equal, `mark.called` true with no error; only Z's icon blue; X and Y closed silently, Z asked "Save changes to "Nm Seventeen Regular" before closing?". Not predicted: the FONTS line for Z stayed "Unnamed2" after two closes ([WATCH-POINTS.md](WATCH-POINTS.md)) |

### CF series: `create_font` live (2026-11-13, FontLab 8.9.5 in Demo mode, listener 0.146 / server 0.60, through Claude Code; one listener run, no font open at the start; no File > Save stage, nothing saved; results in [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8k)

| # | Step | Predicted | Result |
|---|---|---|---|
| 915 | `create_font` without a family, no font open; `list_glyphs`; the person reads the tab, FONTS and OUTPUT | fonts 0 → 1, "Unnamed Regular", upm 1000, master `Regular`, `.notdef` only, no mark, notes: unsaved | as predicted; tab "Unnamed Regular", FONTS "Unnamed (one font)", Encoding None, both notes in OUTPUT |
| 916 | `create_font` without a family, 915's font open, same listener run | fonts 1 → 2, "Unnamed1 Regular", a third note (first glyph) | as predicted, with a fourth note not predicted (keep the window in front); tab "Unnamed1 Regular", its own FONTS line, all four notes in OUTPUT |
| 917 | `create_font` `family=GBtest917`, two fonts open | fonts 2 → 3, the four names read back, `mark.called` true, tab and FONTS keep "Unnamed2" | as predicted; legacy family set; five notes; tab "Unnamed2 Regular", FONTS "Unnamed2 (one font)" |
| 918 | the person closes "Unnamed1" (untouched, unmarked) | no question; FONTS may refresh | no question; FONTS rebuilt: "GBtest917 (one font)" listed first, then "Unnamed" (unlike 896, 914); GBtest917's grid read 0/1, `.notdef` not highlighted (second sighting of 913) |
| 919 | the person closes GBtest917 (tab "Unnamed2 Regular", marked) | FontLab asks; Don't Save | as predicted: "Save changes to "GBtest917 Regular" before closing?" (the live Full name), Don't Save / Cancel / OK; the remaining font's grid read 1/1 |
| 920 | the person closes "Unnamed" (untouched, unmarked); `fontlab_status` | no question; `font_open` false | as predicted |
| 921 | `create_font` `family=GBtest921`, no font open; the person: Font Info > Names, Build Names, OK | tab "Unnamed Regular" and FONTS "Unnamed" unchanged (identical values) | as predicted: Build Names changed no field; nothing refreshed. The grid read 1/1 with the mark (against 913, 918). `font_changed` named the closed GBtest917 as the previous font |
| 922 | the same font; the person retypes the identical Family name, OK | unchanged (cf. 907) | as predicted: nothing refreshed. No single Font Info step with unchanged values refreshes the display; the user chose a plain note with no workaround (2026-11-13) |
| 923 | listener 0.147 restarted, Claude Desktop fully restarted; `fontlab_status` | 0.147 / 0.61, no font | as predicted; the `create_font` description in Claude Code was still the 0.60 text (a stale copy, CLAUDE.md) |
| 924 | `create_font` `family=GBtest924`, no font open; the person reads OUTPUT | fonts 0 → 1, marked; two notes (short unsaved note, one display note naming "Unnamed"); the instruction holds the OUTPUT panel sentence | as predicted, in the reply and in OUTPUT; the grid read 1/1 with the mark |
| 925 | the person closes GBtest924 | FontLab asks in the live Full name; Don't Save | as predicted: "Save changes to "GBtest924 Regular" before closing?" |
| 926 | use, not a planned test (one run, no prediction): `create_font` unnamed; six glyphs drawn, deleted after six Yes clicks and recreated; `draw_path` into 12 glyphs (up to 4 contours, counters, cubic arcs) and into `.notdef` (3 contours); sidebearings | every write verified | all verified; `.notdef` got its layer from `draw_path` (`layer_created`); the delete that left only `.notdef` was unmarked (`save_question_note`, as known); `C.crack` re-read `verified` with FontLab's ink box |

### PK series: the package of a glyph, and a new font's first glyph with other fonts open (2026-11-13, FontLab 8.9.5 in Demo mode, listener 0.147–0.150 / server 0.61–0.62, through Claude Code; new unsaved fonts only, no File > Save stage, nothing saved; ROADMAP P0.9; results in [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8k)

| # | Step | Predicted | Result |
|---|---|---|---|
| 927 | listener 0.147, one new font; names only: `/debug/classdir` of `fgFont`, `fgGlyph`, `flGlyph` | a member naming a package or `fgId` | `fgFont` and `fgGlyph` are not names of the `fontlab` module; `flGlyph` has `package` ("flObject") and `fgPackage` ("fgFont") |
| 928 | listener 0.148, the same font alone; `/debug/trypackage?name=.notdef&go=yes` | an `flPackage`, not null, `isEqual` the current one, one master `Regular`, counts match, no side effect | as predicted; `fgId` 5 |
| 929 | a second font (File > New Font) in front, its `.notdef` | as 928, `fgId` not 5 | as predicted; `fgId` 8, `wrapper: built` |
| 930 | listener 0.149; 930a the second font's `.notdef` (`fgId` 8); the first font brought to the front; 930b its `.notdef` (`fgId` 5); 930c `stage=cached` | the cached wrapper of the second font: `fgId` 8, `isEqual` **false** | `fgId` 8 as predicted; **wrong: `isEqual` true** for packages of `fgId` 5 and 8. Both wrappers passed the key and `isValid` checks; no side effect |
| 931 | `create_glyph pk931a` in the first font (2 fonts open), then `stage=cached` | `isEqual` false once the glyph counts differ | `layer_note`, no layer, unmarked (as 691a); **`isEqual` still true** for `fgId` 5 (2 glyphs) against 8 (1 glyph): it does not compare contents |
| 932 | listener 0.150 / server 0.62 after a restart (one font, "Unnamed"); `create_font` | created, in front through `fgId`, no double-click note | as predicted: "Unnamed1 Regular", 2 fonts, three notes |
| 933 | `create_glyph pk933a` in Unnamed1 | `layer_created` `Regular`, `package master`, marked | as predicted; synced |
| 934 | `draw_path` into `pk933a` | `verified` | as predicted; `nodes_match`, synced, marked |
| 935 | "Unnamed" brought to the front (how it was made is not known); `create_glyph pk935a` | as 933 | as predicted |
| 936 | both fonts closed with Don't Save; `create_font`, then `create_glyph pk936a` with one font open | unchanged from 620 | as predicted |

### DL series: `delete_glyph` after a read or write of a Power Brush glyph (2026-11-14, FontLab 8.9.5 in Demo mode, listener 0.150 / server 0.62, through Claude Code; one new unsaved font, one master, prefix `dl1_`; no File > Save stage, nothing saved; results in [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8l)

| # | Step | Predicted | Result |
|---|---|---|---|
| 937 | `create_glyph` `dl1_xa`, `dl1_xb`, `dl1_xc`, before any brush glyph exists | created, layers, synced | as predicted |
| 938 | the person: Create Blank `dl1_a`, one Power Brush stroke, default brush (50), tab open; outline | `verified`, equal to the panel | as predicted: 46 nodes, 10 with fractions, 78 / 127 / 500, brush element |
| 939 | `delete_glyph dl1_xa`, Yes | deleted, marked | as predicted; `via_glyph` `dl1_xb` |
| 940 | outline `dl1_a` | identical to 938 | as predicted |
| 941 | the Elements panel of `dl1_a` | brush element | as predicted |
| 942 | `dl1_a`'s tab found closed; the person: Create Blank `dl1_b`, one stroke, tab open; outline | `verified` | as predicted: 59 nodes, 12 with fractions, 103 / 55 / 500 |
| 943 | `set_glyph_width dl1_b 510` | modern, synced | as predicted |
| 944 | `delete_glyph dl1_xb`, Yes | deleted | as predicted; `via_glyph` `dl1_xc` |
| 945 | outline `dl1_b` | identical nodes, 103 / 65 / 510 | as predicted |
| 946 | the Elements panel of `dl1_b` | brush element | as predicted |
| 947 | the person: Create Blank `dl1_c`, one stroke, its tab active, `dl1_b`'s tab still open behind it; outline | `verified` | as predicted: 73 nodes, 18 with fractions, 119 / 117 / 500 |
| 948 | `set_glyph_sidebearings dl1_c` 129 / 117 | verified, synced | as predicted; offset (10, 0) on the element |
| 949 | `delete_glyph dl1_xc`, Yes | deleted | as predicted; `via_glyph` `dl1_a` |
| 950 | outline `dl1_c` | identical, moved by 10 | as predicted; brush element kept |
| 951 | outline `dl1_a` | identical to 940 | **wrong: flattened**: 46 nodes, all whole units, `is_composite` false |
| 952 | outline `dl1_b` | identical to 945 | **wrong: flattened** the same way; 103 / 65 / 510 kept |
| 953 | the person closed all tabs, then opened `dl1_b`; its Elements panel | brush element | **wrong:** a plain contour, "59/21"; 951 and 952 had read the flattening before any tab was touched |

### ED series: the editing API by name (2026-11-14, FontLab 8.9.5 in Demo mode, listener 0.150, through Claude Code; `/debug/classdir`, names and docstrings only; the open font unchanged)

| # | Step | Predicted | Result |
|---|---|---|---|
| 954–958 | `classdir` of `flLayer`, `flShape`, `flShapeData`, `flContour`, `flNode` | members for node, contour and shape edits | as predicted; lists in the topic file |
| 959–963 | `members=` 12 candidates per class | docstrings with signatures | as predicted, 60 docstrings |

### ED2 series: `/debug/tryedit` live (2026-11-14, FontLab 8.9.5 in Demo mode, listener 0.151 / server 0.62, through Claude Code; a font made by `create_font` with no other font open, one master, prefix `edp1_`; no File > Save stage, nothing saved; results in [topics/geometry.md](topics/geometry.md) "Editing existing outlines")

| # | Step | Predicted | Result |
|---|---|---|---|
| 964–966 | `create_font`; `create_glyph edp1_a`; `draw_path`, squares (100–500) and (200–400) | verified | as predicted |
| 967 | `movenode` contour 0 node 2 (500, 500) by (+50, −50) | (550, 450), nothing else changed, synced, marked | as predicted |
| 968 | `get_glyph_outline edp1_a` | `verified` | **wrong:** `unverified`; the sidebearings read 100 / −500 (should be −550); `inkBox()` current |
| 969 | the person opened `edp1_a` | the moved corner; 100 / −550 | as predicted, in the grid bar and the editor panel |
| 970 | `get_glyph_sidebearings edp1_a` | — | 100 / −550: caught up |
| 971–973 | `edp1_b`, one square; `addcontour` | the square (600–650) last, synced, marked | as predicted |
| 974 | outline | sidebearings stale, as 968 | as predicted: −500 (should be −650); `inkBox()` top 650, current |
| 975–976 | `edp1_c`, two squares; `removecontour` 0 | the inner square alone | as predicted |
| 977 | outline | sidebearings stale | **wrong:** 200 / −400, current, `verified` |
| 978–979 | `edp1_d`, one square; `replace` | the triangle (100, 0), (300, 0), (200, 300), synced, marked | as predicted |
| 980 | outline | not predicted | stale: −500 (should be −300); `inkBox()` current |
| 981 | the person single-clicked `edp1_d` in the grid | — | the grid bar showed 100 / 0 / −300 |
| 982–983 | `get_glyph_sidebearings` `edp1_d`, `edp1_b` (never clicked) | — | 100 / −300 and 100 / −650: both caught up |

### B1 series: refresh calls by name (2026-11-14, listener 0.151, `/debug/classdir`, names and docstrings only; nothing called)

| # | Step | Predicted | Result |
|---|---|---|---|
| 984–988 | `members=` of `flLayer`, `flShape`, `flShapeData`, `flContour`, `flGlyph`: `update`, `changed`, `resetInkBox` and the like | docstrings | bare signatures only (`update()`, `changed()`, `resetInkBox()`); `resetMetricsLeft/Right/Width()` left out of B2 |

### B2 series: one refresh call after an edit (2026-11-14, FontLab 8.9.5 in Demo mode, listener 0.152 / server 0.62, through Claude Code; the ED2 font, one font open; prefix `edp2_`; no File > Save stage, nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 989 | `create_glyph` and `draw_path` `edp2_a`–`edp2_h`, one square (100–500) each | verified | as predicted |
| 990–997 | `movenode` contour 0 node 2 by (+50, −50), `refresh=` one member each: `contour.update`, `shape.update`, `shapedata.update`, **`layer.update`**, `glyph.update`, `layer.changed`, `shape.changed`, **`layer.resetinkbox`** | stale before the refresh (RSB −500, expected −550); after it: open | stale before in all 8; current after only `layer.update` (993) and `layer.resetinkbox` (997); every edit exact, no node moved by a refresh, no error, synced, marked |
| 998–1000 | sidebearings of `edp2_d`, `edp2_h`, and `edp2_a` (control) | 100 / −550, 100 / −550, 100 / −500 | as predicted: the refresh acts on its own layer only |

**Not reproduced on 2026-11-15** (MN 1003–1006): neither `layer.update` nor `layer.resetinkbox` refreshed the sidebearings; 993 and 997 are no longer counted as facts.

### MN series: `move_nodes` live (2026-11-15, FontLab 8.9.5 in Demo mode, listener 0.153 / server 0.63, through Claude Code; `create_font` without a family, one font open, `Unnamed`; nothing clicked in FontLab unless said)

| # | Step | Predicted | Result |
|---|---|---|---|
| setup | `create_glyph mna1`, `draw_path` square (100,0)–(300,200), `set_glyph_width` 400, `get_glyph_outline` | verified, 100 / 100 | as predicted |
| 1001 | `move_nodes mna1` node 1 (300,0) → (350,0) | verified, right 50 | **wrong:** nodes exact, synced, marked, but FontLab's right read 100 (stale), so `verified: false`; `get_glyph_sidebearings` afterwards: still 100 |
| 1002 | the same call again | refused, nothing moved | as predicted; the message printed `(350, -0)` (fixed in 0.154) |
| 1003 | probe `edpm1` (same square, width 400): `movenode` node 1 by (+50, 0), `refresh=layer.resetinkbox` | stale before, current after (997) | **wrong:** right 100 before and after (expected 50) |
| 1004 | probe `edpm2`: by (+50, −50), `resetinkbox` | as 1003 if y does not matter | stale before and after |
| 1005 | probe `edpm3`: by (+50, 0), `refresh=layer.update` | current after (993) | **wrong:** stale before and after |
| 1006 | probe `edpm4`, width never set (advance 0): by (+50, 0), `resetinkbox` | current after, if the width mattered | stale: −300 before and after (expected −350) |
| 1007 | sidebearings of `mna1`, `edpm1`, `edpm4` | — | `mna1` and `edpm1` current (right 50), `edpm4` still −300 minutes later: time alone does not refresh |
| 1008–1010 | on another glyph `edpm5`: `create_glyph`, `draw_path`, `set_glyph_width` 400; `edpm4` read after each | −350 if that write refreshes | −300 each time |
| 1011 | `get_glyph_outline edpm4`, then the raw `inkBox()` | — | still stale; `inkBox()` right 300 while the node is at 350: the ink box lags too (ED2 968–980 checked it vertically only) |
| 1012 | the person clicked FontLab's title bar | −350 if a focus event refreshes | −300, `inkBox()` right 300 |
| 1013 | the person single-clicked `edpm5` in the grid | −350 (as 982–983) | −300: not reproduced; in 981 the clicked glyph was itself an edited one |
| 1014 | `inkBox()` and sidebearings of all five moved glyphs | — | `mna1`, `edpm1` current; `edpm2`–`edpm4` stale; what refreshed the first two is not isolated |
| 1015 | the person restarted the listener (empty wrapper cache); `edpm2`–`edpm4` read through new `flGlyph` wrappers | current, if the cached wrapper were the cause | stale: the cache is not the cause |

Consequence: listener 0.154 / server 0.64 confirm a move by the re-read nodes and compute the sidebearings from them ([CHANGELOG.md](CHANGELOG.md)).

### MN round 2: `move_nodes` of 0.154 / 0.64 live (2026-11-15, FontLab 8.9.5 in Demo mode, through Claude Code; `create_font` without a family, one font open, `Unnamed`; prefix `mnb`; every glyph a tool-drawn outline with width set; no File > Save stage, nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| setup | `fontlab_status` | 0.154 / 0.64 | as predicted, no font open (the restart had been done) |
| 1016 | `mnb1` square (100,0)–(300,200), width 400: node 1 (300,0) → (350,0) | `verified`, computed right 50, FontLab's 100, `fontlab_sidebearings_current` false, `person_note` | as predicted |
| 1017 | `mnb2` (same square): node 2 (300,200) → (350,250) and node 3 (100,200) → (100,250) in one call | `verified`, 100 / 50, ink width 250 | as predicted; FontLab's 100 / 100 |
| 1018 | `mnb3`, the tool's bulging square (cubic, nodes 0–5), width 600: control point node 2 (500,100) → (550,100) | `verified`, right ≈ 105.32 (cubic extent ≈ 494.68) | as predicted: right 105.3305, extent 494.6695, equal to a separate computation; FontLab's right 125 |
| 1019 | `mnb4`, the tool's circle (four smooth nodes), width 400: smooth node 0 (400,200) → (420,200) alone | refused, nothing moved | as predicted; the message names the node and its position after the move |
| 1020 | the same node with its handles, nodes 1 and 11, all by +20 in x | `verified`, right −20, ink width 420 | as predicted |
| 1021a | `create_glyph mnb5`; the person opened it and added `mnb1` with Glyph > Add Component…; `get_glyph_outline mnb5` | `verified` | **wrong:** `unverified`, `source_in_step` false: the component showed `mnb1`'s moved nodes (x to 350), compared with FontLab's still stale box of `mnb1` (x to 300); its `agent_instruction` asked to tell the person the glyph was out of step (a false alarm) |
| 1021 | `move_nodes mnb5` node 1 (350,0) → (360,0) | refused (component), nothing moved | as predicted ("isComponent reads True") |
| 1021b | `get_glyph_outline mnb1`, then `mnb5` again | — | `mnb1` `verified`, FontLab's right now 50 (caught up); `mnb5` `verified`, `source_in_step` true |
| 1021c | `get_glyph_sidebearings mnb2` (never clicked or used) | — | 100 / 100, still stale (true right 50): only the component's source caught up; whether Add Component or the read in 1021a refreshed it is not isolated |
| 1022a | `mnb6` square, width 400; the person drew a rectangle with the Rectangle tool beside it | a second shape | **one shape with two contours** (the Elements panel's two rows are contours); FontLab's right 36. The two-shapes refusal stays untested |
| 1022 | `mnb6` contour 1 node 1 (364,246) → (380,246) | accepted (one plain shape), `verified`, right 20, FontLab's 36 | as predicted; the person's screenshot: the outline repainted at once, the fill and the bar (36) did not |
| 1023 | the person chose Edit > Undo once, `mnb6` in front | the GUI rectangle undone, the move not on the undo list | **wrong:** the nodes read back unchanged (380 still), but FontLab's sidebearings, fill and bar caught up (right 20, `verified`); the Edit menu then read "Undo Add Rectangle" and "Redo Glyphbridge Move Nodes": the undo entry comes from the mark (`notifyChangesApplied` with the title "Glyphbridge move nodes", shown title-cased), and undoing it did not move the node back. A second Undo was skipped: it would undo the GUI rectangle only |
| 1024 | the person closed the font with the X at the left of its title | the save question; Cancel | as predicted; not isolated, since the GUI rectangle is a change of its own |

| 1025 | server 0.65 after a full Claude Desktop restart (`fontlab_status` 0.154 / 0.65; the client still showed the 0.64 tool description): in the same font, `mnc1` square, width 400, node 1 (300,0) → (350,0) | `verified`, `undo_note`, no `display_note`, the instruction ending with "Tell the person undo_note once per conversation." | as predicted; the lag note came first, right 50 against FontLab's 100 |

`finish_changes`: 22 changes, the writes of this round (1 font, 6 creates, 5 drawings, 5 widths, 5 moves), one reminder; `fontlab_status` at the start had shown 3 from an earlier session.

### PC series: placing a component through the API (2026-11-17, FontLab 8.9.5 in Demo mode, listener 0.155–0.168 / server 0.65, through Claude Code; `create_font` without a family, one font open, `Unnamed`; `cpp1src` a tool-drawn triangle (100,0) (300,0) (200,300), `cpp1base` a rectangle (0,0)–(400,300), `cpp1tgt` and `cpp1tgt2` empty with their layers, all widths 0 (`cpp2tgt` added in 1045); probe `/debug/trycomponent`, one call per request; no File > Save stage, nothing saved; results in [topics/reading.md](topics/reading.md) "Components: placing one through the API")

Names only first (`/debug/classdir`, `/debug/moddir`, nothing called): `flLayer.addComponent(flComponent)`, and `flComponent` is no public name; `bool setGlyphComponents(QList<GlyphComponent> result, double width, flPackage package, bool colorize, uint flags)`; `GlyphComponent(string name)` and `(uint id, QTransform tx, double w, bool ua)`; `flShape(flShapeData)` among `flShape`'s constructors.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1026 | `glyphcomponents`: `GlyphComponent("cpp1src")`, transform (1,0,0,1,100,200) read back, then `cpp1tgt.setGlyphComponents([gc], 0.0, package, False, 0)` | a component at (100,200) | **IndexError: Unexpected SeqBase<T> length.**; nothing changed; `name_id` read 5113 |
| 1027 | `shapedata`: `flShape(<cpp1src's shape>.shapeData)` into `cpp1tgt2` | a shared shape | **TypeError: Error creating object of type flShapeBuilder**; `addShape` not called; a dead form already recorded in [topics/geometry.md](topics/geometry.md) and re-run by mistake |
| 1028 | the person: `cpp1tgt` open, Glyph > Add Component… `cpp1src` | one component | as predicted: `get_glyph_outline` `verified`, identity, `source_in_step` true, `is_composite` true; Layers panel "1 component", Elements badge 2 |
| 1029 | `readcomponents` on `cpp1tgt`: `layer.components` | a list of (name, transform) | **wrong:** a real, empty list; `componentsCount` 0 ([WATCH-POINTS.md](WATCH-POINTS.md)); the component's shape data is an `flShapeData` |
| 1030 | `generate`: `package.generateGlyph("cpp1src", "Regular", FontMetrics(package, "Regular"), False)` | (list, width), nothing changed | **a list of one item**, no width; nothing changed (0.157 did not describe the item) |
| 1032 | the same, 0.158 | as 1030 | as 1030; the item is a `GlyphComponent`, `name_id` 5113, identity, `width_scale` 1.0, `use_anchors` false |
| 1031 | `setgenerated`: that list, as is, `setGlyphComponents(list, 0.0, package, False, 0)` | a component, or the 1026 error | the 1026 error word for word; nothing changed |
| 1033 | the same with 4 arguments (no `0`) | — | **TypeError: argument type must be Int!**; nothing changed |
| 1034 | 4 arguments, the package's `fgId` (5) third | — | **Wrong argument type. flPackage expected.**; nothing changed |
| 1035 | 4 arguments, `0` fourth | — | **argument type must be Boolean!**; nothing changed |
| 1036 | 4 arguments, the width as the whole number `0` | — | **must be Int!**, as 1033; nothing changed. FontLab's archived FontLab 7 reference: `bool setGlyphComponents(QList result, double width, flPackage package, bool colorize)` |
| 1037 | 4 arguments, `[5113]` as the list | — | **Wrong argument type. GlyphComponent expected.**; nothing changed. Every argument of the 4-argument form is now confirmed; its "must be Int" most likely asks for the fifth (`uint flags`); the 5-argument "SeqBase" is unexplained |
| 1038 | `auto&step=read` on `cpp1tgt2` | recipe empty, `autoLayer` false | as predicted |
| 1039 | `step=setrecipe`: `layer.recipe = "cpp1src"` | read back, nothing else | as predicted |
| 1040 | `step=build`: `layer.buildAuto()` | a component, or False | **False**, nothing changed (`autoLayer` off) |
| 1041a | `step=setauto`: `layer.autoLayer = True` | read back, nothing else | as predicted; nothing built by itself |
| 1041b | `step=build` again | a component | **True: one component of `cpp1src`, identity**; width 0, `cpp1src` and the glyph count unchanged; synced, marked (`glyph_has_changes` true); `get_glyph_outline` `verified`, `source_in_step` true |
| 1041c | the person's screenshots | — | grid cell with the triangle and a blue marker; Layers "Regular" with an extra icon and "1 component"; Elements row `cpp1src` without a badge, unselected; the canvas a flat grey fill. Corrected by 1042b: the fill and the small icon before the name are how FontLab shows any unselected component; only the layer icon and the missing badge differ from 1028 |
| 1042 | listener 0.166, `step=unauto` on `cpp1tgt2`: `layer.autoLayer = False` | read back, the component kept | as predicted: `autoLayer` false, the same component (source, layer, identity), the same outline, recipe still `cpp1src`, width 0, glyph count 5; `component_normal` true; synced, marked (`glyph_has_changes` true) |
| 1042a | the person's screenshot, the component selected | as 1028 | as predicted: no layer icon, "1 component", badge 3 (`cpp1src` now used by two glyphs), outline with a selection box, element bar X 0, Y 0, 100 %, 0° |
| 1042b | the person's screenshot after a click beside it (Contour tool) | — | a flat grey fill, badge 3, no layer icon: the unselected look of 1041c |

Before 1043, names only (`/debug/classdir?name=flShape`, nothing called): `transform` (docstring "transform"), `applyTransform([QTransform transform])`, `fl_transform` ("flTransform"); no `setTransform`, `translate` or `move`. Listener 0.167 restarted before 1043 (one `/debug/trycomponent` call per request, 6 per run).

| # | Step | Predicted | Result |
|---|---|---|---|
| 1043 | listener 0.167, `stage=offset&how=assign&dx=100&dy=50` on `cpp1tgt2` (one component of `cpp1src` at identity, `autoLayer` false): `shape.transform = QTransform(1, 0, 0, 1, 100, 50)` | matrix (…, 100, 50), ink box 200–400 × 50–350, the source and width unchanged, marked; or an error / no change | **as predicted:** no error; matrix (1, 0, 0, 1, 100, 50), source and layer unchanged; the element's ink box 100–300 × 0–300 → 200–400 × 50–350; the raw nodes of `getContours()` unchanged (the source's own); width 0, 5 glyphs, recipe `cpp1src`, `autoLayer` false, `cpp1src` unchanged; `offset_placed` true; synced, marked (`glyph_has_changes` true). The probe's own after-read gave FontLab's LSB as 100 |
| 1044 | `get_glyph_outline cpp1tgt2` | `verified`, `source_in_step` true | as predicted: nodes (200,50) (400,50) (300,350), raw (100,0) (300,0) (200,300), "offset (100, 50)"; FontLab's LSB 200 and ink box agree |
| 1043a | the person's screenshot, the component selected (Element tool) | X 100, Y 50, 100 %, 0° | as predicted: element bar X 100, Y 50, 100 % / 100 %, 0° / 0°; Elements `cpp1src` Δ=(100,50), badge 3; Layers "Regular · 1 component", no layer icon; glyph bar LSB 200, RSB −400, width 0; outline at 200–400 × 50–350; the tab read "cpp1tgt2 •" |
| 1045 | `create_glyph cpp2tgt` | created with its layer | as predicted: `layer_created` "Regular", synced, marked, 5 → 6 glyphs |
| 1046 | `stage=auto&step=read` on `cpp2tgt` | recipe `""`, `autoLayer` false | as predicted; nothing changed |
| 1047 | `step=setrecipe&recipe=cpp1src%2Bcpp1base` | read back | as predicted: `cpp1src+cpp1base`, nothing else changed |
| 1048 | `step=setauto` | `autoLayer` true, nothing built | as predicted |
| 1049 | `step=build&recipe=cpp1src%2Bcpp1base` | two components at identity, width 0; or FontLab offsets the second | **the second outcome:** returned True; `cpp1src` at identity, then **`cpp1base` at (−200, 0)**; **width 0 → 500**; the sources and the glyph count unchanged; `placed` false, `side_effect_detected` true (the width), so synced, NOT marked |
| 1050 | `step=unauto` | both kept, marked | as predicted: `autoLayer` false, both components with the same matrices, recipe kept, width 500; `component_normal` true; synced, marked. `get_glyph_outline`: `verified`, triangle 100–300, rectangle −200 to 200, ink −200 to 300 × 0–300, LSB −200, advance 500, `source_in_step` true for both. `finish_changes`: 1 change (the create; the probe is not counted), one reminder |
| 1050a | the person's screenshots: grid, then each component and both selected | "2 components", no layer icon, width 500, Δ=(-200,0) | as predicted: the grid cell shows both, tooltip width 500; Layers "Regular · 2 components", no layer icon; Elements `cpp1base` Δ=(-200,0) badge 2, `cpp1src` badge 4; element bar X −200, Y 0 for `cpp1base`, X 0, Y 0 for `cpp1src`, 100 %, 0°; glyph bar LSB −200, width 500, RSB 200; the advance line at 500 |
| 1051 | listener 0.167 restarted (calls counted anew); `create_glyph cpp3tgt` | created with its layer | as predicted: layer "Regular", synced, marked, 6 → 7 glyphs |
| 1052 | `stage=auto&step=setrecipe&recipe=cpp1src` on `cpp3tgt` | read back | as predicted |
| 1053 | `step=setauto` | `autoLayer` true, nothing built | as predicted |
| 1054 | `step=build&recipe=cpp1src` | one component at identity, width 0 | as 1041b: one component of `cpp1src`, identity, width 0, `component_placed` true, synced, marked (the plan's "not yet marked" was an error in the prediction table; 1041b was marked too) |
| 1055 | `step=killauto`: ONE `layer.killAuto()` | `autoLayer` false, the component kept; or decomposed or removed | **neither:** returned None; `autoLayer` still true, recipe `cpp1src`, the component, outline, width and glyph count unchanged; `component_normal` false (`autoLayer` did not change); not marked |
| 1055a | the person's screenshots of `cpp3tgt` (Element tool: a click inside, a click outside, a drag selection) | as 1041c | as predicted: the layer icon after "Regular", "1 component", `cpp1src` with a lock and no badge; glyph bar 100 / −300 / 0. Seen besides: a click does not select the component, a drag selection draws a blue outline around it, and the element bar shows only the name, no X / Y / scale / angle fields |
| 1056 | the person, in `cpp1src`: the top node (200, 300) set to Y 350 (Contour tool) | — | the bar read X 200, Y 350; `cpp1src` badge 4 |
| 1057 | `get_glyph_outline cpp1tgt2` (recipe `cpp1src`, `autoLayer` false, offset (100, 50)); `cpp1src` read too | offset kept, top node (300, 400) | **as predicted:** `verified`, matrix (…, 100, 50), nodes (200,50) (400,50) (300,400), raw top (200,350), FontLab's LSB 200 and ink box 50–400 agree; `cpp1src` (100,0) (300,0) (200,350) `verified`. So the leftover recipe was not re-applied by a GUI edit of the source, and the component followed it |
| 1058 | listener 0.168 restarted; `stage=auto&step=clearrecipe` on `cpp1tgt2` (one component at (100, 50), recipe `cpp1src`, `autoLayer` false): `layer.recipe = ""` | the recipe reads `""`, everything else unchanged, marked | **as predicted:** recipe `cpp1src` → `""`; the component (source, layer, matrix (…, 100, 50)), outline, width 0, 7 glyphs and `autoLayer` false unchanged; `recipe_cleared` true; synced, marked |
| 1059 | `clearrecipe` on `cpp2tgt` | as 1058, both matrices and width 500 kept | **refused, nothing written:** the layer no longer held components. `get_glyph_outline`: two plain contours (`is_component` false, no source), the second still at (−200, 0), the triangle's top at (200, 300), the old source, not 350 (1056); width 500, `verified` as an outline. `cpp1tgt`, `cpp1tgt2`, `cpp3tgt` still components of `cpp1src`, each with the edited top (350) |
| 1059a | the person's screenshots of the steps after 1056 (`cpp1src`, the Font window, `cpp1tgt2`); `cpp2tgt` not opened after 1050a | — | the `cpp1tgt` and `cpp1tgt2` cells carry the grey marker of a glyph with a component, `cpp3tgt` a blue one, `cpp2tgt` none (it had one in 1050a); `cpp1src` badge 4 (three users). So `cpp2tgt` changed between the "Current state" screenshot before 1051 (still "2 components") and 1056, with no GUI action on it |
| 1060–1065 | **R1:** `create_glyph cpp4tgt`; `setrecipe cpp1src%2Bcpp1base`, `setauto`, `build`, `unauto`; read | as 1045–1050 | as predicted: `cpp1base` at (−200, 0), width 0 → 500 (build synced, unmarked), both kept by `unauto` (marked); two components, `verified` |
| 1066 | `create_glyph cpp4x`, then read `cpp4tgt` | contours if `create_glyph` is the trigger | **still two components**: not reproduced |
| 1067–1075 | **R2,** listener restarted: `create_glyph cpp5tgt`; on it `setrecipe cpp1src`, `setauto`, `build`, `killauto`, each followed by a read of `cpp4tgt` | contours after the step that triggers it | **never:** `cpp4tgt` two components after every step; `build` placed and marked one component; `killAuto()` returned None and changed nothing read again (second run). `finish_changes`: 4 changes |
| 1076 | **R3:** the person opened `cpp4tgt`, selected both components (Element tool, click and Shift+click) and left the tab active | "2 components", both selected | as predicted; `cpp1src` badge 6 (five users) |
| 1077–1078 | `create_glyph cpp6x` (10 → 11), then read `cpp4tgt` | contours if the open, selected tab matters | **still two components**: not reproduced |
| 1078a | the person's screenshot of the same tab, nothing touched | as 1076 | as predicted. `finish_changes`: 1 change |

### AC series: `add_component` live (2026-11-17, FontLab 8.9.5 in Demo mode, listener 0.169 / server 0.66, then listener 0.170, through Claude Code; the PC test font `Unnamed` (source `cpp1src`, top node at (200, 350) since 1056), then new fonts `Unnamed1`, `Unnamed2`; one run each; nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 1079 | `fontlab_status` 0.66 / 0.169; `create_glyph cpp7tgt` | created with its layer | as predicted, 11 → 12 glyphs |
| 1080 | `add_component(cpp7tgt, cpp1src, 0, 0)` | placed, verified, marked | as predicted; width 0 |
| 1081 | `get_glyph_outline cpp7tgt` | one component at identity, `verified` | as predicted: nodes (100,0) (300,0) (200,350); FontLab's LSB 100 and ink box 0–350 agree |
| 1081a | the person's screenshot, the component selected | "1 component", no layer icon, badge 7, X 0, Y 0 | as predicted; OUTPUT "component cpp7tgt: cpp1src at (0, 0) (verified)" |
| 1082–1084 | `create_glyph cpp8tgt`; `add_component(cpp8tgt, cpp1src, 120, 40)`; read | placed at (120, 40), drawn 220–420 × 40–390 | as predicted: matrix (…, 120, 40), nodes (220,40) (420,40) (320,390), FontLab's LSB 220 agrees |
| 1084a | the person's screenshot | Δ=(120,40), badge 8, X 120, Y 40 | as predicted; glyph bar LSB 220, RSB −420 |
| 1085–1089 | refusals: `cpp8tgt` again (not empty); source `cpp7tgt` (holds a component); target `cppzz` (missing); source `cppnone` (missing); `cpp4x` as its own component | each refused, nothing changed | as predicted; 1089 refused by the server before sending; re-read: `cpp8tgt` (120, 40), `cpp7tgt` (0, 0), `cpp4x` empty; the OUTPUT panel logged the four the listener saw as "NOT DONE component …" |
| 1090 | the person, in `cpp8tgt`: Edit menu | "Undo Glyphbridge Add Component" | **wrong:** Undo and Redo greyed out, no Glyphbridge entry (unlike `move_nodes`, 1023); nothing to choose |
| 1091 | the person: File > New Font (`Unnamed1`); `fontlab_status` | 2 fonts, Unnamed1 in front | as predicted; 4 changes counted, the refusals not |
| 1092–1094 | the person clicked the Unnamed tab; `create_glyph cpp9tgt`; `add_component(cpp9tgt, cpp1src, 50, 0)`; read | placed in Unnamed Regular, every reply naming it with 2 fonts open | as predicted: nodes (150,0) (350,0) (250,350), `verified` |
| 1095 | the person clicked the Unnamed1 tab; `list_glyphs` | `.notdef` only | as predicted: 1 glyph |
| 1096 | listener 0.170 restarted; `fontlab_status` | 0.66 / 0.170, Unnamed1 in front | as predicted |
| 1097 | `/debug/markswitch?on=0&go=yes`; in Unnamed1 `create_glyph cpq1src`, `draw_polygon` (100,0) (300,0) (200,300), `create_glyph cpq1tgt` | verified, not marked | as predicted: each reply "the changed mark is switched off in the listener", with `save_question_note` |
| 1098 | `markswitch?on=1&go=yes`; `add_component(cpq1tgt, cpq1src)` | placed, marked | as predicted |
| 1099 | the person closed Unnamed1 (X at the left of its title) | the save question | **as predicted:** "Save changes to "Unnamed1 Regular" before closing? If you don't save, your changes will be lost." (Don't Save, Cancel, OK); Cancel |
| 1100 | the person: File > New Font (`Unnamed2`, 3 fonts); mark off; `create_glyph cpq2src`, the same triangle, `create_glyph cpq2tgt`; mark on; no `add_component` | not marked | as predicted |
| 1101 | the person closed Unnamed2 | no question (control) | **as predicted:** it closed without asking. So `add_component`'s mark alone brought the question in 1099. `finish_changes`: 13 changes, one reminder |

### PC2 series: several components in one glyph (2026-11-17, FontLab 8.9.5 in Demo mode, listener 0.171 / server 0.67, through Claude Code; `create_font` without a family, one font open, `Unnamed`; `cpp1src` the triangle (100,0) (300,0) (200,300), `cpp1base` the rectangle (0,0)–(400,300), `cpp1dot` the square (0,400)–(100,500), all drawn by `draw_path`, widths 0; probe `/debug/trycomponent`, 6 calls per listener run, restarted between 1115 and 1119; one run each; no File > Save stage, nothing saved; results in [topics/reading.md](topics/reading.md))

| # | Step | Predicted | Result |
|---|---|---|---|
| 1102 | `fontlab_status`; `create_font` | 0.67 / 0.171; `Unnamed`, one font | as predicted |
| 1103–1107 | `create_glyph cpp1src`, `cpp1base`, `cpp5tgt`; `draw_path` the triangle and the rectangle | created with layers; `verified` | as predicted, 1 → 4 glyphs |
| 1108–1109 | `stage=auto` on `cpp5tgt`: `setrecipe cpp1src%2Bcpp1base`, `setauto` | read back, nothing built | as predicted |
| 1110 | `step=build` | as 1049: `cpp1src` at identity, `cpp1base` at (−200, 0), width 0 → 500, not marked | as predicted; `placed` false, `side_effect_detected` true (the width), synced, not marked |
| 1111 | `step=unauto` | both kept, marked | as predicted; width 500 |
| 1112 | `stage=offset&how=assign&element=1&dx=0&dy=0` | `cpp1base` matrix (0, 0), its ink box −200…200 → 0…400; `cpp1src` box 100…300 unchanged; width 500; `offset_placed`, marked | as predicted: `others_kept` true, raw nodes unchanged |
| 1113 | `set_glyph_width cpp5tgt 0` | 500 → 0, outline untouched | as predicted |
| 1114 | `get_glyph_outline cpp5tgt` | `verified`, both at (0, 0), ink 0–400 × 0–300 | as predicted; `source_in_step` true for both, LSB 0, advance 0 |
| 1115 | `step=clearrecipe` | recipe `""`, components and width kept, marked | as predicted |
| 1116–1118 | `create_glyph cpp1dot`, `cpp6tgt`; `draw_path` the square | `verified` | as predicted, 4 → 6 glyphs |
| 1119–1120 | listener restarted; on `cpp6tgt`: `setrecipe cpp1src%2Bcpp1base%2Bcpp1dot`, `setauto` | read back, nothing built | as predicted |
| 1121 | `step=build` | three components; `cpp1src` at identity, `cpp1base` at (−200, 0); a guess for `cpp1dot`: (−50, 0), centred on the first glyph's advance (0); the width changes | as predicted, the guess included: `cpp1dot` at (−50, 0); width 0 → 500 again; not marked |
| 1122 | `step=unauto` | all three kept, marked | as predicted; width 500 |
| 1123 | `offset&element=2&dx=150&dy=0` | `cpp1dot` box −50…50 → 150…250, y 400…500; the others kept; `offset_placed`, marked | as predicted |
| 1124 | `offset&element=1&dx=0&dy=0` | as 1112 | as predicted (call 6; the leftover recipe stays on `cpp6tgt`) |
| 1125 | `set_glyph_width cpp6tgt 400` | 500 → 400, outline untouched | as predicted |
| 1126 | `get_glyph_outline cpp6tgt` | `verified`; (0, 0), (0, 0), (150, 0); ink 0–400 × 0–500; LSB 0, RSB 0 | as predicted; `element_boxes_checked`, `source_in_step` true for all three |
| 1126a | the person's screenshots of `cpp6tgt` | three components, width 400 | as predicted: "Regular · 3 components"; Elements `cpp1dot` Δ=(150,0) badge 2, `cpp1base` badge 3, `cpp1src` badge 3; element bar of `cpp1src` X 0, Y 0, 100 %, 0°. **Not predicted:** a padlock before each element's name and in the element bar |
| 1126b | the person clicked `cpp1dot`, then `cpp1base` | — | each selected by a click (unlike the auto layer of 1055a); element bar X 150, Y 0 and X 0, Y 0; glyph bar 0 / 0 / 400 |
| 1126c | the person hovered the padlock column of the Elements panel | — | tooltip "Lock / unlock element content", grey in every row |
| 1126d | the person opened `cpp5tgt` (recipe cleared in 1115), no click | the padlock absent if the leftover recipe caused it | **wrong:** the same padlock before `cpp1base` and `cpp1src`; "Regular · 2 components", glyph bar 0 / −400 / 0, X 0, Y 0 |
| 1127 | `create_glyph cpp7tgt` | created with its layer | as predicted, 6 → 7 glyphs |
| 1128 | control: the person, Glyph > Add Component `cpp1src` into `cpp7tgt`, X 0, Y 0; hovers | one component at (0, 0); the padlock not predicted | as predicted, and **the same padlock** before `cpp1src`: FontLab marks every component so, not one placed by Glyphbridge; badge 3 → 4; glyph bar 100 / −300 / 0; Layers panel tooltip "Lock / unlock layer (Alt: all layers)"; no OUTPUT line (a GUI action) |

### PC3 series: four to 30 components and a repeated source (2026-11-17, FontLab 8.9.5 in Demo mode, listeners 0.172 and 0.173 / server 0.67, through Claude Code; the PC2 font `Unnamed`; new sources by `draw_path` or the listener's `/glyph/polygon`, widths 0; probe `/debug/trycomponent`, 6 calls per listener run, restarted before 1144, 1161 and 1170; one run each; no File > Save stage, nothing saved; results in [topics/reading.md](topics/reading.md))

| # | Step | Predicted | Result |
|---|---|---|---|
| 1129 | `fontlab_status` | 0.67 / 0.172 | as predicted; 12 changes counted |
| 1130–1135 | `create_glyph cpp1bar`, `cpp1top`, `cpp8tgt`, `cpp9tgt`; `draw_path` `cpp1bar` (0,−100)–(600,−50), `cpp1top` (0,600)–(50,650) | created with layers; `verified` | as predicted, 7 → 11 glyphs |
| 1136–1137 | on `cpp8tgt`: `setrecipe cpp1src+cpp1base+cpp1dot+cpp1bar`, `setauto` | read back, nothing built | as predicted |
| 1138 | `step=build` | four components, `cpp1bar` at (−300, 0) if centred on the first glyph's advance; width 600 if the ink width, 500 if fixed | `cpp1bar` at (−300, 0) as predicted; **width 500, not 600: the ink-width explanation is contradicted**; not marked |
| 1139–1141 | `unauto`; `offset&element=3&dx=0&dy=0`; `clearrecipe` | kept; `cpp1bar` box −300…300 → 0…600, the others kept; recipe `""` | as predicted |
| 1142–1143 | `set_glyph_width cpp8tgt 0`; `get_glyph_outline` | 500 → 0; `verified`, ink −200…600 × −100…500 | as predicted; `source_in_step` true for all four |
| 1144–1146 | listener restarted; on `cpp9tgt`: `setrecipe` with `+cpp1top`, `setauto`, `build` | five; `cpp1top` at (−25, 0); width 500 | as predicted |
| 1147–1149 | `unauto`; `element=4&dx=175&dy=0`; `clearrecipe` | kept; `cpp1top` box −25…25 → 175…225, the others kept | as predicted |
| 1150–1151 | `set_glyph_width cpp9tgt 350`; `get_glyph_outline` | `verified`, ink −300…300 × −100…650 | as predicted; LSB −300, RSB 50 |
| 1152 | listener 0.173 restarted; a script through the listener: `cpp30s01`…`cpp30s30` (source k the rectangle (0, 20k)–(10k, 20k+10)), `cpp15tgt`, `cpp30tgt` | every drawing as asked; 43 glyphs | the script stopped after `cpp30s01` only because the listener's raw replies have no `verified` (the server adds it); rerun with a node re-read of each source: all 30 as asked, both targets with layers. **An agent error:** an unintended `POST /glyph/create` made an empty glyph `zzprobe_none` (left in place), so 44 glyphs |
| 1153–1155 | on `cpp15tgt`: `setrecipe cpp30s01…s15`, `setauto`, `build` | 15 components, `cpp30sk` at (−5k, 0); width 500; under 1 s | as predicted; build 0.000 s, request 0.003 s |
| 1156–1158 | `unauto`; `element=14&dx=0&dy=0`; `clearrecipe` | kept; `cpp30s15` box −75…75 → 0…150, the other 14 kept | as predicted; 15 ink boxes read in a request of 0.006 s |
| 1159–1160 | `set_glyph_width cpp15tgt 300`; `--check --outline cpp15tgt` | `verified`, ink −70…150 × 20…310 | as predicted; all 15 `source_in_step` true; `--check` also ran its other checks (no dialog appeared) |
| 1161–1163 | listener restarted; on `cpp30tgt`: `setrecipe cpp30s01…s30`, `setauto`, `build` | 30 components by the same rule; width 500 | as predicted, in recipe order, the last at (−150, 0); build 0.001 s, request 0.006 s |
| 1164–1166 | `unauto`; `element=29&dx=0&dy=0`; `clearrecipe` | kept; `cpp30s30` box −150…150 → 0…300, the other 29 kept | as predicted; 30 ink boxes read in a request of 0.009 s |
| 1167–1168 | `set_glyph_width cpp30tgt 600`; `get_glyph_outline` (server function, timed) | `verified`, ink −145…300 × 20…610; `source_in_step` true | `verified`, ink and margins as predicted, 0.035 s; **wrong: all 30 `source_in_step` "unknown"**, "the glyph has 30 elements, more than 20" (the outline route's own cap, `_COMPONENT_BOX_MAX`, v0.130) |
| 1169 | `create_glyph cpp10tgt` | created with its layer | as predicted, 44 → 45 |
| 1170–1172 | listener restarted; `setrecipe cpp1src+cpp1src+cpp1src`, `setauto`, `build` | three separate components; copies 2 and 3 at (−100, 0) if FontLab moves by half the ink width, (−200, 0) if it moves the ink centre onto 0 (the two rules first differ here: `cpp1src`'s ink is 100…300) | three separate components; **copies at (−200, 0): the ink centre moves onto 0**; width 500 |
| 1173–1175 | `unauto`; `element=1&dx=150&dy=0`; `clearrecipe` | kept; copy 2's box −100…100 → 250…450; copies 1 and 3 kept | as predicted, copy 3 unchanged although it sat where copy 2 had been |
| 1176–1177 | `set_glyph_width cpp10tgt 0`; `get_glyph_outline` | `verified`, (0,0), (150,0), (−200,0); ink −100…450 × 0…300 | as predicted; all three `source_in_step` true |

### AC2 series: `add_component`'s list and the caps removed, live (2026-11-17, FontLab 8.9.5 in Demo mode, listener 0.174 / server 0.68, through Claude Code; the PC3 font `Unnamed`; one run each; nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 1178 | listener restarted, Claude Desktop restarted; `fontlab_status` | 0.68 / 0.174 | as predicted. **The `add_component` schema this (resumed) session loaded stayed the old one** (no `components`), also after a second restart, while the server itself published the new one (checked by listing its tools from the repository): a resumed session keeps its cached tool definitions; the list-form checks moved to a new session |
| 1179 | `get_glyph_outline cpp30tgt` | `verified`; all 30 components `source_in_step` true (all "unknown" in 1168); a timing | as predicted: `verified`, ink −145…300 × 20…610, all 30 `source_in_step` true, `element_boxes_seconds` 0.001 |
| 1180 | new session; `fontlab_status`; `add_component`'s loaded schema | 0.68 / 0.174, `Unnamed`, one font; `components` and `confirmed_untested_size` present | as predicted (a new session loads the new schema, unlike the resumed one of 1178); 45 glyphs |
| 1181–1183 | `create_glyph ac2t02`; `add_component(ac2t02, components=[cpp1src (0,0), cpp1base (0,0)])`; read | placed, `verified`, width back to 0; both at identity, ink 0–400 × 0–300 | as predicted; build 0 s, request 0.003 s; both `source_in_step` true |
| 1184–1186 | `create_glyph ac2t03`; `[cpp1src (0,0), cpp1src (250,0)]`; read | two separate components, the copy drawn (350,0) (550,0) (450,300); ink 100–550 | as predicted; matrix of the copy (…, 250, 0); width 0 |
| 1187–1189 | `create_glyph ac2t15`; 15 entries `cpp30s01`–`s15`, x −100 / 0 / 100 for k mod 3 = 0 / 1 / 2, y 50 for even k; read | placed, `verified`, ink −100…240 × 20…340, width 0 | as predicted, every offset as asked; request 0.006 s; all 15 `source_in_step` true; `element_boxes_seconds` 0.001 |
| 1190–1192 | `create_glyph ac2t31`; 31 entries (`cpp30s01`–`s30`, then `cpp30s01`), no flag; read | `needs_confirmation`, nothing changed, the glyph empty | as predicted: `changed: false`, the agent_instruction to ask the person; `ac2t31` empty |
| 1193–1196 | `create_glyph cppx.alt`, `cppx_a`; `draw_path` the square (0,0)–(100,100) and the rectangle (0,0)–(50,200) | created with layers; `verified` | as predicted |
| 1197–1199 | `create_glyph ac2tdot`; `[cpp1src (0,0), cppx.alt (500,0)]`; read | (a guess) the name read literally: placed, `cppx.alt` drawn 500–600 × 0–100; otherwise `placed: false` with the clean-up | placed, `verified`, ink 100…600 × 0…300, as guessed |
| 1200–1202 | `create_glyph ac2tund`; `[cpp1src (0,0), cppx_a (500,0)]`; read | as 1198 | **wrong:** FontLab's build placed only `cpp1src`; `placed: false`, failed checks `element_count`, `components`; clean-up ran (recipe cleared, width restored, auto layer off), not marked, with `save_question_note`; `component_states` both "not reached" **although `cpp1src` is in the glyph** at (0,0); read: one component, `verified` |
| 1203–1205 | control, the single form: `create_glyph ac2tund1`; `add_component(ac2tund1, cppx_a)`; read | fails as 1201 if the name alone is misread | **wrong:** placed, `verified`, drawn 0–50 × 0–200. So only a recipe of several glyphs drops `cppx_a` |
| 1206–1208 | control, the order swapped: `create_glyph ac2tund2`; `[cppx_a (500,0), cpp1src (0,0)]`; read | fails as 1201 (low confidence) | as predicted: only `cpp1src`, at (0,0); the same reply. The order does not matter |
| 1209–1213 | refusals, list form: target `ac2t02` (2 components); `create_glyph ac2tref`, source `ac2t03` (holds components); reads | each refused, nothing changed | as predicted; `ac2t02` unchanged, `ac2tref` empty; OUTPUT "NOT DONE component …" for both |
| 1214 | the person asked whether to place 31 with `confirmed_untested_size=true` | — | the person declined; not run. The question named the glyph `ac2tt31` by an agent typo (meant `ac2t31`) |
| 1214a | the person's screenshots: the grid, then `ac2tund` opened | one component of `cpp1src` at X 0, Y 0; width 0 | as predicted: grid thumbnails agree with every read (`ac2t31`, `ac2tref` empty); glyph bar LSB 100, RSB −300, width 0; element bar X 0, Y 0, 100 %, 0°; Elements panel one row; tab "ac2tund" with a dot after it; OUTPUT "checking the built components against the list failed: … the glyph DID change" |
| 1215 | `finish_changes` | one reminder | 20 changes, one reminder |

### AC2u series: underscore names in a recipe of several glyphs (2026-11-17, same session, font and versions as AC2; one run each; nothing saved)

Hypothesis H1: a recipe of several glyphs reads `a_b` as a ligature of `a` and `b`. Predictions per step were not written down before the runs; the "Predicted" column gives what H1 implies. Recorded on 2026-11-17 from the session's hand-over notes. Every square and rectangle below was drawn with `draw_path`.

| # | Step | Predicted (from H1) | Result |
|---|---|---|---|
| 1216 | `fontlab_status` | 0.68 / 0.174 | as predicted |
| 1217–1220 | control: `create_glyph cppxa`, the rectangle (0,0)–(50,200); `create_glyph ac2u1`; `[cpp1src (0,0), cppxa (500,0)]`; read | placed, `verified` (no underscore) | as predicted |
| 1221–1228 | `cpp_x` (underscore in the middle) into `ac2u2`, `_cppx` (leading underscore) into `ac2u3`, each the same rectangle, each listed after `cpp1src`; reads | both dropped (no glyphs named by the parts) | as predicted: only `cpp1src` built in each; `placed: false`, clean-up ran |
| 1229–1234 | `create_glyph cpp`, the square (0,0)–(30,30); `create_glyph x`, the square (0,400)–(20,420) (FontLab gave it U+0078); `create_glyph ac2u4`; `[cpp1src (0,0), cpp_x (500,0)]`; read | the parts `cpp` and `x` placed instead of `cpp_x` | as predicted: FontLab built `cpp1src` (0,0), `cpp` (−15,0) and `x` (0,0), read `verified`; `cpp_x` itself ignored; the tool's name check caught the wrong parts. H1 holds (one run) |
| 1235 | `finish_changes` | one reminder | 18 changes, one reminder |

### AC3 series: the 0.175 / 0.69 build live (2026-11-17, FontLab 8.9.5 in Demo mode, listener 0.175 / server 0.69, through Claude Code in a new session with the 0.69 tool description; `create_font` without a family, one font open, `Unnamed`; prefix `ac3`; one run each; no File > Save stage, nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 1236 | setup: `fontlab_status` (0.69 / 0.175, no font open); `create_font`; `create_glyph` `ac3s1`, `ac3s2`, `ac3s_x`, `ac3t1`–`ac3t3`; `draw_polygon` `ac3s1` the triangle (100,0) (300,0) (200,300), `ac3s2` the rectangle (0,0)–(400,300), `ac3s_x` the square (50,400)–(150,500); widths 0 | every step `verified`, layers created | as predicted; the first glyph's mark read `glyph_has_changes: false`, every later one true (as in 668; information only since server 0.52) |
| 1237 | `add_component ac3t1`, `[ac3s1 (0,0), ac3s_x (500,0)]`; then `get_glyph_outline ac3t1` | refused before any write; `ac3t1` empty | as predicted: the server refused, naming `components[1] 'ac3s_x'` and 1234; `ac3t1` read `empty: true`. The listener's own refusal was not reached (stub only) |
| 1238 | `add_component ac3t2`, single form, `ac3s_x` at (0, 0) | placed, `verified`, width 0 | as predicted |
| 1239 | `add_component ac3t3`, `[ac3s1 (0,0), ac3s2 (500,0)]` | both placed, `verified`, width written back to 0 | as predicted; `elapsed_seconds` 0.003 |
| 1239a | `finish_changes` | one reminder | 12 changes, one reminder |

Not reached live: the per-entry states after a dropped entry and `components_after`. The only drop seen live came from an underscore name, which the server and the listener now refuse, so no known request makes the build drop an entry; both stay stub-tested.

### RM series: removing a component through the API (2026-11-17, FontLab 8.9.5 in Demo mode, listener 0.176 / server 0.69, through Claude Code; the AC3 font `Unnamed`, FontLab not restarted, listener restarted once before 1240a; prefix `cppr`; probe `/debug/trycomponent`, stages `removeshape` and `clearcomponents`, 5 of 6 calls used; one run each; no File > Save stage, nothing saved; results in [topics/reading.md](topics/reading.md) "Components: removing one through the API")

| # | Step | Predicted | Result |
|---|---|---|---|
| 1240 | names only, listener 0.175: `/debug/classdir?name=flLayer&members=…` and `name=flShape&members=…` (nothing called) | candidate calls with signatures | `flLayer.removeShape(flShape[, bool recursive=true])`, `clearComponents()`, `removeAllShapes([ShapeType shape_type=AnyShape])`, `cleanEmptyShapes()`, `replaceShape(old, new)`, `components` "list(name, transform)"; `flShape.remove([flObject])`, `decomposite()`, `ejectTo([clone[, apply_tx]])` |
| 1240a | setup, listener 0.176: `create_glyph` `cpprs1`–`cpprs3`, `cpprt1`–`cpprt5`; `draw_polygon` `cpprs1` the triangle (100,0) (300,0) (200,300), `cpprs2` the rectangle (0,0)–(400,300), `cpprs3` the square (0,400)–(100,500); `add_component`: `cpprt1` and `cpprt2` `[cpprs1 (0,0), cpprs2 (500,0)]`, `cpprt3` `[cpprs1 (0,0), cpprs1 (300,0)]`, `cpprt4` `cpprs2` at (0,0), `cpprt5` `[cpprs1 (0,0), cpprs2 (500,0), cpprs3 (0,0)]`; widths 0 | every step `verified` | as predicted |
| 1241 | `removeshape&target=cpprt1&element=1&recursive=0` | `removed` true: `cpprs1` at (0,0) left, its box kept; sources, width, glyph count, `autoLayer`, recipe unchanged; synced and marked | as predicted: `call_returned` None, shapes 2 → 1, nodes 7 → 3, 0.002 s; `glyph_has_changes` true. FontLab's right sidebearing read −900, not −300 (the known lag) |
| 1242 | the person, Edit menu (nothing chosen) | Undo offers nothing, as after `add_component` (1090) | as predicted: Undo and Redo greyed out; the grid thumbnail of `cpprt1` showed the triangle only |
| 1243 | `removeshape&target=cpprt2&element=0&recursive=1` | as 1241: `cpprs2` at (500,0) left | as predicted; no difference from `recursive=0` seen |
| 1244 | `removeshape&target=cpprt3&element=0&recursive=0` (one source twice) | the copy at (300,0) left | as predicted; `reference_count` read 1 on every component before and after, also for the source used twice |
| 1245 | `removeshape&target=cpprt4&element=0&recursive=0` (the only component); then `add_component cpprt4`, `cpprs3` at (0,0) | empty, layer kept; placing again `verified` | as predicted: shapes 1 → 0, `empty_after` true, layer `Regular` kept; `add_component` `verified` |
| 1246 | `clearcomponents&target=cpprt5` (three components) | all three gone, layer kept, sources unchanged | **wrong:** returned None and changed nothing (elements, boxes, outline, state the same); `changed` false, `removed` false, not marked. `componentsCount()` read 0 on every target of this series, before and after |
| 1247 | the person's screenshot of the grid | thumbnails agree with the reads | as predicted: `cpprt1` triangle, `cpprt2` rectangle, `cpprt3` one triangle, `cpprt4` the small square, `cpprt5` all three |
| 1247a | `finish_changes` | one reminder | 17 changes, one reminder |

### CC series: the component count (0.177 / 0.70) and the width write-back (0.178 / 0.71) live (2026-11-17, FontLab 8.9.5 in Demo mode, through Claude Code in a resumed session; the RM font `Unnamed`; one run each; no File > Save stage, nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 1248 | `fontlab_status` | 0.177 / 0.70 | as predicted |
| 1249 | `get_glyph_outline cpprt5` (3 components) | `verified`; the new note | as predicted: "3 of the glyph's elements are components; their outlines are included in this reply" |
| 1250 | `add_component .notdef`, `cpprs2` | placed, or refused if `.notdef` has no layer | refused, nothing changed: no layer |
| 1250a | `set_glyph_width .notdef 500` (layer created, 250 → 500), then the same `add_component` | placed | **`placed: false`**, only `width_unchanged` failed; the component is in the glyph; not marked |
| 1250b | `get_glyph_sidebearings .notdef` | — | width **0**: the single form had no width write-back (the list form had one); `.notdef` left so |
| 1250c | `check_notdef` | `has_outline`, evidence "components 1" | as predicted: "nodes 4, shapes 1, components 1" |
| 1251 | `move_nodes` on `cpprt1` | refused, a component | as predicted |
| 1252 | `add_component` into `cpprt1` | refused, not empty | as predicted |
| 1253 | after listener 0.178 / server 0.71: `fontlab_status`; setup `cppw1`–`cppw3` at width 500, `cppws` the square (0,0)–(200,200) at advance 300 | 0.178 / 0.71; setup `verified` | as predicted |
| 1254 | single form, `cpprs2` (advance 0) into `cppw1` | `verified`, width 500, `width_set_by_build` 0 | as predicted |
| 1255 | control: single form, `cppws` (advance 300) into `cppw2` | `width_set_by_build` 300 if FontLab takes the source's advance | **300**; `verified`, width 500: a one-glyph recipe build sets the width to the source's advance (one run each, 1254 and 1255) |
| 1256 | list form `[cpprs1, cpprs2]` into `cppw3` | `verified`, width 500, `width_set_by_build` 500 | `verified`, width 500, no `width_set_by_build`: FontLab's width equalled the target's 500, so this run cannot tell |
| 1256a | `finish_changes` | one reminder | 12 changes, one reminder |

### RC series: `remove_component` live (2026-11-18, listener 0.179 / server 0.72, FontLab 8.9.5 in Demo mode, through Claude Code in a resumed session; a new font `Unnamed`; one run each; no File > Save stage, nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 1257 | `fontlab_status` | 0.179 / 0.72 | as predicted; no font open (the RM font was gone) |
| 1257a | setup: `create_font` (`Unnamed`); `create_glyph` `rmcs1`–`rmcs3`, `rmct1`–`rmct6`; `draw_polygon` `rmcs1` the triangle (100,0) (300,0) (200,300), `rmcs2` the rectangle (0,0)–(400,300), `rmcs3` the square (0,400)–(100,500); `add_component`: `rmct1`, `rmct3`, `rmct4` `[rmcs1 (0,0), rmcs2 (500,0)]`, `rmct2` the same plus `rmcs3 (0,0)`, `rmct5` `rmcs1`, `rmct6` 30 (`rmcs3` and `rmcs1` in three rows, x 0–1350 by 150) | every step `verified` | as predicted; each list build reported `width_set_by_build` 500, written back to 0 |
| 1257b | `get_glyph_outline rmct1` | element 1 `rmcs2` at (500, 0) | as predicted; both component shapes read `is_composite` **true** |
| 1258 | `remove_component rmct1`, index 1, `rmcs2`, (500, 0) | `removed`, `rmcs1` left, width 0 | as predicted, 0.003 s, synced and marked |
| 1259 | `rmct4`, index 1 named `rmcs1` | refused, nothing changed | as predicted |
| 1259a | `rmct4`, index 1 `rmcs2` at (499, 0) | refused, nothing changed | as predicted; the text read the offset as "(500.0, -0.0)" |
| 1259b | `get_glyph_outline rmct4` | unchanged | as predicted: two components, `verified` |
| 1260 | `rmct2`, list: index 0 `rmcs1`, index 2 `rmcs3` | `removed`, `rmcs2` at (500, 0) left | as predicted, 0.003 s |
| 1261 | `rmct3`, list: both | `removed`, `empty_after` true | as predicted |
| 1262 | `rmct6`, list: all 30 | `removed`, empty, under 0.05 s | as predicted, 0.004 s |
| 1263a | the person drew a rectangle in `rmct5` with FontLab's Rectangle tool; `get_glyph_outline` | element 0 the component, element 1 a contour | as predicted: the contour (318,281)–(460,446), `is_composite` false |
| 1263 | `rmct5`, index 0 `rmcs1` | `removed`, the contour kept | as predicted, 0.006 s, `components_after` `["not a component"]` |
| 1263b | `get_glyph_outline rmct5` | the rectangle alone | as predicted, node for node, `verified` |
| 1264 | `create_font` | `Unnamed1`, fonts 1 → 2 | as predicted |
| 1264a | `rmct4`, index 1 `rmcs2` (500, 0), `Unnamed1` in front | refused: no such glyph | as predicted |
| 1264b | the person clicked the `Unnamed` tab; the same call | `removed` in `Unnamed Regular`, `fonts_open` 2, the switch noted | as predicted |
| 1264c | `finish_changes` | one reminder | 26 changes, one reminder |

### NE series: the recipe build on a glyph that is not empty (2026-11-18, listener 0.180 / server 0.72, FontLab 8.9.5 in Demo mode, through Claude Code; probe `/debug/trycomponent` `stage=auto&nonempty=yes`, requests sent straight to the listener after the user's go-ahead; a new font `Unnamed`; one run each; no File > Save stage, nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 1265 | `fontlab_status` | 0.180 / 0.72 | as predicted; no font open |
| 1265a | setup: `create_font` (`Unnamed`); `create_glyph` `cppnes1`, `cppnet1`, `cppnes2`, `cppnet2`, `cppnet3`; `draw_polygon` `cppnes1` the triangle (100,0) (300,0) (200,300), `cppnes2` the square (0,400)–(100,500), `cppnet1` the rectangle (500,0)–(700,200); `add_component` `cppnes2` at (300, 0) into `cppnet2` and `cppnet3` | every step `verified` | as predicted; every width 0 |
| 1265b | the gate without `go` | the step described, nothing changed | as predicted |
| 1266 | `cppnet1` (one contour), `setrecipe` `cppnes1` | recipe set, outline unchanged, `existing_kept` true | as predicted |
| 1267 | `setauto` | `autoLayer` true; nothing built yet (as 1041a), the other candidate a rebuild | as predicted: nothing built, `existing_kept` true |
| 1268 | `build` | A (about 60 %): the layer rebuilt from the recipe alone, the rectangle lost; B: the component added beside it | **A**: `buildAuto()` returned True; the layer holds one shape, a component of `cppnes1` at identity (ink 100…300 × 0…300); the rectangle is gone (`existing_missing`, `existing_kept` false, `placed` false); width 0, sources and glyph count unchanged; synced, not marked |
| 1269 | `unauto` | `autoLayer` false, elements as after 1268 | as predicted; `component_normal` true, `existing_kept` false, not marked |
| 1270 | `clearrecipe` | recipe `""`, elements unchanged | as predicted; `recipe_cleared` true, not marked |

### TL series: a temporary layer in the target glyph (2026-11-18, listener 0.181 / server 0.72, FontLab 8.9.5 in Demo mode, through Claude Code; probe `/debug/trycomponent` `stage=templayer`, requests sent straight to the listener after the user's go-ahead; the font `Unnamed` of NE; one run each; no File > Save stage, nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 1271 | `fontlab_status` | 0.181 / 0.72, `Unnamed` open | as predicted |
| 1271a | setup: `create_glyph cppnet4`, `draw_polygon` the rectangle (500,0)–(700,200) | `verified` | as predicted; the gate text of `stage=templayer` shown without `go` |
| 1272 | `cppnet2` (one component of `cppnes2` at (300, 0)), `addlayer` | about 65 %: the layer added, Regular stays active; the alternative: the new layer becomes active | **the alternative**: layers `Regular`, `gb_temp_component`; the active layer is now `gb_temp_component` (empty, autoLayer off, recipe `""`); `Regular` unchanged (the component, its ink box (300…400 × 400…500), contours); width, source and glyph count unchanged; `layer_added` false only because the active layer changed; sync verdict `at_risk` (most likely the check compares the legacy view with the now empty active layer; not isolated); not marked. The series stopped here, as agreed |
| 1273 | after the listener restart (0.182): `fontlab_status` | 0.182 / 0.72, `Unnamed` open | as predicted |
| 1273a | `create_glyph cppnet5` (not a test of the probe: the setup for the next series) | created with its layer `Regular` | **created without a layer**: `layer_note` "the glyphs of this font have different layer names (['Regular', 'gb_temp_component'])": the temporary layer left in `cppnet2` (1272) stops `create_glyph` from choosing the new glyph's layer name; not marked. So a temporary layer left behind affects other tools. `cppnet5` is not used; Glyph > Add Component must not be used on it (the crash of 612–619) |
| 1274 | `cppnet4` (the rectangle (500,0)–(700,200)), `addlayer` | as 1272: added, the new layer active | as predicted (as 1272): `gb_temp_component` added and active, `Regular` unchanged, sync `at_risk`, not marked |
| 1275 | `activate` | about 70 %: `Regular` active, `isActive` agrees, nothing else changed | as predicted: `Regular` active, `is_active` working True / temp False, `layers_unchanged`, `working_active` true; sync `synced` |
| 1276 | `build` `cppnes1` | about 60 %: five sub-calls ok, one component on the temporary layer | as predicted: every sub-call read back as set, `buildAuto()` True; the temporary layer holds one component of `cppnes1` at identity (ink 100…300 × 0…300); `Regular`, widths, source, glyph count unchanged; `built` true |
| 1277 | `move` | `Regular` gains it; the temporary layer still holds it (about 55 %) | as predicted: `Regular` holds the rectangle and the component, the temporary layer still holds it; `addShape` returned an `flShape` (not the Python object passed); `moved` true |
| 1278 | `removelayer` | about 50 / 50: the component survives or goes with the layer | **survives**: only `Regular` left, active; the rectangle and the component as before; `placed_beside` true; marked, synced |
| 1279–1283 | `cppnet3` (a component of `cppnes2` at (300, 0)): `addlayer`, `activate`, `build`, `move`, `removelayer` | as for `cppnet4` | as predicted, step for step: the new layer active after 1279, `working_active` true (1280), `built` (1281), `moved` with the temporary layer still holding it (1282), `placed_beside` true, marked (1283) |
| 1283a | `get_glyph_outline cppnet4` | `verified`: the rectangle and a component of `cppnes1` on layer `Regular` | `verified` (ink 100…700 × 0…300, FontLab's box), the rectangle and the triangle as drawn; **but the component names `component_layer` `gb_temp_component`**, a layer `cppnes1` does not have; `source_in_step` `"unknown"` for that reason. The probe's checks compared the moved component with the one on the temporary layer, which named the same layer, so they did not catch it |
| 1284 | the person opened `cppnet4` in a glyph window (screenshot, nothing clicked in the glyph) | FontLab shows two elements; perhaps a warning or the layer name for the component | LAYERS & MASTERS: only `Regular`, "1 cpn., 1 el."; ELEMENTS: a component row `cppnes1` with the padlock and reference badge **4** (uses plus one: `cppnet1`, `cppnet3`, `cppnet4`, as in the Elements-badge watch point), and the rectangle, 4/4 nodes; the triangle drawn grey at (100,0)–(300,0)–(200,300), the rectangle at (500,0)–(700,200); no warning, and the panel shows no source-layer name, so this view cannot tell `gb_temp_component` from `Regular` |
| 1285 | after the listener restart (0.183): `fontlab_status`; the gate text of `stage=fixlayer` | 0.183 / 0.72 | as predicted |
| 1285a | `fixlayer` `cppnet4`, element 1 (`cppnes1`, naming `gb_temp_component`) | A (about 55 %): set, nothing else changed; B: refused or not read back | **A**: `componentLayer` reads `Regular`; the component's source, matrix and ink box (100…300 × 0…300), the rectangle, the outline, width, source and glyph count unchanged; `layer_set` true; marked, synced; 0.008 s |
| 1286 | `get_glyph_outline cppnet4` | `verified`, layer `Regular`, `source_in_step` true | as predicted |
| 1287 | `fixlayer` `cppnet3`, element 1 | as 1285a | as predicted: `layer_set` true; `cppnes2` at (300, 0) unchanged; marked |
| 1288 | `get_glyph_outline cppnet3` | as 1286 | as predicted: both components on `Regular`, `source_in_step` true each, `verified` |
| 1289 | control: `fixlayer` `cppnet3`, element 0 (`cppnes2`, already `Regular`) | refused, nothing changed | as predicted: "already names the layer 'Regular'" |
| 1290 | after the listener restart (0.184): `fontlab_status`, the gate texts; `droptemp` `cppnet2` | about 80 %: `setActive()`, then the layer removed, its component unchanged | as predicted for the layer: `setActive()` made `Regular` active, `removeLayer` left only `Regular`, active; `working_kept`, `temp_dropped` true; not marked (a clean-up step). **But the element `droptemp` found in `Regular` was already a plain shape** (`is_component` false, offset (300, 0)), not the component of `cppnes2` it held after 1272 |
| 1291 | `get_glyph_outline cppnet2` | `verified`, one component of `cppnes2` at (300, 0) | `verified`, the square (300…400 × 400…500), **one plain shape**, `is_component` false, its transform (300, 0) kept: the component had become contours between 1272 and 1290 ([WATCH-POINTS.md](WATCH-POINTS.md), the second occurrence) |
| 1292 | `create_glyph cppnet6` | `layer_created` `Regular` again | as predicted: the font's layers agree again |
| 1293 | `draw_polygon cppnet6`, the rectangle (500,0)–(700,200) | `verified` | as predicted |
| 1294–1296 | `cppnet6`: `addlayer`, `activate`, `build` `cppnes1` | as 1274–1276 | as predicted: the new layer active, then `Regular` again; `built` true |
| 1297 | `setlayer` | about 75 %: `temp_layer_set` true | as predicted: the component on the temporary layer names `Regular`, nothing else changed |
| 1298 | `move` | `moved`, `component_layer_matches` true | as predicted |
| 1299 | `removelayer` | `placed_beside` true, marked | **as predicted: the first full pass of the route**; only `Regular`, active; the rectangle and the component; marked, synced |
| 1300 | `get_glyph_outline cppnet6` (and `cppnet1` as a check) | `verified`, the component on `Regular`, `source_in_step` true | as predicted; `cppnet1`'s recipe-built component is still a component |
| 1283b | `get_glyph_outline cppnet3` | as 1283a | `verified` (ink 100…400 × 0…500); `cppnes2` at (300, 0) on `Regular`, `source_in_step` true; the new `cppnes1` component names `gb_temp_component`, as in 1283a |

### H1 series: what turned `cppnet2`'s component into a plain shape (2026-11-18, listener 0.184 / server 0.72, FontLab 8.9.5 in Demo mode, through Claude Code; probe `/debug/trycomponent` `stage=templayer`, requests sent straight to the listener after the user's go-ahead; the TL font `Unnamed`, one font open; one run; no File > Save stage, nothing saved)

Hypothesis H1: `create_glyph`'s `font.update()`, run after a listener restart had emptied the update guard's memory, flattens the component of a glyph whose empty temporary layer is active and unsynced. Predicted for the whole series: only R4 (`cppnet10`) flattens. The targets were not read between steps, only by the probe's own replies and at the end (1314).

| # | Step | Predicted | Result |
|---|---|---|---|
| 1301 | `fontlab_status`, `list_glyphs` | 0.184 / 0.72, `Unnamed` open | as predicted; the nine glyphs of TL |
| 1302 | setup: `create_glyph` `cppnet7`–`cppnet10`, then `add_component` `cppnes2` at (300, 0) into each | layers `Regular`, `verified` | as predicted: each `layer_created` `Regular`, `placed`, `verified`, synced, marked; `font.update()` ran in each `create_glyph` (no temporary layer existed) |
| 1303–1304 | R1 (control) `cppnet7`: `addlayer`, `droptemp` | the temporary layer active, then dropped; the component kept | as predicted: `gb_temp_component` active, sync `at_risk`; `droptemp`: `setActive()` of `Regular`, the layer removed, the component of `cppnes2` / `Regular` at (300, 0) before and after, synced |
| 1305 | R2 `addlayer cppnet8` | as 1303 | as predicted |
| 1306 | R2 `create_glyph cppnex1` | the refresh skipped to protect `cppnet8`; created **without** a layer (as 1273a) | the refresh skipped, `display_refresh_skipped_to_protect` `["cppnet8"]` (as predicted); **but created with its layer `Regular`** (`layer_name_source` "other glyphs"), against 1273a |
| 1307 | R2 `droptemp cppnet8` | the component kept | as predicted: a component before and after, synced |
| 1308–1309 | `addlayer` `cppnet9`, `cppnet10`, left | as 1303 | as predicted: each temporary layer active, `at_risk` |
| — | the person restarted the listener (0.184 in the OUTPUT panel; FontLab's grid still showed 13 glyphs, without `cppnex1`) | | |
| 1310 | `fontlab_status` | 0.184 / 0.72 | as predicted |
| 1311 | R3 `droptemp cppnet9` (no `create_glyph` before it) | the component kept | as predicted: a component before and after, synced |
| 1312 | R4 `create_glyph cppnex2` | `font.update()` runs (no skip), no layer | `font.update()` ran (no skip, as predicted); **created with its layer `Regular`** |
| 1313 | R4 `droptemp cppnet10` | `Regular` holds a plain shape | as predicted: `Regular` held one plain shape at (300, 0) before the clean-up; the layer dropped |
| 1314 | `get_glyph_outline` `cppnet7`–`cppnet10`, `cppnet1`, `cppnet3`, `cppnet4`, `cppnet6` | only `cppnet10` a plain shape | **not as predicted: `cppnet8`, `cppnet9` and `cppnet10` are plain shapes** (the square at 300…400 × 400…500, `is_component` false, the offset (300, 0) kept, `verified`); `cppnet7`, and the components of `cppnet1`, `cppnet3`, `cppnet4`, `cppnet6`, are still components, `source_in_step` true |

Reading: `font.update()` ran only in 1302 (before any temporary layer) and 1312; `cppnet9` was a component in 1311, so 1312 is the likely moment for it. `cppnet8` changed somewhere between 1307 and 1314, not narrowed. H1 as predicted ("only the glyph with the active temporary layer") is contradicted; why `cppnet7` stayed a component is open ([WATCH-POINTS.md](WATCH-POINTS.md)). Lesson: read every target after every step.

### Run C: the moment of the flattening (2026-11-18, the same conditions as the H1 series; every target read straight from `/glyph/outline` after every step)

Targets `cppnec1`–`cppnec4`, each a component of `cppnes2` at (300, 0); `cppnec1` mirrors `cppnet7`, `cppnec2` `cppnet8`, `cppnec3` `cppnet9`; `cppnec4` never gets a temporary layer. "All components" below means all four read as components, unless a row says otherwise.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1315 | `fontlab_status`; the reading script checked on `cppnet7`, `cppnet8`, `cppnet4` | 0.184 / 0.72 | as predicted; the script agreed with 1314 |
| 1316 | setup: `create_glyph`, then `add_component` `cppnes2` at (300, 0), for `cppnec1`–`cppnec4` | four components, `verified` | as predicted |
| 1317 | C1 `addlayer cppnec1` | all components (90 %) | as predicted; while its temporary layer was active, `/glyph/outline` of `cppnec1` listed no elements (`available` false; also 1319, 1320, 1322, 1323 for the glyph then holding one) |
| 1318 | C2 `droptemp cppnec1` | all components (90 %) | as predicted |
| 1319 | C3 `addlayer cppnec2` | all components (90 %) | as predicted |
| 1320 | C4 `create_glyph cppnexc1` | the refresh skipped; all components (75 %) | as predicted: skipped to protect `cppnec2`; `cppnexc1` got its layer `Regular` |
| 1321 | C5 `droptemp cppnec2` | all components (80 %) | as predicted |
| 1322 | C6 `addlayer cppnec3`, left | all components (90 %) | as predicted |
| — | the person restarted the listener | | |
| 1323 | `fontlab_status`; read | all components (70 %) | as predicted: the restart alone changed nothing |
| 1324 | C7 `droptemp cppnec3` | all components (85 %) | as predicted |
| 1325 | C8 `create_glyph cppnexc2`: `font.update()` runs | if H1 repeats, `cppnec2` and `cppnec3` flatten, `cppnec1` and `cppnec4` do not (about 55 %) | **as predicted**: `cppnec2` and `cppnec3` plain shapes, the offset (300, 0) kept; `cppnec1`, `cppnec4` (and `cppnet7`, read as well) components |
| 1326 | C9 `create_glyph cppnexc3`: a second `font.update()` | no further change (70 %) | as predicted |
| 1327 | `get_glyph_outline` `cppnec1`–`cppnec4` | as 1326 | as predicted, all `verified`; `source_in_step` true on the two components |

Reading (one run, consistent with 1301–1314): the plain shapes appear at the next `font.update()` that runs, not at the restart nor at a skipped `create_glyph`. A glyph flattened only when, while its temporary layer was active, a `create_glyph` ran with its refresh skipped (`cppnec2`, `cppnet8`) or the listener restarted (`cppnec3`, `cppnet9`, `cppnet10`, `cppnet2`). A temporary layer added and dropped with nothing in between (`cppnec1`, `cppnet7`) and the route run step by step with nothing in between (`cppnet6`) did not flatten at later updates. The cause inside these two events is not isolated ([WATCH-POINTS.md](WATCH-POINTS.md)).

### PB series: the temporary-layer route on a Power Brush target (2026-11-18, listener 0.185 / server 0.72, FontLab 8.9.5 in Demo mode, through Claude Code; probe `/debug/trycomponent` `stage=templayer&brush=yes`, requests sent straight to the listener after the user's go-ahead (build approval of 0.185); the font `Unnamed`, one font open; one run; no File > Save stage, nothing saved)

The brush glyphs were drawn by the person (Font > New Glyph > Create Blank, the Power Brush tool, default brush 50, one stroke, the tab closed afterwards). Every read went through `/glyph/outline` (modern layer only). Hypothesis: the guard's full check (`sync=full`, it reads `glyph.layers` and `glyph.layer`) arms F1, the light check (`sync=light`) does not.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1328 | `fontlab_status` after the listener restart | 0.185 / 0.72 | as predicted |
| 1329 | the person: `cpppb1`, `cpppb2`, `cpppb3`, one stroke each, tabs closed | — | done, one glyph at a time |
| 1330 | read all three | one brush shape each (`isComposite` true, not a component) | as predicted: 51, 69 and 51 nodes |
| 1331–1336 | PB-L: `cpppb2`, `addlayer`, `activate`, `build cppnes1`, `setlayer`, `move`, `removelayer`, `sync=light` | as on a plain target; the brush kept | as predicted: every step `synced` (also `addlayer`), `working_active`, `built`, `temp_layer_set`, `moved`, `component_layer_matches`, `placed_beside` true, marked; the brush shape unchanged beside the new component (69 + 3 nodes) |
| 1337 | `create_glyph cpppbx1` (`font.update()` ran); read all three | all keep their brush (70 %) | as predicted |
| 1338–1343 | PB-F: the same route on `cpppb3`, `sync=full` | as PB-L | as predicted; `addlayer` read `at_risk` (as with plain targets), the later steps `synced`; `placed_beside` true, marked |
| 1344 | `create_glyph cpppbx2`; read all three | **`cpppb3` flattened (75 %)**, the others kept | **not as predicted**: all three still hold their brush |
| 1345 | added: `create_glyph cpppbx3`, a second `font.update()`; read; `get_glyph_outline cpppb3` | about 50 / 50 for `cpppb3` | all three still brush; `cpppb3` `verified`, the brush element with fractional nodes, the component `source_in_step` true |

Reading (one run): the route places a component beside a Power Brush shape and leaves it unchanged, in both modes. The full check's legacy reads, followed by two `font.update()` calls, did not flatten these GUI-drawn brush glyphs with closed tabs, so the hypothesis is contradicted here; what arms F1 stays open ([WATCH-POINTS.md](WATCH-POINTS.md)).

### NB series: `add_component` on a glyph that is not empty, live (2026-11-18, listener 0.186 / server 0.73, FontLab 8.9.5 in Demo mode, through a NEW Claude Code session with the 0.73 tool description; FontLab had been closed, so `create_font` without a family, one font open, `Unnamed`; prefix `cpq`; one run each; no File > Save stage, nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 1346 | `fontlab_status` (0.73 / 0.186, no font open); `create_font`; `create_glyph` `cpqs1`, `cpqs2`, `cpqt1`–`cpqt5`; `draw_polygon` `cpqs1` the triangle (100,0) (300,0) (200,300), `cpqs2` the square (0,400)–(100,500), `cpqt1` and `cpqt4` the rectangle (0,0)–(400,300); `add_component cpqt2` `cpqs2` at (300, 0) | every step `verified`, all widths 0 | as predicted; the empty target's reply said `placement: "empty layer"` |
| 1347 | single form onto a contour: `cpqt1` ← `cpqs1` at (500, 0) | `placement` "temporary layer", `placed`, `verified`, `existing_kept`, width 0 | as predicted |
| 1348 | single form onto a component: `cpqt2` ← `cpqs1` at (0, 0) | as 1347 | as predicted |
| — | the person: one Power Brush stroke in `cpqt3` (empty) | — | done; ELEMENTS showed one brush element |
| 1349 | single form onto a brush: `cpqt3` ← `cpqs2` at (300, 0) | as 1347, the brush kept | as predicted |
| — | the person: one Power Brush stroke in `cpqt4` (beside the rectangle) | — | done; `Regular` read "2 elements" |
| 1350 | list form onto a brush with a contour: `cpqt4` ← `cpqs1` (500, 0), `cpqs2` (500, 0), `cpqs1` (800, 0) | as 1347, in list order | as predicted; `elapsed_seconds` 0.004 |
| 1351a | `draw_polygon cpqt5` the rectangle; the person: LAYERS & MASTERS **+**, Add Layer dialog defaults (current glyph only), OK | — | a second layer `New Layer`, which FontLab made the active one (ELEMENTS empty) |
| 1351b | the person clicked `Regular` to make it active (see below why) | — | `Regular` active, the rectangle shown |
| 1351 | `cpqt5` ← `cpqs1` at (500, 0) | refused, nothing changed | as predicted: "a glyph that is not empty needs exactly one layer, the active one (it has ['New Layer', 'Regular'], active 'Regular')"; the text says "nothing was changed" twice |
| 1352 | `create_glyph cpqx1` (`font.update()` ran); `get_glyph_outline` `cpqt1`–`cpqt5` | all unchanged, the brushes still brush, `verified` | as predicted: every read `verified`, the old elements first, then the components in order, each `source_in_step` true; `cpqt3` and `cpqt4` brushes `is_composite` true, `is_component` false (63 and 33 nodes); `cpqt5` the rectangle only; widths 0 |

`finish_changes`: 19 changes. The code ([glyphbridge_fontlab_mcp_listener.py](../glyphbridge_fontlab_mcp_listener.py) `add_component`) tells empty from not empty by the active layer only, and the empty route does not count layers; 1353 ran that case ([WATCH-POINTS.md](WATCH-POINTS.md)).

| # | Step | Predicted | Result |
|---|---|---|---|
| — | the person clicked `New Layer` in `cpqt5` | — | `New Layer` active, ELEMENTS empty, the grid thumbnail empty |
| 1353 | `cpqt5` ← `cpqs1` at (500, 0) | `placement` "empty layer", `placed` and `verified` true, the component on `New Layer` (75 %); else a refusal | **partly as predicted**: the empty route ran (`steps_done` recipe … recipe_cleared) and wrote, but `placed` false, failed check `one_component`, though `elements_after` listed one component of `cpqs1` at (500, 0); no mark; `cleanup` empty; nothing restored |
| 1353a | `get_glyph_outline cpqt5` (`New Layer` active) | only the component | as predicted, but its `component_layer` is **`New Layer`**, which `cpqs1` lacks (as TL 1283); status `verified`, `source_in_step` "unknown" |
| 1353b | the person clicked `Regular`; read | the rectangle only | as predicted, `verified`; the panel read `New Layer` "1 component"; the grid thumbnail showed the rectangle and the triangle (seen once) |

Reading (one run): a glyph whose active layer is empty beside a full one takes the empty route; the build names the active layer as the source's layer, so the check fails, though under the name `one_component`; the read calls such a glyph `verified`. `finish_changes`: 1 change. `cpqt5`'s component on `New Layer` is left in place. Not run: a failure partway and its restore, the list form's refusals on a non-empty target, two fonts.

### NB2 series: the one-layer rule, live (2026-11-18, listener 0.187 / server 0.74, FontLab 8.9.5 in Demo mode, through a NEW Claude Code session after a listener restart and a full Claude Desktop restart, with the 0.74 tool description; the NB font `Unnamed`, one font open; one run each; no File > Save stage, nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 1354 | `fontlab_status`; `list_glyphs`; `get_glyph_outline cpqt5` (`Regular` active since 1353b) | 0.74 / 0.187; 9 glyphs; the rectangle only, `verified`, width 0 | as predicted |
| 1355 | `cpqt5` ← `cpqs1` at (500, 0), `Regular` active; read | refused, nothing changed, "nothing was changed" once | as predicted: "Glyph 'cpqt5': nothing was changed: add_component needs a glyph with exactly one layer, the active one (it has ['New Layer', 'Regular'], active 'Regular')"; the rectangle unchanged, `verified` |
| — | the person clicked `New Layer` in `cpqt5` | — | `New Layer` active, "1 component"; ELEMENTS `cpqs1` Δ=(500,0) |
| 1356 | the same call, `New Layer` active; read | refused, the same text with "active 'New Layer'" | as predicted; the 1353 component only, `component_layer` `New Layer`, `verified`, `source_in_step` "unknown" |
| 1357 | `cpqx1` (empty, one layer) ← `cpqs2` at (0, 0) | `placement` "empty layer", `placed`, `verified`, width 0; `width_set_by_build` 500 (a guess) | as predicted, marked, but no `width_set_by_build`: the build left the width at 0, which is `cpqs2`'s advance (as 1254, 1255) |
| 1358 | `cpqt1` (the rectangle, `cpqs1` (500, 0)) ← `cpqs2` at (800, 0) | `placement` "temporary layer", `placed`, `verified`, `existing_kept`, width 0 | as predicted, marked |
| 1358a | read `cpqx1`, `cpqt1` | both `verified`, the components naming `Regular` | as predicted: `cpqx1` `cpqs2` at (0, 0); `cpqt1` the rectangle, `cpqs1` (500, 0), `cpqs2` (800, 0), each `source_in_step` true; widths 0 |

Reading (one run): the one-layer rule refuses a glyph with two layers, whichever is active, before any change; one-layer targets, empty and not, still take their routes. `finish_changes`: 2 changes. `cpqt5`'s component on `New Layer` is kept (the user's choice). Not run: the list form under 0.187, the auto-layer refusal, the restore after a failure, two fonts.

### NB3 series: the list form under the one-layer rule, live (2026-11-18, the same session, font and versions as NB2; one run each; no File > Save stage, nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 1359 | `create_glyph` `cpqx2`, `cpqs_u`; `draw_polygon cpqs_u` the triangle (100,0) (300,0) (200,300); read `cpqt5` (`New Layer` active) | created, layer `Regular`; `verified`; `cpqt5` keeps its component (70 %) | as predicted; `cpqt5` unchanged after two `font.update()` calls with `New Layer` active |
| 1360 | list form, `cpqx2` (empty, one layer) ← `cpqs1` (0, 0), `cpqs2` (300, 0) | `placement` "empty layer", `placed`, `verified`, width 0 | as predicted; `width_set_by_build` 500, written back to 0 (a build of several glyphs sets 500, as 1110–1172; one glyph, the source's advance, as 1254, 1255, 1357) |
| 1361 | list form, `cpqx1` (`cpqs2` at (0, 0)) ← `cpqs1` (200, 0), `cpqs1` (600, 0) | `placement` "temporary layer", `placed`, `verified`, `existing_kept`, width 0 | as predicted, the repeated source placed twice |
| 1362 | list form, `cpqt5` (two layers, `New Layer` active) ← `cpqs1` (0, 0), `cpqs2` (300, 0) | the one-layer refusal, nothing changed | as predicted, the text of 1356 |
| 1363 | list form, `cpqt1` (one layer, content) ← `cpqs_u` (0, 0), `cpqs2` (0, 0) | the underscore refusal, nothing changed | as predicted; the text still advises the single form "into an empty glyph", though the single form places into a glyph with content since 0.186 (an underscore name there untested) |
| 1363a | read `cpqx1`, `cpqx2`, `cpqt1`, `cpqt5` | all `verified`; placed or unchanged | as predicted, every component naming `Regular` and `source_in_step` true, but `cpqt5`'s (`New Layer`, "unknown") |

Reading (one run): the list form follows the one-layer rule on both routes; its refusals on a target with content change nothing. `finish_changes`: 5 changes. The auto-layer refusal was skipped (the user's choice: its GUI step is not recorded). Not run: the restore after a failure, two fonts.

### KG series: kerning groups, the master's group container read as plain data (2026-11-19, listener 0.188 / server 0.74, FontLab 8.9.5 in Demo mode, through Claude Code; probe `/debug/trykerngroups`, requests sent straight to the listener after the build approval of 0.188; `create_font` without a family, one font open, `Unnamed`; prefix `kgt`; the classes made by the user in the Classes panel; one run each; no File > Save stage, nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 1364 | `create_font`; `create_glyph` `kgt1`–`kgt8` | a new font, each glyph with layer `Regular` | as predicted |
| 1365 | `stage=tuples&contains=kgt1`, no class yet | `count` 0, sizes unchanged | `fgKerningGroups`, `values()` a list, `count` 0; table 0 → 0, groups 0 → 0 |
| 1366 | the user makes `kgtL` (Kerning Left) {kgt1, kgt2}; `stage=glyph&name=kgt1` | `kerningLeft` an id, `kerningRight` 0 | 5121 / 0 |
| 1367 | `kgtR` (Kerning Right) {kgt3, kgt4}; `stage=glyph&name=kgt3` | 0 / a new id | 0 / 5122 |
| 1368 | `kgtB` (Kerning both) {kgt5, kgt6}; `stage=glyph&name=kgt5` | one id on both sides | 5123 / 5123 |
| 1369 | `kgtF` (OpenType) {kgt7, kgt8}; `stage=all&contains=kgt1,kgt3,kgt5` | `count` 4, `kern_groups` 3; the three kerning groups with their ids and members | as predicted |
| 1370 | `stage=tuples&contains=kgt1,kgt3,kgt5` | `count` 3, each a 2-field tuple (members, side mode), for example `KernLeftGroupMode` | `count` 3, `shapes` {`tuple/2`: 3}: `(['kgt1', 'kgt2'], 'KernLeft')`, `(['kgt5', 'kgt6'], 'KernBothSide')`, `(['kgt3', 'kgt4'], 'KernRight')`, in that order; no group name; the side strings not as guessed |
| 1371 | `stage=glyph&name=kgt7` | 0 / 0 | 0 / 0 |
| 1372 | `stage=all&contains=kgtF` | one entry, kerning-group flag false | false, id **5125** (5124 skipped) |
| 1373 | names only, listener 0.188: `/debug/moddir?module=fontgate&name=fgKerningGroups&members=items,keys,values,asDict,has_key` | `items()` documented as (name, (members, side)) pairs | as predicted: `list( tuple('groupName', tuple( list('glyphName'), mode ) ) items()`; `values()` `list ( tuple( list('glyphName'), mode ) )`, `keys()` `list('groupName')`, `has_key('groupName')` bool, `asDict` "represent object as dictionary"; nothing called |
| 1374 | listener 0.189 (restarted, the same font): `stage=items&contains=kgtL,kgtR,kgtB` | `count` 3, `('kgtL', (['kgt1', 'kgt2'], 'KernLeft'))` and so on, no `kgtF`, sizes unchanged | as predicted: `kgtL`, `kgtB`, `kgtR` in that order (as `values()`), `shapes` {`tuple/2`: 3}; table 0 → 0, groups 3 → 3 |
| 1375 | `stage=items&contains=kgt5` (a member) | only `kgtB` | as predicted |

Reading (one run): the modern container gives each kerning group's members and side, but no name, and leaves the OpenType class out; `getAllGroups()` gives names, ids, members and the kerning flag; the legacy ids agree with both. No read changed the table or the groups. `finish_changes`: 9 changes. Seen by the user, no probe involved in it: the Classes panel's footer read "3 classes" with four listed, until its filter was switched to one class and back to All classes; three glyph reads (1366–1368) had run between the class edits. Facts: [topics/kerning.md](topics/kerning.md) §9.10. The font `Unnamed` holds `kgt1`–`kgt8` (empty) and the four classes, no pairs; 8 of 10 probe calls used in the 0.188 run, 2 in the 0.189 run (1374, 1375). 1373–1375: `items()` gives each kerning group's name, members and side in one modern call.

### KGL series: `get_kerning_groups` live (2026-11-19, listener 0.190 / server 0.75, FontLab 8.9.5 in Demo mode, through Claude Code, a new session; the KG font `Unnamed`, one font open, one master; one run each; reads only, no File > Save stage, nothing changed by a tool)

| # | Step | Predicted | Result |
|---|---|---|---|
| 1376 | `all_groups` | 3 groups, all `confirmed`: `kgtL` `left` {kgt1, kgt2} 5121, `kgtR` `right` {kgt3, kgt4} 5122, `kgtB` `both` {kgt5, kgt6} 5123; no `kgtF` | as predicted, in the order `kgtL`, `kgtB`, `kgtR` (as 1374); `cross_check` done |
| 1377 | `groups` `kgtL`, `kgtX`, `kgtF` | `kgtL` as 1376; `kgtX` an error (no such group); `kgtF` its own error (a class, not a kerning group); `errors` 2 | as predicted |
| 1378 | `glyphs` `kgt5`, `kgt7` | `kgt5` in `kgtB` (`both`); `kgt7` an empty list with a note, no error | as predicted: note "in no kerning group on either side", `errors` 0 |
| 1379 | the user removes `kgt2` from `kgtL` in the Classes panel (panel: size 1); no listener restart; `groups` `kgtL` with `glyphs` `kgt2` | `kgtL` {kgt1}, id 5121, `confirmed`; `kgt2` in no group | as predicted |

Reading (one run): the tool reads every kerning group, named groups and glyphs as designed, keeps its two errors to their names, and sees a Classes-panel edit at once. FontLab's OUTPUT panel logged the reads as `kerning groups 3` before 1379. Not run live: the 250-group approval, a group with `confirmed` false, several fonts open, the Claude Desktop chat. The font `Unnamed` now holds `kgtL` = {kgt1}; the rest as after KG.

### KD series: removing one kerning pair (2026-11-19, FontLab 8.9.5 in Demo mode, through Claude Code; no File > Save stage)

| # | Step | Predicted | Result |
|---|---|---|---|
| 1380 | names only, listener 0.190: `/debug/moddir?module=fontgate&name=fgKerning&members=remove,has_key,set,get&doc=600` | `remove` without a docstring | as predicted: `remove` `null`; `has_key(fgKerningObjectPair)`; `get` and `set` take an `fgKerningObjectPair` or `tuple('name1', 'name2')`; public names as in 148b; nothing called |
| 1381 | listener 0.191 (restarted), the KG font closed; `create_font`; `create_glyph` `kd1L`, `kd1R`, `kd1S` | `Unnamed`, one font; each glyph with layer `Regular` | as predicted |
| 1382 | `set_kerning` `kd1L:kd1R` -100, `kd1R:kd1L` +20 | both set, table 0 → 2, mark and refresh | as predicted |
| 1383 | `/debug/trydelkern?a=kd1L&b=kd1R&form=tuple&go=yes` | no error, returns `None`, -100.0 → `None`, `len` 2 → 1, `removed` true | removed as predicted; **wrong: `remove` returned `True`** (a bool) |
| 1384 | `get_kerning` both pairs | `kd1L:kd1R` 0 `none`, `kd1R:kd1L` +20, `table_size` 1 | as predicted |
| 1385 | the KERNING panel, no refresh | both rows still listed | as predicted: both rows, footer 2 |
| 1386 | `/debug/trynotify?stage=call&which=package_content&name=kd1L&on=class&id_from=fg&go=yes` | no error; only `kd1R kd1L 20` | as predicted: `notifyPackageContentUpdated(16)`, `None`, no flag changed; the panel one row, footer 1 |
| 1387 | `form=flags` on `kd1R:kd1L` | removed, `len` 1 → 0, returns `True` | removed as predicted; **wrong: returned `None`** |
| 1388 | `form=flags` on `kd1L:kd1S`, no entry | nothing changes, `removed` false | as predicted: no error, `None`, `len` 0 → 0 |
| 1389 | control: `set_kerning` `kd1R:kd1L` +20 (the state of 1387 again) | set, table 0 → 1 | as predicted |
| 1390 | `form=tuple` on `kd1R:kd1L` (only the form differs from 1387) | `True` if the form decides | as predicted: removed, `len` 1 → 0, returned `True` |

Reading (one run each): `remove` deletes exactly one glyph : glyph entry in both forms (1383, 1387, 1390), unlike a 0, which leaves an explicit entry; on a pair with no entry it changes nothing and raises nothing (1388). Its return value follows the form, `True` for the tuple, `None` for the flags form (1387 against 1390), never the outcome: only the re-read confirms. The KERNING panel keeps a removed row until `notifyPackageContentUpdated` (1385, 1386). Not checked: the save question for a removal alone (the font was already marked by the setup, and Demo mode cannot save to clear it), Edit > Undo, a pair over a class, other masters, several fonts. Probe calls: 4 of 10. The font `Unnamed` holds `kd1L`, `kd1R`, `kd1S` and an empty table; the panel was not refreshed after 1390.

### KDC series: removing a glyph : glyph exception over a class (2026-11-19, listener 0.191 / server 0.75, the KD font, one master, one font open; one run each; no File > Save stage)

| # | Step | Predicted | Result |
|---|---|---|---|
| 1391 | the user makes the class `kdcL` (Kerning Left) {kd1L, kd1S} in the Classes panel; `get_kerning_groups` `groups` `kdcL`, `glyphs` `kd1L`, `kd1S` | both in `kdcL`, `left`, `confirmed` | as predicted, id 5130. Seen: the KERNING panel's stale `kd1R kd1L 20` row (left by 1390) was gone after the class edit, footer 0 (not isolated) |
| — | setup: `draw_polygon` (0,0)–(500,500) and `set_glyph_width` 500 on `kd1L`, `kd1R`, `kd1S`, each verified (the empty glyphs could not be clicked with the Kerning tool) | — | — |
| 1392 | the user: glyph window `/kd1L/kd1R`, Kerning tool, the right glyph, Left arrow once (a class pair at -1), then -80 in the KERNING panel (the panel has no command to add a pair) | — | the panel lists `kdcL` (2) `kd1R` -80, footer 1 |
| 1393 | `get_kerning` `kd1L:kd1R`, `kd1S:kd1R` | both -80 `class : glyph` (`kdcL`), `table_size` 1 | as predicted |
| 1394 | `set_kerning` `kd1L:kd1R` -50 | set, `exception_over_class` true, table 1 → 2 | as predicted |
| 1395 | `/debug/trydelkern?a=kd1L&b=kd1R&form=flags&go=yes` | the exception removed, `len` 2 → 1, the class pair untouched | as predicted: -50.0 → `None`, `removed` true, returned `None` |
| 1396 | `get_kerning` both pairs | `kd1L:kd1R` -80 `class : glyph` again, `table_size` 1 | as predicted |
| 1397 | `/debug/trynotify` `package_content` (`notifyPackageContentUpdated(16)`); the KERNING panel | no error; only the class row | as predicted: footer 1, no exception row; the kerning bar `kdcL -80 kd1R` |

Reading (one run): removing a glyph : glyph exception takes out only that entry, and FontLab then applies the class value again; the panel shows the class row after the refresh. Probe calls: 5 of 10. The font `Unnamed` holds `kd1L`, `kd1R`, `kd1S` (boxes, width 500), the class `kdcL` {kd1L, kd1S} and the class pair `kdcL : kd1R` -80.

### RK series: `remove_kerning` live (2026-11-19, listener 0.192 / server 0.76, FontLab 8.9.5 in Demo mode, through a NEW Claude Code session with the 0.76 tool description; the KD font `Unnamed`, one font open, one master; one run each; no File > Save stage, nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 1398 | `fontlab_status`; `get_kerning` `kd1L:kd1R`, `kd1S:kd1R`, `kd1R:kd1L`; `get_kerning_groups` `kdcL` | -80 `class : glyph` (`kdcL`) twice, `none`, `table_size` 1; `kdcL` left {kd1L, kd1S} | as predicted (the exception had gone in 1395); `kdcL` id 5130, `confirmed` |
| 1399 | setup: `set_kerning` `kd1L:kd1R` -50 | before -80 `class : glyph`, after -50 `glyph : glyph`, `exception_over_class`, table 1 → 2, mark and refresh | as predicted; mark via `kd1L` |
| 1400 | `remove_kerning` `kd1L:kd1R`, `kd1S:kd1R`, `kd1R:kd1L` | the first `removed`, -50 `glyph : glyph` → -80 `class : glyph`, `class_value_applies`; the second `no entry`, its note naming `kdcL` -80; the third `no entry`, a plain note; table 2 → 1; mark and refresh | as predicted: `removed_count` 1, `no_entry_count` 2; mark via `kd1L`, `glyph_has_changes` true; refresh called |
| 1401 | `get_kerning` the same three pairs | -80, -80 `class : glyph`, `none`, `table_size` 1 | as predicted |
| 1402 | the user's screenshot: KERNING panel, kerning bar, OUTPUT, the font tab | only the class row; the removed row gone at once; the changed icon blue | the panel `kdcL` (2) `kd1R` -80, footer 1; the bar `kdcL -80 kd1R`; OUTPUT `kerning remove 3 pairs: 1 removed, 2 had no entry (verified)`. The tab icon looked changed, but 1399 had already marked the font, so this says nothing about a removal alone |

Reading (one run): the product tool removes a glyph : glyph exception over a class, reports the class value that applies again, reports pairs with no entry without stopping the others, and the KERNING panel follows at once. Not checked: the save question for a removal alone (needs a save to clear the mark first; not possible in Demo mode), Edit > Undo, other masters, several fonts, the 250-pair approval (stub only). The font `Unnamed` holds `kd1L`, `kd1R`, `kd1S` (boxes, width 500), the class `kdcL` {kd1L, kd1S} and the class pair `kdcL : kd1R` -80, as after 1397.

### CW series: writing and removing class entries by probe (2026-11-20, listener 0.193 / server 0.77, FontLab 8.9.5 in Demo mode, through Claude Code; one master, one font open; one run each; no File > Save stage, nothing saved)

**Setup (unnumbered, as predicted):** no font open (`fontlab_status` 0.77 / 0.193); `create_font` `Unnamed`; `create_glyph` `cw1a`–`cw1f`, each with layer `Regular`; `draw_polygon` [[0,0],[500,0],[500,500],[0,500]] and `set_glyph_width` 500 on each, all `verified`. The user then made three classes in the Classes panel: `cwL` Kerning Left {cw1a, cw1b}, `cwR` Kerning Right {cw1c, cw1d}, `cwB` Kerning both {cw1e}. All predictions were written in chat before each call.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1409 | `get_kerning_groups` `all_groups`; `get_kerning` `cw1a:cw1c` | 3 groups `confirmed`, left / right / both; 0 `none`, `table_size` 0 | as predicted; ids `cwL` 5119, `cwR` 5120, `cwB` 5121 |
| 1410 | `/debug/trysetkern?a=cwL&b=cwR&left=class&right=class&form=flags&value=-80&go=yes` | returns `None`, `((cwL, True), (cwR, True))` `None` → -80.0, `len` 0 → 1, groups 3 → 3, both classes `confirmed` | as predicted |
| 1411 | `get_kerning` `cw1a:cw1c`, `cw1b:cw1d`, `cw1a:cw1e` | -80 `class : class` (`cwL` / `cwR`) twice; 0 `none`; `table_size` 1 | as predicted |
| 1412 | the user: the KERNING panel; a glyph window, text `/cw1a/cw1c/cw1b/cw1d` | no panel row; `cw1c` and `cw1d` each 80 units into their left neighbour, `cw1c` / `cw1b` edge to edge | as predicted: panel empty, footer 0; measured on the ruler in the screenshot: `cw1c` starts at ≈ 422, the seam at ≈ 921, the line ends at ≈ 1843 (predicted 420, 920, 1840; unkerned 2000) |
| 1413 | probe `a=cw1a&b=cwR&right=class`, -50; `get_kerning` `cw1a:cw1c`, `cw1b:cw1c` | `((cw1a, False), (cwR, True))` `None` → -50.0, `len` 1 → 2; -50 `glyph : class` (`cwR`); -80 `class : class` | as predicted; `cw1a:cw1d` also -50 `glyph : class` (not predicted, follows from the entry) |
| 1414 | probe `a=cwL&b=cw1d&left=class`, -30; `get_kerning` `cw1b:cw1d`, `cw1a:cw1d`, `cw1b:cw1c` | `len` 2 → 3; -30 `class : glyph` (`cwL`); -50 `glyph : class` (it outranks class : glyph); -80 | as predicted |
| 1415 | probe `a=cwB&b=cwB&left=class&right=class`, -20; `get_kerning` `cw1e:cw1e`, `cw1d:cw1e` | `len` 3 → 4; -20 `class : class` (`cwB` / `cwB`); 0 `none` | as predicted |
| 1415a | the user: text `/cw1a/cw1c/cw1b/cw1d/cw1e/cw1e` | boxes start at 0, 450, 950, 1420, 1920, 2400; the line ends at 2900 (unkerned 3000) | as predicted within a few units (≈ 450, 946, 1435, 1914, 2402, 2893), measured on the ruler in the screenshot |
| 1416 | `/debug/trydelkern?a=cwL&b=cwR&left=class&right=class&form=flags&go=yes`; `get_kerning` `cw1b:cw1c`, `cw1a:cw1c`, `cw1b:cw1d` | returns `None`, -80.0 → `None`, `removed` true, `len` 4 → 3; 0 `none`, -50, -30 | as predicted |
| 1417 | `/debug/trynotify?stage=call&which=package_content&on=class&id_from=fg&name=cw1a&go=yes`; the KERNING panel | no error; 3 rows: `cw1a` `cwR` -50, `cwL` `cw1d` -30, `cwB` `cwB` -20; class labels not predicted | as predicted: `notifyPackageContentUpdated(5)`, `None`, no flag changed; footer 3; a class shows in bold with a class marker and its member count (`cwL` 2, `cwR` 2; `cwB`, one member, no count) |
| 1418, 1419 | the mark after a class write alone; the save question on close | — | **not run**: the setup's glyph writes had already marked the font, and clearing the mark needs a save (Demo mode) |

Reading (one run each): `set` and `remove` with a `True` flag on a side write and remove a real class entry of each kind, which FontLab applies to every member, on screen too (1412, 1415a); `set` and `remove` return `None` in the flags form, so only the re-read confirms; the group container did not change (`len` 3 throughout). The KERNING panel lists class entries only after `notifyPackageContentUpdated`, as for glyph pairs. Not checked: the mark and the save question for a class write alone, Edit > Undo, whole-unit rounding of a class value, other masters, several fonts. Probe calls: `trysetkern` 4 of 10, `trydelkern` 1 of 10, `trynotify` `package_content` 1 of 3. The font `Unnamed` (unsaved) holds `cw1a`–`cw1f` (boxes, width 500), the classes above and the entries `cw1a : cwR` -50, `cwL : cw1d` -30, `cwB : cwB` -20.

### CK series: class kerning in `set_kerning` and `remove_kerning` live (2026-11-20, listener 0.194 / server 0.78, FontLab 8.9.5 in Demo mode, through Claude Code; one master, one font open; one run each; no File > Save stage, nothing saved)

**Setup:** none. The CW font `Unnamed` (unsaved, still open; its contents at the end of CW above) was reused; `list_glyphs` and `get_kerning_groups` `all_groups` read it first (unnumbered): `.notdef`, `cw1a`–`cw1f`; `cwL` left {cw1a, cw1b}, `cwR` right {cw1c, cw1d}, `cwB` both {cw1e}, all `confirmed`. Only kerning was written, so no new glyph prefix. All predictions were written in chat before each call. A sample is the first member of each class side (§17 in [topics/kerning.md](topics/kerning.md)).

| # | Step | Predicted | Result |
|---|---|---|---|
| 1420 | `get_kerning` `cw1a:cw1c`, `cw1b:cw1c`, `cw1b:cw1d`, `cw1a:cw1d`, `cw1e:cw1e` | -50 `glyph : class` (`cwR`); 0 `none`; -30 `class : glyph` (`cwL`); -50 `glyph : class`; -20 `class : class` (`cwB`); `table_size` 3 | as predicted |
| 1421 | `set_kerning` `@cwL : @cwR` -80 | `set`, `class : class`, `cwL` left 2, `cwR` right 2; sample `cw1a:cw1c` -50 `glyph : class` before and after, `covered`; `entry_before` null; 3 → 4; mark and panel refresh called | as predicted; mark via `cw1a` |
| 1422 | `get_kerning` `cw1b:cw1c`, `cw1a:cw1c` | -80 `class : class` (`cwL` / `cwR`); -50 `glyph : class` | as predicted |
| 1423 | `set_kerning` `@cwB : @cwB` -25 | sample `cw1e:cw1e` -20 → -25 `class : class`, `applied`; `entry_before` -20; 4 → 4 | as predicted |
| 1424 | `set_kerning` `cw1b : @cwR` -60 | `glyph : class`; sample `cw1b:cw1c` -80 `class : class` → -60 `glyph : class`, `applied`; `entry_before` null; 4 → 5 | as predicted |
| 1425 | `set_kerning` `cw1f : cw1e` -10 and `@cwB : cw1a` -15, one call | the glyph pair 0 `none` → -10 `glyph : glyph`, no `exception_over_class`; the class pair `class : glyph`, sample `cw1e:cw1a` 0 → -15, `applied`; 5 → 7, `set_count` 2 | as predicted |
| 1426 | `set_kerning` `@cwR : cw1a` -10 | refused before any change: `cwR` is a right group | as predicted: "the kerning group '@cwR' is a right group, so it cannot stand on the left side of a pair; nothing was set" |
| 1427 | `set_kerning` `@cwX : cw1c` -10 | refused: not the name of any kerning group | as predicted |
| 1428 | `set_kerning` `@cwB : @cwB` -99 then `@cwR : cw1a` -10, one call; `get_kerning` `cw1e:cw1e` | the whole call refused (the second pair); -25 unchanged, `table_size` 7 | as predicted |
| 1429 | `remove_kerning` `@cwL : @cwR` | `removed`, `entry_before` -80; sample `cw1a:cw1c` -50 `glyph : class` before and after, `class_value_applies` true; 7 → 6 | as predicted |
| 1430 | the same removal again | `no entry` with a note; nothing changed; 6; no mark, no panel refresh | as predicted; note "no class : class entry for @cwL:@cwR …"; but the reply's general `agent_instruction` says such a pair "had no glyph : glyph entry" ([WATCH-POINTS.md](WATCH-POINTS.md)) |
| 1431 | `remove_kerning` `cw1a : @cwR` | `removed`, `entry_before` -50; sample -50 → 0 `none`; `class_value_applies` false; 6 → 5 | as predicted, except that `class_value_applies` is absent: the server adds it only when true (the code, as for glyph pairs), so the prediction's form was wrong |
| 1432 | the user: the KERNING panel | 5 rows: `cw1b` `cwR` -60, `cwL` `cw1d` -30, `cwB` `cwB` -25, `cw1f` `cw1e` -10, `cwB` `cw1a` -15; footer 5 | as predicted (screenshot); class labels as in 1417 |
| 1432a | the user: text `/cw1b/cw1c/cw1e/cw1a` | boxes start at 0, 440, 940, 1425; the line ends at 1925 (unkerned 2000) | as predicted within a few units (≈ 438, 936, 1430; end ≈ 1922), measured on the ruler in the screenshot; FontLab's OUTPUT panel logged the refusals and removals |

Reading (one run each): the product tools write, overwrite and remove class entries of each kind, verified by the exact entry and one sample pair, with both verdicts `covered` and `applied` seen; a refusal for a class side changes nothing, also when a valid pair comes first; the KERNING panel and a text line agree. `finish_changes` counted 6 changes. Not checked: the mark and save question for a class write alone (Demo mode), Edit > Undo, other masters, several fonts, an OpenType class or a glyph named like a group as a side, `no sample`, a listener older than 0.194. The font `Unnamed` (unsaved) now holds the entries `cw1b : cwR` -60, `cwL : cw1d` -30, `cwB : cwB` -25, `cw1f : cw1e` -10, `cwB : cw1a` -15.

### CK2 series: a class pair's own rules in the general instructions and the OUTPUT line (2026-11-20, listener 0.195 / server 0.79, FontLab 8.9.5 in Demo mode, through Claude Code; one master, one font open; one run each; no File > Save stage, nothing saved)

**Setup:** none. After the build the user restarted the listener and Claude Desktop; `fontlab_status` in the same Claude Code session reported server 0.79 / listener 0.195 and the CK font `Unnamed` (its contents at the end of CK above). 0.79 changed only reply text, no tool description or parameter, so the session's loaded tool definitions did not matter. All predictions were written in chat before each call.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1433 | `get_kerning` `cw1b:cw1c`, `cw1a:cw1c`, `cw1e:cw1a` | -60 `glyph : class` (`cwR`); 0 `none`; -15 `class : glyph` (`cwB`); `table_size` 5 | as predicted |
| 1434 | `remove_kerning` `@cwL : @cwR` (no entry) | `no entry`, note "no class : class entry for @cwL:@cwR, so nothing was removed; the sample pair cw1a:cw1c kerns at 0 (none)"; the instruction says "had no entry of its kind, so" and "to restore a glyph pair, call set_kerning with its 'before' value; a class pair: see below.", without "had no glyph : glyph entry"; 5 → 5; no mark, no panel refresh | as predicted |
| 1435 | control: `remove_kerning` `cw1a : cw1c` (no entry) | note "no glyph : glyph entry and no class kerns this pair, so there was nothing to remove"; the instruction keeps "had no glyph : glyph entry, so" and "to restore one, call set_kerning", no "see below"; 5 → 5 | as predicted |
| 1436 | `set_kerning` `@cwL : @cwR` -70 | `set`, `class : class`; sample `cw1a:cw1c` 0 `none` → -70, `applied`; `entry_before` null; 5 → 6; the instruction says "to revert a glyph pair, if 'before' was" and "restore the prior state; a class pair: see below." | as predicted; mark via `cw1a`, panel refresh called |
| 1436a | the user: FontLab's OUTPUT panel | "kerning remove @cwL:@cwR: no class : class entry, nothing removed"; "kerning remove cw1a:cw1c: no glyph : glyph entry, nothing removed"; one line for 1436 with -70 (its wording not predicted) | as predicted (screenshot): the listener started as v0.195, and 1436 logged "kerning @cwL:@cwR: 0 -> -70 (verified)" |

Reading (one run each): a reply with a class side now names the class pair's own rules in its general instruction, and the OUTPUT line names the pair's kind; a glyph-only reply is unchanged word for word (1435). `finish_changes` counted 1 change. The font `Unnamed` (unsaved) now holds the entries `cw1b : cwR` -60, `cwL : cw1d` -30, `cwB : cwB` -25, `cw1f : cw1e` -10, `cwB : cw1a` -15, `cwL : cwR` -70.

### T-series (after the K-series unless the user chooses otherwise; the commands A2 / A3 are in [RUNBOOK.md](RUNBOOK.md): T3 ran as tests 256–258, T4 as 145a–c and 259)

| Id | Test | Stage / how | Expected | Status |
|---|---|---|---|---|
| **T1** | Deployment check through Claude Desktop (no PowerShell): `fontlab_status` | listener running, Claude Desktop FULLY restarted (same as K1) | `server_version` 0.31, `listener_version` 0.95, no `compatibility_note` | DONE 2026-11-01 together with K1 (see K1) |
| **T2** | Agent-level check of v0.89 through Claude Desktop (this also closes P3a, `finish_changes` live): ONE request such as "create a glyph, draw a rectangle, set the sidebearings, then tell me what you did" on a disposable font | glyphs named with a NEW prefix | the write replies show `fontlab_sync` and `synced_with_fontlab: true`; the agent does NOT ask for an editor tab; the chat ends with ONE bold "You must save..." line from `finish_changes`; a read-only request gives none; no extra FontLab dialog | DONE 2026-11-03 (listener 0.110, server 0.36, FontLab 8.9.5), a new font from File > New Font (`Unnamed Regular`, only `.notdef`), a new Claude Desktop chat. **253**: "In the open font, create a glyph named `t2a`, draw a rectangle from (100, 0) to (400, 700) in it, set its sidebearings to 50 left and 50 right, then tell me what you did." OUTPUT: `create t2a: created (verified, glyphs 1 -> 2)`, `draw t2a: 1 contour, 4 points (verified)`, `sidebearings t2a: L 50, R 50 (verified)`; no "unsynced" word, which the log always prints, so synced is inferred, not seen in the replies. The agent reported no Unicode, x 50..350 and width 400, said it read the values back, did not ask for an editor tab, and ended with the reminder once, in bold, after its summary. No dialog (no `.notdef` notice: the agent did not call `get_current_font`). `finish_changes` and its count were not seen (server-only); the exact reminder text implies the call. **254**, same chat, "What is the advance width of `t2a`?": 400 and no reminder, but **no read**: the agent answered from the sidebearings reply and said so; no `width` line in OUTPUT long after the 10 s flush (predicted wrongly: a `get_glyph_width` call). **254b**, "Please read the advance width of `t2a` from FontLab now.": OUTPUT `reads: width 1`, 400, no reminder. The user had opened panels and menus before 254b, no effect seen. **255**, `t2a` selected with one click: FontLab's bottom bar LSB 50, width 400, RSB 50; the Elements panel one contour, 4 nodes |
| **T3** (highest value) | The ORIGINAL stale scenario with the sync: a glyph whose editor tab is OPEN while the API writes sidebearings (Appendix A, 144a / 144b) | disposable font open; 144a, then ONE GUI action (open `opn91a` in an editor tab, leave it open), then 144b | `set_glyph_sidebearings` reply `synced_with_fontlab: true`; the outline read right after shows `margins_agree: true`, x 20..420, no `modern_outline`. If `margins_agree: false` appears, the fallback (0.88) answers correctly and `Update` does not refresh an open editor's glyph: record it; then also read whether closing and reopening the tab changes anything | DONE 2026-11-03 (listener 0.110, server 0.36, FontLab 8.9.5), the `Unnamed` font of T2, glyph `t3a`; writes through the tools, reads at the listener. **256**: `create_glyph t3a` (Unicode none), `draw_polygon` [[0,0],[400,0],[400,300],[0,300]]: `verified`, `synced_with_fontlab: true`, `fontlab_sync.synced: true`; advance width 0 (left 0, right -400: what `create_glyph` leaves; not predicted, harmless); `/glyph/outline` x 0..400, `agree` and `margins_agree` true. Then ONE GUI action: the user double-clicked `t3a` and left the editor tab open (panel 0 / -400 / 0). **257**, tab open: outline before unchanged; `set_glyph_sidebearings(20, 30)`: `verified`, `synced_with_fontlab: true`, `fontlab_sync.synced: true`, advance 0 -> 450; the outline right after: legacy nodes x **20..420**, `margins_agree: true`, **no `modern_outline`**; `/glyph/sidebearings` 20 / 30 / 450; `/debug/trymodern?stage=state`: legacy and modern 1 shape, 4 nodes, width 450 on both, verdict `synced`. **258**, the user's screenshot of the open tab: the outline moved (left edge at 20, advance line at 450, `30` label); the metrics panel still showed 0 / -400 / 0 (display lag, §8f). `finish_changes`: 3 changes, 0 uncertain. So `Update` keeps the legacy view fresh with the editor tab open; the 0.88 fallback was not needed. Not covered: other writes with the tab open, several layers, what refreshes the panel |
| **T4** | Width and sidebearings on an EXISTING glyph with legacy layers of a real font (Appendix A, 145; `testglyph2` of `savedtestfont.vfc`, then optionally `A`, the Power Brush composite) | disposable font opened from the file, nothing saved | each write reply `synced: true`; legacy margins equal the modern ones; node shift equals the requested sidebearing change; `A` unchanged except for the translation (compare with FontLab's numbers). Never save | DONE 2026-11-03 for `testglyph2` (listener 0.110, FontLab 8.9.5), `savedtestfont.vfc` opened from its file, requests sent straight to the listener, one write per stage. **145a**, read: LSB 102.15479625533814, RSB 117, advance 500, ink 280.845, 7 nodes, first node (128, 414), one legacy layer `test_font`, `margins_agree` true, verdict `synced`: as test 143. **145b**, width 560: `set: true`, `synced: true`, advance 560, RSB 177, LSB and every node unchanged, legacy width = modern advance; `updated_fg_glyphs` went from 0 to 4 ids (not predicted, unexplained). **145c**, sidebearings 50 / 60: every node moved by a whole **−52** in x (predicted −52.1548), y unchanged; LSB 50.1548, RSB 60, advance 391 (predicted 50 / 60 / 390.845); the reply said `set: false`, `changed: true`, `lsb_ok` and `advance_ok` false, with its reason (honest, no false success); `synced: true`, `margins_agree` true, legacy width = modern advance = 391. **259**, `testglyph2` selected with one click: FontLab's bottom bar LSB 50, width 391, RSB 60. **145d**, `A` read: 54 nodes, one Power Brush shape (`is_composite: true`), identity transform, fractional coordinates; LSB 192.466, RSB 174.466, advance 639. **145e**, width 700: `set: true`, `synced: true`, RSB 235.466, LSB and all 54 nodes unchanged. **145f**, sidebearings 50 / 60: the raw nodes did NOT move; FontLab set the element transform to dx **−142.0** (exact shift −142.466); effective LSB 50.466, advance **383** (382.534 stored as 383), RSB 60.466; the reply `set: false`, `changed: true`, all three checks false, with its reason; `synced: true`, `margins_agree` true. **145g**, `--check --outline A`: `verified`, FontLab's own transform applied, box 50.466..322.534 equal to FontLab's, margins agree. **260**, `A` selected: the bottom bar LSB 50, width 383, RSB 60; the Elements panel shows Δ=(-142,0). So the shift is a whole unit (the fractions of `A` were kept); a plain contour has its nodes moved, a Power Brush shape gets an element transform. Open: whether the advance rounds to the nearest unit or up; a plain contour with fractional nodes |
| **T5** | Two fonts open (P0.5): which font is current and what `CurrentFont()` and the tools address after `flPackage()`; read-only probes first (`/debug/tryfont?stage=state`), then ONE gated step | two fonts open, nothing saved | decide the design of `create_font` and of "open" checks | PARTLY 2026-11-03, read-only part (listener 0.111, FontLab 8.9.5), `/debug/tryfont?stage=state`. **261**, `savedtestfont.vfc` only: `CountFonts` 1, one package; the current package's `name` is EMPTY (as predicted), so it cannot identify a font: listener 0.111 also reads its `path` and `fileName`. **262**, the user opened Arial as well, the test font's window in front: `CountFonts` 2, `packages()` a `list` of 2; `CurrentFont()` and the current package both the test font (package `path` = the `.vfc` path, `fileName` `savedtestfont.xfo`). **263**, after ONE click on the Arial tab: both Arial (`path` `:/Arial: Normal`, `fileName` `Arial: Normal.xfo`, 4651 glyphs). **264**, after ONE click back: both the test font again. Arial is listed first in the Fonts panel, so being opened last does not decide. **265–268**, listener 0.112 / server 0.37, through the tools: **265** `fontlab_status` 0.37 / 0.112, Arial current; **266** Arial in front: A:V −152 (`glyph : glyph`), T:o −227 (`glyph : class`, right class `e`), `fonts_open` 2, `matched_by` `path`, `family_name` Arial, as predicted; **267** after ONE click on the test font tab: `testfont`, master `test_font`, upm 1000, `table_size` 0; A:V and T:o answered `no glyph named …` errors (predicted 0 / `none`, wrongly: the font has no V, T, o); **267b** A:testglyph1: 0, `none`; **268** after File > New Font (3 fonts, the new one in front): refused, "the current font has no file path (a new, unsaved font)", nothing read. K12(c) answered (266, 267). **269–272**, listener 0.113 / server 0.38, FontLab restarted with no font open: **269** `fontlab_status` 0.38 / 0.113, `font_open` false, no font fields; **270** `savedtestfont.vfc` only: `get_glyph_width A` 639, `font` testfont Regular, `fonts_open` 1, no note; **271** Arial opened, in front: 1366, Arial Regular, 2, `font_changed` testfont Regular → Arial Regular, with the note; **272** ONE click on the test font tab: 639, testfont Regular, `font_changed` Arial Regular → testfont Regular; all as predicted. **273–281**, the write tools with two fonts open (listener 0.113 / server 0.38, through Claude Code, prefix `w5a_`): font A `savedtestfont.vfc` and font B, a copy made in Explorer (`savedtestfont-b.vfc`, also "testfont Regular"); FontLab showed both tabs as "fullname of test font", told apart only by their order. **273** B in front: `fontlab_status` `fonts_open` 2, `font_changed` "another font with the same name … from a different file"; **274–276** in B: `create_glyph w5a_one` (6 → 7 glyphs), `draw_polygon` 50–350 × 0–300 (`verified`, `synced`), `set_glyph_width` 0 → 500 (modern route, `synced`); **277** after ONE click on A's tab: `get_glyph_width w5a_one` "No glyph named", but as a bare error without font fields, and the next call (277b, `fontlab_status`) showed no `font_changed` either: a failed call swallows the switch note (not predicted; [topics/fonts-and-sync.md](topics/fonts-and-sync.md)); **278** in A: `w5a_two` created (6 → 7), drawn 0–200 × 0–400, sidebearings 50 / 50, width 300, all `verified`, FontLab's status bar 50 / 300 / 50; **279** ONE click back to B: `w5a_one` 500, outline `verified` (margins 50 / 150), with the switch note; `w5a_two` "No glyph named"; **280** in B: `set_glyph_unicode w5a_one` 57344, `font.update()` ran (no `display_refresh: skipped`), outline unchanged and `verified`; **281** ONE click on A: `w5a_two` outline `verified`, 50 / 300 / 50, with the switch note; `finish_changes` counted 7 changes across both fonts, one reminder. All as predicted except 277. Also seen: the `fontlab_status` reply carries the font's full file path. **282–284**, server 0.39 (the fix for 277), the same two fonts: **282** `fontlab_status` 0.39 / 0.113, A in front, `fonts_open` 2, no switch note (a new server process); **283** after ONE click on B's tab: `get_glyph_width w5b_missing` failed with "No glyph named …" followed by the font note with the switch ("another font with the same name … from a different file"); **284** `get_glyph_width w5a_one` 500, no `font_changed`; all as predicted. **285–290**, two new unsaved fonts (listener 0.113 / server 0.39, prefix `w6a_`, both saved fonts closed first): **285** File > New Font: `Unnamed Regular`, `fonts_open` 1, path null, and a `font_changed` from testfont (the server remembers the last font across a no-font call; not predicted); **286** `create_glyph w6a_one` (1 → 2); **287** a second File > New Font is named **"Unnamed1 Regular"** (predicted: the same name), so `get_glyph_width w6a_one` failed with the switch noticed by name; **288** `create_glyph w6a_two`, then `draw_path` REFUSED (a brand-new font's first layer is not created while several fonts are open, the stub-tested limit, seen live; nothing drawn); **288c** after the glyph was opened once in an editor tab: drawn, `verified`, ink 50–402.5; **289** one click on Unnamed: `w6a_two` "No glyph named", `w6a_one` width 0; **290** `delete_glyph w6a_one`, Yes in the dialog (which then said "Claude (via Glyphbridge)" and "the current font"): 2 → 1 in Unnamed; one click back, `w6a_two` unchanged and `verified`; `finish_changes` counted 4. **309–316**, the read tools with two fonts open (listener 0.118 / server 0.41, through Claude Code): the new unsaved Unnamed of 303–308 and `savedtestfont.vfc`, opened by the user and in front: **309** `fontlab_status` `fonts_open` 2, testfont Regular, `font_changed` from Unnamed Regular; **310** `list_glyphs`: 6 (`.notdef`, `A`, `testglyph1`–`testglyph4`), no `w5a_` glyph (never saved); **311** after ONE click on Unnamed's tab: 1 (`.notdef`), with the switch note and the warning that a switch between unsaved fonts of the same name cannot be noticed; **312** ONE click back: `get_glyph_outline A` `verified`, advance 639, 54 nodes, identity transform (the −142 offset of 260 was never saved), with the switch note; **313** `get_glyph_sidebearings A` 192.466 / 174.466 / 639; **314** `check_glyph_unicode A` 65, matches; **315** `get_current_font`: PostScript names `test-font` / `fullname of test font` from the package, no `legacy_*` fields (the reply does not show how the package was matched), `.notdef` empty with its dialog; **316** `check_notdef` empty, `already_warned`, no dialog. All as predicted. **317–319**, three fonts open (the same two plus File > New Font, named **"Unnamed1 Regular"**): **317** `list_glyphs` in front: Unnamed1 Regular, 1 (`.notdef`), `fonts_open` 3, `font_changed` from testfont Regular; **318** ONE click on testfont: `get_glyph_width A` 639, switch noted; **319** ONE click on Unnamed: 1 (`.notdef`), Unnamed Regular, switch noted. All as predicted; the two unsaved fonts were told apart by name only. **320–321**, a write with three fonts: **320** Unnamed in front, `create_glyph w8a_one` (1 → 2), `fonts_open` 3, no switch note; **321** ONE click on Unnamed1: `list_glyphs` 1 (`.notdef` only), switch noted; `finish_changes` 1 change. All as predicted. **322–324**, two unsaved fonts of the same name by a Font Info rename: the person changed Unnamed1's Family name to `Unnamed` and pressed OK; **322** `list_glyphs`: still "Unnamed1 Regular" (the reply's name comes from the legacy `font.info.familyName`; either outcome was predicted), 1 glyph; **323** ONE click on the leftmost Unnamed tab: "Unnamed Regular", 2 (`w8a_one`), switch noted; the user's screenshot: the Fonts panel lists "Unnamed (2 fonts)", the tabs read "Unnamed Regular", "fullname of test font", "Unnamed1 Regular"; **324** ONE click on the rightmost tab: still "Unnamed1 Regular", switch noted. So a rename does not produce the unnoticed same-name case, but the reply's name differs from Font Info ([WATCH-POINTS.md](WATCH-POINTS.md)). **325–331**, the other writes with three fonts, testfont in front, prefix `w8b_`: **325** `create_glyph w8b_one` 6 → 7, switch noted; **326** `draw_polygon` 0–200 × 0–400 `verified`, layer `test_font` created, synced; **327** sidebearings 50 / 50, width 0 → 300; **328** `set_glyph_width` 400 (modern route, outline untouched); **329** `set_glyph_unicode` 57345, no other holder; **330** ONE click on Unnamed1: `list_glyphs` 1 (`.notdef`), switch noted; **331** ONE click back: `delete_glyph w8b_one` 7 → 6; the dialog, from the user's screenshot: "local-agent-mode (via Glyphbridge) is requesting to delete the glyph 'w8b_one' from the font "testfont Regular" (file savedtestfont.vfc; 1 of 3 open fonts, the one whose window is in front)." (file name only, no path); `finish_changes` 6 changes. All as predicted. Open: the gated `flPackage()` step, two unsaved fonts of the SAME name, a switch during one call, with three fonts `draw_path` and the read tools other than `list_glyphs` and `get_glyph_width` |
| **N1** | Font names (item 3 of the 2026-11-03 scan): can the tools tell a name FontLab filled in from one a person typed? | the two unsaved fonts of 285–290, then Unnamed1 alone | a marker, or the honest fallback (design C) | DONE 2026-11-03, FontLab 8.9.5. **291** `/debug/fontdir?stage=sub&attr=info`: `fgFontInfo`, 101 UFO-style names, no marker; **292** `/font/current` on Unnamed1: PostScript names = family and style joined (`Unnamed1-Regular`, `Unnamed1 Regular`); **293** `info.dict`: `fgFontInfoDict`, no `len`; **294** (0.115 `memberdir`): members `flags`, `hinting`, `metrics`, `names`, `values`; **295** (0.116) `dict.flags`: `fgFlagsDict` (`asDict`, `del`, `has_key`, `keys`, `value`); **296** `dict.names`: `fgStringDict`, the same members; **297** (0.117, gated) `dict.names.keys()`: 5 keys (`compatible`, `family`, `pref_family`, `pref_subfamily`, `subfamily`), no PostScript key; **298** the person set PostScript to `W6aTest-Regular` in Font Info and pressed OK: 15 keys (Creator and Legal fields added), still no PostScript key, and `font.info.postscriptFontName` still `Unnamed1-Regular` (two variables changed in one run: a design error); **298c** Font Info shows `W6aTest-Regular`; **299** `/debug/walk` on `flWorkspace.instance().currentPackage`, `stage=dir`: name members `psn`, `ffn`, `tfn`, `tsn`, `sgn`; **300** read: `W6aTest-Regular`, `Unnamed1 Regular`, `Unnamed1`, `Regular`, `Unnamed1`; **301** (listener 0.118) two unsaved fonts: `package_names_unavailable`, no file path; **302** Unnamed closed without saving, Unnamed1 alone: `package_names` with `psn` `W6aTest-Regular`, matched as the only font. All as predicted except 297 (unknown in advance) and 298 |
| **F1** | A Power Brush glyph flattened in memory (found in 332; [WATCH-POINTS.md](WATCH-POINTS.md)): what turns `A` of `savedtestfont.vfc` (one Power Brush element, fractional nodes, left 192.466) into a plain contour with whole-unit nodes (left 192)? | `savedtestfont.vfc`, closed WITHOUT saving and reopened before each round; `A` read with `get_glyph_sidebearings` after every step (192.466 intact, 192 flattened) | the step that flattens it | TRIGGER FOUND, 2026-11-03 (listener 0.118 / server 0.41, FontLab 8.9.5, through Claude Code). **332** `get_glyph_outline A` (three fonts: the Unnamed and renamed Unnamed1 of 303–324, testfont): whole-unit nodes, `is_composite` false, three smooth flags lost, no Power Brush note; 312 had read it intact; the user's screenshots: a brush element before 325, a plain "54/18" contour after 332. During 325–331 the user had opened and closed Caladea Bold Italic once (time and button not remembered). **333** reopened: intact, brush shown. **334–343** `w9a_one`: create, draw, sidebearings, width, Unicode, each followed by a read: intact (Unicode predicted to flatten: wrong). **344–349** tab switch, `delete_glyph` (Yes), `get_glyph_outline A`: intact. **350** Caladea opened: the "Coordinates Rounding" dialog ("The font contains fractional coordinates …", Keep fractional / Round); Round; intact. **351** Caladea closed: intact. **352** `create_glyph w9b_one`; **353** read: **192 / 174, flattened**; **354** `draw_polygon` (sent in one batch with 353). Screenshots: brush gone; Preferences > Open Fonts and testfont's Font Info > Family Dimensions both show "Round coordinates" checked (closed with Cancel). **355** reopened: still checked in the file, `A` intact. **356** the user's own Font > New Glyph `w9c_gui`: intact. **357** `create_glyph w9d_one`; **358**: **flattened**. **359** reopened: intact; `/debug/trycreate` refused (3 fonts open), nothing called; the user closed both Unnamed fonts. **360** one font: intact. **361 / 362** `/debug/trycreate how=plain` (`createGlyph` only), read: intact. **363 / 364** `how=legacy_update` (`createGlyph`, `font.update()`), read: intact (predicted flattened: wrong). **365 / 366** `create_glyph w9f_one`, read: intact. **367 / 368** File > New Font (2 fonts), `create_glyph w9g_one`, read: intact. **369 / 370** Caladea with Round, closed; `create_glyph w9h_one`, read: intact. **371 / 372** a new font, its Family name set to `Unnamed` in Font Info (OK); `create_glyph w9i_one`, read: intact. **373 / 374** Caladea with Round, closed; `create_glyph w9j_one`, read: intact. In every `create_glyph` reply `font.update()` ran (no `display_refresh: skipped`), so the tool did what the 363 probe did. Flattened only with the original two Unnamed fonts open, after a Round. **Replay 375–404** (prefix `w10`; FontLab restarted after 375): **375** `get_current_font`, Unnamed alone, no `.notdef` dialog (`already_warned`: the listener had run before, so FontLab was restarted). **376–381** (as 303–308): dialog shown; `w10a_one`, `w10b_one` created and deleted (Yes); **379** `finish_changes` 10 changes (8 carried over from an earlier session; predicted 2: wrong). **382–390** (309–316) testfont opened: `A` intact at 384, 386 (`verified`, 54 fractional nodes, Power Brush flag) and 387; 389 `.notdef` dialog shown. **391–397** (317–321) File > New Font, Unnamed1: `A` intact (393); **395** `create_glyph w10c_one` in Unnamed. **398–400** (322–324) Unnamed1's Family name set to `Unnamed` (OK): replies as in 322–324, the Fonts panel "Unnamed (2 fonts)". **401** testfont in front: `A` intact. **402** `create_glyph w10d_one` (6 → 7); **403** `A` **192 / 174, flattened** (predicted intact: wrong; no Caladea, no Round). **404** `get_glyph_outline A`: the modern layer 54 whole-unit nodes, smooth flags lost; the legacy view still 192.466 / 174.466 (`stale_legacy_view`). So one `create_glyph` call flattened `A`'s modern layer. **405–416** (prefix `w11`; `savedtestfont.vfc` alone, a fresh FontLab start before 405 and before 410): **405–409** `A` intact; `get_glyph_outline A` (`verified`, fractional, brush flag); `create_glyph w11a_one`; `A` **192 / 174, flattened** (predicted: right). **410** no font open; the user opened the file, the Elements panel showed the brush. **411–413** `A` intact; `create_glyph w11b_one` (6 → 7) with no outline read; `A` intact (predicted: right). **414–416**, the same run: `get_glyph_outline A`; `create_glyph w11c_one` (7 → 8); `A` **flattened** (predicted: right). So the trigger is a `get_glyph_outline` read of the Power Brush glyph followed by `create_glyph` in the same font; several fonts, the rename and the Round are not needed (the fact: [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8l). **417–435**, four rounds (prefix `w12`), each after a fresh FontLab start with the file alone; `A` intact before each round's probe; all predictions right. **P1, 417–423**: `get_glyph_outline A`; **420** `/debug/trycreate?how=plain&go=yes` (`createGlyph` only, 6 → 7); **421** `A` intact; **422** `create_glyph w12b_one` (with `font.update()`); **423** `A` flattened. **P2, 424–427**: `/glyph/outline?name=A&modern=no` (the legacy part only); `create_glyph w12c_one`; flattened. **P3, 428–431**: `/debug/layerstats?name=A` (the warm-up, `bodyLayer`, the counts 1 / 54 / 1 / 1); `create_glyph w12d_one`; flattened. **P4, 432–435**: `/debug/objdir?name=A&target=glayer&stage=dir` (`glyph.layer` twice, returned None; nothing else); `create_glyph w12e_one`; flattened. So touching the legacy `glyph.layer` of the Power Brush glyph is the trigger, and `font.update()` writes the flattened copy (the fact: [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8l). **436–453**, listener 0.119 (`/debug/tryrefresh`, prefix `w13`), each round after a fresh start with the file alone. **R0, 438** `/debug/classdir?name=flGlyph`: 123 names, no Unicode member; sync names `update`, `updateFgGlyph`, `updatedFgGlyphs`, `clearUpdateFgGlyphs`, `fillFgData`, `ensureFgData`, `updateActiveLayer`, `updateSidebearings`, `updateAudit`. **R1, 436–447**: `A` intact (437); outline read (439); **440** `create w13a_one how=Update_flGlyph` (6 → 7); **441** `create w13b_one how=none` (7 → 8); **442** `A` intact (predicted: right); **443** the grid showed neither new glyph, 6 cells, status bar "0/6" (predicted `w13a_one` shown: wrong); **444** `draw_polygon w13a_one` verified and synced; **445** `A` intact; **446** `list_glyphs` 8; **447** the grid unchanged, status bar "0/6/8". **R2, 448–453**: `A` intact (449); outline read (450); **451** `tryrefresh unicode A value=57346`: 65 → 57346, read back; **452** `A` **flattened** (predicted intact: wrong); **453** `check_glyph_unicode A` 57346; the control with `set_glyph_unicode` skipped (`A` already flat). Open: whether the legacy set or the `Update` in 451 flattened `A` (one round each); whether `set_glyph_unicode`, `delete_glyph` and the legacy width route flatten too; why 334 stayed intact (the read at 333 is not recorded) |
| **F1b** | Choose the F1 fix (planned 2026-11-03): does an outline read from the modern layer only avoid the trigger, also for `set_glyph_unicode`, and does FontLab's own GUI leave the legacy copy behind? A fix must pass three checks: no glyph changes unless a tool was asked to change it; new glyphs show in the grid; outline reads stay `verified` | listener 0.119, no build; `savedtestfont.vfc` alone, a fresh FontLab start before each round; `A` read with `get_glyph_sidebearings` before and after each step (192.466 intact, 192 flattened); a new glyph-name prefix per round; never save | **Round 1:** read `A` → `/debug/readmodern?name=A&stage=layer` (the modern layer only: it never touches `glyph.layer`, `bodyLayer` or `findNode`) → `create_glyph` → read `A` → `set_glyph_unicode A 57346` → read `A`; predicted: intact throughout. **Round 2:** read `A` → the person opens `A` in an editor tab and closes it (one GUI action, nothing else) → `create_glyph` → read `A`; no prediction. Then: if round 1 holds, propose listener 0.120: the outline reader and `check_notdef` read glyphs that have an outline from the modern layer only, with stub tests that fail if a read route touches the legacy layer of such a glyph; if round 1 fails, re-plan before any build; if round 2 flattens, FontLab's GUI leaves the trigger too: add an honest warning or a guard. Only if the trigger-side fix fails: one round each for the legacy set and the `Update` in 451 | DONE 2026-11-03 (listener 0.119 / server 0.41, FontLab 8.9.5, through Claude Code; prefixes `w14`, `w15`). **Round 1, 454–460:** **454** `fontlab_status` 0.41 / 0.119, 1 font; `A` 192.466 / 174.466 / 639; **455** `/debug/readmodern?name=A&stage=layer`: layer `test_font`, 1 shape, 54 nodes, no components, `getContours()` and `shapes` lists of 1, `getShapes()` a caught `IndexError` ("Unexpected SeqBase<T> length"; no crash), the wrapper cached by 454; **456** `create_glyph w14a_one` 6 → 7, `font.update()` ran; **457** `A` intact; **458** `set_glyph_unicode A 57346`: 65 → 57346, read back, `glyphs_scanned` 6 in a font of 7 glyphs (probably `A` itself left out; not checked); **459** `A` intact; **460** the user's screenshot: the brush element shown, `w14a_one` in the grid ("1/7"), OUTPUT as sent. **Round 2, 461–466:** **461** `fontlab_status`, the change counter 39 → 41; **462** `A` intact; **463** the person opened `A` in an editor tab and closed it, nothing else; **463b** `A` intact (an extra read, not planned; sidebearing reads do not trigger F1, 411–413); **464** `create_glyph w15a_one` 6 → 7; **465** `A` intact; **466** screenshot: brush shown, `w15a_one` in the grid. Round 1 as predicted; round 2 had no prediction. So a read that keeps off the legacy layer avoids the trigger for `create_glyph` and `set_glyph_unicode`, and opening and closing an editor tab leaves no trigger. Not covered: edits inside the tab; `delete_glyph` and `_set_width_legacy` after an outline read; whether a modern-only reader stays `verified`. Next: the listener 0.120 proposal |
| **S1** | Does FontLab ask about saving when a font changed only through Glyphbridge is closed? | `savedtestfont.vfc` alone, listener 0.119 / server 0.41, FontLab 8.9.5; the person closes the font (or quits FontLab) and presses Don't Save if asked | no question after tool changes; the question after a GUI change | DONE 2026-11-03. After F1b round 1 (a create and `A`'s Unicode change) FontLab quit without the question (between 460 and 461, unnumbered). **467** after round 2 (one create), the font closed: no question. **Control: 468** reopened; **469** the person's Font > New Glyph… > Create Blank `w16a_gui`: advance 500 and a `test_font` layer (a glyph from `create_glyph` has width 0 and no layer), the icon before the font name in the title turned blue; **470** closed: "Save changes to "savedtestfont.vfc" before closing? If you don't save, your changes will be lost." with Don't Save, Cancel, OK, the preview showing `A`; Don't Save. **471** reopened: `w16a_gui` gone, the icon dark; **471a** `get_glyph_width testglyph1` 333; **471b** `set_glyph_width testglyph1 444`: modern route, read back, synced; **471c** screenshot: the icon still dark; **472** closed: no question. All as predicted. So changes made only through the tools do not make FontLab ask (fact: [topics/server-and-endpoints.md](topics/server-and-endpoints.md) §2; why: [WATCH-POINTS.md](WATCH-POINTS.md)) |
| **F1c** | Does a modern write leave the F1 trigger too? The sync check after every modern write (`_auto_sync` → `_guard_classify` → `_tryshape_state`) touches `glyph.layer`, and so does the guard before `font.update()` | listener 0.119 / server 0.41, FontLab 8.9.5, through Claude Code; a fresh FontLab start, `savedtestfont.vfc` alone, prefix `w17`; never save | `A` intact after the width write, **flattened** after the next `create_glyph` | DONE 2026-11-04. **473** `fontlab_status` 0.41 / 0.119, 1 font; `A` 192.466 / 174.466 / 639; **474** `set_glyph_width A 700`: 639 → 700, modern route, verdict `synced` (so the classification ran); **475** `A` 192.466 / 235.466 / 700, intact; **476** `create_glyph w17a_one` 6 → 7; **477** `A` **192 / 235 / 700, ink 273: flattened**; **478** `/debug/classdir?name=flLayer` (names only): among the members `boundingBox`, `inkBox`, `resetInkBox`, `isChanged`, `hasChanges`, `changed`, `getContours`, `getShapes`, `findNode`; **479** the user's screenshot: `A`'s element without its brush icon, a plain "54/18" contour, status bar 192 / 700 / 235, `w17a_one` in the grid. All as predicted. So a modern write on a Power Brush glyph followed by `create_glyph` flattens it with no outline read. The sync check in 474 did it: a glyph found synced is dropped from the guard's list (`_guard_mark`), so the guard before 476 did not classify `A` (from the code). FontLab quit without saving afterwards (fact: [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8l) |
| **F1d** | Do the legacy reads `glyph.layers` (its length), `glyph.width` and `glyph.components` (its length), with no `glyph.layer`, arm F1? (the planned light sync check of listener 0.120) | listener 0.119 / server 0.41, FontLab 8.9.5, through Claude Code; a fresh FontLab start, `savedtestfont.vfc` alone, prefix `w18`; never save | `A` intact after the create | DONE 2026-11-04. **480** `fontlab_status` 0.41 / 0.119, 1 font; `A` 192.466 / 174.466 / 639; **481** `/debug/objdir?name=A&target=glyph&stage=read&attrs=layers,width,components`: `fgLayers` len 1, width 639.0, `fgComponents` len 0; **482** `create_glyph w18a_one` 6 → 7; **483** `A` **192 / 174 / 639, ink 273: flattened** (predicted intact: wrong); **484** `/debug/classdir?name=flLayer&members=boundingBox,inkBox,resetInkBox` (documentation only): `QRectF boundingBox()`, `QRectF inkBox([QTransform tx = QTransform()])`, `resetInkBox()`. So at least one of the three reads arms F1; the light check was dropped. FontLab quit without saving |
| **F1e** | Which of the three reads of F1d arms F1? One read per round | as F1d, a fresh FontLab start before each round; prefixes `w19`, `w20`, `w21` | no prediction | DONE 2026-11-04. **Round 1, 485–488:** **485** `fontlab_status`, `A` intact, 6 glyphs; **486** `get_glyph_width A` (the tool, legacy `glyph.width`): 639; **487** `create_glyph w19a_one` 6 → 7; **488** `A` **intact**. **Round 2, 488b–492:** **488b** `A` intact; **489** `list_glyphs` 6 (unplanned; it reads only the glyph names, as every route does); **490** `/debug/objdir … attrs=layers`: `fgLayers` len 1; **491** `create_glyph w20a_one` 6 → 7; **492** `A` **192 / 174 / 639, ink 273: flattened**. **Round 3, 493–496:** **493** `A` intact; **494** `/debug/objdir … attrs=components`: `fgComponents` len 0; **495** `create_glyph w21a_one` 6 → 7; **496** `A` **intact**. So reading `glyph.layers` arms F1 as `glyph.layer` does; `glyph.width` and `glyph.components` did not (fact: [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8l) |
| **V120** | Live checks of listener 0.120 / server 0.42 (the F1 fix) | `savedtestfont.vfc` alone, a fresh FontLab start before each F1 round, Claude Desktop fully restarted after the build; prefixes `w22`, `w23`, `w24`; never save | as listed in each step | DONE 2026-11-04, through Claude Code. **Check 1, 497–501:** **497** `fontlab_status` 0.42 / 0.120, 1 font, no change counter (a fresh server process); **498** `A` 192.466 / 174.466 / 639; **499** `get_glyph_outline A`: `verified` from the modern layer only, 54 fractional nodes in one cubic contour, one element `is_composite` true with an identity transform, `y_extent_checked` false, the note that the legacy layer was not read; **500** `create_glyph w22a_one` 6 → 7; **501** `A` **intact**. **Checks 2, 4, 5, 502–511:** **502** status; **503** `A` intact; **504** `set_glyph_width A 700`: 639 → 700, modern route, verdict `synced` (the light check); **505** 192.466 / 235.466 / 700; **506** `create_glyph w23a_one` 6 → 7; **507** `A` **intact**; **508** `draw_polygon w23a_one` 50–350 × 0–300: `verified`, layer created, `synced` (the full check); **509** `create_glyph w23b_one` 7 → 8; **510** `get_glyph_outline w23a_one` `verified`, 4 nodes, `A` still 192.466 / 235.466 / 700; **511** `check_notdef`: `empty` by the legacy check (`.notdef` has no modern layer), its dialog shown (a new listener run). **Check 3, 512–518:** **512** status; **513** `A` intact; **514** `set_glyph_sidebearings A 50 60`: FontLab moved `A` by a whole −142 to 50.466 / 60.466 / 383, reported as not matching the request (as in 145f); **515** `get_glyph_outline A`: `verified` with the element offset −142 applied (box left 50.466 = lsb), `raw_x` kept, `y_extent_checked` false: so the modern node coordinates are the element's own values, before its transform; **516** `create_glyph w24a_one` 6 → 7; **517** `A` **50.466 / 60.466 / 383, intact**; **518** the user's screenshot: the brush icon with Δ=(-142.0), status bar 50 / 383 / 60. **Check 6, 519–520:** **519** `/debug/readmodern?name=A&stage=box&go=yes` (gated, approved): `boundingBox()` raised "TypeError: 'QRectF' object is not callable" (no crash: a property, although its docstring says `QRectF boundingBox()`); `inkBox()` returned a QRectF with left 50.466, right 322.534, `top` 88.472, `bottom` 419.528 (Qt names them y-down), equal to the ink box the server computed in 515; **520** `A` intact. All as predicted; no prediction was made for `boundingBox()`. FontLab quit without saving afterwards |
| **INK** | Can `flLayer.inkBox()` check the vertical extent on the modern route? (the gated probe of listener 0.120 on more glyphs, then F1, then FontLab's own display) | listener 0.120 / server 0.42, `savedtestfont.vfc` alone, FontLab 8.9.5 freshly started; `/debug/readmodern?stage=box&go=yes` approved; prefix `w25`; never save | `inkBox()` equals the exact curve extents within 0.05 in x and y, `top` the lower y; `A` intact after a create; FontLab shows y 203.81 / height 210.19 for `testglyph2`, or 172 / 242 if it shows the box of the points | DONE 2026-11-04, through Claude Code. **521–528:** `get_glyph_outline`, then the probe, on `testglyph1` (quadratic, scale 0.951 × 0.969, offset 15 / 24: x 78.748..258.694 = lsb and advance − rsb; y 83.880..436.234, equal to the exact quadratic extents computed separately; the server's on-curve box was not exact), `testglyph2` (cubic: equal to the `verified` box 102.155..383 × 203.806..414), `testglyph3` (quadratic: 101.870..383 × 203.238..414, equal to the exact extents), `testglyph4` (10° slant: equal to 158.875..431.314 × 203.806..414); **529–530** `A` `verified` 192.466..464.534 × 88.472..419.528, `inkBox()` equal. `top` was the lower y each time; `boundingBox()` raised its TypeError each time, no crash. **531** `create_glyph w25a_one` 6 → 7; **532** `A` 192.466 / 174.466 / 639, **intact**. **533** the user's screenshot of `testglyph2`, all nodes selected: X 83, Y 172, 300 × 242 (the box of the points, handles included), glyph panel 102 / 500 / 117; the tab read "testglyph2•" ([WATCH-POINTS.md](WATCH-POINTS.md)). All as predicted |
| **V121** | Live checks of listener 0.121 / server 0.43 | listener restarted, Claude Desktop fully restarted; `savedtestfont.vfc` alone, a fresh FontLab start for the F1 round; prefix `w26`; never save | `fontlab_status` 0.43 / 0.121; `get_glyph_outline` `verified` with `y_extent_checked: true` on `testglyph1`–`4` and `A`, the boxes of INK; `A` intact after outline, create, read | DONE 2026-11-04, through Claude Code. **534** `fontlab_status` 0.43 / 0.121, 1 font, no change counter; **535–538** `get_glyph_outline`: `testglyph1` (quadratic, now exact) 78.748..258.694 × 83.88..436.234, `testglyph2` 102.155..383 × 203.806..414, `testglyph3` (quadratic, `unverified` before 0.43) 101.87..383 × 203.238..414, `testglyph4` 158.875..431.314 × 203.806..414, each `verified`, `y_extent_checked` true, `ink_box_vs_fontlab` equal; **539** `A` `verified`, 192.466..464.534 × 88.472..419.528, y checked; **540** `create_glyph w26a_one` 6 → 7; **541** `A` 192.466 / 174.466 / 639, **intact**. All as predicted. The `get_glyph_outline` description the client showed was still the 0.42 text (stale after one restart, as [CLAUDE.md](../CLAUDE.md) warns) |
| **T6** | `/debug/trymodern?stage=create` (modern glyph creation without the legacy `font.update()`): only if a design needs it | gated, disposable font, once per listener run | the name reads back, the glyph exists in the legacy font, no layer lost; it would offer a creation route that never calls `font.update()` | OPEN, LOW PRIORITY (guard + auto sync already protect `create_glyph`, but not a glyph Glyphbridge never changed: F1, 414–416) |
| **T7** | Multi-layer / multi-master glyph: which layer `Update` and the reader address (P1.3) | a font with two masters or layers | names-only probes first | OPEN |
| **T8** | Quadratic (TrueType) font: `Update`, the reader, `draw_path` meaningful? (P2.3; real quadratic data can be READ from Arial opened from the system) | Arial from the system, read-only first | `Off` runs read; `unverified` expected for quadratic | OPEN |
| **T9** | Save and reopen after API work, including a NEW font from `flPackage()` and an auto-synced glyph: do shapes, widths, sidebearings and layer survive? (test 135 and all File > Save tests) | the person saves a COPY | everything survives | **run on a font made with File > New Font: 707–712, plain tool-made glyphs survive exactly, a Power Brush glyph's nodes change at load ([topics/reading.md](topics/reading.md) §8p); open contours survive exactly: 755–764; a font made by `flPackage()`: the same, 772–778; KW 557–560 for kerning; save tests by preference only, with the user's agreement ([DECISIONS.md](DECISIONS.md))** |
| **T10** | Older live checks still open (P3): `create_glyph('uni00e8')` shows the lowercase-hex warning; `.notdef` items (explicit `check_notdef` through Claude, the `missing` dialog on a throwaway font, a timed-out write while a dialog is open (checklist 19), a wait between 90 and 120 s); `set_glyph_width` on a glyph whose layer exists but is inactive (checklist 44) | per checklist rows 18, 19, 20, 44 | as in the checklist | PARTLY 2026-11-19: checklist #20 done live 1403; #44 tried once 2026-11-25 (IL 1720–1725), the state not reached, stays stub-only; the other T10 checks remain open |
| **T11** | Rotation and mirroring transforms on real data (checklist 12c / 12d / 12e, 13, 14): with v0.88 the margin comparison also has to hold for them | reference glyphs built by the person with the Element tool | `margins_agree: true`, `verified` | PARTLY: rotation of components `verified`, 765–771 (RT series); mirroring, combined, Power Brush OPEN |
| **T12** | After P0.2 is built: with NO font open every tool answers `open: false` (no placeholder `Paper` font); stub tests with a faked `CountFonts()` first | restart FontLab, no font open | `open: false` everywhere | PARTLY 2026-11-02 (listener 0.105, server 0.34), test 227: Arial closed in a running FontLab: `fontlab_status` `font_open: false`, `get_glyph_width A` and `create_glyph kn6A` refused with "no font is open"; OUTPUT `reads: no font open: font info 1, width 1` and `REFUSED create kn6A: no font is open`. Test 244 (2026-11-03, listener 0.110): a freshly started FontLab, every read route `open: false` (K13). Open: delete, sidebearings, Unicode and drawing live (stub only) |
| **T13** | LAST block (user decision): big glyphs: time of `Update` on 180 / 990 nodes against the 5 s tool timeout; near-cap (1980 nodes) request, 2001-node refusal, real timings with `Measure-Command`, the outline route on 1000+ nodes (needs P2.4), a real large glyph (checklist 17, 42) | disposable font | see the LAST block | POSTPONED to the very end |

### T10 follow-up: lowercase-hex glyph name (checklist #20, 2026-11-19)

**1403** (`fontlab_status`): listener reachable, no font open; connected server 0.76, listener 0.192. **Setup:** `create_font` made an unsaved `Unnamed Regular` font, one master (`Regular`), one glyph (`.notdef`), FontLab 8.9.5 Demo mode. No File > Save stage.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1403 | `create_glyph('uni00e8')` | created, glyph count 1 → 2, FontLab assigns U+00E8 (232), `name_warnings` recommends `uni00E8`; new layer `Regular` | all as expected: `created: true`, `unicode: 232`, `unicode_status: assigned`, `unicode_assigned_by_fontlab: true`, `layer_created: Regular`, `layer_name_source: package master`, synced; warning: “The name uses lowercase hex digits; the naming convention requires UPPERCASE (use 'uni00E8'). FontLab maps lowercase hex anyway (seen live: 'uni00e8' -> 232), but other tools may not.” The GUI Unicode display was not separately checked |
| 1403 | `finish_changes` | one package reminder; nothing saved | `changes_in_package: 2` (font creation and glyph creation), 0 uncertain; save reminder returned and shown in chat |

The "Predicted" column was filled in after the run: no prediction was stated in chat beforehand. Read it as the behaviour expected from the code, not as a prediction tested by this run.

Reading (one run): the lowercase-hex warning appears and FontLab assigns 232 to `uni00e8`. The test font remains unsaved and disposable.

### Checklist #38 follow-up: `draw_polygon` rounding report (2026-11-19)

**1404** (`fontlab_status`): `Unnamed Regular`, one font open, one master; connected server 0.76, listener 0.192. The existing disposable font from 1403 was unsaved and held `.notdef` and `uni00e8`. A fresh prefix `r38a` was used. FontLab 8.9.5 Demo mode; no File > Save stage.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1404 | `create_glyph('r38a')`; `draw_polygon('r38a', [[10.2,20.2],[110.7,20.2],[110.7,220.7],[10.2,220.7]])` | glyph count 2 → 3; eight changed coordinates reported; verified outline `(10,20)`, `(111,20)`, `(111,221)`, `(10,221)` | all as expected: `drawn: true`, `verified: true`, 4 points, 1 contour, 1 shape, 4 nodes, `coordinates_rounded` contained the eight requested/used values and `rounding_note` stated Rule B; readback metrics left 10, ink width 101; synced. The editor panel was not separately inspected |
| 1404 | `finish_changes` | one package reminder; nothing saved | `changes_in_package: 2`, 0 uncertain; save reminder returned and shown in chat |

The "Predicted" column was filled in after the run: no prediction was stated in chat beforehand. Read it as the behaviour expected from the code, not as a prediction tested by this run.

Reading (one run): the reply reports every fractional coordinate that changed and the outline verifies at the rounded positions. The disposable font remains unsaved.

### Checklist #16: an empty glyph against the layerless `.notdef` (2026-11-19)

**Setup:** `fontlab_status`: no font open; server 0.77, listener 0.192, FontLab 8.9.5 Demo mode. The user opened Arial Regular from the system (4,652 glyphs; `.notdef` index 0, `_001`, `_002`, `space` index 3), then made a font with File > New Font (`Unnamed Regular`, `.notdef` only, so no `space` there). Instrument: `GET /glyph/outline?name=X&modern=no` (read-only, ungated): a glyph with no layer answers `layer_name: null`, `layer_count: 0`; one with a layer names it. No glyph was clicked before the API reads; nothing was written or saved; no File > Save stage. Each prediction was written in chat before its read; FontLab's OUTPUT panel logged each read (`reads: outline 1`).

| # | Font in front | Glyph | Predicted | Result |
|---|---|---|---|---|
| 1405 | Unnamed | `.notdef` (zero-layer control) | `layer_name: null`, `layer_count: 0`, 0 nodes | as predicted; `component_count: 0` |
| 1406 | Arial | `.notdef` (has-a-layer control) | a named layer, 8 nodes, 2 contours | as predicted: `Regular`, 8 nodes, 2 contours (the squares (256,0)–(1280,1280) and (288,32)–(1248,1248)) |
| 1407 | Arial | `space` (the question) | `Regular`, 0 nodes | as predicted: `Regular`, 0 nodes, 0 shapes, 0 components, width 569 |
| 1408 | Unnamed | `.notdef` again, after the user selected it in the Font window | still no layer | as predicted: `layer_count: 0`; the Layers & Masters panel listed no row |

GUI (after the reads): with Arial's `space` selected, the Layers & Masters panel listed one row, `Regular`; the status bar showed width 569 and `#0020`. The layerless `.notdef` was shown with width 250.

Reading (one run): Arial's empty `space` has one empty layer; it is not layerless like the empty `.notdef` of a font made with File > New Font. The Layers panel agrees with the API in both cases, and selecting a glyph in the Font window does not create a layer. Not run: an empty glyph made by FontLab other than `.notdef` (for example Font > New Glyph… in a new font), other imported fonts.

### Legacy-call research: `flGlyph.advanceWidth` (2026-11-20, listener 0.195, FontLab 8.9.5 in Demo mode, through Codex)

| # | Call | Result |
|---|---|---|
| 1437 | `/debug/moddir`, names only (nothing called) | `flGlyph.advanceWidth` is a public member, documented as `double`. Recorded afterwards from Codex's chat reply; no prediction was stated and the raw reply was not kept. Its value on a glyph was not read |

### Listener 0.196 `/debug/tryadvancewidth`: live checks skipped (2026-11-20)

At the user's request, both the names-only and gated read stages were skipped because they need an existing glyph whose name starts with `tri`. No `flGlyph.advanceWidth` value was read in FontLab, and no live result is claimed. The four stub harnesses passed; their synthetic `tri` glyph does not replace the skipped FontLab checks.

### AW: the advanceWidth round (2026-11-20, listener 0.196 / server 0.79, FontLab 8.9.5 in Demo mode, through Claude Code)

The CK font `Unnamed` (unsaved), one master. Tools through Claude Code; probe requests through PowerShell `Invoke-RestMethod` / `Invoke-WebRequest` to `127.0.0.1:8765`; FontLab's display read by the user (screenshots). Every prediction was stated in chat before its call, except where the row says "no prediction". Nothing was saved.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1438 | `fontlab_status` | 0.79 / 0.196, `fonts_open` 1 | versions as predicted; **`fonts_open` 2** (`Unnamed1` in front): the probe needs one font, so the round paused. The reply counted 1 Glyphbridge change and a switch from `Unnamed`, both from before this session (the server process outlives sessions, [WATCH-POINTS.md](WATCH-POINTS.md)) |
| 1438a | the user closed `Unnamed1` (the X at the left of its title); `fontlab_status` | 1 font, `Unnamed Regular`, a switch note | as predicted |
| 1439 | `create_glyph tri1a` | created, +1, `layer_created`, no Unicode | as predicted: 7 → 8, layer `Regular`, synced, marked |
| 1440 | `set_glyph_width tri1a 500` | `route` modern, 0 → 500, no `layer_created` (revised before the call: 1439 had made the layer) | as predicted, outline untouched, synced, marked |
| 1441 | `get_glyph_width tri1a` (legacy `glyph.width`) | 500 | as predicted |
| 1442 | the user clicked `tri1a` once in the Font window | bottom bar 500 | as predicted: bar 500, LSB 0, RSB 0; tooltip ↔ 500 |
| 1443 | `/debug/tryadvancewidth?name=tri1a&stage=names` | `found`, `wrapper` "cached", `advance_width_listed`, no read, 8 → 8, no side effect, `calls_so_far` 0 | as predicted; 147 member names, of them `advanceWidth` and `metricsWidth` contain "width" |
| 1444 | `stage=read` without `go=yes` | refused, nothing read | as predicted |
| 1445 | `stage=read&go=yes` | `advance_width` 500.0, call 1, no side effect | as predicted (the raw JSON `500.0`, a float) |
| 1445x | an extra `stage=names` request, sent by mistake in the same command as 1445 | — | not planned; names only, nothing read, the counter unchanged |
| 1446 | `set_glyph_width tri1a 437`, then the gated read | modern, 500 → 437; 437.0, call 2 | as predicted: the probe follows the width |
| 1447 | `get_glyph_width tri1a` | 437 | as predicted |
| 1448 | the user clicked `tri1a` again | bottom bar 437 | as predicted |
| 1449 | `set_glyph_width tri1a 437.5` | modern, 437 → 437.5 (a refusal was named as possible) | **not predicted:** the error "Width of glyph 'tri1a' was NOT changed: width did not change to the requested value after setting"; OUTPUT "NOT DONE width tri1a: …" |
| 1449a | the gated read | 437.0, or a whole number from rounding | **438.0**, call 3: the width did change, so "NOT changed" was false |
| 1449b | `get_glyph_width tri1a` | no prediction | **437.5**: the legacy and modern reads disagree |
| 1449c | the user clicked `tri1a` | no prediction | tooltip ↔ 438, bottom bar 437: does not decide (the bar may lag, or round 437.5 down as panels do with sidebearings) |
| — | `finish_changes` | at least 3 changes; whether 1449 counts not predicted | 3 changes: the 1449 write, which changed the width, was **not counted** |

Withdrawn after the round, before any test: "the sync guard will skip the next refresh because of `tri1a`". The guard forgets a glyph once a write syncs it (1446), and the failed write never registered it (`_guard_mark` runs only on success).

### AW2: fractional widths (2026-11-20, the same font and versions)

| # | Step | Predicted | Result |
|---|---|---|---|
| 1450 | `fontlab_status` | 1 font, `Unnamed Regular`, 0.79 / 0.196 | as predicted |
| 1451 | `get_glyph_width tri1a` | 437.5 | as predicted |
| 1452 | the gated read `tri1a` | 438.0, call 4, no side effect | as predicted |
| 1453 | `create_glyph tri2a` (its `font.update()` is the one variable for `tri1a`) | 8 → 9, layer, no `display_refresh: skipped` | as predicted |
| 1454 | `get_glyph_width tri1a` | no prediction | 437.5: unchanged by the refresh |
| 1455 | the gated read `tri1a` | no prediction (438.0 expected, not sure) | 438.0, call 5 |
| 1456 | the user clicked `tri2a` (width 0), typed `437.5` in the bottom bar's width field and pressed Enter | no prediction | the field showed `437.5` while typed, **438 after Enter**: the GUI rounds the width to a whole unit |
| 1457 | `get_glyph_width tri2a` | 438 if the GUI rounded | as predicted: 438 |
| 1458 | the gated read `tri2a` | 438.0, equal to 1457; call 6 | as predicted |
| — | `finish_changes` | 1 change | as predicted |

Reading: for a width made as a person makes one (the GUI, or `set_glyph_width` with a whole number) the legacy `glyph.width`, `flGlyph.advanceWidth` and FontLab's display agree (500, 437, 438). Only `advanceWidth = 437.5` written through the API gave a fraction, and then the two reads disagree (437.5 against 438.0), stable and unchanged by `font.update()`. Not settled: what FontLab stores and would save or export for `tri1a` (needs a save, unavailable in Demo mode; [WATCH-POINTS.md](WATCH-POINTS.md)). The test font holds `tri1a` (437.5 legacy / 438 modern) and `tri2a` (438), nothing to keep.

### AW3: whole-unit widths (2026-11-20, listener 0.197 / server 0.80, the same font, FontLab 8.9.5 in Demo mode, through Claude Code)

A new Claude Code session, so the 0.80 tool definitions were loaded. FontLab's display and OUTPUT panel read by the user (a screenshot). Every prediction was stated in chat before its call, except 1460, whose prediction was written in the brief before the load. Nothing was saved.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1459 | `fontlab_status` (run by the session that started this one) | — | server 0.80 / listener 0.197, one font, `Unnamed Regular`, unsaved |
| 1460 | read the loaded `set_glyph_width` description | contains "The width is rounded to a whole unit (a half rounds up)" | as predicted |
| 1461 | `create_glyph tri3a` | 9 → 10, `layer_created`, no Unicode | as predicted: layer `Regular`, synced, marked |
| 1462 | `set_glyph_width tri3a 437.5` | modern, 0 → 438, `width_rounded` {437.5, 438}, `rounding_note`; OUTPUT "width tri3a: 0 -> 438 (rounded from 437.5, verified)" | the reply as predicted; **OUTPUT "width tri3a: 0 -> 438 (verified)"** (read in 1465): the server rounds before it calls the listener, which receives 438 and has nothing to report; "rounded from" appears only for a fraction posted to the listener directly |
| 1463 | `get_glyph_width tri3a` (legacy `glyph.width`) | 438 | as predicted: the legacy read agrees, unlike `tri1a` (1449b) |
| 1464 | the gated read `tri3a` | 438.0, call 1, no side effect | as predicted, 10 → 10 |
| 1465 | the user clicked `tri3a` once in the Font window | bottom bar 438 | as predicted: bar 438, LSB 0, RSB 0; tooltip ↔ 438 |
| 1466 | `set_glyph_width tri3a 437.4` | modern, 438 → 437, `width_rounded` {437.4, 437}; OUTPUT without "rounded from" (revised after 1465) | as predicted: the reply, and OUTPUT "width tri3a: 438 -> 437 (verified)" (read by the user after the record was first written) |
| 1467 | `finish_changes` | 3 changes | as predicted: 3, 0 uncertain |

Reading: through the tool, a fractional request is written as the rounded whole width, and the legacy read, `advanceWidth` and FontLab's display agree; the rounding shows in the chat reply (`width_rounded`), not in FontLab's OUTPUT line. Not run live: a width that moved but not to the request (nothing known produces it), the legacy route, a fraction posted to the listener directly. The test font now also holds `tri3a` (437), nothing to keep.

### Panel: a class pair with exceptions (2026-11-20, the same font, FontLab 8.9.5 in Demo mode; the user's screenshots)

No call and no change: two screenshots of FontLab's KERNING panel, taken after AW3. No prediction was written beforehand; before 1469 Claude only said what a footer of 6 would mean. One run, no control. The font held the six entries listed at the end of CK2.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1468 | the panel as it was (collapsed) | — | 4 top-level rows: `cwB` `cwB` -25, `cwB` `cw1a` -15, `cwL` `cwR` -70, `cw1f` `cw1e` -10; the `cwL : cwR` row has `>` and its class names in red, its value in black; footer 6 |
| 1469 | the user clicked `>` on `cwL` | — | nested under `cwL : cwR`: `cw1b` `cwR` -60 and `cwL` `cw1d` -30, names in black, values in red; footer still 6 |

Reading: the two exceptions of `cwL : cwR` (one member on the left, one on the right) sit under it once the class pair exists; before 1436 they were top-level rows (1432). The footer matched the entry count (6), not the top-level rows (4) ([topics/kerning.md](topics/kerning.md) §4).

### AW4: `advanceWidth` on other kinds of glyph (2026-11-20, listener 0.197 / server 0.80, the same font, FontLab 8.9.5 in Demo mode, through Claude Code)

Research for the swap of `get_glyph_width` to `flGlyph.advanceWidth` (the user's choice C: research before the design). The probe `/debug/tryadvancewidth` (listener 0.196) read each glyph once, gated; its counter went from 1 to 4 of 10 (AW3 1464 counted in the same listener run). Prefix `trib`. Every prediction was stated in chat before its call; 1473's was revised after 1472, and those of 1484–1486 were refined from the user's screenshot before the calls. No stage needed a save. Nothing was saved.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1470 | `fontlab_status` | 0.80 / 0.197, 1 font | as predicted: `Unnamed Regular`, unsaved; it counted 3 changes from AW3 (the count runs since the server started) |
| 1471 | the user: Font > New Glyph… `trib1`, Create Blank | in the grid | as predicted |
| 1472 | `get_glyph_sidebearings trib1` | a layer (low confidence), otherwise "no editable layer" | a modern layer: left 0, right 0, advance 500 (`ink_width` 500 is the formula on an empty glyph) |
| 1473 | `get_glyph_width trib1` | 500 (revised after 1472) | 500 |
| 1474 | the gated read `trib1` | 500.0, no side effect | as predicted: call 2, 11 → 11 |
| 1475 | `create_glyph trib2s` | created, `layer_created` | as predicted: 11 → 12, `Regular` |
| 1476 | `draw_polygon trib2s` (100,0) (300,0) (300,500) (100,500) | `verified` | as predicted; advance 0 |
| 1477 | `set_glyph_width trib2s 400` | 0 → 400 | as predicted: modern, outline untouched |
| 1478 | `create_glyph trib2c` | created, `layer_created` | as predicted: 12 → 13 |
| 1479 | `add_component trib2c` from `trib2s` | placed, the width written back (0) | as predicted: `verified`, `empty layer`, `width_set_by_build` 400, advance 0 |
| 1480 | `set_glyph_width trib2c 600` | 0 → 600 | as predicted |
| 1481 | `get_glyph_width trib2c` | 600 | as predicted |
| 1482 | the gated read `trib2c` | 600.0 | as predicted: call 3, 13 → 13 |
| 1483 | the user: New Glyph `trib3p`, Create Blank, opened in an editor tab, one Power Brush stroke, back to the Font window | — | screenshot: one brush element; bottom bar LSB 41, width 500, RSB 129 |
| 1484 | `get_glyph_outline trib3p` | modern route, one Power Brush shape, left ≈ 41, right ≈ 129 | as predicted: `verified`, 37 nodes, `is_composite` true, identity; left 41, right 129, advance 500; fractional control points (for example x 251.97450422292602) |
| 1485 | `get_glyph_width trib3p` | 500 | as predicted |
| 1486 | the gated read `trib3p` | 500.0 | as predicted: call 4, 14 → 14 |
| 1487 | `create_glyph trib3x` (its `font.update()` is the F1 trigger) | created | as predicted: 14 → 15, no `display_refresh: skipped` |
| 1488 | `get_glyph_outline trib3p` | not flattened | as predicted: the 37 nodes identical to 1484, fractions kept, `is_composite` true |
| 1489 | `finish_changes` | 7 | as predicted: 7, 0 uncertain |

Reading: on a glyph made with FontLab's New Glyph, a composite and a Power Brush glyph, `advanceWidth` equals the legacy `glyph.width` (500, 600, 500), with no side effect. Building the wrapper and one `advanceWidth` read of a Power Brush glyph, followed by `font.update()`, did not flatten it (one run). Outline reads were already proven safe in V120, so the probe read was the only new step. Not reached: a glyph with no layer (FontLab's New Glyph gives one, as `create_glyph` does in a one-master font). Not run: several fonts (the probe needs one), and the fractional case of `tri1a` (it needs a save). Seen, not predicted: FontLab's New Glyph starts a glyph at width 500, `create_glyph` at 0. The test font now also holds `trib1`, `trib2s`, `trib2c`, `trib3p` and `trib3x`, nothing to keep.

### AW5: `get_glyph_width` reads `advanceWidth` (2026-11-20, listener 0.198 / server 0.81, the same font, FontLab 8.9.5 in Demo mode, through Claude Code)

The live checks of design B ([archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md)). The listener and Claude Desktop were restarted before 1490. This session was a resumed one and kept the 0.80 tool description, so 1491 ran in a new Claude Code session started from it; the replies of 1492–1498 come from the running 0.81 server. Every prediction was stated in chat before its call; 1498's number was added before the call. No stage needed a save. Nothing was saved.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1490 | `fontlab_status` | 0.81 / 0.198, 1 font, `Unnamed Regular` | as predicted |
| 1491 | a new session reads the loaded `get_glyph_width` description | contains "modern advance width", `widths_disagree`, "do not choose one", `width_source "legacy"` | as predicted: all four, the 0.81 text word for word (its transcript read by this session) |
| 1492 | `get_glyph_width trib2c` (a composite) | 600, `modern`, no `legacy_width` | as predicted |
| 1493 | `get_glyph_width tri1a` | 438, `modern`, `legacy_width` 437.5, `widths_disagree`, note and instruction | as predicted |
| 1494 | `get_glyph_width .notdef` | `legacy`, "the glyph has no active modern layer" (medium confidence); no number | as predicted: 250, with the `width_note` |
| 1495 | `get_glyph_width trib3p` (Power Brush) | 500, `modern` | as predicted |
| 1496 | `create_glyph tric1` (the F1 trigger) | created | as predicted: 15 → 16, synced |
| 1497 | `get_glyph_outline trib3p` | not flattened | as predicted: the 37 nodes identical to 1484, `is_composite` true |
| 1498 | `finish_changes` | 1 | as predicted |

Reading: `get_glyph_width` answers from `advanceWidth` on a composite and a Power Brush glyph, which stays unflattened. It shows both values where FontLab's two views disagree (`tri1a`). It falls back to the legacy width, with a note, on a glyph with no active modern layer (`.notdef`, the first live run of that path). One run each. Stub-tested only: a failed legacy read. Not run: several fonts. The test font now also holds `tric1`, nothing to keep.

### GE0: editing kerning groups, the API by name (2026-11-20, listener 0.198, FontLab 8.9.5 in Demo mode, no font open, through Claude Code)

Names only: `/debug/moddir` and `/debug/classdir` read `dir()` and `__doc__`; nothing was called, constructed or changed. Predictions were stated in chat before 1499–1502; 1503 and 1504 had none and are reported as found. No stage needed a save.

| # | Read | Predicted | Result |
|---|---|---|---|
| 1499 | `fontgate.fgKerningGroups`, members and docstrings | the 8 names of R0; `remove` and `rename` without a docstring | names held; docstrings wrong: `remove('groupName'[, deleteDependentKerningPairs = false])`, `bool/Nothing rename('oldGroupName', 'newGroupName')`; `items`, `keys`, `values`, `has_key`, `clear` documented too |
| 1500 | `fontgate.fgKerning`: `addGroup`, `deleteGroup`, `deleteAllGroups`, `renameGroup` | no docstrings | held; `hasGroupKerning` none either, `groups` an empty one |
| 1501 | `fontgate.fgGroup` | the 7 attributes of R0; no way to build one | attributes held; a constructor is documented: `fgGroup(tuple('name', list(ids), mode, 'mainglyphname'))`, modes `FeaClassGroupMode`, `KernLeftGroupMode`, `KernRightGroupMode`, `KernBothSideGroupMode` |
| 1502 | `flPackage` names with `group`, `class` or `kern` | `getAllGroups`, `findGroup` and a setter | no setter: `autoKern`, `deleteGroups`, `findGroup`, `getAllGroups`, `kerning`, `kerningContainer` |
| 1503 | `flPackage` docstrings of those four, and its names that start like a setter | (none stated) | `deleteGroups(QSet<uint> ids, bool deleteDependentContent)`, `fg::GlyphGroup* findGroup(int _id)`; no group setter among the `add`, `set`, `create`, `update`, `replace` names |
| 1504 | `fontgate` names with `group`; `fgGroups` docstrings | (none stated) | `fgGroup`, `fgGroups`, `fgKerningGroups`; `fgGroups` has `fromDict(dict('name':fgGroup))`, `bool remove('name')`, `bool rename('old_name', 'new_name')` |

Also read, as a source of names only ([DECISIONS.md](DECISIONS.md), 2026-11-20): FontLab's Python documentation, which redirected to its FontLab 7 archive. It lists `__setitem__` and `__delitem__` on `fgKerningGroups`, `fgGroups`, `fgGroup` and `fgKerning`, which the probes cannot see (they list public names only). Reading: renaming and removing a kerning group have documented calls on the master's group container; creating a group or changing its members has none but a subscript assignment, which needs its own gated proof ([FONTLAB-API-RULES.md](FONTLAB-API-RULES.md)). Research probe built: listener 0.199 (`/debug/trykerngroupedit`, [topics/server-and-endpoints.md](topics/server-and-endpoints.md) §3).

### GE: renaming and removing a kerning group by probe (2026-11-20, listener 0.199 / server 0.81, FontLab 8.9.5 in Demo mode, through Claude Code)

The probe `/debug/trykerngroupedit` ([topics/server-and-endpoints.md](topics/server-and-endpoints.md) §3) on a new unsaved font, one master, one font open except where a font switch is named. The listener was restarted before 1505. Every prediction was stated in chat before its call or GUI step. Classes made by the person in the Classes panel; class entries written by `set_kerning`. No stage needed a save. Nothing was saved.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1505 | `fontlab_status` | 0.199 / 0.81, no font open | as predicted |
| 1506 | `create_font`, no family | `Unnamed Regular`, 1 font open | as predicted |
| 1507a–d | `create_glyph kge1`–`kge4` | created, layer, no Unicode; 1 → 5 glyphs | as predicted |
| 1508 | the person makes `kgeL` (Kerning Left: kge1, kge2); `get_kerning_groups kgeL` | left, confirmed | as predicted: id 5140 |
| 1509 | the person makes `kgeR` (Kerning Right: kge3); `get_kerning_groups kgeR` | right, confirmed, id probably 5141 | as predicted: 5141 |
| 1510 | `set_kerning` `@kgeL : kge4` −60, `kge1 : @kgeR` −40 | both set, `applied` | as predicted: table 0 → 2, mark and panel refresh made |
| 1511 | probe `op=rename&name=kgeL&new=kgeL2&glyph=kge4` | returns True; same id, members, side; table and groups unchanged; entry −60 follows to the new name | returned True; members, side, sizes as predicted; the entry followed (old name `None`, new −60); **the id changed, 5140 → 5142**, so the probe's `renamed` read false |
| 1512 | `get_kerning kge1:kge4, kge2:kge4, kge1:kge3` | −60 from `kgeL2` (alternative: an error for id 5140) | the alternative: three errors, "belongs to kerning class id 5140, which FontLab's class list does not contain" |
| 1513 | `get_kerning_groups`, every group | `kgeL2` 5142 and `kgeR` 5141, both confirmed | as predicted |
| 1514 | the person selects the `kgeL` row in the Classes panel | repaints as `kgeL2` | not so: still `kgeL`, its member area empty, Size 2; the KERNING panel still `kgeL 2 \| kge4 \| -60` |
| 1515 | File > New Font, then back to the test font | Classes `kgeL2`; KERNING `kgeL2 \| kge4 \| -60` | as predicted |
| 1516 | `get_kerning` as 1512 (the second font closed) | still the id 5140 errors (alternative: the values) | the alternative: −60 `class : glyph` `kgeL2` twice, −40 `glyph : class` `kgeR` |
| 1517 | probe `op=rename&name=kgeL2&new=kgeR` | refused before any call | as predicted; `calls_so_far` 1 |
| 1518 | probe `op=remove&name=kgeR&pairs=keep&glyph=kge1` | returns None; gone from both sources, groups 2 → 1; table 2 → 2; entry still −40 | as predicted except the entry: the class key reads `None` after (`entry_gone` true) while the table kept 2 entries |
| 1519 | `get_kerning kge1:kge3, kge1:kge4` | an error for id 5141 | as predicted; `kge1:kge4` −60 from `kgeL2` |
| 1520 | probe `op=remove&name=kgeL2&pairs=delete&glyph=kge4` | returns None; groups 1 → 0; table 2 → 1; entry −60 → `None` | as predicted |
| 1521 | File > New Font, then back | Classes empty; KERNING one row `kge1` against the removed class, −40 (label unknown) | Classes 0 classes, as predicted; KERNING one plain row `kge1 \| kge3 \| -40`, no class marker |
| 1522 | `get_kerning kge1:kge3, kge1:kge4, kge2:kge4` (the second font closed) | −40 `glyph : glyph`; the others `none` | as predicted |

Reading (one run each): `rename` on the master's group container renames the group in FontLab's data with its members, side and class entries, but gives it a new id; `remove(name)` takes the group out and turns its class entry into a glyph : glyph pair of its one member; `remove(name, True)` also deletes the group's entries. FontLab's Classes and KERNING panels, and the glyphs' own group ids, lag behind until a switch to another font and back; until then `get_kerning` answers an error for the members, never a value. Facts and open questions: [topics/kerning.md](topics/kerning.md) §18. Seen, not explained: after the removals the status bar still named `kgeR` beside `kge3` ([WATCH-POINTS.md](WATCH-POINTS.md)). The test font `Unnamed` (`kge1`–`kge4`, one pair `kge1 : kge3` −40) holds nothing to keep.

### GR: a refresh call after a group rename (2026-11-20, listener 0.199 / server 0.81, the GE font, FontLab 8.9.5 in Demo mode, through Claude Code)

One variable against GE: after the probe's rename, ONE `flItems.notifyPackageContentUpdated(<package fgId>)` (the call `set_kerning` makes after a write, §14), through `/debug/trynotify?stage=call&which=package_content&on=class&id_from=fg`, and no font switch. One font open throughout. Every prediction was stated in chat before its call or GUI step. No stage needed a save. Nothing was saved.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1523 | the person makes `kgeM` (Kerning Left: kge1, kge2); `get_kerning_groups kgeM` | left, confirmed, id probably 5143 | as predicted: 5143 |
| 1524 | `set_kerning` `@kgeM : kge4` −70 | set, `applied`; table 1 → 2 | as predicted |
| 1525 | probe `op=rename&name=kgeM&new=kgeN&glyph=kge4` | as 1511: entry follows, the id changes | as predicted: 5143 → 5144, entry −70 under `kgeN`, old name `None`, table and groups unchanged |
| 1526 | `get_kerning kge1:kge4` (the control) | an error for id 5143 | as predicted |
| 1527 | `notifyPackageContentUpdated(4186)` on the `flItems` class | no error, nothing else changed | as predicted: returned `None`, `side_effect_detected` false, the glyph's content and the glyph count unchanged |
| 1528 | `get_kerning kge1:kge4, kge2:kge4` | still the id 5143 error (low confidence; alternative: the values) | the alternative: both −70 `class : glyph` `kgeN` |
| 1529 | screenshot of the Classes and KERNING panels, no click, no font switch | `kgeN` in both | as predicted: Classes `kgeN` (2), KERNING `kgeN 2 \| kge4 \| -70`, the status bar `kgeN` beside `kge2` |

Reading (one run): after an API group rename, one `notifyPackageContentUpdated(<package fgId>)` brings FontLab's Classes and KERNING panels and the glyphs' group ids up to date without a font switch. Not run: the same call after a removal. The GE font now also holds `kgeN` (kge1, kge2) and its entry `kgeN : kge4` −70, nothing to keep.

### GL: removing a group of two members, with the refresh (2026-11-20, listener 0.199 / server 0.81, the GE font, FontLab 8.9.5 in Demo mode, through Claude Code)

The state before: the class `kgeN` (kge1, kge2, left, id 5144), the entry `kgeN : kge4` −70 and the glyph pair `kge1 : kge3` −40, table 2. One font open throughout, no font switch. Every prediction was stated in chat before its call or GUI step. No stage needed a save. Nothing was saved.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1530 | probe `op=remove&name=kgeN&pairs=keep&glyph=kge4` | returns None; groups 1 → 0; table 2 → 3 (one glyph pair per member; alternative: 2); the class key `None` after | as predicted: table 2 → 3 (`table_entries_removed` −1) |
| 1531 | `get_kerning kge1:kge4, kge2:kge4`, before the refresh | errors for id 5144 | errors, as predicted, with another reason: no group was left, so `getAllGroups()` returned `None` ("the class names could not be read") |
| 1532 | `notifyPackageContentUpdated(4186)` on the `flItems` class | no error, nothing else changed | as predicted |
| 1533 | `get_kerning kge1:kge4, kge2:kge4, kge1:kge3` | −70, −70, −40, all `glyph : glyph` | as predicted |
| 1534 | screenshot of the Classes and KERNING panels, no click, no font switch | 0 classes; three plain rows | as predicted: `kge1 \| kge3 \| -40`, `kge1 \| kge4 \| -70`, `kge2 \| kge4 \| -70`; the status bar's class field empty for the selected `kge2` |

Reading (one run): `remove(name)` replaces a class entry with one glyph pair per member, with the class value; after a removal, one `notifyPackageContentUpdated(<package fgId>)` brings `get_kerning` and both panels up to date, as after a rename (GR). Seen: before the refresh, `get_kerning` names an empty class list as the reason a member's pair could not be read; still an error, never a zero. The GE font now holds `kge1`–`kge4`, no class, and the glyph pairs `kge1 : kge3` −40, `kge1 : kge4` −70, `kge2 : kge4` −70; nothing to keep.

### GK: removing with kept pairs, a class : class entry and a Kerning both group (2026-11-20, listener 0.199 / server 0.81, the GE font, FontLab 8.9.5 in Demo mode, through Claude Code)

The state before: no class; the glyph pairs `kge1 : kge3` −40, `kge1 : kge4` −70, `kge2 : kge4` −70; table 3. One font open throughout, no font switch. Classes made by the person in the Classes panel. Every prediction was stated in chat before its call or GUI step. The listener was restarted before 1543 to reset the refresh probe's limit. No stage needed a save. Nothing was saved.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1535 | `create_glyph kge5` | created; 5 → 6 glyphs | as predicted |
| 1536a–c | the person makes `kgeP` (Kerning Left: kge1, kge2), `kgeQ` (Kerning Right: kge3, kge4), `kgeB` (Kerning both: kge5) | — | made, seen in the Classes panel |
| 1537 | `get_kerning_groups`, every group | three groups, confirmed, left / right / both | as predicted: ids 5146, 5147, 5148 |
| 1538 | `set_kerning` `@kgeP : @kgeQ` −30, `@kgeB : kge1` −20, `kge2 : @kgeB` −25 | all set; −30 `covered` (its sample `kge1 : kge3` keeps −40), the others `applied`; table 3 → 6 | as predicted |
| 1539 | probe `op=remove&name=kgeQ&pairs=keep` | groups 3 → 2; table 6 → 7: the class : class entry becomes one class : glyph entry per member (low confidence; alternative: 6) | the call ran, but its reply was lost: the agent's command ran in the wrong folder and piped the reply into a command that failed. Its return value and its own before-and-after readings are not on record |
| 1539b | `get_kerning_groups`, every group; `get_kerning kge2:kge3` (for `table_size`) | `kgeP` and `kgeB` only; table 7; the pair an error before the refresh | as predicted: `table_size` 7; the error names id 5147 |
| 1540 | `notifyPackageContentUpdated(4186)` | no error | as predicted (call 3 of 3 of that listener run) |
| 1541 | `get_kerning kge2:kge3, kge2:kge4, kge1:kge3, kge1:kge4` | −30 `class : glyph` `kgeP`; −70, −40, −70 `glyph : glyph` | as predicted |
| 1542 | probe `op=remove&name=kgeB&pairs=keep&glyph=kge1` | groups 2 → 1; table 7 → 7; the entry `kgeB : kge1` −20 → `None` | as predicted; returned `None` |
| — | the person's screenshot after the listener restart, before 1543 | (none stated) | KERNING: `kgeP \| kge3 \| -30`, `kgeP \| kge4 \| -30`, and still `kgeB \| kge1 \| -20`, `kge2 \| kgeB \| -25`; Classes still `kgeP`, `kgeB` |
| 1543 | `notifyPackageContentUpdated(4186)`, after the restart | no error | as predicted |
| 1544 | `get_kerning kge5:kge1, kge2:kge5, kge2:kge3` | −20, −25 `glyph : glyph`; −30 from `kgeP` | as predicted |
| 1545 | screenshot of the Classes and KERNING panels, no click, no font switch | Classes `kgeP` only; KERNING the four rows, no `kgeB` | as predicted: `kgeP \| kge3 \| -30`, `kgeP \| kge4 \| -30`, `kge2 \| kge5 \| -25`, `kge5 \| kge1 \| -20`; the status bar's class field empty for `kge5` |

Reading (one run each): under `remove(name)`, a class : class entry against the removed group becomes one class : glyph entry per member of the removed group, and member pairs that already had a glyph entry keep it; a Kerning both group's entries on either side become glyph pairs of its member; after each removal one `notifyPackageContentUpdated(<package fgId>)` brought `get_kerning` and both panels up to date. Not run: removing the left group of a class : class pair. The GE font now holds `kge1`–`kge5`, the class `kgeP` (kge1, kge2), the entries `kgeP : kge3` −30, `kgeP : kge4` −30, and the glyph pairs `kge1 : kge3` −40, `kge1 : kge4` −70, `kge2 : kge4` −70, `kge5 : kge1` −20, `kge2 : kge5` −25; nothing to keep.

### GT: `rename_kerning_group` and `remove_kerning_group` live (2026-11-20, listener 0.200 / server 0.82, FontLab 8.9.5 in Demo mode, through Claude Code, a new session)

A new unsaved font, one master, one font open except in 1573–1575. Classes made by the person in the Classes panel; class entries written by `set_kerning`. Every prediction was stated in chat before its call or GUI step; 1546 and the GUI steps 1550a–c, 1573 and 1575 had none. 1559–1560 were added during the run to test a theory raised by 1556–1558. No stage needed a save. Nothing was saved.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1546 | the person closes the open `Unnamed` (the GE font) without saving | (none stated) | closed |
| 1547 | `fontlab_status` | 0.200 / 0.82, no font open | as predicted |
| 1548 | `create_font`, no family | `Unnamed Regular`, 1 font open | as predicted |
| 1549a–e | `create_glyph kgr1`–`kgr5` | created, layer, no Unicode; 1 → 6 glyphs | as predicted |
| 1550a–c | the person makes `kgrL` (Kerning Left: kgr1, kgr2), `kgrR` (Kerning Right: kgr3), `kgrO` (OpenType: kgr5) | — | made; the Classes footer read "2 classes" with three rows listed, "3 classes" by 1555 |
| 1551 | `get_kerning_groups`, every group | `kgrL` left, `kgrR` right, confirmed; `kgrO` not listed | as predicted: ids 5154, 5155 |
| 1552 | `set_kerning` `@kgrL : kgr4` −60, `kgr1 : @kgrR` −40 | both set, `applied`; table 0 → 2 | as predicted |
| 1553 | rename `kgrL` → `kgrM` | `renamed`; left, kgr1 and kgr2; id changed; table 2 → 2; mark, refresh, `caught_up` true; OUTPUT without the lag clause | as predicted: id 5154 → 5158 |
| 1554 | `get_kerning kgr1:kgr4, kgr2:kgr4`, no font switch | −60 twice, `class : glyph` `kgrM` | as predicted |
| 1555 | screenshot of the Classes, KERNING and OUTPUT panels, no click | `kgrM` in both panels; the OUTPUT line "renamed (verified, id 5154 -> 5158)" | as predicted: `kgrM 2 \| kgr4 \| -60`, `kgr1 \| kgrR \| -40` |
| 1556 | rename `@kgrM` → `kgr1` (a member's name) | `renamed`, `same_name_glyph` true; the id changes to a higher number | `renamed`, `same_name_glyph` true, `caught_up` true; **the id went 5158 → 5149**, lower than every id seen in the font |
| 1557 | `get_kerning kgr1:kgr4` | −60 from the class `kgr1` | as predicted |
| 1558 | rename `kgr1` → `kgrL` | `renamed`, `same_name_glyph` false; id changed (no direction stated) | as predicted: 5149 → **5154**, the id `kgrL` had in 1551 |
| 1559 | rename `kgrL` → `kgr2` (a test of the theory: an id follows the name, glyph names numbered first) | `renamed`, `same_name_glyph` true; id **5150** | as predicted |
| 1560 | rename `kgr2` → `kgrL` | `renamed`; id **5154** | as predicted |
| 1561 | rename `kgrL` → `kgrR` | refused: a kerning group's name; nothing changed | refused as predicted; the reply ends "nothing was renamed", not the predicted "Nothing was changed" |
| 1562 | rename `kgrL` → `kgrO` | refused: a class's name | as predicted (wording as 1561) |
| 1563 | rename `kgrO` → `kgrX` | refused: a class, not a kerning group | as predicted (wording as 1561) |
| 1564 | `remove_kerning_group kgrO keep` | refused before any dialog | as predicted: no dialog; "nothing was removed" |
| 1565 | `remove_kerning_group kgrQ delete` | refused: no such kerning group | as predicted |
| — | control: `get_kerning_groups`, `get_kerning kgr1:kgr4, kgr1:kgr3`; screenshot of OUTPUT | nothing changed; five REFUSED lines | as predicted: 5154 left, 5155 right; −60, −40; table 2 |
| 1566 | `remove_kerning_group kgrR keep`, the person to click No | the dialog names `kgrR` (Kerning Right, 1 member: kgr3) and kept kerning; after No: not approved, nothing changed | the dialog as predicted; **the call ended after 60 s with "Request timed out"** (Claude Code's MCP log: "failed after 60s") while the dialog stayed open; the person clicked No about 2.5 minutes after the timeout; the OUTPUT line "you answered No in FontLab, nothing removed" |
| 1567 | `get_kerning_groups`; `get_kerning kgr1:kgr3, kgr1:kgr4` | `kgrR` still there; −40 from `kgrR` | as predicted; nothing changed. This call took 830 ms (others 40–80 ms) |
| 1568 | `remove_kerning_group kgrR keep`, the person clicks Yes | `removed`; table 2 → 2; `caught_up` true | as predicted (kgr3's group id 0); 34 s with the dialog |
| 1569 | `get_kerning kgr1:kgr3` | −40 `glyph : glyph` | as predicted |
| 1570 | `remove_kerning_group kgrL delete`, Yes | `removed`; table 2 → 1; `caught_up` true | as predicted; 7 s with the dialog |
| 1571 | `get_kerning kgr1:kgr4, kgr2:kgr4, kgr1:kgr3` | none, none, −40 | as predicted |
| 1572 | screenshot of the three panels, no click, no font switch | Classes `kgrO` only; KERNING one plain row; the No, keep and delete lines in OUTPUT | as predicted: `kgr1 \| kgr3 \| -40`; "kerning entries 2 -> 2", "2 -> 1" |
| 1573 | the person: File > New Font (`Unnamed1` in front) | — | done |
| 1574 | rename `kgrO` → `kgrZ` | refused: the current font cannot be matched to its kerning table; `fonts_open` 2 | as predicted; the reply also named the font switch |
| 1575 | the person closes `Unnamed1` | — | closed, no question |
| 1576 | `finish_changes` | a save reminder | the reminder, but **`changes_in_package` 2**; `fontlab_status` then gave `glyphbridge_changes_this_session` 2, where about 14 changes were made (1548–1570) |

Reading (one run each): both tools work in FontLab as designed: renames verified by both sources, entries following the new name, the panels and `get_kerning` up to date at once through the refresh; removals with `keep` and `delete` as the GE research found; No changed nothing; every refusal came before any change or dialog. **Seen, not explained** ([WATCH-POINTS.md](WATCH-POINTS.md)): a group's id followed its name (`kgrL` 5154 three times, `kgr1` 5149, `kgr2` 5150); and Claude Code ended the removal call at 60 s while FontLab's dialog still waited. After that timeout the change count started again from zero: a new Glyphbridge server process, started by Claude Desktop's main process at the moment of 1567, ran from then on, while the server process Claude Code started at the session's start kept running and its MCP log shows one connection only; which process served which call was not read. The test font `Unnamed` (`kgr1`–`kgr5`, the OpenType class `kgrO`, one pair `kgr1 : kgr3` −40) holds nothing to keep.

### TO: the client's time limit during a FontLab dialog (2026-11-21, listener 0.200 / server 0.82, FontLab 8.9.5 in Demo mode, through Claude Code 2.1.326 in Claude Desktop's Code tab)

A new unsaved font, one master, one font open. Research question (a) of the item in [ROADMAP.md](ROADMAP.md). Every prediction was stated in chat before its call; 1582 was added during the run. No stage needed a save. Nothing was saved. Before the run three Glyphbridge server instances ran: two started by Claude Desktop's main process (Python processes 13588 and 15820), one by Claude Code from `.mcp.json` (17740).

| # | Step | Predicted | Result |
|---|---|---|---|
| 1577 | `fontlab_status` | listener 0.200, server 0.82 | as predicted; no font open |
| 1578 | `create_font`, no name | a new unsaved font `Unnamed…` in front | `Unnamed Regular`, fonts 0 → 1 |
| 1579 | `create_glyph tmo1` | created, verified | created, layer `Regular`, synced |
| 1580 | a monitor records every 0.5 s which process holds a connection to port 8765; `delete_glyph tmo1`; the person waits until the call has ended, then clicks No | the call ends at 60 s ±3 with "Request timed out"; a process started by Claude Desktop holds the connection | as predicted: 60.007 s (Claude Code's MCP log: "failed after 60s"); 15820 held the connection from the call's start until the No, 79 s after the call began; OUTPUT: "you answered No in FontLab, nothing deleted" |
| 1581 | `list_glyphs`; the process list before and after | `.notdef`, `tmo1`; a new instance started by Claude Desktop appears | as predicted: after the call 15820 was gone and a new instance, started by Claude Desktop at the moment of the call, ran; 17740 still ran |
| 1582 | `fontlab_status`, then `finish_changes` | no change count; `save_reminder` null | as predicted: `changes_in_package` 0, although the font holds two tool changes |

Reading (one run): the Code tab's Glyphbridge calls went to a server instance started by Claude Desktop, not to the one Claude Code started. The call ended at 60 s while the server and the listener went on waiting, and FontLab acted on the later answer. Claude Desktop then replaced that instance, and the new one counted no changes, so the save reminder was lost. Not measured: which instance served 1577–1579 and 1581–1582 (the monitor misses short calls). Claude Code's own limit for a stdio server is about 28 hours (its code and its documentation) and covers the instance it started, which was not used; so the 60 s lies on the path through Claude Desktop, either in Claude Desktop's own client or in the link from Claude Code to it. Claude Desktop's code could not be read. The font `Unnamed` (`tmo1`) holds nothing to keep.

### TO2: the same from the Desktop chat (2026-11-21, listener 0.200 / server 0.82, FontLab 8.9.5 in Demo mode; the delete from a new Claude Desktop chat conversation, the other calls through Claude Code in the Code tab)

The TO font, one font open. One variable changed from TO 1580: the client of the delete call. Every prediction was stated in chat before its call. No stage needed a save. Nothing was saved. A monitor logged each change in which process held a connection to port 8765.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1583 | the process list; the monitor started | instances 13588 and 3076 (started by Claude Desktop), 17740 (Claude Code) | as predicted |
| 1584 | `create_glyph tmd1` | created, verified | as predicted; served by 3076 |
| 1585 | the person, in a new Desktop chat conversation: a prompt to call `delete_glyph tmd1` once and nothing else; No after the call has ended, or at 100 s | the call ends at 60 s ±3 with a timeout; 13588 holds the connection | **both failed:** the chat ended the call after about 80 s ("timed out after 80 seconds, with no reply from your computer", the machine named; the call showed 1m 22s); 3076 held the connection for 120.05 s, the server's own limit, which ran out ("did not answer /glyph/delete within 120s"). The chat's first call used a wrong argument (`glyph_name`) and was refused by the server before the listener. The person clicked No several minutes after the chat's reply; OUTPUT at 16:02:55: "you answered No in FontLab, nothing deleted", 6.4 minutes after the server had stopped waiting |
| 1586 | `list_glyphs`; the process list | `.notdef`, `tmo1`, `tmd1`; 3076 not replaced | as predicted |
| 1587 | `finish_changes` (Code tab) | 1 change | as predicted; not predicted: `uncertain_changes_in_package` 1, the chat's timed-out delete |

Reading (one run): the Desktop chat reaches this PC through a remote link and gave up after about 80 s (its own wording; not logged on this PC), not 60 s like the Code tab. It used the same server instance as the Code tab, so the Code tab's `finish_changes` counted the chat's uncertain delete; after the chat's timeout that instance was not replaced. The listener acted on the No given after the server had stopped waiting and printed its OUTPUT line; no agent was told. The TO font now also holds `tmd1`; nothing to keep.

### SC: a dialog that closes itself (2026-11-21, listener 0.200 for 1588–1589 and 0.201 for 1590–1593, FontLab 8.9.5 in Demo mode, probe calls through PowerShell)

Research for option C ([DECISIONS.md](DECISIONS.md), 2026-11-21). Every prediction was stated in chat before its call. The prediction of 1593 was changed before its run: first, that the Python timer would not fire, as the listener's poll timer does not run during a dialog; then, after reading that Qt only refuses to fire a timer again while its own handler runs, that it would fire. No font was touched; the TO font stayed open. No stage needed a save. The person acted only on the dialogs, with the mouse.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1588 | names only, `/debug/moddir`: `QTimer` in `PythonQt.QtCore` | all members present; a form that connects to another Qt object's slot | as predicted: `connect(signal, receiver, slot, type) -> bool`, `singleShot(msec, timerType, receiver, member)` |
| 1589 | names only: `QMessageBox` | in `PythonQt.QtGui`; all members present, `exec_` among them | in `PythonQt.QtGui` (`PythonQt.QtWidgets` is not loaded); `done`, `reject`, `close`, `clickedButton`, `result`, `open`, `exec` present; `exec_` is listed as "not a public member", although every product dialog calls it live |
| 1590 | `/debug/trydialogtimeout?how=slot&seconds=10&go=yes`; no click | closes itself at 10 s ±0.5; no button; not Yes | as predicted: 10.0 s, `clicked_button` null, `exec_result` 0 |
| 1591 | `how=slot&seconds=20`; the person clicks Yes | Yes; the timer stopped | as predicted: Yes at 1.375 s (`exec_result` 16384); the timer still ran at the click and was stopped. Reading the button's label failed ("'str' object is not callable": `text` is a property in PythonQt) |
| 1592 | `how=slot&seconds=20`; the person clicks No | No | as predicted: No at 1.656 s (65536); the same label failure |
| 1593 | `how=python&seconds=10`; no click | (changed before the run) the timer fires and closes the dialog at 10 s ±0.5 | as predicted: `timer_fired` 1 at 10.0 s, closed at 10.015 s, no button |

Reading (one run each): a single-shot `QTimer` owned by the dialog closes a waiting `exec_()` dialog on time, through a pure Qt connection to `reject()` or through a Python function; a click before then counts as usual. Only the timer that opened the dialog, the listener's poll, is held up during it. 4 of the probe's 10 runs were used.

### CD: a countdown in the self-closing dialog (2026-11-21, listener 0.201 for 1594–1595 and 0.202 for 1596–1598, FontLab 8.9.5 in Demo mode, probe calls through PowerShell)

Research for the countdown of the self-closing dialog design ([DECISIONS.md](DECISIONS.md), 2026-11-21). Every prediction was stated in chat before its call. No font was touched; the TO font stayed open. No stage needed a save. The person acted only on the dialogs, with the mouse, and reported what the button showed.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1594 | names only, `/debug/moddir`: `QMessageBox`: `button`, `defaultButton` | both present; `button(which)` returns a `QAbstractButton` | as predicted: `button(which) -> QAbstractButton`, `defaultButton() -> QPushButton` |
| 1595 | names only: `QAbstractButton`, `QPushButton`: `setText`, `text` | `setText(text)` a method; `text` a property | as predicted: `setText(text)` documented; `text` public with no docstring |
| 1596 | `/debug/trydialogtimeout?how=slot&seconds=10&countdown=yes&go=yes`; no click | the No button counts down "No (10)" to "No (1)"; closes at 10 s ±0.5; 9 or 10 ticks; not Yes | as predicted: 10.0 s, 9 ticks, last label "No (1)", no error; the person saw the label change each second |
| 1597 | `seconds=20&countdown=yes`; the person clicks No early | No, about 5 s; the ticks stop at the click | No at 11.45 s (the click came later than predicted; nothing the test checks depends on it); 11 ticks, stopped; clicked button read as "No (9)" |
| 1598 | `seconds=20&countdown=yes`; the person clicks Yes | Yes; the countdown changes nothing | as predicted: Yes at 4.985 s, 4 ticks to "No (16)", no error |

Reading (one run each): a second `QTimer` owned by the dialog relabels its button visibly once a second while `exec_()` waits; the closing timer is unaffected, and a click before the end counts as usual. The clicked button's label reads correctly as the property `text` (the flaw of SC 1591, 1592). 3 of the probe's 10 runs were used.

### SD: self-closing dialogs and the `.notdef` notice live (2026-11-24, listener 0.203 / server 0.84, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

The live checks of listener 0.203 / server 0.83 (self-closing dialogs, the `.notdef` notice without a dialog) and server 0.84 (an empty `.notdef` in a font in progress left alone). A new session; no font open at the start; one font open throughout. Every prediction was stated in chat before its call or GUI step. The person acted only on the dialogs and in the Classes panel, and reported the dialogs and the OUTPUT panel by screenshot. No stage needed a save. Nothing was saved.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1599 | `fontlab_status` | 0.203 / 0.84, no `compatibility_note` | as predicted; no font open |
| 1600 | `create_font`, no family | `Unnamed Regular`; no `notdef_note`, no mention of `.notdef` | as predicted |
| 1601 | `get_current_font` | `notdef` `empty`, `font_mature` false, `noted_in_output_panel` false, "Say nothing about .notdef"; no `.notdef` line in OUTPUT | as predicted (0 of 52 letters) |
| 1602 | `check_notdef` | the same; the instruction begins "If the person asked about .notdef" | as predicted; OUTPUT for 1601–1602: only "reads: font info 1, .notdef check 2" |
| 1603 | `create_glyph sdc1` | created, layer `Regular`, no Unicode | as predicted |
| 1604 | `delete_glyph sdc1`; no answer | Yes/No, default No; the No button counts down; the text says what happens without an answer; closes at about 45 s; `not_answered_in_time`, nothing changed; one OUTPUT line | as predicted: the person's screenshot showed "No (10)" and "…closes by itself in 45 seconds and nothing is…"; OUTPUT "delete sdc1: not answered within 45 s, nothing deleted"; the call returned within the Code tab's 60 s. Seen: the Claude window partly covered the dialog ([WATCH-POINTS.md](WATCH-POINTS.md)) |
| 1604a | `list_glyphs` | `.notdef`, `sdc1` | as predicted |
| 1605 | `delete_glyph sdc1`; the person clicks No below "No (40)" | declined, expected behaviour, nothing changed | as predicted; OUTPUT "you answered No in FontLab, nothing deleted" |
| 1606 | `create_glyph sdc2` | created, layer `Regular`; 3 glyphs | as predicted |
| 1607 | `delete_glyph sdc1`; the person clicks Yes | deleted 3 → 2, marked `via_glyph` `sdc2`, no `save_question_note` | as predicted; OUTPUT "deleted after your Yes (verified, glyphs 3 -> 2)" |
| 1608 | `delete_glyph .notdef`; the person screenshots, then clicks No | its own warning (every font needs `.notdef` as glyph 0); default No, countdown; declined | as predicted: "This is the .notdef glyph. Every font needs one as glyph 0 … Deleting it leaves the font without one."; "No (25)"; OUTPUT "delete .notdef: you answered No in FontLab, nothing deleted" |
| 1609 | `create_glyph sdc3` | created, layer `Regular`; 3 glyphs | as predicted |
| 1609a | the person makes `sdcL` (Kerning Left: `sdc2`, `sdc3`) in the Classes panel | — | made; the panel shows `sdcL`, size 2 |
| 1610 | `get_kerning_groups sdcL` | `left`, `sdc2` `sdc3`, `confirmed` | as predicted, id 5116 |
| 1611 | `remove_kerning_group sdcL`, `pairs=delete`; no answer | the dialog names the group, side, members and that its entries are deleted; countdown; closes at about 45 s; `not_answered_in_time`, nothing changed; one OUTPUT line | as predicted: "(Kerning Left, 2 members: sdc2, sdc3)", "Its kerning entries are deleted with it.", "No Glyphbridge tool can bring a removed group back.", "No (33)"; OUTPUT "kerning group remove sdcL: not answered within 45 s, nothing removed" |
| 1611a | `get_kerning_groups sdcL` | unchanged | as predicted, id 5116 |
| 1612 | `create_glyph` `A`–`Z`, `a`–`z` (52 calls) | each created, layer `Regular`, its own codepoint assigned by FontLab; 55 glyphs; 52 OUTPUT lines | every reply as predicted. **OUTPUT not as predicted:** three lines, then "create: 49 more like this, all verified", the listener's documented folding of repeated lines ([topics/server-and-endpoints.md](topics/server-and-endpoints.md) §4); the prediction was wrong, not the code |
| 1613 | `get_current_font` (control: every letter, none drawn) | `letters_present` 52, `font_mature` false, not noted, "Say nothing" | as predicted (`letters_checked_for_outline` 52) |
| 1614 | `draw_polygon n` [[50,0],[450,0],[450,500],[50,500]] | `verified`, 1 shape, 1 contour, 4 nodes; width unchanged | as predicted; advance width 0 (a tool-made glyph's start) |
| 1615 | `get_current_font` | `font_mature` true, `noted_in_output_panel` true, the "may have been overlooked" instruction; one OUTPUT line | as predicted (`drawn_letter` `n`, `letters_checked_for_outline` 1, `already_noted` false); OUTPUT ".notdef is empty; … this font has every letter A-Z and a-z, so it may have been overlooked" |
| 1616 | `get_current_font` again | `already_noted` true, nothing noted, no second line | as predicted: "Mention .notdef again only if it is relevant"; no second line. The read summary after it said ".notdef check 2" for one call; perhaps the re-check of 1615's note is counted there (not tested) |
| 1617 | `finish_changes` | `changes_in_package` 58 (the font 1, glyphs 55, the delete 1, the drawing 1), if no app replaced the server | as predicted: 58, `uncertain` 0 |

Reading (one run each): both dialog tools close an unanswered dialog by themselves at 45 s with a visible countdown, before the Code tab's 60 s limit, and report `not_answered_in_time` with nothing changed; No and Yes within the time act as before; deleting `.notdef` gets its own text. An empty `.notdef` is not raised in a new font nor in one with every letter but none drawn; it is raised once, in chat and in OUTPUT, once a letter is drawn, then stays quiet. Not run: a font without `.notdef` (it needs a Yes to delete it). The SD font `Unnamed` (unsaved): `.notdef`, `sdc2`, `sdc3`, `A`–`Z`, `a`–`z` (`n` drawn), the class `sdcL`; nothing to keep.

### CL: the change log live (2026-11-24, listener 0.204 / server 0.85, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

The live checks of listener 0.204 / server 0.85 (the change log, both counts; [CHANGELOG.md](CHANGELOG.md)). The listener, Claude Desktop and the session were restarted before 1618. The SD font `Unnamed` (unsaved) stayed open and untouched; the tests used a new font, prefix `clg`. Every prediction was stated in chat before its call or step. The person restarted the listener (1625) and reported the OUTPUT panel by screenshot. No stage needed a save. Nothing was saved.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1618 | `fontlab_status` | 0.204 / 0.85, no `compatibility_note`; `changes_by_font` empty or all zero (a new listener run); nothing counted this session | versions as predicted; `changes_by_font` absent: the server leaves it out when the log has no totals (and also when `/changes` cannot be read, [WATCH-POINTS.md](WATCH-POINTS.md)) |
| 1619 | `create_font` (no family), `create_glyph clg1`, `set_glyph_width clg1 500` | `Unnamed1 Regular`, 2 fonts; `clg1` created, layer `Regular`, no Unicode; width 0 → 500, verified, no `width_rounded` | as predicted; `create_font` did not mark the font (no name given) |
| 1620 | `fontlab_status` | this session 3, uncertain 0; `changes_by_font` one row, `Unnamed1 Regular` 3, uncertain 0 | as predicted, with `changes_by_font_note` naming the listener's start time |
| 1621 | `finish_changes` | 3, uncertain 0, `change_record` `complete`, no `counts_disagree`, no `other_changes`; `fonts_changed` `Unnamed1 Regular` with 3; reminder | as predicted, except that `fonts_changed` lists names only, without counts (the prediction was wrong, not the code) |
| 1622 | `finish_changes` again (control) | 0, reminder null, no `other_changes` | as predicted; `change_record` `complete` |
| 1623 | PowerShell POST `/glyph/create` `{"name":"clg2"}`, header `X-Glyphbridge-Client: powershell-test`, no request ID | created, 2 → 3; one OUTPUT create line naming `powershell-test` | as predicted: "[powershell-test > Glyphbridge] … create clg2: created (verified, glyphs 2 -> 3)". Not predicted: the read summaries count `/changes` reads as "change log" (3 for 1620–1622, 1 for 1624) |
| 1624 | `finish_changes` | 0 in the package; `other_changes` `powershell-test`, `Unnamed1 Regular`, 1, with "may already be saved"; reminder; `complete` | as predicted |
| 1625 | the person restarts the listener; both fonts stay open | — | a new 0.204 run in OUTPUT |
| 1626 | `create_glyph clg3` | created in `Unnamed1 Regular`, 3 → 4, layer `Regular` | as predicted |
| 1627 | `finish_changes` | 1, `change_record` `incomplete` (the listener restart), reminder, no `other_changes` (1623 was in the old run's log) | as predicted: "FontLab's listener was restarted (its record starts at …). This server's own count is used where it is higher." |
| 1627a | the person reports "restarted everything"; which parts was not said | — | the step had named only Claude Desktop. Whether the listener was restarted too is not confirmed ([LESSONS.md](LESSONS.md)) |
| 1627b | `fontlab_status` (new session) | 0.204 / 0.85, no `compatibility_note`; nothing counted this session; `changes_by_font` one row, `Unnamed1 Regular` 1 | versions as predicted. **`changes_by_font` absent**: the listener's log had no totals (or `/changes` could not be read), most likely because the listener was restarted too |
| 1628 | `finish_changes` first | 0 in the package; `other_changes`: the earlier server process's 1 change (`clg3`) in `Unnamed1 Regular`, "may already be saved"; reminder once. Revised after 1627b, still before the run: if the listener was restarted, no `other_changes` and reminder null | **void:** 0, `save_reminder` null, no `other_changes`, `change_record` `complete`, matching the revised prediction. Its precondition (the listener still running) was probably not met, so it says nothing about an earlier server process's changes |
| 1629 | `finish_changes` again (control) | 0, reminder null, no `other_changes` | as predicted, `complete`. Because 1628 is void, this shows only that a second call counts nothing |
| 1630 | `create_glyph clg4` in `Unnamed1 Regular`; no `finish_changes` | created, 4 → 5, layer `Regular` | run in an earlier session; its reply is not recorded here. The listener logged 1 change in `Unnamed1 Regular` at 21:35:38 by `local-agent-mode` (seen in 1632–1633) |
| 1631 | the person fully quits Claude Desktop (tray too), reopens it and starts a new Claude Code session. **Only Claude Desktop is restarted:** FontLab and its listener keep running, and the listener is not restarted from the Scripting panel | — | done before 1632; the listener's run started at 21:28:01, before `clg4`, so the listener was not restarted (1632) |
| 1632 | `fontlab_status` | 0.204 / 0.85; nothing counted this session; `changes_by_font` `Unnamed1 Regular` 1 (`clg4`) | as predicted; no `compatibility_note`; `changes_by_font_note` names the listener's start, 21:28:01 |
| 1633 | `finish_changes` | 0 in the package; `other_changes` 1 change in `Unnamed1 Regular`, "may already be saved"; reminder once; `complete` | as predicted: `other_changes` `local-agent-mode`, `Unnamed1 Regular`, 1, uncertain 0, 21:35:38; "may already have been saved" in `other_changes_note`; `fonts_changed` `Unnamed1 Regular`. The `by` label was not predicted |
| 1634 | `finish_changes` again (control) | 0, reminder null, no `other_changes` | as predicted, `complete` |

Reading (one run each): the listener's log and the server's count agree on a package; the bookmark moves, so a second call counts nothing; a change from another client is named in `other_changes` and brings the reminder on its own; after a listener restart the record is called incomplete even though the restart fell between packages and nothing was lost, as rule 2 ("when in doubt, remind") intends: the server cannot know that. The CL font `Unnamed1` (unsaved): `.notdef`, `clg1` (width 500), `clg2`, `clg3`; nothing to keep. 1628 is void: the person was asked to restart Claude Desktop, reported "restarted everything", and the listener's log was empty afterwards; 1630–1634 repeat it with the restart named. After 1630 the CL font also holds `clg4`. 1632–1634 answer what 1628 could not: with only Claude Desktop restarted, a new server process finds the earlier process's change in the listener's log, names it in `other_changes` and brings the reminder once; a second call counts nothing. Not tested: a font that was really saved in between.

### CB: `changes_by_font` always answers, live (2026-11-24, listener 0.204 / server 0.86, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

The live check of server 0.86 (`changes_by_font` always answers; [CHANGELOG.md](CHANGELOG.md)). FontLab ran with two fonts open, the CL font `Unnamed1 Regular` in front; the session's server process was 0.86 from its start. Every prediction was stated in chat before its call or step; 1635's had two branches, because whether the listener had been restarted since 1634 was not known. The person restarted only the listener (1636) and reported the OUTPUT panel by screenshot. No stage needed a save. Nothing was saved.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1635 | `fontlab_status` | 0.204 / 0.86, no `compatibility_note`; nothing counted this session; `changes_by_font` either one row `Unnamed1 Regular` 1 (`clg4`, the listener run of 1632 still going) or `[]` with a note naming the listener's start (restarted since); never absent | the first branch: one row `Unnamed1 Regular` 1, uncertain 0; the note names the start 21:28:01 |
| 1636 | the person stops the listener (PowerShell `/shutdown`) and starts it again from the Scripting panel; FontLab with both fonts, Claude Desktop and the session keep running | a new 0.204 run in OUTPUT | as predicted: "Listener stopped." and a new 0.204 run; 1635 shows there as reads at 22:10:57 |
| 1637 | `fontlab_status` | 0.204 / 0.86; **`changes_by_font` `[]`**, the note naming the new start and saying earlier changes are not known (0.85 left the field out: 1618, 1627b) | as predicted: `[]`, "No change recorded since FontLab's listener started at 22:11:20; changes before that start are not known." |
| 1638 | `create_glyph cbf1` | created in `Unnamed1 Regular`, 5 → 6, layer `Regular`, no Unicode | as predicted; synced, `fontlab_changed_mark` called |
| 1639 | `fontlab_status` | this session 1, uncertain 0; `changes_by_font` one row `Unnamed1 Regular` 1, uncertain 0, the note naming 22:11:20 | as predicted |
| 1640 | `finish_changes` | 1, uncertain 0; `fonts_changed` `Unnamed1 Regular`; reminder; no `other_changes`; `change_record` `incomplete` (the listener restarted during this server process, as in 1627) | as predicted, with "FontLab's listener was restarted (its record starts at 22:11:20)" |

Reading (one run): after a listener restart with no change, `changes_by_font` answers `[]` with a note instead of being left out; after one change it shows the row. Not run live: `"unknown"` (an unreadable `/changes`), which cannot be caused without a code change; stub-tested only. The CL font `Unnamed1` (unsaved) now also holds `cbf1`; nothing to keep.

### WF: two wording fixes live (2026-11-24, listener 0.205 / server 0.87, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

The live check of listener 0.205 / server 0.87 (the underscore refusal's advice and `remove_component`'s single "nothing was changed"; [CHANGELOG.md](CHANGELOG.md)). Before 1641 the person restarted the listener (v0.205 in OUTPUT, by screenshot) and then Claude Desktop; FontLab and both fonts stayed open. The CL font `Unnamed1 Regular` was in front, prefix `cbf`. Every prediction was stated in chat before its call. No stage needed a save. Nothing was saved.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1641 | `fontlab_status` | listener 0.205, no `compatibility_note`; server 0.87 if Claude Desktop was restarted, 0.86 if not; `changes_by_font` `[]`, the note naming the new start | 0.205 / 0.87; `[]`, the start 22:34:16 |
| 1642 | `create_glyph cbfs`; `draw_polygon cbfs` (0,0)–(50,200), counterclockwise | created, 6 → 7, layer `Regular`, no Unicode; `verified`, 1 contour, 4 nodes, nothing rounded | as predicted |
| 1643 | `add_component cbf1`, list `[cbfs (0,0), cbf_x (0,0)]` | the server's refusal before any request, ending "Place such a glyph with the single form (component, x and y); that was seen live into an empty glyph, not yet beside existing content."; no OUTPUT line | as predicted, word for word |
| 1644 | the same list as a direct POST `/glyph/component` (curl, client `curl-test`) | 200, `placed: false`, `underscore_refused: true`, the reason ending "the single form (one call per glyph) placed such a glyph into an empty glyph in testing, not yet beside existing content: nothing was changed"; an OUTPUT line not predicted | as predicted; OUTPUT showed "[curl-test > Glyphbridge] … NOT DONE component cbf1 (2 components): components[1] 'cbf_x' has an underscore …" (seen in the screenshot of ED3 1655) |
| 1645 | `add_component cbf1`, single form, `cbfs` at (0, 0) | placed, `verified`, `placement` "empty layer", width unchanged | as predicted; width 0 |
| 1646 | `remove_component cbf1`, index 0, expected `clg1` at (0, 0) (the source there is `cbfs`) | refused, nothing changed: "Glyph 'cbf1': nothing was changed: entry 0 (index 0): element 0 is a component of 'cbfs', not 'clg1' (read the glyph again with get_glyph_outline)", "nothing was changed" once | as predicted. Not predicted: the server's `font_note` follows the reason with no full stop ("… get_glyph_outline) 2 fonts are open …"); the join is older than 0.87 |
| 1647 | `finish_changes` | 3, uncertain 0, `complete`, no `other_changes` (1644 was a refusal), `fonts_changed` `Unnamed1 Regular`, reminder | as predicted |

Reading (one run each): both copies of the underscore advice read as built; `remove_component`'s refusal says "nothing was changed" once. Not run: an underscore name placed with the single form beside existing content. The CL font `Unnamed1` (unsaved) now also holds `cbfs` (a 50 by 200 rectangle) and `cbf1` with one component of `cbfs`; nothing to keep.

### FN: a full stop before the font note, live (2026-11-24, listener 0.205 / server 0.88, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

The live check of server 0.88 ([CHANGELOG.md](CHANGELOG.md)). Before 1648 the person restarted only Claude Desktop; FontLab with both fonts and the listener kept running (the listener did not change). The CL font `Unnamed1 Regular` was in front. Every prediction was stated in chat before its call. Nothing was changed or saved.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1648 | `fontlab_status` | 0.205 / 0.88, no `compatibility_note`; `changes_by_font` one row `Unnamed1 Regular` 3, uncertain 0, the start 22:34:16 | as predicted |
| 1649 | `remove_component cbf1`, index 0, expected `clg1` at (0, 0), as in WF 1646 | refused, nothing changed; "… (read the glyph again with get_glyph_outline). 2 fonts are open in FontLab; …", a full stop where 1646 had none | as predicted, word for word |

Reading (one run): the font note now follows a refusal with a full stop. Not run live: a refusal that already ends with a full stop (stub test 22w4 only). `finish_changes` was not called: nothing was changed.

### ED3: adding a contour beside a cubic outline, by probe (2026-11-24, listener 0.205 / server 0.88, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

Research for P2.2 (an add-contour tool) with the existing gated probe `/debug/tryedit?stage=addcontour` (listener 0.151, unchanged); results in [topics/geometry.md](topics/geometry.md) "Editing existing outlines". The probe needs exactly one font open: before 1650 the person closed the SD font `Unnamed` without saving (gone); `fontlab_status` then read one font, `Unnamed1 Regular`. Nothing was restarted. Prefix `edp3_`. The probe calls went through curl (client `curl-ed3`). Every prediction was stated in chat before its call or step. No stage needed a save. Nothing was saved.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1650 | `create_glyph edp3_a`; `draw_path edp3_a`, a circle of radius 200 around (200, 200), 4 smooth points, counterclockwise | created, 7 → 8, layer `Regular`; `verified`, `nodes_match`, 1 contour of 12 nodes, nothing rounded | as predicted |
| 1651 | `/debug/tryedit?stage=addcontour&name=edp3_a&go=yes` | the fixed square (600–650) added as contour 1; the circle unchanged node by node, handles and smooth flags included; `mismatches` empty; glyph count 8; no side effect; synced; marked; call 1 of the run | as predicted; the probe's margins after it still read rsb −400 (the nodes give −650) |
| 1652 | `get_glyph_outline edp3_a` | both contours as built; `unverified` (stale sidebearings); `inkBox()` current, top 650 | as predicted: ink width 400 against the nodes' 650; `inkBox()` 0–650 |
| 1653 | control: `create_glyph edp3_b` (8 → 9), `draw_polygon` (100, 100)–(500, 500), then the probe | `verified`; the square added after the first, no mismatches, glyph count 9, no side effect, synced, marked, call 2 (as ED2 973) | as predicted; margins after it rsb −500 (the nodes give −650) |
| 1654 | `finish_changes` | 4 (two creates, two drawings), uncertain 0, `complete`; the probe edits not in the change log; `other_changes` the earlier 0.87 process's 3 (WF); `fonts_changed` `Unnamed1 Regular`; reminder | as predicted: `other_changes` `local-agent-mode`, 3, 22:34:59–22:35:18; no `curl-ed3` entry |
| 1655 | the person opened `edp3_a` and pressed Edit > Undo once (screenshot) | the added square stays (as `move_nodes`, 1023) | as predicted: Undo greyed out. Seen as well: the glyph panel read LSB 0, RSB −650 (caught up after the glyph was opened) |
| 1656 | `get_glyph_outline edp3_a` | `verified`, both contours unchanged, ink width 650, rsb −650 | as predicted |

Reading (one run each): `shape.shapeData.addContour` leaves an existing cubic contour exactly as it was, smooth flags included; FontLab's sidebearings lag after the add until a GUI event (here opening the glyph), as in ED2; Edit > Undo offers nothing; the probe's edits mark the font but are not in the listener's change log (debug routes). Not tested: a curved or open contour added (the probe adds only its fixed square), a shape with its own transform, several shapes, components, Power Brush. The CL font `Unnamed1` (unsaved) now also holds `edp3_a` (circle and square) and `edp3_b` (two squares); nothing to keep.

### ED4: adding curved and open contours, by probe (2026-11-24, listener 0.206 / server 0.88, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

Research for P2.2 (the add-contour tool, the user's choice B: a probe before the build) with `/debug/tryedit?stage=addcontour&kind=…` (listener 0.206, [CHANGELOG.md](CHANGELOG.md)); results in [topics/geometry.md](topics/geometry.md) "Editing existing outlines". Before 1657 the person restarted only the listener (new code); Claude Desktop and FontLab kept running. One font was open, the CL font `Unnamed1`. Prefix `edp4_`. The probe calls went through curl (client `curl-ed4`). Every prediction was stated in chat before its call or step. No stage needed a save. Nothing was saved.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1657 | `fontlab_status` | listener 0.206, server 0.88, one font `Unnamed1 Regular` | as predicted (the reply holds no glyph count); not predicted: the server counted the 4 ED3 changes, the listener's record empty since its start at 23:36:32 |
| 1658 | `create_glyph edp4_a`; `draw_path` a circle of radius 200 around (200, 200), 4 smooth points | created, 9 → 10, layer `Regular`; `verified`, 12 nodes, nothing rounded | as predicted; left 0, right −400, advance 0 |
| 1659 | probe `kind=cubic` on `edp4_a` | the circle of radius 100 around (700, 300) added last, its 12 nodes, handles and smooth flags as built; the first circle unchanged; no mismatch, no side effect; glyph count 10; synced; marked; call 1; the sidebearings still left 0 / right −400 | as predicted |
| 1660 | probe `kind=open` on `edp4_a` | the arch (105, 104)–(398, 104), handles (105, 280), (398, 255), added last with `closed` false; both circles unchanged; call 2; the sidebearings still left 0 / right −400 | as predicted except the sidebearings: right −800, the value after 1659, caught up between the calls with no GUI event made by the agent (cause unknown); the arch stays within 0–400, so this call could not show a lag of its own |
| 1661 | `create_glyph edp4_b`; `draw_path` a square (200, 0)–(300, 100) | created, 10 → 11; `verified`, 4 nodes, left 200, right −300 | as predicted |
| 1662 | probe `kind=open` on `edp4_b` | the arch added last, exact; the square unchanged; call 3; the sidebearings still left 200 / right −300 (the nodes give 105 / −398) | as predicted |
| 1663 | control: `create_glyph edp4_c` (11 → 12), the same circle as 1658, then probe `kind=square` (default) | the square (600–650) added last; the circle unchanged; call 4; the sidebearings still left 0 / right −400 (the nodes give −650) | as predicted |
| 1664 | the person opened FontLab's Edit menu (screenshot) | Undo greyed out (as ED3 1655) | as predicted: Undo and Redo greyed out |

Afterwards (no number, nothing predicted): `finish_changes` counted 6 (three creates, three drawings; the probe's edits are not in the change log), `change_record` `incomplete` (the listener restart), the reminder shown.

Reading (one run each): `shape.shapeData.addContour` adds a closed cubic contour and an open contour to the existing shape exactly as built, beside a straight and a cubic outline, and leaves every old node, kind and smooth flag as it was; FontLab's sidebearings lagged after the add (1662, 1663) and once had caught up before the next call (1660); Edit > Undo offered nothing. Not tested: a shape with its own transform, several shapes, components, Power Brush, other masters. The CL font `Unnamed1` (unsaved) now also holds `edp4_a` (two circles and the arch), `edp4_b` (square and arch), `edp4_c` (circle and square); nothing to keep.

### AD: `add_contours` live (2026-11-25, listener 0.207 / server 0.89, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

The first live checks of `add_contours` (P2.2; design in [DECISIONS.md](DECISIONS.md), 2026-11-24). Before the session the person restarted the listener and Claude Desktop ("probably", the user's words); `fontlab_status` read listener 0.207 started at 00:17:38 with no change recorded, and server 0.89, so both ran the new code; FontLab kept running. A new Claude Code session. One font was open, the CL font `Unnamed1`. Prefix `adc1_`. Every prediction was stated in chat before its call or step, except where marked. No stage needed a save. Nothing was saved. One run each, one master.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1665 | `create_glyph adc1_o`; `draw_path` a square (100, 0)–(500, 600), counterclockwise | `verified`, 4 nodes, left 100, width W | as predicted, W = 0 (stated before 1666: right −500) |
| 1666 | `add_contours adc1_o`, `expected_contours` 1, a clockwise counter (200, 100)–(400, 500) | `added`, `verified`, `nodes_match`, `new_contour_indices` [1], nothing rounded; left 100, right −500, ink width 400; FontLab's values current (the counter is inside the old box); `undo_note`; one OUTPUT line | as predicted; `contour_sizes` [4] lists the new contour only (not said in the reply) |
| 1667 | `get_glyph_outline adc1_o` | `verified`, 2 contours, contour 0 counterclockwise, contour 1 clockwise | as predicted; FontLab's ink box 0–600 agrees. The person's screenshot: the grid thumbnail shows the hole unfilled, width 0; OUTPUT lines for the create, draw, add and read |
| 1668 | `create_glyph adc1_c`; `draw_path` a square (100, 0)–(300, 200) | `verified`, left 100, right −300, width 0 | as predicted |
| 1669 | `add_contours adc1_c`, a counterclockwise circle of radius 100 around (500, 100), 4 smooth points | `added`, `verified`, `nodes_match`, [1]; left 100, right −600, ink width 500; FontLab's values most likely lagging (right −300, `person_note`), current named as a variant (1660) | as predicted except the lag: FontLab's values current (right −600), no `person_note` |
| 1670 | `get_glyph_outline adc1_c` | `verified` if FontLab caught up: 2 contours, 16 nodes, contour 1 cubic and counterclockwise, ink box x 100–600, y 0–200 | as predicted, `verified`. Afterwards the person opened the glyph (screenshot): LSB 100, RSB −600, the circle's nodes as sent |
| 1671 | `create_glyph adc1_a`; `draw_path` the same square | `verified`, left 100, right −300 | as predicted |
| 1672 | `add_contours adc1_a`, an open arch (400, 0)–(700, 0), handles (400, 200), (700, 200) | `added`, `verified`, [1]; left 100, right −700, ink width 600; the open-contour instruction; FontLab's values current | as predicted (`open_contours_note` and the export warning in `agent_instruction`) |
| 1673 | `get_glyph_outline adc1_a` | `verified`, 2 contours, 8 nodes; contour 1 `closed` false, no direction, path without Z; ink box x 100–700, y 0–200 | as predicted. The person opened the glyph (screenshot): the arch unfilled, LSB 100, RSB −700 |
| 1674 | `create_glyph adc1_t`; `draw_path` the same square | `verified`, left 100, right −300 | as predicted |
| 1675 | `add_contours adc1_t`, two contours in one call: a clockwise counter (150, 50)–(250, 150), then a counterclockwise square (400, 0)–(500, 100) | `added`, `verified`, `contours_added` 2, [1, 2], `contour_sizes` [4, 4], `contours_now` 3; left 100, right −500, ink width 400; FontLab's values current; no open-contour note | as predicted except the lag: FontLab's values lagged (right −300, `fontlab_sidebearings_current` false, `person_note` given) |
| 1676 | `get_glyph_outline adc1_t` | before 1675: `verified`; revised after 1675 (written after the 1675 result): `unverified` while FontLab lags | `unverified`: box width 400 against FontLab's ink width 200; the nodes exact, 3 contours, 12 nodes, the counter clockwise, the square counterclockwise; the reply's top-level left, right, ink width are FontLab's lagging values (100, −300, 200) |
| — | the person opened `adc1_t` (screenshot) | FontLab shows LSB 100, RSB −500 (opening ended the lag in ED3) | as predicted |
| 1677 | `get_glyph_outline adc1_t` | `verified`, left 100, right −500, ink width 400 | as predicted |
| 1678 | `add_contours adc1_t`, `expected_contours` 1 (the glyph holds 3), a small square | refused, "holds 3 contour(s), not the expected 1 … nothing was added"; no mark; an OUTPUT refusal line; no change-log entry | refused as predicted, as a tool error (a separate `contours_found` field not visible); the text says "nothing was added" twice. The person's screenshot: OUTPUT `NOT DONE add contours adc1_t (1 contour): the glyph holds 3 contour(s), not the expected 1 …` |
| 1679 | `get_glyph_outline adc1_t` (control) | unchanged from 1677 | as predicted, node for node |
| 1680 | the person opened FontLab's Edit menu with `adc1_t` in front, nothing clicked (screenshot) | Undo greyed out (as ED3 1655, ED4 1664) | as predicted: Undo and Redo greyed out |

Afterwards (predicted before the call): `finish_changes` counted 12 (four creates, four drawings, four adds; the refusal of 1678 not counted), uncertain 0, `change_record` `complete`, no `other_changes`, `fonts_changed` `Unnamed1 Regular`; as predicted. The reminder was shown.

Reading (one run each): `add_contours` adds closed straight, closed cubic and open contours, one or two per call, after the existing ones, exactly as sent, and leaves the old contour unchanged; the stale count is refused before any change; Edit > Undo offers nothing. FontLab's own sidebearings were current right after the add in 1669 and 1672 and lagged in 1675; opening the glyph ended that lag. The hypothesis stated after 1670, that the product route's sync call prevents the lag, was contradicted by 1675 and dropped. Wording findings, no change made: `contour_sizes` lists only the new contours; `get_glyph_outline` gives FontLab's lagging values without saying they lag after an edit; the refusal says "nothing was added" twice. Not tested: several shapes (planned 1681–1684; run as AD2 1681–1685, below), a component, a Power Brush shape, an element transform, several fonts. The CL font `Unnamed1` (unsaved) now also holds `adc1_o`, `adc1_c`, `adc1_a`, `adc1_t`; nothing to keep.

### AD2: `add_contours` and two shapes (2026-11-25, listener 0.207 / server 0.89, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

The last planned live check of `add_contours` (P2.2): the several-shapes refusal. No restart: `fontlab_status` read listener 0.207 and server 0.89, and the 12 changes of AD recorded by the same listener run, so the listener, FontLab and Claude Desktop had kept running since AD. A later Claude Code session. One font was open, the CL font `Unnamed1`. Prefix `adc1_`. Every prediction was stated in chat before its call or step. No stage needed a save. Nothing was saved. One run, one master.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1681 | `create_glyph adc1_s`; `draw_path` a counterclockwise square (100, 0)–(300, 200) | created, no Unicode, `layer_created`; `verified`, 4 nodes, left 100, right −300, width 0 | as predicted |
| 1682 | the person, in FontLab's GUI: Element > New > Element (Ctrl+Alt+Shift+S), then a rectangle with the Rectangle tool to the right of the square (screenshots) | a second element, not a second contour (1022a: a rectangle drawn without a new element joins the same shape) | as predicted: LAYERS & MASTERS `Regular` "2 elements"; ELEMENTS two rows, the new element listed first; transform bar X 0, Y 0, 100 %, 0°; FontLab's RSB −499 |
| 1683 | `get_glyph_outline adc1_s` | `verified`, 2 elements, 2 contours, 8 nodes, the square as drawn, the rectangle about x 336–499, y 73–148 (from the ruler); left 100, right −499, ink width about 399; element order not predicted | as predicted: 2 elements, both `ShapeContours`, identity; the rectangle (341, 73)–(499, 148); ink width 399. Element 0 is the square, element 1 the rectangle: the reverse of the ELEMENTS panel's order |
| 1684 | `add_contours adc1_s`, `expected_contours` 2 (the true count, so the shape check is the one tested), a counterclockwise square (600, 0)–(700, 100) | refused, several shapes (2), nothing added; an OUTPUT refusal line; no change-log entry | refused as predicted, as a tool error: "the glyph has 2 shapes; add_contours edits a glyph with exactly one plain shape (several shapes are not supported yet)"; the text says "nothing was added" twice, as in 1678. The OUTPUT line was not seen |
| 1685 | `get_glyph_outline adc1_s` (control, added in chat before 1684) | unchanged from 1683 | as predicted, node for node |

Afterwards (predicted before the call): `finish_changes` counted 2 (the create and the draw of `adc1_s`; the refusal and the person's GUI rectangle not counted), uncertain 0, `change_record` `complete`, no `other_changes`, `fonts_changed` `Unnamed1 Regular`; as predicted. The reminder was shown.

Reading (one run): `add_contours` refuses a glyph with two plain shapes before any change, with the true contour count passed; the glyph stays unchanged. FontLab's ELEMENTS panel lists elements in the reverse of the API's shape order. Not tested: a component, a Power Brush shape, an element transform, several fonts; the OUTPUT line of 1684. The CL font `Unnamed1` (unsaved) now also holds `adc1_s`; nothing to keep.

### WX: server 0.90's wording fixes live (2026-11-25, listener 0.207 / server 0.90, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

The first live checks of server 0.90 ([CHANGELOG.md](CHANGELOG.md)): one "nothing was …" per refusal, `new_contour_sizes`, `computed_from_nodes`. No restart in this session: `fontlab_status` read server 0.90 and listener 0.207, and the 14 changes of AD and AD2 recorded by the same listener run. A new Claude Code session, so the 0.90 tool descriptions were loaded. One font was open, the CL font `Unnamed1`. Prefix `wx1_`. Every prediction was stated in chat before its call. No stage needed a save. Nothing was saved. One run, one master.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1686 | `add_contours adc1_s` (2 shapes, AD2), `expected_contours` 2, a counterclockwise square (600, 0)–(700, 100) | refused; "nothing was added" once, at the front (twice in 1684) | as predicted: "Glyph 'adc1_s': nothing was added: the glyph has 2 shapes; add_contours edits a glyph with exactly one plain shape (several shapes are not supported yet)" |
| 1687 | `get_glyph_outline adc1_s` (control) | unchanged from 1683 / 1685, 2 elements, 8 nodes | as predicted, node for node; `verified` |
| 1688 | `move_nodes adc1_s`, contour 0 node 1 from (300, 0) to (310, 0) | refused, several shapes; "nothing was moved" once, at the front | as predicted: "Glyph 'adc1_s': nothing was moved: the glyph has 2 shapes; move_nodes edits a glyph with exactly one plain shape (several shapes are not supported yet)" |
| 1689 | `create_glyph wx1_a`; `draw_path` a counterclockwise square (100, 0)–(300, 200) | created, `layer_created`; `verified`, 4 nodes, left 100, right −300 | as predicted; 17 → 18 glyphs, no Unicode; the `draw_path` reply keeps `contour_sizes` [4] |
| 1690 | `add_contours wx1_a`, `expected_contours` 1, a counterclockwise square (400, 0)–(500, 100) | added, `verified`; `new_contour_sizes` [4], no `contour_sizes`; `new_contour_indices` [1], `contours_now` 2 | as predicted; left 100, right −500, ink width 400 computed; FontLab's own values lagged (`fontlab_sidebearings` right −300, `fontlab_sidebearings_current` false, `person_note`) |
| 1691 | `get_glyph_outline wx1_a` | (narrowed after 1690 showed the lag, before this call) `unverified`, FontLab's values at the top (left 100, right −300, ink width 200); `computed_from_nodes` left 100, right −500, ink width 400; `outline_lag_note` and the lag instruction | as predicted: reason "the nodes' bounding box does not match the modern left sidebearing and ink width" (`width_ok` false, the y extent agreed); the nodes exact. Before the narrowing, the prediction left open whether the lag would appear (one run in three in AD) |
| 1692 | `add_contours wx1_a`, `expected_contours` 1 (stale: the glyph holds 2), a square (600, 0)–(700, 100) | refused, stale count; "nothing was added" once, at the front | as predicted: "Glyph 'wx1_a': nothing was added: the glyph holds 2 contour(s), not the expected 1: it may have changed since it was read; read it again with get_glyph_outline" |
| 1693 | `get_glyph_outline wx1_a` (control) | unchanged from 1691 | nodes unchanged, as predicted; **the status was not**: `verified`, left 100, right −500, ink width 400, no `computed_from_nodes` or `outline_lag_note`. FontLab's values had caught up between 1691 and 1693 (the time between them not measured; the person was not asked whether they touched FontLab) |

Afterwards (predicted before the call): `finish_changes` counted 3 (the create, the draw, the add; the refusals not counted), as predicted; uncertain 0, `change_record` `complete`, `fonts_changed` `Unnamed1 Regular`. Not predicted: `other_changes` listed the 14 changes of AD and AD2 (`local-agent-mode`, an earlier session). The reminder was shown.

Reading (one run): the refusals of `add_contours` (several shapes, a stale count) and `move_nodes` (several shapes) say "nothing was added / moved" once, at the front; the `add_contours` reply names its list `new_contour_sizes`; `get_glyph_outline` on a lagging glyph keeps FontLab's values at the top and adds `computed_from_nodes` and `outline_lag_note`, and once FontLab caught up the extras were gone. FontLab's lag after an add ended by itself this time, with no glyph opened (in AD 1675 opening the glyph ended it). Not tested live: the component tools' refusal wording; the lag case on a curved contour; the OUTPUT lines. The CL font `Unnamed1` (unsaved) now also holds `wx1_a`; nothing to keep.

### ED5: removing contours, by probe (2026-11-25, listener 0.207 / server 0.90, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

Research for P2.2 (the remove-contour tool, the user's choice A of 2026-11-25) with `/debug/tryedit?stage=removecontour&contour=C` (listener 0.151, unchanged in 0.207; ED2 976 had removed one straight contour); results in [topics/geometry.md](topics/geometry.md) "Editing existing outlines". No restart: the listener, Claude Desktop and FontLab kept running from WX. One font was open, the CL font `Unnamed1`. Prefix `edp5_`. The probe calls went through a Python standard-library request (client `curl-ed5`); the glyphs were made with the product tools. Each test glyph held three contours from one `draw_path`: c0 a straight square (100, 0)–(400, 300), c1 the probe's cubic circle around (700, 300), radius 100, 4 smooth points, c2 the open arch (105, 104)–(398, 104), handles (105, 280), (398, 255); advance 0. Every prediction was stated in chat before its call or step. No stage needed a save. Nothing was saved. One run each, one master.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1694 | `fontlab_status` | listener 0.207, server 0.90, one font | as predicted, `Unnamed1 Regular`; not predicted: the server counted 3 changes (WX), the listener's record 17 for the font since its start |
| 1695 | `create_glyph edp5_a`; `draw_path` c0, c1, c2 | created, layer `Regular`; `verified`, 20 nodes, `closed` [true, true, false], nothing rounded, left 100, right −800 | as predicted; 18 → 19 glyphs, `contour_sizes` [4, 12, 4] |
| 1696 | probe: remove contour 1 (the circle) of `edp5_a` | the square, then the arch, unchanged; no mismatch, no side effect, `edited` true; glyph count 19; marked; call 1 | as predicted: node for node; synced; marked. The probe's own reading after the removal gave FontLab's sidebearings as before (100 / −800), the nodes giving 100 / −400: a lag |
| 1697 | `get_glyph_outline edp5_a` | 2 contours; the nodes give left 100, right −400; FontLab current (as ED2 977), so `verified` (low confidence) | as predicted: `verified`, 100 / −400, ink width 300, FontLab's ink box agreeing. FontLab had caught up between 1696 and 1697 with no GUI event made by the agent (as ED4 1660, WX 1693) |
| 1698 | probe: remove contour 1 (the arch) of `edp5_a` | the square alone, unchanged; margins stay 100 / −400 (the ink box does not change: a control for 1697); call 2 | as predicted |
| 1699 | probe: remove contour 0 (the last) of `edp5_a` | 0 contours, one empty shape left (`shapes` 1), no side effect, `edited` true; call 3 (low confidence on the shape) | as predicted: 0 contours and 0 nodes, `shapes` 1. Not predicted: FontLab's margins still read 100 / −400 with no ink |
| 1700 | `get_glyph_outline edp5_a` | an empty outline, 0 contours, no error | as predicted: `empty` true, "This glyph has no contours of its own."; the empty shape is not mentioned |
| 1701 | `create_glyph edp5_b`; `draw_path` c0, c1, c2 | as 1695 | as predicted; 19 → 20 glyphs |
| 1702 | probe: remove contour 0 (the square) of `edp5_b` | the circle, then the arch, unchanged; no mismatch, no side effect; glyph count 20; call 4; the nodes give left 105, right −800 | as predicted: node for node, smooth flags and `closed` false included; FontLab's own left lagged at 100 in the probe's reading |
| 1703 | the person opened FontLab's Edit menu with `edp5_b` in front (screenshot), nothing clicked | Undo greyed out (as ED3 1655, ED4 1664, AD 1680) | as predicted: Undo and Redo greyed out. Seen besides: the info box read 105 / −800 (FontLab had caught up); the ELEMENTS panel listed one element with two contours, "12/4" and "4/2"; the OUTPUT panel listed each probe call as "probe /debug/tryedit (go=yes): answered" |

Afterwards (predicted before the call): `finish_changes` counted 4 (two creates, two drawings; the probe's edits are not in the change log), as predicted; uncertain 0, `change_record` `complete`, `fonts_changed` `Unnamed1 Regular`. The reminder was shown.

Reading (one run each): `shape.shapeData.removeContour(<contour of layer.getContours()>)` removes that contour, first, middle or last, straight, cubic or open; the remaining contours keep their nodes, kinds, smooth and `closed` flags and order; the glyph count does not change, nor the shape count while a contour remains; the change syncs and marks. FontLab's own sidebearings lag right after a removal that changes the ink box (1696, 1702) and caught up by themselves before the next call or the screenshot, so ED2 977's "no lag after a remove" was one case only. Removing the last contour leaves one empty shape right after the call (1699, the probe's state read before its sync), which the sync then removes in the same request (corrected after ED7 1715, 1717); `get_glyph_outline` reports the glyph as empty (1700). Not tested: Edit > Undo beyond the menu; several shapes, components, Power Brush, an element transform; several fonts. The CL font `Unnamed1` (unsaved) now also holds `edp5_a` (empty; a square since ED6 1705) and `edp5_b` (the circle and the arch); nothing to keep.

### ED6: the empty shape after the last contour, by probe (2026-11-25, listener 0.208 / server 0.90, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

Research for the design of `remove_contours` (the user's choice C: a call that removes every contour also removes the empty shape it leaves, ED5 1699) with listener 0.208's `/debug/tryedit?stage=removeshape` ([CHANGELOG.md](CHANGELOG.md)) and the read-only `/debug/trylayer?stage=state`. Before 1704 the person restarted only the listener (new code); Claude Desktop and FontLab kept running from ED5. One font was open, the CL font `Unnamed1`. Prefixes `edp5_` (ED5's glyph) and `edp6_`. The probe calls went through a Python standard-library request (client `curl-ed6`). Every prediction was stated in chat before its call. Steps 1706–1712 replaced the planned ones after 1705 failed (stated in chat before 1706), and the series stopped at 1712 when its remaining pairs could no longer separate anything (stated in chat). No stage needed a save. Nothing was saved. One run each, one master.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1704 | `fontlab_status` | listener 0.208, server 0.90, one font, `changes_by_font` `[]` | as predicted (the listener's record since 13:21:25). Seen before, on the person's screenshot after the restart: the grid drew `edp5_a` with FontLab's grey placeholder "a" |
| 1705 | `draw_path edp5_a`, a square (100, 0)–(300, 200) | refused, "not KNOWN to be empty": the empty shape of 1699 counts as one shape | **failed**: drawn, `verified`, 1 shape, 4 nodes, synced, marked. The empty shape was already gone (otherwise 2 shapes or a refusal); the theory that it stays was dropped |
| 1706 | `create_glyph edp6_a`; `draw_path` the same square | created, 20 → 21; `verified`, 4 nodes, 1 shape | as predicted |
| 1707 | probe `removecontour` 0 of `edp6_a` (13:22:32 in the OUTPUT panel) | 0 contours, `shapes` 1; call 1 | as predicted: `state_after` 1 shape, 0 nodes; synced, marked |
| 1708 | `/debug/trylayer?name=edp6_a&stage=state` (read-only) | the modern layer reads 1 shape, 0 nodes | the wrong instrument: it reports no modern shape count; its legacy view read 0 shapes, 0 contours, 0 nodes |
| 1709 | probe `removeshape` on `edp6_a` (13:22:42) | `shapes_before` 1, `shapes_after` 0, `edited`, marked; call 2 | **failed**: refused, "the glyph has 0 shapes … nothing was touched" (counted, call 2). The shape had gone between 1707 and 1709 with no edit |
| 1710 | `create_glyph edp6_b`; `draw_path` the same square | created, 21 → 22; `verified` | as predicted |
| 1711 | probe `removecontour` 0 of `edp6_b` (13:23:44.10 by the agent's clock) | 0 contours, `shapes` 1; call 3 | as predicted |
| 1712 | probe `removeshape` on `edp6_b` at once (13:23:44.28), nothing in between | `shapes_before` 1, then removed; call 4 | **failed**: `shapes_before` 0, refused, nothing touched. Ruled out: the legacy read of 1708 and "a while later"; left: the probe's sync or mark, or FontLab's event loop right after the request |

No `finish_changes` at the end of ED6; its 5 changes (the drawing into `edp5_a`, two creates, two drawings) were counted with ED7's.

Reading (one run each): the empty shape that removing the last contour leaves is gone by the next request, 0.18 s later with nothing in between (1712), also 10 s later (1709); the legacy view never shows it (1708); `draw_path` draws into such a glyph (1705). The probe stage `removeshape` never found a shape to remove. The CL font `Unnamed1` (unsaved) now also holds `edp6_a` and `edp6_b`, both empty; nothing to keep.

### ED7: the sync removes the empty shape, by probe (2026-11-25, listener 0.209 / server 0.90, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

Research for the same question with listener 0.209's `state_after_sync` (read after the sync and the changed mark) and `&mark=no` (the sync without the mark) ([CHANGELOG.md](CHANGELOG.md)). Before 1713 the person restarted only the listener (new code); Claude Desktop and FontLab kept running. One font was open, the CL font `Unnamed1`. Prefix `edp7_`. Client `curl-ed6` for the probe calls. Each glyph got the square (100, 0)–(300, 200) from one `draw_path`. Every prediction was stated in chat before its call. The person did not touch FontLab during the run. No stage needed a save. Nothing was saved. One run each, one master.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1713 | `fontlab_status` | listener 0.209, server 0.90, one font, `changes_by_font` `[]` | as predicted (the listener's record since 13:27:57) |
| 1714 | `create_glyph edp7_a`; `draw_path` the square | created, 22 → 23; `verified`, 1 shape | as predicted |
| 1715 | probe `removecontour` 0 of `edp7_a`, default mark | `state_after` 1 shape; `state_after_sync` 0 (the sync or the mark removes it; the alternative, FontLab's event loop after the request, would read 1); synced, marked; call 1 | as predicted: `state_after` 1 shape, 0 nodes; `state_after_sync` 0 shapes; synced; marked |
| 1716 | `create_glyph edp7_b`; `draw_path` the square | created, 23 → 24; `verified` | as predicted |
| 1717 | probe `removecontour` 0 of `edp7_b`, `mark=no` | `state_after` 1; `state_after_sync` 0 (the sync alone); the mark skipped; call 2 | as predicted: 1, then 0 shapes; synced; `fontlab_changed_mark` "skipped by mark=no (research)" |
| 1718 | control: `create_glyph edp7_c`; `draw_path` the square and a second square (400, 0)–(500, 100) | created, 24 → 25; `verified`, 8 nodes | as predicted |
| 1719 | probe `removecontour` 0 of `edp7_c` (the first square) | `state_after` and `state_after_sync` both 1 shape, 4 nodes (the sync keeps a shape that still holds a contour); `edited`, marked; call 3 | as predicted; the second square unchanged |

Afterwards (predicted before the call): `finish_changes` counted 11 (ED6's 5 and ED7's 6: three creates, three drawings), `change_record` `incomplete` (the listener restarted at 13:27:57; the server's own count used), as predicted. The reminder was shown.

Reading (one run each): FontLab's sync, `Update(<flGlyph>)`, which every Glyphbridge write makes, removes a shape left with no contour, inside the same request (1715, 1717); it keeps a shape that still holds a contour (1719). So a write that removes the last contour leaves a glyph with no shape once synced, and `draw_path` draws into it (ED6 1705). Not tested: a glyph whose sync is not confirmed; several shapes; components; Power Brush; several fonts. The CL font `Unnamed1` (unsaved) now also holds `edp7_a`, `edp7_b` (both empty) and `edp7_c` (one square); nothing to keep.

### IL: `set_glyph_width` right after a draw, for checklist 44 (2026-11-25, listener 0.210 / server 0.91, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

One try at the state "wrapper without an active layer although the layer exists" ([FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §9, "Layer guard's own path"), by a different route: a width write straight after a draw, the moment named in the listener's comment on `_ensure_modern_layer`. An earlier Codex session the same day read `fontlab_status` and stopped before any write, because the tools cannot show whether a layer is inactive; the refusal text itself would show it. No restart before 1720; the listener's record ran from 13:49:40. One font was open, the CL font `Unnamed1`. Prefix `iw44`. Every prediction was stated in chat before its call. The person did not touch FontLab during the run. No stage needed a save. Nothing was saved. One run, one master.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1720 | `fontlab_status` | listener 0.210, server 0.91, one font | as predicted; `changes_by_font` `[]` |
| 1721 | `create_glyph iw44a` | created, `layer_created`, no Unicode, `font_modified` | as predicted: 25 → 26, layer `Regular` |
| 1722 | `get_glyph_width iw44a` | a whole number from the modern layer, 0 or 500 (no single number stated) | 0, `width_source` modern |
| 1723 | `draw_polygon iw44a`, (100, 0)–(300, 400) | `verified`, 1 shape, 4 nodes, no `layer_created`, width 0, left 100 | as predicted; synced |
| 1724 | `set_glyph_width iw44a 600` at once | most likely set (inconclusive); the target case a refusal naming an existing layer that is not active, width 0 | set: 0 → 600, route modern, `outline_untouched`; the state did not occur |
| 1725 | `get_glyph_width iw44a` | 600, modern, no disagreement | as predicted |

Afterwards: `finish_changes` counted 3 (a create, a drawing, a width), `change_record` `complete`; the reminder was shown.

Reading (one run): the state did not occur. The refusal needs the legacy view to call the glyph empty, and every tool write syncs at once (`synced: true` after 1723), so after a tool draw the legacy view already sees the nodes. Checklist 44 stays stub-only. Not tested: a glyph drawn in FontLab's editor, a multi-master font. The CL font `Unnamed1` (unsaved) now also holds `iw44a` (one rectangle, width 600); nothing to keep.

### SP: empty `space` in another imported font (2026-11-25, listener 0.210 / server 0.91, FontLab 8.9.5 in Demo mode, through Codex)

One read-only run in Times New Roman Regular, with two fonts open. Prediction (Codex's; that it was stated in chat before the read is not confirmed, so treat it as written after the run): `space` exists and has one `Regular` layer with zero contours and nodes. 1726: `get_glyph_outline("space")` returned `empty: true`, 0 contours and 0 nodes; FontLab's Layers & Masters panel showed one `Regular` layer (screenshot). The prediction held. 1727: the final `fontlab_status` still showed Times New Roman Regular in front, and the only recorded changes remained the pre-existing 3 in the other font (`Unnamed1 Regular`). Nothing was changed or saved. This adds one imported-font example; checklist row 16 remains open for other fonts.

### RX: `remove_contours` live (2026-11-25, listener 0.210 / server 0.91, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

The first live checks of `remove_contours` (P2.2; design in [DECISIONS.md](DECISIONS.md), 2026-11-25). No restart before the run: `fontlab_status` read the new versions. One font was open, the CL font `Unnamed1`. Two rounds: RX 1728–1737 (prefix `rcx1_`) and RX2 1738–1752 (prefix `rcx2_`). Every prediction was stated in chat before its call. No stage needed a save. Nothing was saved. One run each, one master, straight squares only.

**RX 1728–1737.** The person clicked the buttons asked for, but afterwards could not tie a Yes to a test number: the agent had made call 1733 without first waiting for the person's go-ahead. The control read 1737 settled that nothing was removed beyond 1733. The person then asked for an easier procedure, and the run restarted as RX2 under it ([DECISIONS.md](DECISIONS.md), 2026-11-25, questions in FontLab during live tests).

| # | Step | Predicted | Result |
|---|---|---|---|
| 1728 | `fontlab_status` | 0.210 / 0.91, no `compatibility_note`; two fonts open, Times New Roman in front; `Unnamed1` 3 changes | versions as predicted; only one font open, `Unnamed1`, in front (Times New Roman had been closed); 3 changes |
| 1729 | `create_glyph rcx1_a`; `draw_path` three counterclockwise squares (0, 0)–(100, 100), (200, 0)–(300, 100), (400, 0)–(500, 100) | `layer_created`; `verified`, 12 nodes, left 0, right −500, ink width 500 | as predicted |
| 1730 | `get_glyph_outline rcx1_a` | `verified`, 3 contours of 4 nodes, starts (0, 0), (200, 0), (400, 0) | as predicted |
| 1731 | `remove_contours rcx1_a`, `expected_contours` 3, contour 1 (4 nodes, start (200, 0)); the person clicks No | the question names the client, the font, the glyph and contour 1, says Undo cannot bring it back, does not say the glyph will be empty; error "not approved … Nothing was changed" | as predicted. The person's screenshot: "local-agent-mode (via Glyphbridge) is requesting to remove 1 of the 3 contours of the glyph 'rcx1_a' in the font "Unnamed1 Regular" (not saved to a file yet): contour 1: 4 nodes, starting at (200, 0)"; No is the default and counts down |
| 1732 | `get_glyph_outline rcx1_a` (control) | unchanged | as predicted, node for node |
| 1733 | the same call; the person clicks Yes | `removed`, `verified`, `nodes_match`, `contours_now` 2, `glyph_empty` false, `removed_contours` the square from (200, 0); left 0, right −500, ink width 500; FontLab's values current; `undo_note` | as predicted; not predicted: `contours_removed` is the list `[1]`, and the removed contour shows `"index": 0` in `removed_contours` (wording finding) |
| 1734 | `get_glyph_outline rcx1_a` | `verified`, 2 contours, starts (0, 0) and (400, 0) | as predicted |
| 1735 | `remove_contours rcx1_a`, `expected_contours` 3 (it holds 2) | refused before any question | as predicted: "the glyph holds 2 contour(s), not the expected 3 … read it again with get_glyph_outline" |
| 1736 | `expected_contours` 2, contour 1 with start (200, 0) (it starts at (400, 0)) | refused before any question | as predicted: "entry 0: contour 1 starts at (400, 0), not at the given start (200, 0)"; no hint to read again (wording finding) |
| 1737 | `get_glyph_outline rcx1_a` (control, after the person's report of a Yes) | unchanged from 1734 | as predicted |

**RX2 1738–1752**, under the new procedure: each glyph is named after the button to click. The person typed one "go" before the first question and afterwards confirmed that every question and button was as planned (`rcx2_no` No; no question for `rcx2_nodlg`; `rcx2_yes` Yes; `rcx2_yesall` Yes).

| # | Step | Predicted | Result |
|---|---|---|---|
| 1738 | `fontlab_status` | 0.210 / 0.91, one font, `Unnamed1` 6 changes | as predicted |
| 1739–1742 | create and draw `rcx2_no`, `rcx2_yes` (the three squares of 1729), `rcx2_nodlg`, `rcx2_yesall` (the squares from (0, 0) and (400, 0)) | `layer_created` each; `verified`, 12 / 12 / 8 / 8 nodes, left 0, right −500 | as predicted; no question appeared |
| 1743 | `remove_contours rcx2_no`, contour 1; No | error "not approved … Nothing was changed" | as predicted |
| 1744 | `get_glyph_outline rcx2_no` | unchanged, 3 contours | as predicted |
| 1745 | `rcx2_nodlg`, `expected_contours` 3 | refused, no question | as predicted |
| 1746 | `rcx2_nodlg`, contour 1 with start (200, 0) | refused, no question | as predicted |
| 1747 | `get_glyph_outline rcx2_nodlg` | unchanged, 2 contours | as predicted |
| 1748 | `remove_contours rcx2_yes`, contour 1; Yes | as 1733 | as predicted |
| 1749 | `get_glyph_outline rcx2_yes` | `verified`, 2 contours, starts (0, 0) and (400, 0) | as predicted |
| 1750 | `remove_contours rcx2_yesall`, contours 0 and 1; Yes | `removed`, `verified`, `contours_now` 0, `glyph_empty` true, `empty_note`, both squares returned, width 0 | as predicted; the reply does not state the width; its `note` still speaks of "remaining contours" (wording finding) |
| 1751 | `get_glyph_outline rcx2_yesall` | `empty: true`, 0 contours | as predicted |
| 1752 | `draw_path rcx2_yesall`, one square (0, 0)–(100, 100) | accepted as an empty glyph: `verified`, 4 nodes, right −100 | as predicted |

Afterwards (predicted before the call): `finish_changes` counted 14 (since IL: five creates, six drawings, three removals; the No answers and refusals not counted), uncertain 0, `change_record` `complete`, `fonts_changed` `Unnamed1 Regular`; as predicted. The reminder was shown.

Reading (one run each): `remove_contours` removes a middle contour or every contour after a Yes, leaves the other contours unchanged and in order, and leaves a glyph that `draw_path` takes as empty; a No and two stale requests change nothing, and the stale requests are refused before any question. Wording findings, no change made: `removed_contours` renumbers the removed contours from 0 instead of giving their original index; after every contour is removed, the `note` still speaks of remaining contours; the wrong-start refusal lacks the "read it again" hint of the wrong-count refusal. Not tested: no answer (the 45 s close), Edit > Undo in FontLab's menu, curves, open contours, the several-shapes, component, transform and Power Brush refusals, an edit while the question is open. The CL font `Unnamed1` (unsaved) now also holds `rcx1_a` (2 squares), `rcx2_no` (3), `rcx2_yes` (2), `rcx2_nodlg` (2), `rcx2_yesall` (1); nothing to keep.

### RX3: listener 0.211 / server 0.92 live (2026-11-25, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

The checks of RX's wording findings and the shorter questions ([CHANGELOG.md](CHANGELOG.md)). Before the run the listener was restarted in FontLab; FontLab and its one font, the CL font `Unnamed1`, were left open, and so were Claude Desktop and Claude Code (a new session, so its server was 0.92). The glyph-name procedure ([DECISIONS.md](DECISIONS.md), 2026-11-25), prefix `rcx3_`: the plan and every prediction were stated in chat, then the person typed one "go". No stage needed a save. Nothing was saved. One run, one master, straight squares only.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1753 | `fontlab_status` | 0.211 / 0.92; one font, `Unnamed1`; `changes_by_font` `[]` (a new listener run) | as predicted |
| 1754–1757 | `create_glyph rcx3_no`, `rcx3_yes`, `rcx3_yesall`, `rcx3_nodlg` | `layer_created` each | as predicted |
| 1758–1761 | `draw_polygon`: counterclockwise squares (100, 100)–(200, 200) and (300, 100)–(400, 200), and for `rcx3_yes` also (500, 100)–(600, 200) | `verified`, 8 / 12 / 8 / 8 nodes | as predicted |
| 1762–1765 | `get_glyph_outline` of the four | `verified`, starts (100, 100), (300, 100), (500, 100) | as predicted |
| 1766 | `remove_contours rcx3_no`, contour 0; No | the question's last line "If you don't answer, nothing will be removed."; error "not approved … Nothing was changed" | as predicted; the last line confirmed by the person |
| 1767 | `remove_contours rcx3_yes`, `expected_contours` 3, contour 1 (start (300, 100)); Yes | `removed_contours` shows `"index": 1`; 2 contours left, `verified`, `nodes_match` | as predicted; FontLab's sidebearings current |
| 1768 | `remove_contours rcx3_yesall`, contours 0 and 1; Yes | `glyph_empty` true; indexes 0 and 1; `note` exactly "The contours were removed after the person's Yes in FontLab. The advance width is unchanged." | as predicted |
| 1769 | `remove_contours rcx3_nodlg`, contour 0 with start (150, 150) (it starts at (100, 100)) | refused, no question; the message ends once with "Read the glyph again with get_glyph_outline." | as predicted: "… entry 0: contour 0 starts at (100, 100), not at the given start (150, 150). Read the glyph again with get_glyph_outline."; the person saw no question |
| 1770 | `get_glyph_outline rcx3_nodlg` (control) | unchanged, 2 contours | as predicted |
| 1771 | `get_glyph_outline rcx3_no` (control) | unchanged, 2 contours | as predicted |
| 1772 | `finish_changes` | 10 changes (4 creates, 4 drawings, 2 removals), `change_record` `complete` | as predicted: 10, uncertain 0, `complete`, `fonts_changed` `Unnamed1 Regular`; the reminder was shown |

Reading (one run): RX's three wording findings are fixed in FontLab, and the questions end with the new shorter line. Not run live: the hint in `move_nodes`, a question whose countdown cannot be set up (`countdown_error`), no answer. The CL font `Unnamed1` (unsaved) now also holds `rcx3_no` (2 squares), `rcx3_yes` (2), `rcx3_yesall` (empty), `rcx3_nodlg` (2); nothing to keep.

### RX4: `remove_contours` on curves, open contours, a component and no answer (2026-11-25, listener 0.211 / server 0.92, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

Cases left open by RX ([CHECKLIST.md](CHECKLIST.md) row 31), the user's choice. No restart since RX3. One font open, the CL font `Unnamed1`. The glyph-name procedure ([DECISIONS.md](DECISIONS.md), 2026-11-25), prefix `rcx4_`, with the suffix `_noanswer` (the person clicks nothing), added for this run. The plan and every prediction were stated in chat, then the person typed one "go". No stage needed a save. Nothing was saved. One run each, one master.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1773 | `fontlab_status` | 0.211 / 0.92; `Unnamed1` 10 changes (RX3) | as predicted |
| 1774–1778 | `create_glyph rcx4_c_yes`, `rcx4_o_yes`, `rcx4_src`, `rcx4_k_nodlg`, `rcx4_w_noanswer` | `layer_created` each | as predicted |
| 1779–1783 | `draw_path rcx4_c_yes`: a square (0, 0)–(100, 100) and a counterclockwise circle, radius 100 around (300, 100), four smooth points; `draw_path rcx4_o_yes`: the square and an open arch (200, 0) to (400, 0), control points (200, 150), (400, 150); `draw_polygon rcx4_src` a 50 square, `rcx4_k_nodlg` the 100 square, `rcx4_w_noanswer` squares from (0, 0) and (300, 0) | `verified` each | as predicted: 16, 8, 4, 4, 8 nodes |
| 1784 | `add_component rcx4_k_nodlg`, `rcx4_src` at (200, 0) | `placement` `"temporary layer"`, `verified`, `existing_kept` | as predicted |
| 1785–1788 | `get_glyph_outline` of the four targets | `verified`; the circle 12 nodes, the arch 4 nodes from (200, 0) | as predicted; the circle starts at its on-curve point (400, 100); `rcx4_k_nodlg` reads 2 contours, the component's element `is_component`, `source_in_step` true |
| 1789 | `remove_contours rcx4_c_yes`, contour 1 (12 nodes, start (400, 100)); Yes | `verified`, `nodes_match`, 1 contour left; `removed_contours` index 1, 12 nodes, 8 `Curve`, the 4 on-curve points smooth; right −100, ink width 100; FontLab's sidebearings may lag | as predicted; FontLab's sidebearings current |
| 1790 | `remove_contours rcx4_o_yes`, contour 1 (4 nodes, start (200, 0)); Yes | `verified`; `removed_contours` index 1, `"closed": false`, 4 nodes; right −100 | as predicted |
| 1791 | `remove_contours rcx4_k_nodlg`, `expected_contours` 2, contour 0 | refused before any question, naming the component | refused before any question, but as "the glyph has 2 shapes; remove_contours edits a glyph with exactly one plain shape (several shapes are not supported yet)"; the component is not named (prediction failed) |
| 1792 | `remove_contours rcx4_w_noanswer`, contour 1; no click | countdown; closes at about 45 s; `not_answered_in_time`, nothing changed, within the Code tab's 60 s | as predicted |
| 1793–1794 | `get_glyph_outline rcx4_w_noanswer`, `rcx4_k_nodlg` (controls) | unchanged | as predicted |
| 1795 | `finish_changes` | 13 (5 creates, 5 drawings, 1 placement, 2 removals), `complete` | as predicted; the reminder was shown |

The person's screenshots of the three questions: each names the client, the font, the glyph and "contour 1: 12 nodes, starting at (400, 100)" (`rcx4_c_yes`), "4 nodes, starting at (200, 0)" (`rcx4_o_yes`) and "(300, 0)" (`rcx4_w_noanswer`), ends with "If you don't answer, nothing will be removed.", and counts down on No ("No (44)"). The person confirmed both Yes clicks, no question for `rcx4_k_nodlg`, and no click for `rcx4_w_noanswer`.

Reading (one run each): `remove_contours` removes a cubic contour and an open contour after a Yes, `verified`, returning their nodes, kinds, smooth flags and `closed`; an unanswered question closes by itself at 45 s and changes nothing. A component placed beside a plain shape is a shape of its own in `layer.shapes`, so the shared check (`_edit_case_of`, read in the listener code after the run) refuses the glyph as several shapes before its component case is reached; the refusal is true but does not name the component, and `move_nodes` and `add_contours` share the check (not run live here). Not tested: two plain shapes, an element transform, a Power Brush shape, an edit while the question is open, Edit > Undo in the menu. The CL font `Unnamed1` (unsaved) now also holds `rcx4_c_yes` (the square), `rcx4_o_yes` (the square), `rcx4_src`, `rcx4_k_nodlg` (a square and a component), `rcx4_w_noanswer` (2 squares); nothing to keep.

### RX5: the several-shapes refusal names the component (2026-11-25, listener 0.212 / server 0.93, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

The live check of 0.212 / 0.93, built from RX4 1791 ([CHANGELOG.md](CHANGELOG.md)). The listener was restarted in FontLab's Scripting panel before the run; FontLab and the CL font `Unnamed1` were left running; a new Claude Code session, so the 0.93 tool descriptions were loaded. One font open. The glyph-name procedure ([DECISIONS.md](DECISIONS.md), 2026-11-25), prefix `rcx5_`. The plan and every prediction were stated in chat, then the person typed one "go". No stage needed a save. Nothing was saved. One run, one master.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1796–1797 | `create_glyph rcx5_src`, `rcx5_k_nodlg` | `layer_created` each | as predicted: `Regular`, glyphs 40 → 42 |
| 1798–1799 | `draw_polygon rcx5_src` a 50 square, `rcx5_k_nodlg` a 100 square, both from (0, 0) | `verified`, 4 nodes each | as predicted |
| 1800 | `add_component rcx5_k_nodlg`, `rcx5_src` at (200, 0) | `placement` `"temporary layer"`, `verified`, `existing_kept` | as predicted |
| 1801 | `get_glyph_outline rcx5_k_nodlg` | `verified`, 2 contours; the component's element `is_component`, `source_in_step` true | as predicted; contour 0: 4 nodes from (0, 0) |
| 1802 | `remove_contours`, `expected_contours` 2, contour 0 (4 nodes, start (0, 0)) | refused before any question: "the glyph has 2 shapes, 1 of them a component; …" | as predicted: "nothing was removed: the glyph has 2 shapes, 1 of them a component; remove_contours edits a glyph with exactly one plain shape (several shapes are not supported yet)" |
| 1803 | `add_contours`, `expected_contours` 2, a 20 square at (400, 0) | the same text | as predicted: "nothing was added: …" |
| 1804 | `move_nodes`, contour 0, node 0, (0, 0) → (10, 0) | the same text | as predicted: "nothing was moved: …" |
| 1805 | `get_glyph_outline rcx5_k_nodlg` (control) | unchanged from 1801 | as predicted, node for node |
| 1806 | `finish_changes` | 5 (2 creates, 2 drawings, 1 placement), nothing from elsewhere | as predicted: 5, uncertain 0, `complete`; the reminder was shown |

The person confirmed that no question appeared. FontLab's OUTPUT lines for 1802–1804 were not checked during the run; a screenshot taken later in ED8 shows the `move_nodes` line, "NOT DONE move rcx5_k_nodlg: the glyph has 2 shapes, 1 of them a component; …"; the other two lines had scrolled out of view.

Reading (one run): the several-shapes refusal of all three edit tools names one component beside a plain shape, before any question or change. Stub-only: several components ("2 of them components"), an unreadable component count; the listener's `component_shapes` is not shown by the server. The CL font `Unnamed1` (unsaved) now also holds `rcx5_src` (a 50 square) and `rcx5_k_nodlg` (a square and a component); nothing to keep.

### ED8: editing one shape among several, by probe (2026-11-25, listener 0.213 / server 0.93, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

Research for P2.2, several shapes per glyph (the user's choice of 2026-11-25 after RX5). 1807 ran on listener 0.212; then listener 0.213 was built as approved ([CHANGELOG.md](CHANGELOG.md)) and the listener alone was restarted in FontLab's Scripting panel; FontLab, the CL font `Unnamed1` and Claude Desktop were left running (the server was unchanged). One font open. The glyph-name procedure ([DECISIONS.md](DECISIONS.md), 2026-11-25): every glyph `_nodlg` (no question may appear), prefix `edp8_` (the probe accepts only `edp` names). The probe was called directly on the listener (`GET /debug/tryedit … &go=yes`) after the person's "Proceed"; the predictions were stated in chat before each call. No stage needed a save. Nothing was saved. One run each, one master, straight contours.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1807 | `/debug/classdir`, `flShape` and `flShapeData`, names only (listener 0.212) | `flShape` lists `contoursCount`, `shapeData`, `addContour`, `removeContour`, `isComponent`, `isComposite`, `transform`; whether it has its own contour list was open | `flShape`: `contours` ("list(flContour)"), `getContours()` ("list(flContour) getContours()"), `contoursCount` (int), `getNodeAt`, `hasComponents`, and the predicted members; `flShapeData`: `contours()`, `componentGlyph`, `componentLayer`, `referenceCount`. Nothing called |
| (before 1808, unnumbered) | `fontlab_status` | 0.213 / 0.93; `Unnamed1`; `changes_by_font` [] | as predicted; the server's own session count read 5 (RX5, not predicted) |
| 1808–1810 | `create_glyph edp8_src_nodlg`, `edp8_a_nodlg`, `edp8_c_nodlg` | `layer_created` each; glyphs 42 → 45 | as predicted |
| 1811–1812 | `draw_polygon edp8_src_nodlg` a 50 square; `edp8_a_nodlg` a 100 square and a triangle (120, 0) (180, 0) (150, 60), one shape | `verified`; 4 nodes; 1 shape, 2 contours, 7 nodes | as predicted |
| 1813 | `add_component edp8_a_nodlg`, `edp8_src_nodlg` at (300, 0) | `temporary layer`, `verified`, `existing_kept` | as predicted |
| 1814 | `add_component edp8_c_nodlg`, `edp8_src_nodlg` at (0, 0) (the control) | `empty layer`, `verified` | as predicted |
| 1815 | `stage=movenode&shape=0&contour=0&node=2&dx=10&dy=-20` on `edp8_a_nodlg` | (100, 100) → (110, 80); `edited`, no side effect; others and source unchanged; counts [2, 1]; offset 0; the component's contour reads raw (0, 0)–(50, 50) in the layer list; call 1 | as predicted; synced, marked |
| 1816 | `stage=addcontour&shape=0` (the square (600, 600)–(650, 650)) | the square as layer contour 2, last within shape 0, before the component's contour; counts [2, 1] → [3, 1]; call 2 | as predicted |
| 1817 | `stage=removecontour&shape=0&contour=1` (the triangle) | counts [3, 1] → [2, 1]; `edited`; call 3 | as predicted |
| 1818–1820 | `get_glyph_outline edp8_src_nodlg`, `edp8_c_nodlg`, `edp8_a_nodlg` | unchanged, unchanged; `edp8_a_nodlg` `verified` (or `unverified` only through lagging sidebearings), `source_in_step` true | as predicted, all `verified`; FontLab's sidebearings current |
| 1821 | `finish_changes` | 7 changes, `change_record` `complete` | 7 changes; **`change_record` `incomplete` (prediction failed)**: the listener restart for 0.213 started a new record while the server still held RX5's changes; the prediction overlooked the restart |
| 1822–1823 | `create_glyph edp8_b_nodlg`; `add_component edp8_b_nodlg`, `edp8_src_nodlg` at (300, 0) | `layer_created`, glyphs 45 → 46; `empty layer`, `verified` | as predicted |
| (GUI) | the person: Element > New > Element in `edp8_b_nodlg`, then one rectangle with the Rectangle tool | — | the ELEMENTS panel listed the new element above the component |
| 1824 | `get_glyph_outline edp8_b_nodlg` | 2 elements: the component first, the rectangle second, identity (as AD2 1683) | as predicted: the rectangle (116, 230)–(289, 363); `verified` |
| 1825 | `stage=movenode&shape=1&contour=0&node=2&dx=10&dy=-20` | (289, 363) → (299, 343); offset 1; counts [1, 1]; call 4 | as predicted |
| 1826 | `stage=addcontour&shape=1` | the square as layer contour 2, after the rectangle; counts [1, 2]; call 5 | as predicted |
| 1827 | `stage=removecontour&shape=1&contour=0` (the rectangle) | counts [1, 1]; the component's contour, then the square; call 6 | as predicted |
| 1828–1831 | `get_glyph_outline` of `edp8_src_nodlg`, `edp8_c_nodlg`, `edp8_a_nodlg`, `edp8_b_nodlg` | the first three unchanged; `edp8_b_nodlg` the component at (300, 0) and the square, `verified`, `source_in_step` true | as predicted |
| 1832 | `finish_changes` | 2 changes, `complete` | as predicted |

Every probe edit read `edited` true, `side_effect_detected` false, `other_shapes_unchanged` and `sources_unchanged` true, the glyph count unchanged, synced (`synced`) and marked; `state_after_sync` kept 2 shapes and 1 component. The person's screenshot after case A: the grid thumbnail of `edp8_a_nodlg` showed the two baseline outlines and the square at the upper right (the moved corner is too small to see there); the ELEMENTS panel showed the component at Δ=(300,0) and a plain element of 2 contours; the status bar showed the right sidebearing −650, as read; the OUTPUT panel listed the three probe calls as answered.

Reading (one run each, straight contours, one master): `layer.getContours()` lists each shape's contours in shape order, whether the component or the plain shape comes first, and a component's contour there is its source's own, without its offset; `shapes[I].getContours()` gives exactly shape I's slice. Moving a node, adding a contour (it lands last within shape I) and removing a contour in a plain shape beside a component left the component's offset, its source and another glyph using that source unchanged. Not tested: curves, two plain shapes (stub only), a component with a transform other than an offset, Power Brush (refused by design). The CL font `Unnamed1` (unsaved) now also holds `edp8_src_nodlg` (a 50 square), `edp8_a_nodlg` (a four-sided outline and a square in shape 0, a component), `edp8_c_nodlg` (a component), `edp8_b_nodlg` (a component, then a square); nothing to keep.

### ED9: editing either of two plain shapes, by probe (2026-11-25, listener 0.213 / server 0.93, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

Research for design question 2 of several shapes (the user's choice "research first"). Same listener run as ED8 (probe calls 7 and 8 of 8); FontLab and the CL font `Unnamed1` left running. One font open. Prefix `edp9_`, `_nodlg`. The predictions were stated in chat before each call. No stage needed a save. Nothing was saved. One run each, one master, straight contours.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1833 | `create_glyph edp9_t_nodlg` | `layer_created`; glyphs 46 → 47 | as predicted |
| 1834 | `draw_polygon edp9_t_nodlg`, a 100 square | `verified`, 1 shape, 4 nodes | as predicted |
| (GUI) | the person: Element > New > Element, then one rectangle | — | drawn above the square; LAYERS & MASTERS read "2 elements"; the ELEMENTS panel listed the new element first |
| 1835 | `get_glyph_outline edp9_t_nodlg` | 2 plain elements, identity; the square first, the rectangle second (as AD2 1683) | as predicted: the rectangle (28, 214)–(331, 411); `verified` |
| 1836 | probe `stage=addcontour&shape=1` | offset 1; the square (600, 600)–(650, 650) as contour 2; counts [1, 1] → [1, 2]; `edited`; call 7 | as predicted; synced, marked |
| 1837 | probe `stage=movenode&shape=0&contour=0&node=2&dx=10&dy=-20` | (100, 100) → (110, 80); offset 0; counts [1, 2]; call 8 | as predicted |
| 1838 | `get_glyph_outline edp9_t_nodlg` | `verified`, the three contours | as predicted; element 1 now holds 2 contours |
| 1839 | `finish_changes` | 2 changes, `complete` | as predicted |

Reading (one run each): in a glyph of two plain shapes, either shape's contours are found and edited through its own list, and the other shape is left unchanged. The CL font `Unnamed1` (unsaved) now also holds `edp9_t_nodlg` (two plain shapes, 3 contours); nothing to keep.

### ED10: a new plain shape beside existing shapes, by probe (2026-11-26, listener 0.214 / server 0.93, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

Research for design question 5 (`add_contours` on a glyph of components only; the user's choice "research first"). Listener 0.214 built as approved ([CHANGELOG.md](CHANGELOG.md)); the listener alone was restarted; FontLab, `Unnamed1` and Claude Desktop were left running. One font open. Prefix `edp10_`, `_nodlg`. The predictions were stated in chat before each call. No stage needed a save. Nothing was saved. One run each, one master, straight contours.

| # | Step | Predicted | Result |
|---|---|---|---|
| (before 1840, unnumbered) | `fontlab_status` | 0.214 / 0.93; `changes_by_font` [] | as predicted; the server's own session count read 16 (not predicted) |
| 1840–1843 | `create_glyph edp10_src_nodlg`, `edp10_k_nodlg`, `edp10_c_nodlg`, `edp10_p_nodlg` | `layer_created` each; glyphs 47 → 51 | as predicted |
| 1844–1845 | `draw_polygon` a 50 square in `edp10_src_nodlg`, a 100 square in `edp10_p_nodlg` | `verified`, 4 nodes each | as predicted |
| 1846–1848 | `add_component` of `edp10_src_nodlg`: `edp10_k_nodlg` at (300, 0), `edp10_c_nodlg` at (0, 0) (the control), `edp10_p_nodlg` at (300, 0) | `empty layer`, `empty layer`, `temporary layer` with `existing_kept`; `verified` each | as predicted |
| 1849 | probe `stage=addshape` on `edp10_k_nodlg` (a component only) | shapes 1 → 2, the new shape last, plain, identity, the square (`new_shape_ok`); counts [1] → [1, 1]; the component, its source and the glyph count unchanged; call 1 | as predicted; synced, marked |
| 1850 | probe `stage=addshape` on `edp10_p_nodlg` (a square, then a component) | shapes 2 → 3, the new shape last; counts [1, 1] → [1, 1, 1]; call 2 | as predicted |
| 1851–1853 | `get_glyph_outline` of `edp10_src_nodlg`, `edp10_c_nodlg`, `edp10_k_nodlg` | unchanged, unchanged, the component and the square `verified` | as predicted |
| 1854 | `get_glyph_outline edp10_p_nodlg` | `verified` | **`unverified` (prediction failed)**: the outline as predicted and FontLab's ink box top 650, but FontLab's sidebearings still gave ink width 350 (their value before the add); no `outline_lag_note`, since the glyph holds a component at an offset |
| 1855 | `finish_changes` | 9 changes; `incomplete` (the listener was restarted) | as predicted |
| (GUI) | the person opened `edp10_p_nodlg` in a Glyph window, no edit | — | — |
| 1856 | `get_glyph_outline edp10_p_nodlg` (the control for 1854) | `verified`, ink width 650, right −650 | as predicted: FontLab's sidebearings had caught up, so 1854 was their lag, not a different ink width |

Reading (one run each): `flShape()`, its `shapeData.addContour`, then one `layer.addShape` adds a plain shape after the existing ones, beside a component alone and after a plain shape and a component; the component, its offset, its source and another glyph using that source stay unchanged. FontLab's sidebearings may lag after it until a GUI event, as after the other API edits; `get_glyph_outline` explained such a lag only for glyphs without element transforms (fixed in server 0.94, [CHANGELOG.md](CHANGELOG.md)). The CL font `Unnamed1` (unsaved) now also holds `edp10_src_nodlg` (a 50 square), `edp10_k_nodlg` (a component and a square), `edp10_c_nodlg` (a component), `edp10_p_nodlg` (a square, a component, a square); nothing to keep.

### MS: several shapes in the three edit tools live (2026-11-26, listener 0.215 / server 0.94, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

The live checks of the build ([CHANGELOG.md](CHANGELOG.md), design [DECISIONS.md](DECISIONS.md) 2026-11-25 and 2026-11-26). The listener alone was restarted for 0.215 and a new Claude Code session started (the 0.94 descriptions loaded); FontLab and the CL font `Unnamed1` were left running. One font open. Prefix `ms1_`. The predictions were stated in chat before each call. No stage needed a save. Nothing was saved. One run each, one master, straight contours; components moved by an offset unless said.

| # | Step | Predicted | Result |
|---|---|---|---|
| (before 1857, unnumbered) | `fontlab_status` | 0.215 / 0.94 | as predicted; `changes_by_font` [] |
| 1857–1861 | `create_glyph ms1_src`, `ms1_a`, `ms1_b`, `ms1_k`, `ms1_c` | `layer_created` each; glyphs 51 → 56 | as predicted |
| 1862–1863 | `draw_polygon` a 50 square in `ms1_src`, a 100 square (0,0),(100,0),(100,100),(0,100) in `ms1_a` | `verified`, 4 nodes each | as predicted |
| 1864–1867 | `add_component` of `ms1_src`: `ms1_a` at (300, 0), `ms1_b` at (300, 0), `ms1_k` at (300, 0), `ms1_c` at (0, 0) (the control) | `temporary layer` with `existing_kept`, then `empty layer` three times; `verified` each | as predicted |
| 1868 | `get_glyph_outline ms1_a` | 2 elements, the square first, the component second; contour 1 (300,0)–(350,50); `verified`, `source_in_step` true | as predicted |
| 1869 | `move_nodes ms1_a`, contour 0 node 2 (100, 100) → (110, 80) | `moved`, `verified`; `edit_case` `several_shapes`; `other_shapes_unchanged`, `sources_unchanged` true | as predicted; FontLab's sidebearings current |
| 1870 | `move_nodes ms1_a`, contour 1 node 0 (the component's contour) | refused, nothing moved, the component of `ms1_src` named; "edit the source" | refused as predicted, naming `ms1_src` (shape 1); **wording finding**: the refusal opens "the request does not match the glyph as it is now" and ends "Read the glyph again", which cannot help here, and gives no "edit the source glyph instead" |
| 1871 | `add_contours ms1_a`, expected 2, the square (600,600)–(650,650), no `shape` | `added`, `verified`; `new_contour_indices` [1], the component's contour moves to 2; `shape` 0 | as predicted, **except no `shape` field in the reply (prediction failed)**: the field comes only when `shape` was passed (1885); FontLab's sidebearings lagged, `person_note` given |
| 1872 | `add_contours ms1_k` (a component only), expected 1, the same square | ONE new plain shape after the component; `new_contour_indices` [1]; `edit_case` `component`; `sources_unchanged` true | as predicted |
| 1873 | `get_glyph_outline ms1_k` | 2 elements, the component then a plain identity shape; `unverified` with `outline_lag_note` and `computed_from_nodes` (server 0.94) | as predicted: FontLab's ink width 50, `computed_from_nodes` 300 / −650 / 350; the top 650 agreed |
| 1874 | `add_contours ms1_b` (a component only), expected 1, a 100 square at (0, 0) | as 1872 | as predicted |
| 1875 | `move_nodes ms1_b`, contour 1 node 2 (100, 100) → (110, 80), a plain shape after a component | `moved`, `verified`, `several_shapes` | as predicted |
| 1876 | `remove_contours ms1_a`, expected 3, contour 2 (the component's contour) | refused before any question, nothing changed | as predicted; wording right ("the request names a contour of a component") |
| 1877 | `remove_contours ms1_k`, expected 2, contour 1 (the only contour of the plain shape) | after Yes: `removed`, `verified`; `shapes_emptied` [1]; the component kept, glyph not empty | call 1: `not_answered_in_time`, nothing changed (the person was not told in time that FontLab was asking); call 2, after the person's go-ahead and Yes: as predicted |
| 1878–1880 | `get_glyph_outline ms1_k`, `ms1_src`, `ms1_c` | the component alone; the source and the control unchanged; `verified` each | as predicted |
| 1881–1882 | `create_glyph ms1_t`; `draw_polygon` a 100 square | glyphs 56 → 57; `verified` | as predicted |
| (GUI) | the person: Element > New > Element in `ms1_t`, then one rectangle with the Rectangle tool | — | LAYERS & MASTERS "2 elements"; the ELEMENTS panel listed the new element first |
| 1883 | `get_glyph_outline ms1_t` | 2 plain identity elements, the square first | as predicted: the rectangle (70, 202)–(324, 404); `verified` |
| 1884 | `add_contours ms1_t`, expected 2, the square (600,600)–(650,650), no `shape` | refused, `shape` required, nothing changed | as predicted ("the glyph has 2 plain shapes (shapes 0, 1 …); name the one to add to with shape") |
| 1885 | the same with `shape` 1 | `added`, `verified`; `new_contour_indices` [2]; shape 0 unchanged | as predicted; the reply carries `shape` 1 |
| 1886 | `move_nodes ms1_t`, contour 0 node 2 (100, 100) → (110, 80) and contour 1 node 2 (324, 404) → (330, 410) in one call | `moved`, `verified` | as predicted |
| 1887 | `remove_contours ms1_t`, expected 3, contours 0 (all of shape 0) and 2 (in shape 1) | after Yes: `removed`, `verified`; `shapes_emptied` [0]; the rectangle left as contour 0 | as predicted; FontLab's sidebearings lagged |
| 1888–1890 | `create_glyph ms1_s`; `draw_polygon` a 100 square; `add_component` `ms1_src` at (300, 0) | glyphs 57 → 58; `verified`; `temporary layer`, `existing_kept` | as predicted |
| (GUI) | the person: in `ms1_s`, the component's horizontal scale set to 200% in the Transform bar | — | the bar read X 300, Y 0, 200 % / 100 % |
| 1891 | `get_glyph_outline ms1_s` | element 1 `m11` 2, offset (300, 0); contour 1 (300,0)–(400,50); `source_in_step` "unknown"; `verified` | as predicted |
| 1892–1894 | `move_nodes`, `add_contours`, `remove_contours` on `ms1_s` (contour 0, the plain square) | each refused, nothing changed, shape 1 named; `remove_contours` before any question | as predicted ("the glyph holds a component that is scaled, rotated or mirrored (shape 1: m11 2 …)"); `remove_contours` answered at once, no question seen |
| 1895 | `finish_changes` | 25 changes, `complete` | as predicted |

Reading (one run each): the three edit tools edit plain shapes beside components moved by an offset, before or after them, and either of two plain shapes, in one call across shapes too; `add_contours` adds last within the named or only plain shape, and on a glyph of components only makes one new plain shape; `remove_contours` may empty one plain shape, which FontLab then removes. A component's contour and a scaled component are refused with nothing changed. Every edit left the other shapes, the component offsets, the source `ms1_src` and the control `ms1_c` unchanged. Not tested: curves, open contours, a rotated or mirrored component, a scaled component in a glyph of components only, a Power Brush shape beside, a plain shape with an element transform, Edit > Undo, several fonts, other masters. The CL font `Unnamed1` (unsaved) now also holds `ms1_src` (a 50 square), `ms1_a` (a four-sided outline and a square in shape 0, a component), `ms1_b` (a component, then a four-sided outline), `ms1_k` (a component), `ms1_c` (a component), `ms1_t` (the moved rectangle), `ms1_s` (a square, a component scaled 200%); nothing to keep.

### MS2: the two findings of MS live (2026-11-26, listener 0.216 / server 0.95, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

The live checks of the fix of MS 1870 and 1871 ([CHANGELOG.md](CHANGELOG.md)). `fontlab_status` read listener 0.216 and server 0.95, its change log empty since the listener's restart; a new Claude Code session held the 0.95 descriptions. FontLab and the CL font `Unnamed1` were left running. One font open. The glyphs of MS reused (`ms1_a`, `ms1_t`, `ms1_k`). The predictions were stated in chat before each call. No stage needed a save. Nothing was saved. One run each, one master, straight contours.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1896 | `fontlab_status` | 0.216 / 0.95; `changes_by_font` [] | as predicted |
| 1897 | `get_glyph_outline ms1_a` | shape 0 plain: contour 0 (the four-sided outline), contour 1 (the square (600,600)–(650,650)); shape 1 the component of `ms1_src`: contour 2 (300,0)–(350,50); `verified` | as predicted |
| 1898 | `move_nodes ms1_a`, contour 2 node 0 from (300, 0) (right) to (310, 0) | refused, nothing moved: "the request names a contour of a component", `ms1_src` named (shape 1), ending "edit the source glyph 'ms1_src' instead"; no stale-request opening, no "Read the glyph again" | as predicted (the fix of 1870 holds); "nothing was moved:" comes first |
| 1899 | the same move with a wrong `from` (999, 999) (the control: a stale request and a component's contour at once) | the refusal of 1898, not the stale-request one | as predicted, word for word |
| 1900 | `remove_contours ms1_a`, expected 3, contour 2 | refused before any question, the same ending | as predicted; the reply came at once |
| 1901 | `get_glyph_outline ms1_t` | 1 plain identity element, 1 contour: the rectangle with the corner (330, 410) of 1886; `verified` | nodes as predicted; **`unverified` (prediction failed)**: FontLab's ink width 254 and top 404, its values before the 1886 move; `outline_lag_note`, `computed_from_nodes` ink width 260 |
| 1902 | `add_contours ms1_t` (one plain shape), expected 1, the square (600,600)–(650,650), no `shape` | `added`, `verified`; `new_contour_indices` [1]; `shape` 0; no several-shapes fields | as predicted (the fix of 1871 holds); FontLab's sidebearings lagged, `person_note` given |
| 1903 | `add_contours ms1_t`, expected 2, `shape` 0, the square (700,700)–(750,750) | `added`, `verified`; [2]; `shape` 0 | as predicted |
| 1904 | `add_contours ms1_a` (a plain shape and a component), expected 3, the square (700,700)–(750,750), no `shape` | `added`, `verified`; `edit_case` `several_shapes`; [2], the component's contour moves to 3; `shape` 0; `other_shapes_unchanged`, `sources_unchanged` true | as predicted (`contours_now` 4) |
| 1905 | `add_contours ms1_k` (a component only), expected 1, the square (600,600)–(650,650) | `added`, `verified`; `edit_case` `component`; [1]; `shape` 1, the new plain shape; `sources_unchanged` true | as predicted |
| 1906 | `finish_changes` | 4 changes, `complete` | as predicted |

Reading (one run each): `move_nodes` refuses a component's contour before the stale-request checks, naming the source glyph to edit instead, and `remove_contours` gives the same sentence; `add_contours` names in `shape` the shape that received the contours on every confirmed add: one plain shape with and without `shape`, a plain shape beside a component, components only. FontLab's ink box of `ms1_t` was still stale at 1901, long after the 1886 move, with a listener restart in between; whether the person used FontLab meanwhile was not asked ([WATCH-POINTS.md](WATCH-POINTS.md)). Not tested: a refused `add_contours` keeping `shape` only as an echo (stub only), curves, a rotated or mirrored component. The CL font `Unnamed1` (unsaved) now holds `ms1_a` (shape 0: the four-sided outline and two squares; a component), `ms1_t` (the moved rectangle and two squares), `ms1_k` (a component, then a square); nothing to keep.

### 1907: `flPackage` names only, for replacing `font.glyphs` (2026-11-26, listener 0.216 / server 0.95, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

Step 1 of "How a call is proven" ([FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §10) for the top candidate of the legacy-call audit of 2026-11-26: FontLab's Python documentation names `flPackage.glyphs`, but it covers FontLab 9 as well. `/debug/classdir` reads only `dir()` and `__doc__` of the class: nothing constructed or called, no font touched, no `len` (that needs a package, a gated step). `fontlab_status` before and after: listener 0.216, server 0.95, one font open (the CL font `Unnamed1`, unsaved), change count 4 both times. The predictions were stated in chat before the call. No stage needed a save. One run.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1907 | `/debug/classdir?name=flPackage&members=glyphs,glyphsCount,addGlyph,deleteGlyph,findName,findGlyph` | `addGlyph`, `findName`, `glyphsCount` present (test 137); `glyphs` absent (low confidence); `deleteGlyph` present (low confidence); `findGlyph` absent; no side effect | as predicted: `glyphs` and `findGlyph` "not a public member"; `glyphsCount` "int"; `addGlyph(fgGlyph / flGlyph )`; `bool deleteGlyph(fgGlyph / flGlyph )`; `flGlyph findName(string name)`; change count 4 → 4 |

Reading (one run, names only): FontLab 8.9.5's `flPackage` has no `glyphs`, so the documented candidate does not exist on this version. Names that may cover the jobs of `font.glyphs`, none called: `findName` (a glyph by name), `glyphsCount`, `findUnicode`, `hasName`; listing every name is open (`initItr`, `initItrGlyph`, docstrings not read). Creation and deletion have `addGlyph` and `deleteGlyph`.

### 1908: `flPackage` names only, continued (2026-11-26, listener 0.216 / server 0.95, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

The docstrings of the names 1907 left open. The same probe and set-up as 1907: nothing constructed or called, no font touched. `fontlab_status` before and after: listener 0.216, server 0.95, one font open (the CL font `Unnamed1`, unsaved), change count 4 both times. The predictions were stated in chat before the call. No stage needed a save. One run.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1908 | `/debug/classdir?name=flPackage&members=findUnicode,hasName,initItr,initItrGlyph,findFgId,renameGlyph` | `findUnicode`: an int in, an `flGlyph` out; `bool hasName(string name)`; `initItr`, `initItrGlyph`: iteration over glyphs (low confidence); `findFgId`: an int id in, an `flGlyph` out; `renameGlyph`: a glyph and a new name, return unknown (low confidence); no side effect | `flGlyph findUnicode(uint uni)`; `bool hasName(string name[, bool relaxed=false])`; **`initItr(fgTTInterpreter itr)` and `initItrGlyph(fgTTInterpreter itr, flGlyph glyph)` (predictions failed: a TrueType interpreter, not glyph iteration)**; `flGlyph findFgId(uint id)`; **`bool renameGlyph(fgGlyph glyph, string name, bool rename)` (prediction failed: the legacy glyph and a third flag)**; change count 4 → 4 |

Reading (one run, names only): of the jobs of `font.glyphs`, a glyph by name (`findName`, `hasName`) and the count (`glyphsCount`) have modern names on 8.9.5; listing every name has none found, and the duplicate-Unicode scan cannot use `findUnicode`, which returns one glyph. `findName` returns an `flGlyph`, while the listener builds its wrappers from the legacy glyph (the bridge row of §10).

### 1909–1931 AG2: Antigravity's read-only tools (2026-11-26, listener 0.216 / server 0.95, FontLab 8.9.5 in Demo mode)

The set-up through Claude Code in Claude Desktop's Code tab (1909–1918); the reads through Antigravity IDE with Gemini 4 Hydrogen Medium, in a new conversation (1919–1929); two checks through Claude Code afterwards (1930–1931). One font open, made by the user with File > New Font after closing every other font, unsaved; prefix `agr1`. The predictions of 1909–1918 were stated in chat before each group of calls; those of 1919–1929 were written by Claude into Antigravity's prompt before its run; 1930 and 1931 had none. Antigravity was told to call only the ten read-only tools and to write nothing; whether each of its calls showed an approval card was not recorded (its permission preset was "Auto"). Its run met four "no capacity" errors (HTTP 503) from Google's servers, retried by Antigravity itself. No stage needed a save. One run.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1909 | `fontlab_status` (Claude Code) | 0.216 / 0.95, one font, a name beginning "Unnamed" | as predicted: `Unnamed Regular`, path null; `changes_by_font` one row, "Unnamed Regular" 3 (see 1931) |
| 1910 | `create_glyph agr1_a` | created, layer created, no Unicode | as predicted, 1 → 2 glyphs, layer `Regular` |
| 1911 | `draw_polygon agr1_a` (100,0)(500,0)(500,700)(100,700) | `verified`, left 100, ink width 400, width 0 | as predicted, `synced` |
| 1912 | `set_glyph_width agr1_a 600` | 0 → 600 | as predicted, modern route |
| 1913 | `create_glyph agr1_b` | created, 2 → 3 | as predicted |
| 1914 | `draw_polygon agr1_b` (50,0)(250,0)(250,300)(50,300) | `verified`, left 50, ink width 200 | as predicted |
| 1915 | `set_glyph_width agr1_b 300` | 0 → 300 | as predicted |
| 1916 | `set_glyph_unicode agr1_b 57344` | changed, no other holder | as predicted, `also_held_by` [] |
| 1917 | `set_kerning agr1_a agr1_b −40` | before none, after −40 | as predicted, glyph : glyph, `fontlab_panel_refresh` called |
| 1918 | `finish_changes` | 8 changes; probably the 3 earlier ones as `other_changes` | as predicted: 8, `complete`; `other_changes` 3 by `antigravity-client` in "Unnamed Regular", 16:37:49–16:46:47 (the AGY font, closed before AG2) |
| 1919 | `fontlab_status` (Antigravity) | 0.216 / 0.95, one font | as predicted |
| 1920 | `get_current_font` | a name beginning "Unnamed", no path, `fonts_open` 1 | as predicted, `glyph_count` 3 |
| 1921 | `list_glyphs` | `.notdef`, `agr1_a`, `agr1_b` | as predicted |
| 1922 | `get_glyph_outline agr1_a` | `verified`, 1 closed contour, 4 nodes, x 100–500, y 0–700, advance 600 | as predicted |
| 1923 | `get_glyph_sidebearings agr1_a` | 100 / 100 / 600 | as predicted, ink width 400 |
| 1924 | `get_glyph_width agr1_b` | 300 | as predicted, `width_source` modern |
| 1925 | `check_glyph_unicode agr1_b` | 57344 | as predicted (no hex field in the reply) |
| 1926 | `get_kerning agr1_a agr1_b` | −40, glyph : glyph | as predicted |
| 1927 | `get_kerning_groups glyphs=["agr1_a"]` | in no kerning group on either side | as predicted, `group_count` 0; also `cross_check` "failed: flPackage.getAllGroups() returned a NoneType, not a list" (not predicted) |
| 1928 | `check_notdef` | `empty` | as predicted, `font_mature` false |
| 1929 | `get_glyph_width agr1_zz` (no such glyph) | an error naming the glyph, nothing changed | as predicted: "No glyph named 'agr1_zz' was found." |
| 1930 | `get_kerning_groups glyphs=["agr1_a"]` (Claude Code) | — | the same reply as 1927, `cross_check` failure included |
| 1931 | `fontlab_status` (Claude Code) | — | `changes_by_font` two rows, both "Unnamed Regular": 3 and 8 |

Reading (one run): every prediction held. Antigravity called the ten read-only tools, eight of them for the first time in Antigravity (`get_current_font`, `list_glyphs`, `get_glyph_sidebearings`, `get_glyph_width`, `check_glyph_unicode`, `get_kerning`, `get_kerning_groups`, `check_notdef`), and wrote nothing: the counts stayed at 3 and 8 (1931). Two findings. (1) The change log keeps one row per font but labels it by name, so the closed AGY font (3 changes) and this font (8) show as two rows named "Unnamed Regular", and 1918's `other_changes` names the AGY font's changes "Unnamed Regular" as well. At 1909 Claude said in chat that the listener had filed the AGY font's changes under the new font by name; 1931 contradicts that. (2) In a font with no kerning group, `get_kerning_groups` gives the right answer but reports its cross-check as failed and tells the agent that no group is confirmed, because `getAllGroups()` returns `None` when no group exists (1531); the same through Claude Code (1930), so it does not depend on the client.

### 1932–1934 AG3: Antigravity's cached tool descriptions after a server update (2026-11-26, listener 0.217 / server 0.96, FontLab 8.9.5 in Demo mode)

Antigravity IDE with Gemini 4 Hydrogen Medium. Before the run, Antigravity was closed with the X, leaving no `agy.exe` process. Claude Code copied its 28 cached description files for comparison: all dated 17:02, none with the 0.96 wording. Server 0.96 was already in the repository. The predictions were stated in chat before each step. One run.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1932 | the user starts Antigravity, opens no conversation, makes no tool call; Claude Code compares the cache with the copy | all files rewritten; `fontlab_status.json` and `finish_changes.json` hold the 0.96 wording; `get_kerning.json` (unchanged in 0.96) rewritten with the same content | as predicted: all 28 dated 19:46, only those two changed, both with `same_name` and `in_front` |
| 1933 | a new conversation, only if 1932 showed no change | — | skipped |
| 1934 | Antigravity `fontlab_status`, in a new conversation | server 0.96, listener 0.216; `changes_by_font` one row "Unnamed Regular", no `same_name` | server 0.96 as predicted; **listener 0.217 and `changes_by_font` `[]` (predictions failed)**: the user had restarted the listener alone at 19:39:03, which Claude had not checked |

Reading (one run): a full restart of Antigravity refreshes its cached tool descriptions from the server, without a new conversation. Not tested: a server change while Antigravity runs. The failed predictions in 1934 come from an assumption Claude did not check, not from Antigravity.

### 1935–1944: the live checks of listener 0.217 / server 0.96 (2026-11-26, FontLab 8.9.5 in Demo mode)

Two clients, both on server 0.96: Claude Code, named `local-agent-mode` in FontLab's OUTPUT panel, and Antigravity IDE with Gemini 4 Hydrogen Medium, named `antigravity-client`. Listener 0.217 since 19:39:03; the listener alone was restarted, FontLab kept running. Start: the AG2 font alone (`agr1_a`, `agr1_b`, the pair −40). The predictions were stated in chat before the run. No stage needed a save. One run.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1935 | `fontlab_status` (Claude Code) | 0.217 / 0.96; `changes_by_font` `[]`; one font | as predicted |
| 1936 | `get_kerning_groups glyphs=["agr1_a"]` | `cross_check` "done", `group_count` 0 | as predicted (AG2 1927 gave "failed") |
| 1937 | `get_kerning agr1_a agr1_b` | −40, glyph : glyph | as predicted |
| 1938 | the user opens Arial; `get_kerning_groups glyphs=["o"]`; the user closes Arial | a confirmed group, "done" (the control) | as predicted: `o` in `e`, right, confirmed; 72 groups; matched by path |
| 1939 | `create_glyph agr2_a`, then `fontlab_status` | one row "Unnamed Regular", 1 change, no `same_name` | as predicted, 3 → 4 glyphs |
| 1940 | the user closes the AG2 font (X, Don't Save) and makes File > New Font; `fontlab_status` | FontLab asks about saving; one row, no `same_name` | as predicted |
| 1941 | Antigravity `create_glyph agr3_a` in the new font | created; OUTPUT names `antigravity-client` | as predicted, 1 → 2 glyphs. The OUTPUT line at 19:55:54 reads "create agr3_a: created (verified, glyphs 1 -> 2)", seen in the user's screenshot after the run. Approval was asked under the "Auto" preset. Two HTTP 503 errors, retried by Antigravity. |
| 1942 | Antigravity `finish_changes` | 1 change, `complete`; `other_changes` 1 by Claude Code, `same_name` true, `in_front` false | as predicted: by `local-agent-mode` at 19:53:01; approval asked; its summary named the time |
| 1943 | `fontlab_status` (Claude Code) | two rows "Unnamed Regular", both `same_name`; old `in_front` false, new true; different times | as predicted: 19:53:01 and 19:55:54 |
| 1944 | `finish_changes` (Claude Code) | 1 change, `complete`; `other_changes` 1 by `antigravity-client`, `same_name`, `in_front` true; `fonts_changed` the name once | as predicted |

Reading (one run): both findings of AG2 are fixed live. The cross-check runs in a font with no kerning group (1936) and still confirms a real group (1938). Same-named rows carry `same_name`, their times and `in_front`, in `changes_by_font` (1943) and in `other_changes` on both clients (1942, 1944). A new finding: `fonts_changed` lists a shared font name once although two fonts changed (1942, 1944; [WATCH-POINTS.md](WATCH-POINTS.md)). Not tested: a font not in front that is still open.

### 1945–1951: FC, the live checks of server 0.97 (2026-11-26, FontLab 8.9.5 in Demo mode)

One client, Claude Code (`local-agent-mode`), in a new session whose server process started on 0.97; listener 0.217 since 19:39:03, unchanged. Start: one font open, the unsaved "Unnamed Regular" of 1940 (`.notdef`, `agr3_a`); the listener's log held the two changes of 1939 (19:53:01, in the font closed at 1940) and 1941 (19:55:54). This server process had made no `finish_changes` call; `fontlab_status` does not move its bookmark (read in the code before the run). The predictions were stated in chat before each call. No stage needed a save. One run. Glyph prefix `fc97_`.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1945 | `finish_changes` | 0 in the package, `complete`, a reminder; `other_changes` two rows (19:53:01 `in_front` false, 19:55:54 true); `fonts_changed` two objects "Unnamed Regular", `same_name`, the same times and `in_front`; `fonts_changed_note` | as predicted |
| 1946 | `finish_changes` again (the control) | 0, `save_reminder` null, no `fonts_changed`, no `other_changes` | as predicted |
| 1947 | `create_font family="Unnamed"` | "Unnamed Regular", 2 fonts open, the new one in front; possibly a temporary tab name | as predicted: PostScript name `Unnamed-Regular`; FontLab's tab and FONTS panel showed "Unnamed1" (the user's screenshot) |
| 1948 | `create_glyph fc97_a` in the new font | created, 1 → 2 | as predicted, layer `Regular` |
| 1949 | the user clicks the older font's tab; `fontlab_status`, `list_glyphs` | 2 fonts; three rows "Unnamed Regular", all `same_name`; the new font's row `in_front` false, last change 21:01:50, first 21:01:46 only if `create_font` counts (less certain); `.notdef`, `agr3_a` | as predicted: the new font's row 2 changes, 21:01:46–21:01:50, so `create_font` counts as a change |
| 1950 | `create_glyph fc97_b` in the older font | created, 2 → 3 | as predicted, at 21:38:03 |
| 1951 | `finish_changes` | 3 changes, `complete`, no `other_changes`; `fonts_changed` two objects, `same_name`: the new font 21:01:46–21:01:50 `in_front` false, the older font `in_front` true; the note; the reminder | as predicted |

Reading (one run): server 0.97 lists each changed font once in `fonts_changed`, also when two share a name, with that package's times and `in_front`, whether the other font was closed (1945) or is still open (1951, the first live case of a same-named font not in front and still open). Not tested: a package across midnight (the times are compared as text), a log entry without a font key (stub only), Claude Desktop and Antigravity on 0.97, a save in between (Demo mode).

### 1952: the shape classes' transform and history names (2026-11-26, listener 0.217 / server 0.97, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

`/debug/classdir` on `flShape`, `flLayer`, `flShapeData`, `flContour`, `flNode` and `flGlyph`: the public names, then the docstrings of the transform and history members; nothing was called. A first docstring request with `doc=1` returned one character each (`doc` is a length limit); repeated with `doc=600`. No member is named "expand". Found: `flShape.applyTransform([QTransform transform])` (the argument optional), the same on `flLayer` and `flGlyph`; `flContour.applyTransform()`, no argument; `flNode.applyTransform(QTransform)` and `transformBy(QTransform tx[, QPointF origin])`; `flShape.ejectTo([bool clone=true[, bool apply_tx=true]])` returning `list(flShape)`, `eject(flShape)`, `decomposite()`; `getTransformationPermissions()` returning `(enbl_horz, enbl_vert, enbl_rotation)`; `prepareTransformationData()` and `resetTransformationData()` on the shape, layer and glyph; and on every class looked at, history members: `hasHistoryStates`, `currentHistoryState()` ("currentHistoryIx()"), `initialHistoryState()` ("initialHistoryIx()"), `historyStates(bool accepted_state)`, `restoreHistoryState(uint history_ix)`, `checkInitHistoryState(uint)`, `clearAboveHistory(uint)`, `hasHistoryState(uint)`. Facts: [topics/transforms-and-undo.md](topics/transforms-and-undo.md).

### 1953–1957 XT: FontLab's own Expand Transformation and its Undo (2026-11-26, listener 0.217 / server 0.97, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

The user closed both earlier test fonts and made a new font with File > New Font ("Unnamed Regular", one font open). The predictions were stated in chat before each call; the user made each GUI step alone. No stage needed a save. One run. Glyph prefix `xt`. The user's prediction before the run: Expand Transformation makes the modification permanent, with Edit > Undo, for GUI actions only, as the way back.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1953 | `create_glyph xt1_a`, `draw_polygon` the square (100, 0), (300, 0), (300, 200), (100, 200) | created with a layer; `verified`, left 100, ink width 200 | as predicted; advance width 0 (not predicted) |
| 1954 | `get_glyph_outline xt1_a` | `verified`, identity, the nodes as drawn, ink box x 100–300, y 0–200 | as predicted |
| 1955 | the user scales the element with the Element tool (asked for 150 % both ways; entered 150 % horizontally, 100 % vertically; the panel's sidebearings 150 / −450); read | m11 1.5, m22 1; drawn 150…450, raw 100…300; `verified`, left 150, ink width 300 | as predicted |
| 1956 | the user chooses Element > Expand Transformation; read | identity; raw 150…450; outline, left, ink width and ink box unchanged | as predicted; the Edit menu then offered "Undo Expand Transformation" |
| 1957 | the user chooses Edit > Undo Expand Transformation once; read | m11 1.5 again, raw 100…300, drawn 150…450, `verified` | as predicted |

Reading (one run): FontLab's own expansion moves the element transform into the nodes and leaves the identity; the outline does not move; Edit > Undo takes it back. Every result was a whole number, so rounding was not seen here (1981).

### 1958–1962 XT2: `applyTransform()` by probe, and Edit > Undo (2026-11-26, listener 0.218 / server 0.97, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

Listener 0.218 restarted before 1958 (the server unchanged; FontLab and Claude Desktop left running, the font of XT kept); `xt1_a` as after 1957. The predictions were stated in chat before each call. One run.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1958 | `fontlab_status` | listener 0.218, server 0.97, no `compatibility_note`, `changes_by_font` `[]` | as predicted |
| 1959 | `/debug/tryexpand?name=xt1_a&shape=0&how=noarg&go=yes` | identity; raw (150, 0), (450, 0), (450, 200), (150, 200); outcome "expanded"; drawn outline, ink box and sidebearings kept; no side effect; synced and marked; the same after the sync; the return value not predicted | as predicted; it returned `None`; the bottom nodes' y read −0.0 |
| 1960 | `get_glyph_outline xt1_a` | `verified`, identity, nodes 150…450 without `raw_x`, left 150, ink width 300 | as predicted |
| 1961 | the user opens the Edit menu, no click | Undo does not name the expansion; Redo may still read "Redo Expand Transformation" | **wrong:** "Undo Glyphbridge Expand", Redo greyed: the entry is the change mark's title, as "Glyphbridge Move Nodes" in 1023; FontLab's transform panel still showed 150 % (stale) |
| 1962 | the user chooses Edit > Undo Glyphbridge Expand once; read | (from 1023) the identity stays, raw 150…450, `verified` | as predicted; the transform panel caught up to 100 %; the menu was not seen afterwards |

Reading (one run): the probe's expansion equals the GUI's (1956). FontLab's Undo entry for it is only the mark's label; undoing it changes no data, as in 1023.

### 1963: `flItems` names only (2026-11-26, listener 0.218 / server 0.97, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

`/debug/classdir?name=flItems`: 172 public names, then docstrings; nothing was called. History-related: `notifyChangesApplied([QString title, flObject object / list(flObject)[, bool recursive=false]])`, `notifyEditActionStarted()`, `notifyEditActionFinished()`, `notifyHistoryChanged()`, `notifyUpdateHistory()`, `requestCheckHistoryInitIndex(flGlyphInfo)`; also `notifyEditingFinished()`, `notifyGlyphUpdated(uint packageId, uint glyphId)`, `notifyTransformStarted()`, `notifyNodeChanged(flNodeInfo)`.

### 1964–1970 XT3: FontLab's history values by probe (2026-11-26, listener 0.219 / server 0.97, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

Listener 0.219 restarted before 1964 (as before XT2). The predictions were stated in chat before each call. One run each. "Current" is `currentHistoryState()`; a list is `historyStates(True)`, equal to `historyStates(False)` unless said; the probe shows a list's first three items.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1964 | `fontlab_status`; `create_glyph` and `draw_polygon` `xt2_a`, `xt3_a`, `xt4_a` (the square of 1953) | 0.219, `changes_by_font` `[]`; three glyphs, `verified` | as predicted |
| 1965 | the user scales `xt2_a` (asked for 150 % / 100 %; entered 166 % / 177 %); `get_glyph_outline` | m11 1.66, m22 1.77; drawn x 166…498, y 0…354; raw 100…300; `verified` | as predicted |
| 1966 | `/debug/tryhistory?name=xt2_a&shape=0&go=yes` (a) | no crash; values as bools, numbers, lists or types; the glyph or layer `hasHistoryStates` true, current ≥ initial (low confidence); nothing changed | as predicted: glyph current 25, initial 22, [22, 25]; layer none (false, 0, []); shape current 29, initial 0, [0, 29, 28] |
| 1967 | the user chooses Element > Expand Transformation on `xt2_a`; `tryhistory` (b) | the glyph's or shape's current rises, one new number; layer none; identity | as predicted: shape current 30, 4 states ([0, 30, 29, …]); glyph 25 unchanged; layer none; identity; Expand Transformation then greyed |
| 1968 | the user scales `xt3_a` (222 % / 77 %); `/debug/tryexpand?name=xt3_a&shape=0&how=noarg&history=yes&go=yes` (c) | expanded (raw 222…666, 0…154), synced, marked; the shape's history unchanged before, after and after the sync; the glyph unchanged after the call, not predicted after the mark | as predicted: shape 32 throughout; glyph 26 → 33 after the sync and mark ([33, 23, 26]); layer none |
| 1969 | the user scales `xt4_a` (55 % / 144 %); the same with `&bracket=yes` (d) | both bracket calls without error; expanded (raw 55…165, 0…288); the glyph a new state after the mark; the shape none (low confidence) | as predicted: both calls returned `None`; shape 35 throughout; glyph 27 → 36 |
| 1970 | the user chooses Edit > Undo once ("Undo Glyphbridge Expand" before; "Undo Change Element Transform" and "Redo Glyphbridge Expand" after); `get_glyph_outline`, `tryhistory` | nothing reversed: identity, raw 55…165, `verified`; shape 35; the glyph perhaps 36 → 27 (low confidence) | as predicted: the data unchanged; glyph current 27, `historyStates(True)` [27, 24], `historyStates(False)` [27, 36, 24]; shape 35 |

Reading (one run each): a GUI edit records a state on the shape (1967); an API edit records none (1968), also inside the bracket (1969); the standard mark records one on the glyph only (1968, 1969), and Undo steps the glyph's history back without touching the shape, so the outline stays (1970). `historyStates(True)` holds the states up to the current one, `historyStates(False)` the undone ones too (1970). The lists are not in a fixed order ([22, 25] in 1966, [27, 24] in 1969). Before an API edit, the shape's current state is the one its last GUI edit recorded (1968, 1969).

### 1971–1981 XT4: the change mark's variants, Undo and Redo, rounding (2026-11-26, listener 0.220 / server 0.97, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

Listener 0.220 restarted before 1971 (as before XT2). The predictions were stated in chat before each call, except where a row says otherwise. One run each.

| # | Step | Predicted | Result |
|---|---|---|---|
| 1971 | `fontlab_status`; `xt5_a` and `xt6_a` created and drawn (the square of 1953) | 0.220, `changes_by_font` `[]`; `verified` | as predicted |
| 1972 | the user transforms `xt5_a` (X 23, Y −20, 147 % / 88 %); `/debug/tryexpand?name=xt5_a&shape=0&how=noarg&history=yes&mark=recursive&go=yes` (variant A) | identity, raw (170, −20)…(464, 156); `variant_mark` called with the glyph and `True`, no error, `glyph_has_changes` true; the standard mark not called; the shape unchanged after the call; the glyph a new state after the mark; the shape too (moderate to low confidence) | as predicted: glyph 39 → 44, layer 43 → 44, shape 43 → 44 (5 states); the layer held states for the first time |
| 1973 | the user chooses Edit > Undo once ("Undo Glyphbridge Expand" before; "Undo Move Element" and "Redo Glyphbridge Expand" after); read, `tryhistory` | **the expansion reversed** (moderate confidence): transform (1.47, 0, 0, 0.88, 23, −20), raw 100…300 / 0…200, drawn unchanged, `verified`; shape 43; the panel 147 % / 88 % | as predicted, in single precision (m11 1.4700000286, drawn x 170.0000029 and 464.0000086; the panel's right sidebearing −465); glyph 39, layer 43, shape 43; 44 kept in `historyStates(False)` |
| 1974 | the user chooses Edit > Redo Glyphbridge Expand once (unsure of the clicks; the menu then "Undo Glyphbridge Expand", Redo greyed); read, `tryhistory` | the expansion back: identity, raw 170…464 / −20…156, `verified`; current 44 | as predicted, exact values |
| 1975 | the user transforms `xt6_a` (X 10, Y 20, 130 % / 140 %, slant 5°, rotation 15°; read: m11 1.255704, m12 0.336465, m21 −0.244036, m22 1.383997, `verified`); the same call with `&mark=shape` (variant B) | expanded without rounding: raw (135.570, 53.646), (386.711, 120.939), (337.904, 397.739), (86.763, 330.446); the mark on the shape | **wrong:** `applyTransform()` rounded the nodes to whole units, (136, 54), (387, 121), (338, 398), (87, 330), already before the sync; outcome "other", the drawn outline moved by up to 0.446, the ink box moved; so the probe made no mark, as designed; no history state anywhere; sidebearings 87 / −387 after the sync |
| 1976 | `xt7_a` created and drawn; the user transforms it (X 20, Y 30, 150 % / 50 %); `&mark=shape` | raw (170, 30)…(470, 130); `variant_mark` with the shape and `False`, no error; the shape a new state; the glyph and layer none (low confidence) | as predicted: shape 56 → 57; glyph 52, layer none; `glyph_has_changes` true |
| 1977 | the user chooses Edit > Undo once ("Undo Glyphbridge Expand" before; "Undo Change Element Transform" and "Redo Glyphbridge Expand" after); read, `tryhistory` | before the click: reversed as in 1973; revised after the user's screenshot, before the read: the transform restored, the nodes not | the revised prediction: transform (1.5, 0, 0, 0.5, 20, 30), raw 170…470 / 30…130, **drawn 275…725 / 45…95**, the outline moved and stretched; shape 56; `verified` |
| 1978 | `xt8_a` created and drawn; the user gives it 1975's transform; read | the matrix and drawn nodes of `xt6_a`, `verified` | as predicted, number for number |
| 1979 | the user chose Edit > Undo by mistake instead of Element > Expand Transformation; read (predicted after the screenshot, before the read) | scale, slant and offset kept, no rotation, raw 100…300 | as predicted: (1.3, 0, 0.122484, 1.4, 10, 20), in single precision (left 139.9999952) |
| 1980 | the user chooses Edit > Redo Change Element Transform; read | 1978's matrix again, raw 100…300, perhaps in single precision | as predicted, differences below 0.000001 |
| 1981 | the user chooses Element > Expand Transformation; read | the GUI rounds as in 1975 (moderate confidence): (136, 54), (387, 121), (338, 398), (87, 330), identity | as predicted, node for node; left 87; Expand and Remove Transformation then greyed |

Reading (one run each): with the recursive mark FontLab records a state on the glyph, the layer and the shape after the API change, and the shape's earlier state from the GUI stays (1972); Edit > Undo then reverses the API expansion and Redo restores it (1973, 1974), the first Glyphbridge edit that Undo reversed. A mark on the shape alone records the transform only: Undo then brings the old transform back over the expanded nodes and damages the outline (1977). FontLab rounds expanded nodes to whole units, through the API (1975) and in its GUI (1981) alike. Undo restores values in single precision (1973, 1979). Not tested: the recursive mark after any other write, curves, components, several shapes, a saved font (Demo mode).

### 1982–2024 XT5: `expand_transformation` live (2026-11-27, listener 0.221 / server 0.98, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

The font of XT4 was kept ("Unnamed Regular", one font open, nothing to keep). It already held `xt5_a`, so the glyph prefix was `x5`, not the planned `xt5`. The listener had been restarted with 0.221 before 1982; the server was read running in a new session. The predictions were stated in chat before each call; the user made each GUI step alone and approved each expansion in chat after the three facts of its preview. No stage needed a save. One run each. Squares are 1953's: (100, 0), (300, 0), (300, 200), (100, 200).

| # | Step | Predicted | Result |
|---|---|---|---|
| 1982 | `fontlab_status` | 0.221 / 0.98, no `compatibility_note`, `changes_by_font` `[]` | as predicted |
| 1983 | `get_current_font` | 9 glyphs if XT4's font, 1 if new; the `.notdef` check says nothing (a font in progress) | 9 glyphs; "Say nothing about .notdef" |
| 1984 | `create_glyph` and `draw_polygon` the square: `x5_a`, `x5_b` | created with a layer; `verified`, left 100, ink width 200, advance width 0 | as predicted |
| 1985 | the user scales `x5_a` 150 % / 150 % (panel: X 0, Y 0, sidebearings 150 / −450); read | (1.5, 0, 0, 1.5, 0, 0); drawn 150…450 / 0…300, raw 100…300 / 0…200; `verified`; no `transform_notes` | as predicted |
| 1986 | **(a)** `expand_transformation(["x5_a"], preview=true)` | nothing changed; `old_transform` and "150 %" description; `new_nodes` (150, 0), (450, 0), (450, 300), (150, 300); shift 0, no `rounded_nodes`, no `half_cases`; `apply_with`; `undo_note` | as predicted |
| 1987 | read | as 1985 | as predicted |
| 1988 | **(b)** the expansion with `apply_with`, after the user's yes | `expanded`, `verified`, identity, the mark recursive | as predicted |
| 1989 | read | `verified`, identity, the new nodes without `raw_x`, left 150, ink width 300 | as predicted |
| 1990 | the user opens Edit (before: "Undo Glyphbridge Expand Transformation"), chooses Undo once (after: "Undo Change Element Transform", "Redo Glyphbridge Expand Transformation"); read | the menu wording as said; **the expansion reversed**: (1.5, 0, 0, 1.5, 0, 0) exact, raw 100…300 / 0…200, drawn unchanged, `verified` | as predicted; FontLab's transform panel showed 150 % before the Undo too (stale after the expansion, as in 1961) |
| 1991 | the user chooses Edit > Redo Glyphbridge Expand Transformation (after: "Undo Glyphbridge Expand Transformation", Redo greyed); read | identity, nodes 150…450 / 0…300 exact, `verified` | as predicted; the panel then showed 100 % |
| 1992 | the user gives `x5_b` 1975's transform (X 10, Y 20, 130 % / 140 %, slant 5°, rotation 15°; panel sidebearings 86 / −387); read | 1975's matrix and drawn nodes, `verified`, no `transform_notes` | as predicted, number for number; the description names only the rotation and the offset, not the scale or slant |
| 1993 | **(c)** preview of `x5_b` | `new_nodes` (136, 54), (387, 121), (338, 398), (87, 330); shift 0.446; four `rounded_nodes`; no `half_cases` | as predicted |
| 1994 | the expansion, after the user's yes | `expanded`, `verified`: FontLab's rounding equals the tool's | as predicted |
| 1995 | read | identity, those nodes, `verified`, left 87, ink width 300, ink box y 54…398 | as predicted |
| 1996 | `create_glyph x5_c`; `draw_path` (0, 0), (400, 0), a curve to (400, 400) with controls (503, 117), (503, 283), (0, 400) | created; `verified`, 6 nodes, left 0, ink width 477.25 | as predicted |
| 1997 | the user scales `x5_c` 123 % / 87 %; read | (1.23, 0, 0, 0.87, 0, 0); controls (618.69, 101.79), (618.69, 246.21); `verified`, ink width about 587.02; no `transform_notes` | as predicted (587.0175) |
| 1998 | **(d)** preview of `x5_c` | the controls to (619, 102), (619, 246), the on-curve nodes unchanged; shift 0.31; two `rounded_nodes` | as predicted |
| 1999 | the expansion, after the user's yes | `expanded`, `verified` (moderate confidence: FontLab had not been seen rounding control points; if not, `verified` false and `stopped_at`) | as predicted: **FontLab rounds control points too** |
| 2000 | read | identity, controls (619, 102), (619, 246), `verified`, ink width 587.25 | as predicted |
| 2001 | `create_glyph x5_d`, `draw_polygon` the square, `add_component x5_d` of `x5_a` at (500, 0) | created; `verified`; `placed`, `verified`, `existing_kept`, "temporary layer" | as predicted |
| 2002 | the user scales the square of `x5_d` alone 150 % / 150 % (the Elements panel lists the component above it); read | element 0 (1.5, …) drawn 150…450; element 1 the component, offset (500, 0), drawn 650…950; `verified` | as predicted; `source_in_step` true |
| 2003 | **(e)** preview of `x5_d` | shape 0 only, shift 0, `apply_with` shape 0 alone; nothing refused | as predicted |
| 2004 | the expansion, after the user's yes | `expanded`, `verified` (the component and its source unchanged) | as predicted |
| 2005 | read | element 0 identity 150…450; element 1 unchanged at (500, 0); `verified`, left 150, ink width 800 | as predicted |
| 2006 | `create_glyph` and `draw_polygon` the square: `x5_e`, `x5_f`, `x5_g` | three `verified` | as predicted |
| 2007 | the user scales `x5_e` 150 % / 150 %; read | **(i)** `verified`, no `transform_notes` | as predicted |
| 2008 | the user scales `x5_f` 110 % / 110 %; read | drawn 110…330 / 0…220, `verified`, `transform_notes` with the mention-once instruction | as predicted (kind "scale, rotation or slant"); x read 110.00000000000001 |
| 2009 | the user offsets `x5_g` by X 30 (Δ=(30,0)); read | drawn 130…330, `verified`, `transform_notes` | as predicted (kind "offset") |
| 2010 | **(f)** preview of `["x5_e", "x5_f", "x5_g"]` | three entries, every shift 0, `apply_with` of three | as predicted |
| 2011 | the expansion of the three, after the user's yes | each `expanded`, `verified`; `stopped_at` null; marks recursive | as predicted |
| 2012–2014 | reads | identity, the preview's nodes, `verified`, no `transform_notes` | as predicted |
| 2015 | **(g)** preview of `["x5_d"]` | refused: no plain shape carries a transform; shape 1 a component moved by an offset | as predicted; nothing changed |
| 2016 | preview of `x5_d` naming shape 1 (1, 0, 0, 1, 500, 0) | refused: a component of `x5_a`, its link to its source | as predicted; nothing changed |
| 2017 | `create_glyph x5_h`; the user draws one stroke with the Brush tool | created with a layer | as predicted |
| 2018 | preview of `["x5_h"]` | refused: shape 0 a Power Brush or other composite shape (F1) | as predicted; refused before any read of the outline |
| 2019 | `create_glyph x5_i`, `draw_polygon` the square; the user scales it 150 % / 150 % | `verified` | as predicted |
| 2020 | **(h)** `move_nodes x5_i` contour 0 node 0 from (150, 0) to (160, 0) | refused, nothing moved; the refusal offers `expand_transformation` | as predicted; a full stop is missing ("…such a glyph yet This shape…") |
| 2021 | preview of `["x5_i"]` | `apply_with` at (1.5, 0, 0, 1.5, 0, 0) | as predicted |
| 2022 | the user changes `x5_i` to 160 % / 160 %; the expansion with 2021's `apply_with` (not a preview) | refused: the transform is now 1.6, not 1.5 as sent | as predicted |
| 2023 | read | (1.6, 0, 0, 1.6, 0, 0), raw 100…300, `verified`: nothing changed | as predicted |
| 2024 | `finish_changes` | 23 changes (per call) or 25 (per glyph); `complete`; one font; no `other_changes`; the reminder | `complete`, 25 in the package; **`counts_disagree`: listener 23, server 25**; one font, no `other_changes`, the reminder |

Reading (one run each): `expand_transformation` previews, expands and verifies as designed, on a scaled, a rotated and slanted, and a curved shape, beside a component moved by an offset, and on a list of three glyphs. FontLab rounds expanded control points to whole units as it rounds on-curve nodes (1999), and its rounding equalled the tool's prediction each time (1994, 1999). **Edit > Undo reversed the tool's expansion and Redo restored it (1990, 1991), the first product tool whose edit Undo reverses.** The refusals of a component, a Power Brush glyph and a stale transform changed nothing (2015–2023), and `move_nodes` offers the expansion (2020). Findings: the change log counts one entry per expansion call, the server one per glyph (2024); `undo_note` still says the live check is to come; a general transform's description leaves out its scale and slant (1992); the refusals say "nothing was changed" twice (2015, 2016, 2018, 2022); a full stop is missing in `move_nodes`' refusal (2020). Not isolated: FontLab's save question after an expansion alone, since the tool writes of the setup had marked the font already; `glyph_has_changes` read true after every expansion, but it is information only (668, [topics/server-and-endpoints.md](topics/server-and-endpoints.md) §2). Not tested: Undo after a list (one entry or three), several transformed shapes in one glyph, quadratic outlines, other masters, several fonts, a saved font.

### 2025–2039 XT6: the live checks of server 0.99 (2026-11-27, listener 0.221 / server 0.99, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

The font of XT5 was kept ("Unnamed Regular", one font open, nothing to keep). The listener ran on from XT5 (started 11:44:14); server 0.99 was read running by `fontlab_status` in a new session before 2025 (listener 0.221, `changes_by_font` 23 for the font). The predictions were stated in chat before each call; the user made the one GUI step and approved the expansion in chat after the three facts of its preview. No stage needed a save. One run each. The new glyph's prefix was `x6`. Squares are 1953's: (100, 0), (300, 0), (300, 200), (100, 200).

| # | Step | Predicted | Result |
|---|---|---|---|
| 2025 | `list_glyphs` | 18 glyphs: `.notdef`, `xt1_a` to `xt8_a`, `x5_a` to `x5_i` | as predicted |
| 2026 | reads of `x5_i`, `xt7_a`, `xt8_a` | `x5_i` (1.6, 0, 0, 1.6, 0, 0), drawn 160…480 / 0…320; `xt7_a` (1.5, 0, 0, 0.5, 20, 30), drawn 275…725 / 45…95 (1977's damaged outline); `xt8_a` identity, left 87 (the control); all `verified`, no `transform_notes` | as predicted, number for number |
| 2027 | **(5)** `move_nodes x5_i` contour 0 node 0 from (160, 0) to (170, 0) | refused, nothing moved; "…does not support such a glyph yet." with a full stop, then the offer; "nothing was moved" at most once | as predicted: once, at the front; the reply says "carries an element transform" twice (the listener's reason and the offer's first sentence) |
| 2028 | read | as 2026 | as predicted |
| 2029 | **(4)** preview of `x5_d` naming shape 1 (1, 0, 0, 1, 500, 0) | refused: "expand_transformation: nothing was changed: x5_d: shape 1 is a component of 'x5_a'; expanding a component would break its link to its source glyph, and expand_transformation does not do it yet" | as predicted, word for word |
| 2030 | read | as 2005, `verified`, `source_in_step` true | as predicted; the component's pure offset is described as "scale 100.00% horizontally, 100.00% vertically; offset (500, 0)" (not new in 0.99) |
| 2031 | **(2)** preview of `["x5_i", "xt7_a"]` | nothing changed; new nodes (160, 0)…(160, 320) and (275, 45)…(275, 95); shift 0, no `rounded_nodes`; `apply_with` of two; the new `undo_note` ("took back … in testing (one run)") | as predicted |
| 2032 | **(1)** the expansion with `apply_with`, after the user's yes | both `expanded`, `verified`, `stopped_at` null, the mark recursive | as predicted |
| 2033–2034 | reads | identity, the preview's nodes, `verified`; left 160 / ink width 320 and 275 / 450 | as predicted |
| 2035 | `finish_changes` | 1 in the package, no `counts_disagree`, `complete`, one font; `other_changes` the 23 of XT5 (moderate confidence); the reminder | as predicted: `other_changes` by `local-agent-mode`, 23, 11:48:03–13:24:12 |
| 2036 | `create_glyph x6_a`; `draw_polygon` the square | created with a layer, no Unicode; `verified`, left 100, ink width 200, advance width 0 | as predicted |
| 2037 | the user gives `x6_a` 1975's transform (X 10, Y 20, 130 % / 140 %, slant 5°, rotation 15°; panel sidebearings 86 / −387, Elements panel Δ=(10,20)) | – | as asked |
| 2038 | **(3)** read | 1975's matrix, offset (10, 20), drawn (135.570, 53.646) … (86.763, 330.446), `verified`, no `transform_notes`; "scale 130.00% horizontally, 140.00% vertically; rotation 15.00 degrees; slant 5.00 degrees; offset (10, 20)" (the slant's sign moderate confidence) | as predicted, number for number |
| 2039 | `finish_changes` | 2 in the package, `complete`, one font; no `other_changes` (moderate confidence) | as predicted |

Reading (one run each): the five findings of XT5 are fixed live. An expansion of two glyphs in one call counts one change on both sides (2035); `undo_note` gives the live result (2031); a rotated and slanted shape is described by its scale, rotation and slant as FontLab's panel shows them (2038); an `expand_transformation` refusal says "nothing was changed" once (2029); the edit tools' offer follows a full stop (2027). Seen, not findings of 0.99: a pure offset is described with a scale of 100 % (2030); the `move_nodes` refusal says "carries an element transform" twice (2027). Not tested: Edit > Undo after an expansion of several glyphs; FontLab's save question after an expansion alone (the font was marked already).

### 2040–2045 W2: Windows controls for the Mac visit (2026-11-27, listener 0.221 / server 0.99, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

Step W2 of [archive/MAC-SESSION-PLAN-visit-2026-11-30.md](archive/MAC-SESSION-PLAN-visit-2026-11-30.md): the Windows values that the Mac's M24, M25 and M9 are compared with. The font of XT6 was open ("Unnamed Regular", one font, nothing to keep); nothing was written. `fontlab_status` before 2040: listener 0.221, server 0.99. The predictions were stated in chat before each run. The user ran the commands in PowerShell (`curl.exe`, the instrument the Mac steps use) and made the GUI steps.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2040 | 12 calls of `/health`, 5 s apart, FontLab in front | each under 0.05 s | **void**: the user switched between FontLab and PowerShell during the run. Seen: 0.0084–0.0272 s |
| 2041 | the same, FontLab in front for the whole run after the first call | each under 0.05 s; under the hypothesis that the levels of 2040 follow the window in front, all near 0.010 s | under 0.05 s as predicted: 0.0089–0.0324 s (calls 2–12: 0.0089–0.0285 s; call 1 may have run before the user reached FontLab). Both levels, about 0.010 s and about 0.025 s, occur with FontLab in front: **the hypothesis is dropped** |
| 2042 | the same, FontLab minimized for the whole run | each under 0.05 s, the range of 2041 | as predicted: 0.0092–0.0273 s, the same two levels |
| 2043 | 12 quick calls, then `/shutdown`, then the listener run again at once | it starts again, no "Could not bind" | **void**: the command returned within about a second, before the user expected it (the request had not said so); delay unknown. Seen: `Listener stopped.`, then started without an error |
| 2044 | as 2043, the mouse on Run before Enter | as 2043 | as predicted: `Listener stopped.`, `v0.221`, `Listener started on http://127.0.0.1:8765`, no "Could not bind"; the seconds between Enter and Run were not reported |
| 2045 | `import sys, platform; print(sys.version, sys.platform, platform.machine())` in a new script of the Scripting panel | `win32`, `AMD64`, the version not predicted; the listener keeps running | `3.11.3 (tags/v3.11.3:f3909b8, Apr  4 2023, 23:49:59) [MSC v.1934 64 bit (AMD64)] win32 AMD64`; `/version` answered 0.221 afterwards |

Reading (one run each): on Windows, minimizing FontLab does not slow the listener's replies (2041, 2042), and the listener starts again at once after `/shutdown` and recent connections (2044; also 2043). FontLab 8.9.5 on Windows embeds Python 3.11.3, 64-bit (2045). The two levels of reply time are not explained; a wait for the listener's next 25 ms poll is the likely cause, not tested. Not explained: FontLab's OUTPUT shows `Connected at 16:22:51 - first request (GET /health)` after the restart of 2043, although the agent's check in between called `/version`. Not tested: FontLab hidden behind another window, longer idle times, a write while minimized.

### 2046–2069 MM: the tools on a font with two masters (planned and run 2026-11-27; listener 0.221 / server 0.99, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

**Why:** the agent's answer to the user's question of 2026-11-27, which one thing brings Glyphbridge closest to facing the world: honest and safe behaviour on fonts with several masters; the user asked for this plan. Every test so far used one master. **What the code does (listener 0.221, read 2026-11-27):** every glyph read and write works on `flGlyph.activeLayer`; only `create_glyph`'s layer (one master needed, listener line 1078) and `add_component` (one master; exactly one layer, the active one) check, and the kerning tools report `master` and `master_count`. **Question:** which master's layer is `activeLayer`, does it follow the master shown in FontLab, and does a write touch the other master? **No build, no restart** (the listener, the server, the AI app and FontLab stay running). **No File > Save stage**, so completable in Demo mode. Every stage is re-runnable on a new font with a new prefix (`mm1_`, then `mm2_`). The predictions below were stated in chat before any run; the reserved numbers not used stay free for repeats.

**Stage 0 (set-up, one GUI action at a time).** The user closes the XT6 font ("Unnamed Regular", nothing to keep) with the X at the left of its title, without saving, then File > New Font; nothing else. The agent runs `fontlab_status`: *predicted* listener 0.221, server 0.99, one font. **Result:** as predicted, read twice: with no font open (`font_open` false, `changes_by_font` empty since the listener started at 20:34:03, test 2044), then after File > New Font ("Unnamed Regular", path null, one font).

**Stage 1, one master (baseline).** Rows marked *added* were not in the plan; their predictions were stated in chat before each run, as were all others.

| # | Call | Predicted | Result |
|---|---|---|---|
| 2046 | `draw_polygon mm1_a`, square x 100..400, y 0..300, width 500 | `verified`, layer `Regular` from the package master | **refused**, nothing changed: no glyph `mm1_a` (the plan lacked `create_glyph`, and drawing sets no width). Run again after 2046a: `verified`, 1 shape, 1 contour, 4 nodes, left 100, no `layer_created`; advance width **0** (not predicted) |
| 2046a | *added:* `create_glyph mm1_a` | created, one layer `Regular`, no `layer_note` | as predicted: `layer_created` `Regular`, `layer_name_source` "package master"; the mark: `glyph_has_changes` false |
| 2046b | *added:* `set_glyph_width mm1_a 500` | 0 → 500, right sidebearing 100 | 0 → 500, modern route, outline untouched; right 100 seen in FontLab after 2054 |
| 2047a, 2047, 2047b | *added (a, b):* the same three for `mm1_b` | as for `mm1_a` | as predicted; `layer_name_source` "other glyphs"; the mark after creation: `glyph_has_changes` true (false for `mm1_a`, not explained) |
| 2048 | `set_kerning mm1_a:mm1_b -50` | set, master `Regular`, `master_count` 1 | as predicted: none → −50, table 0 → 1 entry |
| 2049 | `/debug/trylayer?name=mm1_a&stage=state` (read only, no `go`) | `layers_len` 1, active layer `Regular`; in chat also `bodyLayer` `Regular`, `advanceWidth` 500 | `layers_len` 1, active `Regular`, `advanceWidth` 500, legacy view 1 layer, 1 contour, 4 nodes; **`bodyLayer` None** (`hasBody` true); the legacy `font.master` an `fgLayer` with an empty name (not predicted) |

**Stage 2 (GUI, after 2049).** The user adds a second master in their usual way (for example Font Info's Masters section), named `Bold`, changes no glyph, and reports the master names and which master FontLab shows as current. **Run:** the user opened FontLab's Add Layer dialog; on the agent's request: name `Bold`, All glyphs, Add font master ticked, If layer exists: Skip, "Fill new layer with content of this font" unticked (an empty master as one known state; the predictions of 2051 and 2052 were changed to "empty" and "open" before the run). No message or dialog. The title read "Unnamed: Bold"; Layers & Masters listed only `Bold`, since `.notdef` was selected (2054).

**Stage 3, reads:**

| # | Call | Predicted | Result |
|---|---|---|---|
| 2050 | `trylayer state` on `mm1_a` | `layers_len` 2; the active layer is the master the user named as current (**the key question**) | as predicted: `layers_len` 2, active `Bold`, the master in the title; the legacy view 2 layers, 0 contours |
| 2051 | `get_glyph_outline mm1_a` | `verified`, the square, if the new master copied the outline; **open**: it may be empty. Revised before the run (empty master): empty, no master named | as revised: `empty: true`, "This glyph has no contours of its own", no master named, `font` "Unnamed Regular", while `Regular` held the square |
| 2052 | `get_glyph_width mm1_a` | 500 if copied; open otherwise | 500: the new layer took the width, not the outline |
| 2053 | `get_kerning mm1_a:mm1_b` | `master_count` 2; −50 when the current master is `Regular`; **open** for `Bold` | master `Bold`, `master_count` 2, −50 glyph : glyph; `Bold`'s own table (2060) |
| 2054 | the user switches FontLab to the other master (one action); `trylayer state` again | the active layer follows the master shown in FontLab | the user selected `mm1_a` in the grid (Layers & Masters then listed `Regular` and `Bold`) and clicked `Regular` there: the title read "Unnamed: Regular" and both glyphs showed their squares, so the font's master switched. A read-only lookup (`&layer=Regular`, no create): `mm1_a` has a `Regular` layer, `.notdef` only `Bold`. `trylayer`: active `Regular` on `mm1_a` and `mm1_b`, as predicted; **the legacy view 0 contours, 0 nodes on both** (predicted 1 contour, 4 nodes) |
| 2055 | `get_glyph_outline mm1_a` again | reads the other master's layer; the reply names no master (the honesty gap) | as predicted: the square, `verified`, no master named |

**Stage 4, writes, one variable each.** Each write runs with a known current master; after each, the user switches masters, reads the width or the nodes in FontLab (the oracle), and switches back.

| # | Call | Predicted | Result |
|---|---|---|---|
| 2056 | `set_glyph_width mm1_a 600` | `verified` 600 on the active master only; the other keeps its width; the reply names no master | reply 500 → 600, no master named; FontLab: `Regular` 100 / 600 / 200, **`Bold` 0 / 600 / 0** (predicted 500) |
| 2056a | *added:* the user types 550 in the width field, `Bold` current | `Bold` 550; then `Regular` 550 (A, one shared width) or 600 (B, the tool wrote every master) | `Bold` 550; `Regular` 600, right 200: not A |
| 2056b | *added:* `set_glyph_width mm1_a 620`, `Regular` current | under B, `Bold` 620 | `Regular` 100 / 620 / 220; **`Bold` kept 550**: B dropped |
| 2056c | *added:* the user types 650 for `mm1_b` on `Regular` (its `Bold` layer empty, its width never set) | under C (an empty master layer whose width was never set follows the layer with the outline), `Bold` 650 | as predicted: `Regular` 100 / 650 / 250, `Bold` 650 |
| 2057 | `set_glyph_sidebearings mm1_b` LSB 50 (run with right 250, `Regular` current) | the same pattern; width 650 → 600; under C, `Bold` 600, 0 / 0 | as predicted: reply 100 → 50, right 250, width 650 → 600, synced; `Regular` 50 / 600 / 250, `Bold` 0 / 600 / 0 |
| 2058 | `move_nodes mm1_a`, one node +20 in x (contour 0 node 1, (400,0) → (420,0), `Regular` current) | moved on the active master only; computed right 200, width 620; FontLab's sidebearings may lag; `Bold` 0 / 550 / 0 | as predicted, `nodes_match`; FontLab 100 / 620 / 220; `Bold` 0 / 550 / 0. **Not predicted:** `synced_with_fontlab` false, verdict `at_risk`, no change mark; OUTPUT "NOT synced with FontLab" |
| 2059 | `add_contours mm1_b`, one square (x 400..450, y 400..450, `expected_contours` 1, `Regular` current) | added on the active master only, so the masters' contour counts differ; whether FontLab flags the glyph as incompatible: **open**; in chat: computed right 150, `at_risk` and no mark as in 2058, `Bold` 0 / 600 / 0 | as predicted; FontLab 50 / 600 / 250 and ELEMENTS 4/4 until a switch to `Bold` and back, then 50 / 600 / 150 and two contours; no incompatibility mark seen |
| 2060 | `set_kerning mm1_a:mm1_b -80` | written to the current master's table only; run with `Bold` current: master `Bold`, before −50, after −80; `Regular` open | as predicted, marked through `mm1_a`; the KERNING panel −80 on `Bold`, **−50 on `Regular`**: one table per master |
| 2060a | *added:* `get_kerning`, `Regular` current | master `Regular`, −50 | as predicted |
| 2060b | *added:* `trylayer state` on `mm1_a` and `mm1_b`, `Regular` current | open: legacy 0 contours, or the outline | 0 contours, 0 nodes on both: the switch refreshed FontLab's display, not the legacy view |
| 2061 | `create_glyph mm1_c` | created with **no layer** (the one-master check), `layer_note` in the reply | as predicted (`layer_note`: "this font has 2 masters"); no mark; the display refresh skipped to protect `mm1_a` and `mm1_b`, said in the reply; `mm1_c` did not appear in the grid |
| 2062 | `draw_polygon mm1_c` | **open**: refused for no layer, or a layer for one master only | refused, nothing changed: "the glyphs of this font have different layer names (['Bold', 'Regular'])" |

`finish_changes` after 2062: 14 changes, 0 uncertain, `change_record` complete (predicted 14).

**Reading** (one run each unless stated; facts: [topics/masters.md](topics/masters.md)): every tool write went to the current master only, and each master has its own kerning table. An empty master layer whose width was never set follows the width of the layer with the outline, after a GUI edit as after a tool edit (2056, 2056c, 2057). Replies name no master, except the kerning tools' (2051). The legacy view stayed empty after the switch to `Regular` (2054, 2060b), so outline edits there read as not synced and leave the font unmarked (2058, 2059). A new glyph gets no layer, and drawing into it is refused (2061, 2062).

**Not in this plan:** Add Component on `mm1_c` (FontLab crashes on a glyph with no layer, [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §9); `delete_glyph`, the `remove_*` tools, `expand_transformation` (a later round, once the pattern is known); FontLab's edit-all-masters modes. **After the run:** record each finding, then the guard design goes to the user one question at a time: (A) refuse every write with several masters, (B) write the active master and name it in the reply, (C) a mix per tool; the refusal register ([topics/refusals.md](topics/refusals.md)) gets the matching rows.

### 2070–2076a MR: which master the legacy view shows (2026-11-27; the MM font; listener 0.221 / server 0.99, FontLab 8.9.5 in Demo mode)

**Why:** design question 3 (the sync check on outline edits, [DECISIONS.md](DECISIONS.md), 2026-11-27): the legacy view showed 0 nodes after the switch to `Regular` (MM 2054), so outline edits there read as not synced. **Idea:** give `mm1_b` 8 nodes on `Regular` and 4 on `Bold`, so the legacy node count names the master it shows. No build, no save stage. Predictions stated in chat before each step.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2070 | the user clicks `Bold` in Layers & Masters | title "Unnamed: Bold" | as predicted; `mm1_b` 0 / 600 / 0 |
| 2071 | `draw_polygon mm1_b`, square x 100..300, y 0..200 | into `Bold`'s empty layer, `verified`, 4 nodes; synced if the legacy view shows `Bold`; open: whether the empty-glyph check allows it, `Regular` holding an outline | as predicted: `verified`, **synced**, marked; the check looks at the current master's layer only |
| 2072 | `trylayer state` on `mm1_b`, `Bold` current | legacy 4 nodes, active `Bold` | as predicted |
| 2073 | the user clicks `Regular` | title "Unnamed: Regular" | as predicted; 50 / 600 / 150 |
| 2074 | `trylayer state`, `Regular` current (the key reading) | legacy 4 (stuck on `Bold`), 8 (follows) or 0 (nothing); predicted 4 | **4**, 1 contour: the legacy view shows `Bold`; modern active `Regular` |
| 2075 | the user opens `mm1_b` in an editor tab | the tab on `Regular` | as predicted; `Bold`'s square shown faintly behind |
| 2076, 2076a | `trylayer state`, `get_glyph_width mm1_b`, `trylayer state` again | open: legacy 8 if the editor made it follow | legacy **4** both times; width 600 |

**Reading** (one run): the legacy view stays on `Bold`, also with the glyph open in an editor and after further requests, so the replies' advice "open the glyph, then send any request" does not sync anything on this font. Not told apart: the master added last, or a layer by position.

### 2077–2079a MR2: does `font.update()` lose the edits on `Regular`? (2026-11-27; the same font)

**Why:** the sync check exists because the legacy `font.update()` threw away unsynced modern edits in one-master tests (332–496). Gated probe on the user's go-ahead; `Regular` current, `mm1_b`'s editor tab still open.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2077 | `/debug/trycreate?name=mm1_d&how=legacy_update&go=yes` (createGlyph, then ONE `font.update()`) | `mm1_d` created, no error | as predicted (4 → 5 glyphs) |
| 2078 | `get_glyph_outline mm1_a` | open: node 1 at (420, 0) if a false alarm; (400, 0) or gone if real | **(420, 0)**, `verified`; FontLab's sidebearings now current (not predicted) |
| 2079 | `get_glyph_outline mm1_b` | open: 2 contours if a false alarm | **2 contours, 8 nodes**, `verified` |
| 2079a | `trylayer state` on `mm1_a`, `mm1_b`, `mm1_d` | no prediction stated for the reads; for the FontLab check: `Regular` two squares, `Bold` one | legacy unchanged (0 and 4 nodes: `Bold`); `mm1_d` 0 layers. In FontLab, as predicted, with `Bold` current: `mm1_b` shows `Bold`'s square, 100 / 600 / 300, `Regular`'s two squares faint behind; the `Regular` row's dot turned blue (meaning unknown) |

**Reading** (one run, straight contours): `font.update()` lost neither `Regular`'s edits nor `Bold`'s outline; the "not synced" verdicts of 2058 and 2059 compared `Regular`'s nodes with `Bold`'s.

### 2080–2088 MR3: layers for a new glyph (2026-11-27; the same font)

**Why:** design question 4 (a layer for every master). The user closed `mm1_b`'s editor tab before 2080.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2080 | the user: Font > New Glyph…, `mm1_g`, Create Blank, `Bold` current | in the grid | as predicted, width 500; `mm1_c` and `mm1_d` now showed in the grid too (after the tab close and New Glyph; cause not isolated). The dialog's options were not reported |
| 2081 | the user selects `mm1_g` | open: `Regular` and `Bold`, or `Bold` only | **`Regular` and `Bold`** |
| 2082 | `trylayer state` on `mm1_g` (`&layer=Regular`, no create) | `layers_len` 2, active `Bold`, 500 | as predicted; `hasBody` false (not predicted) |
| 2083 | gated: `trylayer stage=create&method=findLayerCreate&layer=Regular&go=yes` on `mm1_d` | a `Regular` layer, `layers_len` 1; open: active `Regular` or None | as predicted; **active `Regular`** (the only layer); width 0; the legacy view 0 layers |
| 2084 | the same with `layer=Bold` | refused by the probe's guard (a modern layer exists), nothing called | as predicted |
| 2085 | the user selects `mm1_d` | one row, `Regular`; width 0 | as predicted. **Not predicted:** the title changed to "Unnamed: Regular" and the KERNING panel to −50 (the user only clicked `mm1_d`) |
| 2086 | `trylayer state` on four glyphs | active `Regular` everywhere (font-wide switch) | **failed:** `mm1_a`, `mm1_b`, `mm1_g` active `Bold`; `mm1_d` `Regular` |
| 2087 | `get_kerning mm1_a:mm1_b` | open: `Regular` −50 or `Bold` −80 | master **`Regular`**, −50: kerning follows the title |
| 2088 | the user selects `mm1_g`; `get_kerning`, `trylayer state` on four glyphs | open | title "Unnamed: Bold", panel −80; `get_kerning` `Bold` −80; glyphs as in 2086 |

**Reading** (one observation each): FontLab's New Glyph makes a layer for every master; `findLayerCreate` adds a first layer, which becomes active. Selecting a glyph without the current master's layer moved FontLab's current master (title, KERNING panel, the kerning tools) while the other glyphs kept their active layer: a split in which glyph and kerning tools would write different masters; selecting a glyph with both layers ended it. Not repeated, no control yet.

### 2089–2094 MR4: names only, and kerning read by master name (2026-11-27; the same font, `Bold` current; listener 0.221)

**Why:** Part A of the research for design d ([DECISIONS.md](DECISIONS.md), 2026-11-27): which members a probe may use, per the proving steps of [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §10. No build; predictions stated in chat before each step.

| # | Call | Predicted | Result |
|---|---|---|---|
| 2089 | `/debug/moddir?module=fontlab&name=flLayer` (names only) | a per-layer width member (`advanceWidth`), a bounds or margin getter | `advanceWidth` ("double"), `inkBox`, `boundingBox`, `isMasterLayer()`, `isActive()`, `setActive()`, `getMasterPosition`; no sidebearing getter |
| 2090 | the same, `flGlyph` | `findLayer`, `getLayerByName`, `findLayerCreate`, `addLayer`, `activeLayer`; open: an active-layer setter | as predicted, plus `addLayers(list(flLayer))`, `setLayers`, `updateActiveLayer(bool)`, `removeLayer`; no setter named for the active layer |
| 2091 | the same, `flPackage` | `master`, `masters`, `kerning`; open: a call that sets the current master | **`setMaster(string name[, bool notify = false])`**, `defaultMaster`, `hasMaster`, `mastersCount`, `addMaster`, `removeMaster` |
| 2092 | the same, `flWorkspace` | open | nothing about masters |
| 2093 | gated `/debug/trypkgkern?a=mm1_a&b=mm1_b&master=Regular&go=yes` | −50, while FontLab shows `Bold` | **−50**, table size unchanged; the legacy `font.kerning` holds no pair |
| 2094 | the same with `master=Bold` | −80 | **−80** |

**Reading:** reading kerning by master name works today (one run each). The probe of listener 0.222 (`/debug/trymaster`, [CHANGELOG.md](CHANGELOG.md)) uses only members named here or proven earlier.

### 2095–2114 MR5: the live checks of listener 0.222, `/debug/trymaster` (planned 2026-11-27, run 2026-11-28; listener 0.222 / server 0.99, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab)

**Why:** Part C of the research for design d ([DECISIONS.md](DECISIONS.md), 2026-11-27): can a width, a kerning table and a layer be written by master name, and can the current master be set? **Set-up:** only the listener restarted (FontLab and Claude Desktop kept running); `fontlab_status` read 0.222 / 0.99 with the MM font open, then no font after the user closed it without saving, then "Unnamed Regular" after File > New Font. Every prediction was stated in chat before its call; FontLab's numbers come from the user's screenshots (the title, Layers & Masters, the bottom bar's left / width / right, the KERNING panel). The gated calls 2101–2108 were approved in advance, 2109–2110 and the reads of 2113 separately; two read-only `state` reads after 2106 were announced in chat but not in the approved list. No save stage.

| # | Call or action | Predicted | Result |
|---|---|---|---|
| 2095 | `create_glyph mr5_a`, `mr5_b` (one master) | created, `layer_created` `Regular`, no Unicode | as predicted; synced and marked |
| 2096 | `draw_polygon` squares, `mr5_a` (100,0)–(400,300), `mr5_b` (150,0)–(350,200) | `verified`, 1 shape, 4 nodes; left 100 and 150, ink width 300 and 200; the advance not predicted | as predicted; advance 0 on both |
| 2097 | `set_glyph_width` 500 on both | 500, verified, marked | as predicted (0 → 500, modern route) |
| 2098 | `set_kerning mr5_a mr5_b −50` | before none, after −50, `master` `Regular`, `master_count` 1 | as predicted |
| 2099 | the user: Add Layer `Bold`, All glyphs, Add font master, If layer exists: Skip, not filled, not rasterized (dialog checked by screenshot) | no message; title "Unnamed: Bold" | as predicted; grid thumbnails empty; **the KERNING panel showed −50 with `Bold` current** |
| 2100 | `draw_polygon` on `Bold`: `mr5_a` (50,0)–(450,400), `mr5_b` (100,0)–(400,300) | allowed (empty `Bold` layer), `verified`, synced, marked; left 50 and 100, ink 400 and 300; advance 500 (2056c, less firm) | as predicted; sidebearings 50 / 50 and 100 / 100 |
| 2101 | `trymaster state mr5_a` | masters `Regular`, `Bold`; current `Bold`; default `Regular`; active `Bold`, 2 layers; `Regular` 500, ink x 100–400, 100 / 100; `Bold` 500, ink x 50–450, 50 / 50 | every number as predicted; **`isMasterLayer` and `isActive` raised "'bool' object is not callable": they are properties**, their values not read |
| 2102 | `trymaster width mr5_a`, master `Regular`, 600, `Bold` current | `Regular` 600, right 200; `Bold` 500; active and current `Bold`; less firm: `Bold` following | as predicted, `Update` without error; the user selected `mr5_a`: title "Unnamed: Bold", bottom bar 50 / 500 / 50, no split |
| 2103 | `trymaster kern mr5_a mr5_b`, master `Regular`, −30, `Bold` current | before both −50 (the new master copied the table); after `Regular` −30, `Bold` −50 | as predicted; table sizes 1 throughout, current `Bold` |
| 2104 | `create_glyph mr5_c` (two masters) | created, no layer, `layer_note` | as predicted; not marked, `save_question_note` |
| 2105 | `trymaster addlayer mr5_c`, master `Regular`, `Bold` current | 1 layer `Regular`, width 0, active `Regular` (as 2083); the rebuilt wrapper the same | as predicted |
| 2106 | the same, master `Bold`; then the user selects `mr5_c` | 2 layers, `Bold` width 0; active open (leaning `Regular`); after the selection no split, title "Unnamed: Bold" | active **stayed `Regular`**, as leaned; **the selection failed the prediction:** title "Unnamed: Regular", Layers & Masters `Regular`, KERNING **−30**; two `state` reads: `pkg.master` `Regular`, `mr5_a` active `Bold` (split), `mr5_c` active `Regular` |
| 2107 | `trymaster setmaster Regular notify=0` | no error, master `Regular`, active layers unchanged | as predicted (`mr5_a`, `mr5_b` `Bold`; `mr5_c` `Regular`) |
| 2108 | the same with `notify=1` | all three active layers `Regular` | **failed:** none changed |
| 2109 | `setmaster Bold notify=1` (control: a different master) | all `Bold`, master `Bold`; title "Unnamed: Bold" | **`pkg.master` `Bold`, active layers unchanged; the title stayed "Unnamed: Regular"**, Layers & Masters `Regular`, KERNING −30 (`mr5_c` still selected) |
| 2110 | `setmaster Regular notify=1` | master `Regular`, active layers unchanged, title unchanged | as predicted |
| 2111 | the user selects `mr5_a` (active `Bold`), control for 2106 | title "Unnamed: Bold", 50 / 500 / 50, KERNING −50 | as predicted |
| 2112 | the user clicks `Regular` in Layers & Masters, `mr5_a` selected | title "Unnamed: Regular", **100 / 600 / 200**, KERNING −30 | as predicted |
| 2113 | `trymaster state` on `mr5_a`, `mr5_b`, `mr5_c` | master and all three active layers `Regular` | as predicted; **not predicted: `mr5_a`'s `Bold` width read 600** (500 at 2102 and 2111); `mr5_b` 500 / 500, `mr5_c` 0 / 0 |
| 2114 | the user clicks `Bold`, `mr5_a` selected | 50 / 600 / 150 if the follow is real | as predicted: title "Unnamed: Bold", **50 / 600 / 150**, KERNING −50 |

`finish_changes` counted 10 changes (three creates, four drawings, two widths, one kerning write), `change_record` complete; the probe's writes are not in the change log. The font holds nothing to keep.

**Reading** (one run; 2106 and 2111 are each other's control): a width and a kerning value written by master name change only that master, also in FontLab's display. A new master starts with a copy of the kerning table. `findLayerCreate` adds a layer per master, but the glyph's active layer stays the first one made. **Selecting a glyph moves FontLab's window, KERNING panel and `pkg.master` to that glyph's active layer**, even when the glyph has the current master's layer; the other glyphs keep theirs (the split of MR3, now explained more widely). `setMaster` changes `pkg.master` only: no active layer moved, with either `notify`, and the window did not follow it while `mr5_c` was selected. A master clicked in Layers & Masters aligned every glyph. A master width never set itself followed the other master's new width at the GUI master switch, not at the write, so the write's own re-read (2102) cannot see it. Facts: [topics/masters.md](topics/masters.md) §6.

### 2115: `flLayer.setActive` names only (2026-11-28; the MR5 font; listener 0.222)

`/debug/moddir?module=fontlab&name=flLayer&members=setActive,isActive,isMasterLayer,setActiveShape` (names and docstrings only, nothing called). *Predicted:* no argument or one bool. **Result:** `setActive()`, no argument; `bool isActive()`, `bool isMasterLayer()` (methods by their docstrings, bool attributes live, 2101); `setActiveShape(flShape)`. The class docstring names only its constructors. Basis of listener 0.223 ([CHANGELOG.md](CHANGELOG.md)).

### 2116–2125 MR6: `setActive()` and the active layer (planned and run 2026-11-28; listener 0.223 / server 0.99, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab; the MR5 font)

**Why:** design d needs a way to put a glyph's active layer on a chosen master; MR5 found none (2105–2110). **Set-up:** only the listener restarted (FontLab with the MR5 font and Claude Desktop kept running); `fontlab_status` read 0.223 / 0.99, one font, no change since the listener started. `Bold` current (the user's click at 2114). Every prediction was stated in chat before its call; FontLab's numbers from the user's screenshots. 2116–2122 were approved with the build; 2123–2125 separately. No save stage.

| # | Call or action | Predicted | Result |
|---|---|---|---|
| 2116 | `trymaster state mr5_a` | current and active `Bold`; `is_master_layer` true on both; `is_active` only on `Bold`; widths 600 and 600 | as predicted (the flag fix holds) |
| 2117 | `create_glyph mr6_a`, `mr6_b` | created, no layer, `layer_note`, not marked | as predicted |
| 2118 | `addlayer Regular`, then `Bold`, on each, `Bold` current | no error; 2 layers, width 0; active `Regular` on both | as predicted |
| 2119 | `trymaster setactive mr6_a`, master `Bold` | active `Bold` (`is_active` flips), the rebuilt wrapper the same; `pkg.master` `Bold`; only `mr6_a` changes, `mr5_c` predicted `Bold` | **`setActive()` moved the active layer to `Bold`**, the rebuilt wrapper agreed, no error, `pkg.master` `Bold`, `mr6_b` still `Regular`; **not predicted: `mr5_c`'s active layer `None`**, before and after; a `state` read: `mr5_c` has **0 layers** (2 at 2113) |
| 2120 | the user selects `mr6_a` (the key check) | title stays "Unnamed: Bold" | as predicted; Layers & Masters `Bold`, KERNING −50 |
| 2121 | the user selects `mr6_b`, left misaligned (control) | title "Unnamed: Regular", KERNING −30 | as predicted (the split of 2106) |
| 2122 | the user clicks `Bold` in Layers & Masters; `state` on `mr6_a`, `mr6_b` | title "Unnamed: Bold"; both active `Bold`, `pkg.master` `Bold` | as predicted; 2 layers each |
| 2123 | `create_glyph mr6_c` (test of a theory for `mr5_c`: its `font.update()` throws away layers added without a sync) | created, no layer | as predicted; no refresh skip reported, so `font.update()` ran (the code: `create_glyph` calls it unless the guard reports a skip) |
| 2124–2125 | `state` on `mr6_a`, `mr6_b` | 0 layers if the theory holds | **2 layers each, active `Bold`: the theory is dropped** |

`finish_changes` counted 3 changes (the three creates); `change_record` incomplete because of the listener restart before 2116.

**Reading** (one run; 2120 and 2121 are each other's control): `flLayer.setActive()` puts a glyph's active layer on that layer's master, and a glyph so aligned no longer moves FontLab's master when selected; a misaligned one does. `mr5_c`'s two layers (added by `findLayerCreate` in MR5) were lost between 2113 and 2119, cause not isolated; `create_glyph` with its `font.update()` alone did not remove the layers of aligned glyphs. Remaining candidates: the listener restart, the user's master click at 2114, `font.update()` on a glyph whose active layer is not the current master. Facts: [topics/masters.md](topics/masters.md) §6; open: [WATCH-POINTS.md](WATCH-POINTS.md).

### 2126–2137 MR7: what removes layers added through the API (planned and run 2026-11-28; listener 0.223 / server 0.99; the MR5 font, `Bold` current at the start)

**Why:** `mr5_c` lost its two added layers between 2113 and 2119 (MR6). Candidates, each alone: (A) `create_glyph`'s `font.update()` on a glyph whose active layer is not the current master; (C) a master click in Layers & Masters with the glyph not selected; (B) a listener restart. Approved as a whole; every prediction stated in chat before its call. **Changed during the run, each told in chat:** the set-up created `mr7_a` to `mr7_c` only, so that `mr7_d` stayed the call of Test A (the plan as written would have created it first); after 2131 contradicted A, Test C was dropped (no layers left on `mr7_c`) and 2132–2137 replaced it, approved separately. No save stage.

| # | Call or action | Predicted | Result |
|---|---|---|---|
| 2126 | `create_glyph mr7_a`, `mr7_b`, `mr7_c` | created, no layer | as predicted |
| 2127 | `addlayer Regular`, then `Bold`, on each (`addlayer` 10 of 10 in this listener run) | 2 layers each, active `Regular`, `Bold` current | as predicted |
| 2128 | `setactive mr7_c Bold` | `mr7_c` aligned, `pkg.master` `Bold` | as predicted |
| 2129 | `create_glyph mr7_d` (Test A: its `font.update()`) | created, no layer, no refresh skip | as predicted (the reply would carry `display_refresh` "skipped" otherwise: the code) |
| 2130–2131 | `state mr7_a` (misaligned), `mr7_c` (aligned control) | if A holds: `mr7_a` 0 layers, `mr7_c` 2 | **both 0 layers: A as stated is dropped**; `font.update()` removed the layers of both |
| 2132–2133 | `state mr6_a`, `mr6_b` (through the same `font.update()`) | 2 layers each | as predicted |
| 2134 | the user restarts only the listener (Test B for the `mr6` glyphs); `fontlab_status`, `state mr6_a`, `mr6_b` | 0.223 / 0.99; 2 layers each | as predicted: **the restart alone removed nothing** |
| 2135 | `create_glyph mr8_a`, `mr8_b`; `addlayer` both masters on each | no layer, then 2 layers, active `Regular` | as predicted |
| 2136 | the user selects `mr8_a` only (theory: a GUI selection protects the layers, as for the `mr6` glyphs) | title "Unnamed: Regular" (split) | as predicted; Layers & Masters listed both layers |
| 2137 | `create_glyph mr8_c`; `state mr8_a`, `mr8_b` | `mr8_a` 2 layers, `mr8_b` 0 | **failed: both 0 layers; the selection theory is dropped** |

### 2138–2141 MR8: does a tool write protect added layers? (planned and run 2026-11-28; the same font, `pkg.master` `Regular` after 2136)

**Why:** after MR7 the only event common to both surviving `mr6` glyphs before their first `font.update()` was the user's master click (2122), with `mr5_c` against it; the sync every tool write makes (`fontlab.Update`) was the next candidate. Approved as a whole; no GUI step, no save stage.

| # | Call | Predicted | Result |
|---|---|---|---|
| 2138 | `create_glyph mr9_a`, `mr9_b`; `addlayer` both masters on each | no layer, then 2 layers, active `Regular` | as predicted (aligned this time: `pkg.master` `Regular`) |
| 2139 | `set_glyph_width mr9_a 500` (sync and mark on `mr9_a` only) | 0 → 500, modern route, synced, marked | as predicted |
| 2140–2141 | `create_glyph mr9_c`; `state mr9_a`, `mr9_b` | `mr9_a` 2 layers, `mr9_b` 0 | **`mr9_a` 2 layers (500 on both masters: the unset `Bold` width followed); `mr9_b` also 2 layers: the write protected both** |

`finish_changes` after MR8 counted 11 changes (ten creates, one width), `change_record` incomplete because of the restart at 2134.

**Reading** (MR7 and MR8, one run each): `create_glyph`'s legacy `font.update()` throws away layers added by `findLayerCreate` (four glyphs: aligned or not, selected or not); a listener restart alone does not. A tool write with sync and change mark on one glyph protected the added layers of another glyph as well, so its effect reaches the font. Open: the sync or the mark; whether the master click of 2122 did the same; why `mr5_c` lost its layers after the clicks of 2112 and 2114. Facts: [topics/masters.md](topics/masters.md) §6.

### 2142–2148 MR9: the sync alone (planned and run 2026-11-28; listener 0.223 / server 0.99; the same font, `pkg.master` `Regular`)

**Why:** in MR8 a write with sync and change mark protected added layers; `/debug/markswitch` (listener 0.170) turns the mark off for one listener run, so a tool write then makes its sync (`fontlab.Update`) alone. Approved as a whole, the gated `markswitch` calls included; no GUI step but the listener restart, no save stage. Every prediction stated in chat before its call; for 2146–2147 both outcomes were stated, without a lean.

| # | Call or action | Predicted | Result |
|---|---|---|---|
| 2142 | the user restarts only the listener (the probe's counters; it also switches the mark on); `fontlab_status` | 0.223 / 0.99 | as predicted |
| 2143 | `/debug/markswitch?on=0&go=yes` | `mark_changed` true → false | as predicted |
| 2144 | `create_glyph mr10_a`, `mr10_b`; `addlayer` both masters on each | no layer, then 2 layers, active `Regular` | as predicted |
| 2145 | `set_glyph_width mr10_a 500` | 0 → 500, synced, `fontlab_changed_mark` not called | as predicted ("the changed mark is switched off in the listener") |
| 2146–2147 | `create_glyph mr10_c`; `state mr10_a`, `mr10_b` | both 2 layers if the sync alone protects; both 0 if the mark is needed | **both 2 layers**; `mr10_a` 500 on both masters (the unset `Bold` width followed) |
| 2148 | `/debug/markswitch?on=1&go=yes` | false → true | as predicted |

`finish_changes` counted 4 changes (three creates, one width), `change_record` incomplete because of the restart at 2142.

**Reading** (one run; MR7 is the control without a sync): the sync of one glyph, without the change mark, protected the layers added through the API to that glyph and to another one against `create_glyph`'s `font.update()`. Not tested: the mark without the sync (no probe does it). Facts: [topics/masters.md](topics/masters.md) §6.

### 2149–2184 MM2: the live checks of listener 0.224 / server 0.100, design d (planned and run 2026-11-28)

**Why:** the first build of design d ([CHANGELOG.md](CHANGELOG.md), [topics/masters.md](topics/masters.md) §7) is stub-tested only. **Set-up:** restart the listener; fully quit Claude Desktop (tray too) and reopen it; start a new Claude Code session (the tool descriptions changed); `fontlab_status` reads 0.224 / 0.100. FontLab was fully restarted at the end of 2026-11-28, so no test font is open and the listener must be started from the Scripting panel; the user makes a new font (File > New Font), and nothing else until asked. No save stage. Every prediction stated in chat before its call; FontLab's numbers from the user's screenshots.

**Steps, in order, one variable each:**
1. One master: `create_glyph mm2_a`, `mm2_b`, squares, widths 500, kerning −50: as before 0.224, the replies with `master` `Regular` and `master_count` 1, no `master_note`.
2. The user adds `Bold` with the Add Layer settings of MR5 (2099). `get_glyph_outline mm2_a`: `master` `Bold`, `master_note` (the first call on two masters), and an empty outline with no legacy fallback.
3. `draw_polygon mm2_a` on `Bold`: drawn, `sync_check` not_applicable, marked; checked in FontLab on both masters.
4. `create_glyph mm2_c`: `master_layers_created` `Regular` and `Bold`; then `create_glyph mm2_d`, and `get_glyph_outline mm2_c` and FontLab's Layers & Masters: both layers still there (MR7–MR9).
5. A misaligned glyph: the user selects a glyph whose active layer is `Regular` while `Bold` is current, if one can be made by GUI steps alone; otherwise this check waits for a probe. A write to it: `master_aligned`, then no split when it is selected.
6. `set_glyph_width mm2_b 600` on `Bold`: the width note; FontLab on both masters.
7. `move_nodes` and `add_contours` on `Bold`, checked in FontLab on both masters; the control of 2026-11-27: a node move, then a `font.update()` (`create_glyph mm2_e`), the move kept.
8. The user switches FontLab to `Regular`: the next reply's `master_note` names the change.
9. The refusals: `remove_contours`, `add_component`, `expand_transformation`, `get_glyph_sidebearings`, `remove_kerning`, `get_kerning_groups`, each refused with nothing changed.

**As run:** `fontlab_status` read 0.224 / 0.100 in a new Claude Code session, the listener already started; whether Claude Desktop had been restarted was not asked. The user made a new font (File > New Font). Every prediction was stated in chat before its call or action; FontLab's numbers from the user's screenshots. Step 5 ran last, by GUI steps alone: `.notdef`, which has only a `Bold` layer, splits FontLab's master when selected.

| # | Call or action | Predicted | Result |
|---|---|---|---|
| 2149 | `get_current_font` | 1 glyph, `.notdef` empty, say nothing; `master` `Regular`, `master_count` 1 | as predicted, **but no `master` fields: the listener sends them only for a request that read a master (by design; [topics/masters.md](topics/masters.md) §7 said "every reply")** |
| 2150–2151 | `create_glyph mm2_a`, `mm2_b` | created, layer `Regular`, `master` `Regular`, count 1, no note | as predicted (`glyph_has_changes` false for `mm2_a`, true for `mm2_b`) |
| 2152–2153 | `draw_polygon` 100..400 × 0..300 on each | verified, left 100, ink 300, advance 0, synced, marked | as predicted |
| 2154–2155 | `set_glyph_width` 500 on each | 0 → 500, left and right 100 | 0 → 500, marked; **the reply carries no sidebearings** (the prediction was wrong about the reply's fields) |
| 2156 | `set_kerning` mm2_a : mm2_b −50 | none → −50, `Regular`, count 1, panel refreshed, marked | as predicted |
| 2157 | the user: Add Layer `Bold` with the settings of 2099 | no message; title "Unnamed: Bold"; KERNING −50 | as predicted; thumbnails empty; `.notdef` got only `Bold` |
| 2158 | `get_glyph_outline mm2_a` | `Bold`, count 2, `master_note` (first call), empty, no legacy fallback | as predicted; this read cannot show the fallback, since the legacy view shows `Bold` too (see 2172) |
| 2159 | `draw_polygon mm2_a` 150..350 × 0..200 on `Bold` | verified, left 150, right 150, advance 500, `sync_check` not_applicable, marked, no note | as predicted; `fontlab_sync.synced` false (verdict `multi_master`) |
| 2160 | the user selects `mm2_a` | title stays `Bold`; layers `Regular` and `Bold`; 150 / 500 / 150 | as predicted |
| 2161–2163 | `create_glyph mm2_c`, `mm2_d`; `get_glyph_outline mm2_c` | each `master_layers_created` `Regular` and `Bold` with the note; `mm2_c` empty, no `master_layer_missing` | as predicted |
| 2164 | the user selects `mm2_c` | title stays `Bold`; both layers; width 0 (low confidence) | as predicted: width 0 (FontLab's New Glyph gave 500, 2081) |
| 2165 | `set_glyph_width mm2_b 600` on `Bold` | 500 → 600, the width-follow note | as predicted |
| 2166–2168 | read `mm2_a`; `move_nodes` (350,200) → (350,250); `add_contours` 400..450 × 0..50, `expected_contours` 1 | each verified, `not_applicable`, marked, `Bold` | as predicted; after the add FontLab's sidebearings lagged (`fontlab_sidebearings_current` false) |
| 2169–2170 | `create_glyph mm2_e` (its `font.update()` ran: no skipped refresh); read `mm2_a` | the move and the contour kept; verified | **kept, but `unverified`: FontLab's ink box 0..200 vertically against 0..250 from the nodes; its horizontal values had caught up; no `outline_lag_note`** |
| 2171 | the user clicks `Regular` in Layers & Masters | title `Regular`; `mm2_a`, `mm2_b` show the 300 square | as predicted; KERNING −50 |
| 2172–2173 | read `mm2_a`; `get_glyph_width mm2_b` | `Regular`'s square with the change note; 500 | as predicted (the legacy view would show `Bold`'s two contours); the width with a note that the legacy cross-check was not made |
| 2174–2179 | `remove_contours mm2_a`, `add_component mm2_c`, `expand_transformation` (preview), `get_glyph_sidebearings`, `remove_kerning`, `get_kerning_groups` | each refused, nothing changed, no dialog | as predicted; FontLab's OUTPUT panel lists the two refused reads under "reads"; `remove_kerning`'s refusal says nothing changed twice |
| 2180 | read `mm2_a`; `get_kerning` mm2_a : mm2_b | unchanged; −50 | as predicted |
| — | `finish_changes` | 15 | **14**, complete (the prediction's own breakdown added up to 14) |
| 2181 | the user selects `.notdef` with `Regular` current | title `Bold`, layers `Bold` only; thumbnails still `Regular` | as predicted: the split |
| 2182 | `set_glyph_width mm2_b 650` | 600 → 650 on `Bold`; `master_aligned` from `Regular`; the note | as predicted (`was_active` `Regular`; the note names the change of master after the write) |
| 2183 | the user selects `mm2_b` | title stays `Bold`; 650 | as predicted; its thumbnail now `Bold` (empty) |
| 2184 | the user selects `mm2_d` (control: no tool write since its creation) | title `Regular` | as predicted |
| — | `finish_changes` | 1 | 1, complete |

**Reading** (one run each, two masters, straight contours): every prediction about FontLab held. Writes changed only the current master and named it; new glyphs got a layer for every master, kept through later `font.update()` calls; a node move and an added contour survived `font.update()` (the control of 2026-11-27); the outline read has no legacy fallback (2172); a write aligned a misaligned glyph, which then no longer split FontLab's master, while an untouched one did (2181–2184); the six tools refused with nothing changed. Findings: §7's "every reply" (2149); FontLab's stale vertical ink box with no lag note (2170); `synced` false when the check was skipped (2159); `remove_kerning`'s refusal repeats itself; refused reads counted as reads in the OUTPUT panel; a change of master is told only after the write that met it (2182); a tool-made glyph's width 0 (2164). Not tested: curves, three masters, the width follow on `mm2_b` (`Regular` set itself), a misalignment not made by a GUI step, the refused tools themselves. Facts: [topics/masters.md](topics/masters.md) §7.

### 2185–2219 MM3: the live checks of listener 0.228 / server 0.102 (planned 2026-11-28 for 0.225 / 0.101; 2185 run on 0.226, 2186–2192 on 0.227, 2193–2219 on 0.228, all 2026-12-03)

**Why:** the build after MM2 ([CHANGELOG.md](CHANGELOG.md); the decision: [DECISIONS.md](DECISIONS.md), 2026-11-28, choices b and i) is stub-tested only; since 2026-12-03 it is part of listener 0.226 / server 0.102, which also hold the Mac fork's code, and its master check takes effect only since listener 0.227 (2185; [CHANGELOG.md](CHANGELOG.md)). **Set-up:** run the listener again from FontLab's Scripting panel (0.228 from 2193); fully quit Claude Desktop (tray too) and reopen it (server 0.102; a new server process has named no master, which step 1 needs); start a new Claude Code session (the tool descriptions changed); `fontlab_status` reads the listener's version / 0.102. MM2's font if it is still open (masters `Regular` and `Bold`), otherwise a new one with `Bold` added as in 2157; a new glyph prefix, `mm3_`. No save stage. Every prediction stated in chat before its call; FontLab's numbers from the user's screenshots.

**Steps, in order, one variable each:**
1. A write before any read in the new session (for example `set_glyph_width`): refused with `master_unconfirmed`, nothing changed in FontLab; the same call repeated goes through.
2. The user switches the master in Layers & Masters; then a write: refused, nothing changed; repeated, it goes through.
3. The user switches the master again; a read first, then a write: no refusal.
4. A font with one master: no refusal at all.
5. The findings: `fontlab_sync.synced` null on a write (B); a refused read on its own "REFUSED" line in FontLab's OUTPUT panel (C); a refused kerning removal says "nothing was" once (A); after a node move, a read that disagrees only vertically gets its lag note, if FontLab's ink box lags (D); an offset-only component described without "scale 100 %" (F); a `move_nodes` refusal on a transformed shape says "element transform" once (G).

**Run 2026-12-03, listener 0.226 / server 0.102** (through Claude Desktop's server, `local-agent-mode | CLAUDE` in OUTPUT, from a Claude Code session; a new font from File > New Font with `Bold` added as in 2157, title "Unnamed: Bold", `.notdef` with only `Bold`; before 2185 only `fontlab_status`, with no font open; nothing saved). The prediction was stated in chat before the call.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2185 | step 1: `create_glyph mm3_a`, the first write, no master named yet in this server process | refused with `master_unconfirmed`, `Bold` named, nothing changed; then the same call repeated (2186) goes through with layers `Regular` and `Bold`, `master_count` 2, marked, `synced` null | **Wrong:** created at once, as predicted for the repeat: `master_layers_created` `Regular` and `Bold`, master `Bold`, `master_count` 2, marked, `sync_check` not_applicable, `fontlab_sync.synced` **null** (finding B held). 2186 not needed |

**Reading:** the code showed why: the request handler stored the header, then `_route` began with `_forget_request_font()`, which since 0.225 also cleared it, so 0.225's check never refused a write live; the stub tests had called the check directly. Fixed in listener 0.227 ([CHANGELOG.md](CHANGELOG.md)). Left in the test font: `mm3_a` (unsaved). Next: step 1 again on 0.227, with a new glyph name (`mm3_b`) and a new server process.

**Run 2026-12-03, listener 0.227 / server 0.102** (the same font; after a restart of the listener and of Claude Desktop, whose server served the calls; `fontlab_status` first: 0.227 / 0.102, `changes_by_font` [], no `master` field, as predicted; nothing saved). Every prediction was stated in chat before its call or GUI step.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2186 | step 1: `create_glyph mm3_b`, the first write in the new server process | refused with `master_unconfirmed`, `'Bold'` named, nothing changed; a refusal line in OUTPUT | Held: "Glyph 'mm3_b' was NOT created: Glyphbridge has not yet named FontLab's current master, 'Bold' …"; OUTPUT "NOT DONE create mm3_b"; the grid without `mm3_b` until 2187 |
| 2187 | the same call repeated | created, layers `Regular` and `Bold`, master `Bold`, `master_count` 2, glyphs 2 → 3, marked, `synced` null | Held; OUTPUT "create mm3_b: created (verified, glyphs 2 -> 3)"; FontLab's tooltip width 0 (the open finding of 2164) |
| 2188 | the user selects `mm3_b` | title stays "Unnamed: Bold"; Layers & Masters lists `Regular` and `Bold`, `Bold` highlighted | Held |
| 2189 | step 2: the user clicks `Regular` in Layers & Masters | title "Unnamed: Regular", `Regular` highlighted | Held |
| 2190 | `set_glyph_width mm3_b 600` | refused with `master_unconfirmed`, the master changed to `'Regular'` (was `'Bold'`), width stays 0 | **Wrong:** 0 → 600, `route` `legacy_empty_glyph`, `fontlab_changed_mark` not called, `save_question_note`; `master` `Regular`, and a `master_note` that the master changed and only `Regular` was written |
| 2191 | (the repeat of 2190) | — | not needed, unused |
| 2192 | `get_glyph_width mm3_b` (a read), `Regular` current | modern 0, legacy 600 (the legacy write on `Bold`); low confidence | **Wrong:** 600 from the modern width on `Regular`; the cross-check with the legacy view not made (two masters). `Bold`'s width not read |

**Reading:** the master check of 0.227 works for `create_glyph` (2186, 2187; one run). For an empty glyph on two masters, `set_glyph_width` turned the master refusal into a write through the legacy route, since every refusal on that path carries the glyph (2190); the write landed on the current master, `Regular` (2192), unmarked. Fixed in listener 0.228 ([CHANGELOG.md](CHANGELOG.md)). Open: whether FontLab carried the 600 over to `Bold`, whose width was never set (2056c). Left in the test font: `mm3_a`, `mm3_b` (600 on `Regular`), unsaved; `Regular` current. Next: step 2 again on 0.228 with `mm3_c`, after a restart of the listener and of Claude Desktop.

**Run 2026-12-03, listener 0.228 / server 0.102** (the same font, `Regular` current; after a restart of the listener and of Claude Desktop, whose server served the calls; `fontlab_status` first: 0.228 / 0.102, `changes_by_font` [], no `master` field, as predicted; nothing saved). Every prediction was stated in chat before its call or GUI step.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2193 | step 1: `create_glyph mm3_c`, the first write in the new server process | refused with `master_unconfirmed`, `'Regular'` named, glyphs stay 3 | Held; OUTPUT "NOT DONE create mm3_c … 'Regular'" |
| 2194 | the same call repeated | created, layers `Regular` and `Bold`, master `Regular`, glyphs 3 → 4, marked, `synced` null | Held |
| 2195 | step 2: the user clicks `Bold` in Layers & Masters (`mm3_b` selected) | title "Unnamed: Bold" | Held; FontLab's bottom bar showed 600 for `mm3_b` |
| 2196 | `set_glyph_width mm3_c 650` (an empty glyph, the case of 2190) | refused, the master changed to `'Bold'` (was `'Regular'`), no legacy route, width stays 0 | Held; OUTPUT "NOT DONE width mm3_c …" |
| 2197 | the same call repeated | the modern route, 0 → 650 on `Bold`, verified, marked | Held; `master_note`: only `Bold` written |
| 2198 | `get_glyph_width mm3_b` (read), `Bold` current | 600 on `Bold` (from the bar of 2195 and 2056c; the alternative 0) | Held: FontLab carried the 600 written to `Regular` in 2190 over to `Bold`, whose width was never set; whether at the write or at the switch (2195) is not isolated |
| 2199 | step 3: the user clicks `Regular` | title "Unnamed: Regular" | Held |
| 2200 | `get_glyph_width mm3_c`, a read before any write | 650 on `Regular`, carried over; moderate confidence | Held; `master_note` that the master changed (was `Bold`) |
| 2201 | `set_glyph_width mm3_c 620` | not refused (the read named `Regular`), 650 → 620, verified, marked, no master-change note | Held |
| 2202 | step 4: `create_font` | "Unnamed1 Regular", fonts 1 → 2, in front, one master, no refusal | Held |
| 2203 | `create_glyph mm3_d` in Unnamed1 | created at once, layer `Regular`, master `Regular`, `master_count` 1, glyphs 1 → 2, marked, a `font_note` | Held; `synced` true (the sync check runs on one master) |
| 2204 | finding D: `draw_polygon mm3_d` (100,0) (400,0) (400,300) (100,300) | verified, 1 contour, 4 nodes, left 100, right −400, advance 0 | Held |
| 2205 | `get_glyph_outline mm3_d` | `verified`, 100..400 × 0..300, `y_extent_checked` | Held |
| 2206 | `move_nodes mm3_d` (400,300) → (400,350) | verified, `nodes_match`, left 100, right −400 unchanged, `fontlab_sidebearings_current` true | Held |
| 2207 | `get_glyph_outline mm3_d` | FontLab's ink box lags vertically: `unverified`, `computed_from_nodes` 0..350 beside FontLab's 0..300, the vertical `outline_lag_note`; moderate confidence | Held |
| 2208 | finding F: `create_glyph mm3_e` | created at once | Held |
| 2209 | `add_component mm3_e`, `mm3_d` at (50, 0) | placed, verified, empty layer, width unchanged | Held (advance 0) |
| 2210 | `get_glyph_outline mm3_e` | the component's `description` exactly "offset (50, 0)"; `source_in_step` true; status open | Held; `verified` (FontLab's ink box of `mm3_e` already 0..350) |
| 2211 | the user brings Unnamed to the front | title "Unnamed: Regular" | Held |
| 2212 | the user closes Unnamed1 (the kerning tools refuse two unsaved fonts) | FontLab asks to save (marked writes) | Held; the user clicked No |
| 2213 | finding C: `get_kerning_groups` `all_groups` on Unnamed | refused on two masters, `Regular` named; its own "REFUSED kerning groups read" line in OUTPUT, not counted under reads | Held (OUTPUT 20:45:22, no reads summary after it) |
| 2214 | finding A: `remove_kerning` [`mm3_a`, `mm3_b`] | refused; "nothing was" once, no added "Nothing was changed."; OUTPUT "REFUSED kerning remove 1 pair" | Held |
| 2215 | finding G: `draw_polygon mm3_c` (100,0) (300,0) (300,200) (100,200) on `Regular` | not refused (2213, 2214 named `Regular`); verified, left 100, right 320, advance 620 | Held |
| 2216 | the user opens `mm3_c` | the square at 100..300 × 0..200 | Held |
| 2217 | the user selects the square with the Element tool | X 0, Y 0, 100 % / 100 % | Held |
| 2218 | the user types 110 into the horizontal scale of the element bar | 110 % / 100 %, LSB 110, RSB 290, width 620 | Held |
| 2219 | `move_nodes mm3_c` (330,200) → (330,250) | refused, nothing moved; "element transform" once, then the `expand_transformation` offer | Held (`m11` 1.1 in the refusal) |
| — | `finish_changes` | — (not predicted) | 10 changes, `change_record` complete, both fonts |

**Reading (one run each, two masters, straight contours):** on listener 0.228 the master check works live for a first write (`create_glyph`, 2193), after a change of master (`set_glyph_width` on an empty glyph, 2196), and lets a write through after a read named the master (2201); a font with one master is never refused (2203). Findings A, B (`synced` null, 2187, 2194, 2197, 2201), C, D, F and G of MM2 and XT6 held live. FontLab carried a width over to a master whose width was never set, both ways (2198, 2200), as in 2056c. Not tested: curves, three masters, `set_kerning`'s master check, the other edit tools' master check, a refusal through a read tool that names no master. The test font Unnamed (`mm3_a`, `mm3_b`, `mm3_c` with a scaled square) holds nothing to keep.

### 2220–2222 TI: the icons beside the font tabs' titles (2026-12-03, FontLab 8.9.5, GUI only, no tool call, nothing saved)

**Why:** the watch point "Font tab icons differ" (at 2211, Unnamed with two masters in front showed bars, Unnamed1 with one master behind it, made by `create_font`, four squares) fitted three explanations: the number of masters, how the font was made, the tab in front. Unnamed (two masters) stayed open behind throughout. Every prediction was stated in chat before its step.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2220 | the user: File > New Font (one master, GUI-made, in front) | masters: the new font four squares, Unnamed bars (the alternatives: bars for the new font; for the tab in front also squares for Unnamed) | Held: "Unnamed1 Regular", four squares, in front; "Unnamed: Regular" bars. Two explanations ruled out |
| 2221 | the user adds a master `Bold` to Unnamed1 (Add Layer, All glyphs, Add font master, Skip, not filled, not rasterized) | bars; title "Unnamed1: Bold" | Held, at once (the user) |
| 2222 | the control: the user removes the master `Bold` (Layers & Masters minus, Remove Layer: Font Master, then Yes to "remove master layer in all glyphs as well") | four squares; title "Unnamed1 Regular" | Icon held. **Title wrong:** it still read "Unnamed1: Bold"; the FONTS panel listed `Regular` only, `.notdef` showed no layer |

**Reading (one run each):** the icon beside a font tab's title shows whether the font has one master (four squares) or several (bars), and follows the addition and the removal of a master at once. The title took the "Family: Master" form when the master was added but kept it after the removal ([WATCH-POINTS.md](WATCH-POINTS.md)). Unnamed1 holds nothing to keep.

### 2223–2296 DL2: what arms a Power Brush glyph before a `font.update()` (2026-12-03, FontLab 8.9.5 in Demo mode, listener 0.228 / server 0.102, through Claude Code in Claude Desktop's Code tab; five rounds, each from a fresh FontLab start, a font made by `create_font`, one master; no File > Save stage, nothing saved; results in [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8l)

**Why:** the watch point "A later delete flattens a Power Brush glyph" (DL 937–953) had three candidates that all coincided in DL, and the code suggested a fourth: a delete of an earlier glyph makes the listener rebuild the brush glyph's modern object from the legacy glyph. Each round changed one thing. Every round made `{p}_k` first and three plain glyphs `{p}_x1_yes`–`{p}_x3_yes` before the brush glyph `{p}_a` (Font > New Glyph… > Create Blank, one stroke, the default brush 50), so each delete's change mark went through `{p}_k`, never through a brush glyph. Reads of `{p}_a` went straight to the listener's `/glyph/outline` (client "glyphbridge-research"), the route `get_glyph_outline` uses, to see its `wrapper` field (`built` or `cached`), which the server drops. Flattened means: the same node count, every node in whole units, `is_composite: false`. Every prediction was stated in chat before its step.

| # | Round, step | Predicted | Result |
|---|---|---|---|
| 2223–2230 | 1 (`dl2a_`): status, font, four plain glyphs, the user draws `dl2a_a` and keeps its tab active, `list_glyphs` | as planned | as predicted |
| 2231 | 1: read `dl2a_a` | `built`, brush element | as predicted: 45 nodes, 12 with fractions, 15 smooth, 71 / 90 / 500 |
| 2232, 2233 | 1: delete `dl2a_x1_yes` (Yes), read | `built` if the rebuild candidate holds, else `cached`; identical | **`cached`**: the candidate falls; identical |
| 2234–2238 | 1: two more deletes, reads, the ELEMENTS panel | intact | as predicted; the four node lists equal |
| 2239–2247 | 2 (`dl2b_`): as round 1; read `dl2b_a` | `built`, brush element | as predicted: 43 nodes, 6 with fractions, 94 / 86 / 500 |
| 2248 | 2: the user brings the font window to the front; `dl2b_a`'s tab stays open | — | its grid cell showed as current without a click |
| 2249, 2250 | 2: delete (Yes), read | flattened if an inactive tab is enough, else intact | **intact**, `cached` |
| 2251–2255 | 2: two more deletes and reads (also reads with the tab inactive), the tab again, ELEMENTS | intact | as predicted |
| 2256–2264 | 3 (`dl2c_`): as round 1; read `dl2c_a` | `built`, brush element | as predicted: 72 nodes, 6 with fractions, 18 smooth, 62 / 107 / 500 |
| 2265 | 3: the user makes `dl2c_b` (Create Blank), opens it, draws one stroke; `dl2c_a`'s tab open behind | — | 44 / 44 / 500, brush element |
| 2266, 2267 | 3: delete (Yes), read `dl2c_a` | flattened if a new brush elsewhere is enough, else intact | **flattened**: 72 nodes, 0 with fractions, 17 smooth, margins kept |
| 2268–2271 | 3: further deletes and reads | — | not run: nothing more to learn about `dl2c_a` |
| 2272 | 3: `dl2c_a`'s tab, ELEMENTS | plain contour | as predicted: "72/26", 62 / 107 / 500 |
| 2273–2280 | 4 (`dl2d_`): as round 3, but no tool reads `dl2d_a`; FontLab's baseline from the user's screenshot | brush row | as predicted: 74 / 40 / 500 |
| 2281 | 4: `dl2d_b` made and drawn as 2265 | — | 57 / 78 / 500, brush element |
| 2282, 2283 | 4: delete (Yes), first read of `dl2d_a` | flattened if no read is needed | **flattened**: 60 nodes, 0 with fractions, `built` |
| 2284 | 4: `dl2d_a` in ELEMENTS | plain contour | first try: the user clicked the middle tab; the active tab then read `/dl2d_a/dl2d_b` with `dl2d_b` current, so ELEMENTS showed `dl2d_b` (cause not known). Second try, the user closed all glyph tabs and double-clicked `dl2d_a`'s cell: "60/20", 74 / 40 / 500 |
| 2285–2293 | 5 (`dl2e_`): as round 4 (`dl2e_a` 47 / 58 / 500; `dl2e_b` 95 / 43 / 500) | as planned | as predicted |
| 2294 | 5: `create_glyph dl2e_n_nodlg` in place of the delete | created, synced, refresh not skipped, no question | as predicted; no question appeared (the user) |
| 2295 | 5: first read of `dl2e_a` | flattened, `built` | **flattened**: 92 nodes, 0 with fractions, 47 / 58 / 500. **Wrong:** `cached`; `create_glyph`'s layer-name lookup had built the modern object of five other glyphs with a layer, `dl2e_a` the fifth (`_derive_layer_name_from_glyphs`), modern side only |
| 2296 | 5: `dl2e_a` in ELEMENTS (tabs closed, double-click) | plain contour | as predicted: "92/32" |

**Reading (one run per round):** FontLab's own GUI work in another glyph (making it with Create Blank, opening it, drawing a brush stroke, with the first glyph's tab left behind) arms a Power Brush glyph, and the next `font.update()` writes a flat copy: after `delete_glyph` (rounds 3, 4) and after `create_glyph` (round 5). No tool read is needed (round 4). Not the cause: a rebuild of the listener's modern object (round 1, `cached`), an inactive tab with the font window in front (round 2), reads with deletes between them (rounds 1, 2), the change mark (never through a brush glyph). Which of the GUI steps arms the glyph is open ([WATCH-POINTS.md](WATCH-POINTS.md)). Every round's font holds nothing to keep.

### 2297–2327 DL3: a create without `font.update()`, and FontLab's own delete, on a glyph armed by GUI work (2026-12-03, FontLab 8.9.5 in Demo mode, listener 0.228 / server 0.102, through Claude Code in Claude Desktop's Code tab; two rounds, each from a fresh FontLab start, a font made by `create_font`, one master; no File > Save stage, nothing saved; results in [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8l)

**Why:** Phase 1 of the fix research after DL2: does skipping `font.update()` keep an armed brush glyph intact, and does FontLab's own delete flatten it? Each round armed `{p}_a` as DL2 round 4 did (drawn, then `{p}_b` made with Create Blank and drawn, no tool read), and ended with a control in the same run. Reads as in DL2 (the listener's `/glyph/outline`, client "glyphbridge-research"). Every prediction was stated in chat before its step.

| # | Round, step | Predicted | Result |
|---|---|---|---|
| 2297–2305 | DL3a (`dl3a_`): status, font, `dl3a_k`, `dl3a_x1_yes`–`dl3a_x3_yes`; the user draws `dl3a_a` (71 / 117 / 500, brush row), `list_glyphs`, makes and draws `dl3a_b` (152 / 73 / 500) | as planned | as predicted; `dl3a_b` appeared to open in `dl3a_a`'s tab (one glyph tab left) |
| 2306 | DL3a: `/debug/trycreate?name=dl3a_n1_nodlg&how=plain&go=yes` | `createGlyph` only, 7 → 8 | as predicted |
| 2307 | DL3a: first read of `dl3a_a` | intact, `built` | as predicted: 42 nodes, 16 with fractions, 14 smooth, brush element |
| 2308 | DL3a: the user brings the font window to the front; the grid | no cell for `dl3a_n1_nodlg` (as 440–442) | **wrong:** its cell shows (width 0), counter 1/8 |
| 2309, 2310 | DL3a, the control: `how=legacy_update` (`dl3a_n2_nodlg`), read | flattened | as predicted: 0 with fractions, 13 smooth, `is_composite: false`, 71 / 117 / 500 |
| 2311, 2312 | DL3a: the grid; `dl3a_a` in ELEMENTS (tabs closed, double-click) | a cell for `dl3a_n2_nodlg`; plain contour | as predicted: 1/9; "42/14" |
| 2313–2321 | DL3b (`dl3b_`): as DL3a; `dl3b_a` 108 / 168 / 500; the user **closed `dl3b_a`'s tab**, then made and drew `dl3b_b` (83 / 235 / 500) | as planned | as predicted |
| 2322 | DL3b: the user selects `dl3b_x1_yes` in the grid, right-click > Delete; FontLab's "Delete Glyphs" (Classes: Clean Up ticked) > OK | deleted | as predicted: 1/6 |
| 2323, 2324 | DL3b: `list_glyphs`; first read of `dl3b_a` | intact (low confidence) | **intact**: 35 nodes, 6 with fractions, brush element; lsb 108.9997 (FontLab showed 108) |
| 2325, 2326 | DL3b, the control: `delete_glyph dl3b_x2_yes` (Yes), read | flattened | as predicted: 0 with fractions, `is_composite: false`, lsb 109.0 |
| 2327 | DL3b: `dl3b_a` in ELEMENTS (tabs closed, double-click) | plain contour | as predicted: "35/13", 109 / 168 / 500 |

**Reading (one run each, each with a control in the same run):** `createGlyph` without `font.update()` left an armed brush glyph intact, and the glyph stayed armed: the next `font.update()` flattened it (DL3a). FontLab's own delete left it intact, and `delete_glyph` flattened it at once (DL3b): the flattening comes from the tools' `font.update()`. A closed tab arms the glyph too (DL3b), and so does GUI work with no tab of its own left behind (DL3a). With the font window brought to the front, the grid listed glyphs made by a plain `createGlyph` (2308), unlike 440–442. Both fonts hold nothing to keep.

### 2328–2407 DL4: deleting without `font.update()` (2026-12-04, FontLab 8.9.5 in Demo mode, listener 0.229 / server 0.102, through Claude Code in Claude Desktop's Code tab; six rounds, each from a fresh FontLab start (FontLab quit without saving and reopened, the listener started, Claude Desktop left running), a font made by `create_font`, one master; no File > Save stage, nothing saved; plan: [archive/DL4-PLAN-rounds-2026-12-04.md](archive/DL4-PLAN-rounds-2026-12-04.md); results in [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8l)

**Why:** Phase 2 of the fix research after DL3: can a glyph be deleted without the `font.update()` that flattens an armed Power Brush glyph, and does FontLab's grid follow? Each round made `{p}_k` first, so each `delete_glyph`'s change mark went through it, and ended with a `delete_glyph` control in the same run. Reads went to the listener's `/glyph/outline` (client "glyphbridge-research") through the plan's read script; probes through `/debug/trydelete` (client "glyphbridge-research"). Every prediction was stated in chat before its step; where a prediction was revised during a round, the row says so.

| # | Round, step | Predicted | Result |
|---|---|---|---|
| 2328–2335 | DL4a (`dl4a_`): status, font, `dl4a_k`, `dl4a_p1_nodlg`, `dl4a_x2_yes`; the person draws `dl4a_a` (83 / 72 / 500, brush row), `list_glyphs`, **closes `dl4a_a`'s tab**, makes and draws `dl4a_b` (88 / 84 / 500) in a tab of its own | as planned | as predicted |
| 2336 | DL4a: `/debug/trydelete?name=dl4a_p1_nodlg&how=plain&go=yes` | `removeGlyph` only, 6 → 5, no side effect, no question | as predicted; it returned a bool (its value is not recorded on this route) |
| 2337 | DL4a: first read of `dl4a_a` | intact, `built` | as predicted: 36 nodes, 16 with fractions, 12 smooth, `is_composite: true`, 83 / 72 / 500 |
| 2338 | DL4a: the person clicks the font tab, no cell; the grid | (weak) `dl4a_p1_nodlg`'s cell gone, x/5 | as predicted: 1/5 |
| 2339, 2340 | DL4a, the control: `delete_glyph dl4a_x2_yes` (Yes), read | deleted 5 → 4; flattened | deleted, the mark via `dl4a_k`; **wrong: intact**, unchanged, `cached` |
| 2341 | DL4a: `dl4a_a` selected in the grid, ELEMENTS | stated after 2340: brush row | as revised: brush row, 83 / 72 / 500 |
| 2342–2355 | DL4a2 (`dl4a2_`): DL4a repeated, the plan's rule for a control that does not flatten; `dl4a2_a` 111 / 123 / 500, `dl4a2_b` 156 / 125 / 500 | as DL4a | as DL4a: the probe 6 → 5 (2350); first read intact, 33 nodes, 14 with fractions (2351); grid 1/5 without the deleted glyph (2352); the control deleted (2353); **wrong again: intact** (2354); in its tab, a brush row, 111 / 123 / 500 (2355) |
| 2356–2368 | DL4a3 (`dl4a3_`): DL4a2 without the probe (`dl4a3_p1_nodlg` made, not deleted); `dl4a3_a` 91 / 35 / 500, `dl4a3_b` 39 / 73 / 500 | the control flattens | first read intact, 33 nodes, 12 with fractions (2364); grid 1/6, six cells (2365; the prediction said "5 cells", a slip, and x/6); the control deleted 6 → 5 (2366); **wrong: intact** (2367); in its tab, a brush row, 91 / 35 / 500 (2368) |
| 2369–2376 | DL4r1 (`dl4r1_`), a calibration with DL2 round 4's recipe: as DL4a, but **`dl4r1_a`'s tab left open**; `dl4r1_b` made with Create Blank opened after `dl4r1_a` in the same tab (`/dl4r1_a/dl4r1_b`) and was drawn (first screenshot: still empty; drawn on request); `dl4r1_a` 112 / 66 / 500, `dl4r1_b` 70 / 328 / 500 | as planned | as predicted |
| 2377, 2378 | DL4r1: straight after the stroke, no read, no grid step: `delete_glyph dl4r1_x1_yes` (Yes); first read | deleted 6 → 5; flattened (about 75 %) | as predicted: 36 nodes, **0 with fractions**, 12 smooth, `is_composite: false`, `built`, 112 / 66 / 500 |
| 2379 | DL4r1: `dl4r1_a` in ELEMENTS (tabs closed, double-click) | plain contour | as predicted: "36/12" |
| 2380–2387 | DL4r2 (`dl4r2_`): DL4r1's recipe with `dl4r2_p1_nodlg` beside; `dl4r2_a` 73 / 129 / 500, `dl4r2_b` 53 / 254 / 500 | as planned | as predicted |
| 2388 | DL4r2, straight after the stroke: `/debug/trydelete?name=dl4r2_p1_nodlg&how=plain&go=yes` | `removeGlyph` only, 6 → 5, no side effect | as predicted |
| 2389 | DL4r2: first read of `dl4r2_a` | intact (about 60 %) | as predicted: 30 nodes, 10 with fractions, 8 smooth, `is_composite: true` |
| 2390, 2391 | DL4r2, straight after, no grid step: the control `delete_glyph dl4r2_x2_yes` (Yes), read | deleted 5 → 4; flattened (about 70 %) | as predicted: the mark via `dl4r2_k`; 0 with fractions, `is_composite: false`, `cached`, 73 / 129 / 500 |
| 2392, 2393 | DL4r2: the grid; `dl4r2_a` in ELEMENTS (selected in the grid) | 4 cells, x/4; plain contour | as predicted: 1/4; "30/10" |
| — | DL4r3 (`how=notify`) and DL4r5 (`/debug/trycreate how=notify`) | — | not run, the user's choice: the grid had dropped a glyph deleted by `removeGlyph` alone (2338, 2352), and DL3a covers a plain create (one run) |
| 2394–2401 | DL4r4 (`dl4r4_`): as DL4r2; the grid check moved after the control before the round (announced in chat), so that a grid switch cannot disarm the glyph before it; `dl4r4_a` 148 / 68 / 500, `dl4r4_b` 58 / 368 / 500 | as planned | as predicted |
| 2402 | DL4r4, straight after the stroke: `/debug/trydelete?name=dl4r4_p1_nodlg&how=modern&go=yes`, the first live call of `flPackage.deleteGlyph(<legacy glyph>)` | deleted 6 → 5, returns `True`, no side effect, no error (about 60 %) | deleted 6 → 5, no side effect, no error; **wrong: it returned `None`** (`NoneType`), although its documented signature says `bool` (1907) |
| 2403 | DL4r4: first read of `dl4r4_a` | intact (about 50 %) | intact: 39 nodes, 14 with fractions, 13 smooth, `is_composite: true` |
| 2404, 2405 | DL4r4, straight after: the control `delete_glyph dl4r4_x2_yes` (Yes), read | deleted 5 → 4; flattened | as predicted: the mark via `dl4r4_k`; 0 with fractions, `is_composite: false`, 148 / 68 / 500 |
| 2406, 2407 | DL4r4: the grid (after the control's `font.update()`); `dl4r4_a` in ELEMENTS (selected in the grid) | 4 cells, x/4; plain contour | as predicted: 1/4; "39/13" |

**Reading (one run each where a control flattened):** with DL2 round 4's recipe (the first glyph's tab left open, the second glyph opened after it in the same tab, the next step straight after the stroke) every control flattened (DL4r1, DL4r2, DL4r4). There, `removeGlyph` without `font.update()` (DL4r2) and `flPackage.deleteGlyph` (DL4r4) each deleted a glyph and left the armed brush glyph intact and still armed. The grid dropped a glyph deleted by `removeGlyph` alone before any `font.update()` (2338, 2352, in DL4a and DL4a2); for `flPackage.deleteGlyph` the grid was seen only after the control (2406). `flPackage.deleteGlyph` returns `None`, so only a re-read can confirm it. In DL4a, DL4a2 and DL4a3 (the first glyph's tab closed, the second glyph in a tab of its own, a read and a switch to the grid before the control) no control flattened, also without a probe (DL4a3); listener 0.229 changed only the probes, so the control ran 0.228's code. What kept those glyphs from flattening is open ([WATCH-POINTS.md](WATCH-POINTS.md)). Seen in passing: `finish_changes` after DL4a counted the round's first four changes as another server process's (the same client name), so Claude Desktop had replaced its Glyphbridge server between 2332 and 2339 (as in TO 1582). Every round's font holds nothing to keep.

### 2408–2409 R-A: the grid after `flPackage.deleteGlyph` alone, stopped (2026-12-04, listener 0.229 / server 0.102, DL4r4's font and listener run)

| # | Step | Predicted | Result |
|---|---|---|---|
| 2408 | `fontlab_status` | 0.229 / 0.102, DL4r4's "Unnamed Regular" the only font | as predicted |
| 2409 | `create_glyph dl5a_p1_nodlg` | created, 4 → 5, synced | as predicted |
| 2409a | the grid before, then `/debug/trydelete how=modern` | — | not run: the user stopped the research for a temporary fix (listener 0.230 / server 0.103); R-A to R-E are deferred ([CURRENT-STATUS.md](CURRENT-STATUS.md)) (2410 was given to V230) |

### 2410–2427 V230: the live check of listener 0.230 / server 0.103 (2026-12-04, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab; one round from a fresh FontLab start (FontLab quit without saving and reopened, the listener started, Claude Desktop restarted before the session), a font made by `create_font`, one master; no File > Save stage, nothing saved; results in [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8l)

**Why:** the first live run of 0.230's temporary F1 fix: do `delete_glyph`, `create_glyph` and `set_glyph_unicode` without `font.update()` keep an armed Power Brush glyph intact, does the grid follow, and does FontLab ask to save? Armed with DL4r1's recipe. Reads through the read script of [archive/DL4-PLAN-rounds-2026-12-04.md](archive/DL4-PLAN-rounds-2026-12-04.md) (client "glyphbridge-research"). Every prediction was stated in chat before its step. The planned control (`/debug/trydelete how=legacy_update` on `dl230_c1_nodlg`, 2424) was not run: after 2423 nothing was left to judge (announced in chat, the user's go); the grid check and the save question moved up.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2410 | `fontlab_status` | 0.230 / 0.103, reachable, no compatibility note, `changes_by_font` [] | as predicted; no font open |
| 2411 | `create_font`, no name | "Unnamed Regular", one master, 1 glyph | as predicted |
| 2412–2414 | `create_glyph` `v230_k`, `v230_x1_yes`, `dl230_c1_nodlg` | each created and synced; `display_refresh: "skipped"`, `display_refresh_reason: "power_brush_protection"`, the warning; no question | as predicted, 1 → 4; the mark's `glyph_has_changes` read false for `v230_k`, true for the other two |
| 2415 | the person draws `v230_a` (Create Blank, one Power Brush stroke, brush 50) | brush row | as predicted: 178 / 102 / 500 |
| 2416 | `list_glyphs` | five glyphs | as predicted |
| 2417 | `v230_a`'s tab left open; `v230_b` made with Create Blank, opened after it in the same tab (`/v230_a/v230_b`), one stroke | armed | as planned: 85 / 285 / 500, brush row |
| 2418 | straight after the stroke: `delete_glyph v230_x1_yes` (Yes) | deleted 6 → 5, refresh skipped | as predicted; the mark via `v230_k` |
| 2419 | first read of `v230_a` | intact (about 70 %) | as predicted: 33 nodes, 10 with fractions, 11 smooth, `is_composite: true`, `built`, 178 / 102 / 500 |
| 2420 | `create_glyph v230_n_nodlg` | created 5 → 6, refresh skipped, no question | as predicted; no question (the person) |
| 2421 | read `v230_a` | intact (about 75 %) | as predicted: unchanged, `cached` |
| 2422 | `set_glyph_unicode v230_k` 57344 | none → 57344, marked, refresh skipped | as predicted; `also_held_by` [], `glyphs_scanned` 5 |
| 2423 | read `v230_a` | intact (about 70 %) | **wrong: flattened**: 33 nodes, 0 with fractions, 10 smooth, `is_composite: false`, `cached`, 178 / 102 / 500; nothing was touched in FontLab between 2420 and 2423 (the person) |
| 2424 | the person clicks the font tab, no cell; the grid | 6 cells, x/6; `v230_x1_yes` gone, `v230_n_nodlg` shown | as predicted: 1/6 |
| 2425 | `v230_a` in ELEMENTS (the current glyph, in 2424's screenshot) | plain contour, "33/10" | plain contour, **"33/11"**: the second number is not the smooth count (as 2272's "72/26" with 17 smooth) |
| 2426 | `finish_changes` | 6 changes, the reminder, record complete | **7**: `create_font` counts too (left out of the prediction); otherwise as predicted |
| 2427 | the person closes the font with its X | FontLab asks to save (about 75 %); No | as predicted: asked; "Don't Save" |

**Reading (one run; no control after 2423):** `delete_glyph` and `create_glyph` without `font.update()` left an armed brush glyph intact, and it stayed armed: the next step flattened it. `set_glyph_unicode` flattened it without `font.update()`; which of its calls did it is open ([WATCH-POINTS.md](WATCH-POINTS.md)). With no `font.update()` in the font, the grid followed the delete and the create (2424), and FontLab asked to save on close after changes marked only by `notifyChangesApplied` (2427; the package as a whole, not per tool). The font holds nothing to keep.

### 2428–2430: `flGlyph` and `flLayer` names only, for writing to a master that is not current (2026-12-04; listener 0.230 / server 0.103, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab; no font open)

**Why:** step 1 of the research for the second build of design d, a `master` parameter ([DECISIONS.md](DECISIONS.md), 2026-11-28; [topics/masters.md](topics/masters.md) §7): can sidebearings be set on a layer that is not the active one? `/debug/moddir?module=fontlab&name=…` (names and docstrings only, nothing called); `fontlab_status` read 0.230 / 0.103 first. The predictions were stated in chat before the calls.

| # | Call | Predicted | Result |
|---|---|---|---|
| 2428 | `name=flGlyph&members=setSB,getSB,getLSB,getRSB,setLSB,setRSB` | no layer argument; as in [topics/geometry.md](topics/geometry.md) | as predicted: `bool setSB(double l, double r, bool move_guidelines, bool all_layers, QTransform tr)`, `(double l, double r) getSB(QTransform tr)`, `double getLSB(QTransform tr)`, `double getRSB(QTransform tr)`, `bool setLSB(double v, bool move_guidelines, QTransform tr)`, `bool setRSB(double v, QTransform tr)`; the only layer choice is `all_layers`, all or nothing |
| 2429 | `name=flLayer` (the member list; `contains=SB,Width,ransform,hift` was refused first: at most 3 tokens) | no sidebearing getter or setter (MR4) | as predicted: none; among the names `advanceWidth`, `applyTransform`, `transform`, `inkBox`, `metricsLeft`, `metricsRight`, `metricsWidth`, `resetMetricsLeft` / `Right` / `Width`, `setActive` |
| 2430 | `name=flLayer&members=applyTransform,transform,metricsLeft,metricsRight,metricsWidth,advanceWidth,inkBox,boundingBox,resetMetricsLeft`; `name=flGlyph&members=applyTransform,updateSidebearings,leftMetric,metricsLeft,updateActiveLayer,setLayers` | `applyTransform` takes a `QTransform`; the metrics are text | as predicted: `applyTransform([QTransform transform])`, `transform` a `QTransform`, `metricsLeft` / `Right` / `Width` `QString`, `advanceWidth` `double`, `QRectF inkBox([QTransform tx = QTransform()])`, `QRectF boundingBox()`, `resetMetricsLeft()`; on `flGlyph`: `applyTransform([QTransform transform])`, `bool updateSidebearings(bool nofify)` (FontLab's spelling), `leftMetric` a `QPointF`, `metricsLeft` `QString`, `flLayer updateActiveLayer(bool)`, `void setLayers(list(flLayer))` |

**Reading:** FontLab offers no single call that sets the sidebearings of one layer that is not active. Two routes are left for research, both in listener 0.231's `/debug/trymaster` stage `sb` ([CHANGELOG.md](CHANGELOG.md)): (A) make the layer active, `setSB`, make the earlier layer active again; (B) `layer.applyTransform` with a shift, then `layer.advanceWidth`. `flLayer.applyTransform` and `flLayer.transform` have never been called or read live.

### 2431–2435 MR10, stage A begun (2026-12-05; listener 0.231 / server 0.103, FontLab 8.9.5 in Demo mode, through Claude Code in Claude Desktop's Code tab; a font made with File > New Font, one master; no File > Save stage, nothing saved; plan: [archive/MR10-PLAN-run-2026-12-05.md](archive/MR10-PLAN-run-2026-12-05.md))

**Why:** the live run of listener 0.231's research stages for writing to a master that is not current. The predictions are the plan's, written before the run, and each was restated in chat before its step. The listener had been restarted alone on 2026-12-04 and not since.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2431 | `fontlab_status` | 0.231 / 0.103, reachable, no font open | as predicted; `changes_by_font` [] |
| 2432 | the person: File > New Font | "Unnamed Regular", one master `Regular` | the person reported the font open (the title not read back); the next replies name "Unnamed Regular", master `Regular`, `master_count` 1 |
| 2433 | `create_glyph` `mr11_a` … `mr11_e` | each created, layer `Regular`, marked; the 0.230 warning about the skipped refresh | as predicted: glyph count 1 → 6, `layer_created` `Regular` (`package master` for `mr11_a`, `other glyphs` after), synced, `display_refresh` `skipped` (`power_brush_protection`), the warning given in chat once before the first call; the mark called each time, `glyph_has_changes` **false for `mr11_a`** (the font's first glyph), true for the others |
| 2434 | `draw_polygon` (100,0) (400,0) (400,300) (100,300) on each | `verified`, 1 shape, 4 nodes; advance 0 | as predicted: left 100, right −400, ink width 300, synced, marked |
| 2435 | `set_glyph_width` 500 on each | 0 → 500, modern route, marked | as predicted: `outline_untouched`, synced, marked |

**Paused before 2436** (the user's choice): the person asked why the refresh was left out in every font, and chose to bring it back first (listener 0.232 / server 0.104, [CHANGELOG.md](CHANGELOG.md); [DECISIONS.md](DECISIONS.md), 2026-12-05). The font "Unnamed" with `mr11_a` … `mr11_e` stays open; the run resumes at 2436 on 0.232 / 0.104, whose research stages are those of 0.231.

**Not resumed** (2026-12-05): the listener, Claude Desktop and FontLab were all restarted after the build, so the font and `mr11_a` … `mr11_e` were gone (Demo mode). The run began again from stage A as 2456–2479, below; 2436–2455 are unused.

### 2456–2489: the MR10 repeat, FI and FW (2026-12-05; listener 0.232 / server 0.104, FontLab 8.9.5 in Demo mode, restarted before the run, through Claude Code in Claude Desktop's Code tab; a font made with File > New Font, a second master added in the GUI; no File > Save stage, nothing saved; plan: [archive/MR10-PLAN-run-2026-12-05.md](archive/MR10-PLAN-run-2026-12-05.md))

**Why:** the MR10 research, repeated from stage A after FontLab's restart, under the plan's rule for a repeat (prefix `mr12_`, new numbers); then two follow-ups on a third layer that appeared (FI, FW, both agreed in chat before they ran). **Numbering:** the plan's steps 2431–2437 are 2456–2462; the plan's 2437b got a number of its own (2463), so the plan's 2438–2453 are 2464–2479, and the plan's 2454 (closing the font) is 2489, after FI and FW; 2464a, 2469a, 2471a/b, 2475a–e and 2477a–c split one plan step or add a read. **Predictions:** the plan's, written before the run, each restated in chat before its step; those marked *(added)* were stated in chat before the call, not in the plan. Probe calls with `curl` against `http://127.0.0.1:8765/debug/…`; the gated ones each had the person's go-ahead (one for 2465–2467, one for stage C, one for 2469a, one for 2476–2479). Facts: [topics/masters.md](topics/masters.md) §8, §9.

| # | Step (plan #) | Predicted | Result |
|---|---|---|---|
| 2456 | `fontlab_status` (2431) | 0.232 / 0.104, reachable, no font open, `changes_by_font` [] | as predicted |
| 2457 | the person: File > New Font (2432) | "Unnamed Regular", one master `Regular` | as predicted (screenshot: title "Unnamed Regular", Fonts panel "Unnamed (one font)", `Regular`) |
| 2458 | `create_glyph` `mr12_a` … `mr12_e` (2433), after the Power Brush notice in chat | each created, `Regular`, synced, marked; `glyph_has_changes` false for `mr12_a`; **no `display_refresh` field** (0.232) | as predicted: count 1 → 6, `package master` then `other glyphs` |
| 2459 | `draw_polygon` (100,0) (400,0) (400,300) (100,300) on each (2434) | `verified`, 1 shape, 4 nodes, left 100, right −400, advance 0 | as predicted |
| 2460 | `set_glyph_width` 500 on each (2435) | 0 → 500, modern route, marked | as predicted, `outline_untouched` |
| 2461 | the person: Add Layer `Bold`, All glyphs, Add font master, Skip, not filled, not rasterized (2436) | title "Unnamed: Bold"; empty thumbnails | as predicted; the dialog was screenshot before filling in, and OK was clicked before the filled dialog was checked (its settings known from the person's report and the result); `.notdef` showed the one layer `Bold` |
| 2462 | `draw_polygon` (50,0) (450,0) (450,400) (50,400) on `mr12_a` (2437) | refused once (`master_unconfirmed`, `Bold`), nothing changed; repeated: `verified` on `Bold`, 500, 50 / 50 | as predicted: "changed to 'Bold' (was 'Regular')"; then `verified`, `sync_check` not_applicable, marked |
| 2463 | the same on `mr12_b` … `mr12_e` (2437b) | `verified` on `Bold`, no refusal | as predicted |
| 2464a | *(added: `.notdef`, selected, had no `Regular` row to click)* the person selects `mr12_a` | title stays "Unnamed: Bold"; both rows listed | as predicted; bottom bar 50 / 500 / 50; the thumbnails showed `Bold` |
| 2464b | the person clicks `Regular` in Layers & Masters (2438) | title "Unnamed: Regular" | as predicted; bottom bar 100 / 500 / 100 |
| 2465 | `trymaster stage=state&name=mr12_a` (2439) | current and active `Regular`; `Regular` 500, ink x 100–400, 100 / 100; `Bold` 500, 50–450, 50 / 50 | as predicted |
| 2466 | `movenode … master=Regular&node=2&dx=10&dy=-20` (2440) | refused, no write, no `Update`; `movenode` 1 | as predicted; `layer.transform` read live for the first time: the identity on both layers. `Bold` nodes: 0 (50,0), 1 (450,0), 2 (450,400), 3 (50,400) |
| 2467 | `width&name=mr12_e&master=Bold&value=520` (2441, control) | `Bold` 520, `Regular` 500, `Update` without error | as predicted; active layer still `Regular` |
| 2468 | `movenode&name=mr12_a&master=Bold&node=2&dx=10&dy=-20` (2442) | node 2 (450,400) → (460,380), `mismatches` [], `changed_as_expected` true; other masters, active layer, current master unchanged; matrices the identity. *(added)* ink x 50–460, 50 / 40 | the plan's predictions held, through the rebuilt wrapper too. **Failed *(added)*: `inkBox()` still x 50–450, so 50 / 50**, also through the rebuilt wrapper. The person chose to continue the stage, the ink box marked uncertain |
| 2469 | `addcontour&name=mr12_b&master=Bold&x0=600&y0=600&x1=650&y1=650` (2443) | `Bold` 2 contours, the rectangle last; `Regular` 1 | **the reply was lost:** a PowerShell pipe into Python added a byte-order mark and the parse failed. The call ran: FontLab's OUTPUT panel shows "answered" at 16:14:07, and 2469a counts it |
| 2469a | *(added, gated)* `state&name=mr12_b` | `addcontour` 1; `Bold` 1 shape, 8 nodes; `Regular` 4; current and active `Regular` | as predicted; the ink box still x 50–450 (lag). Contour count and order not readable by this stage (seen in 2475b) |
| 2470 | `sb&name=mr12_c&master=Bold&how=active&left=60&right=70` (2444) | `active_during` `Bold`, `setsb_returned` true, `switched_back` true; `Bold` 60–460, 530, 60 / 70 | as predicted, `changed_as_expected` true; **the ink box current** (60–460) |
| 2471a, b | the person selects `mr12_c`, then `mr12_e` (2445) | the title stays "Unnamed: Regular" both times | as predicted; bottom bar 100 / 500 / 100 each |
| 2472 | `sb&name=mr12_d&master=Bold&how=layer&left=60&right=70` (2446) | `shift_dx` 10, "in place", no `apply_error`; `Bold` 60–460, 530, 60 / 70; matrices the identity | as predicted (`QTransform().translate(dx, 0), in place`); the ink box current |
| 2473 | `movenode&name=mr12_e&master=Bold&node=0&dx=-10&dy=0&mark=yes` (2447) | (50,0) → (40,0); width 520; mark called, `glyph_has_changes` true. *(added)* the ink box most likely lagging | as predicted; the ink box x 50–450 (50 / 70) |
| 2474 | the person clicks `Bold` (2448) | title "Unnamed: Bold" | as predicted; the bottom bar of `mr12_e` read 50 / 520 / 70 (not 40: FontLab's left sidebearing lags too); `mr12_b`'s thumbnail showed the small square |
| 2475a–e | the person opens `mr12_a` … `mr12_e` (2449) | as each reply's `state_after` | outlines as predicted on all five, `Regular` as the orange outline. Canvas sidebearing markers caught up everywhere (`mr12_a` 50 / 40, `mr12_b` 50 / −150, `mr12_c`, `mr12_d` 60 / 70, `mr12_e` 40 / 70); the info box lagged on `mr12_a` (50 / 500 / 50) and `mr12_e` (50 / 520 / 70), current on the others; `mr12_b`'s Elements panel: two contours, the rectangle index 1. **New:** Layers & Masters listed a third row, `#instance` (`wt=400`), for `mr12_a`, `c`, `d`, `e`, not for `mr12_b` |
| 2476 | `state&name=mr12_d` (2450) | as 2472's `state_after`; current and active `Bold`. *(added)* `layers_len` 2 (about 60 %) | the plan's predictions held. **Failed *(added)*: `layers_len` 3.** The person chose to finish stage D first and decide on a follow-up before closing the font |
| 2477a–c | the person clicks `Regular`; then opens `mr12_c` and `mr12_d` (2451) | title "Unnamed: Regular"; 100 / 500 / 100 on each, no width followed | as predicted; `Bold` as the cyan outline |
| 2478 | `state&name=mr12_c` (2452) | `Regular` as in 2465; `Bold` as after 2470. *(added)* `layers_len` 3 | as predicted |
| 2479 | `finish_changes` (2453) | 20 changes (5 creates, 10 drawings, 5 widths; the refused call and the probe writes not counted), `complete` | as predicted; the bold reminder shown |
| 2480 | FI *(agreed in chat)*: `/debug/trylayer?stage=state` (read only) on `mr12_a` … `mr12_e` and `.notdef` | `layers_len` 3 for a, c, d, e; `mr12_b` 2 (about 55 %); `.notdef` 1 | as predicted; the legacy view counted the same; `.notdef` active `Bold` |
| 2481 | `create_glyph mr12_f` | maybe refused once (the master changed back to `Regular`); then both master layers | as predicted: refused once, then created, `master_layers_created` `Regular`, `Bold` |
| 2482 | `trylayer state mr12_f` | `layers_len` 2 | as predicted (legacy 2), active `Regular`, width 0 |
| 2483 | the person opens `mr12_f` in the glyph window | `#instance` listed (about 60 %) | as predicted; info box 0 / 0 / 0; a grey "f" drawn behind the empty glyph |
| 2484 | `trylayer state mr12_f` | `layers_len` 3 | as predicted (legacy 3): **opening the glyph added the layer**, nothing else between 2482 and 2484 |
| 2485 | FW *(agreed in chat)*: `/debug/walk?path=flWorkspace.instance.currentGlyph.glyph.layers` | `<list len=3>` | as predicted; the first path, without `.glyph`, stopped at `flGlyphInfo` (no `layers`) |
| 2486 | names only: `…layers[2]&stage=dir` (`curl -g`; without it `curl` refused the brackets locally) | an `flLayer` with `name`, `isMasterLayer`, `isActive` | as predicted; among the names `isService`, `isServiceMA`, `isWireframe`, `isMaskLayer`, `isImgLayer`, `isBodyLayer`, `instanceType`, `resetInkBox` (2487 showed this was the `Regular` layer; all three are `flLayer`) |
| 2487 | `…layers[0]`, `[1]`, `[2]`, `stage=read`, 19 attributes | order `Regular`, `Bold`, `#instance` (about 70 %); `#instance` not master, not active | **failed: the order is `#instance`, `Bold`, `Regular`.** `#instance`: `isMasterLayer` false, `isActive` false, **`isService` and `isServiceMA` true**, visible, unlocked, 0 shapes, width 0. All three: `instanceType` 5, `type` 61, not mask, image, wireframe or body layers. `isBack`, `isFront`, `flag`: methods off the whitelist, not called |
| 2488 | the person closes the `mr12_f` glyph tab; `trylayer state mr12_f` | `layers_len` 3 (about 55 %) | as predicted (legacy 3) |
| 2489 | the person closes the font with its X (2454) | FontLab asks to save; Don't Save | as predicted |

**Reading:** every plan prediction held. On a master that is neither current nor active, a node move, an added contour and both sidebearing routes changed that master's layer only, and left FontLab's current master and every glyph's active layer alone; selecting glyphs afterwards split nothing; FontLab showed the same outlines. `inkBox()` lagged after the direct node edits (2468, 2469, 2473) and was current after `setSB` and `applyTransform` (2470, 2472). Opening a glyph whose masters are compatible added a service layer `#instance`, first in `layers`, kept after the tab closed; one run each, no save.

### 2490–2503 V232: the live check of listener 0.232 / server 0.104 (2026-12-05, FontLab 8.9.5 in Demo mode, the same FontLab and listener run as 2456–2489, through Claude Code in Claude Desktop's Code tab; a font made by `create_font`, one master; no File > Save stage, nothing saved; results in [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8l)

**Why:** the live check of the restored display refresh ([DECISIONS.md](DECISIONS.md), 2026-12-05). A reply carries a `display_refresh` field only when the refresh is skipped, and the grid followed without `font.update()` in V230 (2424), so part A checks the three tools for regressions only; part B, by V230's arming recipe, shows whether `font.update()` runs (the accepted risk: an armed brush glyph flattened, as in DL2). The plan and both parts were agreed in chat; every prediction was stated in chat before its step. The Power Brush notice had been given in this conversation before 2458, so it was not repeated.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2490 | `fontlab_status` | 0.232 / 0.104, no font open; `changes_by_font`: the closed "Unnamed Regular" with 21 (about 60 %) | as predicted |
| 2491 | `create_font`, no name | "Unnamed Regular", one master, 1 glyph | as predicted; `person_notes` told |
| 2492 | `create_glyph` `v232_k`, `v232_d_yes` | 1 → 3, synced, marked, no `display_refresh` field; `glyph_has_changes` false for `v232_k` | as predicted, except **failed: `glyph_has_changes` true for `v232_k`**, the font's first glyph (false in 2412, 2433, 2458; unexplained) |
| 2493 | the person: the grid | both cells shown, no click | as predicted (1/3); grey placeholder letters "k" and "d" in the empty cells |
| 2494 | `set_glyph_unicode v232_k` 57344 | none → 57344, marked, no `display_refresh` field, `also_held_by` [] | as predicted |
| 2495 | `check_glyph_unicode v232_k` | 57344 | as predicted, `matches_standard` null |
| 2496 | `delete_glyph v232_d_yes`, the person to click Yes | deleted 3 → 2, no `display_refresh` field | **not answered in time**: the call went out with the message asking for the Yes, so the question counted down while the person read; nothing changed, as designed; the person was asked before a retry |
| 2496b | the same, after the person said "ready" | as 2496 | as predicted; the mark via `v232_k` |
| 2497 | the person: the grid | 2 cells, `v232_d_yes` gone | as predicted (1/2); the tooltip of `v232_k` showed "# E000" |
| 2498 | the person: `v232_a` (Create Blank, one Power Brush stroke, brush 50), its tab left open | a brush glyph | as predicted: 134 / 500 / 139, a brush element |
| 2499 | the person: `v232_b` with Create Blank, opened after it in the same tab (`/v232_a/v232_b`), one stroke | armed | as planned: 104 / 500 / 296 |
| 2500 | `create_glyph v232_n_nodlg` | 4 → 5, synced, marked, no question, no `display_refresh` field | as predicted |
| 2501 | read `v232_a` with DL4's read-only script (client "glyphbridge-research"), no read before | **flattened** (about 65 %) | as predicted: 31 nodes, 0 with fractions, 9 smooth, `is_composite` false, 134 / 139 / 500 |
| 2501b | the person selects `v232_a` (in the grid); ELEMENTS | a plain contour | as predicted: one plain contour, "31/11", no brush element; the grid showed all five glyphs |
| 2502 | `finish_changes` | 7 (`mr12_f` of the closed font and 6 here: the font, 3 creates, the Unicode, one delete); two "Unnamed Regular" rows with `same_name`, the new one `in_front`; complete (about 60 %) | as predicted: 16:21:18 not in front, 17:40:46–17:45:40 in front |
| 2503 | the person closes the font with its X | FontLab asks to save; Don't Save | as predicted |

**Reading (one run):** with the refresh back, `create_glyph`, `set_glyph_unicode` and `delete_glyph` worked, with no `display_refresh` field, and the grid followed each. `create_glyph`'s `font.update()` flattened an armed brush glyph (2501), as under 0.229 (DL2) and unlike under 0.230 (V230): the refresh runs again, and so does the risk told to the person. The font holds nothing to keep.

### 2504–2513 IN1: the `#instance` layer on a font with one master (2026-12-05, FontLab 8.9.5 in Demo mode, the same FontLab and listener run, listener 0.232 / server 0.104, through Claude Code in Claude Desktop's Code tab; a font made by `create_font`, one master; no File > Save stage, nothing saved)

**Why:** the research behind the user's choice (c) of 2026-12-05 ([DECISIONS.md](DECISIONS.md)): FI's control (2482–2484) repeated with one variable changed, one master instead of two. Does opening a glyph add a service layer when there is only one master? The plan was agreed in chat; every prediction was stated in chat before its step. Reads through the read-only `/debug/trylayer?stage=state`.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2504 | `fontlab_status` | 0.232 / 0.104, no font open; two "Unnamed Regular" rows with `same_name`, 21 and 7 | **failed in one number: 21 and 6** (an arithmetic slip: `mr12_f` belongs to the first font's 21); otherwise as predicted |
| 2505 | `create_font`, no name | "Unnamed Regular", one master, 1 glyph | as predicted; `person_notes` told |
| 2506 | `create_glyph in1_a` | created 1 → 2, `Regular`, synced, marked | as predicted; `glyph_has_changes` **true** for the font's first glyph, as in 2492 ([WATCH-POINTS.md](WATCH-POINTS.md)) |
| 2507 | `trylayer state in1_a` | `layers_len` 1, legacy 1, active `Regular` | as predicted |
| 2508 | the person opens `in1_a` in the glyph window | only `Regular` in Layers & Masters (about 65 %) | as predicted; a grey placeholder "a" behind the empty glyph |
| 2509 | `trylayer state in1_a` | `layers_len` 1 (about 65 %); if 2, a walk of the layers as 2510 | as predicted (legacy 1); 2510 not needed |
| 2511 | `finish_changes` | 2 changes, complete | as predicted |
| 2512 | the person closes the font with its X | FontLab asks to save; Don't Save | as predicted |

**Reading (one run):** on a font with one master, opening a glyph added no service layer; with two compatible masters it did (2484). The tools that count layers today on fonts with one master (`add_component`'s one-layer check, the `.notdef` count) do not meet `#instance` this way. The font holds nothing to keep.

### 2514–2527, 2545 MP1: the `master` parameter live, a partial run (2026-12-05; listener 0.234 / server 0.105, FontLab 8.9.5 in Demo mode, through Antigravity IDE with Gemini 4 Hydrogen Medium; a font made with File > New Font, a second master added in the GUI; no File > Save stage, nothing saved; plan: [MP1-PLAN.md](archive/MP1-PLAN-runs-2026-12-07.md))

**Why:** the first live run of the `master` parameter (listener 0.233 and 0.234, server 0.105). **Predictions:** 2514–2527 are the plan's, written before the run; 2545 and the `finish_changes` count of 27 are not in the plan, and whether they were stated in chat before the call is not recorded. **Review (2026-12-05, a Claude Code session):** 2527 ran its five calls at the same time, which server 0.105 does not handle safely (its per-call state is shared without a lock, [CURRENT-STATUS.md](CURRENT-STATUS.md)); 2545 differs from 2527 in the selection, the tool and the parallel calls, so the cause of 2527 is open ([WATCH-POINTS.md](WATCH-POINTS.md)). The rows below are as recorded in the run.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2514 | `fontlab_status` | 0.234 / 0.105, reachable, no font open, `changes_by_font` `[]` | Held |
| 2515 | the person: File > New Font | "Unnamed Regular", one master `Regular` | Held |
| 2516 | Power Brush notice in chat, then `create_glyph` `mp1_a` … `mp1_g` | each created, layer `Regular`, marked | Held (`glyph_has_changes` `false` on `mp1_a`, `true` on `mp1_b`–`mp1_g`) |
| 2517 | `draw_polygon` R on each | `verified`, 1 shape, 4 nodes, advance 0 | Held (all 7: `left` 100, `right` −400) |
| 2518 | `set_glyph_width` 500 on each | 0 → 500, modern route, marked | Held |
| 2519 | `get_glyph_width mp1_a`, `master` `Regular` | 500; `master` `Regular`, `current_master` `Regular`, `master_count` 1; no switch fields | Held |
| 2520 | `get_glyph_width mp1_a`, `master` `Bold` | refused before anything is read, listing `Regular` | Held |
| 2521 | the person: Add Layer `Bold` (All glyphs, Add font master, Skip, not filled, not rasterized) | title `"Unnamed: Bold"`; empty thumbnails | Held (confirmed by user) |
| 2522a | the person selects `mp1_a` in the grid (one click) | title `"Unnamed: Bold"`; both rows in Layers & Masters | Held (screenshots) |
| 2522b | the person clicks `Regular` in Layers & Masters | title `"Unnamed: Regular"` | Held (screenshots) |
| 2523 | `get_glyph_outline mp1_a` (no master) | R, `verified`; `master` `Regular`, `master_count` 2; `master_note` | Held |
| 2524 | `get_glyph_outline mp1_a`, `master` `Bold` | 0 nodes on `Bold`, empty layer; `master` `Bold`, `current_master` `Regular`; no switch fields | Held (`empty` true) |
| 2525 | `get_glyph_width mp1_a`, `master` `Bold` | 500 | Held (`width_source` `modern`) |
| 2526 | `get_glyph_width mp1_a`, `master` `Black` | refused before anything is read, listing `Regular` and `Bold` | Held |
| 2527 | `draw_polygon` B on `mp1_a` … `mp1_e`, `master` `Bold` (parallel batch) | each `verified` on `Bold`, 50 / 50, width 500; `active_layer_restored` true, `current_master_unchanged` true | **Failed on `mp1_a`:** `mp1_a` (selected at 2522a) drew B `verified` on `Bold` and restored `active_layer` to `Regular`, but `current_master_unchanged` was **`false`** (`master_note`: FontLab's current master read `Bold` after the switch back); FontLab's title read `"Unnamed: Bold"` (screenshot). `mp1_b`–`mp1_e` then saw `current_master` `Bold` and drew B on `Bold`. Stage C stopped (`2528–2536` and Stage D `2537–2544` not run) |
| 2545 | follow-up: the person clicks `Regular` (title `"Unnamed: Regular"`, `mp1_a` still selected), then `set_glyph_width mp1_g` 510, `master` `Bold` (`mp1_g` not selected) | 500 → 510 on `Bold`, `current_master` `Regular`, `active_layer_restored` true, `current_master_unchanged` true | Held (`width_source` modern, `current_master_unchanged` `true`) |
| — | `finish_changes`; the person closes the font without saving | 27 changes, `complete`; bold save reminder | Held (`27` changes: 21 Stage A + 5 in 2527 + 1 in 2545) |

### 2550–2561 MP2: the repeat of MP1, a partial run (2026-12-05 and 2026-12-06; listener 0.234 / server 0.105, FontLab 8.9.5 in Demo mode, through Codex; a font made with File > New Font, a second master added in the GUI; no File > Save stage, nothing saved; plan: [MP1-PLAN.md](archive/MP1-PLAN-runs-2026-12-07.md), MP2)

**Predictions:** the plan's for 2550–2560 and 2561a–b, written before the run; the run's record says each was stated in chat before its call, which the shared transcript (its final messages and question cards only) neither shows nor contradicts. 2561c (the repeat) and 2561d (`finish_changes` for the partial package, the plan's 2576) are not in the plan, and 2561c's entry names both possible outcomes, so it is not a prediction. Calls were serial, per the plan. The Add Layer dialog screenshot showed `Bold`, All glyphs, Add font master, Skip, with fill and rasterize unchecked. The user confirmed each planned title change.

| # | Call or step | Predicted | Result |
|---|---|---|---|
| 2550 | `fontlab_status` | 0.234 / 0.105 reachable, no font open | Held; the listener also reported 27 earlier changes from `antigravity-client` in another same-named font, 23:16–23:25; they may already have been saved |
| 2551 | the user: File > New Font; agent `get_current_font` check | Unnamed Regular, one master | Held; `get_current_font`: Unnamed Regular, one glyph, 1000 UPM; subsequent create replies named Regular and `master_count` 1 |
| 2552 | `create_glyph` `mp2_a` … `mp2_h`, one call each | each created on Regular | Held; all eight created, synced, and marked |
| 2553 | `draw_polygon` R on each glyph, one call each | verified, one shape, four nodes, advance 0 | Held; all eight verified, left 100, right −400, width 0 |
| 2554 | `set_glyph_width` 500 on each, one call each | 0 → 500, modern route | Held; all eight changed, outline untouched |
| 2555 | the user adds `Bold` as a font master | title `Unnamed: Bold` | Held; dialog settings matched the plan, title confirmed |
| 2556a–b | user selects `mp2_h`, then clicks `Regular` | title stays `Unnamed: Bold`, then becomes `Unnamed: Regular` | Both held |
| 2557 | `get_glyph_outline mp2_a`, no master | R, verified; Regular, two masters | Held |
| 2558 | `draw_polygon` B on unselected `mp2_g`, master `Bold`; user reads title | verified, 50/50, width 500; active layer restored and current master unchanged | Held; title remained `Unnamed: Regular` |
| 2559 | same draw on selected `mp2_h`; user reads title | verified, active layer restored; either the master stays Regular or changes to Bold | `verified`; active layer restored to Regular, but `current_master_unchanged` false and FontLab reported a switch back to Bold; user confirmed title `Unnamed: Bold`. Clicking Regular restored `Unnamed: Regular` |
| 2560 | `draw_polygon` B on unselected `mp2_a` … `mp2_e`, `master` `Bold`, serially | each verified, 50/50, width 500; current master stays Regular | Held for all five; each active layer returned to Regular and `current_master_unchanged` true |
| 2561a | `get_glyph_outline mp2_a`, no master | R on Regular | Held, verified |
| 2561b | same outline read, master `Bold` | B on Bold | Nodes held at x=50–450, y=0–400, but reply was `unverified`: FontLab's margins/ink width were 100/100 and 300, while `computed_from_nodes` gave 50/50 and 400; width 500. A read cannot count as verified when those values disagree |
| 2561c | immediate repeat of the Bold outline read | metrics catch up, or the same mismatch remains | Same mismatch, still `unverified` |
| 2561d | `finish_changes` for the partial package | 31 changes, complete | Held: 31 certain changes. Nothing was saved; the disposable font remained open |

**Reading:** the serial control pair (one run each) shows that selecting the target glyph caused the current-master move seen in MP1 2527; parallel calls were not needed. The named-master outline read remains unresolved: its nodes came from Bold, but its reported margins matched Regular on two consecutive reads. Stage C stopped after 2561c. Steps 2562 onward and Stage D (FontLab's visual glyph and kerning checks) were not run. A targeted read-only check of master-specific metrics is needed before resuming. FontLab's UI title was checked by the user; the glyph shapes and kerning panel were not visually checked. No File > Save stage was needed, and nothing was saved.

### 2584–2585 V106: the live check of server 0.106 (2026-12-06; listener 0.234 / server 0.106, FontLab 8.9.5 in Demo mode, through Claude Code; Calibri Light Light, the only font open, path `:/Calibri: Light`; reads only, no File > Save stage, nothing saved)

**Predictions:** stated in chat before the calls. Before the run, `fontlab_status` read 0.234 / 0.106 (the first live reading of server 0.106), `changes_by_font` [], the listener started at 14:29:08 (so MP2's font was gone), first with no font open, then with Calibri Light Light open.

| # | Call or step | Predicted | Result |
|---|---|---|---|
| 2584a–c | `get_glyph_width` `A`, `B`, `C`, sent as one parallel batch | all three answer, none refused with "Another Glyphbridge tool call was still running"; each with its own glyph's width (no number predicted), `font` "Calibri Light Light", `fonts_open` 1; no `font_note`, no widths-disagree note | Held: `A` 1154, `B` 1096, `C` 1096, each `width_source` modern, `master` `Light`, `master_count` 1, its own glyph's name |
| 2585 | `fontlab_status` | `changes_by_font` [] | Held |

**Reading:** a parallel batch of reads works on server 0.106, one run. **Not shown:** whether the three calls reached the server at the same time (Claude Code may send a batch one call after another, and no reply carries timing), so the lock's wait and its refusal after 5 s are still covered only by the stub tests (server part 64); the widths were not compared with FontLab's own; the Claude Desktop chat's server was not checked (it loads 0.106 only after Claude Desktop is fully quit and reopened).

### 2586–2598 MO1: the outline read on a named master (2026-12-06; listener 0.234 / server 0.106, FontLab 8.9.5 in Demo mode, through Claude Code; a font made with File > New Font, `Bold` added in the GUI; the gated read-only probe `/debug/trymaster stage=state`; no File > Save stage, nothing saved)

**Predictions:** stated in chat before each call or GUI step; 2595 and the `current_master_unchanged` of 2590c named both outcomes, so they are not predictions. Calls were serial. R is the square x 100–400, y 0–300 (100/100, ink width 300); B the square x 50–450, y 0–400 (50/50, ink width 400); width 500. FontLab's numbers are the user's screenshots.

| # | Call or step | Predicted | Result |
|---|---|---|---|
| 2586 | `fontlab_status` | 0.234 / 0.106, one font open, no changes | Held: Unnamed Regular, `font_note` for the change of font from Calibri Light Light |
| 2587 | the user: File > New Font (before 2586); `get_current_font` | one glyph | Held: 1 glyph, UPM 1000 |
| 2588 | `create_glyph mr13_a` | created, layer `Regular` | Held |
| 2589a–b | `draw_polygon` R; `set_glyph_width` 500 | `verified`, 100 / −400, advance 0; 0 → 500, modern | Both held |
| 2590a | the user: Add Layer `Bold` (All glyphs, Add font master, Skip, not filled, not rasterized) | title `Unnamed: Bold`, `mr13_a` empty | Held. `.notdef` was selected; its Layers & Masters panel listed `Bold` only |
| 2590b | the user clicks `Regular` in the FONTS panel | title `Unnamed: Regular` | Title `Unnamed: Regular`, but the user had also clicked `mr13_a` (selected, 1/2); see 2590d. The user then clicked an empty part of the grid: 0/2 selected, `mr13_a` still FontLab's current glyph (grey cell, named in the bottom bar) |
| 2590c | `draw_polygon` B on `mr13_a`, `master` `Bold` (current glyph, not selected) | `verified` on `Bold`, 50/50, width 500, `active_layer_restored` true | Held; **`current_master_unchanged` false**, title `Unnamed: Bold`, bottom bar 50 / 500 / 50, Layers & Masters highlighting `Bold`. The reply contradicts itself: `current_master` "Regular" and `master_note` "was not changed", then "read differently after the switch back: … 'Bold'" |
| 2590d | the user clicks `Regular` in the FONTS panel | title `Unnamed: Regular` | **Wrong:** title still `Unnamed: Bold`, bottom bar 50 / 500 / 50 |
| 2590e | the user clicks `Regular` in Layers & Masters | title `Unnamed: Regular`, 100 / 500 / 100 | Held |
| 2591 | `get_glyph_outline mr13_a`, no master | R `verified` | Held |
| 2592 | the same, `master` `Bold` | B's nodes; FontLab's 100/100, ink width 300; `unverified` | Held: `computed_from_nodes` 50/50, 400; the vertical check held (`layer.inkBox()` 0–400); `outline_lag_note` named an edit lag as a possible cause |
| 2593 | probe `stage=state`, `mr13_a` | `Regular` active; `Regular` 500, ink box 100–400; `Bold` 500, ink box 50–450 | Held: `current_master` `Regular`; `Bold` `is_active` false, sidebearings computed 50/50 |
| 2594 | the user clicks `Bold` in Layers & Masters | title `Unnamed: Bold`, 50 / 500 / 50 | Held |
| 2595 | the probe again | (both outcomes named) | `current_master` `Bold`; `mr13_a`'s active layer `Bold`; each layer's values unchanged |
| 2596 | `get_glyph_outline mr13_a`, `master` `Regular` (the reversed control) | R's nodes; FontLab's 50/50, ink width 400; `unverified` | Held: `computed_from_nodes` 100/100, 300; vertical check held (0–300) |
| 2597 | `get_glyph_outline mr13_a`, no master | B `verified` | Held |
| 2598 | `finish_changes`; the user closes the font without saving | 4 changes, `complete`; the bold reminder | Held: 4 changes, `complete`. The user was asked to close the font without saving; not confirmed when this was written; on 2026-12-07 `fontlab_status` read no font open and no change since the listener started, so the font was gone (FontLab's Demo mode cannot save) |

**Reading (one run each, straight contours):** the outline read on a named master compares the named layer's nodes with FontLab's glyph-level sidebearings and advance width, which follow the glyph's active layer: they were `Regular`'s with `Regular` active (2592) and `Bold`'s with `Bold` active (2596). The named layer's own `advanceWidth` and `inkBox()` matched its nodes (2593, 2595), right after `draw_polygon`; after direct node edits `inkBox()` lagged on such a layer (2468), not repeated here. Seen once, with no control in this run: a write with `master` to FontLab's current glyph, not selected, moved the current master (2590c; compare MP2 2558, an unselected glyph, no move). The FONTS panel's `Regular` row did not change the master (2590d), so the title change of 2590b came most likely from the click on `mr13_a` (not tested alone).

### 2630–2632 R235: `/restart` live (2026-12-07; listener 0.235 / server 0.107, FontLab 8.9.5 in Demo mode, through Claude Code with `Invoke-RestMethod`; no font open; no File > Save stage, nothing saved)

**Predictions:** stated in chat before each step. The panels were docked, so the captures (`scripts/capture-fontlab.ps1`) show one window.

| # | Call or step | Predicted | Result |
|---|---|---|---|
| 2630 | 0.234 stopped with `/shutdown`; the user ran 0.235 from the Scripting panel; `/version` | 0.235 | Held; `/font/current` `{"open":false}` |
| 2631 | `/restart`, the deployed file unchanged; `/version` polled; `/font/current`; a capture | `restarting` true, 0.235 → 0.235; 0.235 answers within about a second; the same read; OUTPUT shows the restart line, "Listener stopped." and new start lines | Held: answered after 22 ms; `{"open":false}`; OUTPUT as predicted |
| 2632 | `def broken(:` appended to the deployed copy; `/restart`; the real file copied back; `/version`; a capture | `restarting` false with a `SyntaxError`; 0.235 keeps answering; no new start lines | Held: `SyntaxError … line 20573`; the real file back, md5 identical |

**Reading:** a running listener restarts itself, and a broken file is refused with the old listener left running; one run each. Windows freed the port at once. **Not run:** the retries while the port is not free and the fall-back to the old listener; a restart into another version; macOS.

### 2633–2637 V107: the live check of server 0.107 (2026-12-07; listener 0.235 / server 0.107, FontLab 8.9.5 in Demo mode, through Claude Code; a new font from `create_font`; no File > Save stage, nothing saved)

**Predictions:** stated in chat before each step. The plan named a font opened from a file; the user asked why the agent did not make one, and a new font was used: 0.107 changed tool descriptions only.

| # | Call or step | Predicted | Result |
|---|---|---|---|
| 2633 | `fontlab_status` | 0.235 / 0.107 | Held; no font open |
| — | the loaded descriptions of `create_glyph`, `delete_glyph`, `set_glyph_unicode` | no Power Brush notice | Held |
| 2634 | `create_font`, no name | a new `Unnamed…` font | Held: "Unnamed Regular" |
| 2635 | `create_glyph` `v107_yes` | created with a layer; no Power Brush mention | Held |
| 2636 | `delete_glyph` `v107_yes`, sent together with a computer-use batch that waits and then presses `y` | both outcomes named: the key answers Yes, or the question closes after 45 s | Neither: deleted, no Power Brush mention, but the screenshot taken before the key press already showed the glyph gone. The Yes was a click the agent did not make (taken to be the user's, not confirmed) |
| 2637 | `finish_changes` | 3 changes, one font, `complete`, a save reminder | Held |

**Reading:** server 0.107 runs in Claude Code, and its replies and three descriptions carry no notice; one run. In this one try the agent's two calls did not overlap, so it could not answer a question raised by its own call. Seen afterwards, not predicted: closing the font with its X, FontLab asked "Save changes … before closing?" although only `.notdef` was left and 2636's reply had carried `save_question_note` (Don't Save; one run; whether the new glyph's mark or something else raised it was not isolated). **Not run:** `set_glyph_unicode`; the Claude Desktop chat and the other AI apps.

### 2599–2624 MP3: the rest of MP2 (2026-12-07; listener 0.235 / server 0.107, FontLab 8.9.5 in Demo mode, through Claude Code in autonomous mode; a new font from File > New Font; no File > Save stage, nothing saved)

**Predictions:** those of [MP1-PLAN.md](archive/MP1-PLAN-runs-2026-12-07.md), written before the run and restated in chat; 2599's listener version was corrected to 0.235 before the call. The agent did the GUI steps by desktop control.

| # | Result |
|---|---|
| 2599–2603 | Held: no font open; "Unnamed Regular", one glyph; `mr14_a`–`mr14_g` created, R drawn (`verified`, advance 0), width 0 → 500 (modern), all marked |
| 2604–2605b | Held: `Bold` added to all glyphs; `mr14_g` selected, the title still "Unnamed: Bold"; after the `Regular` row, "Unnamed: Regular". Before 2604 the agent cleared the grid's encoding view and selected `mr14_a` (not in the plan) |
| 2606 | Held: R, `verified`, `master` `Regular`, `master_count` 2 |
| 2607 | Held, five times: B on `Bold` `verified`, 50 / 50, width 500, `active_layer_restored` and `current_master_unchanged` true |
| 2608 | Held: `Regular` `verified`; `Bold` `unverified`, computed 50 / 50 / 400 against FontLab's 100 / 100 / 300, vertical check held, `outline_lag_note` |
| 2609 | Held: 500 → 520 on `Bold`; reads 500 (no master) and 520 (`Bold`) |
| 2610 | Held: 500 → 480 on `Regular`, no refusal, the note that another master may follow |
| 2611 | Held: `Bold` 60 / 70, width 530; an added read of `Regular`: 100 / 100, width 500 |
| 2612a, 2612b | Held: node 2 (450,400) → (460,380) on `Bold`, `verified`, computed 50 / 40, FontLab's own 50 / 50 (`fontlab_sidebearings_current` false) |
| 2612c | Probe (`stage=state`, the user's go-ahead): `Regular` active, 500, ink x 100–400; `Bold` 500, ink box x 50–450 although the node was at 460. The probe gives node counts, not positions |
| 2612d | Held: (460,380) in the read, `unverified`, computed 50 / 40, ink width 410 |
| 2612e | Probe again: `Bold`'s ink box still x 50–450; the read of 2612d did not bring it up to date |
| 2613 | Held: `Bold` 2 contours, `verified`; an added read of `Regular` after 2622: 1 contour |
| 2614 | Held: `draw_path` refused, nothing changed; its text calls `Bold` "the current master" and then says FontLab's current master is `Regular` |
| 2615–2616 | Held: −40 in `Bold`'s table, `current_master` `Regular`; without `master` 0, `none`. Not predicted: with a master named, the `agent_instruction` of both kerning tools still says "the current master" was written or read |
| 2617–2618 | Held: "Unnamed: Regular" after `mr14_c` and `mr14_e`; "Unnamed: Bold" after the `Bold` row |
| 2619 | Held (screenshots): `mr14_a` 50 / 500 / 50; `mr14_b` 50 / 520 / 70; `mr14_c` 60 / 530 / 70; `mr14_d` the moved corner, its info box still 50 / 50 and the right margin marker 40; `mr14_e` two contours; `mr14_f` empty, width 480 (FontLab carried `Regular`'s width over); `mr14_g` empty, 500 |
| 2620–2622 | Held: the panel showed the pair on `Bold` only; reads 520 and −40 on `Bold`; `mr14_b` and `mr14_c` 100 / 500 / 100 on `Regular` |
| 2623–2624 | Held: 32 changes, `complete`; FontLab asked to save; Don't Save |

**Deviation:** in 2601 and 2603 the last five calls were sent in one message each; they ran one after another, but each result was not read before the next.

**Reading:** with two masters and straight contours, writes with `master` to glyphs neither selected nor current changed that master and left FontLab's current master alone, one run each; the ten tools that take `master` have now all run live (`draw_path` its refusal only). A layer's own `inkBox()` lagged after a node move and a read did not refresh it. **Not run:** curves, three masters, a write to the selected or current glyph (MP2 2559, MO1 2590c), Edit > Undo.

### 2638–2649 V236: the outline read on a named master (2026-12-07; listener 0.236, FontLab 8.9.5 in Demo mode, autonomous mode; writes through Claude Code's server 0.107, the 0.108 reads by running the repository's server code as a script; a new font from `create_font`, two masters; no File > Save stage, nothing saved)

**Predictions:** stated in chat before each step.

| # | Call or step | Result |
|---|---|---|
| 2638 | `/restart` done before it; `fontlab_status` | Held: 0.236, no font open |
| 2639–2642 | `create_font`; `mr15_a`, `mr15_g`; R on `mr15_a`, width 500; `Bold` added in FontLab; `mr15_g` selected, `Regular` clicked | Held |
| 2643 | `draw_polygon` B on `mr15_a`, `master` `Bold` | Held: `verified`, 50 / 50, width 500 |
| 2644 | 0.108 outline read, `Bold` | Held: `verified`, 50 / 50, 500, ink 400, `margins_source`; `current_master` `Regular` |
| 2645 | control: 0.108, no master | Held: `verified`, 100 / 100, no `margins_source` |
| 2646 | control: the same `Bold` read through 0.107 | Held: `unverified`, `Regular`'s 100 / 100 |
| 2647 | width 520 on `Bold`; 0.108 read | Held: `verified`, 50 / 70, 520 |
| 2648 | node (450,400) → (460,380) on `Bold`; 0.108 read | Held: `unverified`, 50 / 70 from the stale ink box, computed right 60, `outline_lag_note` |
| 2649 | 0.108 `get_kerning` and `draw_path` on `Bold` | Held: neither calls `Bold` the current master; `draw_path` refused, nothing changed |

`finish_changes`: 8 changes, `incomplete` because the listener had restarted; the font closed with Don't Save (FontLab asked).

**Reading:** the outline read of a master that is not active is confirmed against that layer's own values, and stays `unverified` after a node move, one run each, straight contours. **Not run:** 0.108 inside an AI app (run in V108, below); a read without `master` on a glyph out of step with the current master (stub-tested); components, curves, an element transform.

### 2650–2657 V108: server 0.108 inside an AI app (2026-12-07; listener 0.236 / server 0.108, loaded by a new Claude Code session; FontLab 8.9.5 in Demo mode, autonomous mode; a new font from `create_font`, two masters; the GUI steps by the agent's desktop control; no File > Save stage, nothing saved)

**Predictions:** stated in chat before the run, from V236.

| # | Call or step | Predicted | Result |
|---|---|---|---|
| 2650 | `create_font` | Unnamed, one master `Regular`, Encoding None | Held (Encoding None in a screenshot) |
| 2651 | `create_glyph` `mv_a`, `mv_g` | a `Regular` layer each | Held |
| 2652 | `draw_polygon` R (100,0)–(400,400) on `mv_a`; width 500 | `verified`, 100 / 100 | Held (`draw_polygon` verified, width 0 → 500) |
| 2653 | Add Layer: `Bold`, All glyphs, Add font master, Fill unticked (agent, desktop control) | title "Unnamed: Bold" | Held |
| 2654 | `mv_g` selected, `Regular` clicked in Layers & Masters (agent) | title shows `Regular` | Held ("Unnamed: Regular") |
| 2655 | `draw_polygon` B (50,0)–(450,400) on `mv_a`, `master` `Bold` | `verified`, 50 / 50, 500, `current_master` `Regular` | Held: also ink 400, `current_master_unchanged` true, `active_layer_restored` true |
| 2656 | `get_glyph_outline mv_a`, `master` `Bold`, through the session's server | `verified`, 50 / 50, 500, ink 400, `margins_source`, `current_master` `Regular` | Held: `checked_against` "the layer read" |
| 2657 | control: the same read, no master | `verified`, 100 / 100, no `margins_source` | Held (`master` `Regular`) |

`finish_changes`: 6 changes, `complete`. The font was left open, unsaved; it holds nothing to keep.

**Reading:** server 0.108 gives the same outline reads inside Claude Code as it gave as a script in V236 (2644, 2645), one run, straight contours. The OUTPUT panel named the client `local-agent-mode` with the launcher `CLAUDE`.

### 2658–2669 NS: writes to a master that is not current, with no layer switch (2026-12-07; listener 0.237 / server 0.108, FontLab 8.9.5 in Demo mode, autonomous mode, through Claude Code; gated probes run on the user's `go=yes`; no File > Save stage, nothing saved)

**Setup:** the unsaved font "Unnamed Regular", masters `Regular` and `Bold`; `mr16_s` selected and FontLab's current glyph (named in the bottom bar), the control `mr16_c` neither; both drawn (100,0)–(400,400), width 500, on `Regular`; `Regular` current. Every write went to `Bold`, the control first in each stage. **Predictions:** stated in chat before the calls.

| # | Call or step | Predicted | Result |
|---|---|---|---|
| 2658a, b | `stage=state`, both glyphs | `Bold` empty, width 0 (less firm: 500) | `Bold` empty, **width 500** |
| 2658, 2659 | `stage=draw` (50,0)–(450,400), `mark=yes` | 4 nodes, width 500 | Held, both |
| 2660, 2661 | `stage=width` 520 (500 was already there; this stage has no mark) | 520, 50 / 70 | Held, both |
| 2662, 2663 | `stage=movenode` contour 0 node 2, +10 / −20, `mark=yes` | node (460,380); from the nodes 50 / 60; ink box probably still 50–450 | Held, both, the lag included |
| 2664, 2665 | `stage=sb how=layer box=nodes` 60 / 70, `mark=yes` | shift +10, width 540, 60 / 70 | Held, both; `inkBox()` current (60–470) |
| 2666, 2667 | `stage=addcontour` (600,600)–(650,650), `mark=yes` | 2 contours; from the nodes 60 / −110; ink box probably still 60–470 | Held; **the ink box lagged in `mr16_c`'s reply, not in `mr16_s`'s** (60–650) |
| 2667a, b | `stage=state`, both glyphs | as left | Held; `mr16_c`'s ink box now 60–650 |
| 2668 | positive control, product `set_glyph_width mr16_s` 560, `master` `Bold` (switches layers) | the master moves to `Bold`, the active layer is switched back | Held: `current_master_unchanged` false, `active_layer_restored` true, title "Unnamed: Bold"; FontLab's bottom bar 60 / 560 / −90 |
| 2669 | added during the run: `mr16_c` selected, `Bold` clicked (agent, desktop control, a live screenshot) | bottom bar 60 / 540 / −110 | Held, 2 contours in Elements |

After each of the ten probe writes: `current_master_unchanged` true (also read at the start of the next call), the glyph's active layer `Regular`, `Regular` unchanged, and the title "Unnamed: Regular" in a capture (2667's taken after 2667b). After 2669 the agent clicked `Regular` and reselected `mr16_s` (bottom bar 100 / 500 / 100). 2668's `master_note` said both that the current master "was not changed" and that it read `Bold`. `finish_changes`: 1 change (2668), `complete`; the probe writes are not in that count. The font holds nothing to keep.

**Reading:** on the selected glyph, as on the control, none of the five writes by master name moved FontLab's current master, while one write that switches the layer did (2668). One run each, straight contours, two masters. **Not run:** curves, open contours, a glyph that is current but not selected, a glyph open in the glyph window, the product tools without the switch (not built).

### 2670–2689 NW: the write with `master` and no layer switch, product tools (2026-12-07; listener 0.238 for 2670–2679, 0.239 from 2680; the session's server 0.108 through Claude Code, 2688 server 0.109 run as a script; FontLab 8.9.5 in Demo mode, autonomous mode; no File > Save stage, nothing saved)

**Setup:** the unsaved font "Unnamed Regular", masters `Regular` (current) and `Bold`; `mr17_s`, `mr17_c`, `mr17_x`, `mr17_o` made by `create_glyph`; `mr17_s` selected by a click, `mr17_c` the control. Every write named `Bold` unless said. **Predictions:** stated in chat before the calls.

| # | Call or step | Predicted | Result |
|---|---|---|---|
| 2670, 2671 | `draw_polygon` (50,0)–(450,400), `mr17_c`, `mr17_s` | 50 / 50, width 500 | Drawn; **width 0**, so 50 / −450 |
| 2672, 2673 | `set_glyph_width` 520 | after 2670: 0 → 520 | Held, both |
| 2674, 2675 | `move_nodes` (450,400) → (460,380) | 50 / 60 | Held, both |
| 2676, 2677 | `set_glyph_sidebearings` 60 / 70 | shift +10, width 540 | Held, both |
| 2678, 2679 | `add_contours` square (600,0)–(650,50) | 60 / −110 | Held, both |
| 2680, 2681 | `mr17_x`: `draw_polygon` (100,0)–(200,100), then `add_contours` with a curve whose extreme is x 450 (control points 500) | right edge 450 | Held; FontLab's ink box agreed (`fontlab_sidebearings` 100 / −450) |
| 2682 | `mr17_x` sidebearings 20 / 30 | width 400 (control points would give 450) | Held |
| 2683–2685 | `mr17_o`: the same square, an open line to (650,100), sidebearings 20 / 30 | width 600 | Held |
| 2686 | `Bold` clicked (desktop control); FontLab's bottom bar for `mr17_s`, `_c`, `_x`, `_o` | 60/540/−110 twice, 20/400/30, 20/600/30 | **All four held** (live screenshots) |
| 2687 | `Regular` clicked; `mr17_s` current but not selected (Ctrl+click); width 545 | `Bold` 540 → 545, `Regular` stays current | Held (title "Unnamed: Regular"; the bar named `mr17_s` and read 0/9 selected, a live zoom after 2689 with no click in between) |
| 2688 | server 0.109 as a script: `mr17_c` sidebearings 60.5 / 70 | written 61 / 70, width 721, `sidebearings_rounded` | Held |
| 2689 | control of the untouched path: `draw_polygon` into `mr17_c` `Regular`, no `master` | left 0 | Held (0 / 440, width 540) |

Every named-master reply of 2670–2687 said `current_master_unchanged` true. The replies of the session's server 0.108 also showed `active_layer_restored` false, its own computation from a field the new listener no longer sends. In 2674–2679 (0.238) `fontlab_sidebearings` were the listener's node-computed values, not FontLab's (fixed in 0.239). After 2686 the empty `Regular` layer of `mr17_s` showed width 540, never written (the carry-over at a master switch, MM3 2198). `finish_changes`: 22 changes, record `incomplete` (listener restart), 2688 listed apart. One run each. **Not run:** a layer with two plain shapes, components, anchors, a glyph open in the glyph window, a drawing into a glyph with no layers, the refusals of route B (stub only), and 0.239's `fontlab_sidebearings` where FontLab's ink box lags (the lagging case ran on 0.238 only). The font holds nothing to keep.

### 2690–2696 V109: a `master` write through server 0.109 inside Claude Code (2026-12-07; listener 0.239; FontLab 8.9.5 in Demo mode, autonomous mode; no File > Save stage, nothing saved)

**Setup:** NW's unsaved font, `Regular` current, a new session's server process; `mr18_a` new, neither selected nor current (`mr17_s` was). **Predictions:** stated in chat before the calls.

| # | Call or step | Predicted | Result |
|---|---|---|---|
| 2690 | `create_glyph mr18_a` | refused once, naming `Regular` | Held: nothing created |
| 2691 | the same call | created, a layer per master | Held |
| 2692 | `draw_polygon` (50,0)–(450,400), `master` `Bold` | 50 / −450, width 0, `Regular` stays current | Held, `verified` |
| 2693 | `set_glyph_width` 520, `master` `Bold` | 0 → 520, `Regular` stays current | Held |
| 2694 | `get_glyph_outline`, `master` `Bold` | `verified`, 50 / 70, width 520 | Held (`margins_source`: the layer's own) |
| 2695 | `get_glyph_outline`, no `master` (control) | `Regular`, empty | Held |
| 2696 | a capture (`scripts/capture-fontlab.ps1`) | title "Unnamed: Regular" | Held; `Regular` highlighted in Layers & Masters |

Both writes replied `current_master_unchanged` true. `finish_changes`: 3 changes, record `complete`; NW's changes listed apart. One run each. **Not run through server 0.109 in an AI app:** a selected or current glyph, sidebearings, node moves, added contours. The font holds nothing to keep.

### 2697–2714 DU: `set_glyph_unicode` and `delete_glyph` on a font with two masters (2026-12-07; listener 0.239 / server 0.109, FontLab 8.9.5 in Demo mode, autonomous mode; no File > Save stage, nothing saved)

**Setup:** V109's font, `Regular` current; `mr19_u` and `mr19_yes` new. **Predictions:** stated in chat before the calls.

| # | Call or step | Predicted | Result |
|---|---|---|---|
| 2697, 2698 | `create_glyph` `mr19_u`, `mr19_yes` | a layer per master | Held |
| 2699–2702 | `mr19_u`: square 0–100 and width 400 on `Regular`; square 0–300 and width 600 on `Bold` (`master`) | 0 / 300 on both | Held |
| 2703, 2704 | outline reads, both masters | `verified`, as above | Held |
| 2705, 2706 | `set_glyph_unicode` `mr19_u` 57344, then `check_glyph_unicode` | set, no other holder, no master named | Held |
| 2707, 2708 | outline reads again | identical | Held |
| 2709 | `delete_glyph mr19_yes`, Yes clicked by the agent (desktop control). Run as a script (server 0.109's function), not as the app's tool: an agent cannot answer the question its own call waits on (2636) | deleted, 12 → 11 | Held; the reply names no master |
| 2710 | `list_glyphs`, `check_glyph_unicode mr19_u` | 11, still 57344 | Held |
| 2711–2713 | outline reads: `mr19_u` both masters, `mr18_a` `Bold` | unchanged (`mr18_a` 50 / 70, 520) | Held |
| 2714 | `Regular` still current | yes | Held: title "Unnamed: Regular" (desktop-control screenshot) |

`finish_changes`: 7 changes, record `complete`; 2709 listed apart (a client with no name). One run each, plain straight squares. **Not run:** a deleted glyph that is current or selected, with components or kerning, or used as a component's source; removing a Unicode value; three masters. The font holds nothing to keep.

### 2715–2730 AN: anchors and `set_glyph_sidebearings` (2026-12-07; listener 0.239 / server 0.109, FontLab 8.9.5 in Demo mode, autonomous mode, through Claude Code; two fonts from `create_font`; no File > Save stage, nothing saved)

No tool reads anchors: every anchor position is the anchor's own X / Y readout in desktop-control screenshots of the live screen (not `capture-fontlab.ps1`). The GUI steps were the agent's. Predictions for 2724–2730 were written in chat before each step; 2715–2723 are set-up.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2715–2717 | `create_font` ("Unnamed1", beside another unsaved font); `an1_a`, `an1_b`: a square x 100–400, width 500 | — | verified; Encoding None |
| 2718 | GUI: `an1_a` opened, Add Anchor above the square | — | `a1` (250, 402) |
| 2719–2721 | GUI: Add Layer, All glyphs, Add font master, `Bold`; the same squares drawn into `Bold`; Add Anchor on `Bold` of `an1_a` | — | `Bold` came empty, width 500, current; `a1` (250, 402) |
| 2722, 2723 | `Regular` clicked; `an1_b` opened too (both glyphs then held `#instance`); `an1_b` not used further | — | `a1` (250, 402) on `Regular` |
| 2724 | tool, `an1_a`, current `Regular`: left 130, right 80 | x 130–430, width 510; anchor (280, 402) about 60 %, else stays; `Bold`'s stays | refused once by the master check, repeated: `verified`. **Anchor stayed (250, 402).** `Bold`: anchor (250, 402), x 100–400; its width read 510 after the master click |
| 2725 | tool, `master` `Bold`, FontLab on `Regular`: left 140, right 90 | x 140–440, width 530; `Bold`'s anchor stays about 55 %, else (290, 402) | `verified`, `current_master_unchanged`; **anchor moved to (290, 402)** |
| 2726 | control, tool with `Bold` current, no `master`: left 160, right 60 | x 160–460, width 520; anchor stays about 85 % | refused once, repeated: `verified`; **stayed (290, 402)** |
| 2727 | GUI: 180 typed into FontLab's left sidebearing box, `Bold` | x 180–480, width 540; anchor (310, 402) or stays, even odds | 180 / 60 / 540; **anchor moved to (310, 402)** |
| 2728 | a one-master font ("Unnamed2"), `an2_a` set up the same, anchor (250, 402); tool: left 130, right 80 | x 130–430, width 510; anchor stays about 90 % | Held |
| 2729 | GUI: 150 typed into the same box | x 150–450, width 530; anchor (270, 402) | Held |
| 2730 | `an1_a` `Regular` after the `Bold` writes | 130 / 80 / 510, anchor (250, 402) | Held |

`finish_changes`: 17 changes, record `complete`. One run per case, a straight square, one anchor. The GUI edits of 2727 and 2729 moved the anchor from the old place, so the unmoved anchors were not a display lag. **Not run:** guides, dragging the sidebearing line, `setSB`'s third argument.

### 2731–2741 AN2: `setSB`'s third argument, and the fix (2026-12-07; listener 0.240 (research) for 2734–2738, 0.241 for 2739–2741; the session's server 0.109; FontLab 8.9.5 in Demo mode, autonomous mode, through Claude Code; the gated probe run on the user's "Yes, build and run"; no File > Save stage, nothing saved)

Instrument as in AN: the readouts of anchors and guides in desktop-control screenshots. Probe calls: `/debug/trymetrics` `stage=set&what=sb&route=modern&go=yes`, one `setSB` and one `flGlyph.update()` each. Predictions written in chat before 2734–2741.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2731 | listener 0.240 deployed, `/restart` | — | `/version` 0.240 |
| 2732 | the three open test fonts (AN's two and the earlier rounds' "Unnamed", test glyphs only) closed with Don't Save, so that one font is open | — | closed |
| 2733 | `create_font`; `tri_an_a`: a square x 100–400, width 500, an anchor, a vertical guide dragged from the ruler | — | anchor (250, 402), guide 382 |
| 2734 | control: third argument `False`, left 130, right 80 | x 130–430, width 510; anchor stays about 97 %; guide stays about 95 % | Held (FontLab's info box kept the old numbers until the glyph was reopened) |
| 2735 | third argument `True`, left 150, right 80 | x 150–450, width 530; anchor (270, 402) about 40 %; guide 402 about 75 % | width 530; **anchor (270, 402), guide 402** |
| 2736 | is that guide the glyph's own? `.notdef`, then a drawn `tri_an_b` | no guide there, about 80 % | Held |
| 2737 | GUI: 170 typed into FontLab's left sidebearing box | x 170–470, width 550, anchor (290, 402); guide 422 about 70 % | Held, guide 422 |
| 2738 | the guide copied to a font guide (Copy to font); probe, `True`, left 190, right 80 | x 190–490, width 570, anchor (310, 402), glyph guide 442; **font guide stays 422** about 85 % | Held |
| 2739 | the product tool on 0.241, current master: left 120, right 80 | x 120–420, width 500, anchor (240, 402), glyph guide 372, font guide 422 | Held |
| 2740 | Add Layer made `Bold`; square, anchor (250, 402) and a guide at 202 on it; FontLab on `Regular`; tool with `master` `Bold`: left 160, right 80 | x 160–460, width 540, anchor (310, 402), font guide 422; `Bold`'s guide 262 or 202, even odds | Held, **`Bold`'s guide 262**; `current_master_unchanged` true |
| 2741 | the tool with FontLab on `Regular` of the two-master font, no `master`: left 140, right 80 | one master-check refusal, then x 140–440, width 520, anchor (260, 402), guide 392; `Bold` unchanged (310, 402), guide 262, width 540; font guide 422 | no refusal (the tools had last named `Regular`); the rest held |

`finish_changes`: 9 changes, record `incomplete` (the listener was restarted inside the package); after 2741, 1 change, `complete`. One run per case, straight squares. **Not run:** dragging a sidebearing line, a locked guide, several anchors, `setSB`'s fourth argument.

### 2742–2746 AN3: the anchor fix through server 0.110 (2026-12-07; listener 0.241 / server 0.110, FontLab 8.9.5 in Demo mode, supervised mode, through Claude Code; a one-master font from `create_font` ("Unnamed1"); no File > Save stage, nothing saved)

The GUI steps were the agent's, by desktop control, on the user's request. Every anchor and guide position is its own readout in desktop-control screenshots of the live screen. The two guide lines were told apart by their selection colour and by which one moved. Before 2745 only the font guide's staying was said in chat (as the control); no numbers were predicted in chat for 2745 or 2746, so the result rests on the comparison with FontLab's own box. 2742–2744 are set-up.

| Test | Call or step | Predicted | Actual |
|---|---|---|---|
| 2742 | `create_font`; Encoding read in a screenshot | — | None |
| 2743 | `an3_a`: `draw_polygon`, a square x 100–400; `set_glyph_width` 500 | — | verified |
| 2744 | GUI: Add Anchor twice, a vertical guide dragged from the ruler, Copy to font | — | `a1` (199, 405), `a2` (298, 445), guide 351 |
| 2745 | the tool: left 130, right 80 | the font guide stays; nothing else | `verified`: x 130–430, width 510; `a1` (229, 405), `a2` (328, 445); glyph guide 381; font guide 351 |
| 2746 | GUI: 150 typed into FontLab's left sidebearing box | — | x 150–450, width 530; `a1` (249, 405), `a2` (348, 445); glyph guide 401; font guide 351 |

`finish_changes`: 5 changes, record `complete`; it also listed 4 changes of an earlier session (AN2's font). One run, a straight square, two anchors. **Not run:** dragging a sidebearing line, a locked guide, `setSB`'s fourth argument.

### 2747–2771 MM4: curves and components on two masters; `set_glyph_sidebearings` after a node move (2026-12-07; listener 0.241 / server 0.110, FontLab 8.9.5 in Demo mode, autonomous mode, through Claude Code; fonts from `create_font`; no File > Save stage, nothing saved)

**Predictions:** only 2757's was shown in chat. 2769–2770's were written to a scratch file before the calls, not shown in chat. The agent's other expectations were recorded as hidden notes the user did not see, so they do not count. Readings are the tools' unless a row says FontLab's bar (a desktop-control screenshot).

| Test | Call or step | Predicted | Actual |
|---|---|---|---|
| 2747 | `create_font` ("Unnamed2"); Encoding read in a screenshot | — | None |
| 2748 | `mm4_a`, `mm4_b`: a square x 100–400 with a curved right edge (handles at x 500), width 500; `mm4_s`: a square x 100–300, width 500; `mm4_c`: width 500, `add_component` `mm4_s` at (0, 0) | — | verified |
| 2749–2750 | GUI (the agent): Add Layer `Bold`, All glyphs, Add font master, **filled with the content of this font** | — | both masters hold the same outlines; `Bold` current |
| 2751–2752 | outline reads of `mm4_a` and `mm4_c`, current `Bold` and `master` `Regular` | not shown | all `verified`; each master's component names that master's source layer, `source_in_step` true |
| 2753 | `move_nodes` `mm4_a`, current `Bold`: both handles 500 → 540 | not shown | `verified`, 100 / −5 / 500; FontLab's own margins lag; no master-check refusal (the reads had named `Bold`) |
| 2754 | the same, `master` `Regular`: 500 → 460 | not shown | `verified`, 100 / 55 / 500; `current_master_unchanged` true |
| 2755–2756 | `add_contours` `mm4_a`, a cubic hole inside: `Bold`, then `master` `Regular` | not shown | `verified`, 2 contours, margins unchanged on each |
| 2757 | `set_glyph_sidebearings` `mm4_a`, `master` `Regular`: 60 / 40 | `verified`, width 445, `Bold` unchanged | Held |
| 2758 | the same on current `Bold`: 70 / 30 | not shown | **failed on `rsb_ok`: left 70, right 0, width 475** (70 + the ink width from before the move, 375, + 30); the glyph was changed |
| 2759 | the same call repeated | not shown | `verified`, width 505 |
| 2760 | `set_glyph_sidebearings` `mm4_c` (a component), `master` `Regular` | not shown | refused, nothing changed (first live run of this refusal) |
| 2761–2762 | `add_contours` `mm4_c`, a square x 350–450: `master` `Regular`, then current `Bold` | not shown | `verified` as a new plain shape after the component; 100 / 50 / 500; `mm4_s` unchanged |
| 2763 | `move_nodes` on the component's contour, `master` `Regular` | not shown | refused, naming `mm4_s` |
| 2764 | `set_glyph_sidebearings` `mm4_s` (the source), `master` `Bold` (current): 150 / 150 | not shown | `verified` |
| 2765–2766 | outline reads of `mm4_c` and the untouched `mm4_b`, both masters | not shown | `mm4_c` `Bold`'s component followed to x 150–350, `Regular`'s stayed at 100–300; `mm4_b` unchanged |
| 2767 | control, a **one-master** font ("Unnamed3"), a straight square `mm4_o` 100–300, width 500: `move_nodes` to 100–400, then 50 / 50 | not shown | **failed on `rsb_ok`: 50 / −50 / 300** (50 + the old 200 + 50) |
| 2768 | the same call repeated | not shown | `verified`, width 400 |
| 2769 | `mm4_p`, the same set-up, the right side moved, 50 / 50 | fails on `rsb_ok` only: 50 / −50 / 300 | Held |
| 2770 | `mm4_q`, the **left** side moved to x 0, 50 / 50 | fails on `lsb_ok` only: −50 / 50 / 300 | Held |
| 2771 | FontLab's bar | — | `mm4_p` 50 / 300 / −50, `mm4_q` −50 / 300 / 50, `mm4_c` `Bold` 150 / 500 / 50 |

`finish_changes`: 40 changes, record `complete`. One run each. **What the failures show:** after an API node move FontLab's margins lag, and `setSB` works from them; the re-read afterwards was current, so `lsb_ok` or `rsb_ok` failed, while `advance_ok` passed because the expected width is computed from the same stale ink width. FontLab's OUTPUT panel wrote `NOT DONE` for these calls although the glyph was changed. Not run: after `add_contours` alone; anchors in these cases; a lagging box whose re-read also lags; three masters; the tools that refuse on two masters.

### 2772–2783 MM5: sidebearings from the nodes after a node move (2026-12-07; listener 0.242, the session's server 0.110, FontLab 8.9.5 in Demo mode, autonomous mode, through Claude Code; a one-master font from `create_font` ("Unnamed4"), then MM4's "Unnamed2"; no File > Save stage, nothing saved)

Predictions were written to scratch files before the calls; they were not shown in chat. FontLab's numbers are from its bottom bar and readouts in desktop-control screenshots.

| Test | Call or step | Predicted | Actual |
|---|---|---|---|
| 2772 | `create_font`; Encoding | — | None |
| 2773 | `mm5_r`: a square x 100–300, width 500, right side moved to 400, then 50 / 50 | `verified`, width 400 | Held |
| 2774 | `mm5_l`: the same, left side moved to 0 | `verified`, width 400 | Held |
| 2775 | `mm5_c`: a curved right edge, handles moved so the curve reaches 497.5, then 50 / 50 | `verified`, 50 / 50.5, width 498, `sidebearings_rounded` | Held |
| 2776 | `mm5_k`: a component plus a plain square, the square's right side moved, 50 / 50 (the `setSB` route) | fails on `rsb_ok` with the new sentence, 50 / 0, width 450 | Held |
| 2777 | the same call repeated | `verified`, width 500 | Held |
| 2778 | FontLab's bar for the four | — | 50 / 400 / 50, 50 / 400 / 50, 50 / 498 / 50 (50.5 shown rounded down), 50 / 500 / 50 |
| 2779 | GUI (the agent): `mm5_n` open, two anchors, a vertical guide, Copy to font | — | `a1` (199, 405), `a2` (298, 445), guides 351 |
| 2780–2781 | `mm5_n`, open and current: right side 300 → 400, then 130 / 80 | x 130–430, width 510; `a1` (229, 405), `a2` (328, 445); glyph guide 381; font guide 351 | Held, `verified`; each guide's value read in its own readout box, one selected at a time |
| 2782 | two masters, `mm4_a` on current `Bold`: curve handles 510 → 550, then 60 / 40 | `verified`, width 535; `Regular` unchanged 60 / 40 / 445 | Held |
| 2783 | FontLab's bar, `mm4_a` | — | 60 / 535 / 40 |

`finish_changes`: 32 changes, record `incomplete` (the listener was restarted inside the package). One run per case. **Not run:** a left-side move on the `setSB` route, quadratic outlines, a Power Brush shape, a locked guide.

### 2784–2804 V112: server 0.112 and listener 0.243's sentence live (2026-12-07; listener 0.243 / server 0.112, FontLab 8.9.5 in Demo mode, supervised mode, through Claude Code; a one-master font from `create_font` ("Unnamed5"), five older test fonts open beside it; no File > Save stage, nothing saved)

Each prediction was written in chat before its call. The Encoding box (None) was read from a capture by `scripts/capture-fontlab.ps1`; every other value comes from the tools. One run per case.

| Test | Call or step | Predicted | Actual |
|---|---|---|---|
| 2784 | `fontlab_status` | server 0.112, listener 0.243 | Held |
| 2785 | `create_font`; Encoding | "Unnamed5", 6 fonts open, in front | Held; Encoding None |
| 2786–2787 | `v112_a`: `create_glyph`, a rectangle 0–400 × 0–300 | layer created; `verified`, left 0, ink 400 | Held; width 0 |
| 2788 | `set_glyph_sidebearings` 50 / 60 | `verified`, 50 / 60 / 510 | Held |
| 2789 | `get_glyph_outline` | `verified`, x 50–450 | Held |
| 2790 | `move_nodes`: right side 450 → 500 | computed 50 / 10, ink 450, width 510; FontLab lags | Held; `fontlab_sidebearings` 50 / 60 |
| 2791 | `set_glyph_sidebearings` 50 / 60 (node route) | `verified`, width 560, `right_before` 10 | Held |
| 2792 | `get_glyph_sidebearings` (FontLab's own values) | 50 / 60 / 560, ink 450 | **Not held:** 50 / 110 / 560, ink 400 |
| 2793 | `get_glyph_outline` | `unverified` with `outline_lag_note`; computed 50 / 60 / 450; FontLab 50 / 110 / 400 | Held |
| 2794–2797 | `v112_s` (a square 0–100) and `v112_k` (a square 100–300 × 0–200) | created, `verified` | Held |
| 2798 | `add_component` `v112_k` ← `v112_s` at (100, 300) | placed, "temporary layer", `existing_kept` | Held |
| 2799 | `get_glyph_outline` `v112_k` | `verified`, square contour 0, `source_in_step` true | Held |
| 2800 | `move_nodes`: the square's right side 300 → 400 | computed left 100, ink 300; FontLab lags | Held |
| 2801 | `set_glyph_sidebearings` 50 / 50 (the `setSB` route) | fails on `rsb_ok` with 0.243's sentence; left 50, right not 50; glyph changed | Held: 50 / −50 / 300, the sentence word for word |
| 2802 | the same call repeated | `verified`, 50 / 50 / 400 | Held |
| 2803 | `get_glyph_sidebearings` `v112_a`, minutes after 2792 | still 50 / 110 / 400 | Held |
| 2804 | `finish_changes` | 14 changes, record `complete` | Held |

Reading: server 0.112's description and the node route ran through an AI app for the first time (2788, 2791), and 0.243's sentence was seen live (2801). After the node-route write that shifted nothing (left was already 50), FontLab's own ink box still held the outline before the move, minutes later (2792, 2803). `get_glyph_outline` named the lag; `get_glyph_sidebearings` returned the stale values with no note. In MM5 2773 the write did shift the outline and FontLab's bar was current afterwards; whether the zero shift is the cause is not tested. **Not run:** FontLab's bar for `v112_a` (the GUI was not operated), a repeat.

### 2805–2814 P7: starting the listener together with FontLab (research; 2026-12-07; listener 0.243 / server 0.112, FontLab 8.9.5 in Demo mode, supervised mode, through Claude Code; no font open; no File > Save stage, nothing saved)

Each prediction was written in chat before its run; 2805b–e had nothing to check and 2812's first try and 2810 failed in the agent's own probe code before testing anything. The research hooks were appended to FontLab's `startupScript.py` after a backup (`startupScript.py.glyphbridge-backup`), logged to `%TEMP%\glyphbridge_startup_probe.log`, and the backup was restored before the build. The person quit and started FontLab between runs; OUTPUT readings come from captures by `scripts/capture-fontlab.ps1`. One run per case. Sources read beforehand: FontLab's Python documentation (code.fontlab.com: `initScript.py`, `site-packages`, a native MCP server in FontLab 9), Adam Twardoch's FontLab 7 scripts (`startupScript.py` in the user data folder), and the strings `startupScript.py` and `initScript.py` in `FontLab 8.exe`.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2805 | a log-only `startupScript.py` in `Documents\FontLab\FontLab 8\`; FontLab restarted | it runs at FontLab's start | **Wrong:** no log. FontLab's own `startupScript.py` was then found in `%LOCALAPPDATA%\FontLab\FontLab 8\` (234 bytes, made at installation: its default imports) |
| 2806 | the log-only probe appended to that file; FontLab restarted | it runs at start, `__main__`, Python 3.11.3; `fontlab`, `fontgate`, `PythonQt` import; `QApplication` present; a 5 s timer fires | Held (21:41:00, the second FontLab started); `__file__` was `'stdIn'` (no prediction) |
| 2807 | the hook runs the deployed listener 3 s later | the listener binds; `/version` 0.243; its start lines in OUTPUT; `fontlab_status` without a note | Held except OUTPUT: **wrong**, the panel stayed empty, also after a further request |
| 2808 | the hook logs `sys.stdout` and prints two test lines | the listener binds; no test line in OUTPUT; the stream unchanged for 180 s; the Scripting panel's stream another object | Held for the first three: a `PythonQtStdOutRedirect`, the same object throughout. **Wrong** for the last: the panel's line printed the same ids. The person's Run printed the second run's lines: **each Run runs `startupScript.py` again**, and that second hook tried a second listener (`bound=False`, "Could not bind … already listening") |
| 2809 | numbered prints every 5 s; the Scripting panel open from FontLab's start (the person had left it open); two Runs | listener binds; no tick before the first Run in OUTPUT; the first Run gives hook run 2 and later ticks show; the second Run gives no run 3 | Held, except **wrong** for the last: the second Run gave hook run 3. Ticks 1–18 never appeared, 19 on did. Each Run greys the previous output |
| 2810 | names only: PythonQt's names, Qt widgets | the listener binds; no console or redirect name; an OUTPUT text widget in a panel named Output | PythonQt: `BoolResult, Config, Debug, Qt, QtCore, QtGui, QtNetwork, QtOpenGL, QtSvg, QtUiTools, QtXml, private`; no such name in `QtCore` or `QtGui`. The widget names failed (`TypeError`): the probe called PythonQt's properties as methods |
| 2810b | the same, reading properties as attributes | as 2810 | Held: `QTextBrowser` `textOutput` inside `OutputPanel` ("Output"); the Scripting panel `PythonPanel` with a hidden `PythonConsolePane` |
| 2811 | gated: one `append` to `textOutput` at 6 s; then one Run | one box; the line shows; no crash; FontLab keeps it after the Run | Held (text length 0 → 59, plain style); FontLab's own output then joined the end of that line (no line ending) |
| 2812 | two plain-text lines through a `QTextCursor` at the end, each with a line ending, one holding `<b>`, `&` and `&amp;`; then one Run | both verbatim on separate lines; FontLab's output on a new line; no crash | First try failed in the probe (`document` called as a method). Then held: verbatim, two lines, FontLab's output below them |
| 2813 | in the Scripting panel: `QStandardPaths` | it exists; `AppLocalDataLocation` gives `…\AppData\Local\FontLab\FontLab 8` | `QStandardPaths` exists; **wrong** for the path: `…/AppData/Local/Fontlab/fontlab8`, which does not exist (as `AppDataLocation` and `AppConfigLocation`); `GenericDataLocation` is `C:/Users/…/AppData/Local` |
| 2814 | gated: the box found once, a numbered line every 10 s through it; the person closes the OUTPUT panel with its X and reopens it (Window > Panels > Output did not toggle it) | every write `ok`, `visible=False` while closed, the lines there after reopening; no crash | Held: 18 writes `ok` (14, 17, 18 `visible=False`), every line there; FontLab stayed up |

Reading: FontLab 8.9.5 on Windows runs `%LOCALAPPDATA%\FontLab\FontLab 8\startupScript.py` at its start and before every Run in the Scripting panel; a hook there can start the listener. Until the first Run nothing printed reaches the OUTPUT panel, but plain text written through a cursor into its `textOutput` box shows at once, survives a Run and a closed panel. The folder matches Qt's `GenericDataLocation` + `FontLab/FontLab 8`, not Qt's app folders (read live once more by listener 0.244 after the build). Not seen: macOS, FontLab started by opening a font, an undocked OUTPUT panel. The build: listener 0.244 / server 0.113 ([CHANGELOG.md](CHANGELOG.md)).

### 2815–2820 V244: the listener starts automatically every time FontLab starts, live (2026-12-08; listener 0.244, server 0.113 through `--check` only (this Claude Code session kept server 0.112), FontLab 8.9.5 in Demo mode, supervised mode; no font open; no File > Save stage, nothing saved)

Each prediction was written in chat before its step. The person used FontLab's Scripts menu and quit and started FontLab; the agent called `/restart`, `/shutdown`, `/health` and `--check`, read the files' md5 and the Scripts-menu file's own reader, and read OUTPUT from captures by `scripts/capture-fontlab.ps1` and the person's screenshots. One run per case. Before 2815 the person had checked it by themselves: `startupScript.py` and its backup were last written at 23:30:19 on 2026-12-07, after the build (read from the timestamps, not seen).

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2815 | the state: FontLab open, no font | FontLab running; nothing on 8765; `startupScript.py` FontLab's 3 lines | Held (md5 `9a295a26…`) |
| 2816 | check 1: the Scripts-menu entry, once | it shows (perhaps shortened); a box "ON: …"; the file = FontLab's lines + the block, the backup FontLab's original; the same text in OUTPUT (least certain); no listener yet | Held. The full name shows in FontLab's title case: "Glyphbridge - Start Listener Automatically Every Time Fontlab Starts (toggle On-off)". The file 61 lines, read `on`, block current; the backup `9a295a26…` |
| 2817 | check 2: FontLab quit and started; no Run | the listener about 3 s later; `/health` `fontlab_start`, `output_route` `panel`; four start lines in plain text; `--check` with `on` and `fontlab_start` | Held: FontLab 00:56:51, the listener 00:56:54; the mode line came before "Try:" (where the code puts it; listed last in the prediction) |
| 2818 | check 3: `/restart` | `restarting` true; the mode kept; "Restarting…", "Listener stopped." and the start lines in plain text | Held; "Connected at" and a reads line also reached the panel |
| 2819 | check 4: `/shutdown`, then Scripts > Glyphbridge_fontlab_mcp_listener | nothing answers; then `scripting_panel`, `print`; the start lines in FontLab's bold style; no "Could not bind" (the block runs once) | Held; the earlier plain lines turned grey |
| 2820 | check 6: the Scripts-menu entry again | a box "OFF: …"; the file FontLab's original again, the backup the "on" version; the text in bold in OUTPUT; the listener keeps running, the setting `off` | Held (`9a295a26…`, backup `0dbdf1e8…`) |

Reading: on Windows with FontLab 8.9.5, turning on and off from the Scripts menu, the start together with FontLab, the OUTPUT lines before any Run, `/restart` and a start by hand behave as built. Plain lines in OUTPUT mean a listener started together with FontLab, bold ones a start by hand, until the next Run greys them. Not run: check 5, the tool `set_listener_starts_with_fontlab` (it needs a new session after a full restart of Claude Desktop); macOS; whether a Scripts-menu run also runs the startup block ([WATCH-POINTS.md](WATCH-POINTS.md)).

### 2821–2826 V113: the tool `set_listener_starts_with_fontlab`, live (check 5; 2026-12-08; listener 0.244, server 0.113 through Claude Code, FontLab 8.9.5 in Demo mode, supervised mode; no font open; no File > Save stage, nothing saved)

Each prediction was written in chat before its call, except 2823's: only "no question" had been said beforehand (the session's test plan). The saved transcript holds no reply text between 2822's call and 2823's; 2823 followed 2822 on the same "go". The listener had been started by hand and kept running. The agent called the tool, read the md5, sizes and write times of `startupScript.py` and its backup, and took captures with `scripts/capture-fontlab.ps1` after 2821, 2823, 2825 and 2826, restoring a minimized FontLab twice (2821, 2826). The clicks were the ones asked for in chat; the replies agree. One run per case.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2821 | off while off | `off`, before `off`, `changed` false; no question, back at once; both files unchanged | Held (`9a295a26…`, backup `0dbdf1e8…`, write times unchanged) |
| 2822 | on, Yes | a Yes/No, No the default, counting down from 45 s; then `on`, before `off`, `changed` true, a backup; the file `0dbdf1e8…` (3133 bytes), the backup `9a295a26…` (234 bytes); the listener keeps running | Held. Not predicted: an OUTPUT line "turned ON (…); this takes effect at the next FontLab start" |
| 2823 | on while on | no question (nothing else stated beforehand) | No question; `on`, before `on`, `changed` false; files unchanged |
| 2824 | off, No | a question; then an error: not approved, nothing changed; files unchanged | Held |
| 2825 | off, no answer | a question counting down, closed by itself after about 45 s; an error: not turned off, not answered in time; files unchanged | Held (`not_answered_in_time`); no new OUTPUT line for the No or the timeout |
| 2826 | off, Yes | `off`, before `on`, `changed` true, a backup; the file `9a295a26…` (234 bytes), the backup `0dbdf1e8…` (3133 bytes); an OUTPUT line saying turned OFF | Held; `fontlab_status` then `off`, `scripting_panel`, `print` |

The person's screenshots of the four questions (one to turn on, three to turn off; which of the three belongs to which test is not known): the title "Glyphbridge: Start the listener with FontLab"; the sender shown as `local-agent-mode`; what will happen, the startup script's path and that a backup is kept; "If you don't answer, nothing will be changed."; **No** highlighted, with a countdown (39 on the turn-on question; 41, 42, 43 on the others). One capture after 2825 showed the Scripting panel as a black rectangle; the next showed it normally (cause not looked into).

Reading: on Windows with FontLab 8.9.5 the tool's Yes, No, no-answer and already-set cases behave as built, and its "on" file is byte for byte the one the Scripts menu made (2816). Not run: a FontLab start after the tool turned it on; the refusal of a startup script that cannot be trusted, and a question that cannot be shown (stub-tested only); other AI apps; macOS.

### 2827–2833 INS: installer v1.0 and v1.0.1 on this PC (2026-12-08; listener 0.244 / server 0.113 unchanged, not called; Windows 11, Python 3.15.2; FontLab not touched; no File > Save stage)

Each prediction was written in chat before its run. Claude Desktop, ChatGPT Desktop and Antigravity were running; Claude Code ran the commands.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2827 | `py install.py --dry-run` on this PC's real configs; write times read before and after | venv "Ready (MCP SDK 2.2.0): unchanged"; both FontLab files unchanged; Claude Desktop (the `Claude-Data` file), ChatGPT/Codex and Antigravity "already set up: unchanged"; Grok "not found"; Cursor "would add … (a new file)" (assuming a `~/.cursor` folder); "Dry run: nothing was changed.", exit 0, write times unchanged | Held except Claude Desktop: "a Glyphbridge entry with other values", the only difference a missing `cwd` (the entry predates the README's `cwd`), noted "it is running now (claude.exe)". `~/.cursor` exists. Fixed in the build: a missing `cwd` with the same paths counts as unchanged (`installer_tests.py` 2r–2t). The running match was checked afterwards: the Store package's `Claude.exe`, reported in lower case; Claude Code's `claude.exe` not matched |
| 2828 | the same dry run after the fix | as 2827, Claude Desktop "unchanged" | Held |
| 2829 | `py install.py --home <scratch folder>` holding copies of the three real configs (Claude's `command` changed to an old path), empty `.grok`, `.cursor` and FontLab Scripts folders; answers piped: replace Yes, Grok Yes, Cursor No | venv unchanged; both FontLab files copied; Claude: both values shown, replaced, a backup, everything else identical, `cwd` added; ChatGPT, Antigravity unchanged; Grok a new `config.toml` with `command` and `args`; Cursor "Left as it was", no file; exit 0; the real configs' write times unchanged | Held, checked by script: Claude's other keys (`coworkUserFilesPath`, `preferences`, the other servers) identical, one backup equal to the file before; Grok's file parses with `args`, `command` only; no `mcp.json`; `update-install.py` untouched; no temporary file left; real configs unchanged | 2830 | Cursor started by the agent (not running before); a real `py install.py`, no answer given (an empty line, which means No) | venv and both FontLab files unchanged; Claude Desktop, ChatGPT/Codex, Antigravity "unchanged"; Grok "not found"; Cursor "Not changed: it is running (Cursor.exe)" with no question; listed under "Not done"; exit 1; no config created or changed, no `~/.cursor/mcp.json` | Held: the three configs' write times unchanged, no `mcp.json`, no backup; the agent then closed Cursor's window | 2831 | R4, after the user pushed `60cdd99`: GitHub's `archive/refs/heads/main.zip` (what Download ZIP gives) into an empty scratch folder, listed and compared by md5 with the commit | one folder `Glyphbridge-FontLab-MCP-main` with six files: README.md, LICENSE, install.py, the server, the listener, the auto-start file; each identical | Held (419,692 bytes; six files, all identical) |
| 2832 | a real `py install.py` from that unzipped folder, no answer given (No); Claude Desktop, ChatGPT and Antigravity running, Cursor not | "Creating the venv", pip, "Ready (MCP SDK 2.2.0)"; both FontLab files unchanged; Claude, ChatGPT/Codex, Antigravity "other values" (their entries point at the main folder), then "Not changed: it is running"; Grok not found; Cursor asked, "Left as it was"; exit 1 with three under "Not done"; no config changed, no `mcp.json`; only a new `venv` in that folder | Held. Not predicted: pip's lines printed before the installer's header (Python buffers its own output in a pipe, pip does not); ChatGPT's entry holds a `tools` table of per-tool approval settings, which a replace would keep (stub-tested with other data only) | 2833 | installer v1.0.1: the scratch copy's `venv` deleted, the new `install.py` copied in, the same real run (no answer) | the header and "Creating the venv ..." before pip's lines; the rest as 2832, exit 1 | Held: the header, step 1, "Creating the venv ..." and "Installing mcp==2.2.0 ..." first, then pip, then "Ready (MCP SDK 2.2.0)."; the rest as 2832 |

Reading: on this PC the installer finds each app's config, leaves set-up apps unchanged, sees which apps run, and changes copies only as answered. and refuses a running app in a real run (2830); GitHub's ZIP holds only the six runtime files (2831), and a first run from it makes the venv and installs `mcp` (2832). Not run: a write to a live app's config (every app set up here reports unchanged, so a real run here writes nothing), a missing Scripts folder, the Administrator refusal, Grok Build itself, macOS.

### 2834–2851 PS: `measure_pair_spacing` live (2026-12-12; listener 0.244, server 0.114 through Claude Code, 0.115 as a script; FontLab 8.9.5 Demo mode; no File > Save stage; nothing saved)

The listener was started from the Scripting panel by the user (a second start reported the port in use and left the first running). The test font "Unnamed" was made by `create_font`; its Encoding read None in a capture, so it was not changed. Glyph prefix `ps1_`: `ps1_ha` a rectangle (50,0)–(250,700), width 300; `ps1_hb` (60,0)–(260,700), width 320; `ps1_T` a bar (0,640)–(600,700) and a stem (270,0)–(330,640), width 600; `ps1_o` a ring, outer circle radius 260 and inner 180 around (300, 260), cubic, control points rounded to whole units, width 600. Each prediction was written in chat before its call, except 2834, 2847 and 2848, which had none; the predicted gaps came from the agent's own sampling of the exact curves, not from the server's code. Arial was opened read-only (`:/Arial: Normal`) for 2847–2850 and changed in nothing; it was left open.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2834 | `fontlab_status` in this Claude Code session, resumed after the person fully restarted Claude Desktop | (no prediction) | server 0.114, listener 0.244 `scripting_panel`, `listener_starts_with_fontlab` on, no font open: a resumed session loaded the changed server ([WATCH-POINTS.md](WATCH-POINTS.md)) |
| 2835 | `create_font` | "Unnamed Regular", 1000 UPM, one master, one font open; Encoding None | Held (Encoding from a capture) |
| 2836 | `create_glyph`, `draw_polygon` / `draw_path`, `set_glyph_width` for the four glyphs | each `verified`; sidebearings 50/50, 60/60, 0/0, 40/40 | Held; the ring `nodes_match` |
| 2837 | `measure_pair_spacing` `ps1_ha : ps1_hb`, reference `ps1_ha : ps1_ha` | gap 110 at every height, limited 110, target 100, suggestion −10, closest 110 (100 at −10), `verified` | Held |
| 2838 | `set_kerning` `ps1_T : ps1_o` −80 | none → −80 `glyph : glyph` | Held; the KERNING panel listed it |
| 2839 | `ps1_T : ps1_o`, reference `ps1_ha : ps1_ha`, profile every 20 | heights 0–520; smallest 230 at y 260; mean 285.97; limited 104.99; suggestion −85; closest 178.9, 176.4 at −85; rows y 0 490, 20 389.5, 260 230, 520 490 | Held, every value |
| 2840 | the same, "what if" −150 | used −150, current −80; smallest 160; mean 215.97; limited 34.99; suggestion −85; closest 148.4 | Held |
| 2841 | the same, no references | self-pairs: T:T 182.6, o:o 169.98, target 176.29, suggestion −9 | Held |
| 2842 | `get_kerning` `ps1_T : ps1_o`; `ps1_ha : .notdef` | −80 (nothing written by 2840); `.notdef` not measurable, no gap | Held |
| 2843 | desktop control (full screen, approved by the person): Layers & Masters **+**, Add Layer `Bold`, All glyphs, Add font master, Skip, not filled | title "Unnamed: Bold"; `Bold` empty; KERNING still −80 | Held (screenshot) |
| 2844 | on `Bold`: `draw_polygon` `ps1_ha` (40,0)–(260,700), `ps1_hb` (50,0)–(270,700); widths 300, 320 | the first write refused once (`master_unconfirmed`), then `verified` | Held. Not predicted: `Bold` already had the widths 300 and 320 (copied from `Regular`), so the width writes changed nothing |
| 2845 | `ps1_ha : ps1_hb` on the current master `Bold` | gap 90, limited 90, target 80, suggestion −10; `master` `Bold`, two masters | Held |
| 2846 | the same with `master` `Regular` | the values of 2837; `current_master` `Bold`, unchanged | Held |
| 2847 | desktop control: File > Open > Installed Fonts, Arial Normal | none stated beforehand | Arial in front, two fonts open |
| 2848 | `get_kerning`, 48 Arial pairs | — (read for the benchmark) | 32 pairs kerned by the designer (14 capital, 18 capital–lowercase), 16 none |
| 2849 | script (server 0.114): the 32 kerned pairs, references `HH HO OO` (capitals) and `Hn Ho` (capital–lowercase), depth 5 to 30 % of the em; tuned on half, judged on the other half | every pair `verified`; suggestions negative; best depth 10–20 %; held-out mean error under about 60 | Held, except: at 10 % and below some suggestions were not negative. Best tuning depth 15 % (tuning error 55.4); held-out error 53.7 there, 62.9 at 10 %, 48.2 at 12.5 %. Off most: L:T, L:Y, L:y, T:y, T:r, T:u (too tight), A:V, V:A (too loose) |
| 2850 | script, server 0.115: Arial T:o, references `Hn Ho`, default depth | depth 307, the new `depth_source`, suggestion −188, `verified` | Held |
| 2851 | script, server 0.115: 2849 again with 8 pairs Arial leaves unkerned (P:a, F:a, r:a, v:a, y:a, y:o, f:o, r:o; lowercase references `nn no oo`), split into both halves; depths 5 to 25 % | at 15 % most unkerned pairs suggested negative, 60–120 units from 0 on average; best tuning depth still 12.5–15 % | Held: 8 of 8 negative at 15 %, 102.1 from 0. Best tuning depth 12.5 % (61.9; 15 %: 63.1); held-out 54.5 there, 65.0 at 15 %. Kerned pairs 54.8 at 12.5 %, 54.5 at 15 %; unkerned pairs 71.9 and 102.1 (10 %: 51.1, 6 of 8 negative) |

**Reading:** the tool's gaps, means, suggestions and distances matched independent predictions exactly on straight and cubic outlines (one run each), on two masters, current and named, and on Arial's quadratic outlines (all `verified`). The suggestion is a rough starting point: on Arial it was about 54 units in 2048 from the designer's kerning on average, and it kerned every pair the designer left unkerned (2851), so 2849's choice of 15 % rested on kerned pairs only; with unkerned pairs counted, 12.5 % did better. The self-pair fallback is loose for a glyph with open sides (2841: −9 against −85 with a reference).

### 2852–2861 R1: learning kerning from the designer's own pairs (2026-12-12; listener 0.244, server 0.114 code run as a script, read-only; FontLab 8.9.5 Demo mode; no File > Save stage; nothing changed)

Research for the user's direction of 2026-12-12 ([DECISIONS.md](DECISIONS.md)): can a pair's kerning be predicted from the decisions a designer already made in the same font? The user allowed reads above the 250-pair limit for this session and asked the agent to open the fonts by desktop control (full screen, the person approved the prompt). A scratch script (not committed) used the server's own read and profile code: the kerning of all 2,704 pairs among A–Z and a–z, and the 52 outlines. Four predictors, each judged on a held-out half (a fixed random 50/50 split): (a) the tool's method at 12.5 % and 15 % depth, references `HH HO OO`, `Hn Ho`, `nH oH`, `nn no oo` by case; (b) depth, a no-kerning band and a target per case fitted on the tuning half; (c1) the weighted kerning of the five tuning pairs whose depth-limited gap profiles are closest; (c2) the same by profile shape, the neighbours' kerned mean gap as the target. "Needs kerning": at least 1 % of the em. Each prediction was written in chat before its run. A control in every run: the script's fast mean against the tool's `_mp_pair` on five pairs, 0.0000 units each time.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2852 | R1 on Arial (2048 UPM), a dry run | 5–10 % of letter pairs kerned; all letters `verified`; c1 or c2 at least 30 % below (a) | 55 kerned (2 %): **wrong**. `verified` held. Held-out mean error (a) 12.5 % 49.8, 15 % 67.1; (b) 6.6; c1 3.0; c2 21.5; 0 everywhere 1.9. Precision (a) 0.02 |
| 2853 | desktop control: Installed Fonts, Georgia Normal | Georgia in front, three fonts | Held |
| 2854 | R1 on Georgia | several thousand entries; 15–30 % of letter pairs kerned | 5,784 entries, **0** letter pairs kerned: wrong |
| 2855 | `get_kerning` `A : T.c2c`, `A : V`, `T : o` (`T.c2c` misread from a small screenshot) | −41, then 0 and 0 | `T.c2c`: no such glyph; 0 and 0 |
| 2856 | `get_kerning_groups`, glyphs `A T V o`, group `T.c2c` | `T`, `V` in right groups | **wrong**: no kerning group at all in Georgia |
| 2857 | a zoom of the KERNING panel showed `T.c2sc`, `V.c2sc`; `get_kerning` `A : T.c2sc`, `A : V.c2sc` | −41, −61, `glyph : glyph` | Held: the reads are right; Georgia's table kerns capitals against small caps only |
| 2858 | desktop control: Candara Normal | Candara in front, four fonts | Held |
| 2859 | R1 on Candara (2048 UPM) | about 19,000 entries; 15–35 % kerned; c best | 15,428 entries; 115 kerned (4 %): **wrong**. (a) 12.5 % 42.4, 15 % 61.0; (b) 4.1; c1 2.1 (kerned 21.1, precision 0.55, recall 0.62); c2 13.3; 0 everywhere 2.1 |
| 2860 | desktop control: Gabriola Regular | Gabriola in front, five fonts | Held |
| 2861 | R1 on Gabriola (4096 UPM) | tens of thousands of entries, class kerning; 10–40 % kerned; c1 best | Held: 66,426 entries; 622 kerned (23 %). (a) 12.5 % 104.6, 15 % 119.5 (precision 0.16, 0.15); (b) 90.1; **c1 9.2** (kerned 26.6, unkerned 4.1, precision 0.79, recall 0.71); c2 26.6; 0 everywhere 16.7 |

Timing: 2,704 pairs read in 0.07–0.15 s, 52 outlines read and profiled in 1.7–1.8 s; the four predictors about 25 s in plain Python. **Reading:** learning from the designer's look-alike pairs (c1) beat the fixed-depth method in every font, most clearly where the designer kerned densely (Gabriola); the fixed method's weakness is false kerning (precision 0.02–0.16), and 12.5 % beat 15 % in every font. One run per font, letters only.

### 2862 V116: server 0.116 as a script (2026-12-12; listener 0.244; Gabriola in front, five fonts open, all unchanged; read-only; no File > Save stage)

Run on Gabriola, not on Arial as proposed, because FontLab was minimized with Gabriola in front. The expected suggestion came first from this session's server 0.114 with the depth given by hand (512): −90, limited mean 348.7 (its reply still had 0.114's wording).

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2862 | script, server 0.116: `measure_pair_spacing` T:o, references `Hn Ho`, default depth | depth 512; `depth_source` "default: 12.5% of the em, chosen on Arial, Candara and Gabriola, a starting value"; suggestion −90, limited mean 348.7, `verified`; the permission sentence and the unkerned-pairs warning, no "54 units" | Held |

### 2863: a resumed session after a full restart of Claude Desktop (2026-12-12; listener 0.244, server 0.116; Gabriola in front, five fonts open, unchanged; read-only)

The person fully restarted Claude Desktop after the 0.116 build; this Claude Code session was resumed. `fontlab_status` read server 0.116, while the `measure_pair_spacing` description loaded in the session was still 0.114's ("defaults to 10 % of the em … not yet tuned").

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2863 | `measure_pair_spacing` Gabriola T:o, references `Hn Ho`, default depth, through this session | if the call runs on 0.116: depth 512, the 0.116 `depth_source`, suggestion −90, `verified`, the permission sentence | Held |

**Reading (one run):** a resumed session gets new tools (2834), keeps the old descriptions of changed tools (2863, as 1178 for a schema), and its calls run the new code.

### 2864–2874 R2: a kerning scan (2026-12-12; listener 0.244, server 0.116 code run as a script, read-only; FontLab 8.9.5 Demo mode; five fonts open, all unchanged; no File > Save stage)

Research for the scan's design ([DECISIONS.md](DECISIONS.md), 2026-12-12; facts: [topics/spacing.md](topics/spacing.md) §7). The person allowed reads above 250 pairs by script for this research. A scratch script (not committed) read each font once through the server's own code (outlines with the profile check, the kerning of every pair with its source) and saved it; a second script ran the tests on that copy only: 10 % of the pairs kerned by at least 1 % of the em hidden (value 0) for list (i), or shifted by 3 % of the em for list (ii), three random samples each, at agreement 0.6, 0.8 and 1.0, with classmates counted separately and once ("dedupe"). Unless a test says otherwise: look-alikes by side, unkerned look-alikes counted as 0. The person brought Candara (2868) and Arial (2870) to the front; a capture-script screenshot confirmed each. Predictions were stated in chat before each call.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2864 | read Gabriola's 52 letters | all `verified`; 2,704 pairs, 0 errors, 622 non-zero; most from classes; under 5 s | Held: all 622 from class : class entries; 2.0 s |
| 2865 | scan, Gabriola | (i) finds ≥ 60 % of the hidden pairs at 0.6 and 0.8; class-sourced found more often than glyph-sourced; ≤ 50 untouched (i) flags at 0.8 with dedupe; (ii) finds ≥ 50 % of the shifted values; dedupe changes flag counts by < 20 %; one scan < 5 s; R1's pair engine > 60 s | (i) 0.59–0.60 at 0.6, **0.43–0.46 at 0.8: wrong**; class against glyph not testable (all class); 2 untouched (i) flags, held; (ii) 0.67–0.74 at 0.6, 0.58 and 0.48 at 0.8: held but for 0.8 with dedupe; dedupe (i) 17 to 9, 9 to 2: **wrong**; 0.01 s, held; pair engine about 17 s: **wrong**. Strongest (ii) flags: `P:A −250`, `F:A −230`, `Y:t −140`, `T:U −100`, each suggesting 0 from lowercase look-alikes |
| 2866 | 2865 with a penalty for heights where only one side has ink | `P:A`, `F:A`, `Y:t`, `T:U` leave (ii); ≤ 6 untouched (ii) flags at 0.8 with dedupe; (i) at 0.8 above 0.46 | three left, `T:U` stayed: partly held; 6: held; 0.32–0.36: **wrong** |
| 2867 | 2865 with R1's whole-pair profiles (20 nearest pairs) | (i) at 0.8 above 0.46; ≤ 11 untouched (ii) flags; neighbours < 30 s | 0.43–0.44: **wrong**; 10: held; 16.7 s: held. `T:A −270` flagged from `a:Y`, `n:Y` |
| 2868 | read Candara's 52 letters | all `verified`; 115 non-zero; glyph and class sources; under 5 s | 115, all `verified`, 1.8 s; **wrong**: all from glyph : glyph entries |
| 2869 | scan, Candara, without and with the ink penalty | (i) ≤ 0.5 at 0.6; ≤ 10 untouched flags per list at 0.8 with dedupe; class above glyph | 0.70 and 0.65: **wrong**; 0 and 2: held; not testable. (ii): `f:A −41`, `F:A −41`, `L:y −49`, suggesting 0 |
| 2870 | read Arial's 52 letters | all `verified`; 55 non-zero; glyph and class sources; under 5 s | Held: 47 glyph : glyph, 8 glyph : class; 1.9 s |
| 2871 | scan, Arial letters | ≤ 10 untouched flags per list at 0.8 with dedupe; (i) ≤ 0.6 at 0.6 | (i) 1, **(ii) 13: wrong**; 0.02: held. (ii): `Y:p`, `P:A`, `T:w`, `Y:v` suggesting 0 |
| 2872 | read Arial's letters and the Latin-1 accented letters | about 114 glyphs, all `verified`; about 13,000 pairs; under 15 s | **wrong**: 8 left out `unverified` (`Igrave`, `Iacute`, `Icircumflex`, `Idieresis` and lowercase: the nodes' box does not match the modern left sidebearing and ink width); 106 measured, 11,236 pairs, 4.0 s. No accented pair kerned |
| 2873 | scan, Arial with Latin-1 | `Aacute:V` flagged in (i); one scan < 1 s | **wrong**: not flagged; `A:V −152`, `A:T`, `A:Y`, `T:A`, `V:A`, `P:A` flagged in (ii) suggesting 0, outvoted by unkerned accented copies; 0.03 s: held |
| 2874 | 2865–2873's data, only kerned look-alikes as evidence: (i) an unkerned pair against kerned look-alikes within 1 % of the em in side distance; (ii) a kerned pair against its 5 nearest kerned look-alikes | `A:V`, `T:A`, `P:A`, `Y:p` leave (ii) in Arial, `T:A`, `P:A` in Gabriola; `Aacute:V`, `Aacute:T`, `L:Yacute` flagged in (i); Arial (i) at 0.8 above 0.30 | Held; held (each −152); 0.23: **wrong**. (i) at 0.8: Gabriola 0.55, Candara 0.47; untouched (i) flags 22, 0, 22, 183 (Gabriola, Candara, Arial, Arial Latin-1), (ii) 0–1; (ii) found 10–58 % of the shifted values |

Timing: reading 1.8–4.0 s per font; a scan of 2,704 pairs 0.01 s, of 11,236 pairs 0.03–0.06 s. **Reading:** counting unkerned look-alikes as 0 produced false "remove the designer's kerning" flags in every font, strongest first; counting only kerned look-alikes removed them, at the cost of list (ii)'s power. One run per font; letters, and Arial's Latin-1.

### 2875 R2w: the same engine on Gabriola's whole base set, a parallel session (2026-12-12, about 19:38–19:42; listener 0.244, server 0.116 code as a script, read-only; Gabriola in front, five fonts open, unchanged; no File > Save stage)

Run by a second Claude Code session in this repository, unknown to this one until its reads showed in FontLab's OUTPUT panel; recorded here from its handoff and its saved output (not committed). Its predictions were stated in its own chat before the run, per its handoff; this session did not see them. Method: the 854 glyphs without "." or "_" in the name; side look-alikes as in R2, unkerned counted as 0; prediction from a random half (seed 20261212); "needs kerning" from 1 % of the em; high confidence: spread ≤ 41 and nearest distance ≤ the median (7.6).

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2875 | read and profile 854 glyphs, read 488,601 pairs, predict the hidden half, list findings | 5–20 glyphs without ink; 3–10 % kerned; letters precision ≥ 0.70, recall ≥ 0.60; all glyphs precision 0.5–0.7; high confidence at least 0.1 higher; reading < 60 s, profiling < 60 s, the rest < 3 min; findings < 1 % | 3 without ink: **wrong**, and 152 left out `unverified` (not predicted); 5.9 % held; letters 0.98 / 0.28: **recall wrong**; 0.64 held (recall 0.72); 0.84 held; 7.4 s held, profiling 76 s **wrong**, the rest under 20 s held; 3,294 (0.67 %) held: 1,204 likely missing, 2,090 inconsistent. The ten strongest: Cyrillic pairs kerned −350 to −420 (`uni0420:uni0414` and others), each suggesting 0 |

### 2876–2879 R3: the evidence rule and the number of look-alikes (2026-12-12; offline, R2's saved data; nothing read from FontLab)

On the copies saved in R2 (2864, 2868, 2870, 2872). Changes from 2874: kerned means a value other than 0; list (i) needs at least N kerned look-alikes with nearly the same sides, N = 1, 2, 3. Unchanged: side look-alikes, only kerned look-alikes as evidence, agreement 0.8, classmates counted once, list (ii) with three look-alikes. Predictions were stated in chat before the run.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2876 | Gabriola's letters | `r:c`, `v:o` leave (i); untouched (i) at N 1 from 22 to ≤ 8; hidden found ≥ 0.5 at N 1, ≤ 0.3 at N 3 | Held; 2: held; **0.33: wrong**; 0.03: held. (ii) 3 untouched flags |
| 2877 | Candara's letters | ≤ 2 untouched (i) flags at every N | Held: 0. Hidden found 0.40, 0.25, 0.17 |
| 2878 | Arial's letters | (i) 19–25 at N 1, ≤ 12 at N 2, ≤ 5 at N 3; `T:d` flagged at N 1 | Held: 22, 10, 0; `T:d` flagged (two look-alikes) |
| 2879 | Arial with Latin-1 | `Aacute:V`, `Aacute:T`, `L:Yacute` flagged at N 1, 2 and 3 | **Wrong**: at N 1 only, each on one look-alike. (i) 183, 21, 0 |
| all | list (ii) | ≤ 2 untouched flags per font | Gabriola 3: **wrong**; the others 0 |

**The person's judgment (after 2879):** all 22 of Arial's list (i) flags at N = 1 are real misses, the round group (`c d q` and `C G Q` after T, V, Y, W) and the stem group (`m n r` after T, V, Y, W); given after the agent's typographic reading of the two groups, so not blind. Gabriola's five flags were not judged: the person cannot judge kerning from numbers, only by eye, and showed a picture of the `T:R` clash instead.

### 2880–2884 R4: collisions and pictures (2026-12-12; listener 0.244, server 0.116 code as scratch scripts, read-only; FontLab 8.9.5 Demo mode; five fonts open, unchanged; no File > Save stage)

2880–2882 on R2's saved data: a pair collides when, at some height where both glyphs have ink, the left glyph's rightmost ink passes the right glyph's leftmost at the current kerning. 2883–2884: a scratch rasteriser (standard library only) drew lines of glyphs from the outline reads, advance widths and the kerning of each neighbouring pair. A first try of 2883 stopped in the script on `space`, whose outline read carries no advance width (fixed: its width from the width read); nothing had been drawn. Predictions were stated in chat before each run.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2880 | collisions, Gabriola's letters | `T:R` collides; under 1 s | Held: 198 clash, 76 within 1 % of the em, mostly the swash `Q` against descenders; **1.24 s: wrong** |
| 2881 | collisions, Candara | none; under 1 s | Held: none, 0.69 s |
| 2882 | collisions, Arial | none; under 1 s | **Wrong**: 8 (`f:Y −64`, `f:V`, `f:W`, `f:T`, `f:f`, `r:w`, `r:f`, `A:A −6` at the baseline); 0.79 s held |
| 2883 | draw `TdTo TqTo`, `YnYu VdVo`, `fY AA rw`, meant for Arial | under 1 s; looks like Arial; `f:Y` and `A:A` touch | The font in front was Gabriola (the person had brought it forward; FontLab minimized): drawn in Gabriola, 0.06 s, held; the rest not applicable |
| 2884 | draw `xpRTRN`, `ARTRN`, `QjQfgJ` in Gabriola | matches the person's screenshot by eye; `T` touches the next `R`; `Q`'s tail under `j` and `f` | Held, by the agent's eye on the PNG; 0.09 s, all `verified` |

### 2885 V117: server 0.117's `render_glyph_line` as a script (2026-12-12; listener 0.244; Gabriola in front, five fonts open, unchanged; read-only; no File > Save stage)

The tool function called in a script, its reply converted by the real MCP SDK, before any AI app had loaded server 0.117. Predictions were stated in chat before the run.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2885 | `render_glyph_line(text="xpRTRN|ARTRN|QjQfgJ", height=220)` | a 474 × 660 PNG byte-identical to R4's picture of 2884; all glyphs `verified`, none in `not_drawn`; `x:p` +80, `R:T` −150, `A:R` −30, `f:g` −20 | Held: the same md5 as 2884; a text block and an `image/png` block; 11 glyphs `verified` |

**Planned next, after a full restart of Claude Desktop (FontLab and the listener left running, Gabriola in front), predictions stated in chat before:** 2886, Claude Desktop's chat asked for `ARTRN` in Gabriola: the picture appears, at least inside the tool call's result, and the agent can describe the `T:R` clash; 2887, the same in a new Claude Code session: the agent receives the picture; whether the person sees it in the Code tab is less certain.

### 2887 V117b: `render_glyph_line` in a new Claude Code session (2026-12-14; listener 0.244, server 0.117 loaded at the session's start; FontLab 8.9.5 Demo mode, freshly started; autonomous mode; read-only; no File > Save stage)

Run before 2886, which needs a restart of Claude Desktop that would end this session. The listener had started with FontLab (`fontlab_status`, 19:28:57). The agent opened Gabriola by desktop control through File > Open > Installed Fonts (typing `C:\Windows\Fonts\Gabriola.ttf` in File > Open Fonts did nothing: the dialog stayed open after Open); it was the only font. Predictions were stated in chat before each call.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2887 | `render_glyph_line(text="ARTRN")`, default height | a text part and an `image/png` part the agent receives; all glyphs `verified`, `not_drawn` empty; `A:R` −30, `R:T` −150 (`T:R`, `R:N` not predicted); the `T` touches the next `R`; one line 140 px high, narrower than 474 px; whether the person sees it in the Code tab uncertain | Held: both parts received, 268 × 140 px; A, R, T, N `verified`; `A:R` −30 and `R:T` −150 (class : class), `T:R` and `R:N` 0 (none); the touch not decidable at that size. The person sees the picture in the Code tab's tool result |
| 2887b | `render_glyph_line(text="TR", height=400)` | the right end of `T`'s bar meets or overlaps the top left of `R`, no white gap | Held, by the agent's eye on the PNG: 333 × 400 px, the bar runs into `R`; `T:R` 0 (none). The person sees it too |

### 2886 V117c: `render_glyph_line` in Claude Desktop's chat (2026-12-14; listener 0.244, server 0.117; FontLab and the listener left running since 19:28:57, Claude Desktop restarted by the person; supervised mode; read-only; no File > Save stage)

Run after 2887. Gabriola, opened through File > Open > Installed Fonts, was the only font; `fontlab_status` gives its path as `:/Gabriola`, not a file on disk. The person asked a new chat (Sonnet 5.5): "Use FontLab and Draw ARTRN in Gabriola with render_glyph_line." Read from the person's screenshots; the predictions were stated in chat before the run.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2886 | the chat's agent calls `render_glyph_line` for `ARTRN` | the picture appears, at least inside the tool call's result; the agent can describe the `T:R` clash; `A:R` −30, `R:T` −150 | Picture held: it shows inside the expanded tool result, below the text part. The agent chose a line height of 300 (573 × 300 px), copied the picture from its sandbox (`/tmp/claude-tool-results/…` to `/home/claude/ARTRN Gabriola.png`) and shared that copy, shown in the side panel. Kerning held: `A:R` −30 and `R:T` −150 (class : class), `T:R` and `R:N` 0; A, R, T, N `verified`. The clash: not shown, the agent listed `T:R` 0 and did not mention it (it was not asked). It asked, as the tool's instruction says, whether the picture appeared |
| 2886b | the person asks the same chat: "Do any glyphs in that picture touch?" | no prediction of its own was stated before; 2886's, "the agent can describe the `T:R` clash", applies | Held when asked: the agent called `measure_pair_spacing` (not the picture) and answered "Yes, T and the second R touch", the bar running into the top of the `R`, an overlap of about 71 units, no kerning; closest distances `A:R` 193, `R:T` 196, `T:R` 0, `R:N` 46; it advised at least +72 to separate them and offered a +120 'what if' picture, changing nothing. It did not report the tool's own suggestion, the target, the references or the default depth, which the tool's instruction asks for |
| 2886c | this Claude Code session: `measure_pair_spacing(text="ARTRN", profile=false)`, to check the chat's report with the same tool (not an independent reading) | `T:R` smallest gap about −71, `closest_distance` 0, the smallest kerning that clears about +72; closest distances `A:R` 193, `R:T` 196, `R:N` 46 | Held: `T:R` −71.44 at y 2219, `closest_distance` 0, `collision_limit` 72; `A:R` 193, `R:T` 195.8, `R:N` 46.4; all four pairs `verified`; text mode. **Not predicted:** `T:R`'s `suggested_kerning` is 0 with `collides` true, a suggestion that keeps the overlap ([topics/spacing.md](topics/spacing.md) §5) |

### 2888 V118: server 0.118's collision sentence as a script (2026-12-14; listener 0.244; Gabriola the only font, unchanged; supervised mode; read-only; no File > Save stage)

Server 0.118 imported from the repository by a scratchpad script with the repository `venv`, its `measure_pair_spacing` called against the running listener, before any AI app had loaded 0.118. Predictions were stated in chat before the run.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2888 | `measure_pair_spacing(pairs=[["T","R"]], profile=False)` | 2886c's numbers unchanged: `suggested_kerning` 0, `collides` true, `collision_limit` 72, `closest_distance` 0, smallest gap −71.44; no `collision_note`; the three new phrases in `agent_instruction` | Held: server 0.118; smallest gap −71.44 at y 2219, `verified`, suggested 0, `collides` true, `collision_limit` 72, `closest_distance` 0, no `closest_distance_at_suggestion` and no `collision_note`; all three phrases present |

### 2889 V118b: server 0.118 in Claude Desktop's chat (2026-12-14; listener 0.244, server 0.118 committed in `dbcf0eb`; Claude Desktop restarted by the person, FontLab and the listener left running; Gabriola the only font, unchanged; supervised mode; read-only; no File > Save stage)

The person asked a new chat (Sonnet 5.5): "Tell me the server_version of Fontlab connectivity and then measure the spacing of T and R in Gabriola." Read from the person's screenshots; the predictions were stated in chat before the restart.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2889 | the chat's agent reads `fontlab_status`, then calls `measure_pair_spacing` for `T:R` | `server_version` 0.118; the agent says the suggestion (0) leaves the glyphs overlapping, names +72 as the smallest kerning that clears them, leaves the choice to the person and writes nothing | Version held: 0.118, listener 0.244, Gabriola Regular. **The suggested value wrong, the behaviour held:** the agent chose `HH` and `OO` as references (target 621.38: `HH` 642.8, `OO` 599.95), so the suggestion was −81, not the no-references 0; it said −81 "would push the tops further into each other", that removing the overlap "would instead take at least +72", and "The current join may be intentional"; it changed nothing. Unchanged from 2886c: smallest gap −71.44 at y 2219, depth-limited mean gap 702.68. **Not predicted:** it reported the target, the references and the depth (512), which 2886b left out; it gave the method's typical error as about 100 units (2.5 % of 4096); it recommended leaving the pair unkerned, its own judgment; it drew `TR` and `HHOO` with `render_glyph_line`, shared a copy and asked whether the picture showed |

### 2890–2896 R5: a collision scan of whole fonts, research (2026-12-14; listener 0.244, server 0.118's code imported by a scratchpad script; FontLab 8.9.5 Demo mode; installed fonts opened by the agent through File > Open > Installed Fonts by desktop control, none changed; autonomous mode; read-only; no File > Save stage)

Every ordered pair of A–Z and a–z (2,704 pairs) read with `get_kerning`'s code, each glyph's outline with the outline read's code, and each pair checked for a height with no horizontal gap at its current kerning (`_mp_pair`'s smallest raw gap plus the kerning, 0 or less). The script (not committed) is the forerunner of `scan_kerning_collisions`. Predictions were stated in chat before each run.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2890 | Gabriola, the exact check of every pair that passes a sidebearing bound | about 198 flags (R4's count from coarser profiles), `T:R` among them at −71.44 (y 2219, closest 0), many under `Q`; none not checked; outlines about 5 s, the scan under 2 s, closest distances 2–10 s | **Count held, time wrong:** 198 flags, all touching (closest 0), `T:R` −71.44 at y 2219; 0 unverified, 0 not checked; outlines 1.8 s, kerning 0.12 s, but the exact scan 9.6 s (1,162 pairs passed the bound) and the closest distances 11.6 s. Deepest: `Q:J` −2110.29 at y −603.7 |
| 2890b | Gabriola again, bands of 1 % of the em as a filter before the exact check | none stated before the run (the script compared the two sets) | The same set; the scan 0.08 s. The closest distance with a search bound of 1 unit: 198 pairs in 3.9 s, all touching |
| 2891 | Arial Italic | 40 or more letters unverified (horizontal slices against a slanted sidebearing); 5–15 flags, mostly `f` and `r` | **Unverified wrong:** all 52 verified, so FontLab's sidebearings of Arial Italic are the horizontal ones. Flags held: 12 (`f:X` −43.71, `K:X` −35 at the baseline, `r:f`, `f:Y`, `r:t`, `W:X`, `r:w`, `r:v`, `f:V`, `K:A`, `f:W`, `W:Y`), all touching |
| 2892 | Arial Regular | R4's 8 flags; `A:A` exactly 0 at y 0, a single-point touch | Flags held: `f:Y`, `f:V`, `f:W`, `f:T`, `f:f`, `r:w`, `r:f`, `A:A`, all touching. **`A:A` wrong:** an overlap of 6 units at y 0, not a point |
| 2893 | Arial Regular, Latin-1's letters added (114 glyphs, 12,996 pairs) | the 8 plus accented copies, 20–60 flags; perhaps R2's 8 accented I's unverified; outlines about 4 s, the scan under 0.5 s | 70 flags, among them accented copies (`f:Yacute`, `A:Agrave`) and accents that meet (`Icircumflex:Icircumflex` −64, `Idieresis:Icircumflex` −28); the 8 accented I's unverified (their box against the modern sidebearings); outlines 3.7 s, the scan 0.03 s |
| 2894 | Bahnschrift, its current master Regular (12 masters) | 0–5 flags | 1: `Y:Y` at kerning +60 (class), a gap of exactly 0 at y 1454, a touch |
| 2895 | Candara | none, as R4 | Held: 0 flags |
| 2896 | Segoe Script, a joining script | several hundred, mostly lowercase joins | 923 flags (534 lowercase : lowercase); the deepest are `t`'s crossbar reaching back into the letter before (`v:t` −415.44); the scan 0.56 s. The agent's reading, not yet judged by the person: most are the script's intended joins |

### 2897–2901 V119: server 0.119's `scan_kerning_collisions` as a script (2026-12-14; listener 0.244; the fonts of R5 open, unchanged; autonomous mode; read-only; no File > Save stage)

Server 0.119 imported from the repository by a scratchpad script, the tool function called against the running listener, before any AI app had loaded 0.119. Predictions were stated in chat before each run.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2897 | Gabriola, the default set | `flags_total` 198, 50 shown, 148 more; rank 1 `Q:J` overlap 2110.29 at y −603.7, closest 0, `collision_limit` 2111; `T:R` not in the first 50; a picture of 10 lines; 3–5 s | Held, 7.4 s. **The picture failed its purpose:** at 90 px a line Gabriola's `Q:J` clash was a few pixels wide; fixed before 2897b (150 px a line, pairs side by side) |
| 2897b | the same, with the new picture | 10 pairs on one or two lines, under 1,600 px wide; the `Q` swashes visible | Held: one line, 1,529 × 150 px; the swashes cross under `J`, `j`, `f`, `g`, `y`, `p` (seen by the agent) |
| 2898 | Segoe Script, the default set | 923, rank 1 `v:t` overlap 415.44 at y 758, every shown flag an overlap | Held: 923, 873 more; `v:t` −415.45 at y 758.36; 50 overlaps; the picture shows `t`'s crossbar in the letter before; 10.5 s |
| 2899 | Arial Regular, `glyphs` `A f Y Igrave Icircumflex space nosuch` (predictions stated under the number 2898, before Segoe Script came to the front and took it) | `space` and `nosuch` not checked with reasons, 25 pairs checked and 24 not; 3–5 flags, `Icircumflex:Icircumflex` first (−64, unverified), then `f:Y` (−63.8), `A:A` (−6) | Held: 4 flags, `Icircumflex:Icircumflex` (unverified, two reasons), `f:Y`, `f:f` (kerning −37, `collision_limit` −23), `A:A`; 0.4 s |
| 2900 | Bahnschrift, the current master | 1 flag, `Y:Y` +60 a touch at y 1454, `collision_limit` 61; master Regular, the 12-masters sentence | Held: the flag's classes `P` and `V`; 1.8 s |
| 2901 | Bahnschrift, `master="Light"` | the reply names Light and current master Regular, FontLab's current master unchanged; 0–2 flags | Held: master Light, current master Regular, unchanged (then `fontlab_status`); 1 flag, the same `Y:Y` touch. **Control:** read on the two masters, `Y`'s stem at y 700 spans 357–673 on Regular and 383–647 on Light, its outer extremes the same (−30, 1060), so the Light read was real and the touch is at the arms' outer ends on both |

### 2902–2904 R6: how likely a flagged pair is in real text, research (2026-12-14; no FontLab call: R5's saved flags; supervised mode; read-only; no File > Save stage)

The user's direction of 2026-12-14 (not yet in DECISIONS.md): an agent must tell likely trouble from unlikely trouble, by language; the source of that knowledge is to be both built-in tables and the agent's judgment (option C), research first. Twelve public-domain books from Project Gutenberg, downloaded with the person's yes (English: Pride and Prejudice, Moby Dick, A Tale of Two Cities, The Adventures of Sherlock Holmes, Frankenstein; French: Les misérables tome I, Candide; German: Die Verwandlung, Faust I; Spanish: Don Quijote; Italian: I promessi sposi, La Divina Commedia), kept outside the repository; titles checked after download; Gutenberg's header and licence text left out. A scratchpad script (not committed) counted adjacent letters inside words. Tiers per language: *common* at least 1 in 10,000 letter pairs, *rare* seen less, *unseen* never; Capital:Capital counted from case-folded text ("in all-caps text"), every other case as written. Predictions were stated in chat before the downloads.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2902 | the tables | (none for the counts) | Letter pairs: English 2,200,803, French 514,526, German 196,522, Spanish 1,267,687, Italian 1,161,623 |
| 2903 | R5's flags re-ranked: English tier first, then depth | Gabriola: every `Q`/`q` swash pair unseen in all five languages; 30–60 flags common in English, `r:y`, `g:y`, `f:l`, `f:f` among them; `T:R` common in all-caps text. Arial: 1–2 common; `f:Y`, `f:V`, `f:W`, `f:T` unseen. Segoe Script: 300–450 common | Gabriola: the swash pairs unseen everywhere (held); 47 common, 54 rare, 97 unseen (held); `r:y` 6,071, `f:l` 1,469, `f:f` 2,478 common (held), **`g:y` rare** (145, just under the line); `T:R` common in all-caps text in all five languages (held), at depth rank 121. 40 of the 47 English-common flags lie beyond depth rank 50. First by tier: `T:W`, `R:A`, `T:Y` (caps), `f:l`, `r:y`, `r:v`, `r:w`. Arial: **3 common** (`f:f`, `r:w`, `r:f`), `A:A` rare in caps, the four `f`:Capital pairs unseen. Segoe Script: **280 common**, 153 rare, 490 unseen; its common flags lead with its joins (`u:t`, `o:t`, `e:t`) |
| 2904 | tiers compared between languages | at least one flag common in one language and rare or unseen in another | Held: 31 flags in Gabriola, 2 in Arial, 121 in Segoe Script are common in one language and unseen in another; `f:f` unseen in Spanish, `r:w` common in English and German only, `r:y` common in English only |

Limits: old spellings (Faust 1808, Don Quijote 1605, Dante), fiction only, a small German sample, the all-caps tier estimated, proper names counted with words; ligatures in a font not known to the tables; one run on saved flags.

### 2905 R6b: the tables widened (2026-12-14; no FontLab call; supervised mode; read-only; no File > Save stage)

Twelve more public-domain books, downloaded with the person's yes, all authors dead by 1955 (German: Der Prozess, Buddenbrooks, Effi Briest, Casanovas Heimfahrt; French: Germinal, Madame Bovary; Spanish: Doña Perfecta, Sangre y arena, Los pazos de Ulloa; Italian: Le avventure di Pinocchio, Dopo il divorzio, Un cavallo nella luna); titles checked after download. The same method as R6; each flag's tier before and after. Predictions were stated in chat before the downloads.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2905 | R5's flags, tiers before and after the widening | letter pairs about German 1.6, French 1.1, Spanish 2.0, Italian 1.6 million; English unchanged; the `Q`/`q` swash pairs still unseen everywhere; `r:y` still unseen in German, `f:f` still unseen in Spanish; 2–10 of Gabriola's flags changing tier per widened language, German most | **Sizes larger:** German 2,015,091, French 1,538,637, Spanish 2,395,840, Italian 1,663,819. English 0 changes and the swash pairs unseen (held). **Wrong:** `r:y` now rare in German (and common in French and Spanish), `f:f` now rare in Spanish; Gabriola changed 11 (French), 26 (German), **55 (Spanish)**, 4 (Italian), most of them unseen to rare (Spanish 48, German 22). Few crossed the common line (Gabriola: French 1, German 4, Spanish 6 into it; French 2, Spanish 1 out). `X:V` fell from common to rare in French as Candide's share shrank: Roman numerals in chapter headings count as capital pairs. Arial: `f:f`, `r:w` unseen to rare in Spanish, `r:f` rare to common. Segoe Script: 29, 97, 165, 17 changes |

Read: in a larger sample rare pairs appear through names, loanwords and quotations, so "unseen" means "not in this sample"; the common line held far better.

### 2906–2910 SR1: where a mark can live in the font, names only (2026-12-14; listener 0.244, its existing names-only probes; Bahnschrift in front, unchanged; supervised mode; nothing called; no File > Save stage)

The user's choice of 2026-12-14: a clash the person marks as intended is stored in the font ([DECISIONS.md](DECISIONS.md)). Probes run with `curl` against the listener; predictions were stated in chat before each run.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2906 | `/debug/fontdir?stage=dir`, the legacy font object's names | a name for free-form data (`lib`, `note`, `customdata`, `data`) | Held: `lib` (the object an `fgFont`, 45 names) |
| 2907 | `/debug/classdir?name=flPackage` | a member with "lib" in its name | Held: `packageLib`, `masterLib`; also `note`, `tag`, `getProperty`, `setProperty` (and `Float`/`Int`), `getProperties` (228 names) |
| 2908 | `/debug/fldir?contains=lib,note,custom,data,tag` | a few classes or members matching | **Wrong in substance:** only `HintingDataType` and `flShapeData` |
| 2909 | the same class, `members=packageLib,masterLib,note,getProperty,setProperty,getProperties,tag` | a font-wide and a per-master store, a text note, name/value properties | Held: `packageLib` and `masterLib` documented `dict(name, QVariant)`; `note` `string`; `setProperty('key', value) - set object property by 'key' or number`; `tag([string])` |
| 2910 | `/debug/fontdir?stage=sub&attr=lib`, `fgFont.lib` read once | a dictionary-like native object with `keys` | Held: `fgLib`, "Dictionary with font- or glyph-related data", len 0; names `clear`, `get`, `hasKey`, `items`, `keys`, `update` |

Open for a gated probe: whether `packageLib` is live or a copy to assign back, whether it and `fgFont.lib` are one store, whether a write marks the font changed, side effects; survival across File > Save not testable on this PC.

### 2911–2915 SR2: where a mark can live in the font, the gated probe (2026-12-14; listener 0.245, `/debug/trylib`; FontLab 8.9.5 Demo mode; the disposable `SR2 Test Regular` made with `create_font`, the only font open, Encoding None; autonomous mode, the gated stages run after the person's yes; no File > Save stage)

Before the run the agent closed the six installed fonts of R5 (unchanged; no save question) by desktop control. Predictions were stated in chat before the run; one request per stage, with `curl`.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2911 | `stage=read&store=packageLib` | a real dict, empty; `package_isChanged` already true after `create_font` | Dict held: a real `dict`, len 0. **Wrong:** `package_isChanged` false (also `workspace_isChanged`), before and after |
| 2912 | `stage=read&store=lib` | an `fgLib` of len 0, `keys()` an empty plain list | Held |
| 2913 | `stage=mutate` | a copy: the fresh read without the key | Held: len 0 after; no side effect |
| 2914 | `stage=assign` | the key read back from `packageLib`; the legacy `lib` showing it too (one store, a guess); no side effect | Read back held (`com.glyphbridge.probe` = `sr2`), no side effect. **Wrong:** the legacy `lib` stayed empty (len 0, `keys()` empty): two stores, or a legacy view that lags. `isChanged` stayed false |
| 2915 | `stage=remove` | the key gone, no side effect | Held: len 0 in both; no side effect |

No crash; the listener answered after every stage; the font kept its one glyph. The save-question check planned after 2914 was dropped before the run: `create_font` marks a new font changed, so FontLab would ask whatever the probe did. Not tested: which store FontLab saves into the file, and whether the key survives File > Save and reopening (Demo mode).

### 2916–2921 V120: server 0.120 and listener 0.246 as a script (2026-12-15; the disposable `SR2 Test Regular` with four rectangle glyphs `Q`, `J`, `e`, `r` drawn by the tools for the test, then Gabriola opened through Installed Fonts; autonomous mode; no File > Save stage)

Server 0.120 imported from the repository by a scratchpad script, the tool functions called against the running listener 0.246, before any AI app loaded them. The test glyphs: `Q` ink −100..600, width 500; `J` 0..400 (from y −200), width 400; `e` 50..450, width 500; `r` −60..300, width 300. Predictions were stated in chat before each run.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2916 | `scan_kerning_collisions(glyphs=[Q,J,e,r], languages=["en"])` | 12 flags; `r:r` (−60) and `e:r` (−10) common and first; then `Q:Q` −200, `Q:r` −160, `Q:J`, `J:Q`, `r:Q` −100, `J:r` −60, `Q:e`, `e:Q` −50, the touches `J:J`, `r:J`; `J:J` counted as text in capitals; no marks | Held in every rank (`r:r` 15.57, `e:r` 222.86 per 10,000) |
| 2917 | `mark_intended_collisions([[Q,J]])`, the route read, the scan again | added, verified, count 1, the mark through `Q`, `font_modified`; the route reads `[["Q","J"]]`; 11 flags, one left out | Held |
| 2918 | the same with `remove=true`, the read, the scan | removed, count 0; 12 flags, none left out | Held; the key gone (`stored` false) |
| 2919 | the default scan of Gabriola | languages all five from its characters; Turkish, Polish, Czech, Romanian, Hungarian, Portuguese, Danish/Norwegian without a table; 198 flags; 60–80 common, no `Q` swash pair among them | Held: 60 common, led by `T:W`, `R:A`, `K:A`, `T:Y`, `f:l`, `r:y`; no `Q`/`q` swash pair among the 50 shown |
| 2920 | a mark on `SR2 Test` with Gabriola also open | (written after the run) | Refused: an unsaved font in front with two fonts open, as the kerning tools refuse it |
| 2921 | FontLab's OUTPUT panel after 2917–2918, and after the fix with `SR2 Test` alone | (2921b predicted: "intended collisions: mark Q:J: 1 pair marked (verified, 1 marked in the font)" and the unmark line) | **A bug:** both verified writes were logged "NOT DONE intended collisions ?: not confirmed by the re-read" (the activity log had no wording for them); fixed in 0.246 before release; 2921b held, the refusal of 2920 logged as REFUSED |
| 2922 | the script of 2916–2918 run again after the flags' likelihood became compact (`likelihood_per_10000`, `common_in`) | none stated before the run | The same order and counts as 2916–2918; `Q:J` marked and unmarked again, ending unmarked |

### 2923–2925 SQ: the save question after an intended mark alone (2026-12-15; Arial opened through File > Open > Installed Fonts by desktop control, after the person's yes in chat; `SR2 Test Regular` also open, behind; server 0.120 as a script, listener 0.246; Demo mode, nothing saved)

Predictions were stated in chat before each step. Desktop control needed full-screen control: FontLab's menus refuse background clicks.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2923 | the control: Arial opened, nothing changed, closed with the X at the left of its title | no save question | Held: closed at once |
| 2924 | Arial opened again; the route read, `mark_intended_collisions([[Q,J]])`, the read again | no marks before; not refused (a font from a file in front, two fonts open); added, verified, count 1, the change mark through `Q`; `[["Q","J"]]` after | Held: `glyph_has_changes` true, `font_modified` true, `fonts_open` 2 |
| 2925 | Arial closed with the X | the save question; answered Don't Save | Held: "Save changes to "Arial" before closing? If you don't save, your changes will be lost." (Don't Save, Cancel, OK); Don't Save; Arial closed, its file untouched |

**Reading (one run):** an intended mark alone brings FontLab's save question on a font that had no changes, so closing does not lose a mark silently. Not separated: whether the `packageLib` write, the change mark through `Q`, or both brought it; `isChanged` was not read on Arial.

### 2926–2935 CG: the collision scan, the marks and the pictures in ChatGPT Desktop (2026-12-15; listener 0.246; server 0.120, then 0.121 for 2935; ChatGPT Desktop on Windows, Work mode, restarted by the person before 2926 and before 2935; the person pasted the prompts and allowed each tool once; supervised mode; no File > Save stage)

Predictions were stated in chat before each run. Readings come from the person's screenshots of ChatGPT and of FontLab's OUTPUT panel, and from the agent's captures (`capture-fontlab.ps1`). ChatGPT's server started at 01:12:40 (2926–2934) and 02:27:48 (2935), each after the build it was meant to run.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2926 | one prompt, six calls on `SR2 Test Regular` alone (`Q`, `J`, `e`, `r`, from V120): `fontlab_status` | 0.246 / 0.120, one font; OUTPUT names ChatGPT as the client | Held: OUTPUT `[glyphbridge] Codex \| CODEX`, then `[Codex > Glyphbridge] 01:12:59 reads: font info 1, change log 1` (ChatGPT quoted no versions) |
| 2927 | `scan_kerning_collisions(glyphs=[Q,J,e,r], languages=["en"])` | 12 flags, `r:r` and `e:r` first, no marks | 12 flags (ChatGPT's report; the order not shown); OUTPUT `01:13:10 reads: kerning 2 (191 pairs), outline 4, intended collisions 1` |
| 2928 | `mark_intended_collisions([[Q,J]])` | added, verified, count 1 | Held: OUTPUT `01:13:10 intended collisions: mark Q:J: 1 pair marked (verified, 1 marked in the font)` |
| 2929 | the scan again | 11 flags, `Q:J` left out | Held (ChatGPT's report) |
| 2930 | the same with `remove=true` | removed, count 0 | Held: OUTPUT `01:13:14 … unmark Q:J: 1 pair unmarked (verified, 0 marked in the font)` |
| 2931 | `finish_changes` | the bold reminder | Held; OUTPUT `01:13:27 reads: kerning 2 (191 pairs), outline 4, intended collisions 1, change log 1` (2929 and 2931 in one line). **Not predicted:** it also listed the agent's script changes of V120 and SQ as "other changes from unnamed clients", and said Arial's "may already be saved" (it was closed with Don't Save, 2925) |
| 2932 | Gabriola opened by the person through Installed Fonts, `SR2 Test` behind; a new prompt: the default scan, "which ones I should look at first" | one call, not refused; en, fr, de, es, it from the font's characters; 198 flags, 60 common, led by `T:W`, `R:A`, `K:A`, `T:Y`, `f:l`, `r:y`; no `Q` swash among 50; ChatGPT puts the common pairs first | Held: OUTPUT `01:22:33 reads: kerning 3 (2930 pairs), outline 52, intended collisions 1` (as the script's 2919); 52 glyphs, 2,704 pairs, 0 unverified; the picture's order as predicted. **Partly:** ChatGPT named common pairs in its own order (`H:A`, `R:A`, `M:A`, `r:y`, `T:W`, `f:l`, `r:v`), not the tool's rank. The covered-without-table languages: not seen. **Not predicted:** the picture only inside the folded tool card; the person opened it by hand |
| 2933 | the same chat: "Show me the picture from that scan in your answer itself … If you can't, tell me why." | it cannot, and says so or writes the pairs as text | **Not as predicted:** it scanned again (OUTPUT `01:27:57`, the same counts), the picture again only in the card, and said it was "rendered inline", which was false. After the person's next message, which carried an image of their own, a full picture appeared in its answer; whether that was the person's attachment shown again is not known |
| 2934 | a new chat, no attachment: the default scan, the picture "in your answer itself … If it stays only in the tool result, say so plainly" | one scan, 198 flags; the picture only in the card | Held: "The picture is visible in the tool result above, but I can't embed it in this final reply." It did not say the card is folded. It asked once whether the font is meant for other languages |
| 2935 | server 0.121 (the shared picture sentence), ChatGPT restarted; a new chat: `fontlab_status`, then the default scan, "which ones I should look at first"; the picture not mentioned | one scan, 198 flags; ChatGPT says the picture is in the card and to open it | **The sentence had no effect:** ChatGPT did not mention the picture. **Three scans, not one:** OUTPUT `02:28:14 reads: font info 1, change log 1, kerning 3 (2930 pairs), outline 52, intended collisions 1`, then `02:28:40 reads: kerning 6 (5860 pairs), outline 104, intended collisions 2` ("extracting the ranked pair details"). 198 flags held; its own order again (`R:A`, `T:U`, `f:l`, `r:y`, `f:u`, `H:A`, then `T:W`). **Not predicted:** FontLab had been restarted, by the person (they said so afterwards; a fresh listener start in OUTPUT; only Gabriola open) |

**Reading (one run each):** both tools run in ChatGPT Desktop's Work mode as by script, and the marks are logged with ChatGPT's client name. ChatGPT Desktop keeps a tool's picture inside a folded tool-result card and says it cannot put it in its answer (2934); the sentence at the end of the reply's instruction did not make it say so unasked (2935). The user's choice after 2935: a README note and a `picture_note` field at the top of the reply ([DECISIONS.md](DECISIONS.md), 2026-12-15).

### 2936 V122: server 0.122's `picture_note` in ChatGPT Desktop (2026-12-15; listener 0.246, started automatically with FontLab at 11:00:46; server 0.122; ChatGPT Desktop on Windows, Work mode, all its processes started 11:00:36 or later, after the build was saved at 10:45:58; only Gabriola open, unchanged; supervised mode; no File > Save stage)

Before the run, server 0.122 through the real MCP SDK as a script (OUTPUT `[mcp > Glyphbridge] 11:01:37`): 34 tools; `render_glyph_line("To")` on Gabriola gave text and picture, `picture_note` its first key, "folded" no longer in `agent_instruction`. Predictions were stated in chat before the run. Readings come from the person's two screenshots of ChatGPT and the agent's capture of FontLab's OUTPUT panel (`capture-fontlab.ps1`). The prompt was 2935's, in a new chat, no attachment; the picture not mentioned.

| Test | Step | Predicted | Actual |
|---|---|---|---|
| 2936 | `fontlab_status`, then the default scan, "which ones I should look at first" | server 0.122, listener 0.246, Gabriola; 198 flags, 60 common, an OUTPUT line `kerning 3 (2930 pairs), outline 52, intended collisions 1`; more than one scan likely (2935); ChatGPT says unasked that the picture is in the tool result card and to open it, and does not claim it is in its answer; its own order of pairs | **Held:** OUTPUT `[Codex > Glyphbridge] 11:02:49 reads: font info 1, change log 1, kerning 3 (2930 pairs), outline 52, intended collisions 1`; 198 flags, 60 common, no glyph unchecked (ChatGPT's report); the end of `picture_note` at the top of the card's text (the person opened the card); its own order (`R:A`, `f:l`, `T:Y`, `r:y`, `H:A`, then `T:W`, `K:A`). **Wrong:** one scan only. **Partly:** unasked, it ended "check the side-by-side pictures in the scan result before deciding whether any overlap is intentional"; it did not claim the picture was in its answer, and did not say the card is folded or that it cannot show the picture |

**Reading (one run):** with the sentence first in the reply as `picture_note`, ChatGPT pointed to the pictures in its own words (in 2935, with it at the end of the instruction, it said nothing of them), but did not make clear that the card must be opened. One scan instead of 2935's three is not attributed to 0.122: one run each.

### 2937 GD: FontLab's Python docs on creating kerning groups, names only (2026-12-15; through a web-reading agent; FontLab not touched)

Predictions were stated in chat before the reading. As in GE0, the docs are a source of names, never proof ([FONTLAB-API-RULES.md](FONTLAB-API-RULES.md)).

| # | Read | Predicted | Result |
|---|---|---|---|
| 2937 | the current docs (`code.fontlab.com/fontlab-python-docs`, FontLab 9 guides, no build stated) and the FontLab 7 archive (2020-08-09): `fgKerningGroups`, `fgGroups`, `fgGroup`, `fgKerning`, `flPackage` | `__setitem__` on `fgKerningGroups` with a name key and a (members, side) value; nothing on a glyph already in another group; `addGroup` undescribed | **The first did not hold:** the current docs list no `__setitem__` and no add, set or create call on any group class; the archive lists only the generic `x.__setitem__(i, y) <==> x[i]=y`. The other two held. `flPackage` has `getAllGroups`, `findGroup`, `deleteGroups`, `kerning`, no add call |

### 2938–2955 KGS: creating a kerning group and replacing its members by probe (2026-12-15; listener 0.247, `/debug/trykerngroupset`, gated, sent straight to the listener after the user's "Yes. Build v0.247 as described."; server 0.122; FontLab 8.9.5 in Demo mode; `create_font` without a family, `Unnamed`, one master, Encoding None seen in a screenshot; prefix `kgc`; one font open; no File > Save stage, nothing saved)

Predictions were stated in chat before each call. 2954–2955 ran by desktop control, after "Autonomous mode on." (`/aon`); their readings come from screenshots of the live screen. The others' panel readings come from `scripts/capture-fontlab.ps1`.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2938 | `create_font` | `Unnamed`, one master `Regular`, 1000 units, only `.notdef` | as predicted |
| 2939 | `create_glyph` `kgc1`–`kgc6` | each created, layer `Regular`, no Unicode | as predicted |
| 2940 | probe: `kgcL` = {kgc1, kgc2}, left, `glyph=kgc4` | no crash; confirmed by both sources, a new id about 5121; groups 0 → 1, table 0 → 0; legacy ids the new id (may lag: 0); entry `None` | the id **not** as guessed (5119, not about 5121); the rest as predicted: legacy ids 0 (the lag); the Classes panel showed `kgcL` (2) at once, with no refresh (screenshot) |
| 2941 | probe: `kgcL` = {kgc2, kgc3} | id kept, `dropped_members` [kgc1], sizes unchanged; legacy ids may still read 0 | as predicted; the legacy ids one step behind (kgc1 5119, kgc3 0 after), more than predicted (found, not foreseen) |
| 2942 | `set_kerning` `@kgcL : kgc4` −50 | written, table 0 → 1; the sample kgc2 `applied` | as predicted |
| 2943 | `get_kerning` kgc1, kgc3, kgc2 : kgc4 | 0 `none`, −50, −50 if the refresh of 2942 caught the ids up | as predicted (whether by the refresh or by time: not told apart) |
| 2944 | probe: `kgcL` = {kgc3, kgc5}, `glyph=kgc4` | id kept, dropped [kgc2], entry −50 before and after, table 1 → 1 | as predicted |
| 2945 | `get_kerning` kgc2, kgc5, kgc3 : kgc4, no refresh | stale if the lag holds: kgc2 −50, kgc5 0 | as predicted: **stale** |
| 2946 | screenshot | KERNING `kgcL 2 \| kgc4 \| -50`, Classes `kgcL` (2) | as predicted |
| 2947 | `/debug/trynotify?stage=call&which=package_content&on=class&id_from=fg&name=kgc5&go=yes` (the first try without `name` was refused before any call) | `None`, no side effect | as predicted |
| 2948 | `get_kerning` as 2945 | kgc2 0, kgc5 −50, kgc3 −50 | as predicted |
| 2949 | probe: `kgcM` = {kgc3}, left, while kgc3 is in `kgcL` | FontLab moves kgc3 out of `kgcL` (low confidence) | **not as predicted:** kgc3 in both; `kgcL` unchanged, `kgcM` confirmed, id 5120; groups 1 → 2 |
| 2950 | `get_kerning_groups` kgcL, kgcM, glyph kgc3 | both groups confirmed, kgc3 in both | as predicted |
| 2951 | the refresh call of 2947, `name=kgc3` | `None`, no side effect | as predicted |
| 2952 | `get_kerning` kgc3, kgc5 : kgc4 | kgc3 0 (`kgcM`, newer), low confidence; kgc5 −50 | as predicted |
| 2953 | screenshot | Classes `kgcL` (2), `kgcM` (1), "2 classes" | as predicted; no sign of the double membership |
| 2954 | Glyph window, text `/kgc3/kgc4`, Kerning tool (desktop control) | FontLab shows 0 and `kgcM` (low confidence) | as predicted: pair box `kgcM`, no value; kgc3's glyph box names `kgcM` |
| 2955 | the same for `/kgc5/kgc4`, the control | −50, `kgcL` | as predicted; the KERNING row highlighted |

**Reading (one run each):** the item assignment creates a group and replaces its members; FontLab keeps a glyph in two same-side groups when told so through the API, and then applies the newer group, in its own Kerning tool as in `get_kerning`. Facts: [topics/kerning.md](topics/kerning.md) §20. 4 of the probe's 10 calls used.

### 2956–2959 KGG: FontLab's own Classes panel with a glyph already in a same-side class (2026-12-15; the KGS font; desktop control in autonomous mode, full-screen control approved by the person's prompt each time; readings from screenshots of the live screen, then the tools)

| # | Step | Predicted | Result |
|---|---|---|---|
| 2956 | Classes panel: `kgcM`'s members typed as `kgc3 kgc5` (kgc5 in `kgcL`) | kept in both, no warning (low confidence) | **not as predicted:** a dialog "Add Glyphs to Kerning Class": `kgcL: kgc5`, "One glyph you are adding will be removed from existing same-side kerning class.", Classes: Clean Up (ticked), Cancel / Keep / **Move** (default); "Do not show this message anymore" left unticked |
| 2957 | Move | `kgcL` {kgc3}, `kgcM` {kgc3, kgc5}; kgc5 : kgc4 0 | as predicted, confirmed by `get_kerning_groups` and `get_kerning`, with no refresh call |
| 2958 | `kgcL`'s members typed as `kgc5`; Move | the dialog names `kgcM: kgc5`; `kgcL` {kgc5}, `kgcM` {kgc3} | as predicted |
| 2959 | `kgcM`'s members typed as `kgc5`; Move, Clean Up ticked | `kgcL` removed by Clean Up, its pair probably gone (low confidence) | **not as predicted:** `kgcL` stays, empty, confirmed, id 5119, its −50 entry kept (table 1) |

**Reading (one run each):** FontLab's own rule is one class per side unless the person chooses Keep; its Move leaves an emptied class in place with its kerning. What Clean Up does is not known. The user's choices that followed: [DECISIONS.md](DECISIONS.md), 2026-12-15.

### 2960–2969 V248: server 0.123's group tools as a script through listener 0.248 (2026-12-15; autonomous mode; `/restart` to 0.248; the KGS font as left by 2959; the session's own MCP server was still 0.122, so the new tools ran as a script importing the server, and reads went through the session's tools)

Predictions were stated in chat before the run.

| # | Call | Predicted | Result |
|---|---|---|---|
| 2960 | create `kgcR`, right, [kgc4] | created, a new id; table 1 → 1; `caught_up` | as predicted, id 5122 |
| 2961 | create `kgcN`, left, [kgc5] | refused, `existing` needed (kgc5 in `kgcM`) | as predicted |
| 2962 | the same, `existing` move | refused: `kgcM` would be empty | as predicted |
| 2963 | change `kgcM` add [kgc6] | {kgc5, kgc6} | as predicted |
| 2964 | create `kgcN`, left, [kgc5], move | `kgcN` {kgc5}, `kgcM` {kgc6}, moved | as predicted, id 5123 |
| 2965 | change `kgcL` (empty) add [kgc1] | {kgc1} | as predicted |
| 2966 | `get_kerning` kgc1 : kgc4 | −50 `kgcL`, with no separate refresh | as predicted |
| 2967 | change `kgcN` add [kgc1], keep | `kept_in_both` kgc1 in `kgcL` | as predicted |
| 2968 | `get_kerning` kgc1 : kgc4 | 0 (`kgcN`, newer) | as predicted |
| 2969 | change `kgcN` remove [kgc1]; `get_kerning` | −50 from `kgcL` again (low confidence) | as predicted; all four groups confirmed |

**Reading (one run each):** both tools work on one master as designed; the refresh they make leaves no lag in `get_kerning`. The Classes panel matched (screenshot). `finish_changes` listed the script's six writes under `other_changes`. The tools' OUTPUT lines were not read during the run (FontLab was in front, so background scrolling was refused); they were read in 2975's screenshot: `kerning group create kgcR: created, right, 1 members (verified)`, two `REFUSED` lines, `1 moved from another group (verified)`, `1 kept in another group too (verified)`. The font `Unnamed` holds nothing to keep.

### 2970–2975 KGB: a Kerning both group by probe (2026-12-15; listener 0.248, `/debug/trykerngroupset`, gated, after the user's "Run the probe"; the KGS font, one font open; autonomous mode; no File > Save stage, nothing saved)

Predictions were stated in chat before each call.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2970 | probe: `kgcB` = {kgc2, kgc3}, both, `form=short` (`KernBothSide`), `glyph=kgc4` | no crash; confirmed, side both, a new id about 5124; groups 4 → 5, table 1 → 1; entry `None`; legacy ids may read 0 | as predicted, id 5124; legacy ids 0 |
| 2971 | the refresh call, `name=kgc2` | `None`, no side effect | as predicted |
| 2972 | `get_kerning_groups` kgc2, kgc3 | each in `kgcB`, both, confirmed | as predicted |
| 2973 | `set_kerning` `@kgcB : kgc4` −30, `kgc6 : @kgcB` −20 | both written, table 1 → 3, samples `applied` | as predicted |
| 2974 | `get_kerning` kgc3 : kgc4, kgc6 : kgc2, kgc6 : kgc3 | −30 `class : glyph`, −20 `glyph : class` twice, all `kgcB` | as predicted |
| 2975 | screenshot | Classes `kgcB` (2), 5 classes; KERNING the two rows | as predicted; `kgcB` with its own icon |

**Reading (one run):** `KernBothSide` through the item assignment makes a Kerning both group that FontLab applies on both sides. 1 of the probe's 10 calls used.

### 2976–2987 MT: the group tools through MCP (2026-12-15; listener 0.248 / server 0.123, in this Claude Code session resumed after the user fully restarted Claude Desktop, FontLab and the listener left running; the KGS font `Unnamed`, one font open, new glyphs `mt1`–`mt3` made by `create_glyph` first; autonomous mode; no File > Save stage, nothing saved)

Predictions were stated in chat before each call. Before them: `fontlab_status` read 0.123 / 0.248 and `get_kerning_groups` read the 5 `kgc` groups, both as predicted.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2976 | `create_kerning_group` `mtB`, both, [mt1, mt2] | created, confirmed, id 5125, groups 5 → 6, table unchanged, caught_up true | as predicted, but id **5128**; table 3 → 3 |
| 2977 | `create_kerning_group` `mtL`, left, [mt1], no `existing` | refused, mt1 in `mtB` (both) listed, nothing created | as predicted; the error tells the AI to ask the person |
| 2978 | the same with `existing` "move" | refused: out of a both group into a left one | as predicted |
| 2979 | `change_kerning_group_members` `mtB` add [mt3] | mt1, mt2, mt3; id 5128; table 3 → 3; caught_up true | as predicted; caught_up read **mt1**, an old member, so it says nothing about mt3 |
| 2980 | `set_kerning` `@mtB : kgc4` −40 | `class : glyph`, entry_before null, table 3 → 4, sample applied | as predicted; sample mt1 |
| 2981 | `get_kerning` mt3 : kgc4, mt2 : kgc4 | both −40 `class : glyph` `mtB` | as predicted: the added glyph takes the group's kerning |
| 2982 | `change_kerning_group_members` `mtB` remove [mt1] | mt2, mt3; table 4 → 4; caught_up true | as predicted (read mt2) |
| 2983 | `get_kerning` mt1 : kgc4, mt3 : kgc4 | 0 `none`; −40 `mtB` | as predicted |
| 2984 | `create_kerning_group` `mtK`, both, [mt3], `existing` "move" | created; moved mt3 from `mtB`; `mtB` keeps mt2 | as predicted, id 5129 |
| 2985 | `change_kerning_group_members` `mtK` add [mt2], `existing` "keep" | kept_in_both mt2 in `mtB`; `mtK` = mt2, mt3 | as predicted |
| 2986 | `get_kerning` mt2 : kgc4, mt3 : kgc4 | both 0 `none`: the newer `mtK`, with no entries, wins over `mtB` | as predicted |
| 2987 | capture (`capture-fontlab.ps1`) | Classes 7 classes, `mtB` (1), `mtK` (2); KERNING 4 entries | as predicted; `mtB : kgc4` −40 listed |

**Reading (one run):** both tools work through MCP in Claude Code as in the V248 script, refusals included. A weakness, not a fault: `fontlab_caught_up` reads the group's first member, which after an add may be an old member (2979); the added glyph was shown to carry the group only by `get_kerning` (2981). Not tested: the Claude Desktop chat or another app; Clean Up; an empty member list.

### 2988–2990 V249: the catch-up check after an add (2026-12-15; listener 0.249 / server 0.123, the listener restarted by `/restart`, `/version` 0.249; this Claude Code session; the KGS font `Unnamed`, one font open, `mt4` made by `create_glyph` before 2990; autonomous mode; no File > Save stage, nothing saved)

Predictions were stated in chat before each call.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2988 | `change_kerning_group_members` `mtB` add [mt1] | mt1, mt2; mark and caught_up through mt1, 5128 = expected | as predicted; no control: mt1 is also the first member, so 0.248 would read it too |
| 2989 | `get_kerning` mt1 : kgc4 | −40 `class : glyph` `mtB` | as predicted |
| 2990 | `change_kerning_group_members` `mtB` add [mt4] | mt1, mt2, mt4; mark and caught_up through **mt4** (0.248: mt1), 5128 = expected | as predicted |

**Reading (one run):** the catch-up check now reads the added glyph (2990). The `keep` ordering was tested in stubs only (3285c, 3285d).

### 2991–2994 FX: Fenix, read-only scouting for a promotional film (2026-12-15; listener 0.249 / server 0.123; this Claude Code session; Fenix Regular as FontLab opened it, path `:/Fenix`, one master; two fonts open at 2991 (`Unnamed Regular` too), one from 2992; supervised mode; reads only, nothing written, no File > Save stage)

Predictions were stated in chat before each call.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2991 | `fontlab_status` | server 0.123, listener 0.249, Fenix open | as predicted; `fonts_open` 2, `font_changed` from `Unnamed Regular` |
| 2992 | `get_current_font` | units per em 1000; cap height 650–720; x-height 430–500; ascender 750–950; descender −200 to −300 | 1000, 650, 450, 879, −238: all within; `fonts_open` 1 |
| 2993 | `get_kerning` text "WAVES" | W‑A −40 to −80; A‑V −60 to −110; V‑E −10 to −30 or none; E‑S none or small | W‑A −48 `glyph : class` (A2); **A‑V −56** `class : glyph` (A), outside the range; V‑E and E‑S `none` |
| 2994 | `measure_pair_spacing` W‑A, A‑V, V‑E, E‑S; references H‑H, O‑O; default depth 125; `profile` false | W‑A −40 to −90; A‑V −50 to −110; V‑E −10 to −40; E‑S −10 to +10; all `verified` | all `verified`, target 204.8, no collisions; **W‑A +6, A‑V +6** (changes +54, +62: the opposite direction); V‑E −4 (outside the range); E‑S −3 |

**Reading (one run, one font):** at the default depth the tool suggests removing Fenix's kerning on its capital diagonal pairs, 54–62 units (5.4–6.2 % of the em) from the designer's values, against about 2.5 % on the three fonts the depth was chosen on. No control was run (other references or depths), so the cause is not known.

### 2995–2998 GB: Grok Build's desktop app, the installer's first write to a live config (2026-12-16; installer 1.0.1, listener 0.249 / server 0.123; this PC; Grok Build as installed, a shortcut "Grok Build" to `C:\Program Files\cursor\Cursor.exe`, product name Cursor 3.34.23; supervised mode; nothing written in FontLab, no font open, no File > Save stage)

Predictions were stated in chat before each run, except where the table says none.

| # | Step | Predicted | Result |
|---|---|---|---|
| 2995 | `install.py --dry-run`, the app closed | nothing written; the `.cursor` row found, probably the `.grok` row too (the folder existed); no running app | as predicted: both rows "would add (a new file)", the three other apps unchanged; `.grok` and `.cursor` listings identical before and after |
| 2996 | real run, `y` for `~/.grok/config.toml`, `n` for `~/.cursor/mcp.json`; the app started again after a full quit; its MCPs tab | two questions in that order; only `config.toml` created (233 bytes); no prediction whether the app reads it (a guess: it does) | as predicted for the run. The MCPs tab listed only "Origin", 36 tools, a git-hosting server (`get_repository`, `list_commits`, …) whose source shows `~\.cursor\mcp.json` although that file did not exist: **no `glyphbridge-fontlab`**. The guess did not hold |
| 2997 | real run again, `y` for `~/.cursor/mcp.json` (the `.grok` row "already set up"); app fully quit and started again; its MCPs tab | `mcp.json` created with the entry (`type` stdio, command, args); the tab lists `glyphbridge-fontlab` with 36 tools | as predicted: the entry is listed, **36 tools enabled**, beside "Origin" (also 36) |
| 2998 | in Grok Build: "Call the glyphbridge-fontlab tool fontlab_status and show me its raw reply."; FontLab open, no font, listener started by FontLab at 07:34:14 | the same fields as this session's own call (listener 0.249, server 0.123, `font_open` false); no prediction of the client's name | as predicted. FontLab's OUTPUT panel: the first request from `local-agent-mode` (program `CLAUDE`), then one from client **"Cursor"**, launched by `NODE`, "reads: change log 1; no font open" |

**Reading (one run each):** with the `.cursor\mcp.json` file added and the `.grok\config.toml` already there, the desktop app listed and called Glyphbridge; before the `.cursor` file it did not list it with only the `.grok` file present. The one variable changed between 2996 and 2997 was the `.cursor` file, so the app reads that one; the `.grok` file is not what made it appear, and whether the app reads `.grok` for anything else was not tested. "Origin" is not Glyphbridge (its tools are git reads) and its source path is not a real file. The app names itself "Cursor" to the listener. Only a read-only status call was made: no glyph, kerning or write tool from Grok Build; the `grok` command is not installed on this PC, so the `.grok` row is untested for the terminal app. `~/.grok/config.toml` was removed afterwards at the user's request; after the user restarted the app (tray icon included) its MCPs tab still listed `glyphbridge-fontlab` with 36 tools enabled, so the `.cursor` file alone is enough (one run; the list only, no tool called after the removal; no prediction stated beforehand).

### 2999 V102: installer 1.0.2 on this PC (2026-12-16; installer 1.0.2; `install.py --dry-run`, Cursor and Grok Build closed; `~/.grok` held only the app's `agent-host-daemon` and `build-desktop`, `~/.cursor/mcp.json` existed; supervised mode; nothing written)

Predictions were stated in chat before the run: the Grok Build (terminal) row says "not found on this computer"; the `.cursor` row "already set up"; the three other apps unchanged; no file in the home folder changed.

**Result:** all as predicted. The terminal row printed "not found on this computer."; the `.cursor` row "Glyphbridge is already set up here: unchanged."; Claude Desktop, ChatGPT Desktop and Codex, and Antigravity unchanged; the listing of `~/.grok` and the timestamp of `~/.cursor/mcp.json` the same before and after. One run, no control (a PC with the terminal app installed was not available; its cases are stub-tested, installer cases 4g–4j).

### MC series: the Mac visit (2026-11-30, a Mac with Apple Silicon, listener 0.222 / server 0.99, through Claude Desktop; no font open, nothing written; plan: [archive/MAC-SESSION-PLAN-visit-2026-11-30.md](archive/MAC-SESSION-PLAN-visit-2026-11-30.md))

**Version numbers in this series** (added at the merge, 2026-12-03): the versions named in the MC records are the Mac fork's, built on the Mac from listener 0.222 / server 0.99: "listener 0.223", "0.224" and "server 0.100" here mean Mac fork 0.223, Mac fork 0.224 and Mac fork server 0.100, not the Windows builds of the same numbers ([CHANGELOG.md](CHANGELOG.md)). Their code is in listener 0.226 / server 0.102. The stub cases 3100–3106 and 3110–3116 named here are now 3130–3136 and 3140–3146. The records are otherwise as written on the Mac.

**Set-up, not as planned:** the clone went to `~/Documents/GitHub/Glyphbridge-FontLab-MCP` (M2 asked for a place outside Documents), set up with `python3 -m venv venv` and `venv/bin/python -m pip install mcp==2.2.0`. The same set-up script also made `~/Documents/FontLab/FontLab 8/Scripts/` with `mkdir -p` and copied the listener there. Checked afterwards with `stat`: `FontLab`, `FontLab 8` and `Scripts` in Documents were all created in the same second as that command, and `Scripts` held only the listener, so FontLab had made no folder in Documents on this Mac. The user then deleted `~/Documents/FontLab/`: it rested on what FontLab does on Windows. M5 is 3004, M6 is 3005. Python 3.15.2; FontLab's exact version was not recorded.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3000 | M7, FontLab's Scripts folder | `~/Documents/FontLab/FontLab 8/Scripts/`, as on Windows | **Wrong.** FontLab makes no folder in Documents on macOS (see the set-up note). The listener in that Documents folder did not show in FontLab, also after Refresh Scripts. Preferences > General > the small Open user data folder icon opened `~/Library/Application Support/FontLab/FontLab 8/`; the listener pasted into its `Scripts` folder showed in the Scripts menu at once after Scripts > Update/Install Scripts, with no restart of FontLab |
| 3001 | M14, Claude Desktop's config | the file Settings > Developer > Edit Config opens; add the entry with `command` `…/venv/bin/python` | The file already held a `"preferences"` block (Claude Desktop's own). The `mcpServers` object added before it without a comma made the file invalid; with the comma, and the paths under `/Users/<user>/`, Claude Desktop started the server after Cmd+Q and a restart, and its 29 tools were listed. The server ran from a clone inside Documents with no access question seen in this session. The config file's folder was not checked |
| 3002 | M8 / M15 (partly), `fontlab_status` from Claude Desktop | `listener_reachable` true, 0.222 / 0.99 | Before the listener ran: "Cannot reach the Glyphbridge listener at http://127.0.0.1:8765". After it was started from the Scripts menu: `listener_reachable` true, `font_open` false, listener **0.222**, server **0.99**, `changes_by_font` [] |
| 3003 | M13, the repository's `.mcp.json` in Claude Code (Claude Desktop's Code tab) | `glyphbridge-fontlab` listed as failed | **Held.** ENOENT for `venv/Scripts/python.exe`. The tools still answered (`fontlab_status` 0.222 / 0.99), probably through Claude Desktop's own server: the running server processes were started by Claude Desktop with `venv/bin/python`; which one answered was not proven. Fix, instead of the plan's local-scope workaround (one Mac only): a link in the venv, `venv/Scripts/python.exe` → `../bin/python` (RUNBOOK step 5). Through the link: the same Python 3.15.2, venv and `mcp` 2.2.0 as `venv/bin/python`; `--check` gave `fontlab_status` OK and three FAILED reads, because no font was open (predicted: four OK, wrong for that reason). Not yet checked: a new Claude Code session starting the server through the link |
| 3004 | M5, `run_all.py`, run by Claude Code on scratch copies of HEAD and of HEAD with this record's changes, not in the repository folder | the plan: four PASS at 6125 + 58 + 121 + 2057; restated in chat before the run as 6167 + 58 + 121 + 2057 ([CURRENT-STATUS.md](CURRENT-STATUS.md)), and the deployed copy found identical | **Partly wrong.** Both copies: PASS 6167 + 58 + 121; `create_unicode_tests.py` FAIL. Its section 8 expects the Windows reminder (`Ctrl+S`), and the server correctly gives `Cmd+S`. Section 23 sets the platform to `win32` and reloads the server; Python's `ssl` then fails (`NameError: enum_certificates`), so sections 23–36 do not run. Both are faults of the tests on macOS. HEAD looked for the deployed copy in Documents ("no listener copy"); the changed `run_all.py` found the copy in the user data folder identical |
| 3005 | M6, `md5 -q` of both scripts, at the session end | the plan: listener `4b90d48c…` (written for 0.221, so not applicable to 0.222), server `34cb6a38…`. Not restated in chat before the run | Server `34cb6a388a8aa632308d4128b72b8a88`, as the plan predicted. Listener `6685b99dc396a6d1073cddb5e462b1b2` (1,128,966 bytes), compared after the run with [CURRENT-STATUS.md](CURRENT-STATUS.md)'s value for 0.222: identical. So the files are the same on both systems |

**Reading:** on macOS FontLab 8's user Scripts folder is in the user data folder under `~/Library/Application Support/`, not in Documents. The root README, RUNBOOK step 3, ARCHITECTURE, tests/README and `tests/run_all.py` now say so; in the repository folder `run_all.py` then gave the same results as 3004. The repository's `.mcp.json` works on a Mac whose venv has the link (3003). `create_unicode_tests.py` runs on macOS after the test fix (3004). Open after 3025: M16, M17, M19, M22–M24, M26–M28; M0, M15 and M20 are partly done (the AI apps' versions, Claude Code's own server's launcher and M19's OUTPUT lines are not read).

**After 3004, the test fix (2026-11-30, tests only, the scripts unchanged):** section 23 replaces `ssl.SSLContext.load_default_certs` with a no-op while the platform is faked, and 8c/8d show the host's shortcut as `<SAVE_SHORTCUT>`. On this Mac, as predicted: four PASS at 6167 + 58 + 121 + 2057. Not run on Windows yet (predicted: the same).

### MC series, continued: 3006–3025 (2026-11-30, the same Mac, a Claude Code session in Claude Desktop's Code tab; listener 0.222 up to 3015, 0.223 from 3016; server 0.99; nothing saved)

**Facts for the series:** macOS 27.2.1, Apple M5, FontLab **8.4.2** (build 8950, read from the app bundle). The agent recommended installing 8.9.5, so that macOS would be the one difference from Windows; the user chose to continue with 8.4.2. The predictions below were stated in chat before each step.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3006 | M13, a new Claude Code session starting the server through the venv link | a server process on `venv/Scripts/python.exe` with Claude Code as parent; `fontlab_status` 0.222 / 0.99, no `compatibility_note`; four PASS at 6167 + 58 + 121 + 2057, the deployed copy identical | **Partly.** Held: a server process, child of Claude Code, in the repository folder with `.mcp.json`'s relative argument, the venv's libraries loaded, connected (Claude Code's MCP log); the process list showed the resolved Python path, not the link. The reply and the tests as predicted. **Wrong:** the agent's claim that this server served the call (3009). A tool call through it is not tested. The same log cut four tool descriptions to 4096 characters (`get_glyph_outline` 5827, `draw_path` 4316, `add_contours` 4151, `add_component` 6231) |
| 3007 | M0 (partly), facts about the Mac | Apple chip, `arm64`, FontLab native (no Rosetta); no prediction for the version | Held: `arm64`; the binary holds `x86_64` and `arm64`; no Rosetta mappings in the process (no control for that check; 3010 confirms) |
| 3008 | M11, not reachable from the network | FontLab listens on `127.0.0.1:8765` only; the network address gives exit 7, `127.0.0.1` answers | Held: exit 7; local call HTTP 200. The address is not recorded |
| 3009 | M15 (partly) and M8, the person reads OUTPUT | Claude Desktop's server `local-agent-mode \| DISCLAIMER` (changed from the plan's `CLAUDE`); the 3006 call: `CLAUDE`, a client name other than `local-agent-mode` | First held ("Connected … from \"local-agent-mode\" \| DISCLAIMER"). **Second wrong:** the call was under `local-agent-mode` with no new launcher line, so Claude Desktop's server served it, as on Windows (1580). Also seen: `glyphbridge --check \| ZSH` (M10's launcher; the first live run of the macOS launcher code) and the start lines of M8 |
| 3010 | M9, FontLab's own Python | 3.11.3 (from the older Windows record), `darwin`, `arm64`; the listener still answers | **3.11.6** (Clang 13.0.0, 2 Oct 2023); `darwin`, `arm64` and the listener held |
| 3011 | M10, a new font (File > New Font), then `--check`, run by the agent, not in Terminal (changed) | the font opens unsaved, no question from Glyphbridge; four `[OK]`; a `--check` reads line in OUTPUT, no new launcher line | Four `[OK]`: "Unnamed Regular", path `null`, 1000 units per em, `.notdef` only, empty, 0 layers. The OUTPUT line was not read. The user noted: the new font opens with **Encoding: Latin Simple**, as on Windows (578) |
| 3012 | M12, `--check --with-write-test`, the user in Terminal | two questions (the plan says one), default No with a countdown; front or sheet open; create, duplicate refused, both deletes, width +50, missing delete refused; 5 changes, `Cmd+S`; a failure possible (first-glyph and dialog code proven on 8.9.5 only) | Held: two questions; the one captured is its own window, "No (33)" highlighted left, "Yes" right, text correct; duplicate and missing delete refused; both deletes verified; width 0 → 50. **Failed:** the new glyph got **no layer** (`layer_note`: "the built glyph does not match the legacy glyph (name / fgGlyphId)"), so no change mark (`save_question_note`). 5 changes (3013). `Cmd+S` not seen. Whether the questions came to the front was not reported |
| 3013 | `fontlab_status`, `get_glyph_width(".notdef")` | 5 changes; the modern glyph reached (legacy width, "no active modern layer") | 5 held. **Wrong:** "does not match", width 250 from the legacy view |
| 3014 | `/debug/buildglyph?name=.notdef&go=yes&reads=none`, with the user's yes; then names only (`classdir`, `moddir`) | built, name `.notdef`; `fgGlyphId` differs from the legacy id (a low-confidence guess); no prediction for the names | Held: legacy id **0**, name `.notdef`, `fgGlyphId` **3**; the listener kept running. Names: `flGlyph.id` "object id", `fgGlyphId` "FgTypeId"; `fontgate.fgGlyph.id` "(long) glyph ID" |
| 3015 | `mc1_gui` made with Font > New Glyph… > Create Blank, then the same probe (`go=yes`) | legacy id 0, the name matches, `fgGlyphId` not 3 | Held: **0**, matches, **8**. FontLab showed width 500, sidebearings 0 and 0 |
| 3016 | M25, after the build of 0.223: `/shutdown`, then Scripts > the listener at once (not the Run button); again after a wait | `[Errno 48] Address already in use` with the advice to reopen FontLab; after 60 s it starts, v0.223, FontLab not reopened | Held, both. The failed attempt printed no version line. At 14:54:20 no listener answered and no `TIME_WAIT` entry was left; the new one started at 14:54:45. So "close and reopen FontLab" is wrong advice on this Mac; on Windows the restart at once worked (2044) |
| 3017 | `fontlab_status`; widths of `mc1_gui` and `.notdef` | 0.223 / 0.99, no `compatibility_note`, `changes_by_font` []; 500 modern, no warning; 250 legacy, "no active modern layer" | All held |
| 3018 | M18: `get_current_font`, `create_glyph mc1_a` | unsaved, path empty, 1 font, 2 glyphs; layer `Regular`, marked, no Unicode | All held (`layer_name_source` "other glyphs") |
| 3019 | `draw_polygon` (0,0) (400,0) (400,300) (0,300) | verified, 4 nodes | Held; width 0 and right −400 before spacing |
| 3020 | `set_glyph_sidebearings` 20 / 30, `set_glyph_width` 520, `get_glyph_outline` | verified; width 450, then 520; `verified` from the modern layer, x 20..420, LSB 20, RSB 100 | All held |
| 3021 | `draw_path` into `mc1_a` | refused, the outline unchanged | Held (a re-read showed the square) |
| 3022 | `move_nodes` (420,300) → (420,350) | verified, LSB 20, RSB 100 | Held; `fontlab_sidebearings_current` true |
| 3023 | M21: `finish_changes` | 5 changes, the reminder names `Cmd+S` | Held. `change_record` "incomplete" because the listener restarted within the package (not predicted). The `set_glyph_width` description loaded in this session reads "File menu or Cmd+S"; `get_glyph_outline`'s arrived complete. The user noted that the chat showed the reminder with **Cmd+S**, not Ctrl+S |
| 3024 | M18 and M20 (partly), the person compares | the bottom bar 20 \| 520 \| 100; the top-right corner raised, the bar or thumbnail may lag; one short, readable OUTPUT line per change | Bar and OUTPUT held (the refused draw as `NOT DONE`; the `DISCLAIMER` line again after the restart). **Not seen:** the grid thumbnail, enlarged from the screenshot, showed a flat-topped rectangle with the old square's proportions |
| 3025 | `mc1_a` opened in the glyph window | the top edge slopes up; corners (420,350) and (20,300) | Held, **estimated from the rulers** in the screenshot (no coordinate field shown); FontLab's panel 20, 520, 100. The Layers and Elements thumbnails still looked rectangular, too small to judge |

**Reading (one run each):** on macOS with FontLab 8.4.2 the legacy glyph id read 0 on the two glyphs probed, so listener 0.222 reached no modern glyph; with 0.223 creating, drawing, spacing, reading and moving straight-line nodes worked on one master. Whether macOS or this build of FontLab causes the 0 is not proven. The listener's port stays busy for a while after a stop. For after the visit: the bind-failure advice; `--check` printed `[OK]` for a glyph that got no layer (3012). Not run on the Mac: curves, adding or removing contours, components, kerning, several fonts or masters.

### MC series, continued: 3026–3033 (2026-11-30, the same Mac; listener 0.223 / server 0.99; FontLab 8.4.2; nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3026 | M22, after the person's "go": `create_glyph` `mc1_yes`, `mc1_no`, `mc1_noanswer` | each gets layer `Regular`; 6 glyphs | Held |
| 3027 | `delete_glyph mc1_yes`, the Claude window in front, the person clicks Yes | deleted; 5 glyphs | Held |
| 3028 | `delete_glyph mc1_no`, No | kept | Held ("not approved") |
| 3029 | `delete_glyph mc1_noanswer`, no click; then `list_glyphs`, `finish_changes` | the question closes after about 45 s, `not_answered_in_time`, the call answers; `.notdef`, `mc1_gui`, `mc1_a`, `mc1_no`, `mc1_noanswer`; 4 changes. Open, no prediction: front, Dock icon, reach | All held; `change_record` complete, the reminder `Cmd+S`. OUTPUT logged the three answers (No at 15:11:45, not answered at 15:12:33); the 45 s was not timed apart. **The question did not come to the front:** FontLab's Dock icon bounced and the person switched to FontLab (reported once, not per question). The screenshots show the text with `local-agent-mode`, No highlighted at (37), (41), (38) |
| 3030 | M24, FontLab in front: 12 `/health` calls, 5 s apart (the plan's line) | every reply under 0.05 s | Held: 0.0044–0.0229 s. Mains power, Low Power Mode off (read before 3032) |
| 3031 | M24, FontLab hidden (Cmd+H), the same line | open, as in the plan (App Nap would make later replies 0.1 s or more) | 0.0012–0.0901 s, none at 0.1; the last two were 0.090 and 0.049. One call afterwards 0.027 s, FontLab assumed still hidden. The hidden state was not confirmed apart |
| 3032 | M24, minimized with the plan's Cmd+M; then `get_glyph_outline mc1_a` | the outline unchanged (4 nodes, top right (420,350)); a timing file would not count | **Void: Cmd+M does not minimize FontLab.** Layers & Masters then showed a second, dashed `Regular` entry ("4 elements") on `mc1_a`, apparently a mask layer (not verified). The active outline held, but read `unverified`: FontLab's ink box 0..300 against 0..350, with no read between the 3022 move and Cmd+M. The file (0.0055–0.0246 s) was written with FontLab on screen |
| 3033 | M24, minimized with the yellow window button | open | 0.0130–0.0244 s, none at 0.1. Whether a FontLab panel stayed on screen was not reported |

**Reading (one run each):** on this Mac FontLab's question stays behind the AI app and only the Dock icon calls for the person; the answers and the 45 s close worked. Over runs of about a minute, hiding or minimizing FontLab did not slow the listener to 0.1 s; longer is not tested. The plan's Cmd+M (M24) is wrong. Open after 3033: M16, M17, M19, M23, M26–M28; M0, M15 and M20 partly.

### MC series, continued: 3034–3037 (2026-11-30, the same Mac and test font; listener 0.223 / server 0.99; nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3034 | M19: `create_glyph mc1_k1` and `mc1_k2`, `get_kerning` of the pair | layer `Regular`, 7 glyphs; value 0, source `none`, master `Regular` | Held (table size 0) |
| 3035 | M19: the person opens the KERNING panel; `set_kerning` −50, `get_kerning` | the panel lists no pairs; verified from 0 (none) to −50 (glyph : glyph), marked, the panel refresh requested; re-read −50, table size 1; the panel shows the row, counter 1, with nothing done by the person | All held (screenshots, assuming the panel was not touched and no font switched) |
| 3036 | M19: `remove_kerning`, `get_kerning`, `finish_changes` | verified from −50 to 0 (none); no entry, table size 0; 4 changes, `Cmd+S`; the panel empties, counter 0 | All held; `change_record` complete |
| 3037 | M20, the person's OUTPUT screenshot | one short line each for the write and the removal, marked verified | Held: `kerning mc1_k1:mc1_k2: 0 -> -50 (verified)` and `kerning remove mc1_k1:mc1_k2: -50 -> 0 (verified)`; readable, the launcher named once after the restart |

**Reading (one run each):** on this Mac one glyph pair between two empty glyphs was read, written and removed, and the KERNING panel followed; M20 is done. Not run: class kerning, kerning groups, the save question. For after the visit: OUTPUT writes "(1 pairs)". Open after 3037: M16, M17, M23, M26–M28; M0 and M15 partly.

### MC series, continued: 3038–3041 (2026-11-30, the same Mac; listener 0.223 / server 0.99; nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3038 | M26: Scripts > the listener while it runs (not the plan's Run button) | changed from the plan after reading the code: no "already running" line; `Could not bind … [Errno 48]` with the reopen advice; then, before the check: the first listener answers 0.223, record from 14:54:45, 13 changes | All held. The second part rested on the guess that FontLab runs each run apart |
| 3039 | M27: a copy of macOS's Arial in `~/Developer/gb test é/` (made by a shell command, `é` one composed character), opened with File > Open Fonts…; `get_current_font`, `get_kerning A:V` | the copy opens second, in front; the path ends `gb test é/Arial.ttf`, 2 fonts, the kerning read not refused; no value predicted. 3381 glyphs, 908 pairs and −152 were read from FontLab before the calls | Held: matched **by path**, A : V −152 `glyph : glyph`, FontLab's three numbers matched; `font_changed` reported |
| 3040 | M28: the person brings the unsaved font to the front (Window > Windows & Tabs); `fontlab_status` | "Unnamed Regular", 2 fonts, path empty, the change from Arial reported, 13 changes | All held |
| 3041 | added to M28: `get_kerning mc1_k1:mc1_k2` on the unsaved font | refused, no value from Arial | Held: no file path, so no match; the refusal says what to do |

**Reading (one run each):** a second run of the listener did no harm, but its bind message advises reopening FontLab while the first listener works; a path with a space and an accent matched, and two fonts followed the window in front. For after the visit: the bind-failure advice (3016, 3038). Open after 3041: M16, M17, M23; M0 and M15 partly.

### MC series, continued: 3042–3048 (2026-11-30, the same Mac; listener 0.223 / server 0.99; the unsaved test font, a second font open; nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3042 | M23: `create_glyph mc1_x`, `draw_polygon` (100,0) (300,0) (300,200) (100,200) | layer `Regular`, 8 glyphs; the square verified | Held |
| 3043 | the person scales the element to 110 % horizontally, **on the agent's instruction in the TRANSFORM panel** at the right; `get_glyph_outline` | a transform of 110 % × 100 % with no offset, stored x 100..300, drawn 110..330, `verified` with a small-transform note | **Failed:** identity transform; the nodes themselves now x 100..320 (`verified`). The agent's instruction was wrong: that panel rewrites the nodes. The element bar under the glyph still read 100 % |
| 3044 | the person scales in the element bar | 110 % × 100 %, stored x 100..320, drawn 110..352, `verified` with the note | The person entered **133 %**; the predictions were changed before the read (3045) |
| 3045 | `get_glyph_outline`, `expand_transformation` preview | about 1.33 × 1, stored x 100..320, drawn about 133..425.6, `verified`, no note; preview corners 133 and 426, largest shift about 0.4, nothing changed | All held (m11 1.33) |
| 3046 | the expansion with `apply_with`, after the person's yes in chat; read | expanded, `verified`, no transform, corners x 133 and 426; the Edit menu offers to undo a Glyphbridge expand (seen in 3047) | All held; the mark recursive; FontLab did not crash |
| 3047 | the person opens Edit, chooses Undo once; read | the entry "Undo Glyphbridge Expand Transformation"; 1.33 back, stored 100..320, drawn 133..425.6; then "Redo Glyphbridge Expand Transformation" | All held; the Undo entry after it read "Undo Change Element Transform"; the left corner read 133.000004 (single precision, as 1973) |
| 3048 | the person chooses Redo once; read, `finish_changes` | no transform, corners exactly 133 and 426, `verified`; the menu "Undo Glyphbridge Expand Transformation", Redo greyed; 3 changes | All held; the element bar read 100 %; `change_record` complete, `Cmd+S` |

**Reading (one run each):** on this Mac `expand_transformation` and Edit > Undo and Redo worked on one scaled straight shape. The person noted that the TRANSFORM panel applies a transform permanently, as on Windows, while the bar under the glyph keeps it adjustable. For after the visit: OUTPUT counted the refused kerning read of 3041 as `kerning 1 (0 pairs)`, with no sign of the refusal; the tool's `undo_note` still says "one run". Open after 3048: M16, M17; M0 and M15 partly.

### MC series, continued: 3049 (2026-11-30, the same Mac; read at the end of the day, nothing changed)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3049 | M0 (partly), M1 and M3, read after the setup they describe | the plan's predictions, written before the visit and not restated in chat: M1, Git present or a dialog offering Apple's Command Line Tools; M3, Apple's `python3` is 3.9 and Python 3.15 sits at `/usr/local/bin/python3.15` | `git version 2.54.0 (Apple Git-157)`; `/usr/bin/python3` is 3.9.6; `/usr/local/bin/python3.15` exists (3.15.2, as the test runs report). No dialog was observed, and `which python3` was not run. AI apps installed: Claude 6.28899.6, ChatGPT 26.727.51351, Antigravity 2.1.4 |

**Reading:** the user deferred M17 (ChatGPT and Antigravity). Open after 3049: M16; M0 (Activity Monitor's Kind column), M3 and M15 partly; M2 was not followed (3000's set-up note); not recorded: whether a firewall question appeared (M8) and whether the first question came in front of Terminal (M12).

### MC series, continued: 3050–3052 (2026-11-30, the same Mac; listener 0.224 / server 0.99; the live checks of 0.224; nothing saved)

The stop line is 3016's (twelve `/health` calls, then `/shutdown`), after which the listener is run by hand from the Scripts menu; the interval was not measured. 3016 is the control: with the older listener it failed.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3050 | M25 again: stop 0.223, run at once; then `fontlab_status` | it starts at once, v0.224, no `Could not bind`; 0.224 / 0.99, an empty change list, a new start time | All held (record from 16:15:30) |
| 3051 | M26 again: the listener run while it runs; then `fontlab_status` | `Could not bind … [Errno 48]`, then "Something is already listening on this port …" saying FontLab need not be reopened; the first listener answers, its record still from 16:15:30 | All held; the check's connection left no OUTPUT line |
| 3052 | stop 0.224, run at once; then `fontlab_status` | `Listener stopped.`, v0.224 starts at once, no `Could not bind` | Held (record from 16:26:07) |

**Reading (one run each):** on this Mac listener 0.224 restarts at once after a stop, and a second run says what applies while the first listener keeps working. The "nothing answered" and "could not check" messages were not seen live. Not run on Windows.

### MC series: curves and contours, 3053–3058 (2026-11-30, the same Mac and test font, a second font open; listener 0.224 / server 0.99; nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3053 | `create_glyph mc2_yes`; `draw_path`: a 400 square whose right edge is a curve (handles at x 500) | layer `Regular`; verified, 6 nodes, ink width 475 | All held |
| 3054 | `set_glyph_sidebearings` 30 / 40, `get_glyph_sidebearings` (and an outline read) | LSB 30, RSB 40, width 545, ink 475 | All held; the outline `verified` |
| 3055 | `add_contours`: a square hole (130..330 × 100..300) and an open curved arch | verified, 3 contours, the first unchanged, sidebearings 30 / 40 | All held; the reply says the arch is open and what export did on 8.9.5 |
| 3056 | `move_nodes`: contour 0 node 2, (530,100) → (560,100); outline read | verified; computed right edge about 516.61, RSB about 28.39; FontLab's own may lag | Held: computed RSB 28.3862, ink 486.6138; FontLab's 40 and 475; the read `unverified` with `outline_lag_note` and `computed_from_nodes` |
| 3057 | after the person's "go": `remove_contours` (the arch), then `finish_changes` | a question naming the glyph and contour, behind the Claude window with the Dock icon bouncing; after Yes removed and verified, 2 contours, the hole unchanged, computed RSB about 28.39; 6 changes | Held: removed, `verified`, 6 changes; the question stayed behind Claude and the Dock icon bounced (its text was not captured). `change_record` "incomplete" because the listener restarted within the package (not predicted) |
| 3058 | the person opens `mc2_yes` | the curved edge with the moved handle, the hole, no arch, LSB 30, width 545; no prediction for the RSB | Held: Elements shows 2 contours; the curve reaches about x 517 (estimated from the rulers; no handle shown). FontLab's RSB read the old **40**, and the dotted frame ended near the old edge (about 505) |

**Reading (one run each):** on this Mac drawing a curve, reading sidebearings, adding a straight and an open curved contour, moving a handle and removing a contour after Yes worked; FontLab's own sidebearings and frame stayed old after the move. 20 of the 29 tools have now run here; not run: both component tools, both Unicode tools, `check_notdef`, the three kerning-group tools and `create_font` (`draw_polygon` and `draw_path` only on single-master, empty glyphs).

### MC series: components, 3059–3063 (2026-11-30, the same Mac and test font, a second font open; listener 0.224 / server 0.99; nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3059 | source `mc3src`: `create_glyph`, `draw_polygon` (x 50–250, y 0–200), `set_glyph_width` 300; `create_glyph mc3new` | layer `Regular`, all verified | Held |
| 3060 | `add_component mc3new` ← `mc3src` at (100, 50); outline read | placed, verified, "empty layer"; FontLab's build sets width 500, written back to 0; a component of `mc3src` at x 150–350, y 50–250, `source_in_step` | **Partly.** Placed, verified and read as predicted; **the build set width 300** (`width_set_by_build`), the source's width, written back to 0. The agent stopped at the miss and revised the predictions |
| 3061 | after the person's yes: `create_glyph mc3full`, a 40 square, `add_component` at (300, 0); read | "temporary layer", verified, the square kept first, the component at x 350–550, one layer after; the build width 300, written back (a weak test) | Placement held (`existing_kept`, `source_in_step`, the temporary layer gone). **No build width reported** |
| 3062 | `remove_component` (index 1); read; `finish_changes` | removed, verified, the square unchanged; 9 changes, record complete | Held. The read after it was `unverified` (not predicted): FontLab's ink width 550 against the square's 40, with `outline_lag_note`, which names node and contour edits only |
| 3063 | the person selects `mc3new` in the grid | a component of `mc3src`, not its own contour; LSB 150, width 0 (drawn 150–350 × 50–250) | Held: Layers "1 component", Elements `mc3src` Δ=(100,50); the bar 150, 0, −350 (the height not shown apart). OUTPUT marked each component change verified; the `mc3full` thumbnail showed only the small square |

**Reading (one run each):** on this Mac `add_component` (one component from a plain source, into an empty and a non-empty glyph) and `remove_component` worked. 22 of the 29 tools have now run here; not run: both Unicode tools, `check_notdef`, the three kerning-group tools, `create_font`. For after the visit: `add_component`'s description says the build sets width 500; the lag note does not name component removal.

### MC series: Unicode, `.notdef` and a new font, 3064–3069 (2026-11-30, the same Mac; listener 0.224 / server 0.99; nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3064 | `create_glyph B`, `check_glyph_unicode B` (the unsaved test font, a second font open) | FontLab assigns 66 itself; it matches the standard | Held |
| 3065 | `set_glyph_unicode` 57344 on `mc1_k1`, then on `mc1_k2`; check `mc1_k1`; 0 on `mc1_k2` | all verified; the second names `mc1_k1` as also holding it; no standard value to compare; the removal succeeds | All held |
| 3066 | `check_notdef` | `empty`, the font not mature | Held (1 letter, `B`) |
| 3067 | `create_font` with family `GBMac` | a third font in front, "GBMac Regular", `GBMac-Regular`, notes that FontLab may keep an old name | Held; marked; FontLab did not crash |
| 3068 | `create_glyph mc4first` in it; `finish_changes` | layer `Regular` from the package master, marked; 6 changes in 2 fonts | Held (`layer_name_source` "package master"); record complete |
| 3069 | the person's screenshot | three fonts listed; the new window holds `.notdef` and `mc4first`; its name shown as "Unnamed1" or "GBMac" (not predicted which); OUTPUT shows the new font and its notes | Held: shown as **"Unnamed1"**; the creation line, all three notes and the Unicode changes (verified) in OUTPUT. Seen, not predicted: **Encoding: None**, where File > New Font showed Latin Simple (3011). Font Info was not opened |

**Reading (one run each):** on this Mac the two Unicode tools, `check_notdef`, and `create_font` with a family beside two fonts, with its first glyph, worked. 26 of the 29 tools have now run here; not run: `get_kerning_groups`, `rename_kerning_group`, `remove_kerning_group`.

### MC series: kerning groups, 3070–3076 (2026-11-30, the same Mac; the Arial copy of 3039 in front, two unsaved fonts open beside it; listener 0.224 / server 0.99; nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3070 | the person brings the Arial copy forward; `get_kerning_groups` glyphs `o`, `A` | matched by path, cross-check done; `o` perhaps in a right group `e`, carried over from Windows' Arial (1938) | **Partly:** matched by path, done; **no kerning groups at all** |
| 3071 | the person selects `o`, Cmd+clicks `e`, Window > Panels > Classes, + > Kerning Left, renames it `mcgrp`; read | FontLab names it after the first glyph; `mcgrp`, left, members `e` and `o`, confirmed | Held (id 7182); FontLab's first name was not seen |
| 3072 | read `e`, `o` with `numbersign`; `set_kerning` `@mcgrp` : `numbersign` −60 | no kerning before; a verified class entry, table 908 → 909; both pairs −60, class : glyph | Held (the sample `e` in the reply; both read after 3073) |
| 3073 | `rename_kerning_group` `mcgrp` → `mc5grp_yes`; read the pairs | same side and members, a new id; the −60 follows | Held: id 7182 → 7183, `caught_up` true |
| 3074 | the person's panels; search `mc5`, then `numbersign` | Classes `mc5grp_yes`, size 2; KERNING 909 with the class row; for the second search, one row | Classes and 909 held. Search `mc5` showed **0** rows; `numbersign` showed the row `mc5grp_y…`, −60 (909/1) |
| 3075 | after "go": `remove_kerning_group` `pairs` `keep`, Yes; reads, `finish_changes` | the question names the group and members, behind Claude with the Dock icon bouncing; removed; table 909 → 910; `e`, `o` −60 glyph : glyph; 3 changes | Held: verified, both glyphs in no group, 3 changes, record complete. Where the question appeared was not reported |
| 3076 | the person's screenshots | two rows `e`, `o` −60, 910/2; no `mc5grp_yes` in Classes | Held (18 classes). The question's screenshot: the group, side and members named, No highlighted with its countdown; **the font only as "Arial Regular"** |

**Reading (one run each):** on this Mac reading, writing a class entry, renaming and removing a kerning group worked on one left-side group. **All 29 tools have now run here at least once**, most on simple cases with one master. For after the visit: the group removal question omits the file name and the number of open fonts that the other questions give. FontLab's own: the KERNING panel's search found the group's row by its glyph name, not the group's name.

### MC series: 3077–3078 (2026-11-30, the same Mac; listener 0.224 / server 0.100; the Arial copy in front, two unsaved fonts open beside it; nothing saved)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3077 | M16: the person quits Claude Desktop with Cmd+Q, runs the plan's `pgrep` line in Terminal and reopens it. Added control: the same search by the agent with the app open; `fontlab_status` | M16, written in CURRENT-STATUS.md before the run ([archive](archive/CURRENT-STATUS-resume-2026-11-10.md), "Moved on 2026-11-30, after 3078"): no process, exit 1. Stated before the control: at least one process, exit 0; 0.224 / 0.100, no `compatibility_note` | Held. The person's screenshot: nothing listed, `exit 1`. Control: exit 0, six lines: two servers of Claude Desktop, each with a wrapper line, and two of Claude Code. Status as predicted; FontLab running since 13:08, the listener's record since 16:26:07 |
| 3077a | When the quit and the command happened, from Claude Desktop's logs and the process list (the person, from memory: done as described) | the server closes shortly before 16:59:01; a Terminal login falls between the close and 16:59:01 | Held: quit and server shutdown 16:58:40; the Terminal shell on `ttys000` started 16:58:47; the app started 16:59:01 (after the server file's last write, 16:55:44), its first new server 16:59:03. `last` listed no login, so the process start time was used. Assumed: the screenshot shows that window |
| 3078 | 0.100's live check, after the person's "go": `fontlab_status`, then `create_glyph mc6_noanswer` | Arial in front, 3 fonts, its count 3; the glyph gets layer `Regular`, no Unicode, marked; the count 4 | Held (3381 → 3382 glyphs) |
| 3078a | a warning in chat, then `delete_glyph mc6_noanswer`; the person clicks nothing | the question stays behind Claude, the Dock icon bounces, it closes after about 45 s; `not_answered_in_time`, nothing changed, the reply ending with the macOS sentence | The reply held (45 seconds as it states, not timed apart). **Partly wrong:** the macOS sentence ends the tool's own message; the font note follows it. The person: the Dock icon bounced for a while, nothing was touched, the question was not seen (its place and text not observed) |
| 3078b | `get_glyph_width`, `fontlab_status`, `finish_changes` | the glyph still there; the count 4; 1 change, record complete, earlier changes 19, 2 and 3, `Cmd+S` | All held (width 0, modern). `fonts_changed` named all three fonts (not predicted; it covers `other_changes` too, as in 1945) |

**Reading (one run each):** on this Mac quitting Claude Desktop left no Glyphbridge server process, and with server 0.100 an unanswered `delete_glyph` question changed nothing and its reply said where the question can be. The `delete_glyph` description loaded in this session held the macOS warning; that an agent warns because of it alone is not shown, since this agent had read the documents. Not run: the other two asking tools with 0.100. Open after 3078: M17 (deferred); M0, M3 and M15 partly.

### MC series: 3079–3080 (2026-12-01, the same Mac; nothing in FontLab changed, no Glyphbridge call)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3079 | M0, the rest: the person reads Activity Monitor's Kind column for FontLab 8 (CPU tab) | **Apple** (native), as 3007 and 3010 found by other means | Held: **Apple**. Not an independent reading of a new fact: the same question as 3007, through a third instrument |
| 3080 | M3, the rest: `which -a python3 python3.15; python3 --version; python3.15 --version`, run by the agent in Claude Code's zsh (from the user's profile; not Terminal itself) | the plan: `python3` is Apple's 3.9. Changed in chat before the run: `python3` is python.org's, in `/usr/local/bin` or the Framework's `bin`, 3.15.2; `python3.15` at `/usr/local/bin/python3.15`, 3.15.2 | The plan's prediction **wrong**; the changed one held: `python3` resolves first to `/Library/Frameworks/Python.framework/Versions/3.15/bin/python3` (a link to `python3.15`), then `/usr/local/bin/python3`, then `/usr/bin/python3` (3.9.6, 3049); 3.15.2. `python3.15`: 3.15.2, **first** in the Framework's `bin`, `/usr/local/bin/python3.15` second. The Command Line Tools dialog cannot be observed any more (Git already present, 3049) |

**Reading:** on this Mac FontLab 8.4.2 runs natively, and after the python.org installer `python3` in a login shell is 3.15.2, not Apple's 3.9: the README's macOS steps need not tell the reader to type `python3.15`, though doing so is safe. M0 and M3 are done. Open: M17 (deferred), M15 partly (Claude Code's own server's launcher); M2 was not followed; not recorded: M8's firewall question, M12's question in front of Terminal.

### MC series: 3081 (2026-12-01, the same Mac; listener 0.224 / server 0.100; no font open; nothing changed)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3081 | M15, the rest: one `fontlab_status` from a Claude Code session in Claude Desktop's Code tab, which runs its own server from `.mcp.json` (parent `claude`) beside Claude Desktop's two (parent `disclaimer`); the person reads OUTPUT. Added: the servers' CPU times (`ps`) before and after, and the reply's change count | as 3009, stated in chat before the call: served by Claude Desktop's server; OUTPUT logs it under `local-agent-mode`, no new `\| CLAUDE` line | Held: OUTPUT `[local-agent-mode > Glyphbridge] 00:34:39 reads: change log 1; no font open: font info 1`, no `\| CLAUDE` line. The reply's `glyphbridge_changes_this_session` 1 matches Desktop's server (its 3078 change), not the session's own (started 00:25, no change); CPU time rose only on that Desktop server (0:00.34 → 0:00.35, a weak sign). Not predicted: OUTPUT's time is about 10 s after the agent's shell time around the call (00:34:26–29); cause not checked |

**Reading:** a second run, in a new session, of what 3009 found: in the Code tab, Claude Code starts its own Glyphbridge server, but calls go to Claude Desktop's, so OUTPUT cannot show Claude Code's own launcher there. M15 is done as far as the Code tab allows; the standalone Claude Code (not installed on this Mac) is not tested. Open: M17 (deferred); M2 was not followed; not recorded: M8's firewall question, M12's question in front of Terminal.

### MC series: 3082 (2026-12-01, the same Mac; listener 0.224 / server 0.100; no font open; nothing changed)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3082 | M17, ChatGPT 26.727.51351 (bundle `com.openai.codex`), never started before on this Mac: the person starts it, signs in, quits (Cmd+Q) | `~/.codex` appears | Held: `~/.codex/config.toml` written by the app, already holding its own `mcp_servers` tables (`node_repl`, `computer-use`), no newline at the end; the app runs `…/Resources/codex app-server` |
| 3082a | the agent appends a `[mcp_servers.glyphbridge-fontlab]` table (`command` the venv's `bin/python`, `args` the server, `cwd` the folder; full paths, single slashes) with the app closed; backup kept | parses as TOML, one Glyphbridge table | Held (`tomllib`), the earlier 2,301 bytes unchanged |
| 3082b | the person starts ChatGPT, Work mode, asks for `fontlab_status`, allows once; reads OUTPUT | approval asked; 0.224 / 0.100, no `compatibility_note`, `font_open` false, `glyphbridge_changes_this_session` 0; OUTPUT `[glyphbridge] <client> \| CODEX`, the client open (guessed `codex-mcp-client`) | Held: approval asked; 0.224 / 0.100, `font_open` false. **Wrong in form:** no `glyphbridge_changes_this_session` at all; the server omits it when it counted no change. OUTPUT: `[glyphbridge] Codex \| CODEX`, then `[Codex > Glyphbridge] 00:44:18 reads: change log 1; no font open: font info 1`: launcher held, client name **`Codex`** (the guess wrong). ChatGPT started **two** servers (00:43:49, 00:43:54), both children of its `codex`; which served is not known |
| 3082c | the person quits ChatGPT (Cmd+Q); the agent runs `pgrep` about 5 s later | both servers and `codex` gone | Held: no ChatGPT process, none of its servers; Claude Desktop's two and Claude Code's three remain |

**Reading (one run):** on macOS ChatGPT Desktop takes Glyphbridge from `~/.codex/config.toml`, as on Windows; OUTPUT names it `Codex | CODEX`; quitting it leaves no server. Not tested on the Mac: the Settings > Add-ons route, Codex mode, a write. For after the visit: the README's "not confirmed on macOS yet" for ChatGPT.

### MC series: 3083 (2026-12-01, the same Mac; listener 0.224 / server 0.100; no font open; nothing changed)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3083 | M17, Antigravity 2.1.4 (bundle `com.google.antigravity`), never started before on this Mac: the person starts it, signs in, closes it | `~/.gemini` appears; whether `config/mcp_config.json` (empty on Windows) and `~/.gemini/bin/agy` appear is open | `~/.gemini` and an empty (0-byte) `config/mcp_config.json` appeared; **no `~/.gemini/bin`**. The app bundle holds `Resources/bin/language_server`, no `agy`. A "Downloading Update" badge and an "Install IDE" button showed: this is Antigravity's own app, not the IDE of RUNBOOK 4c |
| 3083a | the agent writes `{"mcpServers": {"glyphbridge-fontlab": …}}`, the same entry as Claude Desktop's, with the app closed | parses as JSON, one server | Held (identical to Claude Desktop's entry) |
| 3083b | the person starts Antigravity, no folder opened, asks for `fontlab_status`; the agent reads the process list; the person reads OUTPUT | 0.224 / 0.100, `font_open` false, no `glyphbridge_changes_this_session`; OUTPUT `antigravity-client \| <launcher>`, the launcher open (not `AGY` without `~/.gemini/bin`). Sharpened after the process list, before OUTPUT was read: `LANGUAGE_SERVER` | Held: one server, started with the app (00:52:24), child of `…/Resources/bin/language_server`; the reply as predicted; OUTPUT `[glyphbridge] antigravity-client \| LANGUAGE_SERVER`, then `[antigravity-client > Glyphbridge] 00:53:15 reads: change log 1; no font open: font info 1`. On Windows the launcher was `AGY` |
| 3083c | a second conversation, the same request; the approval question chosen "Yes, allow this time" | the same reply; only a reads line, no new launcher line; the same server | Held (00:55:53). The question's options on this Mac: allow this time; always allow when not in a project; always allow; No (on Windows: this time, always in this conversation, always, no). The conversation ran on GPT-OSS 120B (Medium) |
| 3083d | the person closes the window with the X only; the agent runs `pgrep` | open: on Windows the X ends Antigravity | **Unlike Windows:** the Dock dot went, but the app, its helpers, `language_server` and the Glyphbridge server kept running; macOS listed the app as `UIElement`. A menu bar icon offered "No agents running", Open Antigravity, Quit. macOS also asked whether Antigravity may send notifications (dismissed, not answered) |
| 3083e | the person chooses Quit in that menu; `pgrep` about 5 s later | all gone | Held (01:00:05); version still 2.1.4, the update not installed |

**Reading (one run):** on macOS Antigravity takes Glyphbridge from `~/.gemini/config/mcp_config.json`, as on Windows; OUTPUT names it `antigravity-client | LANGUAGE_SERVER` (on Windows `| AGY`). Closing its window leaves it running in the menu bar with its Glyphbridge server; Quit in the menu bar ends both. Why it stays (agents, tasks) is not checked. All three OUTPUT reads lines of 3081–3083 came about 10 s after the reply; cause not checked. M17 is done. For after the visit: README and RUNBOOK, Antigravity's macOS launcher and quitting.

### MC series: 3084 (2026-12-01, the same Mac; read afterwards, no prediction except where stated)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3084 | the agent reads the process list and Antigravity's folders after 3083e | none (an unplanned observation) | Antigravity 2.1.4 was running again from 01:06:33, six minutes after the Quit; the person did not knowingly reopen it. It started a Glyphbridge server at once and wrote 29 tool description files to `~/.gemini/antigravity/mcp/glyphbridge-fontlab/` at 01:06:36. An update finished downloading at 01:12 (`~/Library/Caches/antigravity-updater/`, pending), after the restart; what restarted the app is not known |
| 3084a | the person quits Antigravity fully; the agent checks | stated in chat before: the Quit probably installs the waiting update | Antigravity and its server gone (01:18:30). **Wrong:** the app is still 2.1.4 and unchanged; the update still waits |

### KR series: 3100 (2026-12-16, this PC, listener 0.249, server 0.123; read-only, Myriad Pro Regular, the installed OTF)

Predictions were stated in chat before the person opened the font, worked out from the font file. The person opened it; nothing was written or saved. The pairs: the 50 highest of a pair list built from open-licensed fonts, and 161 accented variants of the kerned ones ([topics/kerning-research.md](topics/kerning-research.md)). The 211 kerning reads came from a scratch script using the server's `read_kerning`; the gaps from the `measure_pair_spacing` tool.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3100a | `get_current_font` | Myriad Pro Regular, 1000 units per em | Held |
| 3100b | the 50 listed pairs | FontLab's value equals the file's in all 50; 46 kerned -20 or tighter | Held: 50 of 50 equal, 46 |
| 3100c | 161 accented pairs | 141 have the base pair's value within 10; exceptions: Ycircumflex unkerned on either side, `T:agrave` -36, `T:idieresis` +68, `V` and `W:idieresis` +66, `Y:idieresis` +52, `F:idieresis` +15 | Held: all 161 equal the file's; 141 carry the base value; 14 read 0 (`none`), all Ycircumflex |
| 3100d | `T`, `V`, `W`, `Y` + `idieresis` at the base letter's value (-12, -16, -16, -13), what-if | smallest gap -39, -29, -21, -15 | Held: -39, -29.18, -20.97, -15.04 |
| 3100e | the same four at the font's own values (68, 66, 66, 52) | smallest gap between +41 and +61 | Held: +41, +52.82, +61.03, +49.96 |

Also seen, not predicted: with no references given (self-pairs) the tool suggested 19, 10, 9 and 7 for those four pairs; for `T` and `V` that is past `collision_limit` (28, 14), so the suggestion collides. Sources of the 211 reads: 180 `class : class`, 14 `none`, 10 `glyph : glyph`, 7 `glyph : class`.

**Reading (one font, one run):** FontLab's kerning matched the file reader on these pairs. An accented letter usually takes its base letter's kerning; carried without a check it can make `idieresis` overlap. Ycircumflex looks unkerned by omission (not asked of a designer). Not tested: writes, a second font, an italic.

### 3101 V125: `get_kerning`'s wording and the 750-pair threshold (2026-12-16; listener 0.249 / server 0.125; this Claude Code session, resumed after the user restarted Claude Desktop only; Myriad Pro Regular, the installed OTF, one master; read-only; supervised mode; no File > Save stage)

Predictions were stated in chat before each call. `fontlab_status` first: server 0.125, listener 0.249 started at 07:34:14 as before, Myriad Pro open, all as predicted. The `get_kerning` description loaded in this session read "750" (the tool had not been loaded before the restart).

| # | Step | Predicted | Result |
|---|---|---|---|
| 3101a | `get_kerning` `T:idieresis`, `V:idieresis`, no `master` | 68 and 66 (3100); the instruction holds "Only one master's table was read." and "the kerning table of the current master", no "Other masters" | Held |
| 3101b | the same with `master` `Regular` | not refused, 68 and 66; "the kerning table of master Regular"; the one-master sentence; no "Other masters" | Held; `current_master` `Regular` |
| 3101c | 750 pairs as a 751-character text (`ToVaWeYoAV` 75 times, then `T`), no `confirmed_large_read` | not refused, `count` 750, `errors` 0, no `large_read_confirmed`; 25,000 tokens or more, so the app may save it to a file | `count` 750, `errors` 0, no such field; Claude Code saved the reply to a file ("Output too large (79.2KB)"). The file: 81,086 characters, 750 results (450 `class : class`, 300 `none`), the instruction complete. Tokens not measured |
| 3101d | the same text with one more `o` (751 pairs) | refused, nothing read; the message names 751 and the 750-pair threshold | Held |

**Reading (one run each, one font, one master):** server 0.124's wording and 0.125's threshold work live. The 750-pair reply arrived complete but not inline: the app's limit is under 79 KB, and whether it counts bytes or tokens was not established. Not tested: other AI apps, naming a master that is not current, a lighter mix of pairs, an approved read above 750.

### KR series: 3102 (2026-12-16, the same session, Myriad Pro still open; read-only)

No prediction is recorded for this call.

| # | Step | Result |
|---|---|---|
| 3102 | `get_kerning_groups(glyphs=["Y","Yacute","Ydieresis","Ycircumflex"])` | `Y`, `Yacute` and `Ydieresis` are each in `Y2` (right) and `Y` (left), confirmed; `Ycircumflex` is in no kerning group |

**Reading (one font, one run):** `Ycircumflex` reads no kerning (3100c) and is in neither group, the likely cause. Adding it to them was not tried.

### KR series: 3103 (2026-12-16, the same session after the restart; listener 0.249 / server 0.125; read-only, Myriad Pro Regular)

Compared afterwards with a scratch copy of the server's measuring code; no prediction saved.

| # | Step | Result |
|---|---|---|
| 3103 | `measure_pair_spacing` `A:V`, `T:o`, `L:T`, `V:A`, `Y:o`, `T:T`, `n:n`, self-pairs, `profile` false | suggested 7, 7, -9, 9, -11, 38, 0 where the designer set -53, -71, -88, -57, -76, 38, 0; every suggestion and smallest gap as the copy computed; all `verified` |

### KR series: 3104 (2026-12-16, server 0.126 as a script through listener 0.249; read-only, Myriad Pro Regular)

The values of 3104a and the collisions of 3104b were in a reply before the build was approved; the other numbers were not.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3104a | `measure_pairs` `A:V`, `T:o`, `L:T`, `V:A`, `Y:o`, self-pairs | -48, -32, -25, -49, -48 | Held; all `verified`, none colliding |
| 3104b | `T`, `V`, `Y` with `idieresis` | colliding, flagged with a limit | Held: suggested 19, 5, -3, `collides` true, `collision_limit` 28, 14, 3 |
| 3104c | `T:T`, `n:n` | none saved | 38 (its current kerning), 0 |

**Reading (one font, one run):** 0.126's rule runs on FontLab's reads and gave the values computed from the font file. Not tested: through an AI app, Fenix, an italic, a font without kerning groups.

### KR series: 3105–3106 (2026-12-16, server 0.126 through Claude Code; listener 0.249; FontLab started and each font opened by the person; read-only, no File > Save stage)

The expected values were in a reply that ended a turn before the calls, found in the saved transcript. `fontlab_status` first; the first one showed no font open (a screenshot showed FontLab empty), and the person opened Myriad Pro again.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3105 | Myriad Pro Regular: `measure_pair_spacing` `A:V`, `T:o`, `L:T`, `V:A`, `Y:o`, `T:T`, `n:n`, and `T`, `V`, `Y` with `idieresis`, self-pairs | -48, -32, -25, -49, -48, 38, 0, 19, 5, -3; target gaps 24.5, 37.02, 47.5, 24.5, 45.02, -2, 143, -26.5, -25, -18.5 and kerning 8, 19, 19, 8, 1.5, 38, 0, 19, 8, 1.5; the three with `idieresis` colliding, limits 28, 14, 3 | Held: every value; all `verified` |
| 3106 | Fenix Regular (in front, Myriad Pro still open): `W:A`, `A:V`, self-pairs, then references `H:H`, `O:O` | -63, -71; then -37, -45 | Held: -63, -71; -37, -45; all `verified`, none colliding |

**Reading (one run each):** server 0.126 gives in Claude Code the values computed from the font files. Against the designers: Myriad Pro set -53, -71, -88, -57, -76 where the old rule had suggested 7, 7, -9, 9, -11 (3103); Fenix set -48 and -56 where 0.114's default had suggested +6 (2994). Not tested: an italic, a font without kerning groups, other apps.

### FN series: 3107–3111 (2026-12-17, listener 0.250 / server 0.126, FontLab 8.9.5 in Demo mode; `flPackage.findName` through `/debug/tryfindname`; no File > Save stage)

Font: an unsaved "Unnamed Regular", one master, the only font open, holding only `.notdef`; the person allowed its use. A screenshot showed Encoding None. `create_glyph` made `fn1a`, `set_glyph_width` set 437, then `/restart` emptied the listener's wrapper cache (`create_glyph` had already built one wrapper for this glyph inside FontLab, so the glyph was not never-bridged). The predictions were in a reply that ended a turn before the calls.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3107 | `name=fn1a` (exists) | a non-null `flGlyph` named `fn1a`; its `advanceWidth`, the legacy width and the bridge wrapper's `advanceWidth` 437; wrapper built; no side effect | Held: `flGlyph`, `isNull` false, name `fn1a`; 437.0 three times; wrapper `built`; glyph count and `glyphsCount` 2 → 2 |
| 3108 | `name=fn1zz` (missing) | a null `flGlyph` rather than nothing (low confidence); no side effect | **Missed:** `None`; the legacy scan found nothing either; counts 2 → 2 |

**Reading (one run each):** `findName` returned the named glyph, and `None` for a missing name, with no crash. `isChanged` and `hasChanges` read false before and after, although `create_glyph` and the width write had just changed the font, so they may not show a change: "no side effect" rests mainly on the two counts. Not tested: letter case, a composite glyph, two fonts, a never-bridged glyph, any modern read on the returned glyph beyond `name` and `advanceWidth`, F1.

**3109, a glyph no tool had touched.** Same font, autonomous mode. The agent made `fn2a` with FontLab's Font > New Glyph by desktop control (dialog left at its defaults, Create); a screenshot showed width 333 and Encoding None. The prediction ended a turn, and the person allowed the probe.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3109 | `name=fn2a` (made in the GUI) | a non-null `flGlyph` named `fn2a`; `advanceWidth` 333, the same as the legacy width and the bridge wrapper's; no side effect | **Partly missed:** `flGlyph`, `isNull` false, name `fn2a`; `advanceWidth` 333.0 from the returned glyph and the bridge wrapper, but the legacy width was 333.3333333333333; wrapper `built`; glyph count and `glyphsCount` 3 → 3 |

**Reading (one run):** `findName` found a glyph that no Glyphbridge tool had touched. The default width of this GUI-made glyph has a fraction, which the legacy `width` keeps and `advanceWidth` does not, as with a fractional width before (AW 1449). The 333 in the screenshot was itself FontLab's rounded display, which is why the legacy part of the prediction missed. `hasChanges` read true and `isChanged` false, before and after; in 3107–3108, after changes made by script, both read false (cause not isolated).

**3110–3111, letter case and a composite.** Same font. The agent made `fn3a` and `fn3b` with Font > New Glyph > Create Blank by desktop control; both showed width 500 (Create had given `fn2a` 333.33; cause not known). `draw_polygon` drew a rectangle in `fn3a`, `add_component` placed it in `fn3b` at (20, 0), `set_glyph_width` set 520; a screenshot confirmed it. The predictions ended a turn, and the person allowed both probes.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3110 | `name=fn2A` (the glyph is `fn2a`) | nothing found (low confidence); no side effect | Held: `None`; the legacy scan found nothing either; counts 5 → 5 |
| 3111 | `name=fn3b` (a composite) | a `flGlyph` named `fn3b`; 520 from it, the legacy width and the bridge wrapper; no side effect | Held: `flGlyph`, `isNull` false, name `fn3b`; 520.0 three times; wrapper `cached`; counts 5 → 5 |

**Reading (one run each):** `findName` did not match a different letter case, and returned a composite glyph like a plain one. `fn3b` had already been bridged by the tools. Two open fonts cannot be tried through this route: it refuses unless exactly one font is open.

### GC series: 3112–3115 (2026-12-17, listener 0.251 / server 0.126, FontLab 8.9.5 in Demo mode; `glyph_count` from the font package; no File > Save stage)

Autonomous mode, the same unsaved "Unnamed Regular" as the FN series (five glyphs). `get_current_font` is a product route. The agent wrote the predictions as reply text before the calls, in the middle of a turn; the saved transcript does not hold that text, so it cannot show them.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3112 | `get_current_font`, one font open | `glyph_count` 5, source "font package", no `legacy_glyph_count` | Held |
| 3113 | `create_font`, then `get_current_font` (two fonts) | `glyph_count` 1, source "older font view", reason: exactly one font | Held: "Unnamed1 Regular", 1 |

**3114–3115, after a delete.** The agent closed the empty "Unnamed1" with Font > Close Font (no save question). The prediction ended a turn; the person clicked Yes in FontLab's delete box.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3114 | `delete_glyph("fn2a")` | deleted and confirmed after Yes | Held: 5 → 4 |
| 3115 | `get_current_font` | `glyph_count` 4, source "font package", no `legacy_glyph_count` | Held |

### RS series: 3116–3120 (2026-12-17, listener 0.252 / server 0.126, FontLab 8.9.5 in Demo mode; `/debug/tryedit` `stage=reverse` and `stage=setstart`; no File > Save stage)

Autonomous mode, the unsaved "Unnamed Regular", one master, the only font open. `create_glyph` and `draw_polygon` made `edp1a`: one closed contour (0,0), (400,0), (300,300), (50,200). The predictions ended a turn, and the person allowed both probes. 3117's prediction named the third node, which 3116's held result made (300,300).

| # | Step | Predicted | Result |
|---|---|---|---|
| 3116 | `stage=reverse&contour=0` | reversed, still starting at (0,0) (low confidence on the start); no node moved, no side effect | Held: (0,0), (50,200), (300,300), (400,0) |
| 3117 | `stage=setstart&contour=0&node=2` | same direction, starting at (300,300); no side effect | Held: (300,300), (400,0), (0,0), (50,200); returned `True` |

**Reading (one run each):** both calls did what their names say, with no crash; glyph count 5 → 5, one shape, sidebearings unchanged, synced and marked. `get_glyph_outline` then read the 3117 order, clockwise, `verified`. Not tested: curves and smooth nodes, open contours, several contours or shapes, FontLab's own start-point arrow in the glyph window, Edit > Undo.

**3118–3120, a curve and an open contour.** `draw_path` made `edp2a` (closed: (0,0), (400,0), a curve with handles (450,100), (400,250) to (300,300), then (50,200)) and `edp2b` (open: (500,0), (800,0), a curve with handles (900,50), (950,200) to (900,300)). The predictions ended a turn, and the person allowed the three probes. `c` marks a handle.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3118 | `edp2a`, `stage=setstart&node=4` | same direction: (300,300), (50,200), (0,0), (400,0), c(450,100), c(400,250) | Held; returned `True` |
| 3119 | `edp2a`, `stage=reverse` | start kept: (300,300), c(400,250), c(450,100), (400,0), (0,0), (50,200) | Held |
| 3120 | `edp2b`, `stage=reverse` | the ends swap: (900,300), c(950,200), c(900,50), (800,0), (500,0) | Held; still open |

**Reading (one run each):** handles stayed with their segment, and reversing an open contour swapped its ends. No node moved, no side effect, glyph count 7 → 7. `setstart` on an open contour cannot be tried through this probe, which refuses it. Not tested: smooth nodes, several contours or shapes, quadratic outlines, Edit > Undo.

### RV series: 3121–3126 (2026-12-17, listener 0.253 / server 0.127, FontLab 8.9.5 in Demo mode; `reverse_contours` and `set_start_point` as a script, not in an AI app; no File > Save stage)

The same unsaved "Unnamed Regular", one master. `edp3a`: a rectangle (500 × 400) and a triangle in one shape. `edp3b`: a circle of four smooth nodes, 12 nodes. The predictions ended a turn, and the person said to run the checks.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3121 | `reverse_contours` on both contours of `edp3a` | each keeps its start and runs the other way; `verified` | Held |
| 3122 | `set_start_point` on `edp3b`, node 6, (0,200) | (0,200) first, the order kept, smooth flags kept; `verified` | Held; `old_start_nodes` node 6 |
| 3123 | `set_start_point` on the open contour of `edp2b` | refused, nothing changed | Held |
| 3124 | `reverse_contours` on `fn3b` (one component) | refused, nothing changed | Held |

**Found (3123, 3124):** both refusals said "nothing was …" twice. Fixed in listener 0.254 / server 0.128; the two calls run again as a script (no prediction stated) said it once. Not tested: the tools from an AI app, FontLab's start-point arrow, Edit > Undo, a several-shapes refusal live, a font with several masters.

**3125–3126, from Claude Code.** After the person restarted Claude Desktop (server 0.128, listener 0.254), the same glyphs, read with `get_glyph_outline` first. The predictions ended a turn, and the person said to run both.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3125 | `reverse_contours` on both contours of `edp3a` | back to the drawn order: (0,0), (500,0), (500,400), (0,400) and (100,100), (150,300), (300,150) | Held, `verified` |
| 3126 | `set_start_point` on `edp3b`, node 6 (the one `old_start_nodes` named in 3122) | (400,200) first again, smooth flags kept | Held, `verified` |

**Reading (one run each):** both tools work from Claude Code, and each took its earlier change back. FontLab's window was not looked at.

### NI series: 3127 on (2026-12-23, FontLab 8.9.5 in Demo mode; inserting and removing nodes, research; no File > Save stage)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3127 | `/debug/classdir` with `members=`, seven requests: `flContour` and `flNode`, names and docstrings only (listener 0.254) | stated in the middle of a turn, for the first request only: its seven members exist; no wording predicted | They exist; the signatures are in [topics/geometry.md](topics/geometry.md) |

**Round A, 3128–3132 (listener 0.255, autonomous mode, `/debug/tryedit`).** `create_font` made "Unnamed Regular", the only font open, Encoding None (screenshot). `draw_path` drew `edp4a`, `edp4b`, `edp4c`: (0,0), (400,0), a curve with handles (440,80), (440,240) to (400,320), (0,320); and `edp4d`: (0,0), (400,0), a curve with handles (450,100), (400,250) to (300,300), (50,200). The predictions ended a turn, and the person said to run the round. `c` marks a handle, `s` a smooth node.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3128 | `edp4a`, `stage=tmap&node=0` | `t` 0, 1, 2, 3, range 0 to 4 (low confidence); nearest to (200,0) `t` 0.5, distance 0; nothing changes | Held, but the nearest point is approximate: `t` 0.4999985, distance 0.0006. `convertTtoEx` gave 0, 1, 4, 5, the node indexes |
| 3129 | `edp4a`, insert at `t` 0.5 (bottom edge) | (200,0), node 1, not smooth; 7 nodes; exact | Held |
| 3130 | `edp4b`, insert at `t` 1.5 (curve) | c(420,40), c(430,100), s(430,160), c(430,220), c(420,280); 9 nodes; exact | Held |
| 3131 | `edp4c`, insert at `t` 3.5 (closing edge) | (0,160), last in the order (low confidence); 7 nodes; exact | Held |
| 3132 | `edp4d`, insert at `t` 1.5; the exact split: c(425,50), c(425,112.5), (406.25,168.75), c(387.5,225), c(350,275) | 9 nodes; no prediction on rounding | Whole units: c(425,50), c(425,113), s(406,169), c(387,225), c(350,275) |

**Reading (one run each):** `insertNodeTo(t)` splits the segment at `t` and keeps every old node; no side effect, glyph count 5, each synced and marked. `get_glyph_outline` read `edp4b` and `edp4d` `verified`; the grid showed the shapes unchanged (screenshot). In 3132, 112.5 went up and 387.5 down: this fits rounding each handle's offset from its node (written after the run), but both are exact halves, so a run with no halves must decide it. Not tested: open contours, several contours or shapes, smooth neighbours, Edit > Undo.

**Round B, 3133–3136 (the same font, after a `/restart` of 0.255).** `edp5a`, `edp5b`, `edp5c`: (0,0), (400,0), (400,300), (200,400), (0,300). `edp4e`: (0,0), (400,0), a curve with handles (440,91), (401,246) to (300,300), (50,200). The predictions ended a turn, and the person said to run the round.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3133 | `edp5a`, `stage=removenode&node=3` | (200,400) gone, the other four unchanged, same order | Held |
| 3134 | `edp5b`, `stage=removebetween&node=3` | the same result, both end corners kept (low confidence) | Held ("straight segment") |
| 3135 | `edp5c`, `stage=removenode&node=0` | (0,0) gone; the contour starts at (400,0), four corners | Held |
| 3136 | `edp4e`, insert at `t` 1.3; the exact split: c(412,27.3), c(416.89,60.36), (415.129,94.725), c(411.02,174.91), c(370.7,262.2) | (415,95); the handle before it (417,61) if a handle's offset from its node is rounded, (417,60) if each point by itself; outcome "other" | c(412,28), c(417,61), s(415,95), c(411,175), c(371,262); "other". Held for what was named, **but the rule behind it gives (412,27) for the first handle: not as that rule says** |

**Reading (one run each):** both removals took the one corner away and nothing else; `get_glyph_outline` read all four glyphs `verified`; the grid showed the new shapes (screenshot). Rounding: "offset from its node" fits 3132 but not 3136. A chain fits every coordinate of both: the new node is rounded, and going outward each handle takes over the rounding shift of the point before it, a half going to the even number (fitted after the runs, so not yet a fact). 3136 was not marked as a change, since the probe did not confirm it. Not tested: removals beside a curve, open contours, several contours or shapes, Edit > Undo.

**Round C, 3137–3142 (the same font and listener run).** `edp6a` and `edp6b`: a circle of 4 smooth points (400,200), (200,400), (0,200), (200,0), handles 110 long. `edp6c`: the outline of `edp4a`; `edp6d`: the same, open. `edp6e`: (0,0), (400,0), a curve with handles (447,99), (401,241) to (300,300), (50,200). The predictions for 3137–3141 ended a turn, and the person said to run the round. 3141 and 3142 ran by desktop control (full-screen control approved by the person); 3142 was added during the round, its prediction written in the middle of the turn before the key press.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3137 | `edp6a`, `stage=removebetween&node=3` (the top point) | a straight edge from (400,200) to (0,200), 7 nodes | Held; both ends still read smooth |
| 3138 | `edp6c`, `stage=removebetween&node=1` (between a line and a curve) | a straight edge from (0,0) to (400,320), 3 corners | Held |
| 3139 | `edp6d`, insert at `t` 1.5 | s(430,160), 9 nodes, still open; exact | Held |
| 3140 | `edp6e`, insert at `t` 1.7; the exact split: c(432.9,69.3), c(420.23,159.67), (375.024,227.892), c(355.65,257.13), c(330.3,282.3) | (375,228); outer handles (433,70), (331,282) by the chain rule, (433,69), (330,282) by the older ones | c(433,69), c(420,160), s(375,228), c(356,257), c(330,282): **the chain rule is wrong** |
| 3141 | `edp6b`, the top point selected in FontLab's glyph window, Delete key | a curve stays between (400,200) and (0,200) | **Not as predicted:** the contour was cut open there, 13 nodes, both ends at (200,400) not smooth; Edit > Undo ("Remove Selected Items") brought the circle back, 12 nodes |
| 3142 | the same point, Backspace key | closed; a curve with two handles between (400,200) and (0,200); 10 nodes | The curve held, **the count was wrong:** 9 nodes, c(400,463), c(0,463); the top now at 397.25 |

**Reading (one run each):** `removeNodesBetween` drops the handles with the node and leaves a straight edge; FontLab's Backspace keeps a curve in its place; Delete cuts the contour. A first Backspace did nothing while the menu bar held the focus after a look at the Edit menu; a click in the drawing area and a new selection cured it. `get_glyph_outline` read all five glyphs `verified`. Rounding of an insert: rounding each point by itself fits 3140 but not 3132 or 3136; no rule tried fits all three ([WATCH-POINTS.md](WATCH-POINTS.md)). Not tested: Backspace between a line and a curve, how FontLab finds the new handles, an API call that does the same, several contours or shapes, Edit > Undo of the API calls.

**Round D, 3143–3149 (listener 0.256, the same font).** Drawn by the server's own tools run as a script: `edp7a`, `edp7f`, `edp7g` the circle of `edp6a`; `edp7b`, `edp7c` an arch: (0,-100), (450,-100), (450,0), a curve with handles (450,150), (290,255) to s(200,240), a curve with handles (80,220), (0,120) to (0,0); `edp7d`, `edp7e` the outline of `edp4a`. The predictions ended a turn, and the person said to run the round. 3146 and 3147 ran by desktop control (approved by the person), before 3148.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3143 | `edp7a`, `stage=removekeep&node=3`, handles (400,463), (0,463) | the 9 nodes of 3142 | Held, node for node |
| 3144 | `edp7b`, `removekeep&node=5`, handles (450,292), (0,333) | those handles, 6 nodes | Held |
| 3145 | `edp7e`, `removekeep&node=1`, handles (300,0), (440,240) | those handles, 5 nodes | Held |
| 3146 | `edp7c`, the smooth point (200,240), Backspace in FontLab's glyph window | handles within 3 units of (450,292) and (0,333) | **Not as predicted:** c(450,297), c(0,328), 5 units off each |
| 3147 | `edp7d`, the corner (400,0) between a line and a curve, Backspace | one curve stays | **Not as predicted:** a straight edge from (0,0) to (400,320), 3 corners, as `removeNodesBetween` left in 3138 |
| 3148 | `edp7f`, `removeraw&node=3&how=at` | four handles in a row (low confidence) | Held: 11 nodes; not marked |
| 3149 | `edp7g`, the same with `how=one` | the same (low confidence) | Held |

**Reading (one run each):** moving the two outer handles and then removing what lies between them gives exactly the curve asked for. `removeAt` and `removeOne` beside a curve leave a malformed contour and are not usable there. Backspace keeps a curve at a smooth point between two curves (3142, 3146) and leaves a straight edge at a corner between a line and a curve (3147); which of the two differences decides is open. Its handles: Schneider's least-squares fit (end tangents kept, points even in `t` on each old segment, first parameters by chord length, 3 refinements by Newton) gives 263.3, 263.3 and 297.3, 328.0; found after the runs among 220 variants, so not yet a fact. `get_glyph_outline` read `edp7c` and `edp7d` `verified`.

**Round E, 3150–3152 (the same font; Backspace in FontLab's glyph window by desktop control, approved by the person; no probe).** Drawn by the server's tools as a script. `edp8a`: (0,0), (500,0), (500,100), a curve with handles (500,260), (420,360) to s(300,380), a curve with handles (150,405), (20,300) to (0,150); `edp8b`: the same with handles (380,300) and (200,420) beside (300,380), a corner; `edp8c`: (0,0), (400,0), a line to s(400,200), a curve with handles (400,310), (310,400) to (200,400), (0,400). The predictions ended a turn, and the person said to run the round.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3150 | `edp8a`, the smooth point (300,380) | a curve, handles (500,471), (43,469), each within 1 unit | The curve held; **the handles not:** c(500,482), c(41,458) |
| 3151 | `edp8b`, the corner (300,380) between two curves | a straight edge if the corner decides (low confidence), else a curve near (500,400), (48,507) | **A curve:** c(500,403), c(47,505) |
| 3152 | `edp8c`, the smooth point (400,200) between a line and a curve | a curve if the corner decides (low confidence), near (400,155), (431,400); else a straight edge | A curve: c(400,152), c(432,400) |

**Reading (one run each):** neither the corner nor the line alone decides. Backspace kept a curve at a smooth point between two curves (3142, 3146, 3150), at a corner between two curves (3151) and at a smooth point between a line and a curve (3152); it left a straight edge only at a corner between a line and a curve (3147). The Schneider variant with 3 refinements is dropped (3150: 11 units off). Computed afterwards: a converged least-squares fit with the end directions kept has the same or a smaller mean gap to the old outline than FontLab's curve in all five cases (circle 1.88 and 1.88 units, arch 3.87 against 3.93, 3150 0.36 against 0.38, 3151 8.38 against 8.44, 3152 2.58 against 2.83), with handles up to 40 units from FontLab's (3152); no variant tried reproduces FontLab's handles in all five. In the grid the two malformed contours of 3148 and 3149 are not drawn (screenshot). `get_glyph_outline` read all three glyphs `verified`.

**The two tools, 3153–3162 (listener 0.257 / server 0.129, the same font, autonomous mode).** Server 0.129's own tools run as a script; each glyph read with `get_glyph_outline` first. New glyphs: `edp9a`, `edp9e` the outline of `edp4a`; `edp9b` of `edp4e`; `edp9c`, `edp9i` the circle; `edp9d` the arch of `edp7b`; `edp9f`: (0,0), (400,0), (400,400), (200,400), a curve with handles (90,400), (0,310) to s(0,200); `edp9g`: (0,0), (300,0), (300,300), a curve with handles (200,400), (100,400) to (0,300); `edp9h` of `edp5a`. The predictions were written in the middle of a turn, before the one script that made all ten calls; the saved transcript holds them.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3153 | `insert_nodes`, `edp9a`, nodes 0, 1 and 5 in one call | (200,0), s(430,160), (0,160); 11 nodes | Held |
| 3154 | `insert_nodes`, `edp9b`, node 1, fraction 0.3 | the nodes of 3136 | Held |
| 3155 | `remove_nodes`, `edp9c`, the top point | c(400,463), c(0,463); gap 2.78 | Held |
| 3156 | `remove_nodes`, `edp9d`, the smooth point | c(450,292), c(0,333); gap 6.88 | Held |
| 3157 | `remove_nodes`, `edp9e`, the corner (400,0), line and curve | a line; 3 nodes | Held |
| 3158 | `remove_nodes`, `edp9f`, the smooth last point, curve and closing line | c(-43,400), c(0,112); gap 4.31 | Held |
| 3159 | `remove_nodes`, `edp9g`, the last corner, curve and closing line | a line; 3 nodes (low confidence: `removeNodesBetween` across the start point, not tried before) | Held |
| 3160 | `remove_nodes`, `edp9h`, corners 1 and 3 in one call | (0,0), (400,300), (0,300) | Held |
| 3161 | `remove_nodes`, `edp9i`, a position one unit off | refused, nothing changed | Held |
| 3162 | `remove_nodes`, `edp9i`, the start point beside curves | refused, naming `set_start_point` | Held |

**Reading (one run each):** every accepted call `verified` and synced, FontLab's sidebearings current at once, `get_glyph_outline` `verified` on each; the grid shows the shapes (screenshot). Not tested: the tools from an AI app, several contours, an open contour through the tools, a real letter, Edit > Undo, FontLab's save question after them.

**3163–3166, from Claude Code.** After the person restarted Claude Desktop (server 0.129, listener 0.257), the same font. `edp10a`: the circle of `edp6a` and a square counter (100,100), (100,300), (300,300), (300,100), read with `get_glyph_outline` first; `edp6d` as 3139 left it (its numbers taken from that record). The predictions were written in the middle of a turn, before the calls.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3163 | `insert_nodes`, `edp10a`, the circle's closing curve and the counter's first line in one call | s(341,59), 15 nodes, handles within a unit of (255,0), (305,22.5), (377.5,95), (400,145); (100,200), not smooth, 5 nodes | Held: c(255,0), c(305,23), c(377,95), c(400,145) |
| 3164 | `remove_nodes`, `edp10a`, the circle's top point and (100,200) in one call | c(400,463), c(0,463), gap 2.78, 12 nodes; a line, gap 0, 4 nodes | Held |
| 3165 | the call of 3164 again | refused, nothing changed | Held: node counts 12 and 4, not 15 and 5 |
| 3166 | `remove_nodes`, `edp6d` (open), the point of 3139 | c(440,80), c(440,240), 6 nodes, gap 0, still open | Held, but the gap read 0.01 |

**Reading (one run each):** both tools work from Claude Code, on two contours in one call and on an open contour; every accepted call `verified` and synced. `get_glyph_outline` read `edp10a` `verified` at the end; it was below the visible part of the grid, so not seen on screen. Not tested: a real letter, other AI apps, Edit > Undo, FontLab's save question.

**3167–3174, a real letter: the `a` of Frank Ruhl Hofshi Regular** (a copy of the installed OTF, cubic, one master, opened by desktop control beside the test font; 55 nodes on two contours, read `verified`; through Claude Code, server 0.129). Contour 0 is the outer outline, contour 1 the bowl. The predictions were computed from the read with the listener's own code and written in the middle of a turn, before the calls.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3167 | `insert_nodes`, three at once: the stem at 0.4, the top-left curve and the bowl at 0.5 (listener 0.257) | (408,197); s(120,441); s(160,60); 49 and 13 nodes | Held |
| 3168 | `remove_nodes`, those three | the line back; each curve's handles within 2 units of the font's own, gaps under 1 | Removed, gaps 0.65 and 0.23, but **the handles not:** (175,478), (76,446) for the font's (133,478), (76,418); (171,43), (140,62) for (168,43), (140,66) |
| 3169 | listener 0.258; `move_nodes`, those four handles back | the font's own `a` | Held |
| 3170 | `insert_nodes`, the two curves again | as 3167 | Held |
| 3171 | `remove_nodes`, both | (137,478), (76,423), gap 0.14; (197,43), (140,45), gap 0.25 | Held |
| 3172 | `remove_nodes`, s(408,102), the tail into the stem | (400,34), (408,57), gap 0.89 | Held |
| 3173 | `remove_nodes`, s(260,478), the top | within 8 units of (408,561), (76,490), gap about 4.7 | Held: (408,560), (76,491), gap 4.85 |
| 3174 | FontLab's Edit menu with the glyph open | Undo does not bring the node back (low confidence) | Undo and Redo greyed out |

**Reading (one run each):** both tools work on a real letter; every accepted call `verified` and synced; the glyph window showed a clean `a` (screenshot). 3168 found a weakness of 0.257's fit, not of FontLab: it crept and stopped at its limit of 400 rounds (20,000 rounds came to (137,478), (76,423)). While its replacement was tested, random shapes showed a worse fault, in 0.257 too: a handle could end thousands of units away with a small `largest_gap`, which was measured from the old outline only. Both fixed in 0.258 ([CHANGELOG.md](CHANGELOG.md)). Not tested: other letters, a font with kerned accents built from components, the save question.

**3175, FontLab's save question.** The copy of Frank Ruhl Hofshi, changed only by the calls of 3167–3173 (inserts, removals and one `move_nodes`), closed with the X of its tab (desktop control). Predicted in the middle of the turn, before the click: FontLab asks. Result: held, "Save changes to "Frank Ruhl Hofshi" before closing?"; answered Don't Save. One run; no single kind of edit alone.

### LC series: 3176 on (2026-12-23, FontLab 8.9.5 in Demo mode; line and curve, the smooth flag, research; no File > Save stage)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3176 | `/debug/classdir` with `members=`, two requests: 12 members of `flNode`, 6 of `flContour`, names and docstrings only (listener 0.258) | none stated | `bool convertToCurve([bool smooth = false])`, `bool convertToLine()`, `bool canBeSmooth()`, `smooth` "The smooth flag", `updateSmooth([bool extended_neibh=true])` |
| 3177 | `edp11a`, `tocurve&node=1` (the bottom line) | handles (132,0), (268,0); the shape stays | Held |
| 3178 | `edp11b`, `tocurve&node=0` (the closing line) | handles (0,214), (0,106), last in the node list | Held |
| 3179 | `edp11c`, `toline&node=4` (the curve) | both handles gone, 4 corners (medium confidence) | Held; returned True |
| 3180 | `edp11d`, a circle, `toline&node=0` (the closing curve) | both handles gone, 10 nodes; both ends still read smooth (low confidence) | The nodes held; **the flags not as predicted:** FontLab turned both ends into corners |
| 3181 | `edp11e`, `setsmooth&node=5&value=yes`, a corner between two curves | the handles come into line; none stated on which moves | Both turned, lengths kept: (380,300) to (394,317), (200,420) to (210,440) |
| 3182 | `edp11f`, `setsmooth&node=1&value=yes`, a corner between a line and a curve | the handle (440,80) turns to about (489,0) | Held: (489,0) |
| 3183 | `edp11g`, a circle, `setsmooth&node=3&value=no` | only the flag changes | Held |
| 3184 | `edp11h`, `setsmooth&node=1&value=yes`, a corner between two lines | none; FontLab may ignore it | Ignored without an error: the flag stayed off, nothing moved |

**Reading (Round F, one run each; listener 0.259; gated, run with the user's go-ahead; predictions in chat before the calls):** the three calls work inside a glyph, FontLab did not crash, and no node moved but the handles beside the smoothed node. `get_glyph_outline` read the same nodes each time. The runner stopped after 3180 (the two flags) and after 3184 (the flag not set); neither was an error or a move, so the round went on after 3180. `canBeSmooth()` read false before 3181, 3182 and 3184 and true before 3183, so it does not say whether the flag can be set. In 3181 the new direction is that of the line through the two old handles, (394.14,317.24) and (210.39,439.74) before rounding; the angle halfway between them would give (394,318), (210,439). Found after the run: a watch point, not a fact. After 3181 and 3182 FontLab's ink box or ink width stayed at the old shape, also in a second read minutes later (`edp11e` after it had been shown in the glyph window). Screenshots: `edp11e` in the glyph window and the font grid as the nodes say. Not tested: a line made from a curve whose ends lie in line with it, open contours, a smooth node next to the converted segment on a line, several shapes, masters, a real letter.

**The two tools, 3185–3195 (listener 0.260, server 0.131 run as a script; the same disposable font).** Predictions in chat in the middle of the turn, before the calls.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3185 | `convert_segments`, `edp12a` (a D), all four segments in one call | 10 nodes; handles at 132 / 268 on both edges and at (0,214), (0,106); the right side a line, gap 30 | Held |
| 3186 | `convert_segments`, `edp12b` (a circle), the curve from node 3 to a line | 10 nodes; `no_longer_smooth` names (200,400), (0,200) | Held |
| 3187 | the same taken back as `undo_note` says: a curve, `move_nodes`, `set_smooth` | the first circle exactly | Held |
| 3188 | `convert_segments`, `edp12c`, a straight curve that runs on from a line through a smooth node, to a line | gap 0; the smooth node becomes a corner (low confidence) | Held |
| 3189 | `convert_segments`, `edp12d`, a line ending in a smooth node, to a curve | handles (66,0), (134,0); the node stays smooth | Held |
| 3190 | `set_smooth`, `edp12e`, a corner at (300,300) with handles (360,240) and (100,340) | (379,270), (110,373), from the line through both handles; the halfway angle would give about (375,260), (120,396) | Held |
| 3191 | `set_smooth`, `edp12f` (a D), both ends of the curve in one call | (489,0), (489,320) | Held |
| 3192 | `set_smooth`, `edp12g`, a corner of a rectangle | refused, nothing changes | Held |
| 3193 | `edp12h` (open): `set_smooth` at node 1, then the last line to a curve | (489,0); handles (268,320), (132,320); still open | Held |
| 3194 | 3190 taken back as `undo_note` says: a corner, then `move_nodes` | the first `edp12e` exactly | Held |
| 3195 | `convert_segments`, `edp12i`, the line (0,0) to (301,407) | handles (99,134), (202,273) | Held |

**Reading:** both tools work on simple shapes, every accepted call `verified` and synced. 3190 settles which way FontLab turns two handles: along the line through both. After `set_smooth` the re-read by `get_glyph_outline` was `unverified` where the box grew (3190, 3191, 3193), FontLab's ink box lagging; the next `convert_segments` on `edp12h` brought it up to date (3193), and so did `move_nodes` on `edp12e` (3194). Not tested: an AI app, a real letter, two contours in one call (stub only), several shapes, masters, quadratic points (refused).

**3196–3202, a real letter: the `a` of Frank Ruhl Hofshi Regular** (a fresh copy of the installed OTF, as in 3167; 55 nodes, read `verified`; from Claude Code, server 0.131, listener 0.260). Predictions in chat in the middle of the turn, before the calls; the gaps computed with the listener's own code.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3196 | `convert_segments`, the stem edge (contour 0 node 6) and the bowl's straight edge (contour 1 node 3) to curves in one call | (408,180), (408,261); (324,198), (324,141); 47 and 12 nodes; the stem's ends stay smooth | Held |
| 3197 | the same two back to lines | the same lines; the stem's two smooth ends become corners (low confidence) | The lines came back, but **the ends stayed smooth**: the font's own `a` at once |
| 3198 | `set_smooth` on those ends | only if 3197 made them corners | Not needed, not run |
| 3199 | `set_smooth`, two corners in one call: node 0 (line and curve), node 38 (two curves) | (469,50), gap about 4.4; (270,76), (378,32), gap about 27 | Held: gaps 4.39 and 27.25 |
| 3200 | taken back as `undo_note` says | the font's own `a` | Held |
| 3201 | `convert_segments`, the top-left curve (node 10) to a line | gap 44.73, both ends corners, 43 nodes | Held |
| 3202 | the copy closed with the X of its tab | FontLab asks whether to save | Held; answered Don't Save |

**Reading (one run each):** both tools work from Claude Code on a real letter, on two contours in one call; every call `verified` and synced, FontLab's sidebearings current each time (the glyph's box did not change). `convertToLine()` keeps a smooth end where the line runs straight on into a curve (3197) and makes it a corner where the line meets a curve at an angle (3180, 3186, 3201) or another line (3188). The glyph window showed the state of 3201 as the nodes say. Not tested: other AI apps, several shapes, masters, quadratic points (refused).

### RO series: 3203 on (2026-12-23, FontLab 8.9.5 in Demo mode; replacing an outline, research; no File > Save stage)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3203 | `/debug/classdir`: public names of `flShapeData`, `flShape`, `flContour`, `flLayer`, and docstrings of about 45 members (listener 0.260; nothing called) | none stated | `flContour.assign(flContour \| fgContour \| list(flNode))`, `clearNodes()`, `takeNodes()`, `append(list(flNode) \| flContour)`; `flShapeData.clearContours()`, `assignContours(list(flContour))` giving a map, `sortContours(bool)`; no call by name that inserts a contour at an index |
| 3204 | `edp13a` (a D), `assign&contour=0&kind=square` | the 4 corners of the square, nothing of the old shape left (medium confidence) | Held; returned None |
| 3205 | `edp13b` (a D and a triangle), `assign&contour=0&kind=cubic` | the circle first, 12 nodes, 4 smooth; the triangle second, unchanged | Held |
| 3206 | `edp13c` (the same two), `assign&contour=0&kind=open` | the contour becomes open (low confidence; it may stay closed) | It reads open, but with **a fifth node on top of the first**: (105,104), c(105,280), c(398,255), (398,104), (105,104) |
| 3207 | `edp13d` (a circle), `assign&contour=0&kind=square` | 4 corners, no smooth marks or handles left over | Held |
| 3208 | `edp13e` (a D and a triangle), `swap&contour=0&kind=cubic` | the triangle first, the circle last | Held |
| 3209 | `edp13f` (a D), `swap&contour=0&kind=square` | only the square, in the same single shape | Held: 1 shape |
| 3210 | `move_nodes` on the assigned circle of `edp13b`, (800,355) to (800,365) | `verified`, nothing else moves | Held |

**Reading (Round G, one run each; listener 0.261; 3204–3209 gated, run with the user's go-ahead; predictions in chat before the calls, 3210's in the middle of the turn):** `contour.assign(<a new contour>)` gives a contour a new outline and keeps its place; the other contour stayed as it was, FontLab did not crash, and the nodes read the same in later requests, after the probe's own contour was gone. Assigned to a closed contour, an open outline leaves the old closing edge as a drawn line with an extra last node (glyph window: the arch with a line under it, unfilled). Adding, then removing in one request works; the new contour comes last. The runner stopped after 3206, whose outline differed from the expected one; no stated stop condition applied, so the round went on. The sidebearings lagged after 3204–3207; `edp13a` caught up by itself, `edp13b` was current after 3210. Not tested: a closed outline assigned to an open contour, `closed` set by hand, several new contours, several shapes, masters, a real letter.

**The tool `replace_contours`, 3211–3219 (listener 0.262, server 0.132 run as a script).** Predictions in chat in the middle of the turn, before the calls. 3211–3216 on the disposable font, 3217–3219 on the `a` of a fresh copy of Frank Ruhl Hofshi Regular (45 and 10 nodes).

| # | Step | Predicted | Result |
|---|---|---|---|
| 3211 | `edp14a` (a D and a clockwise triangle), contour 0 becomes a circle | the circle first, 12 nodes, 4 smooth; the triangle unchanged; `direction_changed` empty | Held |
| 3212 | `undo_contours` sent back | exactly the first outline | Held |
| 3213 | both contours in one call, the second drawn the other way round | both as asked; `direction_changed` names contour 1 | Held |
| 3214 | `edp14b` (open), another open outline | 3 points, open, no extra node (medium confidence) | Held |
| 3215 | the same contour, a closed outline | refused, nothing changes | Held |
| 3216 | 3214 taken back | exactly the first open outline | Held |
| 3217 | the bowl of the `a` becomes a clockwise rectangle | 4 points; contour 0 unchanged; no direction change | Held; the glyph window shows the `a` with a square, open counter |
| 3218 | `undo_contours` sent back | the font's own `a` | Held |
| 3219 | both contours redrawn in one call, then both taken back | the font's own `a` | Held |

**Reading (one run each):** the tool works on closed and open contours, on one or both contours of a glyph, and its way back is exact. FontLab's sidebearings lagged whenever the box changed. **How often a contour would be refused as "could not be put back exactly":** read only, the listener's own rule over A–Z and a–z of that font: 0 of 71 contours (guessed beforehand: under 5 %). The copy was closed with Don't Save. Not tested: several shapes, masters, a font with sloppy smooth points.

**3220–3221, from Claude Code (server 0.132).** Predicted in the middle of the turn, before the calls. 3220: contour 1 of `edp14a` (a triangle) becomes a clockwise circle; predicted 12 nodes, 4 smooth, the rectangle unchanged, `direction_changed` [1], sidebearings current: held. 3221: its `undo_contours` sent back as received; predicted the triangle exactly and `direction_changed` [1]: held. Not tried from another AI app.

### SV series: 3222 on (2026-12-23, FontLab 8.9.5 in Demo mode; several shapes and components in the seven newer edit tools; no File > Save stage)

**Round H, 3222–3229 (listener 0.263, `/debug/tryedit&shape=I`, gated, run with the user's go-ahead; predictions in chat before the calls).** Each glyph holds a triangle and a D (`edp15d`: a circle) in one plain shape and the component `edp15s` at (600,100), first in `a`, `c`, `e`, `g`, last in `b`, `d`, `f`, `h`; every call on the larger contour. Predicted for all: the triangle, the component's offset and the source unchanged.

| # | Glyph, call | Predicted | Result |
|---|---|---|---|
| 3222 | `edp15a`, `reverse` | reversed, the start kept | Held |
| 3223 | `edp15b`, `setstart&node=4` | starts at (400,320) | Held |
| 3224 | `edp15c`, `insertnode&node=1&t=1.5` | s(430,160), handles (420,40), (430,100), (430,220), (420,280) | Held |
| 3225 | `edp15d`, `removekeep&node=3` | 9 nodes, handles (400,463), (0,463) | Held |
| 3226 | `edp15e`, `tocurve&node=1` | handles (132,0), (268,0) | Held |
| 3227 | `edp15f`, `toline&node=4` | 4 corners | Held |
| 3228 | `edp15g`, `setsmooth&node=1&value=yes` | handle (489,0) | Held |
| 3229 | `edp15h`, `assign&kind=cubic` | 12 nodes, 4 smooth | Held |

`get_glyph_outline` read the same nodes; `edp15h` `unverified`, FontLab's box lagging.

**The tools, 3230–3238 (listener 0.264, server 0.133 run as a script; predictions in the middle of the turn, before the calls).** `edp16a`: the component first; `edp16b`: last; `edp16c`: two plain elements, the second a rectangle (647,60)–(849,261) drawn by the agent in FontLab (Element > New > Element, greyed out until the canvas is clicked). Each pair must end at the first outline.

| # | Calls | Predicted | Result |
|---|---|---|---|
| 3230 | `insert_nodes`, two at once; `remove_nodes`, both | s(430,160), (0,160), 10 nodes; the first outline | Held on `a`, `b` |
| 3231 | `set_smooth`; back with `set_smooth`, `move_nodes` | (489,0); the first outline | Held on `a`, `b` |
| 3232 | `convert_segments`, two at once; back | handles at 132 / 268, the side straight; the first outline | Held on `a`, `b` |
| 3233 | `reverse_contours` on two contours, twice | reversed; the first outline | Held on `a`, `b` |
| 3234 | `set_start_point`; back | starts at (400,320); the first outline | Held on `a`, `b` |
| 3235 | `replace_contours` on two contours; `undo_contours` | as asked; the first outline | Held on `a`, `b` |
| 3236 | each of the seven tools on the component's contour | refused, naming `edp15s`; nothing changes | Held on `a`, `b` |
| 3237 | 3230–3235 on `edp16c`, 3233 and 3235 across both elements | the same | Held |
| 3238 | `convert_segments`, one line in each element; back | both; the first outline | Held |

**Reading (one run each):** the seven tools edit a plain shape beside a component, before or after it, and either of two plain shapes, across both in one call; every accepted call `verified` with the other shapes, the offset and the source unchanged. After a last `set_smooth` the glyph window drew the new outline at once but the grey fill still with the old curve. Not tested: a real font's glyph, more than two shapes, a component of a component.

**3239–3241, from Claude Code (server 0.133), `edp16a`.** Predicted in the middle of the turn, before the calls. 3239: `replace_contours`, the triangle (contour 1) becomes a clockwise square; predicted 4 points, `direction_changed` empty, the other shapes and the sources unchanged: held. 3240: its `undo_contours` sent back; predicted the triangle exactly: held. 3241: `set_smooth` on the component's contour 0; predicted refused, naming `edp15s`: held. The other five tools and other AI apps not tried this way.

### FN2 series: 3242–3255 (2026-12-23, listener 0.265 / server 0.133, FontLab 8.9.5 in Demo mode; `flPackage.findName` through `/debug/tryfindname`; no File > Save stage)

Goal 6: could `findName` stand in for the glyph scan and the bridge? Autonomous mode; the predictions ended a turn, and the person allowed the probes. 3242–3252 on the disposable font of the SV series, the only font open; `fn4a` (a curve and a triangular counter, width 480) and `fn4b` (its composite, moved by 30, width 520) made through Claude Code; then `/restart` emptied the listener's wrapper cache.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3242 | `fn4a`, `reads=outline` | 2 contours, 9 nodes, 480, the same outline as the bridge's | Held; no side effect |
| 3243 | `fn4b`, the same | 2 contours, 9 nodes, 520, the same outline as the bridge's | Held |
| 3244–3246 | `fn4a` three times, `control=no` | `refCnt` stays the same (low confidence) | **Missed:** 9, 10, 11 |
| 3247–3249 | control: `/debug/buildglyph?reads=none` three times | rises by about 3 each time | Rose, but **by 1**: 12, 13, 14 |
| 3250 | `fn5a`, two Power Brush elements drawn by desktop control, `control=no` | many nodes, some with fractions | Held: 38 nodes, 8 with fractions |
| 3251 | `create_glyph`, then the same read | unchanged | Held: 38 nodes, 8 with fractions |
| 3252 | control: `/glyph/outline?modern=no` on `fn5a`, a glyph created, the same read | flattened, no fractions | Held: 38 nodes, 0 with fractions |
| 3253 | two new unsaved fonts (three open), each with a glyph `fn6a`, 410 and 620 wide; the second in front; `fonts=several` | 620, the package in front | Held; the bridge the same |
| 3254 | the first of them in front, `get_glyph_width` | 410; 620 if the wrapper cache mixes the fonts up | 410 |
| 3255 | `findName` there | 410, the package in front | Held; the bridge the same, from the cache |

**Reading (one run each):** the glyph `findName` returns can be read like the bridge's, outline included, without the bridge, and that read did not arm a Power Brush glyph for the next `font.update()`. With three fonts open it came from the package in front. **It leaves one native reference behind per call, as the bridge does,** so it is no cure for the leak. The glyph and package ids came from one running series (package 4229 with glyph 4230, package 4233 with glyph 4234), so the two `fn6a` did not meet in the wrapper cache, although both fonts have an empty path. Not tested: a write to the returned glyph, several masters, how long the call takes against the scan in a large font, macOS, a brush glyph armed by GUI work.

### FI series: 3256–3260 (2026-12-23, listener 0.266 / server 0.133, FontLab 8.9.5 in Demo mode; the legacy `fgFont.id` through `/debug/tryfontid`; no File > Save stage)

Can the font package be matched to the font in front when several unsaved fonts are open? The three unsaved fonts of the FN2 series, one master each; windows switched by desktop control. The predictions ended a turn, and the person allowed the probe.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3256 | "Unnamed1" in front | `font.id` and the package's `fgId` both 4229 (medium confidence) | Held |
| 3257 | "Unnamed2" in front | both 4233 | Held |
| 3258 | "Unnamed" in front (run before 3257) | both 5 | Held |
| 3259 | Font Info of "Unnamed2": Family name typed as "Fn Renamed", OK; the probe | legacy family "Unnamed2", `tfn` "Fn Renamed", the ids still equal | Held; `ffn` stayed "Unnamed2 Regular"; the FONTS panel showed "Fn Renamed", the tab "Unnamed2 Regular" |
| 3260 | `get_current_font` | `family_name` "Unnamed2" | Held |

**Reading (one run each):** `fgFont.id` is the package's `fgId`, so the current package can be matched to `CurrentFont()` without a file path. After a Family name typed alone, `get_current_font` and every reply's font label name a family that Font Info and the FONTS panel no longer show. Not tested: saved fonts, several masters, macOS (there the legacy glyph id read 0, 3014).

**The names from Font Info, 3261–3269 (server run as a script, FontLab 8.9.5 in Demo mode).** 3261–3267: listener 0.267 / server 0.134; 3268–3269: 0.268 / 0.135. The same three unsaved fonts; 3265–3269 beside temporary copies of Frank Ruhl Hofshi Regular and of the variable font Bahnschrift (12 masters), closed afterwards without a change. Predictions in chat in the middle of the turn, before the calls.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3261 | `fontlab_status`, `get_current_font` on "Unnamed2", renamed "Fn Renamed" (3259) | family "Fn Renamed", `legacy_family_name` "Unnamed2", 2 glyphs from the font package, `font_tab` "Unnamed2 Regular" | Held |
| 3262 | `set_kerning` `fn6a`:`fn6a` −30, `get_kerning`, three fonts open | not refused, `matched_by` "font id", −30 | Held |
| 3263 | "Unnamed1" also renamed "Fn Renamed", in front; `get_kerning` | a switch reported although both labels are the same; tab "Unnamed1 Regular"; 0 | Held; the FONTS panel: "Fn Renamed (2 fonts)" |
| 3264 | the same font renamed "Fn Third"; `get_glyph_width`, `fontlab_status` | `font_renamed`, no switch | Held |
| 3265 | Frank Ruhl Hofshi; `get_current_font`, `get_kerning` | matched by "font id", no `font_tab` | Held; 511 glyphs from the font package |
| 3266 | Bahnschrift, the same | several masters, matched by "font id" (low confidence on the style name) | Held: "Bahnschrift Regular", 12 masters |
| 3267 | master Light clicked | the label stays, no `font_renamed` (low confidence) | **Missed:** the label became "Bahnschrift Light", reported as a rename |
| 3268 | after the fix, master Regular clicked | the label follows, no `font_renamed`, a note | Held |
| 3269 | master Light clicked, then `set_glyph_width` `A` 1326, its present width | refused: the master changed to 'Light' (was 'Regular') | Held; the change log stayed empty |

**Reading (one run each):** the package's style name (`tsn`) follows FontLab's current master; the legacy one kept "Regular". With a label that changes with the master, 0.267's check of the master told to the agent could have accepted an entry from an earlier visit; since 0.268 it takes the font's newest entry. Not tested: a font saved during a session, two unsaved fonts whose tabs agree too, the dialogs' new tab text, the other kerning tools on an unsaved font, macOS.

**3270–3273, from Claude Code (listener 0.268 / server 0.135), the same three unsaved fonts.** The predictions ended a turn, before Claude Desktop was restarted.

| # | Call | Predicted | Result |
|---|---|---|---|
| 3270 | `fontlab_status` | server 0.135, listener 0.268, "Fn Renamed", `font_tab` "Unnamed2 Regular" | Held |
| 3271 | `get_current_font` | `legacy_family_name` "Unnamed2", 2 glyphs from the font package | Held |
| 3272 | `get_kerning` `fn6a`:`fn6a` | −30, `matched_by` "font id" | Held; the instruction still said "by its file path" (corrected in server 0.136) |
| 3273 | "Unnamed1" in front, `get_glyph_width` `fn6a` | 410, "Fn Third Regular", `font_tab` "Unnamed1 Regular", a font switch | Held |

### MX series: 3274–3305 (2026-12-23, listener 0.269 and 0.270 / server 0.136 and 0.137 run as a script, FontLab 8.9.5 in Demo mode; ten outline tools on two masters; no File > Save stage)

Decision B's run for the ten outline tools that refused a font with several masters. Autonomous mode; the predictions of 3277–3286 ended a turn and the person allowed the switch (`/debug/mmtrial`); the others were written in the middle of the turn, before the calls. The font: `create_font`, the fourth font open, Encoding None. `mx1a`–`mx1f_yes` and `mx1h`: a straight square (50,0)–(250,200) and a circle of 4 smooth nodes (centre (450,300), radius 100), width 600; then Add Layer by desktop control: `Bold`, All glyphs, Add font master, filled from this font. Each call is one run.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3274 | the seven glyphs read on both masters | the same 16 nodes, 600, 50 / 50, `verified`, `Bold` current | Held |
| 3275 | control, the switch off: the ten tools on `Bold` | refused as not yet run; nothing changes | Held |
| 3276 | `create_glyph mx1g` | a layer for both masters | Held |
| 3277 | `draw_path mx1g`, square and circle | 16 nodes, left 50, width 0 | Held |
| 3278 | `get_glyph_sidebearings mx1h` | 50 / 50 / 600 | Held |
| 3279 | `reverse_contours mx1a`, the circle | starts at (550,300), then (550,245) | Held |
| 3280 | `set_start_point mx1a`, the square | starts at (250,200) | Held |
| 3281 | `insert_nodes mx1b`, a line and a curve | (150,0) and about (521,371); 5 and 15 nodes | Held: (521,371) |
| 3282 | `remove_nodes mx1c`, a corner and the circle's top | 3 and 9 nodes, one curve | Held |
| 3283 | `convert_segments mx1d`, a line and an arc | 6 and 10 nodes, the line's ends corners | Held |
| 3284 | `set_smooth mx1h`, the top a corner | nothing moves | Held |
| 3285 | `replace_contours mx1e`, a circle of radius 80 | right 70 | Held; FontLab's own sidebearings lagged |
| 3286 | `remove_contours mx1f_yes`, the square, Yes by desktop control | the circle left, left 350 | Held |
| 3287 | `Regular` clicked in Layers & Masters | the original shapes, `mx1g` empty | Held |
| 3288–3297 | the ten tools again, on `Regular` | the same results, `Bold` as after 3286 | Held; that the first write would be refused once was **missed**: the reads before it had named the master |
| 3298 | `create_glyph mx1i` | every outline on both masters unchanged | Held |
| 3299 | `mx1h` 640 wide on `Regular`; `.notdef` selected (FontLab on `Bold`, the other glyphs' active layer still `Regular`); `get_glyph_sidebearings mx1h` | `Bold`'s 50 / 50 / 600, from that layer's own box; not `Regular`'s 90 | Held |
| 3300 | there, `set_smooth mx1h` | `Bold` only | Held; the glyph was aligned (`was_active` `Regular`) |
| 3301 | `Regular` current, `draw_path mx1i` with `master` `Bold` | `Bold` only, FontLab stays on `Regular` | Held |
| 3302 | the same call again (no prediction) | — | refused: the layer is not empty |

**0.270 / 0.137, no switch.** 3303: `create_glyph v270a` (refused once until the master was named, then made), `draw_path` on `Regular` and with `master` `Bold`: `verified`. 3304: sidebearings and the seven newer edit tools on `Regular`: each `verified`, `Bold` unchanged. 3305: `remove_kerning`, not yet run on two masters, refused. All predicted.

**Reading:** in 3277–3301 every call changed only the master it worked on, compared node by node with the other master before and after; the control (3275) shows that the switch, not the glyphs, made the difference. In FontLab's grid `mx1e` was drawn clipped after 3296; its glyph window showed the whole circle, 50 / 600 / 70. **Not tested:** three masters, open contours, a component or a second shape beside the edited one, and a real letter on two masters; other AI apps; macOS.

### MK series: 3306–3332 (2026-12-23, listener 0.271 and 0.272 / server 0.137 and 0.138 run as a script, FontLab 8.9.5 in Demo mode; the kerning tools on two masters; no File > Save stage)

Autonomous mode; the predictions in the middle of the turn, before the calls. The font: `create_font`, the fifth font open, Encoding None, `mx2a`–`mx2h`, a rectangle each, width 500, one master until 3307. FontLab's Classes and KERNING panels closed at the start. Each step is one run.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3306 | groups `mx2GL` (left: a, b), `mx2GR` (right: c, d); `set_kerning` `@mx2GL`:`@mx2GR` −60 and `mx2e`:`mx2f` −20 | all set | **Missed:** groups made and confirmed; `set_kerning` stopped at the class pair, "FontLab applies 0", though the table had grown to 1; `mx2a`:`mx2c` read 0, `none` |
| 3308 | group `mx2GX` (right: g) | `caught_up` false | Held: id read 0, 5566 expected |
| 3309 | `set_kerning` `mx2e`:`mx2f` −20, the same refresh call | the class value comes through (even odds) | **Missed:** still 0 |
| 3310 | another font's tab and back | −60 | **Missed:** still 0 |
| 3311 | group `mx2GY` (left: h) | lags | Held |
| 3312 | the Classes panel opened, then a refresh | −60 | Held, already before the refresh |
| 3313 | panel open: group `mx2GE` (right: e) | `caught_up` true | Held |
| 3314 | panel closed: group `mx2GF` (right: f) | `caught_up` false | Void: Window > Panels > Classes does not close the panel. Repeated after "Hide Classes" in its title menu, `mx2GH` (right: b): Held |
| 3315 | the panel shown again | the class value | Held: `mx2b`:`@mx2GH` −44, reported as not set while the panel was closed |
| 3307 | Add Layer `Bold`, All glyphs, Add font master, not filled | both masters: −21 (the pair, changed since) and −60 | Held, table size 4 on both |
| 3316 | control, `/debug/mmtrial` off: the eight kerning cases | refused; nothing changes | Held |

**Reading:** with FontLab's Classes panel closed, a new group's glyphs keep the group id 0 (`kerningLeft` / `kerningRight`), and neither the refresh call nor a switch of font tabs changed that; showing the panel did at once (closed, open, closed, open). `get_kerning` then answers a false 0 and `set_kerning` reports a class entry it wrote as not set. The groups' own two sources were right throughout. **Not tested:** whether the KERNING panel does the same, what FontLab itself applies on screen meanwhile, a member change, a font from a file.

**3317–3326 (listener 0.271, the trial on; the predictions ended a turn and the person allowed the switch and the probe `/debug/mmkern`).** `Bold` current, the Classes panel open; both masters read after each step.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3317 | the probe | the same 7 groups and values on both | Held |
| 3318 | `get_kerning_groups`, all | 7, confirmed | Held |
| 3319 | `set_kerning` `@mx2GL`:`@mx2GR` −80 | `Bold` −80, `Regular` −60 | Held |
| 3320 | `remove_kerning` `mx2e`:`mx2f` | `Bold` 0, `Regular` −21 | Held |
| 3321 | `create_kerning_group` `mx2GZ` (left: g) | on `Bold` only (60 %) | Held |
| 3322 | add `mx2h` to it, `existing` move | refused: `mx2GY` would be empty | Held |
| 3323 | rename `mx2GL` → `mx2GL2` | on `Bold` only; −80 follows | Held; **`get_kerning` with `master` `Regular` then gave `mx2a`:`mx2c` a false 0**, the probe −60 |
| 3324 | remove `mx2GX`, keep, Yes | gone on `Bold` only | Held; its question did not name the master; the group had no kerning (the setup write was refused by the master check) |
| 3325 | `Regular` clicked, the probe | the class list shows `Regular`'s groups | Held, the glyphs' ids too |
| 3326 | `mark_intended_collisions` `mx2e`:`mx2f` on `Regular` | stored, for the font | Held (taken back on `Bold`: 3332) |
| 3327 | the Classes panel hidden; `mx2GK` (right: h), `mx2c`:`@mx2GK` −200; a text line `mx2c` `mx2h` | FontLab overlaps the boxes (60 %) | Held: the second box starts at 350; `get_kerning` said 0, the id still 0 |

**3328–3332 (listener 0.272 / server 0.138, no switch, the panel hidden; predictions in the middle of the turn).**

| # | Step | Predicted | Result |
|---|---|---|---|
| 3328 | `get_kerning` | `mx2c`:`mx2h` −200; `mx2a`:`mx2c` −60 on `Regular`, −80 with `master` `Bold` | Held |
| 3329 | a new left group (e), a class value −50 | set; `mx2e`:`mx2h` −50 | Held |
| 3330 | `mx2c` added, a value −25; `mx2a` added with keep (two left groups) | −25; `mx2a`:`mx2h` may read 0 | Held: 0, and FontLab's text line shows 0 too, and −60 for `mx2a`:`mx2c` |
| 3331 | `Bold`: remove `mx2GF`, keep, Yes | the question names `Bold`; −33 stays as a glyph pair there; `Regular` as before | Held on `Bold`; `Regular` not shown: `mx2a` stands in two groups there, which the tool said |
| 3332 | the mark removed with `Bold` current | removed | Held |

**Reading (one run each):** each master has its own kerning groups; FontLab's class list and the glyphs' group ids follow the current master. A new group is applied on screen although the ids lag. For a glyph in two groups on one side FontLab applied the one its id names. **Not tested:** three masters, a both group on two masters, a member removal on two masters, removal with `delete`, a font from a file, other AI apps, macOS.

### CM series: 3333–3336 (2026-12-23, listener 0.273 / server 0.138 run as a script, FontLab 8.9.5 in Demo mode; the setup for the component tools and the expansion on two masters; no File > Save stage)

Autonomous mode; the predictions of 3333 and 3334 in the middle of the turn, before the steps; 3335 and 3336 were run without a prediction stated in chat. The font: `create_font`, the sixth font open, Encoding None; sources `mx3s` (a square of 200), `mx3t` (a circle of radius 100), `mx3g` (drawn after `Bold` was added: 200 wide on `Regular`, 240 on `Bold`); targets `mx3a`, `mx3b` empty, `mx3c`, `mx3d` with a small square; width 600.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3333 | one master: `add_component` `mx3e`, `mx3s` (0, 0) and `mx3t` (300, 50) | placed, `verified` | Held |
| 3334 | `mx3f`'s square scaled to 150 % wide with the Element tool (desktop control) | m11 1.5 | Held |
| 3335 | Add Layer `Bold`, All glyphs, Add font master, filled from this font | — | every glyph the same on both masters; `mx3e`'s components on `Bold` name the layer `Bold`; `mx3f` 1.5 on both |
| 3336 | control, `/debug/mmtrial` off: `add_component` (empty, list, beside a contour), `remove_component`, `expand_transformation` as a preview | — | refused as not yet run; nothing changed |

`mx3d`, opened in a glyph window, got FontLab's `#instance` layer at the next switch of master, not when it was opened (compare [topics/masters.md](topics/masters.md) §9).

### CM series, the run: 3337–3349 (2026-12-23, listener 0.273 with the trial on, then 0.274 with it off / server 0.138, then 0.139, run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

On the user's go for the switch and tests 3337–3344. Their predictions were in the turn-ending reply before the run; those of 3345–3349 in the middle of the turn, before the calls. After each step both masters of every test glyph were read and compared with the step before. `Bold` current for 3337–3343.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3337 | `add_component` `mx3a` (empty), `mx3g` (100, 0) | 240 wide, 100 to 340; width 600 | Held; `Regular` unchanged |
| 3338 | the list form into `mx3b` (empty): `mx3s` (0, 0), `mx3t` (300, 0) | both placed | Held; `Regular` unchanged |
| 3339 | `add_component` `mx3c`, `mx3s` (200, 0) beside a contour | placed, the contour unchanged | **Missed:** `buildAuto()` on the temporary layer returned True, but the layer did not hold the one component; the tool put the glyph back (`restored` true) and both masters read as before |
| 3340 | the same on `mx3d`, selected, with `#instance` | placed; FontLab stays on `Bold` (75 %) | Not run: the same route as 3339 |
| 3341 | `remove_component` `mx3e` index 1, `mx3t` (300, 50) | one left; `Regular` keeps both | Held |
| 3342 | `expand_transformation` `mx3f`, preview, then the expansion | nodes at 150 and 450, no transform; `Regular` keeps 150 % | Held |
| 3343 | `create_glyph` `mx3h` | the other glyphs stay on both masters | Held |
| 3344 | `Regular` made current by a click; 3337, 3338, 3341, 3342 again | the same there, `mx3g` 200 wide; `Bold` unchanged | Held (3339 and 3340 not repeated) |
| 3345 | 0.274, trial off: `mx3c` beside its contour | refused, nothing changed | Held; the text said "nothing was changed" twice |
| 3346 | `mx3h` (empty), `mx3g` (0, 0) | 200 wide, `verified`; `Bold` stays empty | Held |
| 3347 | that component removed | empty again, `verified` | Held |
| 3348 | preview on `mx3f`, already expanded | refused for having no transform, not for the masters | Held |
| 3349 | 3345 after the wording fix | the same refusal, "nothing was changed" once | Held |

The restore after a failure partway ran live for the first time (3339). Not run: three masters, curves as an expanded shape, a target with `#instance`, a source that is empty on one master.

### CM series, the component build: 3350–3357 (2026-12-23, listener 0.275 / server 0.139, probe `/debug/trymmcomp`, FontLab 8.9.5 in Demo mode; no File > Save stage)

On the user's go; the predictions were in the turn-ending reply before the run. The font of 3333–3349, and for 3352 a new `create_font` font with one master (`mx4s` a square of 200, `mx4c` a square of 100, width 600; Encoding None, seen in a screenshot after the run). Every glyph named was read on both masters before and after each step.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3350 | `stage=tempbuild`, `mx3s` beside the contour of `mx3c`, `Regular` current | True, the temporary layer empty right after the build (75 %); restored | Held; nothing appeared on the working layer or on `Bold` either; `restored` true. Run twice, the same: the second was meant as 3351, but the click on `Bold` had not landed |
| 3351 | the same, `Bold` made current by a click | the same (85 %) | Held |
| 3352 | control: the same build on one master | one component on the temporary layer (95 %) | Held: a component of `mx4s`, naming the layer `gb_temp_component`, before and after `autoLayer = False`; restored |
| 3353 | `stage=detached`, `mx3g`: `shapeData.componentGlyph`, then `componentLayer`, on a new `flShape()` | reads back as a component (45 %) | **Missed:** no error, and both assignments ignored: both names still `""`, `isComponent` false |
| 3354–3357 | the shape added beside a contour, on one and on two masters; a new glyph afterwards | — | Not run: they needed 3353 |

### CM series, the shapes set aside: 3358–3368 (2026-12-23, listener 0.276 / server 0.139, probe `/debug/trymmcomp`, FontLab 8.9.5 in Demo mode; no File > Save stage)

On the user's go; the predictions of 3358–3367 were in the turn-ending reply before the run, that of 3368 in the middle of the turn, before the call. The fonts of 3350–3353; targets set to width 500, sources 600 (`mx3c` on `Bold` kept 600). Masters switched by desktop control; every glyph named was read on every master before and after each step. 3361 ran before 3360, on the same fresh glyph.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3358 | one master, `aside`, `mx4d` (a contour, then a component) | identical, same order (80 %) | Held; synced |
| 3359 | the same, `fail=emptied` | restored (85 %) | Held |
| 3360 | one master, `asideplace`, `mx4s` (200, 0) beside the contour of `mx4c` | contour first, component x 200–400, width kept (75 %) | Held; the build set the width to 600, 500 written back; seen in FontLab's font window |
| 3361 | the same, `fail=built`, then `fail=back1` | restored (85 %) | Held; the second was weak: with one shape, all of it was already back |
| 3362 | two masters, `Regular`: `aside`, `mx3c` | identical, `Bold` unchanged (85 %) | Held |
| 3363 | `Regular`: `asideplace`, `mx3g` (200, 0) into `mx3c` | x 200–400, `Bold` unchanged (75 %) | Held |
| 3364 | the same on `Bold` | x 200–440, `Regular` unchanged (85 %) | Held |
| 3365 | `Bold`, `mx3e` (a component, then a contour), `mx3g` (250, 300): `fail=built`, `fail=back1`, then the placement | restored twice, then placed last (80 %) | Held; each restore removed one shape and put both back |
| 3366 | `Bold`, `mx3d`, open in its window, with `#instance` and an anchor `a1` (297, 451) added by hand: `mx3g` (200, 0) | placed, the anchor unmoved (60 %) | Placed as wanted, `#instance` kept, **but the anchor missed:** the layer had none right after `buildAuto()`; FontLab's screen showed `a1` until the next tab switch |
| 3367 | `create_glyph` `mx3i`, everything read again | all still components (85 %) | Held |
| 3368 | the product tool: `add_component` `mx3s` (0, 0) into `mx3i`, empty but for an anchor added by hand, `Bold`; control: the anchor survived a tab switch and a refused call | `verified`, the anchor gone (85 %) | **As predicted, a defect:** `placed`, `verified`, no word of the anchor; it was gone from FontLab's window |

### CM series, the tool beside existing content: 3369–3375 (2026-12-23, listener 0.277 / server 0.140, run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

The fonts of 3358–3368. Predictions in the middle of the turn, before the calls; anchors added by hand (desktop control). Every glyph read on both masters before and after each call.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3369 | `Bold`: `add_component` `mx3g` (0, 400) into `mx3b` (two components, one a circle) | placed last, 240 wide, `Regular` unchanged (90 %) | Held, `verified`, marked |
| 3370 | `Bold`, the list form: `mx3s` (0, 300), `mx3t` (300, 300) beside the contour of `mx3f` | both placed in order (85 %) | Held |
| 3371 | `Bold`: `mx3i`, a component and an anchor | refused, the anchor stays (95 %) | Held; the anchor seen after a tab switch |
| 3372 | one master: `mx4s` (0, 500) beside the content of `mx4d`, with an anchor | placed, the anchor stays (80 %) | Held; the anchor seen after a tab switch |
| 3373 | `Regular`: `mx3g` (300, 0) beside a circle drawn in `mx3h`, width 0 | x 300–500, the curve unchanged, `Bold` empty (90 %) | Held; the build set the width to 600, 0 written back |
| 3374 | `Regular`: `mx3g` (0, 0) into `mx3i`, empty there, its anchor on `Bold` only | allowed (90 %) | Held; the anchor on `Bold` not looked at again |
| 3375 | `create_glyph` `mx3j`, everything read again | nothing else changed (90 %) | Held |

Not run: guides, hints, three masters, `Bold`'s refusal beside a Power Brush shape, a failure in the tool itself (its restore is the probe's, 3359–3365), other AI apps.

### NM series, the nine outline tools on a named master: 3376–3388 (2026-12-23, listener 0.278, `/debug/mmtrial`, run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

The predictions ended a turn and the person allowed the run. The disposable font of 3350–3375, two masters, `Regular` current throughout, `Bold` named by every edit. New glyphs `mx8a`–`mx8i`, all alike: on `Regular` a square 50–250 × 0–200 and a circle (450, 300) of radius 100, width 600; on `Bold` a square 40–340 × 0–240 and a circle (520, 320) of radius 120, width 740. Every one of these glyphs, and `mx3d`, was read on both masters before and after each edit.

| # | Step on `Bold` | Predicted | Result |
|---|---|---|---|
| 3376 | controls: the switch off; then on, a name without a digit that does not exist, and `.notdef` | refused (97 %) | Held; the missing name was refused as missing, so only `.notdef` shows the test-glyph rule live |
| 3377 | `get_glyph_sidebearings` | `Bold` 40 / 100 / 740, `Regular` 50 / 50 / 600 (93 %) | Held |
| 3378 | `insert_nodes` with `Regular`'s coordinates | refused, nothing changed (95 %) | Held |
| 3379 | `reverse_contours`, the circle | starts at (640, 320), then (520, 200), (400, 320), (520, 440) (90 %) | Held |
| 3380 | `set_start_point`, the square at (340, 240) | then (40, 240), (40, 0), (340, 0) (90 %) | Held |
| 3381 | `insert_nodes`, half way on the square's bottom edge and the circle's first curve | (190, 0), about (605, 405); 5 and 15 nodes (87 %) | Held |
| 3382 | `remove_nodes`, the square's (340, 240) and the circle's top node | a triangle; 9 nodes, handles (640, 478), (400, 478) (87 %) | Held |
| 3383 | `convert_segments`, the bottom edge to a curve, a circle segment to a line | handles (139, 0), (241, 0); 6 and 10 nodes; the line's ends corners (85 %) | Held |
| 3384 | `set_smooth` false, the circle's top node | only that flag (90 %) | Held |
| 3385 | `replace_contours`, a circle of radius 100 | x 420–620 (88 %) | Held; the reply's right margin was still 100, a read afterwards gave 120 (the known lag after an edit) |
| 3386 | `remove_contours`, the square, Yes clicked by the person | the circle stays, margins 400 / 100 (87 %) | Held |
| 3387 | 3381 again, the glyph selected in the font window (desktop control) | the same; FontLab stays on `Regular` (82 %) | Held; the title and the panel still on `Regular` |
| 3388 | `insert_nodes` in `mx3d`, a contour beside a component | (100, 300), the component untouched (82 %) | Held |

Every edit was `verified` on a later read, changed that glyph's `Bold` only, and left FontLab on `Regular`. Seen on the side, not tested: in LAYERS & MASTERS the edge of `Bold`'s row was green before 3387 and red after it, when `Bold` had two nodes more than `Regular`.

Not run: `Regular` named with `Bold` current, a glyph open in its own window, the other eight tools beside a component or on a selected glyph, three masters, a real letter.

### NM series, the finished tools: 3389–3396 (2026-12-23, listener 0.279 / server 0.141, run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

Predictions in the middle of the turn, before the calls. The font of 3376–3388; new glyphs `mx9a`–`mx9i` with the same two drawings. Every one of them read on both masters before and after each call.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3389 | `Regular` current, `Bold` named: the sidebearing read and the seven edits that ask no question | as 3377 and 3379–3385 (93 %) | Held, all `verified`; `replace_contours` gave the right margin 120 and `fontlab_sidebearings_current` false |
| 3390 | `replace_contours` again with its own `undo_contours`, `Bold` named | the first drawing back exactly (90 %) | Held |
| 3391 | `insert_nodes` with a master `Black` | refused, both masters listed (97 %) | Held |
| 3392 | `remove_contours`, the square, `Bold` named; Yes by the person | the question names the master; the circle stays, 400 / 100 (90 %) | Held; the question not captured, see 3395 |
| 3393 | `Bold` current (clicked in LAYERS & MASTERS), `Regular` named: 3389 and 3390 again | sidebearings 50 / 50; new nodes (150, 0), about (521, 371); handles at y 432; (116, 0), (184, 0); back after the undo (90 %) | Held, with (521, 371); FontLab stayed on `Bold`, whose font window showed the edits of 3376–3392 |
| 3394 | the removal on `Regular`, meant to time out | nothing changes (90 %) | **Not as planned:** the person clicked Yes; the square went on `Regular`, `verified` |
| 3395 | the same on `mx9i`, left alone | the question names `Regular` and says it is not the master shown now; nothing changes after 45 s (92 %) | Held; the text read in a screenshot |
| 3396 | `mx9i` open in its window, `Bold` current, `Regular` named: `replace_contours`, then `convert_segments` | x 370–530; (116, 0), (184, 0); the window stays on `Bold` (82 %); the green edge of `Regular`'s row stays green, then turns red (75 %) | The tools held, `#instance` present; the edge stayed green, then turned **yellow**, not red |

After 3396's replacement the window drew the old and the new circle of `Regular` together until the next call. Not run: three masters, a real letter, other AI apps, a restarted Claude Desktop, all nine tools beside a component.

### AG series, anchors and guides over the component build: 3397–3412 (2026-12-23, listener 0.280 for the first read, then 0.281 / server 0.141, probe `/debug/trymmcomp`, FontLab 8.9.5 in Demo mode; no File > Save stage)

The predictions of 3397–3406 ended a turn and the person allowed the run; the entries of 3407–3412 were written in chat in the middle of the turn, before the calls, but the saved transcript does not hold them, so they do not count as predictions stated beforehand; the same goes for the percentages of 3401 and 3404, raised from 80 and 75 % in the saved plan. "Unnamed3" (two masters) and a new one-master font. Anchors and guides added by hand (desktop control). `mx10a`: two anchors and a slanted guide on each master, on `Bold` also a vertical guide, copied to the font as well; sources `mx10s` without an anchor, `mx10t` with `a1` (242, 616). "All" = anchors and guides. Order of the runs: 3397, 3398, 3399, 3400, 3405, 3402, 3403, 3407, 3401, 3410, 3408, 3409, 3404, 3411, 3412, 3406.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3397 | `readpins`, `mx10a` | all read, the font guide not listed (65 %) | Held for the values; a guide without an expression gave `None`, which 0.280 took for unreadable: fixed in 0.281, read again. The font guide, on screen in `mx10e`, is not listed there |
| 3398 | `Bold`, `aside`, all, `same`, no build | both layers list them, nothing changes (75 %) | Held |
| 3399 | `Bold`, `asideplace`, all, `new` | put back exactly (75 %) | **Missed:** refused before any change: a new `flGuideLine` outside a layer reads style `gsUndefined`, not `gsGlyphGuideline` |
| 3400 | `Bold`, all, `same`, `mx10s` (400, 0) | put back exactly (65 %) | Held; **the build deleted the anchors and the guides**; `Regular` unchanged |
| 3401 | `Regular`, `mx10g`, all, `same` | the same (85 %) | Held, `Bold` unchanged |
| 3402 | `Bold`, `mx10a`, source `mx10t` | the source's anchor does not come along (60 %) | **Missed:** right after the build the layer held `a1` (242, 616), the source's, not moved by the offset (0, 400). The target's own `a1`, added back, was renamed `a1.1`, **on the temporary layer too**: the two layers share the object. The restore failed the same way, said so and kept the temporary layer |
| 3403 | `Bold`, the empty `mx10e`, source `mx10t` | placed, all kept (75 %) | **Missed,** as 3402; run with the source with an anchor by mistake, repeated as 3410 |
| 3404 | one master, the empty `mx11e`, `mx11s` (100, 0), all, `same` | placed, all kept (85 %) | Held |
| 3405 | `Bold`, `mx10a`, `fail=built` | restored (80 %) | Held |
| 3406 | another glyph created in each font, read again, seen after a tab switch | all there (80 %) | Held (`mx11e`, `mx10g`; `mx10f` read only) |
| 3407 | `Bold`, `mx10t`, its anchor only, `new` | put back exactly (75 %) | Held |
| 3408 | **the tool** `add_component`, `Regular`: `mx10t` (300, 0) beside the contour of `mx10h`, no anchors | component there, not confirmed (85 %) | Held, **a defect:** `placed` false, failed check `anchors_guides_hints_unchanged`, the source's anchor on the layer |
| 3409 | the tool, `Regular`: `mx10t` (100, 0) into the empty `mx10i` | `verified`, `a1` at (242, 616), no word of it (80 %) | Held, **a defect** |
| 3410 | `Regular`, the empty `mx10f`, `mx10s` (100, 0), all, `same` | placed, all kept (85 %) | Held |
| 3411 | the tool, one master: `mx11t` (300, 0) beside the contour of `mx11h` | `verified`, no anchor comes along (80 %) | Held |
| 3412 | the tool, one master: `mx11t` (100, 0) into the empty `mx11i` | as 3409 (85 %) | Held, **a defect** |

Not run: removing the anchors the build adds; an anchor with an expression, a coloured or locked guide, hints; sources with guides; three masters; a list of components.

### AG series, the source's anchors removed: 3413–3422 (2026-12-23, listener 0.282 / server 0.141, probe `/debug/trymmcomp&clean=`, FontLab 8.9.5 in Demo mode; no File > Save stage)

The predictions ended a turn and the person allowed the run. The fonts of 3397–3412, new glyphs, anchors and guides added by hand (desktop control). Source `mx12t` with `a1` on both masters, `mx12u` with `a1` and a vertical guide; on one master `mx11t`. `pins=all&how=same` throughout. Order: 3421, 3413–3417, 3419, 3418, 3420, 3422.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3413 | `Regular`, `clean=remove`, `mx12a`: shapes, its own `a1` and a guide | the source's anchor gone, the target's `a1` with name and place, source and `Bold` unchanged (80 %) | Held |
| 3414 | the same with `clean=clear`, `mx12b` | the same (80 %) | Held |
| 3415 | the empty `mx12e` with its own `a1` and a guide | placed, both kept (80 %) | Held |
| 3416 | the empty `mx12f`, nothing on it | placed, no stray anchor (85 %) | Held |
| 3417 | `mx12g`, shapes, no anchors | placed, no stray anchor (85 %) | Held |
| 3418 | 3413 on `Bold` | the same, `Regular` unchanged (85 %) | Held |
| 3419 | source `mx12u`, with a guide | the guide does not come along (60 %) | Held: only `a1` did |
| 3420 | one master, the empty `mx11z` with its own `a1` and a guide | as 3415 (85 %) | Held |
| 3421 | `mx12b`, `fail=built` | restored (80 %) | Held; the restore removed the source's anchor first |
| 3422 | another glyph in each font, read again, `mx11z` and `mx12a` seen on screen | all there, sources too (85 %) | Held; the sources read only, not seen |

Not run: a list of components, sources with several anchors, a target anchor equal to the source's in name and place, an anchor with an expression, hints, three masters.

### AG series, the finished tool: 3423–3434 (2026-12-23, listener 0.283, 3434 on 0.284 / server 0.142 run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

`add_component`, autonomous mode. The entries under "Predicted" were written in chat in the middle of the turn, before the calls, but the saved transcript does not hold them, so they do not count as predictions stated beforehand. The fonts of 3397–3422, new glyphs, anchors and guides added by hand (desktop control). Sources: `mx12t` and, on one master, `mx11t`, each with `a1`; `mx13v` with `a1` and `a2` on `Regular` only; `mx11s` without. "Left out" = `source_anchors_left_out`.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3423 | `Regular`, beside the shape of `mx13a`, its own `a1` and a guide | `verified`, both kept, 1 left out (90 %) | Held |
| 3424 | the empty `mx13e`, its own `a1` and a guide | the same (90 %) | Held |
| 3425 | the empty `mx13f`, nothing on it | `verified`, no stray anchor, 1 left out (92 %) | Held |
| 3426 | two components in one call beside the shape of `mx13g` | `verified`, no stray anchor, 3 left out (80 %) | Held but for the count: 2. The build had one `a1`, though both sources hold one |
| 3427 | two into the empty `mx13h`, whose `a1` equals the source's in name and place, then `a2` | both kept, in order (85 %) | Held |
| 3428 | `remove_component` on `mx13e` | the component gone, anchor and guide stay (90 %) | Held |
| 3429 | `Bold`, two components beside the shape of `mx13b`, its own `a1` and a guide | `verified`, both kept, `Regular` unchanged (90 %) | Held; seen on screen |
| 3430 | one master, the empty `mx11y`, its own `a1` and a guide | `verified`, both kept, 1 left out (90 %) | Held; seen on screen |
| 3431 | one master, `mx11t` and `mx11s` in one call into the empty `mx14f` | `verified`, no stray anchor, 1 left out (90 %) | Held but for the count: none; the build had brought no anchor, reason not known |
| 3432 | one master, beside the shape of `mx14a`, its own `a1` | `verified`, kept, 1 left out (92 %) | Held |
| 3433 | another glyph in each font, everything read again | the same (90 %) | Held |
| 3434 | listener 0.284, one master, a second component beside the one in `mx11y`, its own `a1` and a guide | `verified`, both kept (92 %) | Held; seen on screen |

Anchors and guides were read back with the gated, read-only `stage=readpins`. So the count says what the build brought, not what the sources hold; the description says so. Not run: a failure in the finished tool (its restore stub-tested, the probe's live, 3405, 3421), an anchor with an expression, hints, three masters, a real letter, other AI apps, the new description in an AI app.

### TM series, a realistic font with three masters: 3435–3448 (2026-12-23, listener 0.284 / server 0.142, FontLab 8.9.5 in Demo mode; no File > Save stage)

Autonomous mode, finished tools only, no probe. FontLab freshly started; the font from `create_font`, Encoding None, `Light` and `Bold` added with Add Layer (All glyphs, Add font master, Skip, not filled) by desktop control. Glyphs drawn by script, different on each master and with the same nodes: `o`, `e`, `A`, `V`, `acutecomb`, `dieresiscomb`; composites `eacute`, `edieresis`, `oacute`, `odieresis`, `Aacute`, and `oslash` (a slash beside `o`). The predictions for 3435–3443 stood in a finished reply before the run, with every width and offset. After each stage a script compared all 36 glyph layers with a computed model (nodes, components with source, layer and offset, width). Run as a script except where "Claude Code" is named.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3435 | `create_glyph`, 12 glyphs | a layer on each of three masters; Unicode for ten, the marks uncertain | Held; the marks got U+0301 and U+0308 |
| 3436 | `draw_path` with `master`, 7 glyphs on each master | 21 `verified`, `Bold` stays current | Held |
| 3437 | `set_glyph_sidebearings` with `master`, 6 glyphs on each | widths as computed, `Bold` stays current | Held |
| 3438 | `Bold` current: `add_component`, `eacute` through Claude Code; widths | `verified`; "empty layer", `oslash` "temporary layer"; the other masters unchanged | Held |
| 3439 | `Light` clicked current, the same | the same | Held |
| 3440 | `Regular` clicked current, the same | the same | Held: all 36 layers as computed, all `verified` |
| 3441 | `Regular` current; `move_nodes acutecomb`, `master` `Light`, one node by (30, 20), through Claude Code | `eacute`, `oacute`, `Aacute` follow on `Light` only; the acute may read `unverified` | **Missed:** the move was right and the acute `unverified`, but the three composites kept the old acute, read `verified` with `source_in_step` true; the same in three later reads |
| 3442 | `set_kerning` with `master`, three pairs on each; `get_kerning` | own values on each, `V` `e` none | Held |
| 3443 | `eacute` seen in FontLab on each master | the same widths; green edges on the other masters' rows | Held (556, 526, 526; offsets 157, 182, 166). While a master was still empty its row was red. On `Light` after 3441 the grid showed the old shape, of the acute too |

Diagnostics after the miss, no predictions:

| # | Step | Result |
|---|---|---|
| 3444 | new sources and composites, `Light` current, then a font with one master: `move_nodes` inside and past the box, `insert_nodes` | the composite follows each time |
| 3445 | an apex of `A` and a node of `e` moved by 6 and back, on each master, `Light` current | `Light`: `Aacute` and `eacute` follow. `Regular` and `Bold`: both keep the old shape, `verified`, `source_in_step` true. The edits on `Light` also brought the acute of 3441 up to date in these two; `oacute` stayed behind |
| 3446 | `insert_nodes`, `add_contours` on `A`, `master` `Regular`, `Light` current | `Aacute` keeps the old shape, `verified`, `source_in_step` true |
| 3447 | `set_glyph_sidebearings` on `V` (in no composite), and on `e` and `o` (used by composites), on current and named masters | `V` `verified`, the nodes moved. `e` and `o`: **"may have been changed: the margins could not be re-read"**; the sidebearings and width were as asked, but the shift stood in the shape's transform (`dx` 10, 10, 5), not in the nodes |
| 3448 | a font with one master: a rectangle, 20 / 20; placed in a composite; 50 / 50; a glyph in no composite as the control; then `move_nodes` | before: `verified`. After: the same error, `dx` 30; the control `verified`, nodes moved. The same call again: `verified`, `dx` still 30. `move_nodes` then refused the glyph for its transform |

Discarded: two rows of 3444, `add_contours` (called wrongly) and sidebearings (the script repeated a failed call and hid the first error). In 3445 and 3446 a composite "following" after the source returned to its old shape shows nothing. Not run: a test font with hints or anchors, kerning groups, a glyph window (`#instance`), interpolation in FontLab, a repair by `expand_transformation`.

### SU series, sidebearings of a glyph used in a composite: 3449–3456 (2026-12-23, listener 0.285 / server 0.142 run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

`set_glyph_sidebearings` after the fix. The predictions stood in a finished reply before the run. The fonts of 3448 (one master) and 3435 (three masters, `Light` current). "Follow" = the composite's nodes equal the source's plus the component's offset, `verified`.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3449 | one master: `sb2_s` (a curve and a counter), used by two composites, one at (40, 20); 50 / 60 | `verified`, width 485, no transform left, nodes +50, both follow | Held |
| 3450 | again, 20 / 30 | `verified`, 425, nodes −30, both follow | Held |
| 3451 | control: the same shape, used nowhere, 50 / 60 | `verified`, 485 | Held |
| 3452 | `move_nodes sb2_s` | accepted, both follow | Held |
| 3453 | `dieresiscomb` 10 / 12 on `Light` (current) | `verified`, 304, nodes +10; `edieresis`, `odieresis` follow | Held |
| 3454 | the same on `Bold`, not current | `verified`, 414; the composites uncertain, 60 % for the old shape | Held; **the composites follow** |
| 3455 | the same on `Regular`, not current | `verified`, 348; the composites as 3454 | Held; they follow |
| 3456 | control: `V`, used nowhere, 30 / 30 on `Bold` | `verified`, 740 | Held |

Both fonts were seen on screen afterwards, the second on `Light` only. Not run: a glyph with several shapes, anchors or guides on a used glyph, quadratic outlines, taking out a transform an older listener left.

### FO series, composites left behind by an edit on a master that is not current: 3457–3467 (2026-12-23, listener 0.286 / server 0.143 run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

The predictions stood in a finished reply before the run; the user gave the go for the gated probe. The font of 3435. For 3459–3466 a new pair each (`mx20s` / `mx20c` … `mx27s` / `mx27c`): a rectangle on three masters, its composite on `Regular` only, made with `Regular` current. Then, `Light` current: one node of the source moved on `Regular` by (30, 40) with `move_nodes`, the composite read, ONE call of `/debug/tryfollow`, the state in the same request and in the next.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3457 | `get_glyph_outline oacute` on `Light`, old since 3441 | `unverified`, not in step, (162, 740) against (192, 760) | Held |
| 3458 | control: `eacute` on `Light` | `verified`, in step | **Missed:** in step, but `unverified`: FontLab's ink box top still 740, the nodes 760 (the known lag after a node move). A badly chosen control; `odieresis`, read after it, `verified` and in step |
| 3459 | `source_update` | old (95 %) | Held |
| 3460 | `composite_update` | follows (35 %) | old |
| 3461 | `source_mark` | follows (45 %) | old |
| 3462 | `composite_mark` | old (90 %) | Held |
| 3463 | `layer_shift0` | follows (40 %) | old |
| 3464 | `shape_apply` | follows (45 %) | old in both reads, **but it followed later** (3467) |
| 3465 | `relayer` | follows (55 %) | old |
| 3466 | `shift_there_back` | follows (85 %) | **Missed:** old in both reads, followed later |
| 3467 | all eight read again; what else changed | the same results; nothing | **Missed for 3464:** its composite now followed. The sources and their other masters as before; no probe reported any other change |

In every one of 3459–3466 the normal read said `unverified` before the call. Diagnostics afterwards, no predictions: `Regular` clicked current: 3466 still old. A width written on `mx20s` (`Regular` current): its own composite followed, and so did that of 3466. A listener restart changed no reading, so the old outline is FontLab's, not a cached object's. FontLab's grid drew the composites of 3460–3462 new although their nodes read old.

Reading: both calls that worked in the end contain `shape.applyTransform()`, and both composites followed after the next `fontlab.Update` of some other glyph (3464: the node move of 3465; 3466: the width of `mx20s`), not before. This fits 3454 and 3455, where the tool's own `Update` comes after that call. Not run: the two calls one after the other on one glyph, as a test of its own.

### RF series, composites follow an edit on a master that is not current: 3468–3477 (2026-12-23, listener 0.287 / server 0.144 run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

Finished tools only. The predictions stood in a finished reply before the run. The font of 3435, `Light` current, the edits on `Regular` by name unless stated. The composites `mx21c`–`mx24c` and `mx26c` were still old from 3460–3465. "In step" = `source_in_step` true in the read right after the edit. Every edit was `verified`; those of 3468–3474 said `composites_refreshed` true.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3468 | `move_nodes mx21s` | the composite in step (85 %) | Held |
| 3469 | `insert_nodes mx22s` | the same (85 %) | Held |
| 3470 | `add_contours mx23s` | the same (80 %) | Held |
| 3471 | `convert_segments mx24s`, a line to a curve | the same (80 %) | Held |
| 3472 | `remove_nodes mx26s` | the same (85 %) | Held |
| 3473 | `move_nodes acutecomb`, one node by (20, 10) | `eacute`, `oacute`, `Aacute` in step on `Regular` (85 %) | Held |
| 3474 | the same on `Bold` | the same on `Bold` (85 %) | Held |
| 3475 | control: a node of `acutecomb` on `Light`, the current master | all three in step, `oacute` too (old since 3441); no `composites_refreshed` (90 %) | Held |
| 3476 | ten glyphs on `Light` and `Bold`, before and after | only the acute and its three letters changed; `Light` still current (90 %) | Held |
| 3477 | `Regular` seen in FontLab's grid | the letters show the new acute; thumbnails may lag | Partly: `mx23c` shows the new counter of `mx23s`; the change of the acute is too small to tell in the grid |

After a node move the composites read `unverified` though in step: FontLab's ink box lags (as 3458). Not run live: `remove_contours`, `replace_contours`, `reverse_contours`, `set_start_point`, `set_smooth` and the drawing tools with the refresh; a glyph where the step does not run (nodes off whole units, a transform); several shapes; through an AI app.

### AM series, `add_component` on a named master: 3478–3487 (2026-12-23, listener 0.288, 3487 on 0.289 / server 0.145 run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

Finished tools only. The predictions for 3478–3486 stood in a finished reply before the run. The font of 3435, `Regular` current, new glyphs with three empty layers. Before and after each call four glyphs were read on every master.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3478 | `oacute.alt` on `Light`: `o` (0, 0), `acutecomb` (189, 0) | `verified`, "empty layer", width 540 (65 %) | Held |
| 3479 | the same on `Bold` (169, 0) | `verified`, 590 (65 %) | Held |
| 3480 | control: on `Regular`, the current master (173, 0) | `verified`, 540 (95 %) | Held |
| 3481 | `odieresis.alt` on all three | `verified`, both parts in step (65 %) | Held |
| 3482 | `oslash.alt`, a slash, then `o` on `Light` and `Bold` | `verified`, "temporary layer", the slash kept and first (60 %) | Held |
| 3483 | a third component into `eacute`, selected in FontLab, on `Light` | `verified`, FontLab stays on `Regular` (55 %) | **Missed:** placed right and FontLab stayed, but reported as not placed. `eacute` on `Regular` and `Bold` went from `unverified` to `verified` during the call, its components, offsets and widths the same |
| 3484 | `add_contours dieresiscomb` on `Bold` | only the `Bold` composites change, and follow (90 %) | Held (seen on screen too) |
| 3485 | everything read again | no other layer changed by any call; `Regular` current (75 %) | Held but for 3483 |
| 3486 | `Light` and `Bold` seen in FontLab | the new letters, the same offsets (85 %) | Held for `oacute.alt`, seen on all three; the other two were off the screen. `eacute`'s offsets on `Light` in ELEMENTS as asked |
| 3487 | listener 0.289: beside content with `Bold` lagging, the selected `eacute`, an empty glyph on two masters | none stated | all `verified`, `Regular` and `Bold` unchanged |

After 3483, no predictions: the same call repeated passed; so did calls with a lag made on purpose on another master (`oacute.alt`, `Aacute`), on the named master itself (`oacute`), and with the glyph selected (`eacute`). So neither a lag nor the selection alone brings it back. Reading: FontLab's ink boxes of the other masters, old since the node moves of 3473–3475, caught up during that one call, and the check compared them. What set it off is not known, and the reply's list of failed checks was not kept. Not run: anchors and guides on the named layer, a failure and its restore, a glyph with `#instance`, through an AI app.

### RE series, `remove_component` and `expand_transformation` on a named master: 3488–3496 (2026-12-23, listener 0.290 / server 0.146 run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

Finished tools only. The predictions stood in a finished reply before the run. The font of 3435, `Regular` current throughout. After each call ten glyphs were compared on every master with their state before. The offsets expanded were real leftovers of 3447: `e` (10, 0) on `Light` and `Regular`, `o` (5, 0) on `Bold`.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3488 | `eacute` on `Light`: four of six components removed in one call | the first two stay, other masters unchanged (90 %) | Held |
| 3489 | `oacute.alt` on `Bold`: the acute removed, then added again | both `verified`, as before (85 %) | Held |
| 3490 | control: the dieresis of `odieresis.alt` on `Regular`, the current master | both `verified` (95 %) | Held |
| 3491 | preview of `e` on `Light` | offset (10, 0), nothing changes, `apply_with` names `Light` (95 %) | Held; the previewed nodes are those drawn now |
| 3492 | that `apply_with` with no master, then with `Regular` | refused, nothing changes (97 %) | Held |
| 3493 | with `Light` | no offset left, drawn in the same place, width 546, `e` on `Regular` as it was, composites in step (80 %) | Held |
| 3494 | preview and expansion of `o` on `Bold` | the same (80 %) | Held |
| 3495 | `move_nodes e` on `Light`, refused while it had an offset | accepted, the composites follow (90 %) | Held: `eacute`, `edieresis` |
| 3496 | the current master | `Regular` (97 %) | Held |

Not run: scale, rotation or slant on a named master, several glyphs or shapes in one expansion there, Edit > Undo after it, a look on screen, through an AI app.

### KN series, kerning groups on a named master: 3497–3518 (2026-12-23, listener 0.291 with requests sent by a script, then listener 0.292 / server 0.147 run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

The predictions of 3497–3507 stood in a finished reply before the build. The font: `create_font`, the only font open, Encoding None; `mx28a`–`mx28h`, a rectangle each, width 500; on one master the groups `mx28GL` (left: a, b), `mx28GR` (right: c, d), `mx28GK` (left: e), `mx28GD` (left: f) and the entries `@mx28GL`:`@mx28GR` −60, `@mx28GK`:`@mx28GR` −40, `@mx28GD`:`@mx28GR` −30, `mx28g`:`mx28h` −20; then Add Layer `Bold`, All glyphs, Add font master, filled from this font (desktop control); `Regular` clicked current.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3497 | control, `/debug/mmtrial` off: the seven kerning cases with `Bold` named | refused, nothing changes (97 %) | Held; both masters read the same four values |
| 3498 | trial on (the user's go), `Bold`'s groups | the same four, one source (95 %) | Held |
| 3499 | `mx28g` into `mx28GL` on `Bold` | g:c −60 there, 0 on `Regular` (80 %) | Held |
| 3500 | create `mx28GN` (left: h) on `Bold` | there only (80 %) | Held |
| 3501 | `@mx28GN`:`@mx28GR` −44 on `Bold` | h:c −44, 0 on `Regular`; 5 entries (85 %) | Held |
| 3502 | rename `mx28GL` → `mx28GL2` on `Bold` | a:c stays −60; `Regular` keeps the name (75 %) | Held |
| 3503 | that class entry and g:h removed on `Bold` | both 0; `Regular` keeps −20; 3 entries (85 %) | Held |
| 3504 | `mx28GK` removed with keep, `mx28GD` with delete, on `Bold`, Yes | e:c −40, f:c 0, 2 entries (70 %) | Held; e's entry is now `glyph : class` |
| 3505 | control: `mx28h` into `mx28GL` on `Regular`, current, named | h:c −60, 0 on `Bold` (95 %) | Held, confirmed by both sources |
| 3506 | `Bold` clicked | both sources and the Classes panel show `mx28GL2`, `mx28GR`, `mx28GN`; a:c −60 on screen (65 %) | Held. The line used was g, c, h, c, since a:c is −60 on both masters (predicted before it was typed): gaps about 40, 100, 100 units |
| 3507 | `Regular` clicked, then `Bold` | each keeps its own; gaps 100, 100, 40, then 40, 100, 100 (70 %) | Held |

After each of 3499–3507 `/debug/mmkern` read both masters; the master not written was the same every time. The trial was switched off afterwards. The positions on screen were read from screenshots against FontLab's ruler, to a few units.

**3508–3518: the finished tools (0.292 / 0.147, no switch).** `Bold` current, `Regular` named; the predictions stood in reply text before the calls. After each call every master was read with `get_kerning_groups` and `get_kerning`.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3508 | `Regular`'s groups | four, one source, none unconfirmed (95 %) | Held |
| 3509 | `@mx28GL`:`@mx28GR` −75 | h:c −75 there (92 %) | Held |
| 3510 | create `mx28GN` (left: h) | refused, h in `mx28GL`; with `move` made, h:c 0 (90 %) | Held |
| 3511 | `mx28g` into `mx28GK` | g:c −40, `Bold` still −60 (90 %) | Held |
| 3512 | `mx28GD` → `mx28GL2`, a name only `Bold` has | allowed, f:c −30 (88 %) | Held |
| 3513 | `@mx28GL2`:`@mx28GR` and g:h removed | both 0 (92 %) | Held |
| 3514 | control, no master named: `mx28GN` → `mx28GN2` | on `Bold`, both sources, a new id (90 %) | Held, 5126 → 5129 |
| 3515 | `mx28GK` removed with keep, Yes | the question names both masters; e:c and g:c −40, 2 → 3 entries (85 %) | Held |
| 3516 | `Light` added (filled from `Bold`) and current: `mx28f` into `mx28GL2` on `Bold` | f:c −60 there, the other two unchanged (88 %) | Held. `Light` started with `Bold`'s groups and values |
| 3517 | `@mx28GN`:`@mx28GR` −15 on `Regular` | the other two unchanged (90 %) | Held |
| 3518 | `Regular` clicked | gaps about 60, 100, 85 (80 %) | Held: about 60, 100, 88 |

`Bold` stayed the same through 3513 and in 3515. **Not run:** through an AI app (its server must be restarted first), a both group on a master that is not current, the other tools on three masters, saving.

### CO series, does FontLab say whether two masters match? 3519–3531 (2026-12-23, listener 0.293 / server 0.147 run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

The predictions stood in a finished reply before the build. The font of KN (`Regular`, `Bold`, `Light`), the only one open, `Regular` current; `mx29a`–`mx29k` made with `create_glyph`, `draw_path` and `add_component`, each master named, all read back `verified` (`mx29k`'s `Bold` stays empty). `Light` equals `Regular` in every glyph: a control in each. The edge is the colour of `Bold`'s row in LAYERS & MASTERS with `Regular` current, the glyph selected in the Font window and never opened; read as pixel values from screenshots (desktop control): green about 241, 252, 240; yellow 245, 247, 235; red 250, 240, 234. `mx29i` was judged by eye (its row holds a text line).

| # | Glyph, `Bold` differs by | Predicted: not strong | strong | edge | Edge seen | Calls (not strong, strong) |
|---|---|---|---|---|---|---|
| 3519 | `mx29a`, nothing (control) | true | true | green (90 %) | green: held | true, true: held |
| 3520 | `mx29b`, node positions only | true | true | green (85 %) | green: held | true, true: held |
| 3521 | `mx29c`, one extra node | false | false | red (75 %) | red: held | false, false: held |
| 3522 | `mx29d`, a line against a curve | true | false | yellow (55 %) | yellow: held | true, false: held |
| 3523 | `mx29e`, contour direction | true | false | yellow (40 %) | **green: not as predicted** | **true, true**: strong not as predicted |
| 3524 | `mx29f`, start point | true | false | yellow (40 %) | **green: not as predicted** | **true, true**: strong not as predicted |
| 3525 | `mx29g`, contour order, node counts 4, 3 against 3, 4 | false | false | red (60 %) | red: held | false, false: held |
| 3526 | `mx29h`, one extra contour | false | false | red (85 %) | red: held | false, false: held |
| 3527 | `mx29i`, a different component (4 nodes against 3) | false | false | red (55 %) | red: held | false, false: held |
| 3528 | `mx29j`, a smooth flag only | true | true | green (70 %) | green: held | true, true: held |
| 3529 | `mx29k`, `Bold` empty | false | false | red (80 %) | red: held | false, false: held |

`Light`'s row was green in all eleven. **Reading (one run):** the edge shows a different number of nodes or contours (red) and a line against a curve (yellow), but neither a reversed contour nor another start point. The calls ran afterwards, on the user's go: 44, one per request, `Regular` to `Bold` and back, the same answer both ways, no crash, no side effect, at most 0.02 ms (reading both layers 0.32 ms). They match the edge in all eleven: true, true is green; true, false yellow; false, false red.

**What FontLab interpolates** (desktop control; the predictions of 3530 and 3531 were written in chat in the middle of the turn, before the calls, but the saved transcript does not hold them, so they do not count as predictions stated beforehand). Font Info > Axes > Detect Axes gave a Weight axis (`Light` 300, `Regular` 400, `Bold` 700); widths of 500 set on all three masters; the `#instance` layer selected in LAYERS & MASTERS, which draws the interpolated glyphs (the slider alone did not).

| # | Step | Predicted | Result |
|---|---|---|---|
| 3530 | weight 551, about half way | `mx29a` the full rectangle (95 %); `mx29e`, reversed, a diagonal line without area (65 %); `mx29f`, start two nodes on, one point at (200, 200) (65 %) | Held: a rectangle, a thin diagonal, a dot; `mx29b` between its two widths |
| 3531 | "Sort contours and start nodes while auto-matching masters" on, weight 551, then 550 | `mx29f` repaired (70 %), `mx29e` repaired (50 %) | **Neither:** `mx29e` a diamond, `mx29f` still a dot. Switched off again |

**Reading:** FontLab calls `mx29e` and `mx29f` compatible, by the call and by the edge, and its interpolation destroys both. `mx29c` and `mx29d` look the same on both masters, so their pictures show nothing. **Not run:** contours of equal node counts in another order, open contours, Match Masters, the edge with another master current, an exported variable font.

### MA series, the warning when masters stop matching: 3532–3547 (2026-12-23, listener 0.294 to 0.296 / server 0.148 run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

The predictions were written in chat in the middle of the turn, before the calls, but the saved transcript does not hold them, so they do not count as predictions stated beforehand. The font of CO, `Regular` current, `Light` 300, `Regular` 400, `Bold` 700; glyphs `mx30a`–`mx30f`; screenshots for 3543–3545.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3532 | 0.294: `mx30a`, a rectangle and a circle, on `Regular`, then on `Bold` | `not_drawn`, `match`, no note (92 %) | Held, but **`#instance` stood among the masters**, and `X-Glyphbridge-Masters` said 4 |
| 3533 | on `Light`, the rectangle's start two nodes on | `probably_different` against both, a note (90 %) | Held |
| 3534 | `set_start_point` on `Light` | `match`, a note (88 %) | Held |
| 3535 | contour 0 reversed on `Regular`, and back | `different`, `match` (92 %) | Held |
| 3536 | a node inserted on `Regular`, and removed | `different` with the counts, `match` (90 %) | Held: 5 against 4 |
| 3537 | an edge to a curve on `Bold` | `line_against_curve` (88 %) | Held |
| 3538 | `move_nodes` | no such field (97 %) | Held |
| 3539 | `mx30b`, two rectangles, the other way about on `Bold` | `probably_different`, contours 0 and 1 (88 %) | Held; the edge of `Bold`'s row is green |
| 3540 | `add_component` on `Regular`, and removed | `not_drawn`, no note (85 %) | **Wrong after the add: `unknown`** (FontLab calls every component composite) |
| 3541 | 0.295: `create_glyph` | three layers, `master_count` 3 (95 %) | Held |
| 3542 | `mx29a` as a component on `Regular`, on `Bold`, `mx29t` on `Light` | `not_drawn` (92 %), `match` (85 %), `different` (90 %) | Held |
| 3543 | weight 551, `#instance` selected: `mx30b` | both rectangles on one spot, x 175–325 (85 %) | Held: one block |
| 3544 | the same: `mx30d`, a line against a bulging curve | the bulge about half, to x 425 (65 %) | Held, about 430 from the ruler |
| 3545 | reads while `#instance` is selected | the current master still `Regular` (50 %) | **No:** the masters read as unknown, the tab says "Unnamed: #instance". 0.296 refuses there (one width read) |
| 3546 | 0.296: contour 0 reversed on `Regular`, and back | `different` with a note, then matching again (93 %) | Held |
| 3547 | an edge to a curve on `Light` | `line_against_curve`, no note (90 %) | Held |

Every edit was `verified` and left FontLab on `Regular`; the calls took 57–122 ms. **Seen on the side:** `mx29i`, made of components (3527), read as plain contours on all three masters after a listener restart and later `create_glyph` calls ([WATCH-POINTS.md](WATCH-POINTS.md), components turned into plain contours). **Not run:** an AI app (run in MA2, below), the refusal of 0.296 on an edit, `expand_transformation`, open contours, a Power Brush shape, a real font, a glyph with many nodes, an exported variable font.

### MA2 series, the warning through Claude Code: 3548–3555 (2026-12-23, listener 0.296 / server 0.148, loaded after a restart of Claude Desktop, the session resumed; FontLab 8.9.5 in Demo mode; no File > Save stage)

The agent wrote predictions in chat in the middle of the turn, before the calls, but the saved transcript does not hold them, so they do not count and are left out here. The font of MA, `Regular` current; one glyph, `mx31a`, a rectangle 200 by 600 on each master.

| # | Tool call | Result |
|---|---|---|
| 3548 | `create_glyph` | The first call was refused, nothing changed: this server had not yet named the master `Regular` (known behaviour). The second: a layer for each of the 3 masters, no `#instance` |
| 3549 | `draw_polygon` on `Regular` | `not_drawn` twice, no note |
| 3550 | the same on `Bold` | `Regular` `match`, `Light` `not_drawn`, no note |
| 3551 | the same on `Light` | `match` twice, no note |
| 3552 | `insert_nodes` on `Regular` | `different` twice, a note: 5 nodes against 4 |
| 3553 | `remove_nodes`, the same node | `match` twice, a note that they match again |
| 3554 | `set_start_point` on `Light`, two nodes on | `probably_different` twice, a note |
| 3555 | the start point put back | `match` twice, a note that they match again |

Every edit was `verified` and left FontLab on `Regular`; `finish_changes` counted the 8 changes, record `complete`. The agent built the warning itself, so this shows that the replies arrive, not that another agent follows the note. **Not run:** the other AI apps, and everything else MA lists as not run.

### ALL series, one edit on every master: 3556–3565 (2026-12-23, listener 0.297 / server 0.149 run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

The predictions of 3556–3563 ended a turn, in the proposal the person approved; 3564 and 3565 were run without a counted prediction. The font of CO, `Regular` current. `mx32a`: a rectangle 600 high from x = 100, 200 wide on `Regular`, 300 on `Bold`, 100 on `Light`. The numbers given were those of `Regular`; every glyph was read on all three masters after each step.

| # | Step, `all_masters` | Predicted | Result |
|---|---|---|---|
| 3556 | `insert_nodes`, the middle of the bottom edge | x = 200, 250, 150; all `match` (90 %) | Held |
| 3557 | `remove_nodes`, that node | 4 nodes on each, all `match` (90 %) | Held |
| 3558 | the right edge to a curve, and back to a line | 6 nodes, then 4, all `match` (85 %) | Held: handles at y 198 and 402 on each |
| 3559 | contour reversed, then the start point two nodes on | all `match` after each (90 %) | Held |
| 3560 | a node on `Bold` alone, then `insert_nodes` on all | refused, naming `Bold`, nothing changed (95 %) | Held: "4 nodes on Regular and 5 on Bold" |
| 3561 | `mx32b`, whose bottom edge on `Light` is 1 unit long | refused, the other two unchanged (88 %) | Held, naming `Light` |
| 3562 | `remove_contours`, two contours | one question, one contour left on each (80 %) | Held, on `mx32e`: one question, answered Yes by the person; the inner contour gone and the outer one unchanged on each master. Run after 3565 |
| 3563 | after all of these | FontLab still on `Regular` (93 %) | Held |
| 3564 | `mx32c`, `set_smooth` at a corner before a curve, then again | — | Smooth on all three, the control point turned by the same amount; the second call refused: already so on every master |
| 3565 | `mx32d`, one contour of 400 nodes, `insert_nodes` | — | y = 524, 527, 521; 121 ms |

Every edit was `verified` on each master; the calls took 100–167 ms (3562: 16 s, with the wait for the answer), the refusals about 100. After 3564 the outline reads `unverified` on all three masters: FontLab's ink box lags after a node edit, as known. **Not run:** the question of 3562 answered No, unanswered, or with the glyph edited meanwhile (stubs only), a failure halfway (stubs only), the refusal of a likely mismatch, `master` together with `all_masters` (stubs only), several shapes or components, a glyph used in a composite, open contours, a real font, an AI app.

### ALL2 series, one edit on every master through Claude Code: 3566–3578 (2026-12-23, listener 0.297 / server 0.149, 3574–3578 as a script on server 0.150; FontLab 8.9.5 in Demo mode; no File > Save stage)

**3566.** The person asked in chat for a node in the middle of the bottom edge of `mx32c` on all masters. The agent wrote the prediction in chat before the call, without a percentage; the saved transcript holds it. The open font "Unnamed Regular", three masters, `Regular` current; `mx32c` as 3564 left it. The agent read the glyph on `Regular` only.

| # | Tool call | Predicted | Result |
|---|---|---|---|
| 3566 | `insert_nodes` with `all_masters`, the middle of the straight bottom edge, numbers of `Regular` | x = 200 on `Regular`, 250 on `Bold`, 150 on `Light`, y = 0; the masters still match | Held: those places in `per_master`, `verified`, `match` twice, FontLab still on `Regular` |

`finish_changes` counted one change, record `complete`. The places come from the tool's own re-read; no separate outline read or screenshot was made afterwards. Before the call the outline read was `unverified`: FontLab's ink width lagged, as after 3564.

**3567–3572.** Autonomous mode, the same font, `Regular` current. The agent wrote a prediction in chat before each call, but the saved transcript does not hold them, so they do not count and are left out here. `mx33a`: a rectangle 600 high from x = 100, 200 wide on `Regular`, 300 on `Bold`, 100 on `Light`. `mx33b_yes`: a rectangle with a rectangular hole, other widths on each master. The numbers given were those of `Regular`.

| # | Tool call, `all_masters` | Result |
|---|---|---|
| 3567 | `convert_segments`, the right edge to a curve | 6 nodes on each; control points at y 198 and 402, x = 300, 400, 200 (`Regular`, `Bold`, `Light`) |
| 3568 | `set_smooth`, the bottom right corner | the lower control point turned to (498, 0), (598, 0), (398, 0) |
| 3569 | `set_start_point` to the top right corner | the start at y = 600, x = 300, 400, 200 |
| 3570 | `reverse_contours` | the order reversed, the start kept; `per_master` was empty for each master, though the reply asks the agent to compare the places in it |
| 3571 | `remove_nodes`, the top left corner | 5 nodes on each, a line in its place |
| 3572 | `mx33b_yes` with another start point on `Light` alone, then `insert_nodes` | refused, nothing inserted: "Regular against Light: contour 0 probably starts at another node" |

Every edit was `verified`, left the masters matching (`match` twice) and FontLab on `Regular`. After 3572 the start point on `Light` was put back, and `get_glyph_outline` read both glyphs `verified` on all three masters, with the nodes expected from the steps above. `finish_changes` counted 15 changes, the preparation included, record `complete`.

**3573–3576.** 3573 through Claude Code; the others as a script that calls the server's tool functions, because Claude Code runs an agent's calls one after another, so an agent cannot click a question its own call opened. `mx33c_noanswer` and `mx33d_no` were drawn as `mx33b_yes`.

| # | Step, `all_masters` | Predicted | Result |
|---|---|---|---|
| 3573 | `remove_contours`, the hole of `mx33b_yes`, answered Yes | the hole gone and the outer contour unchanged on each master, all matching, FontLab still on `Regular` (90 %) | Held. The agent had meant to let this question close by itself; a Yes came after about 19 s, not from the agent, which did not see this question |
| 3574 | server 0.150: `reverse_contours` on `mx33a` | — | `per_master` gives the start on each: (300, 600), (400, 600), (200, 600) |
| 3575 | `remove_contours` on `mx33c_noanswer`, nobody clicks | one question naming all three masters; after 45 s not answered, nothing changed (90 %) | Held: closed after 45.1 s, `not_answered_in_time`. The question named `Regular`, `Bold` and `Light` (screenshot) |
| 3576 | the same on `mx33d_no`, No | declined, nothing changed (94 %) | Held: the agent clicked No by desktop control, at the user's request |

The saved transcript holds the predictions of 3573, 3575 (written under the number 3574) and 3576 before their runs; 3574's is not in it. After each run the glyphs were read `verified` on all three masters, with the nodes expected.

**3577–3578, can the glyph be edited while the question is open?** `mx34a_yes`, drawn as `mx33b_yes`, open in the glyph window on `Regular`; clicks and drags by desktop control. The agent wrote predictions in chat, but the saved transcript does not hold them, so they do not count and are left out here.

| # | Step | Result |
|---|---|---|
| 3577 | control, no question open: the top right node dragged up | moved from (400, 600) to (398, 700), read `verified` |
| 3578 | `remove_contours` with `all_masters`; while the question was open the same node dragged again and the master `Bold` clicked, then Yes | the drag moved nothing and `Regular` stayed selected (screenshots); after the Yes the hole was gone on all three masters, the outer contour as before, the node still at (398, 700) |

Reading (one run): FontLab's window takes no edit while the question is open, so a person at that window cannot reach the check that reads everything again after a Yes. The check stays as a safety net, stub-tested only. The click on `Bold` had no control. **Not run:** an edit by a script or plug-in running inside FontLab while the question is open, macOS, other AI apps, server 0.150 in an AI app, and what else ALL lists as not run, the likely mismatch aside.

### ALL3 series, one edit on every master on harder glyphs: 3579–3593 (2026-12-23, server 0.150 as a script, listener 0.297, 0.298 from 3586; FontLab 8.9.5 in Demo mode; no File > Save stage)

The font of ALL2, three masters, `Regular` current; every call with `all_masters` unless said otherwise. Values are for `Regular` / `Bold` / `Light`. The agent wrote predictions in chat, but the saved transcript does not hold them, so they do not count and are left out; 3583 and 3588 did not go as the agent expected. `mx35a_yes`: a rectangle and, offset, a component of `mx35s`; `mx35k`: that component alone; `mx35o`, `mx36o`, `mx36c`: open contours; `mx37a_yes`: two plain elements, the second drawn by the agent in FontLab on each master (Element > New > Element, Rectangle tool); `mx38a_yes`: one rectangle.

| # | Step | Result |
|---|---|---|
| 3579 | `insert_nodes` in the plain shape beside the component | x = 100 / 150 / 50; the component unchanged |
| 3580 | `insert_nodes` in the component's contour | refused, naming `mx35s`; nothing changed |
| 3581 | `convert_segments`, `set_smooth`, `reverse_contours`, `set_start_point` on the plain shape | each `verified` |
| 3582 | `insert_nodes` in the source `mx35s` | both composites show it, x = 450 / 575 / 325, `verified` and in step on each master |
| 3583 | `insert_nodes` in the last segment of the open `mx35o` | **refused:** "FontLab gave no usable position for its segment ([1.0, 1.0])"; the same on one master alone (`mx35p`), where the first and middle segments work. Fixed in 0.298 |
| 3584 | `reverse_contours` on `mx35o` | starts at x = 400 / 500 / 300, still open |
| 3585 | `set_start_point` on `mx35o` | refused: closed contours only |
| 3586 | 0.298: 3583 again, on `mx36o` | (250, 500) / (300, 500) / (200, 500), still open |
| 3587 | the same on a curve, `mx36c` | (190, 510) / (240, 510) / (140, 510), on the old curve's middle |
| 3588 | `remove_contours`, the plain shape's only contour in `mx35a_yes`, Yes by the agent | **failed on `Regular`:** the contour gone, an empty shape left ("2 shape(s) after the edit, 1 expected"); stopped there, `Bold` and `Light` unchanged. Still there at a later request |
| 3589 | the same on `mx38a_yes`, `Regular` only, no `all_masters` | **the same failure:** 0 contours, 1 shape |
| 3590 | `draw_path` into `mx38a_yes` on `Regular` | refused: the layer is not known to be empty |
| 3591 | `add_contours` there with `expected_contours` 0 | refused: it takes 1 or more |
| 3592 | `insert_nodes` in both shapes of `mx37a_yes` in one call | x = 100 / 150 / 50 and 917 / 966 / 872 |
| 3593 | `reverse_contours` on both | reversed, the starts kept |

Every accepted edit was `verified`, left the masters matching and read back `verified` on each master. Reading (one run each): the tools work with `all_masters` beside components, across two plain shapes, on open contours and on a composite's source. **Not run:** rotated or mirrored components, a Power Brush shape, a real font, `remove_contours` in a shape that keeps a contour beside others, other AI apps.

### ES series, the empty shape on several masters: 3594–3597 (2026-12-23, listener 0.299 for 3594, 0.300 after; server 0.150 as a script; FontLab 8.9.5 in Demo mode; no File > Save stage)

After ALL3 3588–3590. The probe ran on the user's go-ahead. The font of ALL3, `Regular` current. The agent wrote predictions in chat, but the saved transcript does not hold them, so they do not count and are left out.

| # | Step | Result |
|---|---|---|
| 3594 | probe `/debug/tryedit?stage=removeshape` on `mx38a_yes`, whose `Regular` layer held the empty shape of 3589 | `layer.removeShape(shape, False)`: 1 shape before, 0 after and after the sync; no side effect, `Bold` and `Light` unchanged |
| 3595 | 0.300: `remove_contours` with `all_masters`, the plain shape beside a component in `mx39a_yes`, Yes by the agent | `verified`; only the component left on each master, in step, all matching |
| 3596 | the same on `mx39b_yes`, one rectangle alone, Yes by the agent | `verified`; empty on every master |
| 3597 | `draw_path` on `Regular` into `mx39b_yes` and into `mx38a_yes` | both drawn, `verified`, 1 shape |

`change_record` `complete`. Reading (one run each): on several masters FontLab's sync leaves an emptied shape, and one `removeShape` after the sync takes it away. Why the sync differs from one master (1715) is not known. `mx35a_yes` still holds the empty shape of 3588. **Not run:** a named master that is not current, two shapes emptied in one call, a real font.

### ALL4 series, `all_masters` for components, expansion and kerning groups: 3598–3613 (2026-12-23, listener 0.301 / server 0.151, 3613 on 0.302 / 0.152, run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

Autonomous mode. The predictions stood in a finished reply (the build proposal) before the build. A font from `create_font` ("Glyphbridge Test ALL4", Encoding None), masters `Light` and `Bold` added with Add Layer (All glyphs, Add font master, not filled) by desktop control; `#instance` appeared in LAYERS & MASTERS. `Bold` was FontLab's current master at every tool call (`Regular` was clicked to set its offset). Element transforms set in the glyph window's element bar, and dialogs answered, by the agent.

| # | Step, `all_masters` | Predicted | Result |
|---|---|---|---|
| 3598 | remove the accent from a composite; its x is 157 / 182 / 166 on `Regular` / `Bold` / `Light`, y 400 | gone on all, base and width unchanged, current master unchanged (88 %) | Held, `verified` |
| 3599 | one master uses another source | refused, naming it (90 %) | Held, naming `Bold` and `Regular`; nothing changed |
| 3600 | a source used twice, one copy named | refused (92 %) | Held |
| 3601 | preview: a rectangle x 100–300, `Regular` offset 10, `Bold` 110 % wide, `Light` none | `Regular` 110–310; `Light` nothing to expand (85 %) | Held; `Bold` 110–330 |
| 3602 | apply it | `verified` on both, `Light` unchanged, one change (80 %) | Held |
| 3603 | Edit > Undo once, `Bold` shown | does not restore both masters (60 %) | Held: `Bold`'s transform came back, `Regular` stayed expanded |
| 3604 | `Bold` mirrored (width −100 %), expanded | `masters_match` warns about direction (55 %) | Held: "contour 0 runs the other way round" |
| 3605 | `Bold` set to 120 % after a preview that read 110 % | refused (93 %) | Held, naming both transforms; nothing changed |
| 3606 | create a left group of two glyphs | on all three (85 %) | Held, read on each master |
| 3607 | add a third glyph | on all three (85 %) | Held |
| 3608 | a fourth added on `Bold` alone (`master`), then rename | refused, naming `Bold` (93 %) | Held: the reply lists each master's members |
| 3609 | the fourth removed on `Bold`, then rename | renamed on all (85 %) | Held |
| 3610 | remove with pairs deleted, nobody answers; values -10 / -20 / -30 | nothing changes (85 %) | Held |
| 3611 | the same, No | nothing changes (85 %) | Held; the question named all three masters |
| 3612 | the same, Yes | group and values gone on all (85 %) | Held |
| 3613 | after the fixes of 0.302: rename a group | renamed on all three, same members, `Bold` stays current (90 %; written in chat mid-turn) | Held |

**Not run:** a failure halfway, `existing`, `pairs` "keep", a list of glyphs, an edit while the question is open, an AI app. The Undo sentence written after 3603 has not been read live.

### OV series, accents that stick out past their base: 3614–3626 (2026-12-23, listener 0.302; server 0.152 for 3614–3621, 0.153 for 3622–3626, run as a script; FontLab 8.9.5 in Demo mode; no File > Save stage; reads only)

Autonomous mode. Predictions written in chat before each run (found in the saved transcript). Temporary copies of Windows' Arial Regular and Gabriola, opened by desktop control, Encoding None, one master, nothing changed. "Marked" means the TrueType flag "use my metrics" on the first component, read from the font file with fontTools.

| # | Read | Predicted | Result |
|---|---|---|---|
| 3614 | Arial `I` | `verified`, 191 / 184, ink 194 | Held |
| 3615 | `Iacute` | `unverified`; FontLab's 191 / 184 / 194 as `I`; nodes x 141–510 (80 %) | Held; FontLab's ink box 141–510, 0–1836, equals the nodes' |
| 3616 | `Icircumflex` | the same values; nodes x −32 to 601 (80 %) | Held |
| 3617 | `icircumflex` | 198 / 191 / 180 as `dotlessi`; nodes x −17 to 616 (75 %) | Held |
| 3618 | `Eacute`, the accent inside | `verified`, 162 / 110 / 1094 (90 %) | Held |
| 3619 | `IJ`, `ij`, `ldot`, `uni01C4`, `uni1F8A`: stick out, not marked | all `verified` (80 %) | **Wrong for `uni1F8A`** (its base alone counts); the other four held. The flag is not the rule |
| 3620 | `Idotaccent` and two others, marked | `unverified`, the box of component 0 (80 %) | `Idotaccent` held; the other two names do not exist in FontLab (named by fontTools) |
| 3621 | 60 more marked glyphs | as 3620 for at least 57 (75 %) | **Wrong:** 19 names do not exist; of 41, 33 as predicted, `uni1E39` by component 1, seven `verified`, **two of them (`aogonek`, `uniFEF7`) against FontLab's own ink box** |
| 3622 | 0.153: the six wrongly placed glyphs | the accent moves to FontLab's place, `verified` (92 %) | Held, 6 of 6 |
| 3623 | Arial's 245 Latin letters to U+017F, old and new code on the same replies | none worse; 15–30 become `verified`; none `verified` against the ink box (85 %) | Held: 21, and 3 accents moved; none left `unverified` |
| 3624 | every 9th of Arial's 2,671 letters (297) | the same; at most 5 left `unverified` (75 %) | Held: 18 become `verified`, none left |
| 3625 | Gabriola, 382 letters | over 85 % of the `unverified` become `verified`, none worse (75 %) | Held: 72 of 72 |
| 3626 | `measure_pair_spacing`, Gabriola `T:Iacute`, `Icircumflex:Icircumflex`, `Eacute:Iacute` | `verified` with a suggestion, before `unverified` (85 %) | Held: 50 (collides), 0 (collides), 13; the gaps unchanged |

After 3621, not predicted: a wider look at Arial's marked glyphs. Every component left out was an accent or mark by its name (`acute`, `ogonek`, `uni0654`, `uni05B9`, …); every component that set an edge was a letter or a glyph with a name such as `_1157`. The elements counted explained both sidebearings of every glyph read. 6 of the 51 glyphs read then were `verified` against FontLab's ink box. **Not run:** an AI app, several masters, a mark in a font whose accents have other names, a scaled accent that sticks out.

### ACC series, accents that stick out on two masters: 3627–3641 (2026-12-24, listener 0.302; 3627–3633 through Claude Code on server 0.153, 3634–3636 as a script on 0.154, 3637–3641 through Claude Code on 0.154; FontLab 8.9.5 in Demo mode; no File > Save stage)

The predictions of 3627–3633 stood in a finished reply before the run; those of 3634–3641 were written in chat in the middle of a turn, before the calls. The font: `create_font`, "Glyphbridge Test ACC", Encoding None in a screenshot; the master `Bold` added with Add Layer (All glyphs, Add font master, Skip, not filled) and the later switch to `Regular` by desktop control. Straight contours, `Regular` / `Bold`: `I` x 100–180 / 80–220, width 280 / 300; `acute` and `zzmark`, one shape, a slanted bar x 0–200 / 0–240 above it, width 200 / 240; `ogonek` x 100–170 / 80–180 below the baseline. Composites: `Iacute` (`I` + `acute`, dx 60 / 40), `Izz` (the same with `zzmark`), `Iogonek` (`I` + `ogonek`, dx 60 / 90), `Idouble` (`I` + `I`, dx 150 / 180). FontLab gave `acute`, `ogonek`, `Iacute` and `Iogonek` their Unicode values, `zzmark`, `Izz` and `Idouble` none.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3627 | `create_font` | one master, Encoding None (95 %) | Held |
| 3628 | `Bold` added | `Bold` current (90 %) | Held; the first `create_glyph` was refused once by the master check, as designed |
| 3629 | glyphs, drawings, widths and components, `master` named | all `verified`, `Bold` stays current (90 %) | Held. `width_set_by_build` was 280 / 300, the width of `I`, not 500 |
| 3630 | outline and sidebearings of the four composites on `Bold`, current | left / right / ink: `Iacute` and `Iogonek` 80 / 80 / 140 with `sidebearings_leave_out`, `Izz` 40 / 20 / 240, `Idouble` 80 / 80 / 320 (80 %; `Izz` 75 %) | Held, all `verified`; FontLab's bottom bar gave 80 / 300 / 80 for `Iacute` |
| 3631 | the same on `Regular`, not current | the accent counted: `Iacute` and `Izz` 60 / 20 / 200, `Iogonek` 100 / 50 / 130, `Idouble` 100 / 100 / 230, no `sidebearings_leave_out` (90 %) | Held, all `verified` |
| 3632 | `Regular` clicked current; both reads again | the masters change places: on `Regular` `Iacute` and `Iogonek` 100 / 100 / 80; on `Bold` `Iacute` 40 / 20 / 240, `Iogonek` 80 / 30 / 190; `Izz` and `Idouble` unchanged (85 %) | Held, all `verified`; the bottom bar gave 100 / 280 / 100 for `Iacute` |
| 3633 | `measure_pair_spacing` `Iacute:Iacute` on both masters, with `Bold` and then `Regular` current | `verified`, smallest gap 200 / 160 (85 %) | Held, the same both times |
| 3634 | 0.154, `Regular` current: outline of `Iacute` | the same values; on `Bold` the new `sidebearings_note` (95 %) | Held |
| 3635 | `get_glyph_sidebearings` of `Iacute` | on `Bold` `margins_source` and the new note, on `Regular` neither (95 %) | Held |
| 3636 | control: `I` on `Bold` | 80 / 80 / 140, no `sidebearings_note` in the outline (95 %) | Held |
| 3637 | after a restart of Claude Desktop, `Regular` current: both reads of `Iacute` on `Bold` | as 3634 and 3635 (97 %) | Held |
| 3638 | the same on `Regular` | 100 / 100 / 80, `sidebearings_leave_out`, no `margins_source` (97 %) | Held |
| 3639 | new `Iaq` = `I` + `acute` (dx 60, width 280, no Unicode value), sidebearings | the accent left out, 100 / 100 / 80 (85 %) | Held: the composite's name does not matter |
| 3640 | `zzmark` alone given U+02C7; `Izz`, and a new `Izy` built the same way after it | still counted, 60 / 20 / 200 (55 %) | Held, both |
| 3641 | the Unicode value of `acute` alone removed; `Iacute`, and a new `Iar` built after it | still left out, 100 / 100 / 80 (65 %) | Held, both |

**What it shows:** the shape, place and width of an accent do not make FontLab leave it out, since `zzmark` counts, nor does its Unicode value (3640, 3641) or the composite's name (3639); its own glyph name does. Two names tried, no anchors in the font. **Not run:** an accent renamed after it was made, which names FontLab knows, three masters, curves, a scaled accent, other AI apps.

### GT2 series, a table of the whole font: 3642–3651 (2026-12-24, listener 0.302 for 3642, 0.303 after it; the gated probe `/debug/tryglyphtable` after the user's go; server 0.154; FontLab 8.9.5 in Demo mode; no File > Save stage)

Every prediction stood in a finished reply before the run. 3650 was run first, in the ACC font (`Regular` current); 3643–3644 in a new `create_font` font, Encoding None, by desktop control: `gt2_a` and `gt2_b` made with Create Blank, one Power Brush stroke each, `gt2_b` opened after `gt2_a` in the same tab (DL4r1's recipe), the reads straight after its stroke; 3645–3649 and 3651 on Arial Normal opened from the system. The predictions for Arial came from the installed font file. 14 probe calls; every font closed without saving.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3642 | `/debug/objdir` on a glyph, `/debug/moddir` on `fgGlyph`, `/debug/classdir` on `flGlyph`: codepoint members | `fgGlyph` has `unicodes` (85 %); `flGlyph` has one too (75 %) | Held for `fgGlyph`: `unicode` "(int/Nothing) first glyph's unicode", `unicodes` "([ int ]) unicode's list". **Wrong for `flGlyph`:** it has no codepoint member |
| 3643 | the armed `gt2_a` read twice | intact (80 %) | Held: 46 nodes, 13 with fractions, 12 smooth, `is_composite` true, both times |
| 3644a | `which=primary`: `glyph.unicode` of all 4 glyphs; both brush glyphs read | intact (65 %) | Held, every node the same |
| 3644b | `which=list`: `glyph.unicodes` of all 4; both read | intact (65 %) | Held, every node the same |
| 3644c | control: `set_glyph_unicode` `gt2_k` 57344 | `gt2_a` flattened (75 %) | Held: 0 with fractions, `is_composite` false. `gt2_b`, the glyph in front, stayed intact |
| 3645 | codepoint lists of `I`, `space`, `hyphen`, `semicolon` | 0049; 0020 + 00A0; 002D + 00AD; 003B + 037E (70 %) | Held; a real `list` of ints |
| 3646 | columns of `.notdef`, `space`, `I`, `Iacute` | widths 1536, 569, 569, 569; own contours 2, 0, 1, 0; `Iacute` = `I` + `acute`, 2 component contours (85 %) | Held; `space` is `empty`, not `no layer` |
| 3647 | the first 100, timed | 2 composites, 3 empty, 2 without Unicode (75 %); under 0.5 s (65 %) | 2 and 3 held, 0.0018 s; **3 without Unicode, not 2** |
| 3648 | the first 500, 399 of them read for the first time | 177 composites, 3 empty, 5 without Unicode (70 %); under 2 s (60 %); under 20 MB more (55 %) | 177 and 3 held, 0.010 s, the whole request 0.08 s, 304.0 to 304.9 MB; **6 without Unicode, not 5** |
| 3649 | the same 500 again | the same rows (95 %), no slower (80 %) | Held: identical, 0.006 s, no new wrapper |
| 3650 | a glyph 300 wide on `Regular`, 400 on `Bold`, `Regular` current | each master its own (90 %) | Held |
| 3651 | Arial's glyph count and changed icon | 4,652, not marked (90 %) | Held: grey icon, and it closed without a save question |

**The two wrong counts were the prediction's fault:** its script had left out `.notdef`; counted right, the file gives 3 and 6. Afterwards the 500 rows were compared with the font file by index: no difference in width, contours, number of components or (where the source was among the 500) component name.

**What it shows:** codepoints can be read only from the legacy glyph object, and reading them on every glyph, one or all, does not flatten an armed Power Brush glyph; what does in `set_glyph_unicode` is one of its other steps. The columns cost about 0.02 ms a glyph; listing the names of 4,652 glyphs, 0.05 s, is the larger part. **Not run:** a real `unreadable` glyph, `stage=columns` on an armed glyph, macOS.

**The tool, 3652–3658** (the same day, listener 0.304, server 0.155's own function run as a script; **no prediction counts here:** the saved transcript holds none before the calls, so the column gives expected values, for Arial those counted from the font file before the run; Arial Normal, then a `create_font` font with `Bold` added by Add Layer, `Bold` current; closed without saving)

| # | Step | Expected | Result |
|---|---|---|---|
| 3652 | Arial, `limit=0` | 4,652 glyphs, 4 empty, 0 `no_layer`, 2,030 composites, 1,245 without Unicode, 99 with several, 0 Power Brush, 0 unreadable; under 2 s | The same but for **15 empty, not 4**; 0.52 s, 376 characters |
| 3653 | `uses="acute"` | 122 | The same |
| 3654 | `kind="empty"` | `_001`, `_002`, `space`, `uni200B` | **Not the same:** also `uni2000` to `uni200A`. In the file each holds one contour of a single point at (0, 0), which FontLab does not keep: they are empty |
| 3655 | `glyphs=["Iacute", "zz"]` | 00CD, 569, `I` + `acute`; `zz` in `not_found` | The same |
| 3656 | `kind="no_unicode"` in pages of 500 | 3 pages, 1,245 names, none twice | The same: 500, 500, 245 |
| 3657 | all 4,652 rows against the font file | the same widths, contours and components | The same but for the 11 glyphs of 3654; codepoints the same too |
| 3658 | two masters, a glyph 300 / 400 wide: no master named, `Regular`, `Bold`, `Light` | 400, 300, 400, refused; `Bold` stays current; `.notdef` `no layer` on `Regular`, `empty` on `Bold` | The same |

**Through Claude Code, 3659–3661** (the same day, after a restart of Claude Desktop alone; server 0.155, listener 0.304; the predictions in a finished reply before the restart; Arial Normal, closed without a save question)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3659 | `limit=0` | 4,652 glyphs, 15 empty, 2,030 composites, 1,245 without Unicode, 99 with several (95 %) | Held |
| 3660 | `uses="acute"` | 122 on one page (95 %) | Held |
| 3661 | no parameter | 200 rows, `next_start` 200, the reply shown in full (85 %) | Held |

A page of 200 rows was 8,802 characters. **Not run:** another AI app, a page of 500 rows in an AI app, a font that needs more than 30 s, several fonts open, three masters.

### AN4 series, reading anchors and guides: 3662–3672 (2026-12-24, listener 0.305, server 0.156's own function run as a script; FontLab 8.9.5 in Demo mode; no File > Save stage)

The predictions stood in a finished reply before the build. `create_font` fonts; anchors, guides, the pin, the master `Bold` and the brush strokes by desktop control; positions compared with FontLab's own readouts on the live screen. Every font closed without saving. Order: 3662–3665, 3669, 3667, 3668, 3666, 3670–3672.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3662 | names only: guide members of `flPackage` | one exists (70 %) | Held: `guidelines`, "list(flGuideLine)"; also `allGuidelines`, `guidelinesHost`, `hasGuides`. Nothing called |
| 3663 | `ga1_a`: `top` (326, 399), `bottom` (250, 0), a vertical guide at 697, one through (−73, 0) at 12° | FontLab's values (90 %) | Positions held. **The angle was wrong:** 1.362 for 12°, 1.920 for −20°, 0 for 90°, −1.571 for the vertical guide: radians from the horizontal, where FontLab's panel shows degrees from the vertical. Converted in the server; read again as 12 and 0 |
| 3664 | the empty `ga1_e`; `.notdef` | empty lists; `no layer` (95 %) | Held |
| 3665 | the vertical guide copied to the font | the copy not listed (90 %) | Held; after 3669 both were on screen, the font's at 697, the glyph's at 727 |
| 3666 | `Bold` with its own square and `top` (250, 500), current | each master its own, FontLab stays (90 %) | Held |
| 3667 | `add_component` `ga1_a` into the empty `ga1_c` | none of its own, the source named (85 %) | Held. `width_set_by_build` was 530, the width of `ga1_a`, on one master |
| 3668 | `width/2` as the X expression of `bottom` | position and expression (60 %) | Held: 265 of 530, `width/2`, as on screen |
| 3669 | `set_glyph_sidebearings`, left 100 to 130 | anchors and both guides 30 further right (90 %) | Held |
| 3670 | an armed Power Brush glyph (GT2's recipe); then `get_glyph_table`; then the control `set_glyph_unicode` on another glyph | intact after the read (90 %) | Held, after both tools, every node the same; the control flattened it |
| 3671 | Arial `A` | an anchor at (660, 1556) (45 %) | Held: 12 anchors |
| 3672 | Arial, the overview | under 2 s (70 %); not marked as changed (95 %) | Held: 0.7 s; grey icon, closed without a question |

Not predicted: a pin added to `ga1_a` is not in `anchors()`. All 11,971 anchors of Arial, in 1,977 glyphs, sit at the positions its GPOS table gives (mark to base, to ligature and to mark), compared glyph by glyph with the font file.

**What it shows:** FontLab makes anchors from the mark positions of a finished font and names them itself (`t.uni0302`, on the mark `_t.uni0302`). **Not run:** another AI app, another finished font, a locked or coloured guide, a guide with an expression, three masters, macOS.

**Through Claude Code, 3673–3675** (the same day, after a restart of Claude Desktop alone; server 0.156, listener 0.305; the predictions in a finished reply before the restart; Arial Regular, closed without a save question)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3673 | no parameter | 1,977 glyphs with anchors, none with guides, the reply shown in full (90 %) | Held |
| 3674 | `glyphs=["A", "acutecomb"]` | 12 anchors, one at (660, 1556); 4 anchors, one at (−275, 1547) (95 %) | Held; two of the mark's anchors are at that point |
| 3675 | `anchor="t.uni0302"`, `limit=50` | 734 matched, `next_start` 50 (90 %) | Held |

### AN5 series, font guides: 3676–3687 (2026-12-24, listener 0.306, from 3683 on 0.307, the gated probe `/debug/tryfontguides` after the user's go; FontLab 8.9.5 in Demo mode; no File > Save stage)

The predictions stood in a finished reply before the build. Two `create_font` fonts, Encoding None, and Arial; the guides, the master `Bold` and the brush strokes by desktop control. Every font closed without saving.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3676 | a new font without guides | `hasGuides` false; a real, empty list (75 %) | `hasGuides` held. **The list was not empty:** six `flObject`, named `m`, `x_height`, `caps_height`, `baseline`, `descender`, `ascender`; every other member failed ("'flObject' object has no attribute 'centerPoint'") |
| 3677 | control: a guide at 647 on `fg1_a` only | the font's list stays empty (85 %) | The same six, `hasGuides` false: the glyph's guide is not listed; `/glyph/anchors` gave it at 647 |
| 3678 | the guide moved to 400, Copy to font | one entry, x 400, vertical (80 %) | One entry more, without a name; `hasGuides` true. **Its position could not be read** |
| 3679 | a guide at 12°, copied to the font | converts to 12° (75 %) | Not run: the probe cannot read an angle |
| 3680 | master `Bold` added; a guide at 647 copied to the font there; read with each master current | the same guides both times (60 %) | **Refuted:** 7 entries on `Bold` when it was made, 8 after the copy, 7 on `Regular`, 8 on `Bold` again. On screen the line at 647 was missing on `Regular`, the one at 400 stood on both |
| 3681 | an armed Power Brush glyph; the probe four times; the control `set_glyph_unicode` on another glyph | intact (90 %); then flattened (85 %) | Held, both: every node the same, then 0 of 46 with fractions |
| 3682 | Arial | an empty list (65 %); under 0.1 s, not marked as changed (90 %) | The six metric lines, `hasGuides` false; under 0.1 s; grey icon, closed without a question |

**What it shows:** what FontLab calls a font guide belongs to one master. **Not run:** the position of a font guide, the guides of a master that is not current, a named or locked font guide, macOS.

**The conversion, 3683–3687** (the same day, listener 0.307, `stage=convert`, after the user's go; the predictions in a finished reply before the build; a new `create_font` font, closed without saving)

| # | Step | Predicted | Result |
|---|---|---|---|
| 3683 | the six metric lines of a new font through `flGuideLine(<flObject>)`, one per request | no crash (80 %); baseline 0, ascender and descender as in Font Info (75 %) | No crash. **Refuted:** "TypeError: Error creating object of type flGuideLine" for each |
| 3684 | a guide at 400, copied to the font | x 400, vertical (75 %) | **Refuted:** the same error; the list still had its 7 entries |
| 3685–3687 | a guide at 12°; `Bold` with its own guide; an armed Power Brush glyph | converts to 12° (75 %); each its own (85 %); intact (85 %) | Not run: nothing to read without the conversion |

The first baseline call came before the guide was made, the other five metric lines after it.

### OF series, OpenType features and classes: 3688–3702 (2026-12-24, listener 0.307, the gated probes `/debug/features` and `/debug/trykerngroups` after the user's go; FontLab 8.9.5 in Demo mode; no File > Save stage; one run each)

The predictions stood in a finished reply before the first call. Control numbers: Arial 7.07 and Calibri 6.27 read from their files with fontTools. Panels were read from screenshots. Arial and Calibri closed without a save question; the third font, made with `create_font` (Encoding None; `a`, `a.alt`), with Don't Save. The number of features was the same before and after every read.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3688 | Arial, `stage=tags` | 29, in the order of 231 | Held |
| 3689 | Arial `smcp`, `shape` | opens with `feature smcp {`, "Lookups: 3" | Held; 771 characters, 38 lines |
| 3690 | `smcp`, lines with `sub`, `lookup` | 211 rules, one per line | **Refuted:** three lines, `sub @smcp by @smcp2;`, `sub @smcp3 by @smcp4;`, `sub @smcp5 by @smcp6;` |
| 3691 | `ss02`, the same | 161 rules | **Refuted:** no `sub`; three times `lookup ss02_unic;` |
| 3692 | `unic`, the same | the 161 written out again | **Refuted:** the same reference, three times |
| 3693 | `locl`, lines with `language`, `script`, `sub` | `TRK` and `LTH` named; 20 rules | Both named, with `SND`, `URD`, `FAR`, `MLY`. **Not 20 lines but six**, lists and classes among them (`sub i by i.1;` under `TRK`) |
| 3694 | `liga`, lines with `sub`, `lookup`, `f` | at least 17, no Latin `f` | Held: 17, none with `f`; one reference, `dlig_arab_liga_arab_1` |
| 3695 | `smcp`, lines with `a` | exactly one | **Refuted:** none; `a` stands only in a class |
| 3696 | Calibri, `stage=tags` | 39 | Held |
| 3697 | Calibri `liga`, lines with `f`, `t`, `sub` | `f i`, `t i`, `t t i` | Held: `t t i` in the reply (cut at 20 lines), `sub f i by fi;` and `sub t i by t_i;` in the Features panel; 18,661 characters, 398 lines, 256 with `sub` |
| 3698 | names only: `flPackage` | nothing that gives the feature text | Held as far as names show: `featuresContainer` is documented as `flObject featuresContainer()`; not called |
| 3699 | the new font | no features | Held |
| 3700 | `ss01` added in the Features panel, `sub a by a.alt;` typed, cursor still in the editor | `ss01` missing | **Refuted:** `ss01` listed at once with FontLab's template, but without the typed line. After a click on a glyph the line was there, not compiled |
| 3701 | compiled | the typed text | Held; the same 83 characters as before compiling |
| 3702 | an OpenType class `otcls` and a glyph tag `gtag`, each holding `a`; `getAllGroups()` | the class with the kerning flag false; the tag not listed | Held: one entry, `otcls`, `mark` 0 |

**Seen in Arial's panels (screenshots, no probe):** the block `lookup ss02_unic {` stands in the Features panel's PREFIX, before the first feature. The Classes panel (132 classes), filtered by `aacute`, showed the OpenType classes `smcp5` (130 glyphs), `ss02_unic` (161) and `ss03` (45): the counts of the lookups in the font file.

**The shared code, 3703–3714** (the same day, listener 0.308, `stage=prefix` and `stage=prefixlines`, one `get_prefix()` each, after the user's go; one run each; Arial, then two `create_font` fonts, Encoding None)

**The "Predicted" entries of this table do not count as stated beforehand:** they were written in chat in the middle of a turn, and the saved transcript does not hold them (checked 2026-12-24; an earlier note here said it did).

| # | Step | Predicted (not counted) | Result |
|---|---|---|---|
| 3703 | Arial, `stage=prefix` | no crash (85 %); about 3,210 lines, 97 lookup blocks, 4 of them shared by features (70 %) | No crash. 134,403 characters, 3,270 lines. **80 blocks, not 97;** the 4 shared ones among them (`dlig_arab_liga_arab_1`, `calt_arab_rclt_arab_1`, `salt_ss01`, `ss02_unic`). 60 class definitions stand first |
| 3704 | Arial, lines with `ss02_unic`, `@ss02_unic` | the block's two lines and one rule (85 %) | Held, and a line not predicted: the definition `@ss02_unic = [A E M …]` |
| 3705 | `getAllGroups()`: `smcp`, `smcp2` | 47 each, paired by position as in the font file (75 %) | Held: 47 of 47 |
| 3706 | `smcp3`, `smcp4` | 34 each, the same (75 %) | Held: 34 of 34 |
| 3707 | `ss02_unic`, `ss02_unic2` | 161 each, repeated glyphs kept (65 %) | Held for the counts and for the 50 pairs the probe shows, 8 repeats among them; the other 111 not seen |
| 3708 | Arial afterwards | 29 features; closes without a question (90 %) | Held |
| 3709 | a new font, `stage=prefix` | empty (65 %) | **Refuted:** FontLab's template, 27 lines, 419 characters, with `languagesystem DFLT dflt;` and "Generated on:" the current minute |
| 3710 | `@incode = [a b];` and `lookup shr1` typed into PREFIX, the editor left, not compiled | readable (85 %) | Held |
| 3711 | an OpenType class typed as `c a b` | the same order (80 %) | Held in `getAllGroups()` and as `@ordc = [c a b];` in the prefix |
| 3712 | `@incode` in the class list | not there (70 %) | Held: `getAllGroups()` gave `None`, later `ordc` alone |
| 3713 | an untouched new font, first read 70 s after it was made | "Generated on:" is the time of the read (60 %) | Held: made 10:18, stamp 10:19 |
| 3714 | read again 65 s later; the font closed | the stamp moves on (55 %); no save question (80 %) | Held, both: stamp 10:20 |

The order of names in 3705–3707 was compared through the glyph order: FontLab's glyph list and the font file have the same 4,652 places. In 3705 and 3706 the second class is not in glyph order, so a sorted list would have failed.

**Not run:** several fonts open; a font file with its own feature code (`.vfc`, `.ufo`); an armed Power Brush glyph; several masters; macOS.

**The tool `get_opentype_features`, 3715–3722** (the same day, listener 0.309, server 0.158 run as a script; one run each; no File > Save stage). No predictions: the control is the font file itself, read with fontTools before the tool's answers were compared with it.

| # | Step | Result |
|---|---|---|
| 3715 | Arial through `/font/features` | 0.04 s for the whole code, 0.84 MB in three requests; closed without a save question |
| 3716 | Arial: the tool's rules for each of the 4,652 glyphs against the GSUB table (which feature, what is replaced, by what, input or context, lookups called from other rules included) | **Every glyph the same,** 6,625 facts, but for one kind of rule: see below |
| 3717 | Calibri, the same | **Every glyph of 7,048 the same,** 49,886 facts, but for the same kind of rule |
| 3718 | Calibri: overview, `liga`, `ss07`, `fi`, `uni0431`, `a`, three wrong questions | 0.4 to 0.7 s each; `fi` from `f i` in `liga`; `uni0431.locl` under `cyrl/SRB` and `cyrl/BOS`; the wrong questions refused |
| 3719 | a new font in front, Calibri open behind it | the new font read and named; "no OpenType features" |
| 3720 | typed there: two classes, a shared lookup called by `ss01`, `sub i by i.trk` under `latn` / `TRK`, and a class `@gone` that does not exist | `a.alt` from `a` through `ss01`; `i.trk` under `latn/TRK`; `@gone` named in `not_determined`, never "none" |
| 3721 | Calibri's tab in front | Calibri read |
| 3722 | an armed Power Brush glyph; the tool four times; the control `/glyph/unicode` on another glyph | intact, every node the same; the control flattened it (13 of 46 nodes with fractions, then 0) |

**FontLab's code differs from the font file in one kind of rule:** a contextual rule that replaces several glyphs, a list among them, by one (`sub … @marks' … by uni0610;`). The file gives each glyph of the list its own result; FontLab writes one rule with the first. It covers 124 of Arial's facts and 45,546 of Calibri's (Arabic and Hebrew). The tool marks such a rule `result_uncertain`.

**Through Claude Code, 3723–3727, and server 0.159, 3728–3729** (the same day, listener 0.309, a copy of Arial opened by desktop control and closed without a save question; one run each; no File > Save stage). No predictions; the control is the font file where the row says so.

| # | Step | Result |
|---|---|---|
| 3723 | server 0.158 in Claude Code: overview, `smcp`, glyphs `a` and `i`, class `@smcp`; an unknown glyph; two questions at once | 29 features, 12 languagesystems, 60 classes; `a` in `ss02`, `unic`, `ss03`, `smcp`, as in the font file; `i.1` under `latn/TRK` only; 47 glyphs; both wrong questions refused |
| 3724 | pages: the overview from 58, `mark` from line 14,930 | the last two classes, then no next page; lines across the join of the feature and its first shared lookup |
| 3725 | the same `mark` reply | **A fault:** 66 classes "used but not defined in the code". The code defines them with `markClass`, e.g. `markClass hookabovecomb <anchor -297 1534> @t.uni0302;` |
| 3726 | `get_anchors_and_guides`, 276 names | refused, nothing read |
| 3727 | the same, 275 names | one page: 226 rows, and 49 names in `not_found` |
| 3728 | server 0.159 as a script: `mark` (first and later page), `mkmk`, overview, class `@t.uni0302`, `a`, `smcp`, an unknown class | every class with a number, no `not_determined`; `classes_used` on the first page only; 70 mark classes; 64 glyphs in `@t.uni0302`; `a`: 11 position rules, "at least 11" before |
| 3729 | server 0.159 in Claude Code after a restart of Claude Desktop: `mark` (first and later page), class `@t.uni0302`, `a`, overview | as in 3728 |

**Off line, on the captured code of 3716 and 3717:** the mark classes against the font files' mark positioning tables: Arial's 70 names hold 42 different sets of glyphs, Calibri's 139 hold 72, each one in the file. The files have three more each, in lookups no feature uses. The comparison of every glyph's substitutions repeated with 0.159: no difference in either font.

**Not run:** another AI app, a font file with its own feature code (`.vfc`, `.ufo`), several masters, macOS.

## DM series, design measurements: 3730–3744 (2026-12-24, listener 0.309, server 0.160 run as a script, 3742 through Claude Code, 3743 server 0.161 as a script, 3744 the same through Claude Code; FontLab 8.9.5 in Demo mode; no File > Save stage)

Autonomous mode. The predictions stood in a finished reply before the build: those of 3730–3737 follow from the drawn shapes, those of 3738–3740 came from a trial of the rules on the font files, the main ones checked by hand against the files' points. One run each. 3730–3737: a `create_font` font, Encoding None in a screenshot, 1000 units per em. 3738–3740: copies of the system fonts, opened beside it, closed without a save question; the test font closed with Don't Save.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3730 | `H`: stems 90 and 70, bar 70, height 700 | those; sidebearings 80, 80 | Held |
| 3731 | `I` of two overlapping boxes | one stem of 170 (even-odd filling: 70 and 70) | Held |
| 3732 | `l` leaning 140 over 700 | no stem; a diagonal of 11.3°, 90 wide, 88.3 thick | Held |
| 3733 | `O` in cubic curves | sides 80, top and bottom 60; overshoot 10, 10 | Held |
| 3734 | `n` empty, no `x` | `n` empty; x-height not measured | Held |
| 3735 | the whole font | slant 0; capitals 90, with 70 (`H`) and 170 (`I`) named; no typical small stem | Held |
| 3736 | `x` drawn 480 high | 480 beside an unchanged Font Info value | Held: Font Info 500 |
| 3737 | `Bold` added with Add Layer, filled from the font; `H`'s left stem widened to 130 there | `Bold` 130 and 70, `Regular` 90 and 70 | Held. For `Regular`, not current then, Font Info's values are left out with a note |
| 3738 | Arial | cap 1466, x 1062; overshoot 26 / 25; stems 194 / 180; `N` 186, 186; `O` 200, 167, 166; bar 173; slant 0; Font Info's cap height 1467 | Held; 1.6 s |
| 3739 | Times New Roman | 1356, 916; 31 / 31; 192 / 165; `N` 88, 88, `U` 90; `O` 229, 73, 71; bar 74; slant 0 | Held; 1.6 s |
| 3740 | Arial Italic | 1466, 1062; 25 / 25; 196 / 181, true 192 / 177; `r` 172.5; `O` 193, 195, 163, 162; bar 166; slant 11.8° | Held; 1.3 s |
| 3741 | 61 names; an unknown name; an empty list | refused; `not_found`; refused | Held; a master the font lacks refused too (not predicted) |
| 3742 | through Claude Code after a restart of Claude Desktop: a copy of Arial, the whole font; ten names, `space` and one unknown among them; an empty list | none stated; the control is 3738 | Every number as in 3738; eight glyphs measured, `space` with its reason, the unknown name in `not_found`; the empty list refused. **A gap:** `eacute` has no left round stroke in the reply, see below |
| 3743 | server 0.161, Arial: the whole font; 71 letters, figures and signs by name | none stated; the control is the same rules on the font file, and 3738 | `e` and `eacute` 186 on the left (the raw points: 261 − 75); the round strokes of all 71 as off line; the whole font as in 3738 |
| 3744 | server 0.161 through Claude Code after a restart of Claude Desktop, Arial: the whole font; `e`, `eacute`, `o`, `c`, `a` | none stated; the control is 3743 | As in 3743: `e` and `eacute` 186 on the left |

**Also seen, not predicted:** for each of the three fonts every number of the font's description equals the one computed off line from the font file with the same rules (this checks the reading, not the rules). In Arial Italic `eacute` gives `e`'s strokes, `Aring` those of `A` and of the ring, and `Iacute` the note that FontLab leaves its accent out of the sidebearings.

**The left side of `e`:** Arial's `e` and `eacute` give top and bottom only. The bar meets the inside of the bowl there, so the counter turns in a corner and not in a smooth extreme. Off line it is missed in seven of the ten fonts below, and found in Arial Italic and both styles of Times New Roman. The reply gives no reason for a side it did not find. Fixed in server 0.161 (3743): all ten fonts give it.

**Off line, on ten font files** (Arial in three styles, Times New Roman in two, Calibri, Georgia, Consolas, Courier New, Comic Sans MS): no typical stem for Comic Sans, whose letters have almost none that are straight.

**Not run:** through another AI app, `.vfc` and `.ufo` files, a glyph with an armed Power Brush, three masters, a non-Latin font, macOS.

## INS, updating from release v0.9.0: 3745 (2026-12-24, installer 1.0.2, Windows; no FontLab)

Two runs on a scratch folder given with `--home`, holding invented configs for Claude Desktop, ChatGPT/Codex, Antigravity and Cursor and an empty Scripts folder. The archives were made with `git archive` from the tag `v0.9.0` and from `49bd281`, so they hold what GitHub's ZIP holds. No predictions. Each started with a real installation of v0.9.0 (server 0.128, 38 tools, listener 0.254).

| # | Step | Result |
|---|---|---|
| 3745a | the new version in a folder of its own, every question answered Yes | a new venv; the listener updated to 0.309, the old one kept as a backup; each app's entry shown with old and new values, replaced, with a backup; other settings kept. Started from each config: server 0.161, 47 tools |
| 3745b | the new files over the old folder, no answer needed | venv and configs unchanged, the listener updated with a backup; server 0.161, 47 tools from each config |
| 3745c | the installer once more, after each | everything unchanged |

**A gap:** in 3745b "Next steps" does not say to restart the AI apps, although a running one keeps the old server: the installer names only apps whose config it wrote. The root README says it now. The installer is unchanged.

**Not run:** the answer No in a new folder (the app then keeps the old server beside the new listener), the update on macOS, with FontLab running.

## RQ, no question about the picture: 3746–3747 (2026-12-24, listener 0.309, server 0.162, FontLab 8.9.5)

3746 was run by a script as an MCP client that started the repository's server, not in an AI app. Font: "Glyphbridge Test RQ" made by `create_font`, one master, Encoding None (screenshot), two rectangles `rq_a` and `rq_b`. The predictions were written in the chat before the call, but the saved transcript does not hold them, so none is counted.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3746a | `fontlab_status` | none counted | server 0.162, listener 0.309, 47 tools listed |
| 3746b | `render_glyph_line(glyphs=["rq_a", "rq_b", "rq_a"])` | none counted | a text part and a PNG of 171 × 140 px; both glyphs `verified`, no `not_drawn` field; `agent_instruction` has neither "research build" nor the question about the picture; `picture_note` present |
| 3746c | control: the same call through Claude Code's own server, still 0.161 | none counted | the same picture; `agent_instruction` still ends with both |

The first start of the script stopped after `create_font` through a mistake in the script; the second went on in the same font.

**3747, through Claude Code** after a restart of Claude Desktop only, in the same font (predictions stated before the calls):

| # | Step | Predicted | Result |
|---|---|---|---|
| 3747a | `fontlab_status` | server 0.162, listener 0.309, its start still 13:02:48, the test font in front | Held |
| 3747b | the call of 3746b | 171 × 140 px, both glyphs `verified`; `agent_instruction` ends with "nothing was written", with no "research build" and no question about the picture; `picture_note` present | Held |

**Not run:** other AI apps, Antigravity (where the question was noticed) among them.

## FM, units per em and the metrics from the font package: 3748–3766 (2026-12-24, listener 0.309 for 3748, 0.310 for 3749–3761, then 0.311 with server 0.163, run as a script and, for 3765–3766, through Claude Code, FontLab 8.9.5 in Demo mode; no File > Save stage)

Goal 6, the `font.info` row. Font: "Glyphbridge Test RQ" (3746), one master, two from 3754 on. The predictions for 3762–3766 were written in chat before the calls, but the saved transcript does not hold them, so none is counted. The predictions for 3749–3751 stood in a finished reply before the build, those for 3753 there and, revised after 3751, in a later one before the step, those for 3755–3756 likewise (sharpened after 3753), those for 3758–3759 in chat before the step (found in the saved transcript); the older view's five values were already known then from `/font/current`, so only the package's values are predictions.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3748 | names only: `/debug/classdir?name=flPackage` and the docstrings of the metric members | none stated | `upm` "float"; `ascender_value`, `descender_value`, `capsHeight_value`, `xHeight_value`, `lineGap_value`, `italicAngle_value`, `weight_value` and others "double"; `updateFontMetrics()`, `setUpm(int upm, bool scale)` and the `set_…_locked` calls not called |
| 3749 | `/debug/tryfontmetrics`, each field alone, six requests | 1000, 750, −250, 700, 500 in both views (95 %) | Held. `weight_value` 400, as the older weight class (not predicted). No crash, `side_effect_detected` false each time |
| 3750 | the same, `field=all` | as 3749 | Held; `all_metrics_equal` true; the ids equal (5) |
| 3751 | Font Info > Font Dimensions: x height 500 → 520, OK (by desktop control, on the user's yes); read after the dialog had closed | package 520 (90 %); older view still 500 (50 %) | Held: 520 against 500, again 5 s later; the other values unchanged. **`/font/current` answered 500**, so `get_current_font` gives a stale x-height after an edit in Font Info. The tab title changed from "Unnamed Regular" to "Glyphbridge Test RQ Regular" on OK; the FONTS panel kept "Unnamed" (screenshot) |
| 3752 | `field=all` again, about 40 s later, nothing done in between | none stated | As 3751: x-height 520 against 500 |
| 3753 | Font Info > Family Dimensions > Change…: UPM 1000 → 2000, "Change only UPM value" (the default) left on, OK, then OK in Font Info (by desktop control, on the user's yes) | package 2000 (90 %); older view still 1000 (75 %; 50 % before 3751); the other metrics doubled if FontLab scales (60 %) | Package held. **Older view refuted: 2000 as well**, and `/font/current` and `/kerning/pairs` answered 2000. Nothing was scaled: the metrics, `rq_a`'s width and its nodes unchanged. This second OK did not bring the older x-height up to date: still 500 against 520 |
| 3754 | Add Layer `Bold` (All glyphs, Add font master, Skip, not filled, not rasterized; `rq_a` selected; by desktop control, on the user's yes, as 3755–3757) | none stated | `Bold` current; it started with a copy of `Regular`'s metrics: package 520 and 700, older view 500 and 700 |
| 3755 | Font Info > Font Dimensions with `Bold` current: x height 560, caps height 720, OK | package 560 and 720 (75 %); older x-height 500 (55 %), older cap height 700 (60 %) | Held, all four; `/font/current` 500 and 700 |
| 3756 | click on `Regular` in LAYERS & MASTERS | package 520 and 700 (75 %); older view 500 and 700 | Held; `master` read `Regular` |
| 3757 | control: click back on `Bold`, nothing edited | none stated | 560 and 720 again; older view 500 and 700 |
| 3758 | Font Info > Family Dimensions with `Bold` current: ascender 800, descender −300, OK (by desktop control, at the user's request) | package 800 and −300 (95 %); older view 750 and −250 (80 %) | Held; `/font/current` 750 and −250. FontLab marked both fields yellow in the dialog, no message on OK; why is not known |
| 3759 | click on `Regular` | package 750 and −250 (75 %) | Held; x-height 520, cap height 700 as in 3756 |
| 3760 | Arial Normal opened through File > Open > Installed Fonts, in front of the test font (by desktop control, autonomous mode, as all that follows) | both views 2048 and a cap height of 1467 (90 %; in a finished reply) | Held, matched by font id: 2048, 1491, −431, 1467, 1062 in both |
| 3761 | the test font's tab in front again, `Regular` current | package 750, −250, 700, 520 (90 %; in a finished reply) | Held; older x-height 500 |
| 3762 | listener 0.311 and server 0.163: `get_current_font` and `get_design_measurements`, same stage | none counted | 2000, 750, −250, 700, 520; `legacy_x_height` 500 alone; `metrics_master` `Regular`; the second tool shows the same four as Font Info's, with no `font_info_note` |
| 3763 | the same with `Bold` in front | none counted | 800, −300, 720, 560, with the older 750, −250, 700, 500 beside them; `metrics_master` `Bold`; the second tool the same |
| 3764 | the same with Arial in front, and `get_kerning` for `A:V` | none counted | 2048, 1491, −431, 1467, 1062, nothing older beside them, no note; drawn cap height 1466 beside Font Info's 1467, as in 3738; `A:V` −152 at 2048 units per em. Arial closed, no save question |
| 3765 | through Claude Code after a restart of Claude Desktop only (`fontlab_status`: server 0.163, listener 0.311), the test font alone open, `Bold` current (screenshot): `get_current_font` | none counted | As 3763: 2000, 800, −300, 720, 560, with the older 750, −250, 700, 500 beside them and a note that names them; `metrics_source` the font package, `metrics_master` `Bold` |
| 3766 | the same stage: `get_design_measurements` | none counted | Font Info's 720, 560, 800, −300 at 2000 units per em, no `font_info_note`; every drawn value null with its reason, since the font has none of the reference letters |

**What follows:** `ascender_value` and its siblings belong to FontLab's current master, as Font Info says of these pages, and follow a plain switch of master; the older view gave one set for both masters, stale for the x-height, the cap height, the ascender and the descender.

**Also:** the check before a new font's first glyph, which compares the package's `upm` with the older one (`_package_layer_name`), is not misled by a UPM change without scaling (3753).

**Not run yet:** a UPM change with "Scale glyphs and metrics", other AI apps, `.vfc` and `.ufo` files, macOS, the metrics of a master that is not current (they would need a switch of FontLab's master). Whether the older values ever catch up is not known.

## WC, the weight class: 3767–3774 (2026-12-24, listener 0.312 for 3767–3771, then 0.313 with server 0.164 run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

Goal 6, the last value of the `font.info` row. Font: "Glyphbridge Test WC", made with `create_font`, one master, two from 3770 on; all edits in Font Info by desktop control. Names only first: `flPackage.info` "FontInfo", `weight` "string", `weight_value` "double". The predictions were written in chat before the calls, but the saved transcript does not hold them, so none is counted; the one that failed is named.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3767 | `/debug/tryfontmetrics`, `field=info_weight_class`, then `field=weight_class` | none counted | 400 in `flPackage.info`, in `weight_value` and in the older view; no crash, `side_effect_detected` false |
| 3768 | Font Info > Names: weight class 400 → 700, OK | none counted | **`weight_value` 700; `flPackage.info` 400 and the older view 400**, again 5 s later; `get_current_font` (0.312) 400. The agent had expected the new value in `flPackage.info`: refuted |
| 3769 | control: Font Info opened again, then Cancel | none counted | It shows 700 (screenshot) |
| 3770 | glyph `wc_a`, Add Layer `Bold` (All glyphs, Add font master, not filled); Font Info with `Bold` current showed 700, set to 650, OK | none counted | `weight_value` 650; `flPackage.info` and the older view 400 |
| 3771 | click on `Regular` in LAYERS & MASTERS | none counted | `weight_value` 700; the older view 400 |
| 3772 | listener 0.313 and server 0.164: `get_current_font`, `Regular` current | none counted | 700, `legacy_weight_class` 400; `metrics_masters` `Regular`, `Bold`, with the note that the values are the current master's alone; `get_design_measurements` with no `font_info_note` |
| 3773 | the same with `Bold` current | none counted | 650, with 400 beside it; `metrics_master` `Bold` |
| 3774 | Arial Black opened through File > Open > Installed Fonts, two fonts open | none counted | 900, as `usWeightClass` in the font file, read outside FontLab; nothing older beside it, no note on masters. Closed, no save question |

**Not run:** other AI apps (Claude Code: 3777), a font with a weight axis, a weight class set with FontLab's list of names instead of the number, `.vfc` and `.ufo` files, macOS.

## IM, marked collisions on two masters: 3775–3779 (2026-12-24, listener 0.313, server 0.165, run as a script and, for 3777–3779, through Claude Code, FontLab 8.9.5 in Demo mode; no File > Save stage)

Font: "Glyphbridge Test WC" (3767), `Bold` current. Two rectangles 700 high, width 500 on both masters, no kerning: `wc_a` from x −10 to 500 on `Regular` and −40 to 540 on `Bold`, `wc_b` from 50 to 450 and −20 to 500; drawn with `draw_polygon` and `master`. `wc_a`:`wc_a` and `wc_b`:`wc_b` marked with `mark_intended_collisions` (count 2, verified). The predictions were worked out by hand and written in chat before each run, but the saved transcript does not hold them, so none is counted.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3775 | `scan_kerning_collisions` of the two glyphs, `master` `Regular` | none counted | no flags; one pair left out, `wc_a`:`wc_a`, overlap 10; `marks_cover` present |
| 3776 | the same with `master` `Bold`, and again with no `master` | none counted | flags `wc_a`:`wc_b` 60 and `wc_b`:`wc_a` 40; two pairs left out, `wc_a`:`wc_a` 80 and `wc_b`:`wc_b` 20; `marks_cover` present; the same both times |
| 3777 | through Claude Code after a restart of Claude Desktop only (`fontlab_status`: server 0.165, listener 0.313, running since 13:50:18), `Bold` current (screenshot): `get_current_font` | none counted | weight class 650, `legacy_weight_class` 400; `metrics_masters` `Regular`, `Bold`, with the note on the other masters |
| 3778 | through Claude Code: the scan with `master` `Regular` | none counted | as 3775; `master_note` names `Regular` and says that `Bold` stayed current |
| 3779 | through Claude Code: the scan with no `master` | none counted | as 3776, with a picture of the two flags |

Each number is the one that follows from the rectangles. In the resumed session `get_current_font`, loaded before the restart, kept its old description, and the scan, not loaded before, showed its new one, as in 3101. **Not run:** other AI apps, three masters, a real font, more than 50 marked pairs (stub-tested only).

## KE, emptying a kerning group: 3780–3793 (2026-12-24, listener 0.314, `/debug/trykerngroupset` with `empty=yes`, sent straight to the listener; the tools of server 0.165 run as a script; FontLab 8.9.5 in Demo mode; no File > Save stage)

3780–3787 in "Glyphbridge Test WC" (two masters, `Bold` current), 3788–3793 in "Glyphbridge Test KE", made with `create_font`, one master; each the only font open. Glyphs `ke1`–`ke5`, empty. Setup by the tools, on both masters: `keL` (left: ke1, ke2) with `keL`:ke5 −50, `keR` (right: ke3) with ke5:`keR` −30, `keB` (both: ke4) with `keB`:ke5 −20. The Classes panel was hidden but for 3787 and 3793. A first start of the script stopped at a wrong parameter name before any group was made. All predictions were written in chat before the steps; the saved transcript holds only that of 3787, so the others are not counted.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3780 | probe: `keL` emptied | none counted | No crash. `keL` stays, empty, confirmed by both sources, id 9027 as before; its −50 entry kept; the table 3 → 3, the groups 3 → 3; no other group changed |
| 3781 | `get_kerning` at once, no refresh | none counted (the agent had expected the old −50 for ke1 and ke2: wrong) | ke1:ke5 and ke2:ke5 0; ke5:ke3 −30 |
| 3782 | the groups and the kerning of `Regular` | none counted | Unchanged: `keL` {ke1, ke2}, ke1:ke5 −50 |
| 3783 | probe: `keR` emptied; then `create_kerning_group` `keN` (right: ke3) with no `existing` | none counted | `keR` as `keL` in 3780, id 9028, −30 kept; `keN` created with no conflict; ke5:ke3 0 |
| 3784 | `change_kerning_group_members`: ke2 added to the empty `keL` | none counted | Accepted; ke2:ke5 −50 again, ke1:ke5 0 |
| 3785 | probe: `keB` emptied | none counted | As 3780, id 9029, −20 kept |
| 3786 | `rename_kerning_group` `keB` → `keB2`, empty | none counted | Renamed, still empty and confirmed; `Regular` unchanged at the end |
| 3787 | FontLab's Classes panel (screenshot) | `keL` 1, `keN` 1, `keR` and `keB2` 0 (70 %) | Held; "4 classes" |
| 3788 | control, one master: 3780–3782 again | none counted | The same, ids and entries included |
| 3789 | 3783 again | none counted | The same |
| 3790 | 3784 again | none counted | The same |
| 3791 | 3785 and 3786 again | none counted | The same |
| 3792 | the order of the tools' own move: `create_kerning_group` `keQ` (left: ke2) with `existing` keep, then the probe empties `keL`, whose last member ke2 is | none counted | `keL` empty and confirmed, −50 kept, `keQ` unchanged; ke2:ke5 0 |
| 3793 | the Classes panel open: ke1 added to `keL`, `keL` emptied, then another write by a tool | none counted | ke1's group id 9027 before and right after the emptying, `get_kerning` 0 at once; after the next tool write the id is 0 |

**What follows:** the assignment accepts an empty member list and does what FontLab's own Move does (2959): the group stays, empty, with its id and its kerning, which applies again to a glyph added later. The glyphs' group ids lag until the refresh that every group tool sends, as after any member change (2945–2948); the probe sends none.

**Not run:** a master that is not current, three masters, a real font, what FontLab draws in a Glyph window after it, the save question, Clean Up, `remove_kerning_group` on a group emptied this way.

## KL, the group tools take a group's last member: 3794–3804 (2026-12-24, listener 0.315, server 0.166, run as a script and, for 3802–3804, through Claude Code, FontLab 8.9.5 in Demo mode; no File > Save stage)

Font: "Glyphbridge Test KE" (3788), the only font open: one master for 3794–3798; `Bold`, added with Add Layer (All glyphs, Add font master, not filled), current for 3799–3801. New empty glyphs `kf1`–`kf5` and `kg1`–`kg5`. Setup by the tools, for `kf` and, on both masters, for `kg`: `L` (left: 1, 2) with `L`:5 −50, `R` (right: 3) with 5:`R` −30, `B` (both: 4). The Classes panel was hidden. The predictions were written in chat before the runs, but the saved transcript does not hold them, so none is counted.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3794 | `create_kerning_group` `kfN` (left: kf1, kf2), `existing` move | none counted | Created; both moved from `kfL`; `groups_emptied` `kfL`; kf1:kf5 and kf2:kf5 −50 → 0 |
| 3795 | `change_kerning_group_members`: kf1 added to the empty `kfL`, move | none counted | Done, no group emptied; kf1:kf5 −50, kf2:kf5 0 |
| 3796 | kf3 removed from `kfR`, its only member | none counted | Done, no member left; `groups_emptied` `kfR`; kf5:kf3 −30 → 0; the font marked changed through kf3; `fontlab_caught_up` true with id 0, which says little here: with the panel hidden the ids read 0 before too |
| 3797 | kf4 added to `kfL`, move, out of the both group `kfB` | none counted | Refused, nothing changed: the glyph would also lose its class on the other side |
| 3798 | kf4 removed from `kfB` | none counted | Done, `groups_emptied` `kfB`; at the end `kfR` and `kfB` empty and confirmed |
| 3799 | `create_kerning_group` `kgN` (left: kg1, kg2), move, `all_masters` | none counted | Done on both masters, `groups_emptied` `kgL`; kg1:kg5 0 on both, `kgL` empty on both |
| 3800 | kg3 removed from `kgR` with `master` `Regular`, not current | none counted | `Regular`: `kgR` empty, kg5:kg3 0; `Bold` unchanged: kg3, −30; `current_master` `Bold` |
| 3801 | kg2 added to `kgR` with `all_masters` | none counted | Refused, nothing changed: "'Regular': right: no member; 'Bold': right: kg3" |
| 3802 | through Claude Code after a restart of Claude Desktop only (`fontlab_status`: server 0.166, listener 0.315, running since 14:13:31): `create_kerning_group` `khN` (left: kh1), move, on `Bold`, current | none counted | Created; `groups_emptied` `khL`; kh1:kh5 −50 → 0 on `Bold`, −50 still on `Regular`; `fontlab_caught_up` false, id read 0 |
| 3803 | through Claude Code: kh3, the only member, removed from `khR` with `all_masters` | none counted | Done on both masters, `groups_emptied` `khR`; kh5:kh3 −30 → 0 on both |
| 3804 | through Claude Code: kh1 added back to the empty `khL` on `Bold`, move | none counted | Done, `groups_emptied` `khN`; kh1:kh5 −50 again; at the end nine entries on each master, as before 3802, and `khN` on `Bold` only |

For 3802–3804: new empty glyphs `kh1`, `kh3`, `kh5`; through Claude Code, on both masters, `khL` (left: kh1) with `khL`:kh5 −50 and `khR` (right: kh3) with kh5:`khR` −30. In the resumed session both tools, not loaded before the restart, showed their new descriptions, as in 3101.

**Not run:** other AI apps, three masters, a real font, `remove_kerning_group` on an emptied group, the mark after a rename or removal of an empty group (no member can take it), the save question.

## CO, outlines of several glyphs in short: 3805–3815 (2026-12-24, listener 0.315, server 0.167, run as a script and, for 3813–3815, through Claude Code, FontLab 8.9.5 in Demo mode; no File > Save stage)

3805–3808: Arial Normal opened through File > Open > Installed Fonts by desktop control, in front of "Glyphbridge Test KE", nothing changed. 3809–3812: "Glyphbridge Test KE" in front, `Bold` current. New glyphs `co1`–`co4`, drawn by the tools with `master`: `co1` a circle of radius 200, 60 units wider at the right on `Bold`; `co2` a rectangle and an open contour; `co3` one component of `co1`, at (30, 40) on `Regular` and (50, 60) on `Bold`; `co4` a square on `Regular` only. No predictions are counted: none stood in a finished reply. The controls are the font file, read outside FontLab with fontTools, and, for 3809–3810, rows written out from the drawing input in the script before its run.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3805 | a to z, `get_glyph_outline` one by one, then `get_compact_outlines` | none counted | 93,782 characters in 26 replies (node lists 38,846, SVG 8,028, notes 14,428), 0.83 s; then 7,523 in one, 0.82 s; all `verified` |
| 3806 | `eacute`, `Iacute`, `space`, `.notdef`, `zz`, `A`; then three with `nodes` false | none counted | Components named (`e` and `acute` at (243, 0)); `Iacute`'s ink 141 to 510 beside its sidebearings 191 and 184; `space` in `empty`, `zz` in `not_found`; contour counts instead of nodes |
| 3807 | 470 glyphs: the letters and every eleventh glyph of the font, page by page | none counted | 469 rows in ten pages, 40 s, all `verified`, one glyph empty. Against the font file: nodes, node kinds and widths the same in all 469 (360 matched by codepoint or name, 109 by their place in the font); as many components in all 129 composites among the 360 |
| 3808 | 500 glyphs with `nodes` false | none counted | A page of 309 rows, 21 s, `next_start` 309: the page length ended it, not the 30 s, which are stub-tested only |
| 3809 | `co1`–`co4` with `master` `Regular` | none counted | `co1` and `co2` as written out, `open:` for the open contour; `co3` with its component and offset; `co4` its square; `current_master` `Bold` |
| 3810 | the same with `Bold` | none counted | `co1` and `co2` as written out; `co3` at (50, 60); `co4` in `empty`: `create_glyph` gives every master a layer |
| 3811 | `co1` with no `master`; then `master` `Black` | none counted | `Bold`'s row; refused with the masters listed, after one request. The refusal ended with a hint about leaving the glyph out, wrong there: reworded after the run |
| 3812 | `move_nodes` on `Bold` with contour 0, node 2, from (310, 400) as the row gives them, to (320, 400) | none counted | Moved, `verified`; the next row shows 320,400 there and 370,460 in the composite `co3` |
| 3813 | through Claude Code after a restart of Claude Desktop only (`fontlab_status`: server 0.167, listener 0.315, running since 14:13:31), "Glyphbridge Test KE" in front: `co1`–`co4` with `master` `Regular` | none counted | as 3809; `master_note` names `Regular` and says that `Bold` stayed current |
| 3814 | the same with no `master` | none counted | `Bold`: as 3810, with the node moved in 3812 |
| 3815 | through Claude Code, Arial brought to the front by desktop control: `o`, `eacute`, `Iacute`, `space`, `zz`; then a to z with `nodes` false | none counted | every row equal to what `get_glyph_outline` gave in 3805 and before, compared by a script; `space` in `empty`, `zz` in `not_found`; the change of font named |

The tool, new to the resumed session, showed its description at once.

**Not run:** other AI apps, `.vfc` and `.ufo` files, a Power Brush glyph, a mirrored or slanted component, three masters, FontLab's older read route (stub-tested only), macOS.

## MF, the masters of a whole font compared: 3816–3822 (2026-12-24, listener 0.316, `/debug/trymatchfont`, sent straight to the listener; FontLab 8.9.5 in Demo mode; no File > Save stage)

3816–3817 in "Glyphbridge Test KE" (`Bold` current), then closed with Don't Save; 3818–3822 in Bahnschrift Variable, opened through File > Open > Installed Fonts by desktop control, `Regular` current; each the only font open. The user approved the probe and its run. Expected in chat before 3818: no glyph `different`, since a variable TrueType font holds the same nodes for every master, perhaps a few false alarms about start points or order; no time predicted. It did not stand in a finished reply, so it is not counted.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3816 | `.notdef` alone, `scope` current | none counted | `not_drawn`; layers the same afterwards |
| 3817 | the last eight glyphs, every pair | none counted | `co1`, `co2`, `co3` match; `co4`, drawn on `Regular` only, `not_drawn`, the same word as for the glyphs empty on both masters |
| 3818 | `A` alone, `scope` current, then all; then 20 glyphs | none counted | 11 pairs: 5 match, 6 `not_drawn`; 66 pairs: 15 and 51; under 2 ms a glyph |
| 3819 | the whole font, `scope` current, three times | none counted | 961 glyphs, 10,571 pairs in 1.2, 1.1 and 1.1 s, five requests, the longest 243 ms in the first run; 5,002 match, 5,569 `not_drawn`, none `different`; `start` for one pair, `uni20A9.var01` `Regular` against `BoldCondensed` |
| 3820 | the whole font, every pair, twice | none counted | 63,426 pairs in 1.7 and 1.6 s; the same glyph alone flagged, in five pairs, each with `BoldCondensed` |
| 3821 | why `not_drawn`: the drawn masters against the regions in the font file, read outside FontLab | none | The same number in 958 glyphs. Not in `space` and `uni00A0`, empty, and `uni0328` (four regions, five masters drawn). `get_glyph_table` calls `CondensedLight` "no layer" in 915 glyphs |
| 3822 | `uni20A9.var01`: `get_compact_outlines` on both masters (Claude Code), then the font file worked out at both places | none | The first bar starts bottom left on `Regular`, top left on `BoldCondensed`; the second bottom left and bottom right. The same coordinates in the file: the alarm is right, the font has the mistake |

Bahnschrift closed without a save question, and no glyph's layers had changed.

**Not run:** a real font whose masters differ in their nodes, a Power Brush glyph, a `.vfc` or `.ufo` file, larger fonts, macOS.

## CM, `compare_masters`: 3823–3827 (2026-12-24, listener 0.317, server 0.168 run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

3823–3825 in an "Unnamed" font made with `create_font`, Encoding None; `Bold` and `Light` added with Add Layer (All glyphs, Add font master, not filled) by desktop control, `Light` current. Eleven glyphs drawn by the tools with `master`, stems of 60, 100 and 180 units. 3826–3827 in Bahnschrift Variable, opened in front of it, `Regular` current. The expected findings were written in chat before 3823, but in no finished reply, so none is counted.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3823 | the whole font | none counted | Eight findings, all as expected, none more. Will not interpolate: `cm_node` (4 nodes, `Bold` 5), `cm_contour` (`Light` a contour more), `cm_hole` (`Bold` empty), `cm_all` (three groups), `cm_acc` (`look_at_component` `cm_node`). Will distort: `cm_turned`, `Light`. Probably wrong: `cm_start`, `Regular`; `cm_order`, `Bold`, contours 0 and 1. `cm_same` fine, `cm_curve` under `line_against_curve`, three glyphs without an outline counted; 0.07 s |
| 3824 | `cm_acc`, `cm_same`, `zz` named | none counted | One finding, the component still named though not asked for; `zz` in `not_found` |
| 3825 | FontLab's LAYERS & MASTERS panel with `cm_node` selected (screenshot) | none | `Regular` green, `Bold` red, `Light` current |
| 3826 | Bahnschrift, the whole font, three times | none counted | 1.5 s each, a reply of 1,085 characters: 958 of 961 go together, two without an outline, one finding: `uni20A9.var01`, `BoldCondensed` apart from the other five, contours 0 and 1, as in 3822. Six masters without a layer in 913 or 936 glyphs |
| 3827 | `uni20A9.var01` and `A` named | none counted | The same finding, `A` fine; 1.5 s, since the whole font is read |

**Not run:** Claude Code and other AI apps, a real font whose masters differ in their nodes, more than 100 findings (stub-tested only), a Power Brush glyph, `.vfc` and `.ufo` files, macOS.

### CM continued, through Claude Code on system fonts: 3828–3835 (2026-12-24, server 0.168 after a restart of Claude Desktop, listener 0.317 left running)

The variable fonts of Windows, opened with Open Installed Fonts by desktop control, unchanged and not saved. The font files were read outside FontLab and Glyphbridge: the contours at every master's place, their direction, and whether another start point or order fits clearly better than against the default master. Bahnschrift's result was expected in saved reply text before the call. What the files let expect for Sitka and Segoe UI Variable was written in chat before the calls, but the transcript did not keep it, so it is not counted.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3828 | Bahnschrift, the whole font (961 glyphs, 12 masters) | 961 glyphs, 12 masters, one finding: `uni20A9.var01`, `BoldCondensed`, contours 0 and 1, start point | As predicted, equal to 3826 |
| 3829 | Reem Kufi (815 glyphs, 2 masters) | none | No finding; 94 glyphs drawn on `Regular` only, and 94 without a layer in `Bold` |
| 3830 | Sitka (1,185 glyphs, 6 masters) | none | Two findings, probably wrong: `hungarumlautcomb.cap`, two contours changed places on `Regular`; `asterisk`, another start point on `Banner` |
| 3831 | both glyphs with `get_compact_outlines` on the masters named, then in the font file | none | Both right: the two strokes stand in the other order on `Regular`; `Banner`'s `asterisk` starts one node later than the others. The file holds the same |
| 3832 | Segoe UI Variable (2,530 glyphs, 15 masters) | none counted | 15 findings on 14 glyphs. Will distort, six: `arrowdoublerightbelowcomb` (the three `Semibold` masters), `zero.`, `eight.` and `one_zero.blackCircled` (`DisplayLight`), `six.` and `nine.blackCircled` (the five `Display` masters). Another start point, five: `arrowleftrightbelowcomb`, `arrowupbelowcomb`, `arrowdoublerightbelowcomb`, `olowringinside`, `lmiddletildemod`. Contours changed places, four: `unaspiratedmod`, `doubleverticallinebelowcomb`, `BbarredSmall`, `arrowheadrightheaddownbelow` |
| 3833 | the findings of 3828–3832 against the font files | none | The same glyphs in both, by kind; none only in the file, none only in the reply |
| 3834 | why 94 and 69 glyphs have one master, when the files leave 100 and 70 without a variation of their own | none | The 6 and the 1 are used as a component by a glyph that varies: FontLab gives those a layer on every master (`uni2195` read on `Bold`: drawn; `upArrow`, `uni2500`: no layer) |
| 3835 | Segoe UI Variable as a script, once | none | 13.2 s; a reply of 9,699 characters, 4,281 of them in the `pairs` lists of six findings |

**A weak point (3832, 3835):** when a master lies between two groups (`Semibold` between `Regular` and `Bold`), all masters hang together, so the reply shows one group and up to 33 pairs instead of naming the odd masters.

**Not run:** Sitka Italic (not in FontLab's list; the Open dialog did not take the path in the Windows fonts folder), the Noto variable fonts (18,000 to 25,000 glyphs). A variable font holds the same nodes on every master, so `will_not_interpolate` cannot occur in these fonts: it stays proven on the drawn masters alone (3823).

### CM continued, clearer groups and less time: 3836–3839 (2026-12-24, listener 0.318, server 0.169 run as a script)

The same five fonts, still open. The listener's raw answers for every glyph had been saved with 0.317 (Segoe UI Variable twice, equal) and were compared with those of 0.318 by script. No prediction stands in a finished reply.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3836 | the "Unnamed" of 3823, 13 glyphs, 3 masters | none | The raw answers identical; the same eight findings and groups as 3823 |
| 3837 | Segoe UI Variable, the whole font | none | The raw answers identical, 2,530 glyphs; 7.7 s against 13.4 s; the reply 5,451 characters against 9,699. The same 15 findings, each with its odd masters: for `unaspiratedmod` and three arrows the three `Bold` masters, `in_between` the three `Semibold`; for `doubleverticallinebelowcomb` `TextLight`, `DisplayLight` and `DisplaySemilight`, `in_between` `TextSemilight`; for `olowringinside` `Display` and `DisplaySemibold` |
| 3838 | Sitka, Reem Kufi, Bahnschrift | none | The raw answers identical, 1,185, 815 and 961 glyphs; 1.7, 0.3 and 1.1 s against 2.1, 0.3 and 1.5 s |
| 3839 | named glyphs in four of the fonts, two or three each | none | 0.04 to 0.1 s; the findings equal to those of the whole font; `cm_acc` still names `cm_node`, not asked for; `zz` in `not_found` |

**Not run:** other AI apps; more than four names at once live; fonts whose masters differ in their nodes, except the drawn one.

### CM continued, server 0.169 through Claude Code: 3840–3843 (2026-12-24, after a restart of Claude Desktop, listener 0.318 left running)

The same fonts, still open. What was expected in Bahnschrift stood in saved reply text before the calls; for Segoe UI Variable it was written in chat, but the transcript did not keep it. The resumed session still showed the tool description of 0.168, as in 2863; the replies came from 0.169.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3840 | Bahnschrift, the whole font | 961 glyphs, 958 together, one finding: `uni20A9.var01`, `BoldCondensed` odd, contours 0 and 1, no `in_between` | As predicted |
| 3841 | `uni20A9.var01`, `A`, `zz` named | the same finding, 2 glyphs counted, `zz` in `not_found` | As predicted |
| 3842 | Segoe UI Variable, the whole font | none counted | 15 findings, five with `in_between`, no `pairs`; every field equal to the script's reply |
| 3843 | `unaspiratedmod`, `A`, `Aacute`, `zz` named | none counted | One finding, the three `Bold` masters odd, the three `Semibold` between; `zz` in `not_found`; every field equal to the script's reply |

## DP, `find_drawing_problems`: 3844–3853 (2026-12-24, listener 0.319, server 0.170 run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

The research behind it is offline ([topics/drawing-problems.md](topics/drawing-problems.md)). Reviews between the runs changed the server's judging; the test font and the four whole fonts were read again with the final build, 3844, 3845, 3847, 3851 and the named masters of 3852 were not. What was expected of the test font was written in chat before the call, but the transcript did not keep it, so nothing is counted.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3844 | names only: `/debug/classdir` of ten classes, for checks FontLab has of its own | none | `getAuditInfo`, `hasFontAudit`, `updateAudit` (`flGlyph`, `flLayer`), `clearAudit` (`flLayer`), `fontAuditTests`, `setFontAuditTest` (`flPreferences`), `flNode.isExtreme`; none called |
| 3845 | `/glyph/drawing`, whole fonts, against the font files read outside FontLab | none | Segoe UI Variable: 1,395 simple glyphs equal in every node, 0.4 s; Bahnschrift: 511, 0.1 s; none different |
| 3846 | "Glyphbridge Test DP" (`create_font`, Encoding None), one problem per glyph drawn by the tools | none counted | Eight findings, each at its place, `dp_ok` clean, `dp_open` under open contours, `dp_acc` as components only. `dp_kink` was drawn smooth by mistake; `dp_kink2` is counted |
| 3847 | the same glyphs in FontLab's FontAudit panel (Window > Panels, screenshots) | none | Empty line (`dp_double`, 350,500), Short segment (`dp_tiny`), Not horizontal (`dp_near`), Extremum (`dp_ext`); nothing for `dp_ok`, `dp_twice`, `dp_hidden`, `dp_turned`, `dp_back`, `dp_kink2` |
| 3848 | strokes that overlap, drawn after the reviews: an unmerged `Ш`, three crossing strokes, nested boxes, a cut corner, a star, a whisker on a turned box, a counter and its copy, a dip of 1.3 | none | None of the visible strokes is said to show nothing; `dp_under` and the inner of the nested boxes are; the star crosses itself; the whisker 3 back and the box turned; the dip 1.3 back |
| 3849 | a fault this run found | none | `dp_back` was also said to cross itself: an edge was looked at from one side only. Repaired, run again: the star alone |
| 3850 | Segoe UI Variable, `Text` current, the whole font | none | 77 findings in 2,530 glyphs, 0.9 s, 4,197 characters; a finding is one kind in one glyph: 19 glyphs with 147 turned contours (contour 2 of `six.blackCircled`, as 3832), 1 with an extreme, 33 with 37 tiny segments, 24 with 29 lines |
| 3851 | `hmod`, `six.blackCircled`, `A`, `zz` named | none | The same two findings, `zz` in `not_found`, 0.9 s |
| 3852 | Bahnschrift: `Regular` current, `BoldCondensed` and `Nope` named | none | Four glyphs with seven lines just off straight ("four lines" here until 3859), 0.7 s; of 316 doubled nodes none told, and in the font file each pair parts on another master. `BoldCondensed`: no finding, "28 of 1329 contours (2.1 %)" a habit. `Nope` refused with the font's masters |
| 3853 | Reem Kufi and Sitka | none | Reem Kufi, 0.3 s: 20 findings, among them three doubled nodes in `eight` on both masters, and `exclamdown`, `guillemetright`, `guilsinglright` turned. Sitka, 0.5 s: three turned contours in black circles |

**Not run:** Claude Code and other AI apps, fonts over 2,530 glyphs, a font whose reading stops for time, a Power Brush glyph, `.vfc` and `.ufo` files, macOS.

### DP continued, through Claude Code: 3854–3868 with server 0.170, 3869 with 0.171 (2026-12-24, each after a restart of Claude Desktop, listener 0.319 left running)

The five fonts of 3846–3853, still open, and two installed TrueType fonts opened for this run (Open Installed Fonts). What was expected was written in chat before the calls, but the transcript kept it only for 3857, the panel in 3867, and 3869; the rest is not counted. "As the script" means that every field equals the reply of the same server code run as a script on the same listener, apart from the notes on the font and the master and the number of open fonts: this checks the way through Claude Code, not the judging. Nothing was edited or saved.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3854 | Sitka, `Text` current, the whole font | none counted | Three turned contours, in `blackcircle4`, `blackcircle8` and `blackcircle9`; as the script |
| 3855 | `blackcircle4`, `A`, `zz` named | none counted | The first of the three, `zz` in `not_found`; as the script |
| 3856 | Sitka, `BannerBold` named | none | The same three glyphs, at that master's places; `current_master` still `Text`; as the script |
| 3857 | Sitka, `Nope` named | refused | As predicted, the six masters listed; not compared with the script |
| 3858 | Segoe UI Variable, the whole font | none counted | 77 findings, as 3850; as the script |
| 3859 | Bahnschrift: `Regular` current, then `BoldCondensed` named | none counted | As 3852: four findings, seven lines; then none and one habit; as the script |
| 3860 | Reem Kufi, the whole font | none counted | 20 findings, as 3853; `four` crosses itself; as the script |
| 3861 | "Glyphbridge Test DP" | none counted | 15 findings in 13 glyphs; `dp_ok` clean, `dp_open` open, only `dp_star` crosses itself; as the script |
| 3862 | the same font, `start` 900, past the end | none | No findings listed, `findings` still 15, `next_start` null; not compared with the script |
| 3863 | Calibri Light Italic (4,965 glyphs, the most so far), first page | none counted | 272 findings, `next_start` 100; 2.4 s as a script; as the script. The same rules applied to the font file outside FontLab give 332 on four pages: FontLab lacks the other 60, see 3866 and 3867 |
| 3864, 3865 | `start` 100 and 200 | none counted | 100 and 72 findings, then `next_start` null: the first reply of several pages from a real font; as the script |
| 3866 | `start` 300, and the 272 compared with the file | none | No findings listed; as the script. All 272 at the places worked out from the file; missing are its 60 contours of one point, under `stray_points` there |
| 3867 | where those 60 are: the listener's raw answer, `get_compact_outlines`, `get_anchors_and_guides`, FontLab's Elements panel (screenshot) | the panel: 34 nodes in `circumflex`, the file has 35 points; the rest none | FontLab does not have them, as in Arial (3654): `circumflex` and `uni0315` hold one contour (the file two), `space` and `uni2000` none (the file one); no anchor stands in their place. The panel as predicted |
| 3868 | Liberation Mono Bold (2,423 glyphs), the whole font | none counted | Nine findings, 0.6 s as a script: eight contours of two points in six glyphs, the first `stray_points` seen live; `uni25D6` and `uni25D7` turned; `uni046C` 8 back; as the script. The file's contours of one point are gone here too (nine, four of them in `l`) |
| 3869 | server 0.171: `fontlab_status`, then Sitka again; the description read over MCP from the server file, as a new session gets it | 0.171 / 0.319, the listener's start time unchanged; the three turned contours of 3854 | As predicted. The new sentence on `stray_points` is served; this resumed session still showed the old one, as in 2863 |

**Not run:** other AI apps, a font whose reading stops for time, a PostScript font (`.otf`), a contour of one node drawn in FontLab, a Power Brush glyph, `.vfc` and `.ufo` files, macOS.

## FC, `find_characters` and `render_glyph_shape`: 3870–3881 (2026-12-24, listener 0.319 for 3870, then 0.320, server 0.172 run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

3871–3877: Sitka, an installed variable font, six masters, `Text` current, eight fonts open; read only. The expected values were worked out from the font file outside FontLab (fontTools) and written in chat before the calls, as were those of 3878–3880, but the saved transcript does not hold them, so none is counted.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3870 | names only: `/debug/classdir` of `flPackage` | none | `lineGap_value`, `safeTop_value`, `safeBottom_value` "double", `versionMajor`, `versionMinor` "int", `info` "FontInfo"; no designer or legal text of its own |
| 3871 | `find_characters`: the 18 Polish letters | none counted | 18 found, none missing, as in the file; `Ł` in `Lslash`; 0.12 s |
| 3872 | 104 Vietnamese letters | none counted | 104 found, as in the file |
| 3873 | U+10D0, 10D1, 1F600, 0531 | none counted | Four missing, as in the file |
| 3874 | U+1E00 to 1EFF | none counted | 96 found, only counted; 160 missing, the same list as the file's; for `Ḃ` the parts `B` and `dotaccentcomb`, `dotaccent` |
| 3875 | U+0020, 00A0, 2126, 03A9 | none counted | `space` twice, `Omega` twice; the empty `space` not called undrawn |
| 3876 | `render_glyph_shape`: `Q`, `Banner` over it | none counted | Both `verified`, 3 contours and 49 nodes each, advance 1600 and 1405, as the file gives them (`Banner` taken as optical size 27.5, weight 400); 0.29 s. The shape as in FontLab's Font window, by eye (screenshot) |
| 3877 | `Aacute` | none counted | Contours 0 and 1 from `A`, 2 from `acutecomb.cap` |
| 3878 | "Glyphbridge Test FC" (`create_font`, Encoding None): `fc_a` (0061) and `fc_ogonek` (02DB) drawn, `fc_b` (0062) empty; `find_characters` `aąbł` | none counted | `a` and `b` found, `fc_b` in `found_not_drawn` as `empty`; `ą` missing with the parts `fc_a` and `fc_ogonek`; `ł` missing, "Unicode gives no parts" |
| 3879 | `render_glyph_shape` `fc_a` (100–400 × 0–500, width 500) | none counted | 663 × 900 pixels, 1.189 a unit, as worked out from the rectangle and the cap height 700 |
| 3880 | the same for `fc_b` | none counted | Refused: no outline to draw |
| 3881 | `/debug/tryfontinfo?stage=names` | none | `flPackage.info` and the older `font.info` both list the hhea, typo and win values, designer, manufacturer, license, description, copyright, trademark, vendor and embedding fields; no value read |

**Not run:** both tools in an AI app, over MCP; a font that cannot be read whole; an open contour, a Power Brush glyph and a glyph over 600 nodes in the picture; `.vfc` and `.ufo` files, macOS.

## FI, Font Info's line spacing, designer and legal fields: 3882–3891 (2026-12-24, listener 0.320, `/debug/tryfontinfo` with the user's go, FontLab 8.9.5 in Demo mode; no File > Save stage)

"Glyphbridge Test FC", one master, in front of eight other fonts. The edits were made in Font Info by desktop control, on the user's yes, each confirmed with OK, the texts invented. `info` is `flPackage.info`, the older view `font.info`. The three predictions of 3884 and 3886 stood in a finished reply before the build; nothing else is counted.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3882, 3883 | 25 fields, each alone, then all together | none counted | No crash, `side_effect_detected` false each time. The older view gives `None` for the hhea values and the version, which `info` has. `safeBottom_value` 250 where Font Info shows −250 |
| 3884 | Family Dimensions: line gap 100 → 130, safe top 750 → 900, safe bottom −250 → −300 | the package's line gap current (85 %); hhea, typo and win values current in `info` (40 %) | Both held. Package 130, 900, 300; `info`: typo line gap 130, win 900 and 300; the older view still 100, 750, 250. `info`'s hhea line gap stayed 100, as Font Info itself shows it (3888) |
| 3885 | the same again 5 s later | none | Unchanged |
| 3886 | Creator and Legal: vendor, designer, manufacturer, their addresses, description, version 1.5, copyright, trademark, license and its address | current in `info` (50 %) | Held, all of them; the texts in the older view too, the version only in the package and `info`. The version text stayed "Version 1.000", as the dialog showed it |
| 3887 | control: the designer changed again, the trademark cleared | none counted | Both current in both views; the cleared text is `""`, one never set was `None` |
| 3888 | Other Values: "Custom hhea linespacing" on, hhea ascender 810, line gap 55 | none counted | `info` 810 and 55. FontLab's help text: hhea takes these values only while the switch is on, else those of Family Dimensions |
| 3889 | where the switch is, by `/debug/walk` on the package: `getProperties()`, `info.openTypeOS2Selection`, `masterLib` | none | `[]`, `[7]`, `{}` |
| 3890, 3891 | control: the switch off, the values left | none counted | Every value read as before, 810 and 55 included, and the three of 3889 too; none of `info`'s 96 names is the switch. **The API does not show whether the hhea values are in use** |

**Not run:** several masters, a finished font, the embedding setting changed, "Prefer typo metrics" off (`[7]` is taken for it from the OpenType format, not from a run), macOS.

## GI, `get_font_info`: 3892–3900 (2026-12-24, listener 0.321, server 0.173 run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

The expected values of 3893–3896 were read from the font files outside FontLab (fontTools). All predictions were written in chat before the calls, but the saved transcript does not hold them, so none is counted. Tabs, masters and Font Info were operated by desktop control; only disposable fonts were edited.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3892 | "Glyphbridge Test FC" as FI left it | none counted | Line gap 130, safe 900 and −300, hhea 810, −250, 55 with `hhea_note`, the invented texts, `trademark` under `empty`, embedding `[2]`; 0.04 s |
| 3893, 3894 | Sitka, `Text` current; `description` and `license` in full | none counted | Main, typo and hhea 1703, −547, 563, no `hhea_note`; win 2580 and 670; every text as in the file, the two long ones (1,387 and 452 characters) equal to it; embedding `[3]`; the master named. Version 2.01 comes as 2 and 10 |
| 3895 | Segoe UI Variable | none counted | Typo 1491, −431, 269 and hhea 2210, −514, 0, as the file, with `hhea_note`; designer and description under `empty`; minor 30 for 2.03 |
| 3896 | Calibri Light Italic | none counted | As the file; minor 270 for 6.27; the license 1,804 characters where the file has 1,795, equal but for line breaks |
| 3897, 3898 | a disposable font with three masters, `Light` current: line gap 100 → 77; then `Regular` clicked | none counted | `Light` 77 with `hhea_note` (its hhea line gap stayed 100); `Regular` 100 without it; each master named |
| 3899 | that font: embedding not allowed, bitmaps only, no subsetting | none counted | `[1, 8, 9]`, "restricted: no embedding", "no subsetting", "bitmaps only" |
| 3900 | everything allowed, the two boxes back | none counted | `[]`, "installable" |

3892–3896 ran before `number` was added to the version; 3897–3900 on the final build. **Not run:** an AI app over MCP (since: NR); `editable` set in Font Info (read from three fonts); a text over 20,000 characters; `.vfc` and `.ufo` files, macOS.

## NR, `get_font_info`, `find_characters` and `render_glyph_shape` through Claude Code: 3901–3913 (2026-12-24, listener 0.321, server 0.173, FontLab 8.9.5 in Demo mode; no File > Save stage)

After a restart of Claude Desktop only, in the resumed session, which had not loaded these tools before it. Read only; nine fonts open. "Unnamed" is the disposable font of 3897–3900 (three masters, `Regular` current); Sitka (`Text` current) was brought to the front by desktop control. All predictions were written in chat before the calls, but the saved transcript does not hold them, so none is counted.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3901 | "Unnamed": `get_font_info` | none counted | Line gap 100, `Regular` named, no `hhea_note`, embedding `[]`, "installable" |
| 3902 | the same, `full="colour"` | none counted | Refused, the valid names listed |
| 3903 | `find_characters` U+10D0, U+1F600 | none counted | Both missing, "Unicode gives no parts" |
| 3904 | `find_characters` with both `text` and `codepoints` | none counted | Refused |
| 3905 | `render_glyph_shape` `cm_curve`, `Bold` over `Regular` | none counted | Both `verified`; the rectangle with nodes 0.0–0.3, the red outline bulging on the right; 544 × 900 |
| 3906 | `cm_acc` on `Bold`, height 500 | none counted | Five nodes, contour 0 from `cm_node`; `heights_note`: Font Info's heights are read for the current master only |
| 3907, 3908 | the empty `cm_blank`; a master `Black` | none counted | Both refused: no outline; the three masters listed |
| 3909, 3910 | Sitka: `get_font_info`; `license` from character 300 | none counted | As 3893 and 3894, with `number` "2.010"; `shortened` 1,387 and 452; the last 152 characters, `next_start` null |
| 3911 | `find_characters`: the 18 Polish letters | none counted | 18 found, `Ł` in `Lslash`, as 3871 |
| 3912 | U+1E02, U+10D0 | none counted | Both missing; for `Ḃ` the parts `B` and `dotaccentcomb`, `dotaccent`, as 3874 |
| 3913 | `render_glyph_shape` `Aacute` | none counted | `verified`, 39 nodes, contours 0 and 1 from `A`, 2 from `acutecomb.cap`, as 3877 |

The pictures reached the agent as images. **Not run:** other AI apps; `with_glyph` and `nodes=false` through an AI app; what the GI and FC sections name as not run.

## AL2, `align` in `render_glyph_shape`: 3914–3922 (2026-12-24, listener 0.321, server 0.174 run as a script, 3920–3922 through Claude Code, FontLab 8.9.5 in Demo mode; no File > Save stage)

Sitka, `Text` current, brought to the front by desktop control; read only. The expected shifts were worked out from FontLab's sidebearings and advance widths (`b` 40, 1287, 103; `p` 75, 1321, 103; `O` 105, 1595, 105; `Q` 105, 1600, 110) and written in chat before the calls, but the saved transcript does not hold them, so none is counted.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3914 | `b` with `p`, "left" | none counted | −35; both `verified` |
| 3915 | the same, "center" | none counted | −34.5 |
| 3916 | `O` with `p`, "center"; "left" | none counted | 151; 30 |
| 3917 | `O` with `Q`, "center" | none counted | 0, the note says so; the bowls coincide by eye |
| 3918 | `b` with `p`, no `align` | none counted | No shift; the new legend sentence is there |
| 3919 | `b` on two masters with `align` | none counted | Refused |
| 3920 | Claude Code; the disposable "Unnamed", `Regular`: `cm_curve` (x 50 to 350) with `cm_acc` (70 to 170), "left" | none counted | −20; the left edges meet in the picture |
| 3921 | the same, "center" | none counted | 80; the red shape stands in the middle |
| 3922 | `cm_curve` on two masters with `align` | none counted | Refused, nothing read |

By eye: from x = 0 the bowl of `p` looks shifted against that of `b`; with "left" the two nearly coincide on the right and differ mainly at the bottom. 3920–3922 ran after a restart of Claude Desktop only, in the resumed session: it still showed the description without `align`, but passed the parameter on. **Not run:** other AI apps; a new session, which shows the new description; a glyph with an open contour in FontLab; other fonts.

## QD, edits on quadratic (TrueType) contours: 3923–3972 (2026-12-24, listener 0.322, server 0.174 run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

Research by probe with the user's go-ahead ("Start the tests"); no refusal was lifted. A disposable font made by `create_font` ("Glyphbridge Test QD", one master), ten fonts open (`fonts=several`). Each glyph `edpq…` holds a small square (contour 0) and the probe's quadratic contour (contour 1): `100,0 100,500 300,500s 400,500q 500,400q 500,300s 500,150q 380,60 300,0` (q off the curve, s smooth). `edpr1`–`edpr3` hold the `B` of Liberation Mono Bold, copied and pasted in FontLab's GUI. One run per case. All predictions were written in chat before the calls, but the saved transcript does not hold them, so none is counted. Every edit that changed something was synced; the square and the other contours never changed. "Drift" is the largest distance between the old and the new curve.

| # | Step | Predicted | Result |
|---|---|---|---|
| 3923 | `/debug/tryquad`, ten requests, loose objects: which call makes a point off the curve | none | Works: `flContour(points)`, then `getNodeAt(i).type = 2` (`NodeType` On 1, Off 2, Curve 4); `isTT()` then True. `flNode(point, "off", 0)` and `node.type = 2` make a loose node. `flNode(point, "off")`, `flNode(x, y, type)`, `flContour([nodes], True)` and `flContour([points], 2, True)` raise errors, though the help text lists them |
| 3924 | the quadratic contour added beside the square | none counted | Read back as given |
| 3925 | `getT` of the nodes | none counted | 0, 1, 2, 4, 5, 6, `paramT1` 7: `t` counts drawn pieces, so a curve with two points off it takes 2 |
| 3926–3928 | `node.x` / `node.y` of a corner, of a point off the curve, of a smooth node | none counted | That node alone moved |
| 3929, 3930 | `reverse()`, and back | none counted | Start kept, order reversed, drift 0; the second gave the first outline |
| 3931 | `setStartPoint(5)` | none counted | Node 5 first, same direction, drift 0 |
| 3932 | `insertNodeTo(4.5)`, a curve with one point off it | none counted | `500,225q 470,165s 440,105q`: the exact split |
| 3933 | `insertNodeTo(3)`, between two points off the curve | none counted | The implied point 450,450 became a smooth node; drift 0 |
| 3934, 3935 | `insertNodeTo(2.5)`, `(3.3)` in the same curve | none counted | The new node and also the implied point 450,450, both smooth; drift 0.64 and 0.68 (rounding to whole units) |
| 3936 | `insertNodeTo(0.5)`, a line | none counted | `100,250`, a corner |
| 3937–3939 | `removeNodesBetween(previous, next)` around a node between two curves, between a curve and a line, between two lines | none counted | A straight line each time |
| 3940 | `removeAt` of a corner between two lines | none counted | Gone; the next node, now a corner, lost its smooth flag |
| 3941 | `removeAt` of a smooth node between two curves | none counted | Three points off the curve in a row, a valid contour; drift 3.5. The next node, 380,60, already in line, became smooth |
| 3942 | `removeAt` of a node between a curve and a line | none counted | The point off the curve stays; drift 10.8 |
| 3943, 3944 | `convertToLine()` at the end of a curve with one, with two points | none counted: expected a line | **Returned False, nothing changed** |
| 3945, 3946 | `convertToCurve(False)` on a line | none counted | **Two cubic handles in the quadratic contour**, a mixed contour, which `get_compact_outlines` does not verify |
| 3947 | `smooth = False` | none counted | Flag off, nothing moved |
| 3948, 3950 | `smooth = True` between two bent curves; between a curve and a line | none counted | Flag set, the points beside the node turned into line |
| 3949 | `smooth = True` between two lines | none counted | Ignored |
| 3951–3953 | `assign` a quadratic contour over a quadratic one and over the square; a cubic one over the quadratic one | none counted | As asked, in its place |
| 3954, 3955 | a cubic contour added beside the quadratic one; the quadratic one removed | none counted | As asked |
| 3956, 3957 | `removeNodesBetween` on the two ends of one curve | none counted | **Its points go, the ends stay: a line** |
| 3958 | a node inserted in a line, `type = 2`, moved out | none counted | **A quadratic curve** |
| 3959 | `type = 1` on a point off the curve | none counted | A corner there |
| 3960, 3961 | `removeAt` of a point off the curve, one of two and the only one | none counted | It alone went; the smooth ends no longer in line became corners |
| 3962 | the tools `move_nodes` (corner, point off the curve, smooth node with its two neighbours; the smooth node alone refused) and `add_contours` | none counted | `verified` |
| 3963 | `set_glyph_sidebearings` right after an edit, in two glyphs; the same call again | none counted: expected right at once | **Left −560 for 40, reported as an error, the glyph changed; the repeat set 40 and 60.** A call with no edit before it was right |
| 3964 | the seven newer edit tools | none counted | All refused, nothing changed |
| 3965 | `B`: `insertNodeTo(10.5)` in the closing curve | none counted | As 3934; drift 0.35 |
| 3966 | `B`: a counter reversed, a new start, a point off the curve moved | none counted | As asked |
| 3967 | `B`: `removeAt` of a smooth node between two curves | none counted | Four points in a row; drift 1.5 |
| 3968 | `B`: `assign` over a counter | none counted | As asked |
| 3969 | `B`, two copies: the closing curve made a line as in 3956 | none counted | As asked |
| 3970 | `B`: `removeAt` of a counter's start node | none counted | **The contour now starts with a point off the curve** |
| 3971 | `B`: a smooth flag off, a counter removed | none counted | As asked |
| 3972 | every glyph read by `get_compact_outlines`; a screenshot | none | 37 `verified`, the two mixed contours of 3945 and 3946 not; the grid shows the shapes as read |

**Not run:** several masters, several shapes and components, open quadratic contours, a contour with no point on the curve, Edit > Undo, saving and export (whether FontLab keeps such edits in a `.ttf`), `.vfc` files, macOS.

## QE, the seven newer edit tools and `set_glyph_sidebearings` on quadratic contours: 3973–4000 (2026-12-24, listener 0.323, server 0.175 run as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

"Glyphbridge Test QD" (one master) with new glyphs `qe`, `qf`, `qg` and `edpr1`, `edpr3` of QD; 3996–4000 on the disposable "Unnamed" (`Regular` current, `Bold`, `Light`), glyph `qm1`. "S" is QD's contour, "B" the outlines of Liberation Mono Bold's `B`. No probe was used. All predictions were written in chat before the calls, but the saved transcript was not relied on for them, so none is counted. One run per case. "Verified" means that the tool read every node back as planned.

| # | Step | Result |
|---|---|---|
| 3973, 3974 | `replace_contours` with `off`: three squares become the three contours of B; `undo_contours`; that reply's `undo_contours` | Verified; the squares back; B again, node by node |
| 3975 | `set_glyph_sidebearings` 40, 60 right after that | **Right at the first call** (against 3963); then 67, 21 |
| 3976 | an insert in the second of four pieces; then sidebearings 50, 50 | The new node 113,388, and 50,350 and 200,400 in `also_became_nodes`; 50, 50 |
| 3977 | B: an insert in the closing curve; one at the default place of a curve with two points off it | As 3965; the implied point alone, no other node |
| 3978 | S: three inserts in one call | Verified |
| 3979–3983 | removals: B's smooth node 9; S's node 5; the corner 7 beside a curve; the corner 1 between lines; a smooth node between a line and a curve | Verified; gaps 1.48, 3.47, 52, 185 and 41.7; `smooth_changed` names 380,60 (now smooth), 500,300 and 300,500 (now corners) |
| 3984, 3985 | S: two lines to curves and two curves to lines in one call; B: the closing curve to a line | Verified; one control point in the middle of each new curve; the bent ends corners |
| 3986, 3987 | a line to a curve in a glyph of lines alone; in a square beside S | Cubic; quadratic |
| 3988, 3989 | a curve with one control point: both ends smooth in one call; one end; then the other | Refused; done; refused |
| 3990 | a smooth node already in line; a corner | Nothing moved |
| 3991 | `edpr3`, whose contour 1 starts off the curve: `reverse_contours`; `set_start_point`; reverse | Refused, naming the way; mended; done |
| 3992 | `edpr1`, the pasted B: a counter replaced, an insert, sidebearings | Verified |
| 3993 | control, a cubic contour: an insert, a curve to a line, the corner between two lines beside a smooth node removed | As before; the last verified, the smooth node named in `smooth_changed`: until 0.322 the comparison would have called it a failure (from the code, not run) |
| 3994 | S beside a component: made quadratic, an insert, sidebearings 30, 30 | Verified |
| 3995 | all of them read by `get_compact_outlines` | 15 of 16 `verified`; the glyph of 3989 not: FontLab's ink box still 250 high, 270.5 computed, as in 3190 |
| 3996 | S on each of the three masters, by name | `match` after the third |
| 3997, 3998 | `all_masters`: an insert, the same node removed; a curve to a line, a line to a curve | Each master at its own places, with the same node numbers; `match` |
| 3999 | `all_masters`: reverse | Done, `match` |
| 4000 | sidebearings 40, 60 on `Bold`, not current | 40, 60; `Regular` unchanged and still current |

**Not run:** an AI app over MCP; open quadratic contours; saving and export; Edit > Undo; `set_smooth` and `set_start_point` with `all_masters` on such contours; macOS.

## QC, the same tools on quadratic contours through Claude Code: 4001–4022 (2026-12-24, listener 0.323, server 0.175, FontLab 8.9.5 in Demo mode; no File > Save stage)

After a restart of Claude Desktop, on the disposable "Unnamed" (`Regular` current, `Bold`, `Light`), new glyphs `qc1` and `qc2`; `Regular` where no master is named. Ten fonts were open: every reply named "Unnamed Regular", the one in front, and the other fonts were not read again. No probe was used. The predictions were written in chat before the calls, but the saved transcript does not hold them, so none is counted. One run per case. "Verified" means that the tool read every node back as planned.

| # | Step | Result |
|---|---|---|
| 4001–4003 | `replace_contours` with `off`: a square becomes nine nodes on each master, by name | Verified; `match` after the third |
| 4004 | `set_smooth` with `all_masters`, node 300,500 between two curves | Control points 420,480 to 421,489 and 200,500 to 200,509 on each master; gap 5.47; `match` |
| 4005 | `set_start_point` with `all_masters` | The new order on each master, nothing moved; `match` |
| 4006 | `insert_nodes`, fraction 0.25 of a curve of two pieces | 490,330; 461,420 in `also_became_nodes`; 12 nodes |
| 4007 | `remove_nodes`, 461,420 | The control points of both sides stay; gap 3.57 |
| 4008, 4009 | `convert_segments`, a line to a curve; `move_nodes` on its control point | One control point, 300,0, quadratic; moved to 300,-40 |
| 4010, 4011 | sidebearings 40, 60; that curve back to a line | 40, 60; gap 20 |
| 4012 | `get_glyph_outline` | `verified`, 11 nodes |
| 4013, 4014 | the right edge moved 100 units; sidebearings 30, 70 right after | FontLab's own right still 60 where the nodes give -40; **30, 70 at the first call** (against 3963) |
| 4015, 4016 | `replace_contours`: a triangle; its `undo_contours` | `undo_contours` holds `off`; the 11 nodes back, one by one |
| 4017 | `qc2`, an **open** contour of lines: `replace_contours` with `off` | Verified, 7 nodes, still open |
| 4018 | an insert in its last curve, fraction 0.25 | 288,288; 350,250 in `also_became_nodes` |
| 4019 | its first curve to a line | Gap 98.61; 200,300 in `no_longer_smooth` |
| 4020 | that corner removed, between a line and a curve | A line; gap 70.56; 288,288 in `smooth_changed`; still open |
| 4021 | `set_start_point` on it | Refused: closed contours only. Then both glyphs `verified` in `get_compact_outlines` |
| 4022 | `reverse_contours` on `qc1` | Verified; 430,200 is still the start, the other nodes in the opposite order, none moved |

**Not run:** other AI apps; `set_smooth` and `reverse_contours` on an open quadratic contour; saving and export; Edit > Undo; macOS.

## TG, FontLab's own transforms of a whole glyph: 4023–4033 (2026-12-25, listener 0.323, server 0.175, FontLab 8.9.5 in Demo mode; no File > Save stage)

Research for a transform tool ([ROADMAP.md](ROADMAP.md) P2.12 (b)): what FontLab's window does, no probe and no build. The agent worked FontLab by desktop control (autonomous mode). Disposable font "Glyphbridge Test TG", one master, one glyph `tg_a`, width 500: outer contour 100,0 400,0 400,300 250,500 100,500 (counterclockwise), counter 200,100 200,250 300,250 300,100; added in FontLab, an anchor `top` at 250,500 (Glyph > Add Anchor) and a vertical guide at x = 200 dragged from the ruler. Read with `get_compact_outlines` (`verified` each time) and `get_anchors_and_guides`. One run per step.

The predictions for 4023 and 4025–4027 ended a turn before the run and count; the anchor's was given there for 250,600, where it was first planned. Those for 4029–4033 were written in chat before the steps, but the saved transcript does not hold them, so they do not count.

| # | Step | Predicted | Result |
|---|---|---|---|
| 4023 | TRANSFORM panel, nothing selected, reference point bottom left: 80 % / 80 %, Apply | 100,0 340,0 340,240 220,400 100,400; width 500; a guess: anchor and guide stay | as predicted, all of it |
| 4024 | Edit > Undo ("Undo Transformation") | the start restored | as predicted |
| 4025 | panel: slant 10° | 100,0 400,0 453,300 338,500 188,500 | as predicted; width, anchor and guide unchanged |
| 4026 | panel: rotation 15° | 100,0 390,78 312,367 115,522 −29,483 | as predicted; width, anchor and guide unchanged |
| 4027 | panel: Horizontal flip | 100,0 −200,0 −200,300 −50,500 100,500, both contours turned round | **both wrong:** 400,0 400,500 250,500 100,300 100,0, so flipped about the center of the box although the reference point was bottom left, and **the directions kept** (outer still counterclockwise): the node order is reversed, the start node stays the start; width, anchor and guide unchanged |
| 4028 | Undo | – | the outline as at the start |
| 4029 | Tools > Actions > Scale, 80 % / 80 %, reference bottom left and Baseline, "Scale metrics" ticked as found | – | 80,0 320,0 320,240 200,400 80,400, so about 0,0; **width 400, anchor 200,400, guide x = 160** |
| 4030 | Edit > Undo once | – | outline and guide back, **width still 400, anchor still 200,400**; the next entry was "Undo Add Guide", so no second Undo for the action |
| 4031 | width set back to 500 by `set_glyph_width`; Actions > Slant, 10°, "Slant anchors" ticked as found | – | the nodes of 4025; width 500; **anchor 200,400 to 271,400** (270.5 rounded); guide unchanged |
| 4032 | Undo | – | the outline back, the anchor still 271,400 |
| 4033 | Actions > Rotate, 15°, reference bottom left and Baseline; the dialog has no option for anchors | – | 97,26 386,104 309,393 112,548 −33,509, so about 0,0; width 500; anchor and guide unchanged |

Seen without running it: Actions > Shift has "Shift anchors", ticked as found. Whether these ticks are FontLab's defaults or were left by earlier use of this PC is not known.

**Not run:** a selection of contours, or of an anchor with the outline; curves and TrueType curves; components; several masters (the Actions window offers Current, Visible and All Masters); Actions with other reference points; whether Undo leaves width and anchor behind on a glyph made in FontLab alone; macOS.

## TA, moving an anchor and scaling a guide by probe: 4034–4039 (2026-12-25, listener 0.324, FontLab 8.9.5 in Demo mode; no File > Save stage)

`/debug/tryanchor` ([CHANGELOG.md](CHANGELOG.md)) on `tg_a` of "Glyphbridge Test TG", its glyph window open, after the user's yes to all six. The anchor `top` stood at 271,400, the guide at x = 200. The predictions ended a turn before the run and count. One run each; no crash. In every step the outline, the width, the other list (anchors or guides) and the other master were unchanged, before and after the sync.

| # | Step | Predicted | Result |
|---|---|---|---|
| 4034 | `anchor.point = QPointF(250, 520)` | exactly there | as predicted |
| 4035 | `anchor.translate` to 270.6,400 | the fraction kept (moderate) | **wrong:** 271,400, a whole unit, at once |
| 4036 | `removeAnchor`, `addAnchor` of a new one at 250,500 | there, the name kept | as predicted |
| 4037 | `guide.applyTransform(<scale 80 %, 80 %>)` | x = 160, still vertical | as predicted; its y reads −0.0 |
| 4038 | the X formula `width/2` entered in ANCHORS & PINS (250,500); `anchor.point = QPointF(300, 520)` | the formula wins or is lost: open | 300,520 right after the call, **250,520 after the sync, the formula kept**; it still follows the width (600 gave 300, 500 gave 250) |
| 4039 | a second master `Bold` added (Glyph > Layer > Add, All glyphs, Add font master, filled from this font), which became current; `anchor.point = QPointF(300, 400)` on `Regular`, by name | only that master changes | `Regular` 250,400 with the formula (300,400 before the sync), `Bold` 250,520 as before and still current |

Seen besides: the open glyph's canvas kept drawing the anchor at 271,400 after 4036 and 4038, also after a click on it, while the ANCHORS & PINS panel, opened after 4036, gave 250,500; after `Bold` was added the canvas was right again.

**Not run:** a fraction through `point`; an anchor without a formula, a guide, or a removal on a master that is not current; a tilted guide or one with a formula; several anchors; TrueType fonts; Edit > Undo; macOS.

## TT, `transform_glyph`: 4040–4056 (2026-12-25, listener 0.325, server 0.176 as a script, FontLab 8.9.5 in Demo mode; no File > Save stage)

On "Glyphbridge Test TG" with two masters, `Bold` current. `tg_b`: the outline of 4023 on both masters. The predictions were written in chat before the runs, in the middle of a turn, so they are not counted; the expected nodes were computed before each call, those of 4040, 4043 and 4044 being FontLab's own of 4029, 4033 and 4027. One run each; 4040 ran once more before, its reading failed in the script. Every call took 67–108 ms.

| # | Step | Result |
|---|---|---|
| 4040 | scale 80 % | The nodes of 4029, width 400, `Regular` unchanged |
| 4041 | the same call again | Refused, nothing changed |
| 4042 | `undo_contours` through `replace_contours` | The old outline back |
| 4043 | rotate 15° | The nodes of 4033 |
| 4044 | mirror, horizontal | The nodes of 4027, both directions kept; the reply says that the start nodes no longer match `Regular` |
| 4045, 4046 | the counter alone: scale 50 %, mirror | As computed about its own center; the outer contour, the width unchanged |
| 4047 | scale 33 % and slant 7° in one call | As computed with one rounding; width 165 |
| 4048 | scale 80 % `about` 100,0 | The nodes of 4023, width 500 |
| 4049 | slant 10°, `all_masters` | Both masters as computed, FontLab still on `Bold`; both put back |
| 4050 | rotate 90° on `Regular`, by name | Exact; `Bold` unchanged and current |
| 4051 | `tg_c`, an outline and a component of `tg_b` at 600,0: scale; move 20,−5 | The scale refused; the move done, the component at 620,−5 |
| 4052 | `tg_b` scaled 50 % | The composite follows |
| 4053 | Arial's `a` (56 nodes, quadratic, equal to the font file): scale 80 % and slant 12°; mirror | Every node as computed, width 1139 to 911; put back; the mirror as computed, directions kept |
| 4054 | `tg_a`, scale 80 % across and 50 % up; anchors `top` (x `width/2`) and `bottom` (free, new), a guide at 160 and a new one with the formula `width/2` | `top` 200,260, `bottom` 200,0, the guides at 128 and, by its formula, 200 |
| 4055 | then rotate 90° | `bottom` 0,200; `top` 200,200, its x still the formula's; the guides stay |
| 4056 | scale 80 % on `Regular`, by name | Its anchor 200,320, its guide 160 to 128; `Bold` unchanged |

**Found on the way:** a guide with a formula gives an `flExpression` object, so `get_anchors_and_guides` calls the guides of such a glyph unreadable ([WATCH-POINTS.md](WATCH-POINTS.md)). After 4040, 4043, 4047, 4049 and 4052 the outline read is `unverified` while FontLab's ink box lags, as after any node edit.

**Not run:** through an AI app; a tilted guide (20° was typed for the first guide, the screenshot shows it stayed vertical); three masters; an open or a cubic contour (both run in 4061); tilted nodes; a scaled guide with `about`; a composite after an edit on a master that is not current; Edit > Undo; macOS.

## TC, `transform_glyph` through Claude Code: 4057–4061 (2026-12-25, listener 0.325, server 0.176, FontLab 8.9.5 in Demo mode; no File > Save stage)

The same font after a restart of Claude Desktop, FontLab and its listener left running; `fontlab_status` gave 0.176 and 0.325. `Bold` current; `tg_b` as before 4040 on both masters, width 500. The predictions ended the turn before the runs. One run each; every node was read back by the tool, and the end state of `tg_b` and `tg_d` once more with `get_compact_outlines`.

| # | Step | Predicted | Result |
|---|---|---|---|
| 4057 | `tg_b`, scale 120 % | outer 120,0 480,0 480,360 300,600 120,600; inner 240,120 240,300 360,300 360,120; width 600 | As predicted |
| 4058 | the same call again | Refused, nothing changed | As predicted; the start node given in 4059 was still in place |
| 4059 | the outer contour alone, mirror, vertical | 120,600 120,0 300,0 480,240 480,600, still counterclockwise; the inner contour and the width unchanged | As predicted; the reply says that the start nodes probably no longer match `Regular` |
| 4060 | rotate 90°, `all_masters`, the two masters no longer matching | `Bold`: outer −600,120 0,120 0,300 −240,480 −600,480, inner −120,240 −300,240 −300,360 −120,360, width 600; `Regular`: outer 0,100 0,400 −300,400 −500,250 −500,100, inner −100,200 −250,200 −250,300 −100,300, width 500 | As predicted; FontLab still on `Bold` |
| 4061 | `tg_d`, new, drawn with `draw_path`: a closed contour with one cubic curve and an open contour; scale 50 % | 50,0 150,0, control points 150,100 and 100,150, 50,150; open 200,0 250,100 300,0, still open; half the width | The nodes as predicted, open and closed kept; the width was 0 and stayed 0, so its halving was not shown here (4057 shows a width that follows) |

Seen besides: `tg_c` on `Bold` showed its component of `tg_b` with the new outline at 620,−5.

**Not run:** another AI app; anchors and guides through Claude Code; a tilted guide; three masters; `about` and `repeat` through Claude Code; `undo_contours` with a cubic or an open contour; Edit > Undo; macOS.

## GF, the text of a guide's formula: 4062 (2026-12-25, listener 0.326, FontLab 8.9.5 in Demo mode; no File > Save stage)

`/debug/tryguideformula` ([CHANGELOG.md](CHANGELOG.md)) on `tg_a` of "Glyphbridge Test TG", `Bold` current, after the user's yes. Its guide 1 has the formula `width/2`, given to it before 4054. The prediction was written in the middle of the turn, so it is not counted. One run.

| # | Step | Result |
|---|---|---|
| 4062 | `guide.expression.expression({})` on guide 1 | The text `width/2`, a Python `str`; no crash; outline, width, anchors and guides of both masters the same before and after |

Then in the tools (listener 0.327): 4063–4068 through Claude Code with server 0.176, 4069–4070 as a script with server 0.177, 4071 through Claude Code with server 0.177, after a restart of Claude Desktop. The formulas of 4064 and 4065 were typed in FontLab by desktop control. The predictions were written in the middle of the turn, so they are not counted. One run each.

| # | Step | Result |
|---|---|---|
| 4063 | `get_anchors_and_guides` on `tg_a`, `Bold` | Guides at 128 and, `width/2`, 200; nothing unreadable |
| 4064 | the formula changed to `width/4+10` in the GUIDE panel, width 400 | 110, `width/4+10` |
| 4065 | `Regular`'s guide given `width-90`; read by name with `Bold` current | 310, `width-90`; `Bold` keeps its own |
| 4066 | `transform_glyph`, scale 50 %, `all_masters` | Width 200 on both; `Bold` 64 and 60 with `width/4+10` named; `Regular` 110, **but its guide was missing from the reply**, against the prediction: server 0.176 listed the guides only when one of them was scaled |
| 4067 | `add_component`, `tg_b` into `tg_a` at 300,0, `Bold` | Placed; guides 64 and 60 with the formula, anchors and width kept |
| 4068 | the same on `Regular`, by name | Placed; the guide 110 with its formula; `Bold` still current |
| 4069 | `Bold`'s width set to 400 | The guide put back in 4067 follows: 60 to 110; the free one stays at 64 |
| 4070 | `Regular`: the component removed, then scale 200 % | Width 400; the reply lists the guide, 110 to 310, `width-90` |
| 4071 | `Regular`, by name: scale 50 % | Width 200; the reply lists the guide, 310 to 110, `width-90`; `Bold` still current |

**Not run:** `expression()` without an argument; a formula with a name of its own; aliases that are not empty; `add_component` into an empty glyph or on one master with such a guide; a guide of the whole font; server 0.177 through an AI app other than Claude Code; macOS.
