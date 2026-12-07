# MP1 plan: the `master` parameter, live (listener 0.234 / server 0.105)

**Archived 2026-12-07:** MP1 2514–2527 and 2545, MP2 2550–2561 and MP3 2599–2624 ran (records: [LIVE-TESTS.md](../LIVE-TESTS.md)); 2528–2544, 2546–2549, 2562–2583 and 2625–2629 were not used. The text below is the plan as written.

The first live run of the second build of design d: ten tools that take a `master` parameter ([CHANGELOG.md](../CHANGELOG.md) 0.233 and 0.234; the design: [DECISIONS.md](../DECISIONS.md), "Refined 2026-12-05"; facts so far: [topics/masters.md](../topics/masters.md) §7, §8). Planned 2026-12-05. **Partly run 2026-12-05–06** (MP1 2514–2527 and 2545; MP2 2550–2561, [LIVE-TESTS.md](../LIVE-TESTS.md)): MP2's serial controlled pair showed that a write on the selected glyph moves FontLab's current master to `Bold`, while an unselected glyph stays on `Regular`; stage C stopped at 2561 because a repeated `Bold` outline read returned unverified sidebearing metrics. Steps 2562 onward and Stage D remain unrun. MO1 (2586–2598) settled the cause of 2561; the rest runs as MP3, below. Do not treat the master parameter as fully live-proven. When MP3 is done, this file goes to `archive/` at once (see the end of MP3).

**Why:** the build is stub-tested only. MP1 checks, on a font with two masters, that a named master that is not FontLab's current one is read and written, that the other master, FontLab's current master and every glyph's active layer stay as they were, and that FontLab shows the same. It also checks `set_glyph_width` on such a master (finding 2 of the 0.233 health check): its route sets the glyph-level `advanceWidth` after switching the active layer, while MR10 proved only the layer-level width route (2467).

## Conditions

- Windows, FontLab 8.9.5 in **Demo mode**. **No File > Save stage is needed**, so the run can be completed on this PC.
- Listener 0.234 / server 0.105, both running (`fontlab_status` read them on 2026-12-05, no font open). No restart is planned.
- Test numbers **2514–2549**, glyph prefix **`mp1_`**. A repeat uses `mp2_` and new numbers. The person may quit FontLab without saving at any point; the plan is re-runnable from stage A.
- **Rules:** one GUI action at a time, saying what not to touch. The agent restates each prediction in chat before its call; the predictions below were written before the run. Percentages are the agent's confidence where the outcome has not been seen live.
- Squares: **R** = (100,0) (400,0) (400,300) (100,300); **B** = (50,0) (450,0) (450,400) (50,400).
- Common predictions for every call that names `Bold` while `Regular` is current, unless stated: no master check refusal; the reply names `master` `Bold` and `current_master` `Regular`, with a `master_note` saying the call worked on `Bold` and FontLab's current master was not changed. For a write that switched the glyph also: `active_layer_restored` true, `layers_restored` [{the glyph, `Regular`}], `current_master_unchanged` true.

## Stage A: a font with one master (2514–2520)

| # | Step | Predicted |
|---|---|---|
| 2514 | `fontlab_status` | 0.234 / 0.105, reachable, no font open, `changes_by_font` [] |
| 2515 | the person: File > New Font | "Unnamed Regular", one master `Regular` |
| 2516 | the Power Brush notice in chat, then `create_glyph` `mp1_a` … `mp1_g` | each created, layer `Regular`, marked |
| 2517 | `draw_polygon` R on each | `verified`, 1 shape, 4 nodes, advance 0 (as 2459) |
| 2518 | `set_glyph_width` 500 on each | 0 → 500, modern route, marked |
| 2519 | `get_glyph_width mp1_a`, `master` `Regular` | 500; `master` `Regular`, `current_master` `Regular`, `master_count` 1; no switch fields (about 85 %) |
| 2520 | `get_glyph_width mp1_a`, `master` `Bold` | refused before anything is read: "the font in front has no master named 'Bold' (its masters: 'Regular')" |

## Stage B: the second master and reads by name (2521–2526)

| # | Step | Predicted |
|---|---|---|
| 2521 | the person: Add Layer `Bold`, All glyphs, Add font master, If layer exists: Skip, not filled, not rasterized (as 2461; a screenshot of the filled dialog before OK) | the title reads "Unnamed: Bold"; empty thumbnails |
| 2522a | the person selects `mp1_a` in the grid (one click) | the title stays "Unnamed: Bold"; both master rows listed in Layers & Masters |
| 2522b | the person clicks the `Regular` row in Layers & Masters (aligns every glyph, 2112) | the title reads "Unnamed: Regular" |
| 2523 | `get_glyph_outline mp1_a` (no master) | R, `verified`; `master` `Regular`, `master_count` 2; the note to tell the person once which master the tools work on |
| 2524 | `get_glyph_outline mp1_a`, `master` `Bold` | 0 nodes on layer `Bold`, an empty layer (not "missing"); `master` `Bold`, `current_master` `Regular`; no switch fields (a read switches nothing) |
| 2525 | `get_glyph_width mp1_a`, `master` `Bold` | 500 (the width Add Layer gave, as 2465) |
| 2526 | `get_glyph_width mp1_a`, `master` `Black` | refused before anything is read, the masters `Regular` and `Bold` listed |

## Stage C: writes to `Bold` while `Regular` is current (2527–2536)

| # | Call | Predicted | Alternatives the result rules out |
|---|---|---|---|
| 2527 | `draw_polygon` B on `mp1_a` … `mp1_e`, `master` `Bold` | each `verified` on `Bold`, 1 shape, 4 nodes, 50 / 50, width 500; no refusal of a glyph that holds an outline (the check looks at `Bold`'s empty layer, as 2071) (about 80 %) | the drawing lands on `Regular`, or the outline guard refuses |
| 2528 | `get_glyph_outline mp1_a` (no master), then with `master` `Bold` | R on `Regular`, unchanged; B on `Bold` | — |
| 2529 | `set_glyph_width mp1_b` 520, `master` `Bold` (finding 2) | 500 → 520 on `Bold`; then `get_glyph_width mp1_b` (no master): 500 (about 80 %) | the glyph-level width lands on `Regular`, or on both |
| 2530 | control: `set_glyph_width mp1_g` 480, no master | 500 → 480 on `Regular`; no master check refusal (the earlier replies named `Regular`; about 75 %, by the code); the note that another master may follow the width | — |
| 2531 | `set_glyph_sidebearings mp1_c` 60 / 70, `master` `Bold` (route A, 2470) | `Bold` 60–460, width 530, 60 / 70; `Regular` 100 / 100, width 500 (about 85 %) | `setSB` acts on `Regular` |
| 2532a | `get_glyph_outline mp1_d`, `master` `Bold` | B, its node at (450,400) named by contour and position | — |
| 2532b | `move_nodes mp1_d`, `master` `Bold`: (450,400) → (460,380) | `verified`; computed sidebearings 50 / 40; FontLab's own values may lag, with the plain note (`inkBox()` lagged in 2468) (about 80 %) | the move lands on `Regular` |
| 2533 | `add_contours mp1_e`, `master` `Bold`, `expected_contours` 1: the rectangle (600,600) (650,600) (650,650) (600,650) | `verified`, `Bold` 2 contours, the rectangle last; `Regular` 1 (about 80 %) | the contour lands on `Regular`, or in a new shape |
| 2534 | `draw_path mp1_f`, `master` `Bold`, one closed contour with a curve | refused (`multi_master_refused`: on two masters `draw_path` only gives a glyph without a layer its layers), nothing changed, no switch fields. Likely wording flaw: the refusal calls `Bold` "the current master" (the named master fills that slot, by the code) | the call draws, or switches the glyph and leaves it switched |
| 2535 | `set_kerning` [["mp1_a", "mp1_b", -40]], `master` `Bold` | set and verified in `Bold`'s table; `master` `Bold`, `current_master` `Regular` (about 85 %) | the pair lands in `Regular`'s table |
| 2536 | `get_kerning` [["mp1_a", "mp1_b"]], with `master` `Bold`, then without | −40, `glyph : glyph`; without: 0, source `none` (`Regular`) | — |

## Stage D: FontLab's own view (2537–2544)

| # | Step | Predicted |
|---|---|---|
| 2537 | the person selects `mp1_c`, then `mp1_e` (one click each); the title after each | "Unnamed: Regular" both times: no split (as 2471) |
| 2538 | the person clicks the `Bold` row in Layers & Masters | the title reads "Unnamed: Bold" |
| 2539 | the person opens `mp1_a` … `mp1_g` one at a time; a screenshot of each, with the bottom bar (left / width / right) | `mp1_a` B, 50 / 500 / 50; `mp1_b` 50 / 520 / 70; `mp1_c` 60 / 530 / 70; `mp1_d` one corner moved (the bar may lag, as 2474); `mp1_e` two contours; `mp1_f` empty, width 500; `mp1_g` empty, width 480 if FontLab carried `Regular`'s new width over at the switch (about 60 %, as 2198, 2113), else 500 |
| 2540 | the person looks at the KERNING panel | `mp1_a` `mp1_b` −40 |
| 2541 | `get_glyph_width mp1_b` and `get_kerning` [["mp1_a", "mp1_b"]], no master (`Bold` now current) | 520; −40 |
| 2542 | the person clicks `Regular`; the bottom bar of `mp1_b` and `mp1_c`; the KERNING panel | "Unnamed: Regular"; 100 / 500 / 100 on both: no width followed, since `Regular`'s width was set (compare 2477); no `mp1_a` `mp1_b` pair |
| 2543 | `finish_changes` | 32 changes (stage A: 7 creates, 7 drawings, 7 widths; stage C: 5 drawings, 2 widths, 1 sidebearing write, 1 node move, 1 added contour, 1 kerning write; the refused calls not counted), `complete`; the bold reminder shown |
| 2544 | the person closes the font with its X | FontLab asks to save; Don't Save |

2545–2549 are spare, for a repeat of one step.

## What each outcome decides

- **Stage C holds and stage D agrees:** the ten tools' `master` parameter counts as live-proven on two masters with straight contours (one run); [WHAT-WORKS.md](../WHAT-WORKS.md) and [topics/masters.md](../topics/masters.md) §7 say so, and [topics/refusals.md](../topics/refusals.md) drops "stub-tested only" for the cases run.
- **2529 fails:** the glyph-level width route does not follow the active layer; propose a build that writes the named layer's own `advanceWidth` (the route of 2102).
- **2534's wording flaw is seen:** propose correcting the refusal text under a named master.
- **Any other failed prediction:** record it, stop that stage, and propose a follow-up before any design.

## MP2: the repeat (`mp2_`, 2550–2583)

Written 2026-12-05, after the partial run and its review, before MP2 runs. It repeats the setup of stages A and B (their checks held in MP1), then a controlled pair for 2527, then the rest of stage C and stage D.

**Rules added for MP2:**
- **One tool call at a time.** Never several calls in one batch or in parallel: server 0.105 shares its per-call state between calls, so calls made at the same time can lose their master header or mix up their replies (the review of 2527, [CURRENT-STATUS.md](../CURRENT-STATUS.md)); server 0.106 runs them one after another, but a test still changes one thing per call. Each result is read before the next call.
- **Glyph `mp2_h` is the selected glyph.** The person selects it before clicking `Regular` (2556a) and selects nothing else until stage D. No write except 2559 names it.
- Squares R and B, the common predictions and the other rules are those of MP1 above. Glyph roles: `mp2_a` … `mp2_e` the stage C writes, `mp2_f` the width control and the `draw_path` refusal, `mp2_g` the pair's glyph that is not selected, `mp2_h` the selected one.

### Setup (2550–2557)

| # | Step | Predicted |
|---|---|---|
| 2550 | `fontlab_status` | 0.234 / 0.105, reachable, no font open |
| 2551 | the person: File > New Font | "Unnamed Regular", one master `Regular` |
| 2552 | the Power Brush notice in chat (a new conversation), then `create_glyph` `mp2_a` … `mp2_h`, one call each | each created, layer `Regular`, marked |
| 2553 | `draw_polygon` R on each, one call each | `verified`, 1 shape, 4 nodes, advance 0 |
| 2554 | `set_glyph_width` 500 on each, one call each | 0 → 500, modern route, marked |
| 2555 | the person: Add Layer `Bold`, as 2521 | the title reads "Unnamed: Bold" |
| 2556a | the person selects `mp2_h` in the grid (one click) | the title stays "Unnamed: Bold" |
| 2556b | the person clicks the `Regular` row in Layers & Masters | the title reads "Unnamed: Regular" |
| 2557 | `get_glyph_outline mp2_a` (no master) | R; `master` `Regular`, `master_count` 2 (this names `Regular` to the agent, so the control write of 2563 is not refused) |

### The controlled pair for 2527 (2558–2559b)

The same call, one at a time, on a glyph that is not selected and on the selected one; the person reads the title after each.

| # | Step | Predicted |
|---|---|---|
| 2558 | `draw_polygon` B on `mp2_g` (not selected), `master` `Bold`; then the person reads the title | `verified` on `Bold`; `active_layer_restored` true, `current_master_unchanged` true; the title "Unnamed: Regular" (about 85 %, as 2545) |
| 2559 | `draw_polygon` B on `mp2_h` (selected), `master` `Bold`; then the person reads the title | `verified` on `Bold`, `active_layer_restored` true. **Either outcome decides** (about 50 % each): `current_master_unchanged` false and the title "Unnamed: Bold" means the selected glyph causes it; true and "Unnamed: Regular" means the parallel calls of 2527 did |
| 2559b | only if 2559 moved the master: the person clicks `Regular` in Layers & Masters | the title reads "Unnamed: Regular" |

### Stage C again (2560–2569), on glyphs that are not selected

| # | Call | Predicted |
|---|---|---|
| 2560 | `draw_polygon` B on `mp2_a` … `mp2_e`, `master` `Bold`, one call each, in that order | each as 2527 predicted: `verified` on `Bold`, 50 / 50, width 500, the switch back, `current_master_unchanged` true (about 85 %) |
| 2561 | `get_glyph_outline mp2_a` (no master), then with `master` `Bold` | R on `Regular`; B on `Bold` |
| 2562 | `set_glyph_width mp2_b` 520, `master` `Bold`; then `get_glyph_width mp2_b` (no master) | 500 → 520 on `Bold`; `Regular` 500 (about 90 %: the route worked once, 2545) |
| 2563 | control: `set_glyph_width mp2_f` 480, no master | 500 → 480 on `Regular`; no master check refusal (about 75 %); the note that another master may follow |
| 2564 | `set_glyph_sidebearings mp2_c` 60 / 70, `master` `Bold` | `Bold` 60–460, width 530, 60 / 70; `Regular` 100 / 100, width 500 (about 85 %) |
| 2565a | `get_glyph_outline mp2_d`, `master` `Bold` | B, its node at (450,400) named by contour and position |
| 2565b | `move_nodes mp2_d`, `master` `Bold`: (450,400) → (460,380) | `verified`; computed 50 / 40; FontLab's own values may lag, with the plain note (about 80 %) |
| 2566 | `add_contours mp2_e`, `master` `Bold`, `expected_contours` 1: the rectangle (600,600) (650,600) (650,650) (600,650) | `verified`, `Bold` 2 contours, the rectangle last; `Regular` 1 (about 80 %) |
| 2567 | `draw_path mp2_f`, `master` `Bold`, one closed contour with a curve | refused (`multi_master_refused`), nothing changed, no switch fields; likely wording flaw: `Bold` called "the current master" |
| 2568 | `set_kerning` [["mp2_a", "mp2_b", -40]], `master` `Bold` | set and verified in `Bold`'s table; `current_master` `Regular` (about 85 %) |
| 2569 | `get_kerning` [["mp2_a", "mp2_b"]], with `master` `Bold`, then without | −40, `glyph : glyph`; without: 0, source `none` |

### Stage D again (2570–2577)

| # | Step | Predicted |
|---|---|---|
| 2570 | the person selects `mp2_c`, then `mp2_e` (one click each); the title after each | "Unnamed: Regular" both times |
| 2571 | the person clicks the `Bold` row in Layers & Masters | "Unnamed: Bold" |
| 2572 | the person opens `mp2_a` … `mp2_h` one at a time; a screenshot of each, with the bottom bar | `mp2_a`, `mp2_g`, `mp2_h` B, 50 / 500 / 50; `mp2_b` 50 / 520 / 70; `mp2_c` 60 / 530 / 70; `mp2_d` one corner moved (the bar may lag); `mp2_e` two contours; `mp2_f` empty, width 480 if FontLab carried `Regular`'s new width over (about 60 %), else 500 |
| 2573 | the person looks at the KERNING panel | `mp2_a` `mp2_b` −40 |
| 2574 | `get_glyph_width mp2_b` and `get_kerning` [["mp2_a", "mp2_b"]], no master | 520; −40 |
| 2575 | the person clicks `Regular`; the bottom bar of `mp2_b` and `mp2_c`; the KERNING panel | "Unnamed: Regular"; 100 / 500 / 100 on both; no `mp2_a` `mp2_b` pair |
| 2576 | `finish_changes` | 37 changes (setup: 8 creates, 8 drawings, 8 widths; the pair: 2 drawings; stage C: 5 drawings, 2 widths, 1 sidebearing write, 1 node move, 1 added contour, 1 kerning write; the refusal not counted), `complete`; the bold reminder |
| 2577 | the person closes the font with its X | FontLab asks to save; Don't Save |

2578–2583 are spare.

**What MP2 decides,** besides the outcomes listed for MP1: 2559 settles the watch point on 2527 ([WATCH-POINTS.md](../WATCH-POINTS.md)). If the selected glyph moves the master, propose a listener fix (for example, restoring FontLab's master after the switch back, after a names-only check of the call) before the `master` parameter counts as working on a selected glyph; if not, the cause was the parallel calls, which the server lock (server 0.106, proposed) removes.

## MP3: the rest of MP2 (`mr14_`, 2599–2629)

Written 2026-12-07, before MP3 runs. MP2 stopped at 2561; MO1 (2586–2598) then settled why: an outline read on a named master compares that layer's nodes with FontLab's glyph-level values, which follow the active layer ([topics/masters.md](../topics/masters.md) §7). MP3 repeats MP2's setup without its controlled pair (settled, 2558–2559), then runs the rest of stage C and stage D. The design of the outline read on a named master waits for MP3 ([CURRENT-STATUS.md](../CURRENT-STATUS.md)).

**Rules for MP3** (MP2's rules, except as stated):
- Listener 0.234 / server 0.106 or newer. **One tool call at a time**, each result read before the next call.
- **Glyph prefix `mr14_`**: the masters probe accepts only glyph names that start with `mr` ([topics/server-and-endpoints.md](../topics/server-and-endpoints.md)).
- **`mr14_g` is parked: the selected glyph and FontLab's current glyph.** The person selects it at 2605a and clicks nothing else in the grid or in a glyph window until stage D. No tool call names it. Every write with `master` goes to a glyph that is neither selected nor current, since a write to either moved FontLab's master (MP2 2559, MO1 2590c).
- Glyph roles: `mr14_a` … `mr14_e` the stage C writes, `mr14_f` the width control and the `draw_path` refusal, `mr14_g` parked.
- **The probe steps 2612c and 2612e** (`/debug/trymaster stage=state`, gated, read only) run only after the user's go-ahead in chat for each call.
- Squares R and B and the common predictions are MP1's. A read of an outline on `Bold` while `Regular` is the active layer: B's nodes, `unverified`, `computed_from_nodes` 50 / 50 and ink width 400 against FontLab's 100 / 100 and 300, the vertical check held, an `outline_lag_note` (as 2561b and MO1 2592).

### Setup (2599–2606)

| # | Step | Predicted |
|---|---|---|
| 2599 | `fontlab_status` | 0.235 / 0.107, reachable, no font open |
| 2600 | the person: File > New Font; `get_current_font` | "Unnamed Regular", one master `Regular`, one glyph |
| 2601 | `create_glyph` `mr14_a` … `mr14_g`, one call each | each created, layer `Regular`, marked |
| 2602 | `draw_polygon` R on each, one call each | `verified`, 1 shape, 4 nodes, advance 0 |
| 2603 | `set_glyph_width` 500 on each, one call each | 0 → 500, modern route, marked |
| 2604 | the person: Add Layer `Bold`, as 2521 (a screenshot of the filled dialog before OK) | the title reads "Unnamed: Bold" |
| 2605a | the person selects `mr14_g` in the grid (one click) and reads the bottom bar | the title stays "Unnamed: Bold"; the bottom bar names `mr14_g` |
| 2605b | the person clicks the `Regular` row in Layers & Masters | the title reads "Unnamed: Regular" |
| 2606 | `get_glyph_outline mr14_a` (no master) | R, `verified`; `master` `Regular`, `master_count` 2 |

### Stage C (2607–2616), on glyphs neither selected nor current

| # | Call | Predicted |
|---|---|---|
| 2607 | `draw_polygon` B on `mr14_a` … `mr14_e`, `master` `Bold`, one call each, in that order | each `verified` on `Bold`, 50 / 50, width 500, `active_layer_restored` true, `current_master_unchanged` true (as 2560) |
| 2608 | `get_glyph_outline mr14_a` (no master), then with `master` `Bold` | R on `Regular`, `verified`; then the named-master read above (`unverified`) |
| 2609 | `set_glyph_width mr14_b` 520, `master` `Bold`; then `get_glyph_width mr14_b` (no master), then with `master` `Bold` | 500 → 520 on `Bold`; 500; 520 (about 90 %: the route worked once, 2545) |
| 2610 | control: `set_glyph_width mr14_f` 480, no master | 500 → 480 on `Regular`; no master check refusal (about 75 %); the note that another master may follow |
| 2611 | `set_glyph_sidebearings mr14_c` 60 / 70, `master` `Bold` | `Bold` 60–460, width 530, 60 / 70; `Regular` 100 / 100, width 500 (about 85 %) |
| 2612a | `get_glyph_outline mr14_d`, `master` `Bold` | the named-master read above; its node at (450,400) named by contour and position |
| 2612b | `move_nodes mr14_d`, `master` `Bold`: (450,400) → (460,380) | `verified`; computed 50 / 40; FontLab's own values may lag, with the plain note (about 80 %) |
| 2612c | probe `stage=state`, `name=mr14_d` (after the go-ahead) | `Regular` active, 500, ink box x 100–400; `Bold` 500, its nodes with (460,380), ink box x 50–450, not 50–460: the lag of 2468 (about 60 %) |
| 2612d | `get_glyph_outline mr14_d`, `master` `Bold` | the moved node; `unverified` as above, `computed_from_nodes` 50 / 40, ink width 410 |
| 2612e | the probe again (after the go-ahead) | (both outcomes named, not a prediction) `Bold`'s ink box x 50–460 (a read brought it up to date) or still 50–450 |
| 2613 | `add_contours mr14_e`, `master` `Bold`, `expected_contours` 1: the rectangle (600,600) (650,600) (650,650) (600,650) | `verified`, `Bold` 2 contours, the rectangle last; `Regular` 1 (about 80 %) |
| 2614 | `draw_path mr14_f`, `master` `Bold`, one closed contour with a curve | refused (`multi_master_refused`), nothing changed, no switch fields; likely wording flaw: `Bold` called "the current master" |
| 2615 | `set_kerning` [["mr14_a", "mr14_b", -40]], `master` `Bold` | set and verified in `Bold`'s table; `current_master` `Regular` (about 85 %) |
| 2616 | `get_kerning` [["mr14_a", "mr14_b"]], with `master` `Bold`, then without | −40, `glyph : glyph`; without: 0, source `none` |

### Stage D (2617–2624)

| # | Step | Predicted |
|---|---|---|
| 2617 | the person selects `mr14_c`, then `mr14_e` (one click each); the title after each | "Unnamed: Regular" both times |
| 2618 | the person clicks the `Bold` row in Layers & Masters | "Unnamed: Bold" |
| 2619 | the person opens `mr14_a` … `mr14_g` one at a time; a screenshot of each, with the bottom bar | `mr14_a` B, 50 / 500 / 50; `mr14_b` 50 / 520 / 70; `mr14_c` 60 / 530 / 70; `mr14_d` one corner moved (the bar may lag); `mr14_e` two contours; `mr14_f` empty, width 480 if FontLab carried `Regular`'s new width over (about 60 %), else 500; `mr14_g` empty, width 500 |
| 2620 | the person looks at the KERNING panel | `mr14_a` `mr14_b` −40 |
| 2621 | `get_glyph_width mr14_b` and `get_kerning` [["mr14_a", "mr14_b"]], no master | 520; −40 |
| 2622 | the person clicks `Regular`; the bottom bar of `mr14_b` and `mr14_c`; the KERNING panel | "Unnamed: Regular"; 100 / 500 / 100 on both; no `mr14_a` `mr14_b` pair |
| 2623 | `finish_changes` | 32 changes (setup: 7 creates, 7 drawings, 7 widths; stage C: 5 drawings, 2 widths, 1 sidebearing write, 1 node move, 1 added contour, 1 kerning write; the refusal and the probes not counted), `complete`; the bold reminder |
| 2624 | the person closes the font with its X | FontLab asks to save; Don't Save |

2625–2629 are spare.

**What MP3 decides,** besides MP1's outcomes: 2612c and 2612e show whether a layer's own `inkBox()` can be trusted right after a node move, which the first recorded option of the outline-read design needs; the design is chosen after MP3.

**After MP3** (run in full, or stopped and not to be resumed, the user's call), in that session's end update: the record goes to [LIVE-TESTS.md](../LIVE-TESTS.md), its facts to [topics/masters.md](../topics/masters.md), [WHAT-WORKS.md](../WHAT-WORKS.md) and [topics/refusals.md](../topics/refusals.md), and **this file moves to `archive/MP1-PLAN-runs-<date>.md`** with a note of what ran, [MARKDOWN-MAP.md](../MARKDOWN-MAP.md) and every link to it updated. It does not stay live for another round; a further round gets a plan file of its own.
