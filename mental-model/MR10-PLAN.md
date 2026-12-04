# MR10 plan: writing to a master that is not current (listener 0.231)

The live run of listener 0.231's research stages ([CHANGELOG.md](CHANGELOG.md) 0.231; the probe: [topics/server-and-endpoints.md](topics/server-and-endpoints.md), masters probe). Planned 2026-12-04, **not yet run**. When it has run, its record goes to [LIVE-TESTS.md](LIVE-TESTS.md), its facts to [topics/masters.md](topics/masters.md), and this file to `archive/` with a note of what ran.

**Why:** the second build of design d, a `master` parameter ([DECISIONS.md](DECISIONS.md), 2026-11-28), needs to know whether a write to the layer of a master that is not current changes that layer only, leaves FontLab's current master and the glyph's active layer alone, and survives the sync. For sidebearings it needs to know which of two routes works (names only 2428–2430: no call sets them on a layer that is not active).

## Conditions

- Windows, FontLab 8.9.5 in **Demo mode**. **No File > Save stage is needed**, so the run can be completed on this PC.
- Listener 0.231 / server 0.103. The listener was restarted alone on 2026-12-04 and `fontlab_status` read 0.231 / 0.103 with no font open. A new Claude Code session starts the run. If the listener has been restarted since, every stage's count of 10 starts again, which is fine.
- Test numbers **2431–2455**, glyph prefix **`mr11_`** (the probe accepts only names starting with `mr`). A repeat uses `mr12_` and new numbers.
- **Rules:** one GUI action at a time, saying what not to touch. The agent restates each prediction in chat before its call; the predictions below were written before the run. The person may quit FontLab without saving at any point; the plan is re-runnable from stage A.
- Probe calls are made with `curl` against `http://127.0.0.1:8765/debug/trymaster?…&go=yes`. Each gated call needs the person's go-ahead; one "go" for stage C covers 2440–2447.

## Stage A: the font (2431–2439)

| # | Step | Predicted |
|---|---|---|
| 2431 | `fontlab_status` | 0.231 / 0.103, reachable, no font open |
| 2432 | the person: File > New Font | "Unnamed Regular", one master `Regular` |
| 2433 | `create_glyph` `mr11_a` … `mr11_e` | each created, layer `Regular`, marked; the 0.230 warning about the skipped refresh |
| 2434 | `draw_polygon` on each: (100,0) (400,0) (400,300) (100,300) | `verified`, 1 shape, 4 nodes; advance 0 (as 2096) |
| 2435 | `set_glyph_width` 500 on each | 0 → 500, modern route, marked |
| 2436 | the person: Add Layer, name `Bold`, All glyphs, Add font master, If layer exists: Skip, not filled, not rasterized (as 2099; screenshot of the dialog first) | the title reads "Unnamed: Bold"; the grid thumbnails are empty |
| 2437 | `draw_polygon` on `mr11_a`: (50,0) (450,0) (450,400) (50,400) | refused once (`master_unconfirmed`, `Bold` named), nothing changed; repeated: `verified` on `Bold`, advance 500 (as 2100, less firm), sidebearings 50 / 50 |
| 2437b | the same square on `mr11_b` … `mr11_e` | `verified` on `Bold`, no refusal |
| 2438 | the person clicks the `Regular` layer in Layers & Masters (aligns every glyph, 2112) | the title reads "Unnamed: Regular" |
| 2439 | `trymaster stage=state name=mr11_a` | current `Regular`, active `Regular`; `Regular` 500, ink x 100–400, 100 / 100; `Bold` 500, ink x 50–450, 50 / 50 |

## Stage B: a refusal and a control (2440–2441)

| # | Call | Predicted |
|---|---|---|
| 2440 | `stage=movenode&name=mr11_a&master=Regular&contour=0&node=2&dx=10&dy=-20` | refused: `Regular` is FontLab's current master; no write call, no `Update`; counted (`movenode` 1) |
| 2441 | `stage=width&name=mr11_e&master=Bold&value=520` (the control, as 2102) | `Bold` 520, `Regular` 500; `Update` without error |

## Stage C: the three stages on `Bold` while `Regular` is current (2442–2447)

Common predictions for every call, unless stated:
- `other_masters_unchanged` true;
- `active_layer_unchanged` true (`Regular`);
- `current_master_unchanged` true (`Regular`);
- the same layer state through the rebuilt wrapper;
- `layer.transform` reads the identity (first read live).

| # | Call | Predicted | Alternatives the result rules out |
|---|---|---|---|
| 2442 | `stage=movenode&name=mr11_a&master=Bold&contour=0&node=2&dx=10&dy=-20` | node 2 of `Bold` (whichever corner FontLab numbers 2, read in `state_before`) moves by (+10, −20); `mismatches` []; `changed_as_expected` true (about 70 %) | the move lands on `Regular`, or the sync drops it |
| 2443 | `stage=addcontour&name=mr11_b&master=Bold&x0=600&y0=600&x1=650&y1=650` | `Bold` holds 2 contours, the rectangle last; `Regular` 1; `changed_as_expected` true (about 70 %) | the contour lands on `Regular`, or in a new shape |
| 2444 | `stage=sb&name=mr11_c&master=Bold&how=active&left=60&right=70` | `active_during` `Bold`, `setsb_returned` true, `switched_back` true; `Bold` nodes +10 in x, width 530, sidebearings 60 / 70; `changed_as_expected` true (about 75 %) | `pkg.master` follows `setActive` (MR6 2119 says it does not) |
| 2445 | the person selects `mr11_c` in the grid (one click), then `mr11_e` (one click); the title after each | the title stays "Unnamed: Regular" both times: no split (about 80 %) | — |
| 2446 | `stage=sb&name=mr11_d&master=Bold&how=layer&left=60&right=70` | `shift_dx` 10, `transform_built` "in place", no `apply_error`; `Bold` nodes +10 in x, width 530, sidebearings 60 / 70, layer and element matrices the identity after (about 55 %) | `applyTransform` sets `layer.transform` (`dx` 10) or the element's matrix, leaving the nodes |
| 2447 | `stage=movenode&name=mr11_e&master=Bold&contour=0&node=0&dx=-10&dy=0&mark=yes` | as 2442, and `fontlab_changed_mark` `called` true, `glyph_has_changes` true (the icon says nothing here: the font is already marked) | — |

## Stage D: FontLab's own view (2448–2455)

| # | Step | Predicted |
|---|---|---|
| 2448 | the person clicks the `Bold` layer in Layers & Masters | the title reads "Unnamed: Bold" |
| 2449 | the person opens `mr11_a` … `mr11_e` one at a time; a screenshot of each, with the bottom bar (left / width / right) | as each reply's `state_after`: `mr11_a` one corner moved; `mr11_b` two contours; `mr11_c` and `mr11_d` 60 / 530 / 70; `mr11_e` 40 / 520 / 70 if node 0 is a left corner, 50 / 520 / 60 if a right one (read in 2447's `state_before`); the Elements panel of `mr11_d` shows no transform |
| 2450 | `trymaster stage=state name=mr11_d` (`Bold` now current) | as 2446's `state_after`; current and active `Bold` |
| 2451 | the person clicks `Regular`; the bottom bar of `mr11_c` and `mr11_d` | 100 / 500 / 100, unchanged: no width followed, since both masters' widths were set (compare 2198) |
| 2452 | `trymaster stage=state name=mr11_c` | `Regular` as in 2439; `Bold` as after 2444 |
| 2453 | `finish_changes` | the change count with the bold reminder (the probe writes are not in the server's count; the record names them) |
| 2454 | the person closes the font with its X | FontLab asks to save (the tools marked it); answer Don't Save |
| 2455 | spare, for a repeat of one step | — |

## What each outcome decides

- **2442 and 2443 hold:** the layer-level edit tools (`move_nodes`, `add_contours`, and very likely `remove_contours`) can take a `master` parameter without touching the active layer.
- **Sidebearings and widths:** `set_glyph_width` already has a proven route by name (2102). For `set_glyph_sidebearings`:
  - if 2444 holds and 2445 shows no split, route A (switch, `setSB`, switch back) is usable;
  - if 2446 holds, route B avoids changing the active layer at all;
  - if both hold, the design choice between them is the user's.
- **A failed prediction:** record it, stop that stage, and propose a follow-up probe before any design.
