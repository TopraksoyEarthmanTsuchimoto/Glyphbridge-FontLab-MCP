# FontLab's own actions: overlaps and stems

How `remove_overlaps` and `adjust_stems` (listener 0.346 / server 0.195) let FontLab's Tools > Actions do the work, and the research behind them. The decisions: [DECISIONS.md](../DECISIONS.md) (2026-12-26).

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
- **Several letters in one call** work (4446: three in 0.007 s), and Edit > Undo takes back only the letter in front. **TrueType curves** stay TrueType (4447b).
- **Several masters** (4448b–4450b, Bahnschrift's `H`): layer mode 2 works on every master, mode 0 on the current one. A stem rule changes only the masters whose stems lie in its range, so each master needs a range of its own.
- **A copy in memory is ignored** (4441–4445, 4447–4450): `clone()` gives a true copy ([documentation](https://code.fontlab.com/fontlab-python-docs/reference/fontlab/flObject.html)), but the action changes nothing on a glyph that belongs to no font, without an error. The font stays untouched.
- **A preview works on a temporary layer** (4451–4459): a copy of the glyph's layer is added to the glyph, the action runs on it, it is read and removed. The glyph, its anchors, every master, the glyph count and the font's change flag stay as they were, and FontLab's window shows neither a layer nor an Undo step. Ten letters take 0.004 s; any master can be previewed.
- **The copy needs the glyph's smooth marks back.** `clone()` marks nodes smooth that only lie so; FontLab then keeps their handles in line, and the preview of Arial's `n` was 1 unit off at four points (4457). With the marks alike, preview and result were the same (4457b, 4457c).

## 3. The two tools

- **Route:** POST `/glyphs/actions` {"glyphs", "action", "master", "preview"}, up to 60 glyphs of one master; the server sends 25 at a time and goes through the masters itself, so the route takes no master header.
- **Preview:** per glyph a temporary layer (§2) with the glyph's smooth marks put back; the copy must then read like the glyph, or it is left alone. The reply gives both outlines and two fingerprints (SHA-1 of outline, smooth marks, width, anchors and guides), before and after.
- **Carrying out:** the server sends the fingerprints of the last preview. The listener checks the first one on every glyph of a request before it changes one, and again just before each; runs the action with Undo on; and compares the second. On a master that is not the glyph's active layer, that layer is active for the call. The outlines of the other masters are compared too. It stops at the first glyph that does not fit and puts nothing back.
- **Left alone, with the reason:** glyphs of components, components beside an outline, a scaled or turned element, a Power Brush, an open contour, an automatic layer, no layer on that master. The others go on: unlike `shift_points`, one such glyph does not refuse the call.
- **`adjust_stems`:** rules {"from", "to", "add"} or {"from", "to", "set"}, for upright and level stems, at most 10 each, ranges that do not meet; `per_master` for a font with several masters. `diagonals` names glyphs with a straight stroke longer than 15 % of the em and more than 15 degrees off both axes.
- **`keep_sidebearings`:** afterwards the sidebearings are set back by what the preview measured, through `/glyphs/edit`, for the letters and for the accented letters as wide as their letter. On a master that is not FontLab's current one the listener cannot do that for glyphs of components (4464): they are named in `accented_not_widened`.
- **`remove_overlaps`:** `masters_note` says when masters no longer hold the same points. In Bahnschrift FontLab's result left the old outline by at most 0.63 of 2,048 units (12 letters).
- **The picture:** red is what goes away. A curve FontLab only cut in two is not red, as long as it runs within a thousandth of the em of the new outline (`_curves_left`).
- **Undo:** FontLab's Edit > Undo takes back one letter at a time (4440, 4446; one master). Whether the widths of `keep_sidebearings` come back too is not tested.

**Live** (OJ 4460–4470, as a script): a one-master test font and Bahnschrift, 12 masters, both open at once; 21 letters changed in 0.7 s, 52 previewed in 0.7 s.

## 4. Open

Claude Code and other AI apps; an italic (are its leaning stems found?); a cubic design file; Undo on a font with several masters; components beside an outline; macOS; the advanced weight; `decompose` and `flatten_glyph` (components into outlines).
