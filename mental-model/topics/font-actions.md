# FontLab's own actions: overlaps and stems

How `remove_overlaps`, `adjust_stems` (listener 0.346, 0.347, 0.350 / server 0.195–0.198) and `components_to_outlines` (0.365 / 0.204, §8) let FontLab's Tools > Actions do the work, and the research behind them. The decisions: [DECISIONS.md](../DECISIONS.md) (2026-12-26).

## 1. The call

FontLab can run the entries of its Tools > Actions dialog from Python: `flPackage.runActions(QList<flGlyph> &glyphs, QStringList actions, int layer_mode, bool do_undo)` (the docstring, FontLab 8.9.5). [FontLab's help](https://help.fontlab.com/fontlab/8/whats-new/whats-new-12-scripts-extensions/) prints an example with `flatten_glyph`, `decompose` and `remove_overlap`; `layer_mode` is 0 for the current layer, 1 for the visible ones, 2 for all masters. Each action is a JSON text. The settings, from an action set saved in that dialog:
- `{"id": "remove_overlap"}`: no settings. The dialog adds that a fill (stroke) is expanded.
- `{"id": "adjust_stems", "horizontal": "90-110=+15", "vertical": "145-155=-20;90-110=130"}`: a range, then `+` or `-` for a change, or the new thickness. Not for diagonals ([help](https://help.fontlab.com/fontlab/8/whats-new/whats-new-08-test-adjust/)).
- `{"id": "change_weight", "simple": true, "parameter": 20, "h_weight": 14, "v_weight": 33, "keep_vertical": true, "keep_proportions": false, "adjust_sidebearings": true, "round_corners": false}`: `simple` uses `parameter`, otherwise the H and V weights count.

## 2. What the actions do (RA 4429–4459, [LIVE-TESTS.md](../LIVE-TESTS.md); one run each)

- **Remove overlap** gave exactly the expected outline, left a ring and its hole alone, and did not take a component apart; the component followed when its source was cleaned.
- **Adjust stems** took both stems of an `H` from 100 to exactly 120, 10 units on each side, so each sidebearing lost 10; height, crossbar and advance width stayed. A rule that matches nothing changes nothing.
- **On real letters** (4435–4437): Arial's `n` 88 to 108, `o` 91 and 90 to 111 and 110, arch and bowl following, heights and widths kept. `v` stayed as it was: diagonals have to be done another way, or an alphabet turns out uneven.
- **Change weight** (simple, 20) is no exact measure: stems 100 to 136.8, crossbar 100 to 129.8, height 700 to 702.6, advance width 600 to 631. It leaves a scale and an offset on the shape (97.73 % and 95.46 %, moved by 22 and 17), so the stored nodes are not the drawn ones. The same through FontLab's dialog, number for number (4439).
- **Edit > Undo** takes an adjusted stem back to exactly 100 (4440). The action that had changed nothing left an Undo step too.
- **Several letters in one call** work (4446: three in 0.007 s), and Edit > Undo in a glyph window takes back only the letter in front. **TrueType curves** stay TrueType (4447b).
- **Several masters** (4448b–4450b, Bahnschrift's `H`): layer mode 2 works on every master, mode 0 on the current one. A stem rule changes only the masters whose stems lie in its range, so each master needs a range of its own.
- **A copy in memory is ignored** (4441–4445, 4447–4450): `clone()` gives a true copy ([documentation](https://code.fontlab.com/fontlab-python-docs/reference/fontlab/flObject.html)), but the action changes nothing on a glyph that belongs to no font, without an error. The font stays untouched.
- **A preview works on a temporary layer** (4451–4459): a copy of the glyph's layer is added to the glyph, the action runs on it, it is read and removed. The glyph, its anchors, every master, the glyph count and the font's change flag stay as they were, and FontLab's window shows neither a layer nor an Undo step. Ten letters take 0.004 s; any master can be previewed.
- **The copy needs the glyph's smooth marks back.** `clone()` marks nodes smooth that only lie so; FontLab then keeps their handles in line, and the preview of Arial's `n` was 1 unit off at four points (4457). With the marks alike, preview and result were the same (4457b, 4457c).
- **A stem has to be exactly upright or level** (4478–4484, LN). A stem 83 wide and 674 high, `+20`: with no lean 103; leaning by 1 to 8 units over its height 93, since only the outermost point of each edge moves, so the stem turns; leaning by 12 units or more unchanged. One height was tried, so whether the limit is an angle or a distance is open. A level stroke does the same, with the whole amount on one edge.
- **In an italic** (Myriad Pro Italic, 11 degrees) `H I l E T` therefore stayed as they were, and `n` came out with one stem of 83 at the foot and about 102 at the top. Slanting `H` upright first did not help: after rounding, its stems still leaned by 2 units.
- **A thicker crossbar bends the leaning stems it meets** (4488): the corner moves straight up, not along the stem. In `E` with `+20` an edge went from 10.75 to 13.11 degrees.
- **Serif stems with one curved side can be skipped** (Caslon's `l r t f`); those with a curve on both sides moved.

## 3. The two tools

- **Route:** POST `/glyphs/actions` {"glyphs", "action", "master", "preview"}, up to 60 glyphs of one master; the server sends 25 at a time and goes through the masters itself, so the route takes no master header.
- **Preview:** per glyph a temporary layer (§2) with the glyph's smooth marks put back; the copy must then read like the glyph, or it is left alone. The reply gives both outlines and two fingerprints (SHA-1 of outline, smooth marks, width, anchors and guides), before and after.
- **Carrying out:** the server sends the fingerprints of the last preview. The listener checks the first one on every glyph of a request before it changes one, and again just before each; runs the action (since 0.350 with Undo off and our change mark, [transforms-and-undo.md](transforms-and-undo.md) §13); and compares the second. On a master that is not the glyph's active layer, that layer is active for the call. The outlines of the other masters are compared too. It stops at the first glyph that does not fit and puts nothing back.
- **Left alone, with the reason:** glyphs of components, components beside an outline, a scaled or turned element, a Power Brush, an open contour, an automatic layer, no layer on that master. The others go on: unlike `shift_points`, one such glyph does not refuse the call.
- **`adjust_stems`:** rules {"from", "to", "add"} or {"from", "to", "set"}, for upright and level stems, at most 10 each, ranges that do not meet; `per_master` for a font with several masters. `diagonals` names glyphs with a straight stroke longer than 15 % of the em and more than 15 degrees off both axes.
- **The check of every straight stem (server 0.196; since 0.197 also on the results of §4):** the edges of every straight stem are followed from the outline before to the one after. When an edge's two ends move off its old line by different amounts (more than half a unit), or a stem in a range misses the asked thickness (by more than a unit), the letter is left alone. A stroke is a stem when it leans as `H I l n` do (within 2 degrees) or by at most 5 degrees, in an italic 1; the others are diagonals. In 312 letters of six upright fonts it spoke up twice, rightly: `M` with splayed legs, and Caslon's `f`. Where FontLab changed the number of points it cannot tell and says nothing; not seen with stems so far.
- **`keep_sidebearings`:** afterwards the sidebearings are set back by what the preview measured, through `/glyphs/edit`, for the letters and for the accented letters as wide as their letter. On a master that is not FontLab's current one the listener cannot do that for glyphs of components (4464): they are named in `accented_not_widened`.
- **`remove_overlaps`:** `masters_note` says when masters no longer hold the same points. In Bahnschrift FontLab's result left the old outline by at most 0.63 of 2,048 units (12 letters).
- **The picture:** red is what goes away. A curve FontLab only cut in two is not red, as long as it runs within a thousandth of the em of the new outline (`_curves_left`).
- **Undo:** `take_back=true` in both tools (§4), FontLab's Undo no longer. After an overlap was removed the outline is put back as a whole by the action `set_outline` (contours in place assigned, the others added at the end or removed), since its number of contours and points changed (4536, 4537). An outline that cannot be built again, a contour starting off the curve, is named in the preview (`cannot_be_taken_back`). Until 0.349 FontLab's Undo took back one letter at a time (4440, 4446).

**Live** (LN 4471–4491, Claude Code and a script; OJ 4460–4470, as a script): a one-master test font and Bahnschrift, 12 masters, both open at once; 21 letters changed in 0.7 s, 52 previewed in 0.7 s.

## 4. Stems that lean (listener 0.347 / server 0.197; SL 4492–4509)

**The way** (`_as_letters` in the server):
1. The font's slant comes from `H I l n`. When they lean by different amounts, 15 to 21 degrees in Caslon, the middle counts, with a wider reach and a warning in `italic_note`.
2. The letter is copied without its slant, in whole units, and all points of a stem's edge go on one exactly upright line, those of a level stroke on a level one. Where a curve runs upright between two points the copy gets a point there: FontLab finds a round side by its outermost point.
3. FontLab's action runs on that copy, on the temporary layer.
4. What each point moved is added to the letter's own point, sideways and along the slant. Where the copy had extra points, the control points move so that the curve follows best (least squares). Smooth joins keep the bend they had, also after rounding.
5. When a stem was missed, a second try without the extra points: FontLab can overlook a stem beside them (`i j`).
6. The check of §3 and a limit for kinks (3.5 degrees) decide; otherwise the letter is left alone.

**Which letters:** in an italic all, the round ones too; in an upright font those the check of §3 stops. Exactly upright stems stay with FontLab's own action.

**Results (previews of 52 letters each, 4492):** every straight stem as asked and its lean kept, round sides within about a unit.

| Font | Left alone | One round side missed |
|---|---|---|
| Myriad Pro Italic, `+20`, `+50` | none | `b`, partly |
| Myriad Pro Bold Italic, `+30`, `-30` | `f` | `s`, partly |
| Minion Pro Italic | none | `g h` |
| Arial Italic (TrueType, as the next five) | `j` | `a`, `e` partly |
| Times New Roman Italic | `h` | `f g` |
| Verdana Italic | `a` | `e`, partly |
| Segoe UI Italic | `g t` | `a p`; `B U` partly |
| Georgia Italic | `i` | `a`; `g h n o y` partly |
| Calibri Italic | none | `B P d e s` |
| Adobe Caslon Pro Italic | `p` | many; of `m`, `u`, `b` one stem changes and another stays |

A missed round side is FontLab's doing: in upright Myriad Pro it widens one side of `e` by 11 of 20 as well. `round_sides_missed` names the letters that got less than half.

**Writing:** the points are set by the action `set_points`: same number and kinds of points, the fingerprint of the preview checked first, read back afterwards, our change mark. **FontLab's Undo does not take it back** (4501). With the letter closed there is no entry; with it open "Undo Glyphbridge Move Nodes" stands in the menu and changes nothing.

**`take_back=true`** remembers the last change of each tool while the server runs. Widths go back first, then the points, by `set_points`. Every glyph must still be as the change left it.

**Not explained:** once Undo on `H` of Myriad Pro Italic, a letter slanted and adjusted under 0.195 (4482), brought the outline back together with a layer `gb_temp_action` (4502). Three tries to repeat it stayed clean. A letter that holds such a layer is left alone, with the advice to delete it. FontLab's margins lag after points are set, as after `move_nodes`, so `get_design_measurements` can pass over such a letter until FontLab redraws it.

## 5. Open

Other AI apps; measuring a letter right after a change (its margins lag, 4507); stems of old-style italics; a cubic design file; Undo on a font with several masters; components beside an outline; macOS; the advanced weight.

## 6. Components into outlines: what FontLab does (DC 4510–4523, research only)

| | `decompose` | `flatten_glyph` |
|---|---|---|
| Drawing, width | the same | the same |
| Components in components | all opened | all opened |
| Elements afterwards | one, with an outline already there; overlaps stay | the same |
| A mirrored component | **its contours run the wrong way**, and unmirrored ones beside it can be turned round too (4649) | direction corrected, another start point |
| Smooth marks | kept, and more set, as in `clone()` | some lost |
| Anchors | the sources' anchors come along; the glyph's own wins | the glyph's own only |

Settings: none, `{"id": "decompose"}`. The preview on a temporary layer equals the result (4514), on a font with several masters too. Undo: [transforms-and-undo.md](transforms-and-undo.md) §13. Not run: a Power Brush, an automatic layer, a component at a fraction of a unit, `flatten_glyph` for real.

## 7. Opened components put back, directions put right (CB 4643–4651, by probe: `/debug/tryactions&action=decompose&then=`, listener 0.363, 0.364)

- **The components come back exactly from plain data:** source, its layer, the full matrix, the order, the drawing and the width; shifted, mirrored, scaled and turned ones, and a component in a component. Afterwards they follow edits of their source, through two levels too (4647, 4651).
- **How:** the opened shapes out with `removeShape`; per component a temporary layer with `recipe` = the source's name, `buildAuto()`, then `transform` and `componentLayer` set, `addShape` to the glyph's layer, the temporary layer removed. One recipe build per component (the tool builds them together, §8); contours of the glyph's own are rebuilt in their place in the order (stub-tested only). `add_component` refuses a source built from components; this way does not need to.
- **Directions:** turn round every contour that runs otherwise than in the glyph it was drawn in, by the sign of its area. This agreed with `flatten_glyph` on nine glyphs of Arial (4650). Counting mirrorings does not work: in `uni04EC` `decompose` left the mirrored letter and turned its two plain dots (4649). `contour.reverse()` keeps every point and the start point.
- **`decompose` rounds to whole units:** a component scaled to 80 % and turned by 30° moved by up to 0.49 (4645). A preview should say so.
- **Anchors** of the sources come along (§6) and stay when the components are put back: a tool has to compare and remove them.

Not run: both steps in different requests, as a `take_back` would; Undo after them; own contours beside components, live; an automatic layer, a component at a fraction of a unit, several masters, macOS.

## 8. `components_to_outlines` (listener 0.365 / server 0.204; CO 4652–4663, CC 4664–4668)

**Opening** (`_co_look`, `_co_write`, `_co_finish`): `decompose`, first on a temporary layer, then on the glyph; after it directions, the sources' smooth marks and the anchors are put right, and every point must lie within 0.51 units of where the glyph drew it. Glyphs built from others in the list go first, since they read otherwise once a source is opened. 900 of 900 Arial composites passed the preview (4654).
- **FontLab's sidebearing fields can change:** it leaves an accent out of a composite's sidebearings ([reading.md](reading.md)), in an outline it counts (`uni1F9B` 764 to 0). Drawing and width stay. The preview names such glyphs (`sidebearings_shown`).

**Putting back** (`_co_back`, `_co_join`), from the plain data of the preview:
- **All components from one recipe, `a+b`.** Built alone, an accent counts in the sidebearings (4655, 4658); from a joined recipe it is left out, as before. FontLab's sidebearings then decide: when they are not the old ones, or a name holds `_` or `+`, each component is built alone. Both kinds came back (4661).
- **One change mark per glyph and request.** With two, the older view did not take the components over (`not_synced`), and at the next `create_glyph` they turned into plain contours (4660). With one they stayed, also after a listener restart (4661–4663). **The condition** (4672): in one request a plain outline becomes components, then FontLab's `Update` runs twice, each time followed by the guard's full comparison of both views (`_guard_classify`). A light mark (width) before or after does no harm, nor do three marks on a composite that was one before. No other tool does this (4669–4671, 4673, 4674).
- When building fails, the outline is put back (stub-tested only). A source edited meanwhile shows its new drawing (`drawn_differently`, 4656).

**Through Claude Code** (4664–4668): the preview, the writing with the user's yes, `take_back` after a base letter was edited, and the components still there after a new glyph.

Not run: more than three glyphs written by the tool itself, a design file, macOS.
