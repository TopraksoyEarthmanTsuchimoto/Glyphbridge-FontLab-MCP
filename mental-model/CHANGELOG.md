# Changelog

One entry per release of the two scripts, newest first. The listener's `VERSION` and the server's `SERVER_VERSION` are bumped together with the header line of each file. From 2026-11-28 to 2026-12-01 two forks used the same numbers: a bare version means the Windows line, and the Mac visit's builds are written "Mac fork 0.223", "Mac fork 0.224" and "Mac fork server 0.100" ([DECISIONS.md](DECISIONS.md), 2026-12-03).

Earlier history, in full: [archive/listener-history-to-v0.95.md](archive/listener-history-to-v0.95.md) and [archive/server-history-to-v0.31.md](archive/server-history-to-v0.31.md). What was proven live, and when, is recorded in the topic files and [CHECKLIST.md](CHECKLIST.md).

## Listener v0.368 / server v0.212 (2026-12-27): plain words on Undo, /shutdown and /restart act as they answer

- **`undo_note` of the outline edits, where Undo cannot be promised** (the glyph's window not opened before, several masters, a Power Brush, an older listener): the way back with a tool, then one shared sentence, "FontLab's Edit > Undo is not a way back here, and in the Font window it can throw other work away." Until 0.211 twelve notes quoted single tests from before Undo was built ("was not tried", "was greyed out in testing"). Where Undo works the reply is as before.
- **Kerning:** `remove_kerning` and the four tools for kerning groups, in seven texts, say never to use Edit > Undo, since in the Font window it can take back all glyphs and kerning Glyphbridge added at once (4598). They said "not tested" or "not known".
- **Listener, fixed (a false success):** `GET /shutdown?…` and `GET /restart?…` answered "shutting down" or `restarting` true and did nothing. The act now reads the address as the answer does. `POST /shutdown`, never handled, is off the route list.
- Tests: create_unicode section 119, listener lines 1333a–1333h; 12 planted faults, all caught. Reading the test diffs showed that `remove_kerning` finds one of these sentences by its words to adapt it for class pairs: corrected before the release. Live 4735–4740.

## Server v0.211 (2026-12-27): FontLab's direction flag explained

- **`get_glyph_outline` explains a flag that goes by the lines through all points:** where a control point far outside makes those lines turn the other way round than the curve, a note says that `direction_computed` is right and why FontLab's flag differs. Until 0.210 the WARNING told the agent to doubt the right value. The WARNING stays for a flag that disagrees for any other reason; `flag_follows_known_inversion` is false in both cases, as before.
- Tests: create_unicode lines 11g3; 3 planted faults, all caught. Live 4723–4725, as a script.

## Server v0.210 (2026-12-27): replace_contours judges a reversed contour by its curves

- **`direction_changed` of `replace_contours`** compares the direction along the curves, as `direction_computed` does since 0.209. It used all points, control points included, which one of them far outside can turn: a false alarm (4720), or none where one is due.
- Tests: create_unicode lines 72a0; 2 planted faults, both caught. Live 4720–4722, as a script, the old server as control.

## Server v0.209 (2026-12-27): a contour's direction from its curves

- **`direction_computed` in `get_glyph_outline`, and `cw` / `ccw` in `get_compact_outlines`, are worked out along the curves.** Until 0.208 the modern route joined only the nodes on the curve. In Caladea, a TrueType font, 141 of 846 contours had no direction (one or two such nodes) and 15 the wrong one, the outer contours of `e`, its accented forms and `two` among them; `get_glyph_outline` warned that FontLab's flag disagreed, `get_compact_outlines` did not. The older route was right.
- "undetermined" stays for contours without an area. No tool changed a glyph by this value.
- Tests: create_unicode lines 11g2; 4 planted faults, one caught only after a shape was added. Live 4717–4719, as a script.

## Listener v0.367 / server v0.208 (2026-12-27): TrueType curves when editing a letter

- **`add_contours` and `replace_contours` have `truetype=true`:** cubic drawings are converted by the code of `draw_path`, at most 1 unit off; `truetype` in the reply says how far. `off` in `replace_contours` stays as it was, also beside converted contours in one call. POST `/glyph/contours/add` takes `off` too; `replace_contours` needs no new listener.
- **`curves_note`** in both, when the new contours have another kind of curve than the glyph's other ones, or, beside lines alone, than the usual letters of the font. Nothing is refused or converted unasked.
- **`preview_edit`** shows the converted shape and gives the same two fields; it also lists what was rounded before the conversion.
- The description of `replace_contours` was tightened to stay under 4,096 characters; no rule was dropped.
- Tests: create_unicode section 118, listener lines 3367; 9 planted faults, all caught. Live 4705–4710, as a script.

## Listener v0.366 / server v0.207 (2026-12-27): new letters in TrueType fonts

- **`draw_path` has `truetype=true`:** the drawing stays cubic; the server converts it to quadratic curves in whole units, at most 1 unit off, and the listener writes them in one step (`off` in a point of POST `/glyph/path`, as `replace_contours` has it). `truetype` in the reply gives the largest deviation and the number of nodes, and the nodes that whole units left no longer smooth. A curve that would stay more than 1 unit off is refused, with the point named.
- **`curves_note`** says when a letter now has another kind of curve than the font.
- **`preview_new_glyph` takes TrueType fonts** and shows the converted shape, the same one `draw_path` writes. It needs listener 0.366 there, and 0.319 in other fonts as before.
- Offline, all 257 drawn glyphs of a cubic font converted: none more than 1 unit off; 107 of 4,043 smooth nodes lost the mark, turned by at most 4.4 degrees.
- Tests: create_unicode section 117, listener lines 3366; 12 planted faults, all caught. Live 4695–4699, as a script.

## Server v0.206 (2026-12-27): Latin stand-ins, heights of the whole study, shorter study replies

- **`preview_new_glyph` shows a Cyrillic or Greek letter the font lacks as its Latin twin** in the words, 39 pairs, and names it under `latin_stand_ins`; never where the font has the letter. Letters without a twin stay gaps.
- **Its height check compares with every letter and figure seen in the study,** not only with those beside the new letter; signs do not count.
- **`study_typeface` gives one line of text a glyph,** the field names once in `columns`: page 1 of Nueva 2,299 characters instead of 7,818.
- Tests: create_unicode section 116; 9 planted faults, all caught, one only after a test was added (a wrong twin). Live 4685–4687, as a script.

## Server v0.205 (2026-12-27): drawing missing letters in the font's own style

- **New tool `study_typeface`** (67 tools): the font's capitals, small letters, figures, signs, related letters, Greek and Cyrillic, 26 a page, as large pictures with height lines, and for each its widths, sidebearings, heights and average stroke. The last page gives the questions to decide.
- **New tool `preview_new_glyph`:** letters that are not in the font yet, in one to three versions, large beside letters of the font and in words. It refuses until every page was seen and every decision names the glyphs it rests on and those that disagree, and asks for the language of letters that are not Latin. It names a hole that would be filled, contours that run the other way, a height slightly off and strokes over 10 % outside those of the letters beside it (measured on this font alone). The person chooses; writing stays with `create_glyph`, `draw_path` and `set_glyph_width`.
- Both read only. No new listener route: needs listener 0.319. Refused: a font with TrueType curves, until a live test.
- Reading x-height and cap height moved out of `render_glyph_shape`'s code into a function of its own; its replies are unchanged.
- Tests: create_unicode section 115; 22 planted faults, all caught. Live 4675–4684. The research behind it: [topics/missing-glyphs.md](topics/missing-glyphs.md).

## Listener v0.365 / server v0.204 (2026-12-26): components into outlines

- **New tool `components_to_outlines`** (65 tools): opens the components of 1 to 200 glyphs by FontLab's Decompose, after a picture and always the person's yes, since the glyphs then no longer follow their base letters. Directions, smooth marks, own anchors and width stay right; rounding and changed sidebearing fields are named. `take_back=true` builds the components again. Fonts with one master ([topics/font-actions.md](topics/font-actions.md) §8).
- `/glyphs/actions` takes `open_components` and `restore_components`.
- Found live before the release: accents came back counted in FontLab's sidebearings (4655), and components put back turned into contours at the next refresh, because the glyph was marked twice in one request (4660).
- FontLab's change mark of the three action tools reads "Glyphbridge stems, overlaps, components".
- Tests: stub_listener 5206–5217, create_unicode section 114; 20 planted faults, all caught. Live 4652–4663.

## Listener v0.363 and v0.364 (2026-12-26): components opened and put back, for research

- Research only, no tool changes: `/debug/tryactions&action=decompose` takes `then=components` (the opened components built again from plain data) and `then=reverse` (contours that run otherwise than in their source glyph turned round). 0.363 counted mirrorings for that, which was wrong for a mirrored part beside a plain one (4649); 0.364 compares each contour with its source.
- Tests: stub_listener 5204–5205b; 8 planted faults, all caught after one test was made stronger. Run live 4643–4651 ([topics/font-actions.md](topics/font-actions.md) §7).

## Listener v0.362 (2026-12-26): drawing into a glyph emptied by hand

- **`draw_path` and `draw_polygon` refused a glyph whose drawing had been deleted by hand** when another glyph uses it as a component: FontLab then keeps an element without contours (4638, 4640). It is taken out right before the new drawing goes in, after every check; `empty_element_removed` in the listener's reply. Glyphs built from it follow (4641, 4642).
- Tests: stub_listener 667a; 5 planted faults, all caught.

## Listener v0.361 (2026-12-26): a drawing deleted by hand

- **`restore_lost_work` missed a drawing deleted by hand in the glyph window:** FontLab keeps an element without contours there, so the glyph did not count as empty, and the reply said that no glyph was (4635). It counts now, and that element is removed before the drawing comes back (4636).
- **The question of `remove_contours`** said that Edit > Undo cannot bring the contours back. With one master it can, in the glyph's own window when that is open (4632); the question says so (4637). With several masters it is unchanged.
- Tests: stub_listener 5203–5203d; changed: 2961b; 12 planted faults, 11 caught, the twelfth showed a needless condition, taken out.

## Listener v0.360 / server v0.203 (2026-12-26): a glyph that Undo emptied

- **No safety step on an empty glyph any more:** the ten steps of a new font were made on its first glyph while that was still empty, so one Undo emptied it again after it was drawn (4617, 4619).
- **An emptied glyph is noticed** (`emptied` in `lost_work`) and its drawing, components, width and anchors come back with `restore_lost_work` (`drawings_of_empty_glyphs`, `drawings_back`), after the preview and the person's yes, only while the glyph is empty. One emptied by hand is not told, but listed when asked and nothing else is lost; beside a loss it is only named (`empty_for_another_reason`).
- Its last drawing stays remembered through later changes. Ten new steps follow such a restore; `/changes` tells the font's history position (`place`, `seen`).
- `restore_lost_work` needs listener 0.360. Tests: stub_listener 5201–5202a, create_unicode 113t–113y; changed: 5162e, 5167; 53 planted faults, all caught after twelve got a test of their own. Run live as a script 4617–4629.

## Server v0.202 (2026-12-26): what "nothing lost" means

- `restore_lost_work` said that nothing Glyphbridge added was missing although an Undo had emptied a glyph (4613). The reply and the tool description now say what is looked at: missing glyphs, kerning entries and groups, not a glyph that is still there but emptied or changed. Only words changed. Tests: create_unicode 113n.

## Listener v0.359 / server v0.201 (2026-12-26): lost work, three gaps closed

- **A glyph the tools had deleted and made anew hid a loss:** Undo brings its old version back under the same name, and the remembered kerning was dropped without a word. Now the loss is told, the kerning comes back, and the glyph is named (`old_version_back`), not overwritten (4611).
- `lost_work_note` says when only a part, or nothing, can come back. `safety_net_note` tells once per font that more than 500 new glyphs or 5,000 kerning entries were added.
- `restore_lost_work` needs listener 0.359. Tests: stub_listener 5200–5200f, create_unicode 113r, 113s; 53 planted faults, all caught after four got a test of their own.

## Listener v0.358 / server v0.200 (2026-12-26): lost work comes back

- **New tool `restore_lost_work`** (64 tools), over the new route POST `/font/restore`: puts back the glyphs, kerning and kerning groups that FontLab's Undo in the Font window threw away, after a preview and the person's yes ([topics/transforms-and-undo.md](topics/transforms-and-undo.md) §15).
- **The listener remembers** what the tools add, per font and in memory only, also across its own restart, and says `lost_work` in its replies when it is gone; the server tells the agent once per loss (`lost_work_note`), also when the call was refused.
- `/changes` tells how much is remembered (`safety_net`). A change takes about 0.1 to 0.2 s more after its reply in a font of 4,650 glyphs, nothing measurable in a small one. An older listener or server works as before, without the net.
- Tests: stub_listener 5199–5199z, create_unicode section 113; changed: 2803 (one more read), 5169; 40 planted faults, all caught after nine got a test of their own. Run live as a script 4602–4610.

## Listener v0.354 to v0.357 / server v0.199 (2026-12-26): Edit > Undo takes back an edit of one glyph

- **FontLab's Edit > Undo and Redo work for the edit tools and the width, sidebearings and anchors of one glyph,** in that glyph's window when it was open before the edit; `undo_note` says when ([topics/transforms-and-undo.md](topics/transforms-and-undo.md) §14). Not for several masters, Power Brush shapes, automatic layers, many glyphs in one call.
- **Fewer safety steps:** ten in a font, not one more after every later change, and made before such an edit, so that the edit is on top of the Undo list.
- Header `X-Glyphbridge-Undo: window` in the request, `undo_in_window` in the reply. An older listener or server works as before.
- Corrected, found live before the release: a new font had no safety steps in its first 5 seconds (0.355, 4580); one Undo emptied a glyph the tools had drawn before its window was opened (0.357, 4583). 0.356: `/debug/tryundo&stage=check` takes `&on=glyph|layer|shape`.
- Tests: stub_listener 5167b, 5170w–z, 5183, 5190–5199, create_unicode section 112; 50 planted faults, all caught after four tests were made stronger. Run live as a script 4580–4595.

## Listener v0.353 (2026-12-26): a mark without an edit, for research

- Research only: `/debug/tryundo&stage=mark` makes one recursive change mark on a test glyph, 20 per listener run. Tests: stub_listener 5182; 3 planted faults, all caught. Run live 4566d–4577b.

## Listener v0.352 (2026-12-26): many steps, and the tools' marks on test glyphs

- Research only: `/debug/tryundo&stage=steps&count=N` (1 to 200, at most 20 s, 6 calls) records steps as `_undo_step` does. `stage=tools&on=yes|no` gives every tool's change mark on glyphs named `ud` and a digit the recursive form, until the listener restarts; off at every start. 40 reads instead of 20.
- Tests: stub_listener 5179–5181; 17 planted faults, all caught after two limits got a test. Run live 4565–4567b.

## Listener v0.351 (2026-12-26): a research probe for FontLab's Undo

- Research only, no tool changes: `/debug/tryundo` (gated, glyphs named `ud` and a digit, one font, one master). `stage=read`: the history values of the font and one glyph, one `flPackage.hasPackageHistoryStorages` and the type of `historyStack()`. `stage=check`: one `flPackage.checkInitHistoryState(<the current position>)`, the history before and after. `stage=edit&mark=after|after_recursive|both_recursive|before_recursive&what=move` (`&contour=C&node=N&dx=DX&dy=DY`) or `what=contour`: one outline edit with the change mark before it, after it or both. FontLab's documentation says to mark before the change; our tools mark after it.
- Limits per listener run: 20 reads, 3 checks, 20 edits.
- Tests: stub_listener 5170–5178; 34 planted faults, all caught, the unchanged copies pass. Run live 4551–4564: with a recursive mark after an edit, Undo and Redo work ([topics/transforms-and-undo.md](topics/transforms-and-undo.md) §14).

## Listener v0.350 / server v0.198 (2026-12-26): FontLab's Undo no longer deletes our work at once

- **A recording step after our changes.** One FontLab command and one Undo in the Font window could delete every glyph and kerning pair Glyphbridge had added, and Redo did not help. Now FontLab records steps of its own ("Undo Action: Adjust Stems") after our changes, ten at the first one in a font, then at most one in 5 seconds, so that its Undo needs that many presses to get there ([topics/transforms-and-undo.md](topics/transforms-and-undo.md) §13). Undoing the oldest step still does it; undoing another can put one glyph back to an earlier state.
- **`remove_overlaps` has `take_back=true`,** as `adjust_stems`; `cannot_be_taken_back` names outlines that could not be built again. `glyphs` may be left out for it.
- `remove_overlaps` and `adjust_stems` leave no entry in FontLab's Undo menu; `undo_note` says so. It had said that Undo takes back the letter in front, which is wrong in the Font window.
- `/glyphs/actions` takes the action `set_outline`; `/changes` has `undo_step`. Both tools need listener 0.350.

## Listener v0.349 (2026-12-26): a mark on the whole font, for research

- Research only, no tool changes: `/debug/trynotify` takes `which=package_recursive`, one recursive change mark on the whole font. It does not stop FontLab's Undo from deleting what our tools added (4525).

## Listener v0.348 (2026-12-26): the actions probe takes apart components

- Research only, no tool changes: `/debug/tryactions` also runs FontLab's `decompose` and `flatten_glyph`. On a temporary layer, where nothing of the glyph is written, it takes any glyph name, since only installed fonts hold nested, scaled and mirrored components.

## Listener v0.347 / server v0.197 (2026-12-26): stems that lean, and italics

- **`adjust_stems` works along the slant.** A letter with a leaning stem, and in an italic the round ones too, is worked out by FontLab on an upright copy; what each point moved there is added to the letter's own points along its slant. Letters with exactly upright stems go FontLab's way as before ([topics/font-actions.md](topics/font-actions.md) §4).
- **New: `take_back=true`** puts back every glyph of the last change, widths included; refused when one was edited since. `glyphs` may be left out for it.
- New in the replies: `along_the_slant`, `round_sides_missed`, `corrected`, `widths_to_check`; `italic_note` no longer advises against it.
- `/glyphs/actions` takes `outlines` with a preview, and the action `set_points`, which puts a glyph's own points elsewhere.
- Corrected, found live: widths that were not whole units (10.006) stopped `keep_sidebearings` at an accented letter (4494); a letter whose points had just moved counted as not leaning (4500); a letter mirrored just before came out of FontLab's action otherwise than previewed (4503), now put where the preview showed it.
- Tests: stub_listener 5143–5149, create_unicode section 111 (111A–111I4); 49 of 50 planted faults caught, the last one changes no result; the unchanged copies pass. Run live as a script 4492–4505.

## Server v0.196 (2026-12-26): stems that lean are left alone

- **`adjust_stems` leaves a letter alone when one of its straight stems would come out bent or not as thick as asked** (`left_alone`, with the reason). FontLab moves only one end of a stem that is a unit off upright, skips one that leans more, and bends leaning stems where a crossbar gets thicker; 0.195 carried that out, `verified`, or said that no stem was in the range (4478–4484, 4488).
- `italic_note`: the font leans, and the tool does not serve it. `unchanged_note` says that FontLab can overlook a serif stem with a curved side.
- No listener change, no new tool or parameter.
- Tests: create_unicode section 111 (111z–111z10); 21 mutations, all caught, the unchanged copy passes. Run live as a script 4485–4491.

## Listener v0.346 / server v0.195 (2026-12-26): overlaps and stems

- **Two new tools** (63 tools), `remove_overlaps` and `adjust_stems`, over the new route POST `/glyphs/actions`: FontLab's own actions, previewed on a temporary layer and carried out exactly as shown ([topics/font-actions.md](topics/font-actions.md)).
- `adjust_stems`: rules for upright and level stems, `per_master`, `keep_sidebearings`; letters with diagonals are named.
- The pictures of these two tools leave out curves that were only cut in two.
- Found live before the release: FontLab's reference counter changes on every layer, so the first comparison of the other masters stopped a correct change (4463); sidebearings of component glyphs cannot be set on a master that is not current (4464).
- Tests: stub_listener 5130–5142, create_unicode section 111; 49 mutations, all caught, the unchanged copies pass. Run live as a script 4460–4470.

## Listener v0.345 (2026-12-26): the actions probe on a temporary layer

- `/debug/tryactions&on=temp`: a copy of the glyph's layer, named `gb_temp_action`, is added to the glyph, the action runs on it, it is read and removed again. `pick=active` makes it the active layer (layer mode 0), `pick=visible` hides the others for the call (layer mode 1); `source=<master>` copies another master's layer. The clean-up runs after every failure and is read back (`restored`); a glyph that still holds such a layer is refused.
- Readings also compare anchors and guides, and leave out FontLab's reference counter.
- No tool and no product route changed. Tests: 5119–5124; 19 mutations, all caught, the unchanged copy passes. Run live 4451–4459: the preview works.

## Listener v0.344 (2026-12-26): the actions probe on copies in memory

- `/debug/tryactions` can run the action on a copy that belongs to no font, for a later preview: `on=clone` (`flGlyph.clone()`) or `on=layer` (`flLayer.clone()` in a new `flGlyph()`), both from FontLab's documentation. The copy is compared with its glyph first; the glyph, the glyph count and the font's change flags are compared afterwards.
- `also`: up to 10 glyphs in one call. `masters=current` and `masters=all`: a font with several masters, every master read before and after. The reply has one entry per glyph and master.
- No tool and no product route changed. Tests: 5100–5118; 31 mutations, all caught, the unchanged copy passes. Run live 4441–4450: FontLab ignores the copies. The probe's `like_the_glyph` and `changed` also compare FontLab's reference counter, which a copy changes: read the contours.

## Listener v0.343 (2026-12-26): a research probe for overlaps and stem weight

- `/debug/tryactions` (gated): one `flPackage.runActions` on one glyph named `ac` and a digit, with `remove_overlap`, `adjust_stems` or `change_weight`. It reads the glyph and up to three others before and after, holds no layer, shape or contour across the call, and refuses several fonts or masters, an automatic layer and a Power Brush shape. Run live 4429–4438.
- No tool and no product route changed. Tests: 5100–5112; 16 mutations, all caught, the unchanged copy passes.

## Server v0.194 (2026-12-26): letters with two accents

- **`build_accented_letters` plans letters with two accents** (`ấ ậ ớ ǖ`), with the letter that carries one of them planned along when the font lacks it. Places, sizes and what they were measured on: [topics/accented-letters.md](topics/accented-letters.md). `ḉ`, `ǭ` and the like stay refused.
- New in the reply: `adjusted_along`, the letters that took over a correction. "made of" lists every part of such a letter.
- `ơ` in a font without a horn is listed under `draw_with_the_person`; before, the tool asked for a horn glyph, which would not have helped.
- No listener change, no new tool or parameter.
- Tests: create_unicode section 110; 48 mutations, 47 caught, one without effect (it makes the same copy twice). Run live as a script 4415–4423. Research scripts: `stacks.py`, `stacks_rules.py`, `stacks_judge.py` in `scripts/accent-research/`.

## Server v0.193 (2026-12-26): a list of possibly forgotten kerning

- **New tool `find_forgotten_kerning`** (61 tools), reads only: pairs without a kerning entry although a look-alike pair of the same font has one, with those pairs, a suggested value and a picture of each pair in a short line with and without it; and accented letters that lack kerning their base letter has, with the base letter's kerning group. How it works and what it was measured on: [topics/spacing.md](topics/spacing.md) §11.
- No listener change.
- Tests: server_analysis f1–f15c; 24 mutations, all caught in the end. Run live as a script 4407–4411. The research scripts are in `scripts/kerning-research/` (`fk_*.py`).

## Listener v0.342 / server v0.192 (2026-12-26): letters built from accented or Cyrillic letters too

- **`shift_points` no longer stops at a letter built through another one** (`ѐ` from `е` from `e`, 4397). FontLab redraws such a letter late, and the call took that for another hand's edit. The outline of a component whose source is itself built from others is not compared any more; its source, offset, the glyph's own shapes and its width still are.
- **FontLab shows those letters up to date after every change of ink:** each such request of any tool ends with one more `fontlab.Update`. Before, they kept the old outline until the next write (4399).
- **The same shift made again after a stopped one was taken back** moves all accents, not only those of the stopped call (4401; server).
- The message about more than 30 glyphs says that glyphs with a moved accent or anchor count.
- Tests: listener 5052f–5052i, 5060–5060g, create_unicode 109k6, 109k7; 14 mutations, all caught. Run live 4400–4405.

## Listener v0.341 / server v0.191 (2026-12-26): accents follow their letter

- **`shift_points` takes accents and anchors along,** by default: a part in the upper half of a letter follows when the letter's top moves, one in the lower half when its bottom moves, by the same amount, accents on accents too. The preview shows the accented letters; `accents=false` leaves them. What stays is named with the reason. More than 30 glyphs, accented ones included, need the person's yes. How it works: [topics/transforms-and-undo.md](topics/transforms-and-undo.md) §12.
- **New route `POST /glyphs/components/move`:** named components of many glyphs by one offset, checked first, each glyph read back.
- **Found live and corrected before release:** a glyph built from an accented one stopped the call (4389).
- Tests: listener 5050–5059c, create_unicode 109a–109q; 31 mutations, all caught in the end. Run live as a script 4388–4395.

## Server v0.190 (2026-12-26): red only where the outline really goes, and a message put right

- **The pictures of `shift_points`, `edit_glyphs` and `preview_edit`:** of a straight line only the stretch that no line of the new outline covers is red, so a stem that gets longer shows its old end alone; before, its sides were red too (4371). A line may lie up to half a unit beside the other, which is what whole units do to a slanted stem. A changed curve stays red as a whole.
- **`preview_edit`** now says that the shape stays, and draws no red, also when a needless node on a straight line goes.
- **"Cannot reach the listener"** no longer says that the listener must be started manually each session, wrong since listener 0.244.
- Tests: create_unicode 108a–108h; 15 mutations: 14 caught in the end, one changes nothing. Run live as a script 4383–4386.

## Server v0.189 (2026-12-25): the same points moved in many letters, with a picture of all of them

- **New tool `shift_points`** (60 tools): moves chosen points of up to 200 glyphs by the same amount, named by a zone ("below −20") or by number. A picture of all glyphs first; only what was shown is carried out, once; the reply holds the arguments that take it back. How it works: [topics/transforms-and-undo.md](topics/transforms-and-undo.md) §11.
- **`edit_glyphs`** shows the same picture in its preview of `steps`.
- No listener change: `POST /glyph/preview` checks, `move_nodes`' route writes.
- Tests: create_unicode 107a–107z2; 36 mutations: 35 caught in the end; the one that draws a glyph of any width was stopped, since it never ended. Run live as a script 4351–4364.

## Listener v0.340 / server v0.188 (2026-12-25): safer clean-up of points

- **Fixed, a curve flattened:** `remove_nodes` on one of two nodes in one place took the line without length between them for a side and could turn the curve beside it into a line (62 and 56 units off, 4324, 4325). Now only that node goes, as with FontLab's Backspace, on cubic and quadratic contours; the reply says `was_doubled`. Nodes within 0.01 units count as one place.
- **`all_masters`:** a node that stands on its neighbour on some masters only is refused, and so is a removal that would leave a curve on one master and a line on another.
- **A quadratic pair with a curve without length between the nodes** is refused, with the way that works; before, the curve beside it moved by 25 units.
- **`find_drawing_problems`** gives a missing extreme's `fraction`, ready for `insert_nodes`, and says how to clear doubled nodes and tiny segments.
- Tests: listener 5040–5044, create_unicode 70e0, 106a, 106b; 29 mutations, all caught in the end. Reviewed by two independent agents and corrected after it. Run live as a script 4329–4350. How it works: [topics/geometry.md](topics/geometry.md).

## Listener v0.339 / server v0.187 (2026-12-25): a Unicode value is really removed

- **Fixed, a false success:** `set_glyph_unicode` with 0 left U+0000 in FontLab and reported a removal. It now removes every value, as FontLab's own field does, and counts as done only when the glyph's whole list is empty. Glyphs that still hold U+0000 are repaired the same way; `check_glyph_unicode` names them, says how to keep a real value beside it, and leaves `.null` and `uni0000` alone.
- **Fixed:** a value that the glyph already had in second place was then there twice; a glyph with several values was reported as if it had one; the scan for other holders looked at first values only; an error during a removal could pass as success; `create_glyph` took a U+0000 for no value; FontLab's OUTPUT panel said NOT DONE after a change that was not as asked.
- **Removing needs listener 0.339;** with an older one the server refuses instead of leaving U+0000.
- **`build_accented_letters`** names the value a glyph holds that has a missing letter's name.
- Tests: listener 5030–5036 (every list of up to four values against every kind of request), create_unicode 105a–105r, 104j3; 36 mutations, all caught in the end. Reviewed independently, and corrected after it. The tests' stand-ins now keep a list, as FontLab does. Run live as a script 4297–4313, through Claude Code 4315. How it works: [topics/names-unicode.md](topics/names-unicode.md).

## Listener v0.338 (2026-12-25): a research probe for Unicode values

- **`/debug/tryunicode`:** `stage=state` reads every glyph's values; `stage=call` makes ONE call on a test glyph (`zero`, `assign`, `kill`, `none`, `empty`, `add`, `has`) and reads everything before and after. Gates: `go=yes`, one font open, never saved, glyph names starting with `uc`, ten calls of a kind per listener run. No tool uses it.
- Tests: listener 5020–5025; 13 mutations, all caught. Reviewed twice before the run. Run live 4271–4296.

## Listener v0.337 / server v0.186 (2026-12-25): missing accented letters in one go

- **New tool `build_accented_letters`** (59 tools): the letters named, up to 100, as a picture first; then, after the person's yes, built from live components with their width and Unicode value. Every letter gets an action: ready, draft, drawn with the person, or one mark to draw first. How it works: [topics/accented-letters.md](topics/accented-letters.md).
- **Listener:** `POST /glyphs/build` makes a list of new glyphs in one request, all checked first, each read back; it stops before 40 s and says where to go on. No new FontLab call.
- **Found and fixed before the release:** a mark glyph whose value was cleared kept U+0000 (4261); an anchor moved after the picture went unnoticed (4269).
- Tests: listener 4300–4306 (stub numbers), create_unicode 104a–104v; 42 mutations, all caught in the end (four needed new tests). Run live as a script 4256–4270, through Claude Code 4318–4322.

## Listener v0.336 / server v0.185 (2026-12-25): a picture of an edit before it is made

- **New tool `preview_edit`** (58 tools): one of seven outline edits with its own arguments, drawn as it would turn out, the present outline in red where it differs. Nothing is written. How it works: [topics/geometry.md](topics/geometry.md), "Seeing an edit before it is made".
- **Listener:** `POST /glyph/preview` runs the edit's own route and stops before its first change; no new FontLab call.
- **`render_glyph_shape`** draws long curves smoothly too.
- Tests: listener 5000–5009, create_unicode 103a–103r, server g16b–g17f; 34 mutations, all caught. Run live as a script 4238–4249, through Claude Code 4316, 4317.

## Listener v0.335 / server v0.184 (2026-12-25): a kerning of 0 typed in FontLab stays

- **Corrected:** seven texts of `set_kerning`, `remove_kerning` and `keep_spacing`. Those that said FontLab keeps no entry of 0 now say that it drops one set by a script; one typed in its KERNING panel stays (4228).
- **`set_kerning`** with 0, refused for a pair of glyphs, names the way: the person types 0 over the pair's own value in the KERNING panel.
- **`edit_glyphs` with `keep_spacing`** lists pairs whose own 0 a change replaces (`zeros_that_change`), and no longer promises that the opposite change always brings the spacing back (4230).
- What is written and what is refused is unchanged.
- Tests: create_unicode 102a–102f; 7 mutations, all caught. Run live as a script 4231–4237.

## Listener v0.334 (2026-12-25): the refusal of a kerning of 0 names every pair

- **`keep_spacing`:** when pairs would need a kerning of 0 that FontLab cannot hold, the refusal names all of them (up to 100, then their number), not only the first, and suggests previewing an amount one unit larger or smaller instead of saying that another amount works. What is refused is unchanged.
- Tests: listener 4221e–4221h (stub numbers). Run live as a script 4220, 4221.

## Listener v0.333 / server v0.183 (2026-12-25): the spacing kept by kerning, kerning of 0

- **`edit_glyphs` takes `keep_spacing`** with `sidebearings`: `"kerned"` keeps the spacing of every pair that has kerning, `"all"` that of every pair; `split_groups` gives a part of a kerning group kerning of its own. Preview required; above 250 entries the person's yes. How it works: [topics/kerning.md](topics/kerning.md) §21.
- **Listener:** `keep_spacing`, `split_groups`, `confirmed` of `POST /glyphs/edit`; only calls proven before.
- **Fixed, `set_kerning` with 0:** FontLab keeps no entry of 0. The tool reported a failure, and over a class value it could lose an exception. Now 0 removes the entry (`entry_dropped`) and is refused, with nothing changed, where a class would kern the pair. Three descriptions said that 0 leaves an entry.
- **`set_glyph_sidebearings`** says that kerned pairs move too and points to `keep_spacing`.
- Tests: listener 4192–4222 (stub numbers), create_unicode 100–101; 86 mutations, all caught. Run live as a script 4192–4219.

## Listener v0.332 / server v0.182 (2026-12-25): linked sidebearings, automatic layers without a recipe

- **Fixed, a false success:** a sidebearing or width linked to another glyph (`=name`) was reported as set and verified, then FontLab put the linked value back. `set_glyph_sidebearings`, `set_glyph_width` and `edit_glyphs` now refuse it and name the link; the side that is not linked can be set.
- **Every such write is read once more after FontLab's sync;** a value put back is reported (`put_back`), also on an automatic glyph, which FontLab rebuilds.
- **Fixed, a glyph left half moved:** an automatic layer without a recipe is not rebuilt by FontLab, so it is now kept as it is, as an ordinary composite; `edit_glyphs` refuses such a glyph in the list. `edit_anchors` counts it as an ordinary composite too.
- **Fixed, a shifted accent:** a composite with a link of its own gets its component moved back BEFORE the glyph is synced, as in FontLab's window (`composites_linked`).
- **Every other outline edit** of a linked glyph says `linked_metrics`: FontLab may still move it.
- Tests: listener 4005–4012, create_unicode 99; 33 mutations, all caught. Run live as a script 4184–4191.

## Server v0.181 (2026-12-25): how to rename a glyph

- **No rename tool; the steps are in `create_glyph`'s description:** check that the name is free and read what uses the old one, ask the person for Glyph > Rename Glyph (compiled features first), read the same afterwards. `delete_glyph`, `copy_outline`, `list_glyphs` and `rename_kerning_group` point there, so that no agent copies a glyph and deletes the old one. Reason: [DECISIONS.md](DECISIONS.md).
- Tests: create_unicode 98. The steps run live once, 4174.

## Listener v0.331 (2026-12-25): a research probe for renaming

- **`/debug/tryrename`:** `stage=state` reads the test glyphs, kerning, groups, recipes and feature code; `stage=rename` makes ONE `flPackage.renameGlyph` call with its third setting on or off and reads the same before and after. Gates: `go=yes`, glyph names starting with `rn`, a font never saved, six calls per listener run. No tool uses it.
- Tests: listener 4000–4004; 12 mutations, all caught. Run live 4169–4173.

## Listener v0.330 / server v0.180 (2026-12-25): copy_outline

- **New tool `copy_outline`** (57 tools): an independent copy of a glyph's outline, or of chosen contours, in another glyph. A new or empty target also gets the width and the anchors; a target with an outline is refused unless `beside` and `target_contours` ask for the copy beside it. `move`, `kerning_groups` (off by default), `master`, `all_masters`. How it works: [topics/transforms-and-undo.md](topics/transforms-and-undo.md) §10.
- **Listener:** `POST /glyph/copy`; only calls proven before. Points keep their fractions: every node is placed again after FontLab has built the contour. `"preview": true` checks alone (for tests; no tool sends it).
- **`get_compact_outlines`:** `not_checked_note` names the glyphs FontLab's own numbers may lag for after an edit. **`create_kerning_group`** and `change_kerning_group_members` say that FontLab's Duplicate Glyph overlooks a new group until the Classes panel was opened.
- Tests: listener 3990–3999c, create_unicode 97; 64 mutations, all caught. Run live as a script 4151–4162 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.329 / server v0.179 (2026-12-25): edit_anchors

- **New tool `edit_anchors`** (56 tools): sets (moves or adds), renames and removes anchors of 1–200 glyphs. A position is a number or a word of the glyph's own ink (left, center, right; bottom, middle, top) with an offset. `preview`; above 30 glyphs the person's yes; `master`; `all_masters` for words, renames and removals. The reply gives old and new places, enough to take everything back but a removed formula. How it works: [topics/transforms-and-undo.md](topics/transforms-and-undo.md) §9.
- **Listener:** `POST /glyph/anchors/edit`; only calls proven before. A new anchor takes the style of one the layer holds, else the constructor's own.
- `transform_glyph` and `add_component` name `edit_anchors` where they said that the person sets anchors in FontLab.
- Tests: listener 3980–3989c, create_unicode 96; 35 mutations, all caught. Run live as a script 4116–4125 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.328 / server v0.178 (2026-12-25): edit_glyphs, and accents that stay in place

- **Fixed: `set_glyph_sidebearings` pushed accents off center.** A new left sidebearing moved the glyph inside every composite, while the accents beside it stayed (4073). Now the component gets the opposite shift, as FontLab's own window does (4077): the composite keeps its look, spacing and width. An automatic layer is left to FontLab. The reply names `composites_kept`, `composites_automatic`, `composites_unread`. A glyph used beside a Power Brush shape is refused.
- **New tool `edit_glyphs`** (55 tools): one transform, sidebearing or width change to 1–200 glyphs. It previews unless `preview=false`; a scale, slant, rotation or mirror, and any change to more than 30 glyphs, needs the person's yes (`confirmed_by_person`). Every glyph is checked before the first change. How it treats accented glyphs: [topics/transforms-and-undo.md](topics/transforms-and-undo.md) §8.
- **Listener:** `POST /glyphs/edit`, one request for the whole list; refused when estimated above 40 s. `transform_glyph` can map a component's offset (for this route only). After a transform the glyphs built from the edited ones are brought up to date and checked; the name index (below) makes this necessary (4107–4115).
- **Speed:** a name index for the length of a request; `A` in Arial with its 54 composites took 7.9 s without it and 1.0 s with it.
- Tests: listener 3970–3979e, create_unicode 94–95; 42 mutations, all caught. Research 4072–4079; run live as a script 4080–4115 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.327 / server v0.177 (2026-12-25): a guide's formula read as text

- **`get_anchors_and_guides` gives a guide's formula beside its position.** Before, one such guide made all guides of its glyph unreadable. FontLab's `flExpression` is read by `expression({})`, in the one reader the tools share.
- **`transform_glyph` names the formula** (`set_by_formula`) and checks that it is still the same one afterwards. When FontLab gives no text it still works, as in 0.325. Server: the reply lists the guides also when every one of them follows a formula; 0.176 left them out.
- **`add_component` takes a glyph whose guide has a formula**: it is put back with its formula, and compared. Without a text the refusal stays where it was.
- Tests: listener 3707g–k, 3838, 3953e–h, create_unicode 93n; 11 mutations, all caught. Run live 4063–4068 through Claude Code (server 0.176), 4069–4070 as a script and 4071 through Claude Code (server 0.177).

## Listener v0.326 (2026-12-25; server unchanged at v0.176): a probe for a guide's formula

- **Research only; no tool changed.** New `/debug/tryguideformula?name=tg_…&how=aliases|noarg&index=I[&master=M]&go=yes`: calls `expression({})` or `expression()` once on the `flExpression` of one guide and returns the text. Every layer is read before and after. Only a glyph named `tg_…` in the one open font, never saved; 10 per listener run.
- Tests: listener 3966–3969b; 12 mutations, all caught. Run live 4062 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.325 / server v0.176 (2026-12-25): transform_glyph

- **New tool `transform_glyph`** (54 tools): moves, scales, slants, rotates or mirrors a whole glyph or named contours; several steps in one call, rounded once. `master`, `all_masters`, `about` (a point of one's own) and `repeat`. What it does to width, anchors and guides: [DECISIONS.md](DECISIONS.md), 2026-12-25.
- **Listener:** `POST /glyph/transform`. The outline goes through `node.x` / `node.y`, as in `move_nodes`, and `contour.reverse()` after a mirror. `all_masters` needs matching masters only when contours are named.
- **The same request on the outline it left is refused** unless `repeat` is true, so a call repeated after a lost answer never transforms twice.
- **In the reply:** `undo_contours` for `replace_contours`, the old and new places of anchors and guides, `tilted` (smooth nodes that rounding put more than 2 degrees off their line), `largest_rounding`.
- Tests: listener 3950–3965c, create_unicode 93; 32 mutations, all caught; FontLab's own results of 4023–4033 are among the expected values. Run live as a script 4040–4056, through Claude Code 4057–4061.

## Listener v0.324 (2026-12-25; server unchanged at v0.175): a probe for moving anchors

- **Research only; no tool changed.** New `/debug/tryanchor?name=tg_…&how=point|translate|swap|guide&index=I&x=X&y=Y[&master=M]&go=yes`, for the transform tool ([ROADMAP.md](ROADMAP.md) P2.12 (b)): one way per request to move an anchor a layer already holds (`point` assigned, `translate`, or removed and added anew), or to scale a glyph guide by X and Y percent (`guide.applyTransform`). Every layer's outline, width, anchors and guides are compared before, after, and after the sync and the mark. Only a glyph named `tg_…` in the one open font, never saved; 30 per listener run.
- Tests: listener 3940–3944; 10 mutations, all caught. Run live 4034–4039 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.323 / server v0.175 (2026-12-24): the edit tools take TrueType curves

- **`reverse_contours`, `set_start_point`, `insert_nodes`, `remove_nodes`, `convert_segments`, `set_smooth` and `replace_contours` accept quadratic (TrueType) contours**, on every master too. What each does there: [topics/geometry.md](topics/geometry.md).
- **`replace_contours`: a point may have `off`**, the list of the quadratic control points of the segment that ends there (the user's choice); `undo_contours` uses it. `draw_path` and `add_contours` do not take it.
- **New in the replies:** `also_became_nodes`, `smooth_changed`, `curve_type`.
- **`set_glyph_sidebearings` works from the nodes on quadratic outlines too**, so it no longer goes wrong right after an edit, and a named master that is not current is accepted; sidebearings there are whole units, as on cubic outlines.
- **Fixed on cubic contours too:** `remove_nodes` reported a failure when FontLab changed the smooth mark of a node beside a removed corner.
- Four descriptions lost a sentence or a bracket to stay under 4,096 characters.
- Tests: listener 3930–3939b, create_unicode 72aa–72ao; 29 mutations, all caught. Run live as a script 3973–4000, through Claude Code 4001–4022.

## Listener v0.322 (2026-12-24; server unchanged at v0.174): a probe for edits on quadratic contours

- **Research only; no tool changed.** `/debug/tryedit` takes contours with quadratic points in every stage but `removekeep`, and reports what an insert, a removal or a conversion made of them (`quadratic`: the nodes that differ, the drift of the curve) instead of judging it. New: `kind=quad`, a fixed quadratic contour; `stage=segline` and `stage=settype`; `fonts=several`, which runs beside other open fonts only when the font in front was never saved and is matched to its package by id.
- **New `/debug/tryquad`:** which documented call makes a point off a quadratic curve, on loose objects.
- Tests: listener 3916–3926. Run live 3923–3972 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Server v0.174 (2026-12-24; listener unchanged at v0.321): render_glyph_shape lines up two glyphs

- **New parameter `align`** of `render_glyph_shape`, "left" or "center", with `with_glyph` only: the red outline is moved sideways until the left edges or the centers of the two shapes meet. The reply gives `aligned`, `moved_x` and `moved_note`; the second glyph's own x = 0 and advance width move along. Left out, both start at x = 0 as before, and the pictures are byte for byte what they were.
- **Legend:** where a red line runs along the edge of the grey shape with no dark line beside it, the two outlines coincide.
- Tests: server_analysis g14–g16; 12 mutations, all caught. Run live as a script 3914–3919, through Claude Code 3920–3922.

## Listener v0.321 / server v0.173 (2026-12-24): get_font_info

- **New tool `get_font_info`** (53 tools), read only: line spacing (main, safe zones, typo, win, hhea) for FontLab's current master, designer, manufacturer, vendor, addresses, description, copyright, trademark, license, embedding setting and version. Empty texts are listed under `empty`, unreadable fields under `not_read`. Texts over 300 characters are cut; `full` and `start` give one text in parts of 20,000. `get_current_font` is unchanged.
- **hhea** that differs from the main line spacing carries `hhea_note`: FontLab uses it only while "Custom hhea linespacing" is on, which cannot be read (3890).
- **Version:** FontLab's minor number counts thousandths, so the reply also gives `number` ("2.010").
- **Listener:** `GET /font/info`, from the font package and `flPackage.info`, never the older `font.info`; refused when the package cannot be matched to the font. OUTPUT: "font credits".
- Tests: listener 3910–3915e, create_unicode 92; 12 mutations, all caught. Run live as a script 3892–3900, through Claude Code 3901–3913.

## Listener v0.320 / server v0.172 (2026-12-24): find_characters, render_glyph_shape, and a probe for Font Info's line spacing and texts

- **New tool `find_characters`** (server alone; needs listener 0.304), read only: which glyphs hold the characters named, and which characters the font lacks, with the glyphs it already has for the parts of a missing accented letter. No table of languages: the agent names the characters. A character is called missing only when every glyph's Unicode values were read, else `not_known`. A glyph without an outline is named in `found_not_drawn`.
- **New tool `render_glyph_shape`** (server alone), read only: one glyph large, with nodes, handles, node numbers, sidebearings and heights; `with_master` or `with_glyph` lays another outline over it in red. Each of the two reads is a tool read with its own master. 52 tools, 37 with `master`.
- **The pictures of `render_glyph_line` are byte for byte what they were;** the filling and the PNG writing are now shared (`_png_cover`, `_png_bytes`).
- **Listener, research only:** `/debug/tryfontinfo`. `stage=names` lists the names FontLab gives for line spacing, versions, designer and legal texts, and reads no value; `field=F[,G,…]&go=yes` reads those values in the font package, `flPackage.info` and the older `font.info` side by side. Only a listed name is read, first alone; 80 requests per listener run. Run live 3882–3891.
- Tests: server_analysis g1–g13, create_unicode 91 and 22r2, listener 3900–3909c; 16 mutations, all caught (one only after its test shape was changed). Run live as a script 3871–3880, the names 3881, through Claude Code 3903–3913.

## Server v0.171 (2026-12-24; listener unchanged at v0.319): one sentence of find_drawing_problems

- **Description only:** `stray_points` no longer says that a stray point in a finished TrueType font "can be a mark for hinting". It says that finding none does not mean that the font file has none, because FontLab dropped contours of one point when it opened such fonts (3654, 3863–3868). No rule and no reply changed.
- Tests: create_unicode 90u checks the sentence; otherwise only version lines changed. Run through Claude Code 3869.

## Listener v0.319 / server v0.170 (2026-12-24): find_drawing_problems

- **New tool `find_drawing_problems`** (50 tools), read only, for the whole font or up to 500 named glyphs, with `master`: doubled nodes, steps back, repeated, hidden and turned contours, stray points; extremes without a node, tiny segments and lines just off straight where they are the exception in their font, else one line per kind under `habits_of_this_font`. Slight kinks are counted; open contours and contours that cross themselves are named as facts. The rules: [topics/drawing-problems.md](topics/drawing-problems.md).
- **Listener:** `GET /glyph/drawing?start=I`, in portions as `/glyph/table`; `name=` repeated for named glyphs, `every=1` for the other masters. Per glyph its elements and the nodes of its own contours, by calls already in use. OUTPUT: "drawing check".
- **Server:** the judging. A call reads for at most 30 s, then compares with other masters while less than 50 s have passed.
- Tests: listener 3904–3908, create_unicode 90; 150 mutations, the 7 not caught change no result. Three reviews by other agents: 43 confirmed reports, many of them the same flaw twice, all repaired. Run live as a script 3844–3853.

## Listener v0.318 / server v0.169 (2026-12-24): compare_masters names the odd masters, and is faster

- **Reply:** in a group all masters go with each other. Masters that go with most of more than one group stand apart as `in_between`; `pairs` is gone. When none of the named glyphs is in the font, the reply says so.
- **Listener:** each master's boxes, scaled nodes and areas are worked out once (`_match_shape`); FontLab is asked about a pair only when its answer does not follow from an earlier master both match (`_match_built`). The answers are the same, also in `masters_match`. `GET /glyph/masters` takes `name=`, repeated: those glyphs alone, with their number as `named`.
- **Server:** named glyphs are read alone, then the components of those with a finding, for `look_at_component`. A list of names over 60,000 characters reads the whole font. Needs listener 0.318.
- Tests: listener 3900–3903c, create_unicode 89k–89m7; 55 mutations: 47 caught at once, five more after cases were added, one by real outlines read outside FontLab; two change nothing. Run live as a script 3836–3839.

## Listener v0.317 / server v0.168 (2026-12-24): compare_masters

- **New tool `compare_masters`** (49 tools), read only: which glyphs of the font, or of up to 500 named ones, do not go together on their masters, and why. Totals first, then the findings in three groups: `will_not_interpolate`, `will_distort`, `probably_wrong`; 100 a page. The masters that go together are grouped, so the odd one stands out; `look_at_component` names a component that has a finding of its own.
- **Listener:** `GET /glyph/masters?start=I`, in portions as `/glyph/table`; the comparison is that of `masters_match` (0.294), every pair of the masters a glyph is drawn on. A master without a layer, an empty layer and one that cannot be read are told apart. OUTPUT: "masters compared".
- **Facts, not faults:** glyphs drawn on one master only, masters without a layer in a glyph, a line against a curve.
- Tests: listener 3897–3899b, create_unicode 89; 42 mutations, 36 caught at once, five more after cases were added; the last changes nothing in the reply. Run live as a script 3823–3827.

## Listener v0.316 (2026-12-24; server unchanged at v0.167): a research probe that compares the masters of a whole font

- **No tool changed.** `/debug/trymatchfont?start=I&count=N&scope=current|all&go=yes` runs the comparison of `masters_match` (0.294, unchanged) for up to 200 glyphs or 2 s a request: the current master against every other one, or every pair. Per glyph: the pairs that are not a plain match, the time, and whether its layers stayed as they were. Read only, one font open, 2,000 requests per listener run.
- Tests: listener 3890–3896; 15 mutations, all caught. Run live 3816–3822.

## Server v0.167 (2026-12-24; listener unchanged at v0.315): get_compact_outlines

- **New tool `get_compact_outlines`** (48 tools), read only: the outlines of up to 500 named glyphs, one short row each, read and checked by the code of `get_glyph_outline`, which is unchanged. For Arial's a to z 7,523 characters in one call instead of 93,782 in 26. `nodes=false` leaves the nodes out, `start` asks for the next page, `master` as in the other reads.
- What a row cannot say stands beside it: components and transforms, glyphs not confirmed by FontLab, accents outside the sidebearings, empty, missing and unreadable glyphs. The format: [topics/reading.md](topics/reading.md), "Outlines of several glyphs in short".
- Computed in the server from `/glyph/outline`; no new route.
- Tests: create_unicode 88; 44 mutations, all caught after two tests were added; a third survivor was a needless fallback, removed. Run live as a script 3805–3812, through Claude Code 3813–3815.

## Listener v0.315 / server v0.166 (2026-12-24): a kerning group may lose its last member

The user's choice after the probe of 0.314 (KE 3780–3793; [DECISIONS.md](DECISIONS.md), 2026-12-15).

- **`create_kerning_group` and `change_kerning_group_members`** with `existing` `move` may take an old group's last member, and `change_kerning_group_members` may remove its own group's last one, with `master` and `all_masters` too. The group stays, empty, with its id and its kerning entries.
- **Listener:** the reply names such groups in `groups_emptied`, only where the re-read shows them empty; when the group itself was emptied, the font is marked changed through a removed glyph, and the catch-up check expects that glyph to carry no group on that side (no check when another group holds every removed glyph). OUTPUT adds "now empty: …"; a refused `all_masters` call writes "no member" for an empty group.
- **Server:** `groups_emptied` in the reply; the agent tells the person which groups are empty and asks whether to keep or remove them. Descriptions corrected.
- **Still refused:** a move out of a Kerning both group for a left or right one; since the empty case is lifted, a both group with one member gets this reason too.
- Tests: listener 3878–3879c (3272c, 3272d, 3278a changed, 3280a gone), create_unicode 68v–68v4 and 82k2; 19 of 19 mutations caught, after two runs in which one or two survived and tests were added. Run live as a script 3794–3801, through Claude Code 3802–3804.

## Listener v0.314 (2026-12-24; server unchanged at v0.165): `empty=yes` in `/debug/trykerngroupset` (research)

Built with the user's go-ahead ("Build the probe … the group tools stay unchanged"), from the review of the older choices.

- **`/debug/trykerngroupset?name=N&side=left|right|both&empty=yes[&glyph=G]&go=yes`**: the probe's ONE item assignment with an empty member list, on a kerning group confirmed by both sources that has members. Refused before any assignment: `members` as well, a name that is no kerning group, another side, a group that is empty already. The gate, the cap of 10 and every reading are those of 0.247.
- `create_kerning_group` and `change_kerning_group_members` still refuse to empty a group.
- Tests: listener 3874–3877d; 10 of 10 mutations caught. Run live 3780–3793 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Server v0.165 (2026-12-24; listener unchanged at v0.313): marked collisions on several masters

The user's choice, from the review of the older choices made in autonomous mode ([DECISIONS.md](DECISIONS.md), 2026-12-14).

- **The weak point:** a mark belongs to the font, so a clash accepted on one master was left out on every other one too, and `scan_kerning_collisions` gave only the pair's name.
- **`intended.pairs`** now holds `{"pair", "overlap"}` for each marked pair that collides on the master read, deepest first (names alone before); `pairs_note` when more than 50 were left out. This holds with one master too.
- **With several masters** and at least one pair left out, `intended.marks_cover` says that the marks cover every master, and the agent is told to tell the person, with the overlaps.
- The descriptions of the scan and of `mark_intended_collisions` say so. What is marked, and how, is unchanged.
- Tests: server s10–s10i; 10 of 10 mutations caught. Run live as a script 3775–3776, through Claude Code 3778–3779.

## Listener v0.313 / server v0.164 (2026-12-24): the weight class as Font Info shows it, and a word on the other masters

Goal 6, the `font.info` row ([DECISIONS.md](DECISIONS.md), 2026-12-24). The user's go-ahead after a review of the choices of 0.311.

- **The fault:** `get_current_font` kept the old weight class after an edit in Font Info, one for all masters (3768, 3770), while `metrics_source` said "font package".
- **Listener:** `/font/current` takes `weight_class` from `flPackage.weight_value`, for FontLab's current master, with `legacy_weight_class` where the older view differs and the same fallback as the metrics. New: `weight_class_source`, and `metrics_masters` when the font has several masters (`#instance` left out).
- **Server:** `get_current_font` says that the values are the current master's alone when there are others; with listener 0.311 or 0.312 it says that the weight class is the older view's. `get_design_measurements` is unchanged: a weight class that could not be read adds no note there.
- Tests: listener 3872–3873e, create_unicode 74n8–74n9c, 87p4 and 87p5; 21 of 21 mutations caught, after a first run in which two survived (`weight_class_source` was not shown by the listener test) and the test was corrected. Run live as a script 3772–3774, through Claude Code 3777.

## Listener v0.312 (2026-12-24; server unchanged at v0.163): `info_weight_class` in `/debug/tryfontmetrics` (research)

- **`field=info_weight_class`**: `openTypeOS2WeightClass` of `flPackage.info` beside `font.info`'s, read alone, never part of `field=all`; the same gate, cap and checks. Built with the user's go-ahead for the probe.
- Tests: listener 3869–3871b; its mutations ran with those of 0.313. Run live 3767–3770: this object keeps the old value too.

## Listener v0.311 / server v0.163 (2026-12-24): the vertical metrics as Font Info shows them

Goal 6, the `font.info` row ([DECISIONS.md](DECISIONS.md), 2026-12-24). Built in autonomous mode, after the research with 0.310.

- **The fault:** after an edit in Font Info `get_current_font` kept the old ascender, descender, cap height and x-height, and gave one set for every master (3751–3759); `get_design_measurements` showed the same values as Font Info's.
- **Listener:** `/font/current` takes units per em and these four from the font package. New: `metrics_source`, `metrics_master`, `legacy_<field>` where the older view differs, `metrics_from_older_view` and `metrics_errors` for a value the package did not give, `metrics_fallback_reason`. GET and POST `/kerning/pairs` take `units_per_em` from the package. `weight_class` is unchanged.
- **Server:** notes for a lag and for a fallback, and with an older listener that the metrics may be old; `get_design_measurements` adds `font_info_note` then. The description of `get_current_font` says whose metrics they are.
- Tests: listener 1172–1172f and 3863–3868, create_unicode 74n and 87p; 22 of 22 mutations caught, after a first run whose control failed (the copy lacked README.md) and one test added. Run live as a script 3762–3764, through Claude Code 3765–3766.

## Listener v0.310 (2026-12-24; server unchanged at v0.162): `/debug/tryfontmetrics` (research)

Goal 6, the `font.info` row ([FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §10): units per em and the metrics. Built after the user's "Yes. Build v0.310 as described."

- **`/debug/tryfontmetrics?field=F|all&go=yes`**, read only, any number of fonts open, 20 requests per listener run: `flPackage.upm`, `ascender_value`, `descender_value`, `capsHeight_value`, `xHeight_value` beside `font.info`'s values, with `equal` for each and the current, default and listed masters. `weight_value` stands beside `openTypeOS2WeightClass` for comparison only. One getattr per value, a callable is never called; `field=F` reads one value alone, for the first read of each.
- The package must be shown to be the font's (the only font open, or by id or path); with differing ids nothing is read.
- `get_current_font` and every tool are unchanged.
- Tests: listener 3854–3862 of the v0.310 block; 20 of 20 mutations caught. Run live 3749–3761 on a new font and Arial ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Server v0.162 (2026-12-24; listener unchanged at v0.309): no question about the picture

- `render_glyph_line`'s instruction no longer calls the tool a research build, nor asks the person whether the picture appeared in the chat. The sentence dated from 0.117; Antigravity passed it on to the user. `picture_note` is unchanged.
- Tests: server r9c now checks that the question is gone. Not run live at the build: the listener was not running. Run live later that day as a script (3746) and through Claude Code (3747).

## Server v0.161 (2026-12-24; listener unchanged at v0.309): the left side of e

- `get_design_measurements` missed the left side of `e` in seven of ten fonts (3742): the bar makes a corner of the counter's extreme, and only smooth ones counted. Where no smooth one is found, the corner of an upright curve and a straight line of at most 30° now counts, on a bowl only (not on a straight side, nor at the end of a stroke).
- The description says that a side missing from `round_strokes` was not found, which does not prove that there is none.
- Tests: create_unicode 87o; 10 mutations, all caught after three test shapes were added and one mutation was corrected. Off line, 71 glyphs of ten fonts before and after: nothing else changed, `e` and `é` gained their left side in seven, and in Comic Sans four letters more. Run live 3743 as a script, 3744 through Claude Code.

## Server v0.160 (2026-12-24; listener unchanged at v0.309): get_design_measurements

- **New tool `get_design_measurements`** (47 tools), read only. With nothing named it describes the font from 31 reference letters: slant, heights as drawn beside Font Info's, overshoot, typical stems and the ones that differ, round strokes, bars, sidebearings. `glyphs` (up to 60): the measurements of each glyph. `master` as in the other reads. What cannot be measured is null with a reason.
- Computed in the server from `/glyph/table`, `/font/current` and `/glyph/outline`; needs listener 0.304, no new route. The rules: [topics/reading.md](topics/reading.md), "Design measurements".
- Tests: create_unicode 87; 21 mutations: 19 caught at once, the other two after two test shapes were added or changed. Tried off line on ten font files, run live 3730–3741 as a script, 3742 through Claude Code.

## Server v0.159 (2026-12-24; listener unchanged at v0.309): classes made by markClass

- **A false statement corrected:** `get_opentype_features` called the classes of mark positioning "used but not defined in the code" when asked for a feature (66 classes for Arial's `mark`, 3725). They are defined, by `markClass` statements, which the reader passed over. It now reads them: their glyphs are counted, `class_name` answers for them (`mark_class`), the overview gives `mark_class_count`, and a glyph's `position_rules_not_listed` counts the rules that name it through one. A class that really is missing is still named, on every page.
- `classes_used` comes with the first page of a feature only.
- Tests: create_unicode 86j; 13 mutations caught, a copy without a fault passed. Run live 3728 as a script, 3729 through Claude Code.

## Listener v0.309 / server v0.158 (2026-12-24): get_opentype_features

- **New tool `get_opentype_features`** (46 tools), read only, for the whole font (no `master`): with nothing named an overview (features with their sizes, languagesystems, classes); `feature`: its code and the shared lookups it uses; `glyph`: every substitution that names it, also through classes and shared or called lookups, with the features and languages; `class_name`: its glyphs in order. Pages of 200, at most 500, and about 20,000 characters. Needs listener 0.309.
- **`GET /font/features?part=prefix`** and **`part=code&start=I`**: the feature code as FontLab writes it, at most 400,000 characters or about 1 s per request.
- Tests: listener 3859–3864, create_unicode 86; 17 mutations, 16 caught at once, the last after a test was added; two copies without a fault passed. Run live 3715–3722 as a script.

## Listener v0.308 (2026-12-24; server unchanged at v0.157): the probe reads the shared feature code

Built and run after the user's "Build and run it". No tool changed.

- **`/debug/features?stage=prefix&go=yes`**: ONE `font.features.get_prefix()`; its size, line counts, first 300 characters and the names of its lookup blocks (at most 100). **`stage=prefixlines&contains=a,b,c`**: only the lines naming those names. The text is never returned whole; the limit of 10 requests per listener run is unchanged.
- Tests: listener 3854–3858; 6 mutations: 5 caught at once, the sixth after case 3856e was added. Run live 3703–3714.

## Server v0.157 (2026-12-24; listener unchanged at v0.307): up to 275 names

- `get_anchors_and_guides` takes up to 275 glyph names in one call, 200 before (the user's choice). Without `limit`, all the named glyphs come on one page.
- Tests: create_unicode 85m; 3 mutations, all caught. Not run live.

## Listener v0.307 (2026-12-24; server unchanged at v0.156): the probe tries the conversion

Built and run after the user's "Try it". No tool changed.

- **`/debug/tryfontguides?stage=convert&index=I&go=yes`**: entry I of `flPackage.guidelines` through ONE `flGuideLine(<flObject>)`, read only when it is an `flGuideLine` and `isNull` is false. At most 80 calls per listener run, 30 before.
- Tests: listener 3848–3853; 8 mutations, all caught. Run live 3683–3684: every conversion failed.

## Listener v0.306 (2026-12-24; server unchanged at v0.156): a research probe for font guides

Built and run after the user's "Add probe and run". No tool changed.

- **`/debug/tryfontguides?stage=has|list&go=yes`**, read only, one font open, at most 30 calls per listener run: ONE `flPackage.hasGuides()` or ONE read of `flPackage.guidelines`, looked into only when it is a real list, at most 50 entries shown. `allGuidelines` and `guidelinesHost` are never touched.
- Tests: listener 3838–3847; 13 mutations, all caught. Run live 3676–3682.

## Listener v0.305 / server v0.156 (2026-12-24): `get_anchors_and_guides`

Built after the user's "Build stage 1", in autonomous mode.

- **New tool `get_anchors_and_guides`** (45 tools, 33 take `master`), read only. With nothing named: every anchor name with its number of glyphs, and the glyphs with guides. `glyphs`: the anchors and guides of up to 200 glyphs, a composite with its component names. `anchor`: every glyph that has that anchor, with its position, in pages.
- **Listener route `/glyph/anchors?start=I`**, in portions as `/glyph/table`; both share one reader now, on each side. The FontLab reads are those `add_component` has used since 0.283. A list that cannot be read is null with its reason, never empty.
- **Angles as FontLab's guide panel shows them,** degrees from the vertical: the API gives radians from the horizontal (3663). The first draft passed them on as they came; corrected before the release was finished.
- Not read: pins, and the guides of the whole font.
- `get_glyph_table`: one word of an error text changed.
- Tests: listener 3835–3837, create_unicode 85a–85l; 29 mutations, all caught. Run live as a script, 3663–3672, and through Claude Code, 3673–3675.

## Listener v0.304 / server v0.155 (2026-12-24): `get_glyph_table`, a table of the whole font

Built after the user's "Build the table", in autonomous mode, on the research GT2 3642–3651.

- **New tool `get_glyph_table`** (44 tools, 32 take `master`), read only: a short row per glyph (codepoints, width, state, own and component contours, direct component sources), always with totals of the whole font. Filters that combine: `glyphs`, `kind` (`empty`, `no_layer`, `composite`, `power_brush`, `no_unicode`, `several_unicodes`, `unreadable`), `uses` (a component's name). Pages of 200 rows, at most 500; `limit=0` gives the totals alone.
- **Listener route `/glyph/table?start=I`:** at most 1,000 rows or about 1 s per request, then `next_start`; refused while `#instance` is the current master, as every `/glyph/` read. The server asks on, makes the filters, totals and page, and refuses to combine portions when the font, its glyph count or the current master changed. After 30 s it stops and says that the totals cover only what was read.
- A value that could not be read is null with its reason under `unreadable`, never none, empty or 0. No FontLab call beyond those of 0.303.
- Tests: listener 3828–3834b, create_unicode 84a–84m; 19 mutations, all caught. Run live as a script, 3652–3658.

## Listener v0.303 (2026-12-24; server unchanged at v0.154): a research probe for a table of the whole font

- **`/debug/tryglyphtable`**, read only, gated by `go=yes`, one font open, 30 calls per listener run: rows of up to 20 named glyphs or 500 in a row, with the seconds they took. `stage=codepoints` reads only `glyph.unicode` (`which=primary`) or only `glyph.unicodes` (`which=list`); `stage=columns` reads width, node and contour counts and component sources from the modern layer, of the current master or `master=`. A call stops after 3 s and says where. An unreadable value is an error entry, never empty or none.
- No tool changed. `glyph.unicodes` is the only FontLab read new to the listener. Tests: listener 3815–3827; 12 mutations, all caught. Run live 3643–3651: safe for an armed Power Brush glyph, 500 glyphs in 0.01 s.

## Server v0.154 (2026-12-24; listener unchanged at v0.302): sidebearings of a master that is not current

- **The same glyph on the same master gave two answers, and neither tool said why** (ACC 3630–3632). On a master that is not current the values come from the layer's own ink box, which holds an accent that sticks out; FontLab's own sidebearings leave it out. `get_glyph_sidebearings` called both "FontLab's exact values".
- `get_glyph_sidebearings` now adds `margins_source` there, and its note says the values are computed from the ink box. `get_glyph_outline` adds `sidebearings_note` there on a glyph of two or more elements with a component. The numbers are unchanged; both descriptions say it.
- No new FontLab call. Tests: create_unicode 32as–32az; 9 mutations, all caught. Run live as a script, 3634–3636.

## Server v0.153 (2026-12-23; listener unchanged at v0.302): accents that FontLab leaves out of the sidebearings

- **A wrong outline could read `verified`.** FontLab's sidebearings leave out a component it takes for an accent, so they also fitted such a glyph with the accent's offset not applied: Arial's `aogonek`, `Aogonek`, `uni0163`, `uniFE84`, `uniFEF7` and `uniFEF8` were returned with the accent in the wrong place (found by 3621). The reading without the transforms must now fit FontLab's ink box sideways too, and is not trusted on a glyph with components when that box is missing.
- **Right outlines read `unverified`** where an accent sticks out past its base (Arial's `Iacute`, 3615). They are `verified` now when FontLab's ink box fits on all four sides, its box of each component fits, and the other elements give both sidebearings exactly. New reply fields: `sidebearings_leave_out` and `sidebearings_note`; `left`, `right` and `ink_width` stay FontLab's values, `ink_bbox` holds the whole glyph.
- `measure_pair_spacing` and `scan_kerning_collisions` check such a glyph's profile against FontLab's ink box, so its pairs are `verified` and get a suggestion.
- No new FontLab call. Tests: create_unicode 32aa–32ar; the stubs' ink box now has the sides of their own margins; 18 mutations, all caught (two only after 32ak2 and 32ak3 were added). Run live as a script, 3622–3626.

## Listener v0.302 / server v0.152 (2026-12-23): three faults found by review of 0.301

- **A kerning group write that could not be read back was reported as "Nothing was changed"** on every master (0.301 / 0.151). It is now "unknown", with a save reminder, and the reply names the masters whose change is not known. Stub-tested only (3807).
- A one-master font: `all_masters` expansion of more than 10 glyphs was refused at its pre-check (3814).
- The removal refusals said "nothing was changed" twice and named the glyph twice (3599, 3600).
- Tests: listener 3807, 3814; server 82p; 15 mutations, all caught. Live: one rename on 0.302 (3613).

## Listener v0.301 / server v0.151 (2026-12-23): `all_masters` on six more tools

- **`all_masters=true`** on `remove_component`, `expand_transformation`, `create_kerning_group`, `change_kerning_group_members`, `rename_kerning_group` and `remove_kerning_group`. Everything is checked on every master before the first change. Removal and expansion need the same elements on every master; a group edit needs the same group (a new name free on all). Details: [topics/masters-all-at-once.md](topics/masters-all-at-once.md) §5.
- No new FontLab call: the tools' own functions run once per master. `_expand_check` can allow a master with nothing to expand.
- Tests: listener 3801–3806, 3811–3813, 3718g; server 82–83; 14 mutations, all caught (two only after tests 3804e and 3813 were added). Run live as a script, ALL4 3598–3612.

## Listener v0.300 (2026-12-23; server unchanged at v0.150): `remove_contours` may empty a shape on several masters

- **On a font with several masters FontLab's sync leaves a shape that lost its last contour** (3588, 3589; on one master it removes it, 1715). The call then reported a failure, with `all_masters` it stopped at the first master, and nothing could be drawn there (3590). The tool now takes that shape away with `layer.removeShape`, after checking that it is plain and empty, and syncs again. It acts only when the shape is still there after the sync, so nothing changes on one master.
- Tests: listener 2963b, 2967b, 3003f and 3694c now succeed; 2963e–2963g new; 9 of 9 mutations caught. Run live as a script, 3595–3597.

## Listener v0.299 (2026-12-23): the empty shape, by probe (research)

- `/debug/tryedit?stage=removeshape` also takes glyphs named `mx` and a digit, and works on the current master of a font with several. Run live 3594.

## Listener v0.298 (2026-12-23; server unchanged at v0.150): `insert_nodes` in the last segment of an open contour

- That segment was refused ("FontLab gave no usable position"), on one master or several, with nothing changed (3583). `getT` of an open contour's last node gives the `t` of the node before it; the end of the segment is now read from `paramT1`, as for a closed contour's closing segment.
- The stub gave the last node a `t` of its own, which hid the fault; it follows FontLab now and fails without the fix. Tests: listener 3426b–3426d. Run live as a script, 3586 (a line) and 3587 (a curve).

## Server v0.150 (2026-12-23; listener unchanged at v0.297): the places in `reverse_contours`' `per_master`

- With `all_masters`, the reply of `reverse_contours` asked the agent to compare the places in `per_master`, but its rows were empty (3570). Each row now gives where every reversed contour starts, as `set_start_point`'s does.
- Tests: create_unicode 78f; undoing the fix makes it fail. Run live as a script, 3574.

## Listener v0.297 / server v0.149 (2026-12-23): one edit on every master

- **`all_masters=true`** on `insert_nodes`, `remove_nodes`, `convert_segments`, `set_smooth`, `reverse_contours`, `set_start_point` and `remove_contours` makes the edit on every master of the glyph in one call. The agent gives one master's numbers; the listener finds each other master's coordinates by contour and node number. Refused, with nothing changed, unless every master matches and every check of the tool passes on every master. `per_master` gives what was edited on each. A failure halfway stops the call and names the masters changed, with their old outlines (`before`). `remove_contours` asks once, for all masters. On a font with one master the flag changes nothing. Facts: [topics/masters-all-at-once.md](topics/masters-all-at-once.md).
- No new FontLab call: the tools' own functions run once per master. The route of `remove_contours` became a function of its own (`_remove_contours_route`).
- Tests: listener 3748–3758, server 78–81; 72 mutations, all caught but two that change no result. Run live as a script, ALL 3556–3565.

## Listener v0.294–v0.296 / server v0.148 (2026-12-23): a warning when an edit leaves the masters unlike each other

- **On a font with several masters, the tools that can change a glyph's structure compare the edited master with every other one, before and after the edit** (drawing, adding, removing, replacing, reversing contours, start points, inserting, removing, converting and smoothing nodes, components, the expansion; not widths, sidebearings or `move_nodes`). `masters_match` gives one word per master: `match`, `line_against_curve`, `probably_different`, `different`, `not_drawn`, `unknown`. `masters_note` comes only when this edit changed whether they match, says what differs, and asks the agent to make the same change on the other masters first and to tell the person only if they still differ in the end.
- **FontLab's own check decides (`flLayer.isCompatible`), and three cases it misses are added:** a contour that runs the other way (from its area), and, as likely ones, another start point and two contours that changed places (the user's choice). Their limits were set on nine variable fonts, see [topics/masters.md](topics/masters.md) §21.
- Nothing is refused or changed by it, and `verified` keeps its meaning.
- **0.295, two faults found in the run (3532, 3540):** FontLab can list its interpolation preview, `#instance`, among the masters; it was counted as one and new glyphs got a layer for it. The tools leave it out now. Components read as `unknown` in `masters_match`.
- **0.296 (3545):** while the person has `#instance` selected, FontLab gives it as the current master, and an edit would have gone into the preview. The glyph and kerning tools refuse then, and say to click a master (not `delete_glyph` and `set_glyph_unicode`).
- Tests: listener 3737–3747, server 75–77; 56 mutations, all caught but one that changes nothing. Run live as a script, MA 3532–3547; in Claude Code, MA2 3548–3555.

## Listener v0.293 (2026-12-23): does FontLab say whether two masters match? (research)

- **No tool changed for agents** (server 0.147). `/debug/trycompat?name=mx..&a=M1&b=M2&strong=0|1&go=yes` makes ONE `flLayer.isCompatible(flLayer, bool strong)` between the layers of two masters, found by name, and gives the answer, its time, and whether anything changed. Gated, 80 per listener run, one font open, never saved, glyphs named `mx` and a digit.
- It is meant for a warning when an edit leaves a glyph's masters unlike each other.
- Tests: listener 3732–3736; 21 of 21 mutations caught. Run live 3519–3529: it agrees with FontLab's edge colours, and misses a reversed contour and another start point ([topics/masters.md](topics/masters.md) §21).

## Listener v0.292 / server v0.147 (2026-12-23): the kerning group tools on a named master

- **`get_kerning_groups`, `create_kerning_group`, `change_kerning_group_members`, `rename_kerning_group`, `remove_kerning_group` and `remove_kerning` take `master`,** and `set_kerning` takes class sides on a named master that is not current (the user's request). FontLab stays on its own master. Thirty-one tools take a master now. The rules are those tried in 0.291.
- **The replies never claim the second source where it cannot speak:** on a master that is not current a group read says `one_source` true and `confirmed` null, a group edit says it was verified from that master's own groups, gives no id and marks `fontlab_caught_up` as `not_applicable`; `other_masters_unchanged` is passed on. If another master changed or could not be read again, a pair write or removal warns instead of saying that other masters were not changed.
- The kerning instructions name the named master throughout, not only in `get_kerning` and `set_kerning`.
- An older listener refuses the parameter, with nothing sent. `mark_intended_collisions` takes none: its marks belong to the font.
- Tests: listener 3720–3731 adapted, server 64a–64h; 24 of 24 further mutations caught. Run live 3508–3518 as a script, on two and three masters, all as predicted.

## Listener v0.291 (2026-12-23): kerning groups on a named master, on trial (research)

- **No tool changed for agents** (server 0.146). While `/debug/mmtrial` is on, `get_kerning_groups`, the four group tools, `remove_kerning` and class sides in `set_kerning` accept a named master at the listener, only in a font never saved whose glyphs, `.notdef` aside, are all named `mx` and a digit.
- **On a master that is not current,** FontLab's class list and the glyphs' group ids cannot speak for it (3325), so its groups come from its own `items()` alone: `one_source` true and `confirmed` null instead of `confirmed` true, no id, no catch-up check. The class list still guards against the names of OpenType classes.
- **Every other master's groups and table size are read before and after;** a change there, or an unreadable re-read, makes a group edit unverified, and an unreadable master refuses the edit. For pairs the reply says it in `other_masters_unchanged`. A changed value that keeps the size is not seen.
- The sample pair of a class value skips members that stand in two groups on that side. The removal question names both masters; OUTPUT names the master written.
- On the current master, named or not, the groups are read and checked as before.
- Tests: listener 3720–3731; 22 of 22 mutations caught. Run live 3497–3507, all as predicted.

## Listener v0.290 / server v0.146 (2026-12-23): `remove_component` and `expand_transformation` on a named master

- **Both take `master`** (the user's request). They work on that master's layer found by name; nothing is made active. The advance width checked, and for a removal written back, is that layer's.
- **Preview and expansion stay on one master:** a preview that names a master puts it into each entry of `apply_with`; an expansion that names another master, or none, is refused before anything is sent. A preview without a master carries none, as before.
- An older listener refuses the parameter, with nothing sent. The kerning group tools still work on the current master only.
- Tests: listener 3718a–f, 3719a–c, server 63r–63u; 11 of 11 mutations caught. Run live 3488–3496, all as predicted.

## Listener v0.289 (2026-12-23): boxes that catch up are no change to another master

- **Fixed:** `add_component` reported a component as not placed although it was, when FontLab's ink boxes of another master caught up during the call (3483). The check that the other masters are unchanged now leaves the boxes out; it compares nodes, sources, matrices, widths, and for `add_component` anchors and guides. The same check serves `remove_component` and `expand_transformation`.
- The check of what the written layer held before still compares boxes ([WATCH-POINTS.md](WATCH-POINTS.md)).
- Tests: listener 3717; 3 of 3 mutations caught. Run live 3487: no such catch-up occurred again, so the fix itself is stub-tested only.

## Listener v0.288 / server v0.145 (2026-12-23): `add_component` on a named master

- **`add_component` takes `master`** (the user's request), in both forms, into an empty glyph and beside what it holds. FontLab's build runs on that master's layer, found by name; its sources are read on that master too. No layer switch: where the temporary layer becomes the active one, the layer that was active before is made active again, not the named one. The width is read from and written to the named layer.
- `verified` also needs the active layer to be the one before the call, and every other master unchanged. Refused as before: a glyph without one layer for each master; also when the active layer is none of a master's.
- An older listener refuses the parameter, with nothing sent. `remove_component` and `expand_transformation` still work on the current master only.
- Tests: listener 3716a–r, server 63p, 63q; 15 of 15 mutations caught. Run live 3478–3486: FontLab's build fills a master's layer that is not active; one false alarm (3483), fixed in 0.289.

## Listener v0.287 / server v0.144 (2026-12-23): composites follow an edit on a master that is not current

- **Fixed (run live 3468–3476):** after an outline edit with `master` naming a master that is not FontLab's current one, glyphs using the edited glyph as a component kept its old outline (3441, 3445, 3446). The twelve outline edits (the two drawing tools, `move_nodes`, `add_contours`, `remove_contours`, `replace_contours`, `reverse_contours`, `set_start_point`, `insert_nodes`, `remove_nodes`, `convert_segments`, `set_smooth`) now make one `shape.applyTransform()` per plain shape before the usual `fontlab.Update` (3459–3467).
- That call rounds nodes and expands transforms, so it runs only when every plain shape has whole nodes and no transform; the outline is read again after it. The reply says `composites_refreshed`; when the step did not run or was not confirmed, `composites_note` says that composites may still show the old outline. On the current master nothing changes.
- FontLab's `referenceCount` is not a count of uses (1244), so the step also runs for a glyph no other glyph uses.
- Tests: listener 3715–3715u, server 59m2; 15 of 15 mutations caught.

## Listener v0.286 / server v0.143 (2026-12-23): an old component no longer reads as `verified`

- **Fixed (run live 3457):** `get_glyph_outline` called a composite `verified` and in step while it still drew an old outline of its source (3441, 3445, 3446), since both of FontLab's boxes were old. The listener now compares the component's nodes with the source glyph's own (`source_nodes`), and the server lets that decide `source_in_step`; the note names the first difference. It also answers for scaled or rotated components, and no longer takes a box that lags alone for a component left behind (1021a). Where the nodes cannot decide (the source holds a component or a composite shape, another layer is named, or a source with a transform whose nodes differ), the boxes are compared as before.
- **`/debug/tryfollow`** (gated, glyphs `mx` and a digit in a font never saved, 40 per listener run): after such an edit, ONE call per request, and whether the composite then follows: `source_update`, `composite_update`, `source_mark`, `composite_mark`, `layer_shift0`, `shape_apply`, `relayer`, `shift_there_back`; `read` calls nothing.
- Tests: listener 3711–3714, server 32zs–32zz; 17 of 17 mutations caught, one after a test was added. The probe run live 3459–3467.

## Listener v0.285 (2026-12-23): sidebearings of a glyph used in a composite

- **Fixed:** on a glyph another glyph uses as a component, `layer.applyTransform` leaves the nodes and puts the shift in the shape's own transform (3447, 3448, on one master too). `set_glyph_sidebearings` then reported a failure and node edits refused the glyph. Now one `shape.applyTransform()` per plain shape that carries exactly that shift writes it into the nodes, before the width is set; the reply of the listener counts them (`shapes_expanded`). With any other transform nothing is expanded and the failure says so. The server stays 0.142.
- Not covered: a transform already left by an older listener (`expand_transformation` takes it out), and layers that go through `setSB` (quadratic outlines, components).
- Tests: listener 3710a–j; 9 of 9 mutations caught. Run live 3449–3456: all as asked, the composites follow on one and three masters.

## Listener v0.284 (2026-12-23): `verified` covers anchors and guides on every route

- `add_component` beside content on one master also re-reads the glyph's own anchors and guides (check `anchors_guides_unchanged`); 0.283 checked them on the other routes only. Ones that cannot be read are not refused there, since the build does not touch that layer.
- Tests: listener 3709; 2 of 2 mutations caught. Run live 3434.

## Listener v0.283 / server v0.142 (2026-12-23): `add_component` keeps anchors and guides

- **Lifted:** a glyph with anchors or guides is no longer refused, empty or on several masters. Its own wait on the temporary layer during FontLab's build and go back unchanged and in order (3423, 3424, 3427, 3429, 3430); an empty glyph that holds some takes that route too (`placement` "temporary layer").
- **Fixed:** the anchors FontLab's build brings from the component glyph are removed and never copied (the user's choice). Until now they stayed, unmoved by the offset, in an empty glyph under `verified` (3409, 3412), and beside content on several masters the placement was reported as failed (3408).
- The reply's `source_anchors_left_out` counts those the build brought; it can be fewer than the sources hold (3426, 3431).
- Except beside content on one master (0.284), the checks now cover guides' positions and the other masters' anchors and guides. After a failure the temporary layer goes only when the anchors and guides read as before too. Refused: anchors or guides that cannot be read.
- Tests: listener 3689, 3690, 3705–3708, server 44r–44s; 8 of 8 mutations caught, two after tests were added. Run live 3423–3433.

## Listener v0.282 (2026-12-23): the anchors the build brings along removed (research)

- **`/debug/trymmcomp&clean=remove|clear`** (gated, with `stage=asideplace`, `pins` and `how`): right after the build, before the target's own anchors go back, the anchors the target did not have are removed, by one `removeAnchor` each or one `clearAnchors()`. The target's own are never touched, since the temporary layer shares them. The source's anchors and guides are read before and after. With `clean`, an empty target without anchors is accepted.
- Guides the build might bring along are reported, not removed. `add_component` is unchanged; the server stays 0.141.
- Tests: listener 3702–3704; 8 of 8 mutations caught. Run live 3413–3422: all ten as predicted.

## Listener v0.281 (2026-12-23): a guide without an expression (research)

- The probe's reader takes `None` as "no expression"; 0.280 called such a guide unreadable (3397). Tests: the fake guide gives `None`. Run live 3397–3412: `how=same` keeps anchors and guides over the build; two defects of `add_component` found when the source has anchors (3408, 3409, 3412), not fixed yet.

## Listener v0.280 (2026-12-23): anchors and guides kept over the component build (research)

- **`/debug/trymmcomp`, gated:** `stage=readpins` reads every anchor and guide of every layer. `&pins=anchors|guides|all&how=same|new` with `stage=aside` or `asideplace` puts back what the build deleted: `same` keeps the layer's own ones on the temporary layer, `new` makes new ones from the values read before, after a trial outside the glyph. With `pins`, an empty glyph can be the target.
- Only what is missing is put back; what the build added is reported and stays. No anchor or guide object of the working layer is held across the build. Anchors and guides are compared in full (guides by position too), on the other masters too, and once more after the sync.
- After a failure the temporary layer is dropped only when the anchors and guides read as before too.
- `add_component` is unchanged and still refuses such a layer. The server stays 0.141.
- Tests: listener 3695–3701; 13 of 13 mutations caught. Run live: see 0.281.

## Listener v0.279 / server v0.141 (2026-12-23): nine more tools take a named master

- **`master` parameter** on `get_glyph_sidebearings`, `reverse_contours`, `set_start_point`, `insert_nodes`, `remove_nodes`, `convert_segments`, `set_smooth`, `replace_contours` and `remove_contours`: they work on that master's layer while FontLab stays on its own. It needs listener 0.279; without a master named an older listener still serves them.
- **`remove_contours`' question names the master** on a font with several masters, and says when it is not the one FontLab shows.
- The descriptions carry a shorter note on `master` (`MASTER_PARAM_SHORT`); both notes say to name the same master again to take a change back. `/debug/mmtrial` has no tool on trial.
- Tests: listener 3691–3694, server 63a–63o; 7 of 7 mutations caught. Run live 3389–3396.

## Listener v0.278 (2026-12-23): the nine outline tools on a named master (research)

- **`/debug/mmtrial`** (gated, off by default) now also lets `get_glyph_sidebearings`, `reverse_contours`, `set_start_point`, `insert_nodes`, `remove_nodes`, `convert_segments`, `set_smooth`, `replace_contours` and `remove_contours` take a named master, only on a glyph named `mx` and a digit in a font never saved. The tools' own code runs, not a copy. For users nothing changes; the server stays 0.140.
- `remove_contours` reports the margins of the layer it wrote; on a named master it would have given those of the glyph's active layer.
- Tests: listener 3691–3694; 6 of 6 mutations caught. Run live 3376–3388: all nine work on a master that is not current, which stays as it is in FontLab.

## Listener v0.277 / server v0.140 (2026-12-23): components beside existing content on several masters, and anchors no longer lost

- **Lifted on several masters:** `add_component` beside what a glyph holds, single and list form, on FontLab's current master (3369, 3370, 3373). The glyph's shapes wait on the temporary layer while FontLab builds on the emptied layer (3358–3367); after a failure that layer is dropped only when the glyph reads as before, and the reply says when it may hold the only copy. Not beside a Power Brush or other composite shape there.
- **Fixed:** `add_component` into a glyph holding only anchors deleted them and said `verified` (3368; in every version since 0.169). Now a layer with anchors or guides is refused wherever the build runs on it: an empty glyph, and any glyph on several masters (the user's choice). Beside other content on one master anchors stay (3372).
- `/debug/mmtrial` has no tool on trial.
- Tests: listener 3672c, 3674, 3687–3690, server 44p–s; 15 of 15 mutations caught, one after a test was added.

## Listener v0.276 (2026-12-23): the shapes set aside, the build on the emptied master layer (research)

- **`/debug/trymmcomp`, two gated stages:** `stage=aside` puts the shapes of the current master's layer on a temporary layer too, empties the master layer and puts them back; `stage=asideplace` runs the component build on the emptied layer in between. `&fail=emptied|built|back1` fails there on purpose, to see the restore.
- The restore drops the temporary layer only when the master layer reads as before; otherwise it stays, since it may hold the only copy, and the reply says so. Refused: Power Brush and other composite shapes, an empty glyph, anchors or guides that cannot be read. Anchors, guides and hints are read before and after. 30 calls per listener run. For users nothing changes; the server stays 0.139.
- Tests: listener 3681–3686; 17 of 17 mutations caught, one after a test was added. Run live 3358–3367: the route works on one and two masters and the restore put the shapes back each time; the build deletes the layer's anchors (3366), in the product tool too (3368).

## Listener v0.275 (2026-12-23): a component beside existing content on several masters (research)

- **`/debug/trymmcomp`** (gated, research): `stage=tempbuild` records the temporary-layer build of 3339 state by state and puts the glyph back; `stage=detached` makes a shape outside every glyph and assigns `shapeData.componentGlyph` and `componentLayer`; `stage=direct` adds that shape with one `layer.addShape`. Glyphs named `mx` and a digit in a font never saved; 20 per listener run. For users nothing changes; the server stays 0.139.
- Tests: listener 3675–3680; 10 of 10 mutations caught. Run live 3350–3353: on two masters the build leaves the temporary layer empty; a new shape ignores `componentGlyph`. `stage=direct` was not run.

## Listener v0.274 / server v0.139 (2026-12-23): components and expansion on several masters

- **Lifted on several masters:** `add_component` into a glyph that is empty on the current master, `remove_component` and `expand_transformation` (3337–3344, 3346–3348). The other masters stay as they are; the descriptions say what differing masters mean for interpolation.
- **Still refused there:** `add_component` beside existing content (agent's choice, autonomous mode, not yet reviewed): FontLab's build left no component on the temporary layer (3339). `/debug/mmtrial` now covers only that route.
- Tests: listener 3674a–d; 7 of 7 mutations caught.

## Listener v0.273 (2026-12-23): components and expansion on several masters (research)

- `/debug/mmtrial` covers `add_component`, `remove_component` and `expand_transformation` for test glyphs; off by default, so for users nothing changes. The server stays 0.138.
- On several masters the three compare every other master's layer before and after; a difference makes the call unverified. `add_component` accepts one layer per master beside FontLab's own service layers; source glyphs are read by master and never aligned.
- Tests: listener 3669–3673; 13 of 13 mutations caught, one after a test was added. The gates run live 3336, the switch 3337–3344.

## Listener v0.272 / server v0.138 (2026-12-23): kerning groups by master, and two false zeros fixed

Built in autonomous mode, on decision B after the live run 3317–3327.

- **Fixed:** `get_kerning` gave a false 0, and `set_kerning` called a written class value not set, for a new group while FontLab's Classes panel was closed (3306–3315); `get_kerning` with `master` gave a false 0 where the masters' groups differ (3323). A glyph's groups now come from the groups of the table's own master, one `items()` per request; its group id decides only between two groups on one side, and stands in when the groups cannot be read, on the current master only. What cannot be decided is an error, not 0.
- **Lifted on several masters:** `get_kerning_groups`, `remove_kerning`, class sides in `set_kerning`, the four group tools and `mark_intended_collisions`, each on FontLab's current master; the marks belong to the font. A class side with a named master that is not current is refused.
- `remove_kerning` and the group tools have the master check of 0.225; the removal question names the master.
- The advice to switch fonts when `caught_up` is false is gone: it did not help (3310).
- Tests: listener 2785–2787b, 2842c–d, 3116, 3665–3668, server 50 and 68u; 14 of 14 mutations caught, two after tests were added. Run live 3328–3332.

## Listener v0.271 (2026-12-23): the kerning tools on several masters (research)

- `/debug/mmtrial` also covers `get_kerning_groups`, `remove_kerning`, class sides in `set_kerning`, the four group tools and `mark_intended_collisions`, only in a font never saved whose glyphs, `.notdef` aside, are all named `mx` and a digit. Off by default. The server stays 0.137.
- `/debug/mmkern` (read only): every master's kerning groups and the entries named, beside FontLab's class list and the glyphs' group ids.
- Tests: listener 3662–3664; 9 of 9 mutations caught. Run live 3316–3327.

## Listener v0.270 / server v0.137 (2026-12-23): ten outline tools on fonts with several masters

Built in autonomous mode, on decision B ([DECISIONS.md](DECISIONS.md), 2026-11-27) after the live run 3277–3302.

- **Lifted:** `draw_path` (also with `master`), `get_glyph_sidebearings`, `remove_contours`, `reverse_contours`, `set_start_point`, `insert_nodes`, `remove_nodes`, `convert_segments`, `set_smooth` and `replace_contours` run on FontLab's current master. Until now `draw_path` refused every glyph `create_glyph` had made there, so no curve could be drawn from scratch.
- `get_glyph_sidebearings` finds the master's layer by name and makes nothing active; when that layer is not the glyph's active one, the values come from its own ink box and advance width.
- The descriptions say so, and that masters which no longer match may stop interpolating.
- Tests: listener 3112–3117a and 3654–3661, server 59n; 5 of 5 mutations caught. Run live 3303–3305 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.269 (2026-12-23): `/debug/mmtrial` (research)

- A switch, off by default and for one listener run, that lets tools named in the code run on a font with several masters, only on a glyph named `mx` and a digit in a font never saved. The server stays 0.136.
- Tests: listener 3654–3661; 11 of 11 mutations caught, one after a test was added. Run live 3275–3302.

## Server v0.136 (2026-12-23): a sentence corrected

- With several fonts open, five kerning replies said the font was "matched to its kerning table by its file path", which is wrong for an unsaved font since listener 0.267; they now say "matched to its own kerning table". Found in 3272. The listener stays 0.268.

## Listener v0.268 / server v0.135 (2026-12-23): the style name follows the master

- The check of the master told to the agent takes the font's newest entry by its key, whatever the name was; a name match could find the entry of an earlier visit to the same master. Found by the missed prediction 3267.
- `font_renamed` only when the family changed; a style that changes with the master gets a note.
- Tests: listener 3653, server 74c2–74c3. Run live 3268–3269.

## Listener v0.267 / server v0.134 (2026-12-23): the names Font Info shows, and unsaved fonts told apart

Goal 6 ([DECISIONS.md](DECISIONS.md), 2026-12-23). Built in autonomous mode.

- Family and style in every reply, the change log and the two dialogs come from the font package when `fgFont.id` is its `fgId`, or it is the only font open; else from the legacy view as before. `get_current_font` adds `legacy_family_name` and `legacy_style_name` when they differ.
- `X-Glyphbridge-Font-Key` of an unsaved font is `id-` and a hash of FontLab's process id and the font's id (before: `none`); an older server takes it for none. `X-Glyphbridge-Font-Tab` carries the Full name when the label does not match it: `font_tab`, and in the dialogs. New: `font_renamed`.
- **Lifted:** the kerning tools and `mark_intended_collisions` work on an unsaved font with several fonts open (`matched_by` "font id"); `get_current_font` counts from the font package with several open too.
- `finish_changes` lists a font renamed meanwhile once, under its latest name.
- Tests: listener 3646–3653, server 27zi2 and 74; 24 of 24 mutations caught, two after a test was added. Run live 3261–3267 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.266 (2026-12-23): `/debug/tryfontid` (research)

Goal 6, the `font.info` row ([FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §10); started on the user's "Start on the names". Built in autonomous mode. The server stays 0.133.

- One read of the legacy `fgFont.id` beside the current package's `fgId`, with both views' family and style; any number of fonts open. If the two ids agree, the package can be matched to the font in front also with several unsaved fonts open.
- Tests: listener 3643–3645. Run live 3256–3260: the ids agreed on three unsaved fonts ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.265 (2026-12-23): `/debug/tryfindname` reads the outline, and runs with several fonts (research)

Goal 6, the `font.glyphs` and bridge rows ([FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §10); started on the user's "Research findName". Built in autonomous mode. The server stays 0.133.

- `reads=outline`: the result's `refCnt` first, then its ids, its package's `fgId` and its outline, read as the tools read one; the control reads the same through the bridge, and the two outlines are compared. `control=no` leaves out the scan and the bridge. `fonts=several` runs with two or more fonts open.
- `_read_modern_outline` split in two (`_modern_outline_of` reads a modern glyph already at hand); its replies are unchanged.
- Tests: listener 3633–3642; 8 of 8 mutations caught. Run live 3242–3255 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.264 / server v0.133 (2026-12-23): the seven newer edit tools accept several shapes and components

`reverse_contours`, `set_start_point`, `insert_nodes`, `remove_nodes`, `convert_segments`, `set_smooth` and `replace_contours`, as `move_nodes` does since 0.215. Built in autonomous mode.

- Contours are found through their own plain shape (`_edit_plan`); afterwards every other shape, every component's offset and every source glyph is compared (`_edit_after_check`). One call may edit contours of several plain shapes. A component's contour is refused, naming its source glyph.
- Still refused: a glyph of components only, a component scaled, rotated or mirrored, a shape with an element transform, Power Brush, several masters, quadratic points.
- `replace_contours`' direction warning says to leave the direction when old contours were put back (3221).
- Tests: listener 3621–3632, server 73; 10 of 10 mutations caught, three after a test was added for each; `edptwo` left the refusal lists of 3441, 3560 and 3609. Run live as a script 3230–3238, and from Claude Code 3239–3241 (`replace_contours`, `set_smooth`; [LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.263 (2026-12-23): `/debug/tryedit` reaches one shape of several with the newer calls (research)

For lifting "several shapes and components" in the newer edit tools; started on the user's "Start on it". Built in autonomous mode. The server stays 0.132.

- `&shape=I` (as for `movenode`, `addcontour` and `removecontour` since 0.213) also for the stages `reverse`, `setstart`, `insertnode`, `removebetween`, `removekeep`, `tocurve`, `toline`, `setsmooth` and `assign`; `contour=C` then counts within shape I. The other shapes, the components' offsets and their source glyphs are compared as before.
- Tests: listener 3613–3620; three older refusal tests now use `shape=20`; 6 of 6 mutations caught. Run live 3222–3229.

## Listener v0.262 / server v0.132 (2026-12-23): `replace_contours`

A new tool (43); design: [DECISIONS.md](DECISIONS.md), 2026-12-23. Built in autonomous mode.

- POST `/glyph/contours/replace`: each named contour (`index`, `node_count`, `start`, as for `remove_contours`) gets the outline `points` (as for `draw_path`) in its place, through `contour.assign`. Up to 20 a call; every new contour is built and checked before the first call.
- `undo_contours` in the reply is the `contours` argument that puts the old outlines back; `direction_changed` names contours that now run the other way round.
- Refused: a contour a request could not put back exactly (quadratic points, fewer than 3 on-curve nodes, a smooth mark more than 2 degrees out of line); the reason points to `remove_contours`, which asks the person. Also open for closed and closed for open (3206).
- Tests: listener 3582–3612, server 72; 18 of 18 mutations caught, two after a test was added for each. Run live as a script 3211–3219, a real letter included, and from Claude Code 3220–3221 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.261 (2026-12-23): `/debug/tryedit` replaces a contour (research)

P2.2, replacing an outline; started on the user's "start the research". Built in autonomous mode. Names only: 3203. The server stays 0.131.

- `stage=assign&contour=C&kind=square|cubic|open`: ONE `contour.assign(<a new contour, built detached>)`, never run before; expected to keep the contour's place in the order.
- `stage=swap&contour=C&kind=…`: ONE `shapeData.addContour`, then ONE `removeContour`, each proven alone (973, 976), in one request; the new contour comes last.
- Tests: listener 3564–3581; 6 of 6 mutations caught. Run live 3204–3209 ([LIVE-TESTS.md](LIVE-TESTS.md)): both work; an open outline assigned to a closed contour keeps an extra node.

## Listener v0.260 / server v0.131 (2026-12-23): `convert_segments` and `set_smooth`

Two new tools (42); design: [DECISIONS.md](DECISIONS.md), 2026-12-23. Built in autonomous mode.

- POST `/glyph/nodes/convert` and `/glyph/nodes/smooth`, through the function of `insert_nodes` and `remove_nodes`: the same entries, limits and checks, up to 100 a call.
- `convert_segments` names a segment by its start node. To a curve: FontLab's two handles on the line, the shape kept. To a line: `largest_gap`, `handles_before`, and in `no_longer_smooth` the ends FontLab made corners.
- `set_smooth` leaves the turning to FontLab and lists each handle that turned. A node that reads smooth without being in line with its neighbours is reported as not confirmed. A corner between two lines is refused, because FontLab ignores it (3184).
- Each `undo_note` gives the way back with the tools; both ways run live (3187, 3194).
- Tests: listener 3507–3563, server 71; 28 of 28 mutations caught, two after a test was added for each. Run live as a script 3185–3195, and from Claude Code on a real letter 3196–3202 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.259 (2026-12-23): `/debug/tryedit` turns lines into curves and back, and sets the smooth flag (research)

P2.2; started on the user's "Start the research". Built in autonomous mode. Names only: 3176. The server stays 0.130.

- Node N is the end of the segment. `stage=tocurve&contour=C&node=N`: ONE `node.convertToCurve(False)` on a line (so far run on detached contours only). `stage=toline&contour=C&node=N`: ONE `node.convertToLine()` on a cubic segment (never run). `stage=setsmooth&contour=C&node=N&value=yes|no`: ONE `node.smooth = value`.
- The reply names the handles made, or every node that moved; only the two nodes beside a smoothed node may move. The same gates, cap, sync and mark as the other stages.
- Tests: listener 3477–3506; 12 of 12 mutations caught. Run live 3177–3184 ([LIVE-TESTS.md](LIVE-TESTS.md)): all three calls work inside a glyph.

## Listener v0.258 / server v0.130 (2026-12-23): `remove_nodes` finds the closest curve, and no stray loops

Found on a real letter (3168) and by random shapes. Built in autonomous mode.

- The fit is replaced: Gauss-Newton steps on the two handle lengths from four starts, a step taken only when it helps. 0.257's method crept and stopped early where the curve was uneven (handles up to 42 units from the best, the outline within 0.65).
- A handle never gets longer than the old outline, and `largest_gap` is measured both ways. 0.257 could, on awkward shapes, leave a loop thousands of units away with a small gap reported; seen on random shapes only, never live.
- Server: both tools need listener 0.258; the undo notes say that Edit > Undo was greyed out (3174).
- Tests: listener 3474–3476, on live outlines and wild shapes; 11 of 11 mutations of the fit caught. Compared with 0.257 on about 500 letter-like shapes: the same quality. Run live 3169–3174 ([LIVE-TESTS.md](LIVE-TESTS.md)); server 0.130 not yet from an AI app.

## Listener v0.257 / server v0.129 (2026-12-23): `insert_nodes` and `remove_nodes`

Two new tools (40); design: [DECISIONS.md](DECISIONS.md), 2026-12-23. Built in autonomous mode.

- POST `/glyph/nodes/insert` and `/glyph/nodes/remove`: every entry checked, and every position read from FontLab, before the first call; read back node by node. Up to 100 nodes a call, applied from the highest node down.
- `insert_nodes`: one node per segment and call, at `fraction` of the way (0.5 when left out). The new handles are accepted up to 1.01 units from the exact split (0.7 seen) and reported as read.
- `remove_nodes`: a line between two lines and at a corner between a line and a curve, one best-fit curve elsewhere (the listener's own least-squares fit); `largest_gap` in the reply. No question in FontLab.
- Refused: what `reverse_contours` refuses; also neighbouring nodes in one call, a start point beside a curve, too few nodes left, and a place where no single curve with both handles forward fits.
- Tests: listener 3413–3473 and two grid rows, server 70a–70z; 25 of 25 mutations caught. Run live as a script, 3153–3162, and from Claude Code, 3163–3166 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.256 (2026-12-23): `/debug/tryedit` removes a node beside a curve (research)

For the user's choice that a curve stays ([DECISIONS.md](DECISIONS.md), 2026-12-23). Built in autonomous mode. The server stays 0.128.

- `stage=removekeep&contour=C&node=N&x1=&y1=&x2=&y2=`: the two handles that stay are moved (`node.x`, `node.y`), then ONE `removeNodesBetween` takes what lies between them, or N alone when one side is a line. Edited only when the gap reads back as those two handles.
- `stage=removeraw&contour=C&node=N&how=at|one`: ONE `contour.removeAt(N)` or `contour.removeOne(node)` on such a node, to see whether either acts like FontLab's Backspace.
- Tests: listener 3389–3412; 16 of 16 new mutations caught, and the 22 of 0.255 again. Run live 3143–3145 and 3148–3149 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.255 (2026-12-23): `/debug/tryedit` inserts and removes a node (research)

P2.2; the user chose the operation and asked for the probe's design. Built in autonomous mode. Names only: 3127. The server stays 0.128.

- `stage=tmap&contour=C&node=N` changes nothing: `paramT0`, `paramT1`, `getT` and `convertTtoEx` of every on-curve node, `findNearest` at the middle of the segment starting at N.
- `stage=insertnode&contour=C&node=N&t=T`: ONE `contour.insertNodeTo(T)`, T strictly inside that segment by `getT`; `outcome` compares the result with the exact split (`exact`, `rounded to whole units`, `other`).
- `stage=removenode&contour=C&node=N`: ONE `contour.removeAt(N)`, a corner between two straight segments. `stage=removebetween&contour=C&node=N`: ONE `contour.removeNodesBetween(prev, next)`; `outcome` says what the gap became. Both leave at least 3 on-curve nodes.
- The same gates, cap (8, `tmap` included), sync and mark as the other stages.
- Tests: listener 3337–3388; 22 of 22 mutations caught. What `t` counts and what a removal leaves are assumptions of the stub. Run live 3128–3140 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.254 / server v0.128 (2026-12-17): the two refusals say "nothing was …" once

Found live (3123, 3124). Run again as a script.

## Listener v0.253 / server v0.127 (2026-12-17): `reverse_contours` and `set_start_point`

Two new tools (38), the user's choice; design: [DECISIONS.md](DECISIONS.md). Built in autonomous mode.

- POST `/glyph/contours/reverse` and `/glyph/contours/start`: every entry checked before the first call; success is the exact predicted node order, read back.
- Refused: several shapes, components, element transforms, Power Brush, several masters, quadratic points; a new start on an open contour.
- Fixed: a tool refusing a glyph of several shapes would have failed with an error instead (since 0.215; no tool refused them until now).
- Tests: listener 3317–3336 and two grid rows, server 69a–69l. Run live as a script, 3121–3124 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.252 (2026-12-17): `/debug/tryedit` reverses a contour and sets its start point (research)

P2.2; the user chose these two operations. Names only: ED 961–963 and `/debug/classdir` on 8.9.5 (`reverse()`, `bool setStartPoint(int i)`). The server stays 0.126.

- `stage=reverse&contour=C`: ONE `contour.reverse()`. `stage=setstart&contour=C&node=N`: ONE `contour.setStartPoint(N)`, N above 0, an on-curve node of a closed contour. The same gates, cap, sync and mark as the other stages.
- The order FontLab gives is not known, so the reply reports it (`order`); any other difference is a mismatch. A call that changes nothing is not `edited`.
- Tests: listener 3307–3316. Run live 3116–3120 ([LIVE-TESTS.md](LIVE-TESTS.md)): all held, on straight, cubic and open contours (`setstart` on closed ones only).

## Listener v0.251 (2026-12-17): `get_current_font` counts glyphs from the font package

Goal 6, the count job of `font.glyphs`; built in autonomous mode (agent's choice). The server stays 0.126 and passes the new fields through.

- With exactly one font open, `glyph_count` is `flPackage.glyphsCount` and `glyph_count_source` says "font package"; `legacy_glyph_count` appears only when `len(font.glyphs)` differs.
- Otherwise `glyph_count` is the legacy count, `glyph_count_source` "older font view", with `glyph_count_fallback_reason`.
- Tests: listener 3299–3306, with a spy on the fake package and a static scan. Run live 3112–3115, a delete included ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.250 (2026-12-17): `/debug/tryfindname`, one `findName` (research)

Built after the user's "Yes. Build v0.250 as described." Goal 6, the `font.glyphs` row ([FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §10). Names only were 1907 and 1908. The server stays 0.126. Run live 2026-12-17 (3107–3111, [LIVE-TESTS.md](LIVE-TESTS.md)): an existing name gave a matching `flGlyph`, a missing one `None`.

- New gated research route `GET /debug/tryfindname?name=fn1…&go=yes` ([topics/server-and-endpoints.md](topics/server-and-endpoints.md) §3): ONE `flPackage.findName(name)` on the current package. The name starts with `fn` and a digit. Exactly one font open. 10 per listener run, counted before the call. Before and after: `len` of the legacy glyphs, and the package's `glyphsCount`, `isChanged` and `hasChanges`. The reply gives the result's type and `isNull`. `name` and `advanceWidth` are read only when the result is an `flGlyph` and `isNull` is false, and are set beside the legacy glyph's name, width and the existing wrapper's `advanceWidth`, the control, read after the call. The before and after readings are taken around `findName` alone, so what the later reads and the control do is outside them. No add, delete, update or save.
- Tests: listener 3286–3298, with a spy on the fake package, result and wrapper and a static scan of the route. No product route changed.
- A first build by Grok Build claimed tests that did not exist and ran the legacy control, with its bridge wrapper, before `findName`; both were corrected under the same version before any deploy.

## Server v0.126 (2026-12-16): the kerning suggestion rests on the smallest gaps

Built after the user's "Yes. Build v0.126 as described." The listener is unchanged (0.249). Built on top of the uncommitted 0.124 and 0.125. The user's choice of design (a) ([DECISIONS.md](DECISIONS.md), 2026-12-16; research: [topics/kerning-research.md](topics/kerning-research.md)).

- Server: `measure_pair_spacing`'s `suggested_kerning` is the references' mean kerning plus a quarter (`_MEASURE_SUGGEST_SHARE`) of their mean smallest gap without kerning minus the pair's, rounded to 6 places and then halves away from zero. `target` holds `smallest_gap_unkerned`, `kerning`, the source and each reference's own (it held `mean_limited_gap`). No suggestion, with the reason, when the pair or a reference has ink at no common height (until 0.125 such a pair got one). `depth` changes only `mean_limited_gap` and the profile, as `depth_source`, the description and the instruction now say; the instruction's accuracy sentences are the new rule's.
- Tests: five harnesses PASS at 6931 + 247 + 121 + 2286 + 328 lines. New hand-worked predictions for every measuring case that prints a suggestion; m17–m19 (a reference pair keeps its kerning, two references, no common height, the number recomputed from the reply's fields); new fixtures for beyond the em, a collision and reaching in; version lines. Mutations on throwaway copies, with an unchanged control: the share 0.5, the references' kerning left out, the kerning quartered too, the depth-limited basis, the no-common-height guard removed; all five caught.
- Live: as a script on Myriad Pro (3104), then through Claude Code on Myriad Pro and Fenix (3105–3106); every expected value held.

## Server v0.125 (2026-12-16): a kerning read asks above 750 pairs

Built after the user's "Yes. Build v0.125 as described." The listener is unchanged (0.249). The user's choice of 750 ([DECISIONS.md](DECISIONS.md), 2026-12-16).

- Server: a new `_KERN_READ_CONFIRM_ABOVE = 750` for `get_kerning`, its description and its refusal message (text mode: above 751 characters). `_KERN_CONFIRM_ABOVE` stays 250 for writes, removals, group reads and member changes. `measure_pair_spacing`, `render_glyph_line` and `scan_kerning_collisions` read through the same function and behave as before: the first passes the person's approval on from its own limit of 50 pairs, the picture reads at most 59 pairs, the scan passes the approval itself.
- Tests: five harnesses PASS at 6931 + 239 + 121 + 2286 + 328 lines. The read boundaries of part 19 moved to 750 / 751 (19cn–19dc, 19dm, 19cl2, the description's phrases); the 251 checks of writes and groups are unchanged. Two mutations on a throwaway copy were caught, with an unmutated control: the read limit back to 250 (19cn and 19co changed, and the run stopped at 19cz); the shared limit raised to 750 (27h–27h3 changed, and the run stopped in part 46 at a group read, so the removal checks were not reached). Not run live. Run live later the same day: 3101c–d ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Server v0.124 (2026-12-16): the kerning reply names one master's table

Built after the user's "Yes. Build v0.124 as described." The listener is unchanged (0.249). Found in the documents health check of the same day.

- Server: in `get_kerning`'s `agent_instruction`, "Other masters, feature-based (GPOS lookup) and contextual kerning are NOT covered by this tool." became "Only one master's table was read. Feature-based (GPOS lookup) and contextual kerning are NOT covered by this tool." The tool takes `master` since 0.105; its description had dropped the old claim then, the reply had not, and the test checked only the description.
- Tests: five harnesses PASS at 6931 + 239 + 121 + 2286 + 328 lines. New: 19c2 and 19c3 (the reply without and with a named master). Changed: line 19c and the lines that print the server version. One mutation (the old sentence back, on a throwaway copy) was caught by 19c2 and 19c3; the unmutated copy passed. Not run live. Run live later the same day: 3101a–b ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Installer v1.0.2 (2026-12-16): the Grok Build (terminal) row needs the terminal app's own mark

Built after the user's "Yes. Build installer v1.0.2 as described." The listener and the server are unchanged (0.249 / 0.123). Found in GB 2995: Grok Build's desktop app makes `~/.grok` itself, so the folder test offered to create `config.toml` for a terminal app that was not installed.

- `install.py`: the Grok Build (terminal) row has no "found" folder on Windows or macOS; it is shown only when `~/.grok/config.toml` exists or the `grok` command is on the PATH. The `~/.cursor/mcp.json` row is unchanged.
- Tests: five harnesses PASS at 6931 + 239 + 121 + 2284 + 328 lines. New: installer cases 4g–4j (the desktop app's folders only: absent; an existing `config.toml`: used; `grok` on the PATH: new; neither: absent); case 4b's `grok` line changed from `new` to `absent`. No mutation run (one row's data). Live: a dry run on this PC, 2999 ([LIVE-TESTS.md](LIVE-TESTS.md)). Cost: a terminal app installed but not on the PATH, with no config file yet, gets "not found" and the by-hand route.

## Listener v0.249 (2026-12-15): the catch-up check reads an added glyph

Built in autonomous mode after the user's "Yes, build it", from MT 2979: after an add, `fontlab_caught_up` read the group's first member, an old one, so it did not show that an added glyph carried the group.

- Listener: after a group create or member change, the mark and the catch-up check go through an added glyph first; glyphs kept in another group (`existing` "keep") come last, since FontLab applies the newer group to them and their id may rightly be the other group's. A removal alone still reads the first member. The server is unchanged (0.123).
- Tests: five harnesses PASS at 6931 + 239 + 121 + 2284 + 314 lines. New: listener 3285–3285d. The fake glyph ids now give a glyph in two groups the newer (higher id) group, as live (2952, MT 2986). No mutation run (one ordering change). Live: V249 2988–2990 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.248 / server v0.123 (2026-12-15): `create_kerning_group` and `change_kerning_group_members`

Built in autonomous mode after the user's choices of 2026-12-15 ([DECISIONS.md](DECISIONS.md)): "Refuse unless told" and "Two tools". Research: listener 0.247 (2938–2959, [topics/kerning.md](topics/kerning.md) §20).

- Listener: POST `/kerning/group/create` `{"group", "side", "glyphs", "existing"?}` and POST `/kerning/group/members` `{"group", "add"?, "remove"?, "existing"?}`. ONE item assignment `groups[name] = (members, side text)` per group written; a glyph that another kerning group holds on an overlapping side is refused unless `existing` is `move` (one more assignment per old group) or `keep`; a move that would empty a group or take a glyph out of a both group for a left or right one is refused, as is removing a group's last member. Verified by re-reading both sources (every group written, the others unchanged, the table's size, the group count); then the mark, the refresh and the catch-up check of `rename_kerning_group`. OUTPUT lines `kerning group create` and `kerning group members`. `_kge_open`'s font and table checks moved into `_kge_target`, unchanged.
- Server: two tools, `create_kerning_group` and `change_kerning_group_members` (36 tools); more than 250 glyphs in one call need `confirmed_large_write`; a refusal that needs `existing` tells the agent to ask the person. Need listener 0.248.
- Tests: five harnesses PASS at 6921 + 239 + 121 + 2284 + 314 lines. New: listener 3271–3284, server section 68. Mutation run on the listener's new code: 16 of 16 caught. The real MCP SDK lists 36 tools. Run live as a script, V248 2960–2969 ([LIVE-TESTS.md](LIVE-TESTS.md)); the `KernBothSide` form these routes send for a both group, by probe, KGB 2970–2975; not yet in an AI app's chat.

## Listener v0.247 (2026-12-15): `/debug/trykerngroupset`, creating a kerning group or replacing its members (research)

Built after the user's "Yes. Build v0.247 as described.", after a names-only reading of FontLab's Python docs (2937) found no documented call that creates a kerning group or sets its members ([topics/kerning.md](topics/kerning.md) §18). Listener only; the server stays 0.122. Run live 2940–2953 ([topics/kerning.md](topics/kerning.md) §20).

- New gated research route `/debug/trykerngroupset?name=N&members=a,b&side=left|right|both[&form=short|mode][&glyph=G]&go=yes` ([topics/server-and-endpoints.md](topics/server-and-endpoints.md) §3): ONE item assignment `flPackage.kerning(master).groups[N] = (members, side)` on the current master, the value shaped like the proven `items()` entry; `form=short` sends `KernLeft` / `KernRight` / `KernBothSide`, `form=mode` the `…GroupMode` names. N is a new name or a kerning group confirmed by both sources on the same side. Before and after: `items()`, `getAllGroups()`, `len()` of the table and of the group container, the members' and dropped members' legacy `kerningLeft` / `kerningRight`, every other kerning group whose members changed, and G's class entry. Exactly one font open; 10 requests per listener run, counted before the first kerning call; no mark, no panel refresh, no save.
- Refused before any kerning call: a bad name, side, form or member list (1 to 20 glyphs, none twice), a member or G not in the font, N a glyph's name (defect B) or a class that is not a kerning group; before the assignment: N not confirmed, or on another side.
- Tests: five harnesses PASS at 6794 + 239 + 121 + 2238 + 314 lines. New: listener 3256–3270 (each refusal, a create on each side and in both forms, a replace with a dropped member and its class entry, a member moved or kept in two groups, a lost member, an unknown side, a class list that does not name it, a growing table or group count, both caps, a spy over all cases, a static scan). Mutation run: 14 of 14 caught (the first run left the group-count check alive; case 3261g now covers it).

## Server v0.122 (2026-12-15): the picture sentence first in the reply

Built after the user's "Yes. Build v0.122 as described.", after 2935, where ChatGPT Desktop did not follow 0.121's sentence at the end of the instruction ([DECISIONS.md](DECISIONS.md), 2026-12-15, B). Server only; the listener stays 0.246.

- A reply of `render_glyph_line` or `scan_kerning_collisions` that carries a picture starts with `picture_note`, the sentence of 0.121 reworded (`_PICTURE_NOTE`): the picture follows the text; show it in the answer; if the app keeps it only inside the tool result (a folded card), say so and tell the person to open it; never say it is in the answer when it is not. A scan with no flag or with `picture=false` has no note. The scan's `picture.note` (the layout) is unchanged.
- `_PICTURE_SHOW` is gone from both tools' `agent_instruction`; the rest of each is unchanged. The tool descriptions are unchanged.
- Tests: server r9e, s8g, s8h, s8b extended (6740 + 239 + 121 + 2238 + 314 lines); the real MCP SDK lists 34 tools; through the listener as a script, `picture_note` first in a real reply. In ChatGPT Desktop (V122 2936, [LIVE-TESTS.md](LIVE-TESTS.md)): ChatGPT pointed to the pictures in the scan result unasked, but did not say the card is folded.

## Server v0.121 (2026-12-15): the picture's place told plainly

Built after the user's "Yes. Build v0.121 as described.", after ChatGPT Desktop runs (2932–2934): ChatGPT kept the scan's picture in a folded tool-result card, could not put it in its answer, and once said it was shown when it was not. Server only; the listener stays 0.246.

- `render_glyph_line` and `scan_kerning_collisions` share one sentence, `_PICTURE_SHOW`: show the picture in the answer itself; if the app keeps it only inside the tool result, say so and tell the person to open that result; never say it is in the answer when it is not. It replaces "Show the picture to the person" and "show it to the person".

## Server v0.120 / listener v0.246 (2026-12-15): likely collisions first, and clashes marked as intended

Built in autonomous mode for the user's choices of 2026-12-14 ([DECISIONS.md](DECISIONS.md): every shown flag drawn, B; two tiers with frequencies, B; languages from the font's characters, D; marks stored in the font, A; a tool of its own, B) and research R6, SR1 and SR2. Stub-tested, checked against the real MCP SDK (34 tools), and run as a script against the listener (V120 2916–2921, [LIVE-TESTS.md](LIVE-TESTS.md)); not yet loaded by an AI app.

- `scan_kerning_collisions`: each flag gives `likelihood_per_10000` (one frequency per language) and `common_in`, the languages where it is common (from 1 in 10,000; about 150 characters a flag, measured, against about 400 for a nested tier per language); flags common in any used language come first, then the rest, each by depth (`flags_common_total`); `languages` (en, fr, de, es, it) or, left out, the languages whose marker letters the font has, found by one text-mode kerning read; `covered_without_table` names Turkish, Polish and other languages the font covers without a table; pairs marked as intended are left out and counted (`intended`); the picture draws every flag of the reply.
- New tool `mark_intended_collisions(pairs, remove)`: the marks in the font's `packageLib` under `com.glyphbridge.intendedCollisions`, as a JSON text, through the listener's new GET and POST `/font/intended-collisions`; read back; the font marked changed through a glyph of a marked pair; several masters refused; counted for `finish_changes`.
- New data file `glyphbridge_letter_pairs.json` (letter pairs of 24 public-domain books, counts only) and `scripts/build_letter_pairs.py`, which recounts it from the books (Roman numerals skipped).
- Listener: the activity log words the marks (`_act_describe_intended`), found when FontLab's OUTPUT panel said "NOT DONE" for verified marks (2921); the two research sections moved outside an older test's scanned source.
- Tests: five harnesses PASS at 6740 + 236 + 121 + 2238 + 314 lines. New: listener 3251–3255b, server s9–s12; the scan's earlier checks reworded for the marks read and the 50-flag picture.

## Listener v0.245 (2026-12-14): `/debug/trylib`, where a mark can live in the font (research)

Built after the user's "Yes. Build v0.245 as described.", for the user's choice that a clash marked as intended is stored in the font ([DECISIONS.md](DECISIONS.md), 2026-12-14). Listener only; the server stays 0.119. Stub-tested and run live (SR2 2911–2915, [LIVE-TESTS.md](LIVE-TESTS.md)).

- New gated research route `/debug/trylib` (go=yes; exactly one font open): `stage=read&store=packageLib|lib` reads `flPackage.packageLib` (a real dict only: its keys) or the legacy `fgFont.lib` (`len()` and ONE `keys()`); `stage=mutate|assign|remove` add or remove one probe key, on a font whose family starts with SR2 only; 6 writes and 10 reads per listener run, counted before the call; `isChanged` before and after; `side_effect_detected` when another key appears or goes. No `update`, sync, mark or save.
- Tests: five harnesses PASS at 6699 + 203 + 121 + 2238 + 314 lines. New: listener 3243–3250 (every refusal, copy or live, one store or two, a lost key, both caps, a static scan of the probe's code).

## Server v0.119 (2026-12-14): `scan_kerning_collisions`, the kerning scan's collision list

Built in autonomous mode ([WORK-MODES.md](WORK-MODES.md)) for the design of 2026-12-12 ([DECISIONS.md](DECISIONS.md)): the collision list first, as a tool of its own (the user's choice of 2026-12-14). Research R5 2890–2896. Server only; the listener stays 0.244. Stub-tested, checked against the real MCP SDK (33 tools; no output schema), and run as a script against the listener (V119 2897–2901, [LIVE-TESTS.md](LIVE-TESTS.md)); not yet loaded by an AI app.

- New tool `scan_kerning_collisions` (33 tools): `glyphs` (names) or `text` (characters), A–Z and a–z when both are left out, at most 300 glyphs; every ordered pair, each glyph against itself included, at its current kerning. A pair is flagged when it leaves no horizontal gap at some height where both glyphs have ink, the measure of `measure_pair_spacing`'s `collides`. A bound from the sidebearings and bands of 1 % of the em leave the exact check to few pairs (R5: the same 198 flags in Gabriola). Each flag: rank, the kerning with its source and classes, `smallest_gap` and its height, `overlap`, `contact` (overlap, touch, or reach past without touching), `closest_distance`, `collision_limit`, status. At most 50 flags a reply, deepest overlap first, with `flags_total`; `first_flag` with `confirmed_more_flags=true` after the person's yes. `not_checked` names every glyph that could not be measured, with the reason. `picture` (default true): the first 10 flags side by side, 150 px a line, drawn with `render_glyph_line`'s rasteriser. `master` as in the other reading tools. Reads only: one kerning read for the names, one for every pair (the 250-pair confirmation given by the tool itself, as the design says), one outline read per glyph.
- Not built: remembering a clash the person marks as intended; the instruction tells the agent to say so.
- Tests: five harnesses PASS at 6669 + 203 + 121 + 2238 + 314 lines. New: server_analysis s1–s8 (every flag of a rectangle set by hand, the same smallest gap as `measure_pair_spacing`, a touch at 0, one unit short of and past a touch, no shared height, what cannot be checked, an unverified read, text mode and characters without a glyph, 64 flags paged, every refusal before a read, a change of font, two masters, the tool's content parts and the master header on every read). create_unicode 22r also accepts a tool that returns through `_scan_reply(_with_font_master(...))`.

## Server v0.118 (2026-12-14): a colliding suggestion is told

Built after the user's "Yes. Build v0.118 as described.", the user's choice (option 2 of three) after 2886c, where `measure_pair_spacing` suggested 0 for Gabriola's `T:R` while it collides ([topics/spacing.md](topics/spacing.md) §5). Server only; the listener stays 0.244. Stub-tested (m7f), and run as a script against the listener (2888); not yet loaded by an AI app.

- `measure_pair_spacing`'s `agent_instruction`: when `collides` is true, the agent says so with the suggestion; the outlines touch or overlap when `closest_distance_at_suggestion` (or `closest_distance`, when the suggestion is the current value) is 0, and otherwise only reach past each other (`collision_note`); it names `collision_limit` as the most negative kerning that still leaves a horizontal gap; an overlap can be the designer's intent, so it gives both values and leaves the choice to the person. The reply's fields and values are unchanged, and so is the tool's description.
- Tests: five harnesses PASS at 6669 + 154 + 121 + 2238 + 314 lines. New: server_analysis m7f (the three phrases); the other diffs are the version string only.

## Server v0.117 (2026-12-12): `render_glyph_line`, a picture of a line of glyphs (a research build)

Built after the user's "Yes. Build v0.117 as described.", for the design of 2026-12-12 (a picture with every flag of the kerning scan; [DECISIONS.md](DECISIONS.md)) and research R4 2880–2884. Server only; the listener stays 0.244. Stub-tested, and checked against the real MCP SDK (32 tools; no output schema; a text block and an `image/png` block); not yet run live.

- New tool `render_glyph_line` (32 tools): `text` (characters, `|` between lines) or `glyphs` (names, `"|"` between lines), at most 60 glyphs; `kerning`, 'what if' values drawn only; `height` 40–400 px a line, default 140; `master`. It reads each glyph's outline (the width read for a glyph whose outline read gives no advance width, such as `space`) and the kerning of each neighbouring pair, and draws a PNG with R4's rasteriser (standard library only: curves flattened, the nonzero rule, 4 × 4 samples a pixel). The reply is a text part (each pair's `kerning_used` and source, each glyph's read status, `not_drawn` with the reason, `drawn_from_unverified_reads`, `what_if_not_in_line`) and the picture. A glyph that cannot be drawn leaves the gap of its advance width (half an em when unknown); more than 60 glyphs is refused before any read, a picture wider than 2,000 pixels after the reads. One font and one master per call, as in `measure_pair_spacing`. Its `agent_instruction` asks the agent to say "drawn from FontLab's outlines" and, as a research build, to ask the person whether the picture appeared.
- Imports `Image` (`mcp.server.mcpserver`), `TextContent` (`mcp.types`), `struct` and `zlib`. The three harnesses that stub the SDK stub the two names.
- Tests: five harnesses PASS at 6669 + 153 + 121 + 2238 + 314 lines. New: server_analysis r1–r9 (pixels at positions worked out by hand, both picture widths, a 'what if' value, a composite on the older route and a name with no glyph left as gaps, an empty glyph drawn as white space, text mode, both limits, every refusal before a read, a change of font, the tool's two content parts and the master header on every read). create_unicode 22r also accepts a tool that returns through `_picture_reply(_with_font_master(...))`.

## Server v0.116 (2026-12-12): the default depth 12.5 %

Built after the user's "Yes. Build v0.116 as described.", the user's choice after 2851 and R1 (2852–2861). Stub-tested; run live as a script in V116 2862 ([LIVE-TESTS.md](LIVE-TESTS.md)), on Gabriola rather than the proposed Arial, because FontLab was minimized with Gabriola in front.

- `measure_pair_spacing`: the default depth is 12.5 % of the em (was 15 %); `depth_source` shows one decimal ("12.5%"); the description and `agent_instruction` say it was chosen on Arial, Candara and Gabriola, and warn that suggestions tend to kern pairs the designer left unkerned.
- The user's rule on suggestions ([DECISIONS.md](DECISIONS.md), 2026-12-12): the description and `agent_instruction` say to apply a suggestion with `set_kerning` only after the person's permission.
- Tests: five harnesses PASS at 6669 + 117 + 121 + 2238 + 314 lines (server m16 new). Mutation run: 26 of 26 caught (two new: the share, the one-decimal format).

## Server v0.115 (2026-12-12): the default depth chosen on Arial

Built in autonomous mode, after the benchmark of 2849, by the method of the user's design (the default depth comes from a benchmark). Run live as a script in 2850 ([LIVE-TESTS.md](LIVE-TESTS.md)).

- `measure_pair_spacing`: the default depth is 15 % of the em (was 10 %), chosen on Arial; its description, `depth_source` and `agent_instruction` say so, with the average distance from the designer's kerning (54 units in 2048).
- The sentence that the tool had not yet run on a font with several masters is gone from its description and replies (run live 2845, 2846).
- Tests: five harnesses PASS at 6669 + 113 + 121 + 2238 + 314 lines (server m0 new; the hand-worked cases keep a 10 % depth). Mutation run: 24 of 24 caught.

## Server v0.114 (2026-12-12): `measure_pair_spacing`

Built after the user's "Yes. Build v0.114 as described." (the design of 2026-12-12, five choices, one question at a time). Server only; the listener stays 0.244. Stub-tested; `--check` could not reach a listener (FontLab not running) at the build; run live afterwards in PS 2834–2849 ([LIVE-TESTS.md](LIVE-TESTS.md)).

- New tool `measure_pair_spacing` (31 tools): it reads the pairs' kerning (and the references'), and each glyph's outline once, and computes the horizontal gap at every whole-unit height and at every node and curve-extreme height where both glyphs have ink; the smallest gap refined to 0.01; a depth-limited mean gap (depth 10 % of the UPM by default); a suggested kerning that matches the mean of named reference pairs (the pair's own glyphs against themselves as a stated fallback), rounded halves away from zero; a collision check and the shortest distance in any direction; profile rows every 2 % of the UPM. Each glyph's profile must reproduce FontLab's sidebearings; no suggestion unless every outline involved is `verified`. Refused or not measured, never a 0: a composite on the legacy route, an empty glyph, no shared height, a font or master that changes during the call. `master` reaches both reads.
- `read_glyph_outline` split into a fetch and `_outline_from_reply` (unchanged behaviour), so the tool also sees the listener's reply.
- Tests: five harnesses PASS at 6669 + 112 + 121 + 2238 + 314 lines. New: server_analysis m1–m15 (rectangles and a T beside a ring with hand-worked predictions, a slanted stem against a circle, quadratic outlines on both routes, every refusal and limit). Mutation run: 24 of 24 caught, after the first run found two guards untested (no-ink heights, the refinement of the smallest gap). Timed apart from the tests: 50 pairs of 100 glyphs with 384 nodes each, 5.4 s in the server.

## Installer v1.0.1 (2026-12-08): output in the right order

Built after the user's "Yes. Build installer v1.0.1 as described." Found in INS 2832: in a pipe Python held back the installer's own lines while pip wrote at once, so pip's lines came before the header. `main()` now sets the output to send each line at once (`sys.stdout.reconfigure(line_buffering=True)`, skipped where the output cannot be reconfigured). Tests: five harnesses PASS at 6669 + 58 + 121 + 2238 + 314 lines; changed only the installer's version line. Run live: INS 2833 (the order as predicted). The listener and the server are unchanged.

## Installer v1.0 (2026-12-08): one script sets Glyphbridge up

Built after the user's "Yes. Build installer v1 as described." (ROADMAP P8; research R1–R3 the same day; [DECISIONS.md](DECISIONS.md), 2026-12-08). The listener and the server are unchanged. Stub-tested; run on this PC as a dry run and on copies of the configs (INS 2827–2830, the last a real refusal of a running Cursor; [LIVE-TESTS.md](LIVE-TESTS.md)); a real write to a live config, macOS, and Grok are not run yet.

- New `install.py` (standard library only; `py install.py`, `python3 install.py`; `--dry-run`, `--home FOLDER`): checks Python 3.14+ and refuses an Administrator or root run; makes the `venv` and installs `mcp==2.2.0` when needed; copies the listener and the auto-start file into FontLab's Scripts folder (found through the real Documents folder on Windows), keeping an older copy as `.glyphbridge-backup`; asks Yes/No for each config file it finds, one row per file naming every app that reads it (Claude Desktop; ChatGPT Desktop and Codex; Antigravity; Grok Build's terminal; Grok Build's desktop app and Cursor), refuses while such an app runs, backs the file up, writes through a temporary file, and adds or, after asking, replaces only the Glyphbridge entry. TOML is appended or edited as text and parsed again: anything else changed means nothing is written. Claude Desktop's file is used only when exactly one of its known places holds one. An entry without `cwd` but with the same paths counts as unchanged (found in INS 2827).
- `.gitattributes`: `export-ignore` keeps the developer documents, tests, scripts, icons, agent files and git files out of GitHub's Download ZIP and release archives (a local `git archive` showed only the runtime files; GitHub's own ZIP not yet checked, R4).
- Root README: the installer is Option 2, the steps by hand Option 3, a Grok Build section, the developer link a full GitHub address. AGENTS.md: a first line for people who only install.
- Tests: five harnesses PASS at 6669 + 58 + 121 + 2238 + 314 lines. New: `installer_tests.py`. Found by the tests during the build: missing TOML keys were inserted in reverse order.

## Listener v0.244 / server v0.113 (2026-12-07): the listener can start automatically every time FontLab starts

Built after the user's "Yes. Build v0.244 / v0.113 as described." (ROADMAP P7; research 2805–2814; [DECISIONS.md](DECISIONS.md), 2026-12-07). Stub-tested; deployed and started by `/restart`; run live in V244 2815–2820, the tool in V113 2821–2826 ([LIVE-TESTS.md](LIVE-TESTS.md)).

- New Scripts-menu file "Glyphbridge - start listener automatically every time FontLab starts (toggle on-off).py": the block for FontLab's `startupScript.py` and the code that finds, reads and changes that file (a backup first, the line endings kept, a re-read after). Run from the Scripts menu it flips the setting and shows the new state.
- Listener: `_STARTED_BY` (`fontlab_start` or `scripting_panel`), kept through `/restart`; one helper `_say` in place of every `print`: a listener started together with FontLab writes plain text into the OUTPUT panel's text box, else prints; the start line says how it started; `/health` adds `started_by` and `output_route`; GET and POST `/listener/starts-with-fontlab`, the change after a self-closing Yes/No in FontLab.
- Server: the tool `set_listener_starts_with_fontlab` (30 tools); `fontlab_status` adds `listener_starts_with_fontlab`, `listener_started_by`, `listener_output_route`.
- Tests: four harnesses PASS at 6669 + 58 + 121 + 2238 lines. New: listener 3224–3242, server 67a–67t. Mutation run: 22 of 22 caught, after a case with two whole blocks was added and one wrong pattern fixed. Found by the tests during the build: the box writer used `atBlockStart()`, never run in FontLab (now `toPlainText()`, as 2811–2814); mixed slashes in the startup script's path; clashing case numbers.

## Listener v0.243 (2026-12-07): a clearer sidebearing error

Wording only: the sentence added when `setSB` changes a glyph but the re-read margins differ now reads "This can happen right after nodes are edited, because FontLab still measures the old outline. In testing, repeating the same call then set the requested values". The user's request. Stub-tested (308); deployed and started by `/restart`; the sentence was seen live in V112 2801 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Server v0.112 (2026-12-07): the sidebearing description names the quadratic exception

Wording only: `set_glyph_sidebearings`' description said every layer of plain shapes is written from its nodes; quadratic outlines go through `setSB`. Built at the session's end (autonomous mode). Loaded by Claude Code and run live in V112 2784–2804 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.242 / server v0.111 (2026-12-07): sidebearings from the nodes on plain shapes

`set_glyph_sidebearings` on the current master takes the node-based route of 0.238 when the layer holds plain shapes whose box can be read: right after a node move FontLab's `setSB` worked from the old outline and wrote a wrong width (MM4 2758–2770). Those layers are now written in whole units (`sidebearings_rounded` says when that differs). Components, composite or transformed shapes and quadratic or unreadable outlines still go through `setSB`; its failure now names the known cause and the repeat. The user's choice. Stub-tested (3223); run live in MM5 2772–2783 ([LIVE-TESTS.md](LIVE-TESTS.md)). Server 0.111 (the tool description) was never loaded by an AI app; 0.112, which replaced it, ran live in V112 2784–2804.

## Listener v0.240 and v0.241 / server v0.110 (2026-12-07): anchors and guides follow a sidebearing change

0.240 built after the user's "Yes, build and run" (the probe); 0.241 and server 0.110, the fix, were the agent's choice in autonomous mode, kept by the user ("Yes, keep it"). Stub-tested (290–297, 303); deployed and started by `/restart`; run live in AN2 2731–2741 ([LIVE-TESTS.md](LIVE-TESTS.md)). Server 0.110 ran inside Claude Code in AN3 2742–2746 (one run, one master, two anchors).

- 0.240, research: `/debug/trymetrics&guides=yes` passes True as `setSB`'s third argument (`move_guidelines`); one font open, 4 calls per run.
- 0.241: `set_glyph_sidebearings` passes True there, so anchors and the glyph's own guides move with the outline and font guides stay. Until then they were left behind on the current master (AN 2724–2729).
- Server: the tool description says so, in place of "as when a person drags the sidebearing lines".

## Listener v0.238 and v0.239 / server v0.109 (2026-12-07): a write with `master` makes no layer switch

Built in autonomous mode after the research NS and the user's "Yes, build it" ([DECISIONS.md](DECISIONS.md), "Refined 2026-12-07 (after V108)"). Stub-tested (3203–3223; server 63–64); deployed and started by `/restart`; run live in NW 2670–2689 ([LIVE-TESTS.md](LIVE-TESTS.md)).

- A write to a named master that is not current writes to that master's layer found by name, with no `setActive`. The switch-back (`_restore_target_layers`) and its reply fields (`active_layer_restored`, `layers_restored`, `switch_back_error`) are gone; `current_master_unchanged` stays, read from FontLab.
- `set_glyph_sidebearings` there: one `layer.applyTransform` and one `layer.advanceWidth`, the box from the nodes and the curves' own extremes, in whole units (`sidebearings_rounded`); layers of plain shapes only.
- A glyph given its layers by such a write keeps FontLab's current master's layer active.
- 0.239: such a write's `margins` are FontLab's own for that layer (`inkBox()`, advance width). 0.238 sent node-computed ones, which the server showed as `fontlab_sidebearings` (seen live 2674–2679).
- Server: `master_note` no longer says the current master "was not changed" beside a reading that it moved (MO1, 2668); a `master` parameter needs listener 0.239; a sidebearings failure with an unreadable result says "may have been changed".

## Listener v0.237 (2026-12-07): research probes for a write with `master` and no layer switch

Built in autonomous mode after the user's choice "Yes, no switch" ([DECISIONS.md](DECISIONS.md), "Refined 2026-12-07 (after V108)"). Research only; no product route changed; server unchanged (0.108). Stub-tested (3180–3183, 3099b); deployed and started by `/restart`; run live in NS 2658–2667.

- `/debug/trymaster stage=draw`: one rectangle into an EMPTY layer of a master that is not current (`layer.addShape`), no `setActive`.
- `stage=sb how=layer&box=nodes`: route B with the shift and width from the nodes' box (straight contours only), not `inkBox()`.
- `stage=width` gives `current_master_after` and `current_master_unchanged`; every layer stage gives `sidebearings_from_nodes_after`.

## Listener v0.236 / server v0.108 (2026-12-07): the outline read on a layer that is not active

**Built after the user chose option A** ("Yes, build A", in autonomous mode), after MO1 and MP3. Run live in V236 2638–2649 ([LIVE-TESTS.md](LIVE-TESTS.md)), the server's code run as a script, not inside an AI app; inside Claude Code in V108 2650–2657.

- Listener: on a font with several masters, when the layer read is not the glyph's active layer (or that cannot be told), `get_glyph_outline`'s reply carries `layer_metrics`, that layer's own `advanceWidth` (or why it could not be read).
- Server: with `layer_metrics`, the glyph's margins (another master's) are replaced by the layer's own, from `layer.inkBox()` and that width; without both, no horizontal values are given. The reply says so in `margins_source` and `checked_against`.
- Wording: with a master named, the refusal of a tool not run on several masters and the instructions of `get_kerning` and `set_kerning` no longer call it "the current master".
- Tests: four stub harnesses PASS at 6549 + 58 + 121 + 2214 lines. New: listener 3158–3164, server part 66. Changed as intended: the version lines; two cases fill the refusal template through its new `{who}` field, with the same text.

## Listener v0.235 (2026-12-07): `/restart`, a restart without the Scripting panel (server unchanged, v0.107)

**Built as proposed and approved** ("Yes. Build v0.235 as described."): agents can load a new listener without the user or desktop control. Run live in R235 2630–2632 ([LIVE-TESTS.md](LIVE-TESTS.md)).

- GET `/restart` reads and compiles the deployed copy in FontLab's Scripts folder. A file that cannot be read or compiled is refused, and the running listener keeps running. Otherwise the reply (`restarting`, `running`, `to`, `path`) is sent, the listener stops as at `/shutdown`, and the file runs from a single-shot timer, as from the Scripting panel. If its `start()` cannot bind, it is tried again five times, one second apart; then, or after an error while the file runs, the old listener starts again (stub-tested only: not run live).
- `/restart` is left out of the activity log, like `/shutdown`. No FontLab font call. The first start after FontLab opens still needs the Scripting panel.
- Tests: only the version number changed in the expected outputs (0.234 → 0.235).

## Server v0.107 (2026-12-07): the root README alone tells of the Power Brush issue (listener unchanged, v0.234)

**Built as proposed and approved** ("Yes. Build v0.107 as described."): the user found the agents' Power Brush notice in chat needlessly alarming for end users. Run live in V107 2633–2637 ([LIVE-TESTS.md](LIVE-TESTS.md)).

- Server: `REFRESH_WARNING_NOTE` (v0.104), its `REFRESH_WARNING` placeholder in the descriptions of `create_glyph`, `delete_glyph` and `set_glyph_unicode`, and the line that filled it in are removed; a comment says why. No tool asks the agent to raise the issue in chat any more. The descriptions that refuse a glyph holding a Power Brush shape are unchanged.
- Root README: the section is now "Known issue: Power Brush glyphs", in calmer words with the same facts and unknowns (83 → 80 words).
- Tests: four stub harnesses PASS at 6540 + 58 + 121 + 2194 lines; the deployed listener copy is identical. Changed as intended: the version lines, and 62a / 62h (no description carries the notice; the README's new heading and facts, the old heading gone). New: server part 65 (no tool description carries the notice's wording, no placeholder, the constant gone; the five descriptions that name Power Brush shapes in their refusals kept).

## Server v0.106 (2026-12-06): one tool call at a time (listener unchanged, v0.234)

**Built as proposed and approved** ("Yes. Build v0.106 as described."), after the review of MP1 2527 (2026-12-05) found that server 0.105 is not safe for parallel tool calls. Stub-tested at build; a parallel batch of reads ran live in V106 2584–2585 ([LIVE-TESTS.md](LIVE-TESTS.md)); the lock's wait and its refusal after 5 s are stub-tested only.

- Server: the MCP library runs each tool call in a worker thread of its own (`anyio.to_thread.run_sync`, mcp 2.2.0), while the state of the call in progress is module-level (`_TARGET`, `_TARGET_REPLIES`, `_FONT_CALLS`, `_MASTER_CALLS`, `_EXPECT`, `_CHANGE_LOG["pending_id"]`). `_with_font` and `_with_font_master` now hold one re-entrant lock, `_CALL_LOCK`, for the whole call (`_with_font_master` from its version check on, before it sets `_TARGET`; the body of `_with_font` moved to `_with_font_locked`). A call that cannot get the lock within `_CALL_WAIT_SECONDS` (5) is refused with a `ToolError` before any request is sent (`_CALL_BUSY`: nothing was read or changed; make tool calls one at a time). All 29 tools go through one of the two wrappers.
- Tests: four stub harnesses PASS at 6540 + 58 + 121 + 2189 lines; the deployed listener copy is identical. New: server part 64 (a fresh server module against a fake opener, two threads: a call naming a master and one without, the second held off until the first has finished, each with its own header and reply fields (64a); two parallel writes with one request ID each (64c); the lock held elsewhere past the wait limit refuses a write, a write with a master and a read before any request (64b); every tool through a wrapper (64d); the wait limit plus a dialog tool's wait within 60 s (64z)). Changed as intended: the version lines. Mutation run, the lock removed in a throwaway copy: 64a, 64b and 64c fail, the rest unchanged. Not covered by a test: a lock taken in `_with_font` only, without `_with_font_master` (64a starts the call that names a master first).

## Listener v0.234 (2026-12-05): no legacy stand-in on several masters (server unchanged, v0.105)

**Built as proposed and approved** ("Yes. Build v0.234 as described."), after the health check of the 0.233 build (findings 1 and 3). Stub-tested only: not yet run live.

- Listener: on a font with several masters no legacy route stands in where the modern one gave no answer (`_legacy_stand_in_refused`), since FontLab's older view can show another master (MR 2074): the outline read's fallback to the legacy reader, and the legacy width route for an empty glyph. With a master named, the legacy route stands in only when the font in front has exactly one master (an unreadable count refuses); with none named, it is refused when the font in front has more than one (an unreadable count keeps the earlier behaviour). The reply is an error (`legacy_refused`), with nothing read or changed. The count comes from the package in front: read by `_target_refusal` and kept for the request (`front_count`), otherwise read once (`_front_master_count`). A 500 becomes a named-master refusal only when its error text is that refusal's, so a refusal caught elsewhere (such as in `_guard_classify`) never relabels another error.
- Tests: four stub harnesses PASS at 6540 + 58 + 121 + 2175 lines; the deployed listener copy is identical. New: listener 3215–3219: a named-master width write that succeeds through `_handle`, with the current master as the control (the stub glyph's `advanceWidth` is the active layer's width, an assumption MP1 checks live); the outline fallback and the legacy width route on two masters, one master and an unreadable count, named and not; the kept count; a swallowed refusal followed by another 500; static scans. Changed as intended: the version lines. Mutation run: 9 of 9 caught, the control identical.

## Listener v0.233 / server v0.105 (2026-12-05): a `master` parameter (design d, second build)

**Built as proposed and approved** ("Yes. Build v0.233 / v0.105 as described."), after the MR10 repeat 2456–2479 and IN1 ([LIVE-TESTS.md](LIVE-TESTS.md)), with the user's five choices ([DECISIONS.md](DECISIONS.md), 2026-11-27 and 2026-11-28, "Refined 2026-12-05"). Stub-tested only: not yet run live.

- Listener: a request may name a master in `X-Glyphbridge-Target-Master` (quoted), on the routes of ten tools only (`_TARGET_ROUTES`); any other route, a malformed name, or a name the font in front has no master of is refused before the route runs (`target_master_refused`, nothing read or changed). The named master replaces FontLab's current master where the layer is chosen (`_glyph_masters`; `_kern_table_target` for kerning); a write makes its layer the glyph's active layer through the existing alignment, runs the route unchanged, and the earlier active layer is made active again when the reply is built (`_restore_target_layers`, then ONE `fontlab.Update`; route A of MR10 2470), also after an error. The master check of 0.225 is skipped under a named master. Every such reply names `master_requested` and `current_master`, and `active_layer_restored`, `layers_restored`, `current_master_unchanged`, and `switch_back_error` with what to tell the person when the switch back failed (reported, never blocked). The reply headers keep naming FontLab's current master. Naming the current master works as before, without the check; a font with one master accepts its own name. `get_glyph_outline` under a named master reads only through the modern route.
- Server: an optional `master` parameter on `get_glyph_outline`, `get_glyph_width`, `set_glyph_width`, `set_glyph_sidebearings`, `draw_polygon`, `draw_path`, `move_nodes`, `add_contours`, `get_kerning` and `set_kerning` (`MASTER_PARAM_NOTE` in their descriptions; `get_kerning`'s "Other masters … are not covered" corrected). A call with it checks for listener 0.233 first, sends the header only to those ten routes (not to `/version` or the automatic `.notdef` check), and turns the listener's refusal into an error. Replies give `master` (the one used) and `current_master`, a `master_note` when they differ, and the switch-back fields merged over the call's replies.
- Tests: four stub harnesses PASS at 6521 + 58 + 121 + 2175 lines; the deployed listener copy is identical. New: listener 3200–3214 (the header, the route check, the override, the switch back and its failures, a font with one master, the reply fields, requests through `_handle`, the kerning table, static scans); server part 63 (the parameter, the header per route, a fresh server module against a fake opener: an older listener, an unknown name, a failed switch back). Changed as intended: the version lines, the ten signatures, 1180 (the kerning route's static scan lists `_REQUEST_TARGET`, a plain dict), 3123j (its scan accepts the skipped check), 22r (accepts `_with_font_master`). Found by test 63h and fixed before the update: a first call naming the current master said "was None".

## Listener v0.232 / server v0.104 (2026-12-05): the display refresh is back; the Power Brush risk told to the person

**Built as proposed and approved** ("Yes. Build v0.232 / v0.104 as described."), during MR10 (paused after 2435, [LIVE-TESTS.md](LIVE-TESTS.md)): the user chose to bring FontLab's display refresh back and accept the Power Brush risk, told in the root README and in chat ([DECISIONS.md](DECISIONS.md), 2026-12-05). Stub-tested only: not yet run live.

- Listener: `_SKIP_LEGACY_REFRESH = False`: `create_glyph`, `delete_glyph`, `set_glyph_unicode` and the legacy width route call `font.update()` (and the paired `glyph.update()`) again, as in 0.229; the guard of 0.87 still skips it while a changed glyph may be unsynced. The switch stays in the code. Texts corrected: the F1 header, the switch's comment, `_UNSYNCED_NOTE` ("since listener 0.230 always" removed). The 0.231 research stages are unchanged.
- Server: `REFRESH_WARNING_NOTE` rewritten as the risk notice (the README's facts; a comment names the README section), in the descriptions of the same three tools: tell the person once per conversation, before the first such call. `_GUARD_POWER_BRUSH_INSTRUCTION` (the reply warning of 0.103) removed; with a 0.230 or 0.231 listener the forwarded `display_refresh_note` still says the refresh was skipped.
- Root README: the section "Known risk: Power Brush glyphs", after the save sentence (987 of 1,100 words).
- Tests: four stub harnesses PASS at 6462 + 58 + 121 + 2142 lines; the deployed listener copy is identical. Changed as intended: the version lines; 890, 896c, 897, 900, 901, 906, 1001, 30m–30q, 4b and the creates' instructions, each now equal to its line under 0.229; 3160 reads False, and 3161–3165 run with the switch set on, keeping that path tested; new 3167 (the switch off by default). `create_unicode_tests.py` part 62 rewritten: the notice in the three descriptions, no placeholder or 0.103 text left, no reply warning, the README's section with the same facts (62h).

## Listener v0.231 (2026-12-04): research for writing to a master that is not current (server unchanged, v0.103)

**Built as proposed and approved** ("Yes. Build v0.231 as described."), after the names-only step 2428–2430 ([LIVE-TESTS.md](LIVE-TESTS.md)): FontLab has no call that sets the sidebearings of a layer that is not active. Research for the second build of design d, a `master` parameter ([DECISIONS.md](DECISIONS.md), 2026-11-28). No product route changed. Stub-tested only: not yet run live.

- Listener: three new gated stages of `/debug/trymaster`, each ONE write on the layer of a master M that is not FontLab's current master nor the glyph's active layer, holding exactly one plain shape with an identity transform and at most 40 nodes (otherwise refused, nothing changed), then ONE `fontlab.Update`: `movenode` (one node, as `move_nodes` moves it), `addcontour` (a rectangle built detached, then `shapeData.addContour`), `sb&how=active` (`setActive` on M, `setSB` only if the switch took, `setActive` back on the earlier layer) and `sb&how=layer` (`layer.applyTransform` with a shift from `QTransform.translate`, used only when its matrix reads the plain shift, then `layer.advanceWidth`); `&mark=yes` adds ONE changed mark after the sync. Every master is read before and after (outline, width, ink box, sidebearings, elements, the layer's own transform), with the verdicts `other_masters_unchanged`, `active_layer_unchanged`, `current_master_unchanged`, `mismatches` and `changed_as_expected`. 10 per stage and listener run, counted before the stage's calls; input refused before anything is read. Never `font.update()`, `setMaster` or a refresh.
- Tests: four stub harnesses PASS at 6461 + 58 + 121 + 2141 lines; the deployed listener copy is identical. New: `stub_listener_tests.py` 3170–3179b (each stage, every refusal, both sidebearing routes with a failed switch, a failed `setSB`, a translation returned as a copy or wrong, a transform that lands on the layer, a failed `applyTransform` or width, the mark, a sync that widens the other master, the call limit, missing Qt classes). Changed as intended: the version lines; the stage list and counters (3081, 3098e, 3101b, 3103); the static scans that cover the section list the new calls (2331a, 3016a); 3099a rewritten for the new call sites (`setActive` only in stage `setactive` and route A; one write per stage; the counter before them). Mutation-tested: 17 mutations (each gate of the target, the switch and the switch back, the shift check, the width after a failed transform, a negative width, the mark, the sync with nothing touched, the input checks, the Qt gate, the other masters' verdict), all caught; the last one only after test 3177c was added.

## Listener v0.230 / server v0.103 (2026-12-04): a temporary F1 fix, no legacy display refresh

**Built as proposed and approved** ("Yes. Build v0.230 / v0.103 as described."), after DL4 2328–2407 ([LIVE-TESTS.md](LIVE-TESTS.md)): a Power Brush glyph armed by FontLab's own brush work in another glyph is flattened by `font.update()`, and deletes and creates without it kept such a glyph intact. A temporary fix before the final design ([archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md), 2026-12-04; superseded 2026-12-05). Stub-tested only: not yet run live. Run live later: V230 2410–2427 ([LIVE-TESTS.md](LIVE-TESTS.md)).

- Listener: `create_glyph`, `delete_glyph`, `set_glyph_unicode` and the legacy width route never call `font.update()` or the `glyph.update()` paired with it: `_SKIP_LEGACY_REFRESH = True`, checked in `_guard_decide`, whose checks (`_guard_decide_checks`) still run. Each such reply has `display_refresh: "skipped"`, `display_refresh_reason: "power_brush_protection"`, `display_refresh_note` and `guard_checks_ok` (the checks' own verdict). Found in the build: `set_glyph_unicode` called the change mark only when the refresh ran; it now follows `guard_checks_ok`, so it still marks the font unless another glyph is unsynced. Texts that said these routes call `font.update()` corrected (the F1 header, `_SYNCED_NOTE`, `_UNSYNCED_NOTE`).
- Server: `display_refresh_reason` forwarded; the descriptions of `create_glyph`, `delete_glyph` and `set_glyph_unicode` tell the agent to warn the person once per conversation, before the first such call, what will happen (the change made and checked, the refresh left out to protect Power Brush glyphs) and what could happen (FontLab's grid or panels may lag; the save question after such a change is untested, so save first). A reply that changed the font repeats it (`_GUARD_POWER_BRUSH_INSTRUCTION`, added in `_mark_modified`); a write that changed nothing carries none. The text about unsynced drawings is added only when a glyph is listed as protected. With an older listener nothing changes.
- Tests: four stub harnesses PASS at 6394 + 58 + 121 + 2141 lines. New: `stub_listener_tests.py` 3160–3166 (the constant, the report with nothing tracked and with an unsynced drawing, the Unicode mark both ways, a delete, the constant off); `create_unicode_tests.py` part 62 (the descriptions, the warning with and without a change, with a protected glyph, an older listener, another reason). Changed as intended: no `font.update()` in 890, 896c, 897, 900, 901, 906, 1001 and 30m–30q; the warning in the replies of real creates (4b, 5p, 6a, 6c, 6d); 1650 and 1651 now read `_guard_decide_checks`. Mutation-tested: 8 mutations (the constant, the Unicode mark, the checks' verdict, the reason, the warning on a no-op, the unsynced text, the placeholder, the forwarding), all caught; the control matched.

## Listener v0.229 (2026-12-04): research probes for F1 after GUI work (server unchanged, v0.102)

**Built as proposed and approved** ("Yes. Build v0.229 as described."), after DL2 2223–2296 and DL3 2297–2327 ([LIVE-TESTS.md](LIVE-TESTS.md)): a Power Brush glyph armed by FontLab's own GUI work is flattened by the `font.update()` of `create_glyph` and `delete_glyph`, while FontLab's own delete and a `createGlyph` without `font.update()` leave it intact. No product route changed; `delete_glyph` still calls `font.update()`. Stub-tested only at build time: not yet run live.

- Listener: new gated probe `/debug/trydelete?name=dl…&how=plain|notify|modern|legacy_update&go=yes`: ONE delete of a glyph without components or Power Brush shapes (checked on the modern side only): `removeGlyph` only; `removeGlyph` then ONE `flItems.notifyPackageContentUpdated(<package fgId>)`; ONE `flPackage.deleteGlyph(<legacy glyph>)` (its first call, step 2 of [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §10); or `removeGlyph` then `font.update()` (the control). Exactly one font open, 6 per `how` and listener run, counted before the call; the reply names each call, its return value and type, the glyph counts and any other glyph removed or added (`side_effect_detected`). `/debug/trycreate` gains `how=notify` (`createGlyph`, then the same notification) and the same cap of 6.
- Tests: four stub harnesses PASS at 6385 + 58 + 121 + 2131 lines. New: `stub_listener_tests.py` 3150–3157: each `how` of both probes, every refusal, a non-bool and a raising `deleteGlyph`, a second glyph removed, an unusable `fgId`, the caps, a static scan of the probe's code (one `font.update()`, inside the control branch; no legacy layer read) and `delete_glyph` unchanged. Changed as intended: the version lines, the `notify` counter in the `/debug/trycreate` cases, the "unknown how" text (852, 853). The research helper names its notifier `notifier`, so 2291v and 2293e still find the product's refresh text once. Mutation-tested: 11 mutations (every gate, both caps, the count before the call, `font.update()` in the `plain` path, a dropped notification in either probe, a non-bool return value used), all caught; the control matched.
- Run live DL4 2328–2407 (2026-12-04, one run each with a control): `how=plain` and `how=modern` deleted a glyph and left an armed brush glyph intact (2388–2391, 2402–2405); `flPackage.deleteGlyph` returned `None` (2402). `how=notify`, `how=legacy_update` and `/debug/trycreate how=notify` were not run ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.228 (2026-12-03): `set_glyph_width` keeps a refusal on several masters (server unchanged, v0.102)

**Built as proposed and approved**, after MM3 2190 and 2192 ([LIVE-TESTS.md](LIVE-TESTS.md)): on listener 0.227, `set_glyph_width` on an empty glyph of a font with two masters, after a change of master, wrote the width through the legacy route instead of refusing; the width landed on the current master, unmarked. Cause: every refusal on the several-masters path carries the glyph, and `set_glyph_width` took any refusal of an empty glyph as leave for the legacy route (the master refusal, a failed layer lookup or layer creation, no layer for the current master). No other tool has that fallback. At build time, stub-tested only: not yet running in FontLab nor run live.

- Listener: `set_glyph_width` returns a refusal that carries `master_count` as it is; the legacy route stays for an empty glyph without a layer on a font with one master.
- Tests: four stub harnesses PASS at 6321 + 58 + 121 + 2131 lines. New: `stub_listener_tests.py` 3127–3127f, width requests through `_handle` on an empty glyph, with a spy on the legacy width: two masters with none named, with the master changed, and with layers that cannot be made: refused, no legacy write; with the master named: the modern route, both layers made; one master, no layer made: the legacy route as before; a static check. Changed as intended: the version lines. Mutation-tested: 5 mutations (the new condition removed, which made 3127 write through the legacy route as in 2190; the condition inverted; and the three of 0.227), all caught.
- Run live MM3 2193–2219 (2026-12-03, one run each): the width write on an empty glyph after a change of master refused once, then the modern route (2196, 2197); the master check for a first write and after a read; no refusal on one master ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.227 (2026-12-03): the master check takes effect (server unchanged, v0.102)

**Built as proposed and approved**, after MM3 2185 ([LIVE-TESTS.md](LIVE-TESTS.md)): on listener 0.226 the first write on a font with two masters, with no master named yet, went through instead of being refused. Cause: the request handler stored `X-Glyphbridge-Expect-Master`, then `_route` began with `_forget_request_font()`, which since 0.225 also cleared it, so no route ever saw the header and 0.225's check never refused. The stub tests called the check directly, never through the handler. At build time, stub-tested only: not yet running in FontLab nor run live.

- Listener: `_forget_request_font()` no longer clears the header; the new `_forget_request_expect()` does, once the request is answered (`_handle`'s `finally`). `_note_request_expect` still resets it at the start of every request.
- Tests: four stub harnesses PASS at 6315 + 58 + 121 + 2131 lines. New: `stub_listener_tests.py` 3126–3126g, requests through `_handle`: `create_glyph` with none named and with another master named refused before `createGlyph`; with the master named, or with no header, it goes on; a width write with none named refused; the header reaches the kerning write route and is forgotten after the request; a static check of the two functions. Changed as intended: the version lines. Mutation-tested: 3 mutations (the 0.226 clearing put back, which made 3126 go through as in 2185; the header kept after the request; `_route` clearing it), all caught.
- Run live MM3 2186–2192: `create_glyph` refused once, then went through (2186, 2187). Found: `set_glyph_width` on an empty glyph wrote through the legacy route instead of refusing (2190); fixed in listener 0.228.

## Listener v0.226 / server v0.102 (2026-12-03): the Windows and Mac forks merged

**Built as proposed and approved** (the merge plan of 2026-12-03, [DECISIONS.md](DECISIONS.md)). Both forks started from listener 0.222 / server 0.99 (commit `ac42a24`): the Windows line built 0.223 to 0.225 / 0.100 and 0.101; the Mac visit (MC 3000–3084, [LIVE-TESTS.md](LIVE-TESTS.md)) built its own 0.223, 0.224 and server 0.100, from a clone of `ac42a24`. At build time, stub-tested only: not yet running in FontLab nor run live; the Mac fork's code has never run together with the Windows line's masters code.

- Listener and server: the Windows line's 0.225 / 0.101 with the Mac fork's three changes, unchanged apart from their comments, which now name them "Mac fork": a legacy glyph id of 0 (Mac fork 0.223), `SO_REUSEADDR` on macOS and what a failed bind says (Mac fork 0.224), on macOS the note that FontLab's question can stay behind the AI app (Mac fork server 0.100). Git merged the code without a conflict apart from the version lines.
- Tests: four stub harnesses PASS at 6308 + 58 + 121 + 2131 lines; the deployed listener copy is identical. Both forks had used `stub_listener_tests.py` 3100–3106 and 3110–3116: the Mac fork's cases are now 3130–3136 and 3140–3146; its `create_unicode_tests.py` part 59 is now part 61, after the Windows parts 59 and 60. Changed as intended: the version lines; 8c and 8d (the Mac fork's save-shortcut placeholder). Every changed or new output line was checked against the two forks' expected outputs. Mutation-tested: 6 mutations of the Mac fork's code (the id-0 branch off, its name check skipped, the option on every system, a failed check read as nothing answered, the macOS note on every system, the unanswered warning dropped), all caught.
- Open: the Mac fork's id-0 route under the masters code, which calls `_modern_wrapper` several times per request; each call then builds a wrapper and leaves one native reference. Only a Mac whose FontLab reads the legacy id as 0 (8.4.2 there) can show it.
- Found live afterwards (MM3 2185): 0.225's master check does not take effect in this build either; fixed in listener 0.227.

## Mac fork: server v0.100 (2026-11-30, built on the Mac from 0.222 / 0.99): on macOS, say where FontLab's question can be (listener unchanged, Mac fork v0.224)

**Built as proposed and approved** (option A, [DECISIONS.md](DECISIONS.md)), after the Mac visit's 3029 and 3057: FontLab's Yes/No question stayed behind the AI app while its Dock icon bounced. Run live on 2026-11-30 for `delete_glyph` only (3078, [LIVE-TESTS.md](LIVE-TESTS.md)); the other two tools not run live.

- On macOS only: the descriptions of `delete_glyph`, `remove_contours` and `remove_kerning_group` say, near the top, to tell the person beforehand to watch for the bouncing Dock icon, switch to FontLab and answer within 45 seconds; the reply for an unanswered question adds the same warning. On any other system the descriptions and replies are as before.
- Tests: four stub harnesses PASS at 6205 + 58 + 121 + 2073 lines on macOS; not run on Windows. New: `create_unicode_tests.py` part 59 (loaded as Windows, macOS and another system); the earlier cases now print the same on every system. Changed as intended: the version lines. Mutation-tested: 7 mutations (the note or the reply on every system, the reply dropped, a tool not told, the placeholder or its blank line left), all caught.

## Mac fork: listener v0.224 (2026-11-30, built on the Mac): restarting on macOS, and what a failed bind says (server unchanged, v0.99)

**Built as proposed and approved**, after the Mac visit's 3016 (right after a stop the port could not be taken) and 3038 (a second run advised reopening FontLab while the first listener kept working). Before the build, a standalone script on this Mac, outside FontLab and on another port, showed: with `SO_REUSEADDR` a port is taken again right after a stop, and a port another socket listens on stays refused; a connection attempt told the two apart. Run live on macOS, 3050–3052 ([LIVE-TESTS.md](LIVE-TESTS.md)): all predictions held; the "nothing answered" and "could not check" messages are stub-tested only.

- `start()`: on macOS only, `SO_REUSEADDR` before the bind. Windows is left as it was: the same option there could let two listeners share the port.
- A failed bind now makes one connection to the port, sending nothing, and prints what applies: something is listening (FontLab need not be reopened); nothing answered (wait, and reopen FontLab only if it still fails); or, if that check itself failed, how to find out with `/version` (this third message was added during the build, so a failed check is never reported as "nothing answered").
- Tests: four stub harnesses PASS at 6205 + 58 + 121 + 2057 lines on macOS; the deployed listener copy is identical; not run on Windows. New: `stub_listener_tests.py` 3110–3116; case 1334 now names its system. Changed as intended: the version lines. Mutation-tested: 8 mutations (the option everywhere, never, after the bind; the answer inverted; a failed check read as nothing; no close; no time limit; no return), all caught.

## Mac fork: listener v0.223 (2026-11-30, built on the Mac from 0.222): the modern glyph where the legacy id reads 0, macOS (server unchanged, v0.99)

**Built as proposed and approved** (design A), after the Mac visit's MC 3012–3015: on macOS with FontLab 8.4.2 the legacy `fgGlyph.id` read 0 on `.notdef` and on a glyph made in FontLab, while `flGlyph.fgGlyphId` read 3 and 8, so the bridge rejected the right object and `create_glyph` gave no layer. Two glyphs, one font. Run live on macOS, MC 3016–3025 ([LIVE-TESTS.md](LIVE-TESTS.md)): the predictions about this change held (3017–3023); straight lines, one master.

- `_modern_wrapper`: when the legacy id reads 0, a wrapper is built on every call, accepted by its name alone and never cached, so two fonts cannot share one. A refusal on this route says that the legacy id reads 0. With any other id nothing changes.
- Cost: every use builds a wrapper, and each construction leaves one native reference behind ([topics/reading.md](topics/reading.md) §6); the stub shows two uses in one outline read. The effect on memory is not measured.
- Tests: four stub harnesses PASS at 6174 + 58 + 121 + 2057 lines on macOS; the deployed listener copy is identical; not run on Windows. New: `stub_listener_tests.py` 3100–3106. Changed as intended: the version lines. Mutation-tested: 5 mutations (no name check, the wrapper stored, a stored wrapper reused, the branch off, the branch for every id), all caught.

## Listener v0.225 / server v0.101 (2026-11-28): the MM2 findings, and the master named before a write

**Built as proposed and approved** (the findings of MM2 2149–2184 and two wording fixes scheduled since XT6; [DECISIONS.md](DECISIONS.md), 2026-11-28, choices b and i). At build time, stub-tested only: not yet running in FontLab nor run live; planned as MM3. **The master check did not take effect** (found in MM3 2185, on 0.226): the listener cleared the header before any route read it; fixed in listener 0.227. The rest run live on 0.228 / 0.102 in MM3 2193–2219: `synced` null (B), the refused read's OUTPUT line (C), "nothing was" once (A), the vertical lag note (D), the offset wording (F), "element transform" once (G); one run each.

- Listener and server, the master named before a write (MM2 2182): every tool call sends `X-Glyphbridge-Expect-Master`, the masters this server process has named, per font, as they stood when the call began (`font|key|master`, at most 20, or `-`). On a font with several masters, `create_glyph` (before the glyph is made), the writes through `_modern_edit_target` (before any alignment or new layer) and glyph : glyph `set_kerning` (before the first entry) refuse with `master_unconfirmed`, nothing changed, while FontLab's current master is not the one named; the refusal names the master, so the same call repeated goes through. Checked once per request; not checked without the header, on one master, or for glyph-level writes that find no master.
- Listener: `fontlab_sync.synced` is `null` when the verdict is `multi_master` (MM2 2159); a refused read (several masters) gets its own "REFUSED … read" line in FontLab's OUTPUT panel and is not counted under "reads", also in the "writes" log mode (2177, 2179).
- Server: a refusal that already says "nothing was …" anywhere gets no second "Nothing was changed." (`set_kerning`, `remove_kerning`, `rename_kerning_group`, `remove_kerning_group`; 2178); `fontlab_sync.synced` forwarded as `null` on `multi_master`, also from listener 0.224; a read whose only disagreement is FontLab's vertical ink box gets `computed_from_nodes` (bottom, top, FontLab's) and its own `outline_lag_note` (2170); an offset alone is described without "scale 100 %" (XT6 2030); the expansion offer leaves out its first sentence when the refusal already says the shape carries an element transform (XT6 2027).
- Server, found by the new tests and fixed: a refused width or sidebearing call no longer gets "Only master … was written" in its `master_note` (0.100's note did not check whether the call was refused; an unknown outcome keeps it).
- Tests: four stub harnesses PASS at 6270 + 58 + 121 + 2115 lines; the deployed listener copy is identical. New: `stub_listener_tests.py` 3120–3125b (the header, the check, the three call sites with nothing changed, create_glyph's check, the sync flag, the refused reads, a static scan of the call sites); `create_unicode_tests.py` part 60 (60a–60w). Changed as intended: the version lines; 3113c (`synced` None); 25e, 31s, 31v (an offset alone); 53l (a vertical-only lag now gets the note); 57p, 58g, 58i (the offer's new wording, checked for one "element transform"). Mutation-tested: 22 mutations (11 listener, 11 server), all caught.

## Listener v0.224 / server v0.100 (2026-11-28): fonts with several masters, design d, first build

**Built as proposed and approved** (design d, [DECISIONS.md](DECISIONS.md), 2026-11-27 and its refinement of 2026-11-28; research MM, MR–MR9 2046–2148, [topics/masters.md](topics/masters.md)). Run live MM2 2149–2184 ([LIVE-TESTS.md](LIVE-TESTS.md)): every prediction about FontLab held; findings in [CURRENT-STATUS.md](CURRENT-STATUS.md).

- Listener, current master: every glyph tool uses FontLab's current master of the glyph's own package. The outline and width reads find its layer by name (`findLayer`) and change nothing; a write first makes it the glyph's active layer (ONE `flLayer.setActive()`, only when it differs). A glyph without that layer gets a layer for every master (`findLayerCreate` per missing master, `setActive`, ONE `fontlab.Update`) in `create_glyph`, `draw_polygon`, `draw_path` and `set_glyph_width`. Fonts with one master, or whose masters cannot be read, behave as before.
- Listener, refusals (decision B): `_modern_edit_target` refuses on a font with several masters unless the caller opts in (`set_glyph_width`, `set_glyph_sidebearings`, `draw_polygon`, `move_nodes`, `add_contours`; `draw_path` and `create_glyph` only to give a glyph its layers). Refused there: `draw_path` on a glyph with a layer, `remove_contours`, `add_component`, `remove_component`, `expand_transformation`, `get_glyph_sidebearings`, `remove_kerning`, class sides in `set_kerning`, `get_kerning_groups`, `rename_kerning_group`, `remove_kerning_group`, and the probes built on `_modern_edit_target`.
- Listener, sync check (choice ii): on such a font the legacy comparison is skipped (verdict `multi_master`); the reply carries `sync_check` "not_applicable" and its own `durability_note`, and the write is marked. `get_glyph_width` there reads the master layer's own `advanceWidth`, without the legacy cross-check; the outline read never falls back to the legacy reader (`master_layer_missing` when the glyph has no layer for the master).
- Listener, headers: `X-Glyphbridge-Master` and `-Masters` (or `unknown`), `-Master-Aligned` and `-Master-Layers`.
- Server: `master` and `master_count` in every reply whose listener reply named them; `master_aligned`, `master_layers_created`; `master_note` once per font and server process, when the current master changes, after a width or sidebearing write on such a font (another master may follow it), when glyphs were aligned or given layers, and when the masters could not be read; a refusal carries the note too. `sync_check` forwarded. The descriptions of `create_glyph`, `draw_polygon` and `draw_path` corrected (a glyph in a font with several masters gets a layer for every master).
- Tests: four stub harnesses PASS at 6224 + 58 + 121 + 2074 lines; the deployed listener copy is identical. New: `stub_listener_tests.py` 3110–3117b (a two-master stub font: masters and headers, the layer by name, every branch of the hub, the guard verdict and mark, width, outline, the kerning refusal, a static scan of the helpers and of the tools that opt in), 2252a–b; `create_unicode_tests.py` 59a–59n (the server's fields and notes), 30s. Changed as intended: the version lines; 751, 755 and 757 (the hub now reads the glyph's package masters); 781 (a two-master stub takes the new path); 2627 (`get_kerning_groups` refused on two masters); 30f and 30p (two masters now give a layer to every master). Test stubs adapted to the new `mm` and `by_master` arguments, and `W32` given an unreadable `package`. Mutation-tested: 13 mutations (the opt-in gate, the alignment, the sync after new layers, the guard verdict, the legacy width, the outline fallback, the kerning refusal, create_glyph's gate, the header record, `mm="create"`, a non-empty glyph, two server notes), all caught.
- Corrected along the way: `flLayer.setActive()` was not new in MR6. It ran in TL 1275 (listener 0.182), and `add_component`'s temporary-layer route has used it since 0.186.

## Listener v0.223 (2026-11-28): `setActive()` research in the masters probe (server unchanged, v0.99)

**Built as proposed and approved** (after MR5 2095–2114, which found that neither `findLayerCreate` nor `setMaster` moves a glyph's active layer; names only 2115: `flLayer.setActive()` takes no argument, [LIVE-TESTS.md](LIVE-TESTS.md)). Run live MR6 2116–2125 ([LIVE-TESTS.md](LIVE-TESTS.md)): `setActive()` aligned a glyph's active layer, and the flags read correctly.

- New gated stage `/debug/trymaster?stage=setactive&name=mr…&master=M&go=yes`: ONE `findLayer(M).setActive()` on a glyph that has a layer named M (otherwise refused before the call); `pkg.master`, the glyph's state and up to five `mr` glyphs' active layers before and after, the state also through a rebuilt wrapper. Never `fontlab.Update`, `setMaster`, `updateActiveLayer`, `font.update()`, a mark or a refresh.
- Fixed: `isMasterLayer` and `isActive` read as bool attributes (live MR5 2101, although their docstrings read `bool isMasterLayer()` and `bool isActive()`); a callable is still called once, anything but a bool is reported as such.
- Tests: four stub harnesses PASS at 6185 + 58 + 121 + 2057 lines; the deployed listener copy is identical. New: `stub_listener_tests.py` 3100–3103c (the stage, its refusals, a `setActive` that raises or changes nothing, the flags as attributes, methods, an int and a raising read, the cap); 3099a now counts one `setActive` call, inside the stage and after the counter. Changed as intended: the version lines, the stage list (3081), the counters (3098e). Mutation-tested: 4 mutations (the missing-layer guard, the call of a callable flag, the bool check, the `mr` name check for the stage), all caught.

## Listener v0.222 (2026-11-27): research probe, masters addressed by name (server unchanged, v0.99)

**Built as proposed and approved** (design d, [DECISIONS.md](DECISIONS.md), 2026-11-27; names only MR4 2089–2092, [LIVE-TESTS.md](LIVE-TESTS.md)), with two changes the user approved or was told of during the build: `flLayer.inkBox()` in place of `boundingBox()` (a property; calling it raised, test 519), and `stage=state` behind `go=yes` as well, since it reads `flLayer.advanceWidth`, `isMasterLayer()` and `isActive()`, never called live before. Not yet running in FontLab nor run live.

- New gated probe `/debug/trymaster`: `stage=state` reads, for each master, the glyph's layer by `findLayer(name)` (shapes, nodes, `advanceWidth`, `inkBox()` on a layer with nodes, sidebearings computed); `width` makes ONE `layer.advanceWidth = N` on a named master's layer, then ONE `fontlab.Update`; `kern` ONE `pkg.kerning(master).set((a, b), N)` with the pair read from every master's table before and after; `addlayer` ONE `findLayerCreate(master)` on a glyph lacking that layer, also when it has others; `setmaster` ONE `pkg.setMaster(master, notify)` with the current master and up to five glyphs' active layers before and after. Glyph names starting with `mr` only, exactly one font open, 10 requests per stage and listener run, counted before the stage's own calls; never `font.update()`, a save, `removeLayer`, a master edit, a mark or a panel refresh.
- Tests: four stub harnesses PASS at 6167 + 58 + 121 + 2057 lines; the deployed listener copy is identical. New: `stub_listener_tests.py` 3080–3099a (every stage, every refusal, the gates and the cap, spies and a static scan). Changed as intended: the version lines; 1675 and 2331a, two static inventories that now list the new `inkBox()` and `getattr` calls (their forbidden-call checks still empty). Mutation-tested: 7 mutations of the guards (the go gate, the master check, the cap, the layer-present check, the `mr` prefix, the one-font gate, the value range), all caught.

## Server v0.99 (2026-11-27): the five findings of XT5 (listener unchanged, v0.221)

**Built as proposed and approved** (after XT5 1982–2024, the live checks of v0.221 / v0.98, [LIVE-TESTS.md](LIVE-TESTS.md)). Run live XT6 2025–2039 ([LIVE-TESTS.md](LIVE-TESTS.md)): each of the five fixes held.

- An expansion counts one change per listener request that changed something, as the listener's change log records it, not one per glyph (2024: the listener 23, the server 25); uncertain outcomes likewise.
- `undo_note` gives the live result: Undo took back an expansion by this tool and Redo brought it back, in one run (1990, 1991); how far one Undo goes after several glyphs is untested, so the agent reads each glyph again after an Undo. It no longer says "should".
- `_describe_matrix`: a transform that is not a plain scale or slant is described by its scale, rotation and slant, as FontLab's transform panel shows them (1992: 130 % / 140 %, 15°, 5°), through `_transform_parts`; a mirrored or collapsed matrix keeps the matrix wording. This also words the `elements` of `get_glyph_outline`.
- An `expand_transformation` refusal says "nothing was changed" once (2015, 2016, 2018, 2022).
- The edit tools' expansion offer follows a full stop (2020); one already there is not doubled.
- Tests: four stub harnesses PASS at 6125 + 58 + 121 + 2057 lines; the deployed listener copy is identical. New: `create_unicode_tests.py` 58a–58i. Changed as intended: the version lines, `server_analysis_tests.py` line 7 and 57a2 (the new description), 57a4 (`undo_note`), 57i (the phrase once), 57m and 57n (changes 31 → 4 and 20 → 2, one per request). Not mutation-tested (no guard path). Found, not changed: when a later batch of a list longer than 10 gets no reply, the earlier batches' changes are not counted by the server (since v0.98; by the code, the listener's log should still bring the reminder, rule 2; not tested).

## Listener v0.221 / server v0.98 (2026-11-27): `expand_transformation`

**Built as proposed and approved** (the user's design of 2026-11-26/27, [DECISIONS.md](DECISIONS.md); research XT–XT4 1952–1981, [topics/transforms-and-undo.md](topics/transforms-and-undo.md)). Run live XT5 1982–2024 ([LIVE-TESTS.md](LIVE-TESTS.md)).

- Listener: new POST `/glyph/expand` (`{"glyphs": [{"name", "shapes"?: [{"index", "matrix"}]}], "preview"}`, 10 glyphs per request). Every glyph is checked before any change; one refused glyph refuses the request: a component as the target, a scaled, rotated or mirrored component beside, a Power Brush or other composite shape anywhere (F1), `autoLayer` on, a transform that differs from the one sent (read since), contours that cannot be located. The expected nodes are the old ones mapped by the transform and rounded to whole units (rule B; a half-way node accepted either way, `half_cases`); a preview returns them with the largest rounding shift and the rounded nodes and changes nothing. A write checks each glyph again right before its own change, makes ONE `shape.applyTransform()` per shape, verifies node by node (the transform the identity; every other contour, shape, component source, the width, `autoLayer` and the glyph count unchanged), and stops at the first glyph that is not verified. The change mark of this kind is recursive (`_MARK_RECURSIVE`: `notifyChangesApplied(title, <glyph>, True)`); every other kind keeps the standard mark, its call text unchanged. The change log and the OUTPUT panel know the route.
- Server: new tool `expand_transformation(glyphs, preview, confirmed_large_write)`, the 29th. A preview returns each shape's old transform and its description, the new nodes, the rounding report and `apply_with`; its instruction asks for the person's yes in chat with three facts (what becomes permanent, the largest rounding shift, how to take it back). More than 30 glyphs need `confirmed_large_write`; a longer list goes in batches of 10, every batch checked by preview before the first change. `undo_note` says "should" until the live Undo check. Case 1: a `shape_transform` refusal of `move_nodes`, `add_contours` or `remove_contours` ends with an offer of the tool. Case 3: `get_glyph_outline` adds `transform_notes` when a plain shape's whole transform is small (each scale axis 80–120 %, a rotation and a slant each at most 15°, or an offset alone of at most 10 % of the em); mirrored shapes and components are skipped.
- Two deviations from the proposal: the server reads the units per em through `/font/current`, only when an offset alone needs judging, instead of a new field in the outline reply (the reader stays untouched); the change log holds one entry per listener request of up to 10 glyphs, not one per glyph.
- Tests: four stub harnesses PASS at 6125 + 58 + 121 + 2037 lines; the deployed listener copy is identical. New: `stub_listener_tests.py` 3060–3079a (the request's form, previews, writes, every refusal, rounding as FontLab rounds, a half-way node, side effects, a changed next glyph, the OUTPUT line, the change log's verdict, a static scan); `create_unicode_tests.py` 57a–57v (preview and write, the approval above 30, batches, a failed batch, the case-1 offer, the case-3 thresholds, the notes, the description). Writing them found two bugs, fixed before the build was finished: a call that changed only the transform reported `changed: false` (the glyph would have stayed unmarked); a scaled component named as the target got the refusal meant for a component beside. Three older lines changed as intended: 1666 (`expand` among the full guard kinds), 20e / 22r / 23b (29 tools). Mutation-tested: 25 mutations, 23 caught; the 2 survivors are equivalent (a mirrored matrix fails the scale or rotation check anyway; in the fakes a component's contours are its source's, so the other-contours check sees a changed source).

## Listener v0.220 (2026-11-26): research probe, where the change mark records (server unchanged, v0.97)

**Built as proposed and approved** (Undo research, after XT3: the standard mark recorded a history state on the glyph only).

- Listener: `/debug/tryexpand` takes `&mark=recursive` or `&mark=shape`. The sync runs as always; then, in place of the standard mark, ONE `flItems.notifyChangesApplied("Glyphbridge expand", <glyph>, True)` or ONE `notifyChangesApplied("Glyphbridge expand", <the expanded shape, taken again after the sync>, False)`, only after a confirmed expansion and a confirmed sync; `variant_mark` gives the call, its result and the glyph's `hasChanges`. Any other value is refused before the call is counted.
- Tests: four stub harnesses PASS at 6074 + 58 + 121 + 1991 lines; the deployed listener copy is identical. New: `stub_listener_tests.py` 3040a–3048a (the refusals, each variant's object and flag, no mark without a confirmed expansion or sync, a raising mark, no change). 2331a's scan of the edit-probe source lists one more `getattr(mod, "flItems", None)`. Mutation-tested: 7 mutations, all caught; the 18 of 0.218 and 0.219 still caught.
- Run live XT4 1971–1981 ([LIVE-TESTS.md](LIVE-TESTS.md), [topics/transforms-and-undo.md](topics/transforms-and-undo.md)): with `mark=recursive` Edit > Undo reversed an API expansion and Redo restored it; `mark=shape` let Undo restore the transform without the nodes, damaging the outline; FontLab rounds expanded nodes to whole units, in the GUI too.

## Listener v0.219 (2026-11-26): research probes, FontLab's history values and an edit bracket (server unchanged, v0.97)

**Built as proposed and approved** (Undo research, after XT2: Edit > Undo listed "Undo Glyphbridge Expand" and reversed nothing).

- Listener: new `/debug/tryhistory?name=xt…&shape=I&go=yes` reads, on the glyph, its active layer and shape I, `hasHistoryStates`, `currentHistoryState()`, `initialHistoryState()`, `historyStates(True)` and `historyStates(False)`, each once; nothing is changed; a Power Brush shape in the glyph is refused (F1); exactly one font open, 10 per listener run. A value is reported as it is when it is plain, a real list or tuple by type, length and first three items, anything else by type only. `/debug/tryexpand` takes `&history=yes` (the same reads before, after and after the sync) and `&bracket=yes` (ONE `flItems.notifyEditActionStarted()` before the expansion, ONE `notifyEditActionFinished()` after it, Finished also when the expansion raised, nothing else after a failed Started). Never called: `restoreHistoryState`, `clearAboveHistory`, `checkInitHistoryState`, `requestCheckHistoryInitIndex`.
- Tests: four stub harnesses PASS at 6059 + 58 + 121 + 1991 lines; the deployed listener copy is identical. New: 3020–3032 (the refusals and gates, each kind of value, the bracket's order, Finished after a raising expansion, a raising Started or Finished, no `flItems`, a static scan). 2331a lists the two new `getattr` calls. Mutation-tested: 9 mutations, all caught.
- Run live XT3 1964–1970 ([LIVE-TESTS.md](LIVE-TESTS.md)): a GUI edit records a state on the shape, an API edit none, also inside the bracket; the standard mark records on the glyph only.

## Listener v0.218 (2026-11-26): research probe, expanding an element transform (server unchanged, v0.97)

**Built as proposed and approved** (the user's question of 2026-11-26: can Glyphbridge do Element > Expand Transformation?).

- Listener: new `/debug/tryexpand?name=xt…&shape=I&how=noarg|own&go=yes` makes ONE `shape.applyTransform()` (`noarg`) or `shape.applyTransform(<the shape's own transform>)` (`own`) on plain shape I that carries a transform; refused with nothing touched for a Power Brush shape anywhere, a component or identity target, `autoLayer` on, or contours that cannot be located. Glyph names start with `xt` and a digit; exactly one font open; 6 per listener run, counted before anything is read. The reply classifies the outcome (`expanded`, `nodes mapped, matrix kept`, `matrix doubled, nodes kept`, `unchanged`, `other`) with deviations, and checks the drawn outline, FontLab's ink boxes and sidebearings, every other contour, the components' sources, the width, `autoLayer` and the glyph count, after the call and again after the sync; the mark only for a confirmed expansion (title "Glyphbridge expand").
- Tests: four stub harnesses PASS at 6020 + 58 + 121 + 1991 lines; the deployed listener copy is identical. New: 3000–3016 (the refusals, each outcome, rounding, side effects, a moved ink box, the limit, a static scan). Mutation-tested: 9 mutations, all caught (an ink-box case added after one survived; writing the tests found that a change to another plain shape was not counted, fixed before the build was finished).
- Run live XT2 1958–1962 ([LIVE-TESTS.md](LIVE-TESTS.md)): `applyTransform()` expands as FontLab's GUI does (XT 1953–1957); Edit > Undo then lists the mark's title and reverses nothing.

## Server v0.97 (2026-11-26): `fonts_changed` tells same-named fonts apart (1942, 1944)

**Built as proposed and approved** (the user's choice of Option 2, 2026-11-26). Designed and mostly built by Antigravity (Gemini 4 Hydrogen Medium): it wrote the server change and the tests, then hit its usage quota; Claude Code reviewed its diff, updated six expected lines that differed only in the version number, and wrote the docs.

- Server: **`fonts_changed` changes shape for every reply**, from a list of names to a list of objects, one per changed font: `{"font": name}`, and for a name that two or more of the listener's font keys carry, also `same_name`, `first_change`, `last_change` and `in_front` (listener 0.217 or newer), with `fonts_changed_note`. Log groups are merged by font key and name (`_fonts_changed_rows`), so one font changed by two clients is listed once; a group without a usable key falls back to merging by name, as before. The times cover this package's part of the log, unlike `changes_by_font`, where they cover the time since the listener started; the description says so. Known limit: the times are compared as `HH:MM:SS` text, so a package that crosses midnight can give the wrong first or last time. The listener is unchanged.
- Tests: four stub harnesses PASS at 5963 + 58 + 121 + 1991 lines. New: `create_unicode_tests.py` 51z1–51z5 (two same-named fonts, unique names as the control, one font changed by two clients, groups without a usable key, the description). The eight 51c–51o lines now show `fonts_changed` as objects; every other changed line differs only in its version number. Run live FC 1945–1951 ([LIVE-TESTS.md](LIVE-TESTS.md)): every prediction held.

## Listener v0.217 / server v0.96 (2026-11-26): the two findings of AG2 (1927, 1931)

**Built as proposed and approved** (the user's decision of 2026-11-26: both fixes in one build, after a check that neither depends on the other; queued until Antigravity's first contribution).

- Listener: one shared reader, `_read_all_groups`, makes the ONE `getAllGroups()` call for every reader of FontLab's class list and reads `None` (FontLab's ".../Nothing", a font without any group: GL 1531, AG2 1927) as an empty list. Before, two readers (`_kge_class_list` for group rename and removal, `_trysetkern_group_names` for class sides and the kerning probes) already did so, and two did not: `get_kerning_groups` (`_kgr_from_class_list`) now runs its cross-check (`cross_check` "done", `group_count` 0) instead of "failed: … returned a NoneType", and a group that the master's groups hold but the class list lacks is unconfirmed with a mismatch; `get_kerning` (`_kern_group_names`) now says a glyph's stale class id is one "FontLab's class list does not contain" instead of "the class names could not be read".
- Listener: each running total of the change log keeps the time of its `first` and `last` change, and `POST /changes` gives `current_font_key`, the log's key of the font in front (one read of the current package's `fgId`, the read the log already makes after each write; the path hash when that fails; null with no font open). `_change_key` is shared by both.
- Server: when two or more of the listener's font keys carry the same font name (AG2 1931: a closed unsaved "Unnamed Regular" and a new one), their rows in `fontlab_status`' `changes_by_font` get `same_name`, `first_change`, `last_change` and `in_front`, and those in `finish_changes`' `other_changes` get `same_name` and `in_front` (their `from` / `until` are the times); each note adds one sentence. A total without a key is not counted; rows of a unique name are unchanged; with listener 0.216 or older only `same_name` comes. Whether a font not in front is still open is not checked. Both tool descriptions say so.
- Tests: four stub harnesses PASS at 5963 + 58 + 121 + 1985 lines; the deployed listener copy is identical. New: `stub_listener_tests.py` 1448b (`get_kerning`, class list `None`), 2624c–2624e (`get_kerning_groups`: no group, glyph and all-groups reads; groups in the master but `None` in the class list); the static scans 2631, 2777 and 2851 now include the shared reader, their results unchanged; `create_unicode_tests.py` 51y–51y8 (the totals' fields and `current_font_key`; two same-named rows, unique names as the control, the font in front unknown, an older listener, a total without a key, `other_changes` with and without a shared name, the descriptions). Every other expected line changed only in its version number.

## Listener v0.216 / server v0.95 (2026-11-26): the two findings of MS (1870, 1871)

**Built as proposed and approved** (the user's choice A for 1871, built together with 1870).

- Listener: `move_nodes` refuses a component's contour on its own path, before the stale-request checks, as `remove_contours` does: "the request names a contour of a component, nothing was moved: …", without the read-again hint (MS 1870 got the stale-request opening and "Read the glyph again"). The shared sentence of both tools now ends "edit the source glyph '<name>' instead". `add_contours` names in `shape`, on every confirmed add, the shape that received the contours: 0 on a glyph of one plain shape, the only or named plain shape, or the index of the new plain shape on a glyph of components only (MS 1871 gave `shape` only when it was passed); a refusal keeps `shape` only as an echo of the request.
- Server: `add_contours` passes the listener's `shape` on in every case, a glyph of one plain shape included (a bool or a non-integer is dropped); its description says that the reply's `shape` names the shape that received the contours.
- Tests: four stub harnesses PASS at 5957 + 58 + 121 + 1975 lines; the deployed listener copy is identical. New: `stub_listener_tests.py` 3008a–3008i (a component's contour beside a stale `from`, two components' contours, a stale `from` alone, `shape` on one plain shape, a refusal without `shape`, one plain shape between two components, an unconfirmed add without `shape`); `create_unicode_tests.py` 56a–56h. Changed: the version lines; 3001e, 3001f, 3003c (the wording); 3002a, 3002c, 3002e, 3002n (`shape` in the reply). Mutation run: 10 of 10 caught. Run live MS2 1896–1906: every prediction about the fix held; one read prediction failed (1901, FontLab's ink-box lag) ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.215 / server v0.94 (2026-11-26): several shapes in `move_nodes`, `add_contours` and `remove_contours`

**Built as proposed and approved** (P2.2; the user's design of 2026-11-25 and 2026-11-26, one question at a time, [DECISIONS.md](DECISIONS.md); research ED8–ED10 1807–1856).

- Listener: the shared case table `_EDIT_ACCEPTS` has a new case `component_transform`; `several_shapes` now means any mix of plain shapes without a transform and components moved by an offset (at least one plain shape), `component` a glyph of components only. The three edit tools handle `several_shapes`; `add_contours` also `component`. On such a glyph `_edit_plan` reads every shape's `contoursCount` and checks each plain shape's own `getContours()` against its slice of the outline, node by node, before anything is touched; edits go through the plain shape's own contour objects. A component's contour is refused (`move_nodes`, `remove_contours`, before the question). `add_contours` takes `"shape"` (required with two or more plain shapes), adds last within the shape (`new_contour_indices`), and on a glyph of components only builds ONE new plain shape (`flShape()`, `shapeData.addContour`, one `layer.addShape`). `remove_contours` may empty a plain shape (`shapes_emptied`), which must be gone after the sync. After every such edit `_edit_after_check` compares every element (kind, source, source layer, matrix) and contour count with what the edit should leave, and every component's source outline (`other_shapes_unchanged`, `sources_unchanged`); "after", "before" and "expected_after" show components at their offsets. Refusals name the shape (`shape 2 of the glyph carries an element transform`); a layer whose component count disagrees with its shapes is reported as unreadable. A glyph of one plain shape takes the code path of 0.214 unchanged.
- Server: `add_contours` takes `shape` (sent only when given; needs listener 0.215, refused before sending otherwise); `new_contour_indices` comes from the listener when it sends them; replies of a glyph of several shapes carry `edit_case`, `shape`, `shapes_emptied`, `other_shapes_unchanged`, `sources_unchanged` and `several_shapes_note`. The three descriptions explain the numbering, `shape`, the components-only case and the remaining refusals. `get_glyph_outline`'s lag note (`outline_lag_note`, `computed_from_nodes`) also stands behind a component moved by an offset and in step with its source (ED10 1854).
- Tests: four stub harnesses PASS at 5948 + 58 + 121 + 1965 lines; the deployed listener copy is identical. New: `stub_listener_tests.py` 3001a–3007 (each tool on a plain shape before and after a component, two plain shapes, a plain shape of two contours, components only; a component's contour refused; `shape` named, missing, on a component, out of range; an emptied shape gone or left; the refusals of a scaled component, a moved plain shape, a Power Brush shape beside, a lone scaled component; disagreeing counts and reads; a side effect on the source or the component; static scans), the grid with the case `component_transform`; `create_unicode_tests.py` 55a–55t. Changed: the version lines; 2335b/c/g, 2910a/b, 2916c/d, 2918, 2966c, 2967b/c, the grid, 2971 (these glyphs are now edited, not refused), 37zl, 52zc, 54zd, 54zg (descriptions). Mutation run: 22 of 22 caught. Not run live yet.

## Listener v0.214 (2026-11-26): research probe, a new plain shape beside existing shapes (server unchanged, v0.93)

**Built as proposed and approved** (P2.2, design question 5 of several shapes in the edit tools: `add_contours` on a glyph that holds only components; the user's choice "research first", 2026-11-25).

- Listener: `/debug/tryedit` takes `stage=addshape`. It builds the fixed square (600, 600)–(650, 650) detached in a new `flShape()` (`shapeData.addContour`, as `stage=replace` builds), then ONE `layer.addShape(new_shape)`, on a glyph that already holds shapes, each a component moved by an offset only or a plain shape without a transform (design question 3: only what was seen live); an empty glyph is refused (`draw_path`'s job), and a Power Brush or other composite shape anywhere refuses (F1). `contour=`, `kind=`, `refresh=` and `shape=` are refused. Verified when: one shape more, last in `layer.shapes`, plain, identity, holding exactly the square (`new_shape_ok`); every earlier element's kind, source, source layer, matrix and contour count unchanged (`other_shapes_unchanged`); every component's source unchanged (`sources_unchanged`); the glyph count unchanged; the outline the old contours, then the square. A shape that was not added is a failed edit, not a side effect. Synced and marked as every stage. The other stages are unchanged.
- Tests: four stub harnesses PASS at 5891 + 58 + 121 + 1942 lines; the deployed listener copy is identical. New: `stub_listener_tests.py` 2990a–2998a (the argument refusals; a glyph of one component, a plain shape and a component, two plain shapes; the refusals of a scaled and a rotated component, a plain shape with a transform, a Power Brush shape, an empty glyph, an unreadable `isComposite`, disagreeing counts, a tuple; `addShape` raising, adding nothing, adding first, giving the shape an offset, moving the source; the square not built; the call limit; spies; the one `addShape` call statement). Changed: the version lines and 2311c (the stage list in the refusal). Mutation run: 12 of 12 caught. Run live ED10 1840–1856: every probe prediction held; one read prediction failed (1854, FontLab's sidebearing lag) ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.213 (2026-11-25): research probe, editing one shape among several (server unchanged, v0.93)

**Built as proposed and approved** (P2.2, several shapes per glyph, the user's choice of 2026-11-25 after RX5; names only 1807, `/debug/classdir`: `flShape` lists `contours`, `getContours()`, `contoursCount`).

- Listener: `/debug/tryedit` takes `&shape=I` (0–19) with `stage=movenode`, `addcontour` or `removecontour`. The glyph may hold several shapes: shape I must be plain (`isComponent` and `isComposite` False) with an identity transform; every other shape must be a component or a plain shape; a Power Brush or other composite shape anywhere refuses (F1). Shape I's contours are found two ways that must agree node by node before anything is touched: `shapes[I].getContours()` (the one new call) and the slice of `layer.getContours()` given by the earlier shapes' `contoursCount`. The edit uses a contour of the first, so a component's contours, which may be its source glyph's own, are never taken. The reply adds `elements_before` / `elements_after`, `contour_counts_before` / `_after` / `_expected`, `shape_contours_offset`, `other_shapes_unchanged` and `sources_unchanged`; any change outside shape I is `side_effect_detected`. `refresh=` is refused with `shape=`. Without `shape=` the probe is unchanged (the harness output of every earlier probe test is identical). `_contour_rows` split out of `_tl_contours`, unchanged.
- Tests: four stub harnesses PASS at 5844 + 58 + 121 + 1942 lines; the deployed listener copy is identical. New: `stub_listener_tests.py` 2980a–2989a (the argument refusals; each stage on a plain shape before and after a component, and on the second of two plain shapes; the refusals of a component as shape I, a Power Brush shape beside, a transform, an index out of range, disagreeing reads, an unreadable `isComposite`; an edit that also moves the source, moves the component, lands in the component or lands first; the call limit; spies; the `getContours()` call sites). Changed: the version lines only. Mutation run: 12 of 12 caught (the offset, the comparison of the two reads, the Power Brush, component and transform checks, the source and element comparisons, the place of an added contour, the layer's contour objects used, the side-effect sum, `refresh=` with `shape=`, the route's dispatch). Run live ED8 1807–1832 and ED9 1833–1839: every probe prediction held ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.212 / server v0.93 (2026-11-25): the several-shapes refusal names the components

**Built as proposed and approved** (proposed 2026-11-25 from RX4 1791, where a plain shape beside a component was refused as "2 shapes" without naming the component, [LIVE-TESTS.md](LIVE-TESTS.md)).

- Listener: the several-shapes refusal of `move_nodes`, `add_contours` and `remove_contours` (`_edit_case_check`, shared) says how many of the shapes are components, from the count the glyph's state already holds (`_layer_component_shapes`; no new FontLab call): "the glyph has 2 shapes, 1 of them a component; …", "3 shapes, 2 of them components", or "(whether any of them is a component could not be read)"; with no component the text is unchanged. The listener's reply also gives `component_shapes` (whole number, 0 included) beside `shapes` when the count was read; the server's refusal shows the text only. The case table `_EDIT_ACCEPTS` is unchanged: nothing is lifted.
- Server: the three tools' descriptions add "(a component placed beside a shape makes it a glyph with several shapes; the refusal then says how many of the shapes are components)". No logic change, no newer listener needed.
- Tests: four stub harnesses PASS at 5762 + 58 + 121 + 1942 lines; the deployed listener copy is identical. New: `stub_listener_tests.py` 2971a1–2971c4 (each tool with a plain shape and 1 component, 2 components, an unreadable `isComponent`, and two plain shapes), 2971d (`_several_shapes_text`), 2971e (spies); `create_unicode_tests.py` 54zg (the three descriptions). Changed: the version lines only. Mutation run: 6 of 6 caught (the clause dropped, a wrong count, the singular as plural, an unreadable count as 0, `component_shapes` missing, one description unchanged). Run live RX5 1796–1806: every prediction held ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Listener v0.211 / server v0.92 (2026-11-25): RX's wording findings, shorter questions

**Built as proposed and approved** (proposed 2026-11-25 from the wording findings of RX 1728–1752 and the user's request for shorter questions, [LIVE-TESTS.md](LIVE-TESTS.md)).

- Listener: the last line of every Glyphbridge question (`_ask_yes_no`: `delete_glyph`, `remove_contours`, `remove_kerning_group`) is now "If you don't answer, nothing will be {outcome}."; the countdown on the No button already shows the time. The probe `/debug/trydialogtimeout` keeps its own text. Every "does not match the glyph" refusal of `remove_contours` (contour count, node count, start, missing index; before or after the Yes) and of `move_nodes` (a stale `from`, a missing contour or node) ends once with "Read the glyph again with get_glyph_outline." (`_READ_AGAIN_HINT`); the contour-count problem no longer carries its own copy of the hint.
- Server: `removed_contours` gives each removed contour its index from before the removal (`_removed_view`; success and unconfirmed replies; RX 1733 showed contour 1 as `"index": 0`); the description says so. When every contour went, the `note` no longer speaks of remaining contours: "The contours were removed after the person's Yes in FontLab. The advance width is unchanged." (RX 1750). `remove_contours` still needs listener 0.210.
- Tests: four stub harnesses PASS at 5746 + 58 + 121 + 1941 lines; the deployed listener copy is identical. New: `stub_listener_tests.py` 2883a–2883b (each product dialog's last line, found by a scan of the three calls), 2334h (the hint in `move_nodes`), 2966d (the hint at the end, once, in seven `remove_contours` refusals, and not in `problems`); `create_unicode_tests.py` 54d2–54d5 (the empty-glyph note, kept indexes for contours 2 and 0 of 3, `_removed_view` when the counts differ). Changed: 1531, 2883 (the dialog's last line), 2334a–2334f, 2965a–2966b (the hint), 54b, 54k (the kept index) and the version lines. Mutation run: 6 of 6 caught (the hint dropped after the Yes and in `move_nodes`, a fixed outcome word, the index not kept, the empty-glyph note never used, the count check dropped). Run live RX3 1753–1772, every prediction held; the hint in `move_nodes` and `countdown_error` not run live.
- New limit (stub-tested path, never seen live): if the countdown cannot be set up (`countdown_error`), the question shows its time nowhere, since the text no longer names it; it still closes on time.

## Listener v0.210 / server v0.91 (2026-11-25): `remove_contours`, the third edit tool

**Built as proposed and approved** (the user's design of 2026-11-25, one question at a time, [DECISIONS.md](DECISIONS.md); research ED5 1694–1703, ED6 1704–1712, ED7 1713–1719).

- Server: tool `remove_contours(name, expected_contours, contours)` (28 tools). `contours`: one `{index, node_count, start: {x, y}}` per contour to remove, checked before sending (whole numbers, an index below `expected_contours`, no contour twice). Waits 55 s for the FontLab question, as `delete_glyph`. A No, no answer (`not_answered_in_time`) or no dialog is an error saying nothing changed. On success: `contours_removed`, `contours_now`, `glyph_empty`, `removed_contours` (in `get_glyph_outline`'s form), sidebearings computed from the re-read nodes with FontLab's values apart while contours remain, `empty_note` when none remain, its own `undo_note`. Refuses a listener older than 0.210. `add_contours`' unconfirmed-result instruction, `undo_note` and description no longer say that no tool removes a contour; the outline lag texts name `remove_contours`.
- Listener: POST `/glyph/contours/remove`. The cases of `add_contours` through `_EDIT_ACCEPTS` (a new row); every entry must match its contour (node count, node 0 at `start`) and the glyph its `expected_contours`, before the question and again after the Yes; then `shape.shapeData.removeContour` per contour, highest index first, each through its own object. Verified when the other contours are unchanged and in order and the layer reads 1 shape after the sync, or 0 when every contour went. The question (`_ask_yes_no`, "Glyphbridge: Confirm Contour Removal") names the client, the font, the glyph and each contour, says when the glyph will be empty and that Edit > Undo cannot bring them back. Marked as "Glyphbridge remove contours"; a full guard kind; in the change log and the OUTPUT panel ("remove contours"). The font clause of the delete question moved unchanged into `_request_font_place`. The two comments of 0.208 about the empty shape corrected.
- Tests: four stub harnesses PASS at 5737 + 58 + 121 + 1937 lines; the deployed listener copy is identical. New: `stub_listener_tests.py` 2960–2970 (the route, a removal of the first, the last and every contour, an empty shape left, every dialog outcome, stale entries, an edit while the question is open, the cases, failures, an extra shape, the scans, the OUTPUT lines and change verdicts) and the grid row; `create_unicode_tests.py` part 54. Changed: 1666, 2918 (its scan now ends at the new section), 52k, 52l, 53h2, the tool counts and the version lines. Mutation run: 11 of 11 caught after one test was added (2968e, an extra empty shape). Not run live yet.

## Listener v0.209 (2026-11-25, server unchanged at v0.90): the edit probe reads the layer after its sync, and can skip the mark

**Built as proposed and approved** (the user's choice 1 of 2026-11-25: a probe before the design of `remove_contours`; found in ED6 1707–1712: the empty shape left by removing the last contour read 1 shape in the probe's `state_after` and 0 at the next request, 0.18 s later, with no read in between).

- Listener: `/debug/tryedit` reads the modern layer's state once more at the very end, after `_guard_mark` (the sync, then the changed mark): `state_after_sync`, with `synced_before_read` saying whether `_guard_mark` ran. `&mark=no` skips only the changed mark (the sync still runs), so `state_after_sync` is then the state after the sync alone; any other value of `mark` is refused before the call is counted. Every stage; nothing else changed.
- Tests: four stub harnesses PASS at 5672 + 58 + 121 + 1902 lines; the deployed listener copy is identical. New: `stub_listener_tests.py` 2950–2956 (the `mark` refusals; a node move with and without the mark; the last contour removed with a fake sync that drops empty shapes, with and without the mark, and with a sync that keeps it; one of two contours as a control; no change, so no sync; an early refusal; the spies); the fake `Update` can drop empty shapes (`sync_drops_empty`). Changed: the version lines only. Mutation run: 4 of 4 caught (the read moved before the sync, `mark=no` ignored, any `mark` value accepted, `synced_before_read` always true). Run live ED7 1713–1719 ([LIVE-TESTS.md](LIVE-TESTS.md)): the sync removes the empty shape.

## Listener v0.208 (2026-11-25, server unchanged at v0.90): removing an empty shape in the edit probe

**Built as proposed and approved** (the user's choice C of 2026-11-25 for a call that would remove every contour: remove the empty shape too, so the glyph is truly empty; research before the design: ED5 1699 left one empty shape, which ED7 later showed lasts only until the sync).

- Listener: `/debug/tryedit?stage=removeshape&name=edp…&go=yes` calls `layer.removeShape(shape, False)` on the glyph's one plain shape, only when it is empty (`layer.getContours()` gives 0 contours and the layer reads 0 nodes); otherwise refused with nothing touched. `contour`, `kind` and `refresh` are refused with this stage. The reply adds `shapes_before` / `shapes_after`; `changed` follows the shape count (0 contours before and after compare equal); `side_effect_detected` expects 0 shapes after this stage. The same gate, 8-call limit, sync and mark as the other stages. `removeShape` was proven on components only (RM 1241–1245).
- Tests: four stub harnesses PASS at 5658 + 58 + 121 + 1902 lines; the deployed listener copy is identical. New: `stub_listener_tests.py` 2940–2944 (refusals, the removal with and without a confirmed sync, non-empty shapes, a contour with no node, an unreadable or disagreeing node count, `removeShape` raising or doing nothing) and 2319c (the static scan: `removeShape` only as one call statement, in this stage's branch; it left the probe's forbidden list). Changed: 2311c, 2319b, 2331a (the route line) and the version lines. Mutation run: 4 of 5 caught (the contour check, the side-effect expectation, `changed` from the shape count, the `contour` refusal); the fifth, dropping the node check, survived because it cannot be reached: the outline read before it already refuses a node count that is unreadable or disagrees with the nodes read. Run live ED6 1709, 1712 ([LIVE-TESTS.md](LIVE-TESTS.md)): both refused, "0 shapes": the sync had already removed the shape (ED7), so the stage never removed one.

## Server v0.90 (2026-11-25, listener unchanged at v0.207): three wording fixes found in AD and AD2

**Built as proposed and approved** (the user's choices of 2026-11-25, one question at a time; found in AD 1666, 1675, 1676, 1678 and AD2 1684).

- Server: one refusal rule, `_refusal(name, phrase, reason)`: a glyph edit that changed nothing says "nothing was added / moved / changed" once, at the front; the phrase is taken out of the listener's reason at its end (": …") and in its middle (", …: "). Used by `add_contours`, `move_nodes` and the component tools (`_comp_refusal` now calls it). Before, `add_contours` (1678, 1684) and `move_nodes` (test 37l) said it twice. The listener's OUTPUT line is unchanged.
- Server: the `add_contours` reply's `contour_sizes` is renamed `new_contour_sizes`: it lists the new contours only, beside `new_contour_indices` (1666, 1675). `draw_path` and `draw_polygon` keep `contour_sizes`.
- Server: `get_glyph_outline`, when a modern-layer read without element transforms is `unverified` because its exact box disagrees with FontLab's left sidebearing or ink width (1676), adds `computed_from_nodes` (left, right, ink width from the nodes and FontLab's advance width), `outline_lag_note` (the top-level values are FontLab's own and may lag after an API edit) and an `agent_instruction` (mention it only when the numbers matter to the person's task, plain words, no refresh steps). The status and the top-level fields are unchanged. The tool description says so.
- Tests: four stub harnesses PASS at 5630 + 58 + 121 + 1902 lines; the deployed listener copy is identical. Changed: 37l, 37m, 52e, 52i, 52j and the version lines; new: `create_unicode_tests.py` part 53 (53a–53o). Mutation run: 4 of 5 caught (the identity check, the margin check, the middle and the end strip); the fifth, dropping the `ink_bbox_exact` condition, survived because it is equivalent: the box is compared with the margins only when it is exact. Run live WX 1686–1693 ([LIVE-TESTS.md](LIVE-TESTS.md)); the component tools' refusal wording is stub-tested only.

## Listener v0.207 / server v0.89 (2026-11-24): `add_contours`, and the edit tools' cases in one table

**Built as proposed and approved** (the user's design of 2026-11-24, [DECISIONS.md](DECISIONS.md); research ED2, ED3, ED4 1657–1664).

- Server: tool `add_contours(name, expected_contours, contours)` (27 tools). `contours` in `draw_path`'s form; `expected_contours` must equal the glyph's contour count, else nothing changes. On success: `new_contour_indices`, `contours_now`, sidebearings computed from the re-read nodes with FontLab's own values apart (`fontlab_sidebearings`, `fontlab_sidebearings_current`, `person_note` when they lag), an `undo_note` of its own, the open-contour instruction when one is open. Refused before sending: a bad `expected_contours` or contour list, a listener older than 0.207. `_add_undo_note` takes the note to use.
- Listener: POST `/glyph/contours/add`. One plain shape, identity transform, no component, no Power Brush; an empty glyph is refused with a pointer to `draw_path`; at most 2,000 nodes in the whole glyph after the add. Every new contour is built and checked detached first (positions, kinds, smooth flags, closed); then `shape.shapeData.addContour`; the re-read must show every old node unchanged and the new contours last. Marked as "Glyphbridge add contours"; a full guard kind; in the change log and the OUTPUT panel ("add contours").
- Listener: `_EDIT_ACCEPTS`, a table of six edit tools against six cases (empty, one plain shape, several shapes, component, composite, shape transform), the register in code ([topics/refusals.md](topics/refusals.md)). `move_nodes` and `add_contours` check through `_edit_case_check`; an unreadable `isComponent` / `isComposite` is reported as unreadable, never as a component or a Power Brush shape. `move_nodes`' refusals for a Power Brush shape, a component, an empty glyph and a counted component are reworded; its behaviour is unchanged. `/glyph/path`'s contour parsing moved, unchanged, into `_route_path_contours`, shared with the new route. `_move_shape_identity` removed (now in the shared check).
- Tests: four stub harnesses PASS at 5630 + 58 + 121 + 1884 lines; the deployed listener copy is identical. New: `stub_listener_tests.py` 2910–2920 (the route, refusals, failures, scans, the OUTPUT line, the change-log verdict) and the grid: every tool in the table against every case, no departure; `create_unicode_tests.py` part 52. Changed: 2335a, b, d, f, g, 2338a, 1666, 2482. Mutation run: 15 of 15 caught after two tests were added (the detached closed check, the one-shape check after the add). Not run live yet.

## Listener v0.206 (2026-11-24): curved and open contours in the edit probe

**Built as proposed and approved** (the user's choice B of 2026-11-24: research by probe before the add-contour tool).

- Listener: `/debug/tryedit?stage=addcontour` takes `&kind=square|cubic|open`; `square` (the default) is unchanged; `cubic` is a closed circle of 4 smooth nodes around (700, 300), radius 100; `open` is the open arch of test 583. Each is built and checked detached by `draw_path`'s builder before it is added. `kind` with another stage, or an unknown kind, is refused before the call is counted.
- Tests: four stub harnesses PASS at 5561 + 58 + 121 + 1850 lines at the build; new `stub_listener_tests.py` cases, numbered 2930–2937 since 0.207. Mutation run: 5 of 5 caught. Run live ED4 1657–1664 ([LIVE-TESTS.md](LIVE-TESTS.md)).

## Server v0.88 (2026-11-24, listener unchanged at v0.205): a full stop before the font note

**Built as proposed and approved** (found in WF 1646).

- Server: `_with_font` adds the `font_note` to a refusal's text after `. ` when the text does not already end with `.`, `!` or `?`, and after one space when it does; trailing spaces of the text are dropped. Before, a plain space ran the two together ("… get_glyph_outline) 2 fonts are open …"). This applies to every tool.
- Tests: four stub harnesses PASS at 5536 + 58 + 121 + 1850 lines; the deployed listener copy is identical. Changed: 22o, 22w, 22y; new: 22w4 (a refusal that already ends with a full stop keeps one space, no ".."). Mutation run: the plain space failed 22o, 22w and 22y; always adding `. ` failed 22w4 (it passed the suite before 22w4 was added); the control passed. Run live FN 1648–1649 ([LIVE-TESTS.md](LIVE-TESTS.md)); the already-punctuated branch is stub-tested only.

## Listener v0.205 / server v0.87 (2026-11-24): two wording fixes

**Built as proposed and approved** (P2.7 candidates found in 1363 and 43h).

- Server: the list form's underscore refusal (`_COMP_UNDERSCORE_NOTE`) no longer advises the single form "into an empty glyph" (the single form places beside existing content since 0.186); it says the single form was seen live into an empty glyph, not yet beside existing content. `remove_component`'s refusal goes through `_comp_refusal`, so it says "nothing was changed" once (it said it twice).
- Listener: the same advice in the list refusal of POST `/glyph/component`, reached only by direct callers (the server refuses first).
- Tests: four stub harnesses PASS at 5536 + 58 + 121 + 1849 lines; the deployed listener copy is identical. Changed: 2466a–e, 40a–e, 43h; 45g now checks that `remove_component` uses `_comp_refusal` (it checked that it did not). Mutation run: putting the double wording back failed 43h and 45g; the control passed. Run live WF 1641–1647 ([LIVE-TESTS.md](LIVE-TESTS.md)); not run: an underscore name placed with the single form beside existing content.

## Server v0.86 (2026-11-24): `changes_by_font` always answers

**Built as proposed and approved** (the user's choice B of 2026-11-24; settles the watch point "`changes_by_font` absent: empty log or unreadable?", CL 1618). The listener stays at 0.204.

- Server: `fontlab_status` (listener 0.204 or newer) always carries `changes_by_font`, by rule 3 of the change log ("unknown is said, never zero"): the rows as before; `[]` when the listener's totals are empty, with a note naming the listener's start and saying earlier changes are not known; `"unknown"` with the reason when `/changes` fails, its reply has no `totals` list, or no row can be read. Readable rows beside unreadable ones are shown, and the note counts the unreadable entries. The `fontlab_status` description says what `[]` and `"unknown"` mean. Before, all of these left the field out.
- Tests: four stub harnesses PASS at 5536 + 58 + 121 + 1849 lines; the deployed listener copy is identical. New: `create_unicode_tests.py` 51r2–51r9; 51v also checks the new description words. Mutation run: 10 of 10 caught, the no-change control not. Run live CB 1635–1640 ([LIVE-TESTS.md](LIVE-TESTS.md)); the `"unknown"` case is stub-tested only.

## Listener v0.204 / server v0.85 (2026-11-24): the change log, both counts

**Built as proposed and approved** ([DECISIONS.md](DECISIONS.md), 2026-11-24: both counts, through a change log; the user's three choices: 1,000 entries, one sequence number per listener run, a new server process reminds once about earlier changes).

- Listener: `_handle` logs every product write before its reply is sent (`_change_log_note`). The verdict (yes / no / unknown) comes from the route's own reply by general rules (`_change_verdict`): a refusal is no, another failure unknown; no font, a No or no answer is no; kerning entries decide by `changed` / `removed`; an explicit `changed` decides; a success flag, a glyph under another name or a created layer is yes; a before / after re-read decides; a refusal with a reason is no; anything else unknown. An entry keeps the sequence number (one per listener run), the request ID, the server-run ID, the client, the kind and target, and the font in front (package `fgId`, read once by `_notdef_font_key`, and its names), only after a write that changed or may have changed it. The last 1,000 entries are kept; each font's running total is never trimmed. The `.notdef` note, reads, and refusals without an ID are not logged. `POST /changes` `{run, since, server_run, ask_ids}` reads the log only: the entries after the bookmark grouped by font and by sender (this server process or others), entries dropped past the limit, the totals, and a verdict per asked ID. Every reply carries `X-Glyphbridge-Run`.
- Server: each write sends `X-Glyphbridge-Request-Id`, every request `X-Glyphbridge-Server-Run`; a write whose outcome is unknown keeps its ID. `finish_changes` asks `/changes` and applies the five rules: `change_record` complete / incomplete (a listener restart, also inside a package; dropped entries) / unavailable (an older listener); `counts_disagree` when the listener and the server differ (the higher count stands); `uncertain_requests_checked`; `other_changes` (another client or an earlier server process) bring a reminder on their own, with a note that they may already be saved; `fonts_changed`. Only this server's bookmark moves. The server's own count stays as the fallback. `fontlab_status` adds `changes_by_font` from the listener's totals (the bookmark untouched). Both tool descriptions say so. `MIN_LISTENER_VERSION` unchanged; the log needs listener 0.204.
- Tests: four stub harnesses PASS at 5536 + 58 + 121 + 1840 lines; the deployed listener copy is identical. New: `create_unicode_tests.py` part 51 (51a–51x, with 51j2), end to end through the real listener and its log: the verdict rules, a package, another client, a replaced server, a listener restart between and inside packages, a lost and a never-delivered write, a disagreement, the limit, an older listener, status, refused bodies. The parts before 51 see the log as "not asked". Masked in the output: the random server-run ID (20c), the run ID in header tests (1510–1532), a time of day (51j). Memory of 1,000 entries: about 500 KB (Python 3.15). Mutation run: 30 of 30 caught, the no-change control not (the first run caught 26; four test gaps were closed: 51t counted by sequence number, 51j2 and 51x added). Run live CL 1618–1634 ([LIVE-TESTS.md](LIVE-TESTS.md)); 1628 void; not tested: a font saved in between.

## Server v0.84 (2026-11-24, listener unchanged at v0.203): an empty `.notdef` in a font in progress is left alone

**Built as proposed and approved** ([DECISIONS.md](DECISIONS.md), 2026-11-24: speak only about real issues, when they matter).

- Server: `check_notdef_glyph` asks the listener to note `.notdef` (`POST /font/notdef/warn`) only for an issue: missing, or empty with the first read's `maturity.mature` true. An empty `.notdef` in a font still in progress (not mature, or unknown) gets `noted_in_output_panel: false`, no request, no version check, and the instruction "Say nothing about .notdef" from the automatic checks, or "If the person asked about .notdef, …" from `check_notdef` and `--check --notdef-warn` (`asked=True`). `create_font` no longer returns `notdef_note` or asks the agent to mention it. `get_glyph_outline(".notdef")`'s note now says an empty `.notdef` is normal while a font is in progress; `check_notdef`'s description says what is noted and when the agent speaks.
- Tests: four stub harnesses PASS at 5536 + 58 + 121 + 1756 lines. `notdef_tests.py` parts 4 and 5 revised (4b2, 4d3, 4w, 5e2 new: an early font left alone is raised once it becomes mature); section 36 of `create_unicode_tests.py` loses `notdef_note`. Mutation run: 15 of 15 caught, the no-change control not. Run live SD 1599–1617 ([LIVE-TESTS.md](LIVE-TESTS.md)): every prediction about the tools held; a font without `.notdef` not run.

## Listener v0.203 / server v0.83 (2026-11-24): self-closing dialogs, and the `.notdef` notice without a dialog

**Built as proposed and approved** (the two designs of 2026-11-21, [DECISIONS.md](DECISIONS.md)); research SC 1588–1593, CD 1594–1598. Started 2026-11-21, finished 2026-11-24 in a new session.

- Listener: the Yes/No dialogs of `/glyph/delete` and `/kerning/group/remove` close by themselves after `dialog_seconds` (10–50, default 45), counted as no answer (`not_answered`), through a single-shot `QTimer` owned by the dialog and connected to its `reject()` slot; the No button counts down ("No (44)"); the text says what happens without an answer. If the closing timer cannot be set up, no dialog is shown (`dialog_error`). An unreadable click counts as declined. Deleting `.notdef` gets its own warning text. `POST /font/notdef/warn` shows no dialog: it notes a missing or empty `.notdef` once per font as one OUTPUT line, remembered by the package `fgId`; for an empty `.notdef` the reply adds the font's maturity (all 52 letters A–Z a–z by Unicode, one of them drawn). The OUTPUT panel also logs a dialog that was not answered or not shown.
- Server: sends `dialog_seconds` 45 and waits 55 s (was 120 s); `delete_glyph` and `remove_kerning_group` need listener 0.203 (the general `MIN_LISTENER_VERSION` stays 0.82); a dialog that closed unanswered gives `not_answered_in_time`, nothing changed, and the agent asks the person before trying again. The `.notdef` instruction depends on the font's state: missing, clearly; empty in a mature font, a likely oversight; otherwise one light sentence. Nothing is noted through a listener older than 0.203. `create_font` mentions the new font's empty `.notdef` once (`notdef_note`). Every tool description and the timeout message were corrected, including `remove_kerning_group`'s "Needs listener v0.200" (now v0.203).
- Tests: four stub harnesses PASS at 5536 + 58 + 113 + 1756 lines; the deployed listener copy is identical. New cases 2882–2907 (with 2884b, 2884c, 2898b), `notdef_tests.py` rewritten (4d2 added), `create_unicode_tests.py` 50o–50zg. Mutation run: 41 of 42 caught, the no-change control not; the one left (the maturity read for a missing `.notdef`) is equivalent, since a missing `.notdef` returns before that line. Run live SD 1599–1617 ([LIVE-TESTS.md](LIVE-TESTS.md)), with server 0.84: every prediction about the tools held; a font without `.notdef` not run.

## Listener v0.202 (2026-11-21, server unchanged at v0.82): a countdown in the self-closing test dialog

**Built as proposed and approved.** Research for the countdown of the self-closing dialog design ([DECISIONS.md](DECISIONS.md), 2026-11-21); names only 1594, 1595.

- Listener: `GET /debug/trydialogtimeout` takes `countdown=yes`: a second `QTimer` owned by the dialog, repeating each second, calls a Python function that relabels the No button "No (N)" through `button(QMessageBox.No).setText`. The first label is set only once that timer is connected; no "No (0)" is shown; the closing is unchanged. A countdown that fails is reported (`countdown_error`, the first error) and the dialog still closes on time. The reply adds `countdown_ticks`, `countdown_last_label`, `countdown_label_after`. The clicked button's label is now read as the property `text` (SC 1591, 1592).
- Tests: four stub harnesses PASS at 5498 + 58 + 90 + 1740 lines; the deployed listener copy is identical. New cases 2865–2881; the fake button now has `text` as a property, as PythonQt does. Mutation run: 36 of 36 caught (two needed the new cases 2880 and 2881), the no-change control not. Run live CD 1596–1598 ([LIVE-TESTS.md](LIVE-TESTS.md)): the No button counted down visibly once a second, the dialog closed on time, and Yes and No in time counted as usual; the clicked button's label reads correctly.

## Listener v0.201 (2026-11-21, server unchanged at v0.82): gated probe for a dialog that closes itself

**Built as proposed and approved.** Research for the user's choice of 2026-11-21 (option C): a dialog that closes itself before an AI app's time limit ends the call (TO, TO2, [LIVE-TESTS.md](LIVE-TESTS.md)); names only 1588, 1589.

- Listener: `GET /debug/trydialogtimeout?how=slot|python&seconds=3..50&go=yes` ([topics/server-and-endpoints.md](topics/server-and-endpoints.md) §3): UI only, no font call. ONE test Yes/No dialog (default No) with a single-shot `QTimer` owned by the dialog; `slot` connects its `timeout()` to the dialog's `reject()`, `python` to a Python function that calls it. The reply gives the elapsed time, the dialog's result, the clicked button (or none) and, for `python`, whether the timer fired. 10 requests per listener run, counted before the dialog; a failed `connect` shows no dialog.
- Tests: four stub harnesses PASS at 5479 + 58 + 90 + 1740 lines; the deployed listener copy is identical. New cases 2853–2864 (a recording dialog and timer; a spy and a static scan for any font call). Mutation run: 20 of 20 caught, the no-change control not. Run live SC 1590–1593 ([LIVE-TESTS.md](LIVE-TESTS.md)): both forms close a waiting dialog on time; reading the clicked button's label fails (`text` is a property in PythonQt), which the product does not need.

## Listener v0.200 / server v0.82 (2026-11-20): `rename_kerning_group` and `remove_kerning_group`

**Built as proposed and approved** (the design of 2026-11-20, [DECISIONS.md](DECISIONS.md)). Research: GE0–GK 1499–1545 ([topics/kerning.md](topics/kerning.md) §18).

- Listener: `POST /kerning/group/rename` `{"group", "new_name"}` and `POST /kerning/group/remove` `{"group", "pairs"}` ([topics/server-and-endpoints.md](topics/server-and-endpoints.md)). Both match the font and master as `/kerning/pairs` and need a kerning group confirmed by `items()` and `getAllGroups()`. Rename: a new name of any group or class refused, a glyph's name allowed (`same_name_glyph`); ONE `groups.rename`; `renamed` only when the re-read shows the old name gone and the same members and side under the new name, both sizes unchanged; `id_before` / `id_after`. Remove: a Yes/No dialog in FontLab (default No) naming the group, its side, members (8 shown) and what happens to its kerning; ONE `groups.remove(group)` or `remove(group, True)`; `removed` when the group left both sources and the container shrank by one; the table's size before and after. After a change: the mark through a member glyph (`Glyphbridge kerning group`), ONE `notifyPackageContentUpdated(<package fgId>)`, and `fontlab_caught_up` (one member's `kerningLeft` / `kerningRight` against the new id or 0). `getAllGroups()` returning None counts as no group. One OUTPUT line per request.
- Server: tools `rename_kerning_group(group, new_name)` and `remove_kerning_group(group, pairs)` (26 tools); a leading `@` is stripped; `pairs` required (`keep` or `delete`); both need listener 0.200; the removal waits up to 120 s for the dialog; a No is reported as expected behaviour; replies forward the mark, the refresh and `fontlab_caught_up`, and the instructions say what `keep` makes of each kind of entry (GK), that a rename gives a new id, and that FontLab may lag until a font switch when `caught_up` is not true. `MIN_LISTENER_VERSION` unchanged.
- Tests: four stub harnesses PASS at 5465 + 58 + 90 + 1740 lines; the deployed listener copy is identical. New cases: listener 2831–2852 (a spy on the container, the table and the package; a static scan), server section 50. Mutation run: 34 of 34 caught, the two no-change controls not. Not yet run live.

## Listener v0.199 (2026-11-20, server unchanged at v0.81): gated probe that renames or removes one kerning group

**Built as proposed and approved.** Research for editing kerning groups; names only GE0 1499–1504 ([LIVE-TESTS.md](LIVE-TESTS.md)).

- Listener: `GET /debug/trykerngroupedit` ([topics/server-and-endpoints.md](topics/server-and-endpoints.md) §3): `op=rename&name=OLD&new=NEW` makes ONE `rename(OLD, NEW)`, `op=remove&name=N&pairs=keep|delete` ONE `remove(N)` or `remove(N, True)`, on the current master's kerning groups. Gated (`go=yes`), exactly one font open, 10 requests per listener run counted before the first kerning call. Refused before any kerning call: bad names, NEW equal to OLD, to a glyph name or to any group's name, an unknown `glyph`; refused before the edit: a group not confirmed by `items()` and `getAllGroups()`. Read before and after: both group sources, `len()` of the table and of the groups, and with `&glyph=G` the group's own class entry (under both names after a rename). `renamed`, `removed`, `entry_followed` and `entry_gone` come from the re-read only. No subscript, no `del`, no legacy group call, no `deleteGroups`, no mark, no panel refresh, no save.
- Tests: four stub harnesses PASS at 5389 + 58 + 90 + 1691 lines; the deployed listener copy is identical. New cases 2807–2830 (a spy that aborts on any other member, subscript or iteration of the group container; a static scan); the KERNING-panel probe's scan now ends at the new section. Mutation run: 25 of 25 caught, the no-change control not. Not yet run live.

## Listener v0.198 / server v0.81 (2026-11-20): `get_glyph_width` reads the modern advance width, cross-checked with the legacy width

**Built as proposed and approved** (design B, [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md)). Research: AW–AW4 ([LIVE-TESTS.md](LIVE-TESTS.md)).

- Listener: GET `/glyph/width` reads the modern wrapper's `activeLayer` and then `advanceWidth` once (`source: "modern"`, `advance_width`), and the legacy `glyph.width` as `legacy_width`. With no wrapper, no active modern layer, or an `advanceWidth` that raises or is not a number, the answer is the legacy width (`source: "legacy"`, `modern_reason`). A failed legacy read gives `legacy_error`; when both fail, `width` and `source` are null, `readable: false` and `reason` names both causes. The legacy layer is never touched (F1). `width` stays the chosen value, so an older server keeps working.
- Server: `get_glyph_width` adds `width_source`. When both widths are numbers 0.01 or more apart: `legacy_width`, `widths_disagree: true`, `width_note` and an `agent_instruction` to tell the person both values and not choose one. A legacy answer, a failed cross-check, and a listener older than 0.198 each get a `width_note`. An unreadable width is an error that says it is not a width of 0. The tool description says all this. `MIN_LISTENER_VERSION` unchanged.
- Tests: four stub harnesses PASS at 5322 + 58 + 90 + 1691 lines; the deployed listener copy is identical. New cases: 2600–2609 (listener; a spy confirms no legacy layer read), 49a–49m (server). Mutation tests, one at a time on a throwaway copy, all killed: the 0.01 threshold, the old-listener branch, the legacy note, the modern-first choice, a legacy layer read, an `advanceWidth` read without a layer. Not yet run live.

## Listener v0.197 / server v0.80 (2026-11-20): whole-unit widths, and a changed width is never reported as unchanged

**Built as proposed and approved.** Cause: AW 1449 ([LIVE-TESTS.md](LIVE-TESTS.md)): `set_glyph_width tri1a 437.5` changed the width (`advanceWidth` 438.0, legacy 437.5) but replied "NOT changed", and the change was not counted; FontLab's width field rounds a typed 437.5 to 438 (AW2 1456).

- Listener: `set_glyph_width` rounds the requested width to a whole unit before any write (rule B, a half rounds up), on the modern and the legacy route; the re-read is checked against the rounded value; `width_rounded {requested, written}` when the number changed. A width that moved, but not to the request, gives `changed: true` and the reason "the width changed to X, not to the requested Y"; on the modern route the glyph is synced and the font marked. OUTPUT: "(rounded from 437.5, verified)" when the listener itself receives a fraction (a direct POST; through server 0.80 the server rounds first, so the line shows only the whole width, AW3 1462), and "CHANGED, NOT AS ASKED" in place of "NOT DONE" for such a write.
- Server: rounds before sending (so an older listener is covered too); a successful reply carries `width_rounded` and `rounding_note`; a width that moved but not to the request raises "Width of glyph 'X' was changed to A (was B), but not to the requested C: …", counted as a change, also from a listener that sends no `changed`; "NOT changed" only when the re-read equals the old width. The `set_glyph_width` description says the width is rounded.
- Tests: four stub harnesses PASS at 5310 + 58 + 90 + 1676 lines; the deployed listener copy is identical. New cases: 341a–341i (listener), 9zg–9zn (server). Not stub-tested: the legacy route's `changed` case (the fake legacy glyph keeps any width). No mutation run. Not yet run live.

## Listener v0.196 (2026-11-20, server unchanged at v0.79): gated `flGlyph.advanceWidth` read

**Built as proposed and approved (in a Codex session).**

- Listener: `/debug/tryadvancewidth` lists member names at `stage=names`; `stage=read&go=yes` reads `flGlyph.advanceWidth` once, with one-font and `tri`-name gates and a 10-call listener-run cap.
- Tests: four stub harnesses PASS at 5301 + 58 + 90 + 1668 lines; the deployed listener copy is identical. The stub tests cover the names stage, a read without `go=yes` and one gated read; the refusals (a second font, another name, the cap reached) are not stub-tested. Live FontLab status: [LIVE-TESTS.md](LIVE-TESTS.md).

## Listener v0.195 / server v0.79 (2026-11-20): the general kerning instructions and the OUTPUT line name a class pair's own rules

**Built as proposed and approved, after CK 1421, 1429 and 1430 ([LIVE-TESTS.md](LIVE-TESTS.md)).** Run live CK2 1433–1436a, every prediction held.
- Server: in a reply with a class side (the variant already chosen when a pair has 'kind'), `remove_kerning`'s instruction says a `no entry` pair "had no entry of its kind" (it said "no glyph : glyph entry", 1430) and "to restore a glyph pair, call set_kerning with its 'before' value; a class pair: see below"; `set_kerning`'s point (3) reads "to revert a glyph pair, if 'before' was …; a class pair: see below". For a class pair 'before' is the sample's, so the glyph-pair rule gave a wrong revert (1421, 1429). Glyph-only replies are unchanged, word for word.
- Listener: the OUTPUT line of a single pair with no entry names its kind ("no class : class entry, nothing removed"); a glyph pair, or an unknown kind, keeps "no glyph : glyph entry".
- Tests: `stub_listener_tests.py` 5290 → 5296 lines (2747b–2747d); `create_unicode_tests.py` 1661 → 1668 (48z1–48z6, two of them glyph-only controls; 48c and 48s2 follow the new wording). Mutation run: 7 of 7 caught (5 server, 2 listener).

## Listener v0.194 / server v0.78 (2026-11-20): class kerning in `set_kerning` and `remove_kerning`

**The design of the user's answers of 2026-11-20 ([DECISIONS.md](DECISIONS.md)), built as approved.** Run live CK 1420–1432a, every predicted value held ([topics/kerning.md](topics/kerning.md) §17). Research: CW 1409–1417 ([topics/kerning.md](topics/kerning.md) §17).
- Listener: `/kerning/set` and `/kerning/remove` accept a side `@name`. A request with a class side reads ONE `getAllGroups()` and ONE `items()` before the first write; each class must be confirmed by both and fit its side, else nothing is changed. Key `((name, isClass), (name, isClass))`. Per class pair: `kind`, `classes` (side, member count), `sample` (the first member of each class side that is a glyph of the font) with its effective value before and after, `sample_verdict` (`applied`, `covered`, `no sample`) and `entry_before`; a pair is `set` only when its exact entry reads the value and the verdict holds. The mark goes through the sample glyphs, never a class name. `same_name_group` on a glyph side named like a kerning group, from the class list the request already read (no extra call). Glyph-only requests take the same path, calls and replies, apart from that note.
- Server: both tools accept `@name` sides, check them before sending, need listener 0.194 for a class side (0.124 / 0.192 for glyphs only), check each class pair's fields and verdict against its sample themselves, report a failed class pair through its sample pair, pass the `note` on, and extend the instructions and tool descriptions; "class (group) names cannot be used" is removed from the refusals and descriptions.
- Tests: `stub_listener_tests.py` 5206 → 5290 lines (2780–2806b; 2033 and 2034, 2736 follow the new key and the `groups` read; two glyph-only replies gain `same_name_group`); `create_unicode_tests.py` 1612 → 1661 (section 48; the refusal texts of 27g and 47h and the phrase lists of 27y and 47x follow the corrected wording). Mutation run: 30 of 30 caught (17 listener, 13 server), after two server cases were added for the first run's survivors (48h2, 48j2).

## Listener v0.193 (2026-11-20, server unchanged at v0.77): class sides in the research probes `/debug/trysetkern` and `/debug/trydelkern`

**Research build for class writes (CW 1409–1419), approved as proposed.** Run live CW 1409–1417, every prediction held ([topics/kerning.md](topics/kerning.md) §17); 1418, 1419 not run (Demo mode).
- Listener: both probes take `&left=glyph|class&right=glyph|class` (default `glyph`, so earlier calls are unchanged). A class side needs `form=flags` and is sent as `(name, True)`: ONE `set(((a, isClass), (b, isClass)), value)` or `remove(...)`, with `get()` of that same key before and after. Before the first kerning call a class side must name a kerning group of the ONE `getAllGroups()` (an OpenType class or an unknown name is refused); after it, the master's kerning groups get `len()` and ONE `items()` (the reader of `/kerning/groups`), and the group must be confirmed by both sources and on a side that fits (left or both on the left, right or both on the right). Anything else refuses with nothing set or removed. A class side's reply adds `left`, `right`, `classes` and the groups' `len()` before and after. A glyph side is checked as before. No mark and no panel refresh.
- Tests: `stub_listener_tests.py` 5172 → 5206 lines (2748–2778, 2766b; the stub table now keeps a class entry apart from a glyph entry of the same names; 1692 and 2644 name the new key form; 1710 lists the `groups` read); `create_unicode_tests.py` version lines only. Mutation run: 16 of 16 caught.

## Server v0.77 (2026-11-19): corrected `set_kerning` revert guidance

- Server: the `set_kerning` agent guidance now explains when to use `set_kerning` versus `remove_kerning` to restore the prior glyph : glyph state, including an underlying class value; the `set_kerning` tool description gives the same advice. The server only reports the state the listener confirms.
- No listener or FontLab API behavior changed. This guidance correction was not tested in real FontLab.

## Listener v0.192 / server v0.76 (2026-11-19): `remove_kerning`, removing glyph : glyph kerning pairs

**The design of the user's six answers of 2026-11-19 ([DECISIONS.md](DECISIONS.md)), built as approved.** Not yet run live. Research: KD 1380–1390, KDC 1391–1397 ([topics/kerning.md](topics/kerning.md) §16).
- Listener: POST `/kerning/remove` (`{"pairs": [[left, right], ...]}`): every check before the first removal; per pair the effective value and the exact glyph : glyph entry; a pair with no such entry is `no entry`, nothing called, and the request goes on; otherwise ONE `remove(((left, False), (right, False)))`, its return value ignored; `removed` only when the entry reads `None` and `len()` dropped by exactly one; `class_value_applies`; the first pair not confirmed stops the request (the rest `not attempted`); then the mark and the panel refresh of `/kerning/set`; in the activity log as "kerning remove". The probe `/debug/trydelkern` stays.
- Server: the 24th tool `remove_kerning(pairs, confirmed_large_write)`, needs listener 0.192; pairs checked before sending; more than 250 pairs refused until the person approves; `no entry` becomes a note naming any class that still kerns the pair; a removal is verified only when 'after' no longer comes from a glyph : glyph entry; `agent_instruction` on the class value that applies again (not 0), the panel, the mark, Edit > Undo and how to restore a pair with `set_kerning`.
- Tests: `stub_listener_tests.py` 5077 → 5172 lines (2700–2747, 2723b; 2290 and 2291v now count two kerning routes); `create_unicode_tests.py` 1555 → 1612 (section 47; 27x's scan ends where the new code starts; the tool count 23 → 24). Mutation run: 31 of 31 caught (17 listener, 14 server), after one case was added for the first run's survivor (another entry removed in place of the asked one, 2723b).

## Listener v0.191 (2026-11-19, server unchanged at v0.75): research probe `/debug/trydelkern`, removing one kerning pair

**The research build approved on 2026-11-19, after the names-only test 1380** (`fgKerning.remove` has no docstring). Run live KD 1381–1390 ([LIVE-TESTS.md](LIVE-TESTS.md)). Facts: [topics/kerning.md](topics/kerning.md) §16.
- Listener: `/debug/trydelkern?a=A&b=B&form=tuple|flags&go=yes`: the gates of `/debug/trysetkern` (exactly one font open, glyph names that no group carries, the current master; 10 requests per listener run, counted before the first kerning call); `flPackage.kerning(master)` once; the exact entry and `len()` before; ONE `remove((a, b))` or `remove(((a, False), (b, False)))`, not called when the read before failed; the entry and `len()` after. `removed` is true only when `remove` raised nothing, the entry was a number before, reads `None` after, and `len()` dropped by exactly 1. No mark, no panel refresh, no save.
- Tests: `stub_listener_tests.py` 5039 → 5077 lines (2633–2662, 2638b, 2638c; 1710's scan now ends where the new probe starts); `create_unicode_tests.py` only its version line. Mutation run: 12 of 12 caught, after two cases were added for the first run's survivors (`remove` raising after it removed; the read after it failing).

## Listener v0.190 / server v0.75 (2026-11-19): `get_kerning_groups`, the kerning groups of the current master (P1.6)

**The design of the user's six answers of 2026-11-19 ([DECISIONS.md](DECISIONS.md)), built as approved.** Not yet run live. Facts: [topics/kerning.md](topics/kerning.md) §15; routes and fields: [topics/server-and-endpoints.md](topics/server-and-endpoints.md).
- Listener: GET and POST `/kerning/groups` (`get_kerning_groups`): named groups and / or glyphs, or every group; the font and master as `/kerning/pairs`; ONE `items()` on the master's kerning groups and ONE `getAllGroups()`, cross-checked (`confirmed`, `mismatch`, `class_list_members`); a name listed twice by either source is never confirmed; more than 250 groups in an all-groups read answer only the count without `confirmed`; an unknown name is an error for that name; the sizes before and after; in the activity log as "kerning groups". Found in the build and fixed before any run: a truth test of the `groups` argument would have called `len()` on a native object (2629c).
- Server: the 23rd tool `get_kerning_groups(groups, glyphs, all_groups, confirmed_large_read)`, needs listener 0.190; names checked and folded before sending; more than 250 names refused until approved; the all-groups confirmation turned into the ask-the-person refusal; every entry type-checked (an `unknown` side never confirmed); `agent_instruction` on sides, unconfirmed groups, OpenType classes, other masters. A pure read.
- Tests: `stub_listener_tests.py` 4977 → 5039 lines (2610–2632; 1180's scan now ends where the groups code starts); `create_unicode_tests.py` 1478 → 1555 (section 46; 19ci's scan ends where the groups code starts; the tool count 22 → 23). Mutation run: 54 of 54 caught (38 listener, 16 server), after three boundary cases were added for the first run's survivors (a native or subclassed pair in `items()`, class-list entries of 4 and 6 fields, exactly 250 names).

## Listener v0.189 (2026-11-19, server unchanged at v0.74): research stage `items` for kerning groups (P1.6)

**The research build approved on 2026-11-19, after the names-only test 1373.** Run live KG 1374–1375 (one run, [LIVE-TESTS.md](LIVE-TESTS.md); facts: [topics/kerning.md](topics/kerning.md) §9.10).
- Listener: `/debug/trykerngroups` gets `stage=items&contains=a,b,c&go=yes`: as `stage=tuples`, but ONE `groups.items()` instead of `values()` (reply keys `items_type`, `note_items`); a token also matches one level deeper, a member inside (name, (members, side)); `stage=tuples` keeps its depth. Beyond the proposal, found in the build: a real list or tuple inside a field showed only 10 elements, where the members of a name pair sit, so it now shows up to 50 (`_TRYKERNGROUPS_ITEMS`) with its own `cut`, for both stages. The static scan forbids `items` everywhere but the one read `container.items`.
- Tests: `stub_listener_tests.py` 4955 → 4977 lines (2600–2609b; the nested `cut` in 2585–2592; 1370–1372, 2597c the new texts; 1409's scan); `create_unicode_tests.py` only its version lines. Mutation run: 38 of 38 caught (the guards of 0.188 on the new code, and 14 new ones).

## Listener v0.188 (2026-11-19, server unchanged at v0.74): research stage `tuples` for kerning groups (P1.6)

**The research build approved on 2026-11-19.** Run live KG 1364–1372 (one run, [LIVE-TESTS.md](LIVE-TESTS.md); facts: [topics/kerning.md](topics/kerning.md) §9.10).
- Listener: `/debug/trykerngroups` gets `stage=tuples&contains=a,b,c&go=yes`: the reads of `stage=modes` (`kerning(current master)` once, its `groups`, ONE `values()`, the sizes before and after), but the entries are read as plain data: only a real list or tuple (the exact type) is looked into; the shapes of all entries, the first entry and the entries holding a token as a text field or a text element of a list field (at most 20); each field plain, a real list or tuple by its length and up to 50 elements (`_TRYKERNGROUPS_ITEMS`), at most 8 fields (`_TRYKERNGROUPS_FIELDS`), any other object by its type name only; nothing in an entry is called. Same gate, one-font check and 10 requests per listener run as the other stages.
- Tests: `stub_listener_tests.py` 4926 → 4955 lines (2585–2599b, 2590c, 2591c, 2592b; 1372's stage list; 1409's scan sees the new helpers' own lists); `create_unicode_tests.py` unchanged at 1478 but for its version lines. Mutation run: 24 of 24 caught, after four boundary cases were added for the first run's survivors (exactly 50 elements, 8 fields, 20 matches; a token one level too deep).

## Listener v0.187 / server v0.74 (2026-11-18): one layer, the active one, for every `add_component` target

**The design approved after NB 1353 (rule A, [DECISIONS.md](DECISIONS.md)).** Run live 1354–1363a (one run, [LIVE-TESTS.md](LIVE-TESTS.md)): refused with either layer active; one-layer targets, empty and not, still placed, by both forms.
- Listener: `_comp_one_layer_problem`, asked by both forms before the route is chosen: the glyph must have exactly one layer, its name the active layer's, not `gb_temp_component`; otherwise "add_component needs a glyph with exactly one layer, the active one (it has [...], active '...')", nothing changed. Before, only the non-empty route checked it, so in 1353 an empty active layer beside a full one took the empty route. The single form's `one_component` no longer holds the source-layer test: `source_layer` is its own check.
- Server: `add_component`'s description states the rule for every target, the case seen in 1353, and listener 0.187; `source_layer` is shown and required when the listener sends it (an older listener's `one_component` holds it); `_comp_refusal` says "nothing was changed" once in add_component's three refusals (twice in 1351). `remove_component`'s refusal still says it twice (not in this build).
- Tests: `stub_listener_tests.py` 4906 → 4926 lines (2584a–i; every single-form `checks` gains `source_layer`; 2581a refused before the route; the early fake `P72Mod` gets `layers`, with 2423d/e and 2464 kept on their unreadable-layers case); `create_unicode_tests.py` 1469 → 1478 (section 45; refusals say it once). Mutation run: 12 of 12 caught, after one equivalent condition (`lay[3] != working_name`, the same read as `working_name`) was dropped.

## Listener v0.186 / server v0.73 (2026-11-18): `add_component` for a glyph that is not empty

**The design of 2026-11-18 ([DECISIONS.md](DECISIONS.md)), approved as proposed.** Not yet run live.
- Listener: `POST /glyph/component`, both forms. A target that is not empty (contours, components, Power Brush shapes) goes to `_add_beside`: checks first (one layer, the active one; `autoLayer` off; every element readable as a contour shape, a component or a brush shape, the kinds checked before any `inkBox()`; the sources as in the list form); then, in the one request, `addLayer(flLayer("gb_temp_component"))`, `setActive()` of the working layer if needed, the recipe build on the temporary layer, each offset and `shapeData.componentLayer` (the source's own layer) there, `recipe = ""`, `addShape` of each into the working layer, `removeLayer`, the width written back. `placed` needs the old elements unchanged and first, the new components after them in order (source, source layer, offset, ink box), one layer, active, contours held, `autoLayer` / recipe as before, sources, width and glyph count unchanged; then the full sync check and the mark. A failure partway runs `_beside_restore` (`removeShape` of the added components, `setActive`, `removeLayer`, width) and reports `restore.restored` from a re-read. An empty target keeps its route and now says `placement: "empty layer"`.
- Server: `add_component`'s description covers both routes and the restore; `_comp_beside_reply` gives `placement`, `existing_kept`, `restore`, `layers_after`, `component_states`, `components_after`; a confirmed restore is `font_modified: false` with its own instruction. `remove_component`'s description points to it.
- Tests: `stub_listener_tests.py` 4861 → 4906 lines (2580–2583; 2423d/e and 2464 now reach the new route; 2465's scan ends where the new section begins); `create_unicode_tests.py` 1452 → 1469 (section 44; 38w checks the new description). Mutation run: 23 of 23 caught.

## Listener v0.185 (2026-11-18; server unchanged at v0.72): `templayer` with `brush=yes` and `sync=light|full`

**Research for Power Brush targets before the tool is built** (the user's choice and approval of 2026-11-18). Research only; run live PB 1328–1345 ([LIVE-TESTS.md](LIVE-TESTS.md)).
- Listener: `stage=templayer` takes `brush=yes`: the working layer may also hold shapes reading `isComponent` False and `isComposite` True (a Power Brush or other composite shape). No `inkBox()` is called on such a shape (untested, F1): its row says `not_read`, it is compared by kind and matrix, and the layer's contours in full. `sync=light` registers the glyph as the new light guard kind `trycomponent_light`, so the sync check after a step and the guard before a later `font.update()` read only `glyph.width` and the modern layer, never `glyph.layer` / `glyph.layers`; `sync=full`, the default, keeps the full check. `brush` and `sync` are refused on other stages. The probe's own limit is 20 calls per listener run (10 before).
- Also: a target's kinds are checked before any `inkBox()` call, in every step and in `droptemp`; before, a refused brush target had already had `inkBox()` called on its brush shape (stub-found, 2571a; never run live on a brush target).
- Tests: `stub_listener_tests.py` 4768 → 4861 lines (2570–2578; 2542 now counts to 21; 2530i/j, 2544c, 2560d show the sync mode; 2531b/c and 2564e refuse without an `inkBox()` call). Mutation run: 16 of 16 caught.

## Listener v0.184 (2026-11-18; server unchanged at v0.72): `templayer` steps `setlayer` and `droptemp`

**The source-layer fix of 1285a in the order a tool would use, and a clean-up for a temporary layer left behind** (the user's approval of 2026-11-18). Research only.
- Listener: `step=setlayer`, between `build` and `move`, with a baseline, the working layer as recorded, and the temporary layer holding exactly one component of a `cpp` glyph whose source layer is not the working layer's name: ONE `shapeData.componentLayer = <working layer name>` on that component, after checking it still names the source read before. `temp_layer_set` needs the read-back name, the component's source, matrix and ink box unchanged, the working layer, width, source glyph and glyph count unchanged. Not marked. `step=droptemp` needs no baseline: on a glyph of exactly two layers, `gb_temp_component` known to be empty and one other layer of plain contours and `cpp` components, ONE `working_layer.setActive()` when the temporary layer is active (read back; it stops if the other layer did not become active), then ONE `w.removeLayer(<gb_temp_component>)`. `temp_dropped` needs only the other layer left, active, its elements and outline, the width and glyph count unchanged. Not marked. A temporary layer that is not known to be empty is refused.
- Tests: `stub_listener_tests.py` 4659 → 4768 lines (2560–2565; 2530a and 2530b list the new steps; 2543 and 2549 count the clean-up's `removeLayer` and `setActive`). Mutation run: 15 of 15 caught.

## Listener v0.183 (2026-11-18; server unchanged at v0.72): `stage=fixlayer`; `templayer` checks the source layer

**A component built on the temporary layer names that layer as its source layer** (live 1283a, 1283b: `gb_temp_component`, a layer its source glyph does not have; FontLab draws it all the same, 1284). Research only.
- Listener: `stage=fixlayer&target=cpp…&element=I`, `go=yes`, exactly one font open, one master, its own 6 calls per listener run; other parameters are refused. On a target with exactly one layer (the active one), `autoLayer` off, holding only plain contour shapes and components of `cpp` glyphs, whose element I is a component of a `cpp` glyph naming a source layer other than the target's layer name: ONE `shape.shapeData.componentLayer = <the target's layer name>`, after checking that the shape still names the source read before. `layer_set` needs element I to name the target's layer and nothing else changed (`component_kept`: source, matrix and ink box; `others_kept`; `outline_kept`; width, source glyph, glyph count, `autoLayer` / recipe). Marked only then.
- `stage=templayer`: `move` and `removelayer` report `component_layer_matches` (the new component names the working layer); `placed_beside` needs it, so the route of TL 1272–1283 now reads `placed_beside` false and is not marked.
- Tests: `stub_listener_tests.py` 4609 → 4659 lines (2550–2556; 2340c and 2470n list the new stage). Mutation run: 13 of 13 caught.

## Listener v0.182 (2026-11-18; server unchanged at v0.72): `stage=templayer&step=activate`

**The working layer can be made the active one again** (live TL 1272: `addLayer` made `gb_temp_component` the active layer; the user chose to fix this before going on). Research only.
- Listener: `step=activate`, with the same preconditions as the steps after `addlayer` (a baseline in this listener run, exactly the working layer and `gb_temp_component`): ONE `working_layer.setActive()`. It reads back the active layer, `isActive()` of both layers (`is_active`), the layer names and both layers' elements, outlines and `autoLayer` / recipe. `working_active` needs the working layer active by name and by `isActive()`, the temporary layer's `isActive()` False, both layers and the layer list unchanged (`layers_unchanged`), and the width, source and glyph count unchanged; the active-layer change is not counted as a side effect for this step. Not marked. `flGlyph.updateActiveLayer(bool)` is kept in reserve, not called.
- Tests: `stub_listener_tests.py` 4557 → 4609 lines (2544–2549; 2530a and 2530b list the new step). Mutation run: 8 of 8 caught, after case 2548e was added for the one that first survived (the name check).

## Listener v0.181 (2026-11-18; server unchanged at v0.72): a temporary layer in the target glyph, research

**`/debug/trycomponent` gets `stage=templayer`** (the user's route order of 2026-11-18, after NE 1268 showed the recipe build replaces a layer's contents: a temporary layer first, [DECISIONS.md](DECISIONS.md)). Research only: no tool, no server change.
- Listener: `stage=templayer&target=cpp…&step=addlayer|build|move|removelayer[&recipe=cpp…]`, one step per request, `go=yes`, exactly one font open, one master, its own 10 calls per listener run; other parameters are refused. `addlayer`: on a target with exactly one layer (the active one), `autoLayer` off, holding one or more plain contour shapes and / or components of `cpp` glyphs, ONE `w.addLayer(flLayer("gb_temp_component"))`; it records the baseline (working layer name, elements with ink boxes, contours). `build` (`recipe=` one `cpp` glyph of plain contours): on the temporary layer only, empty with `autoLayer` off and recipe `""`, the proven sequence `recipe`, `autoLayer = True`, `buildAuto()`, `autoLayer = False`, `recipe = ""`, each read back (`substeps`), stopping at the first failure. `move`: ONE `working_layer.addShape(<the temporary layer's only component>)`. `removelayer`: ONE `w.removeLayer(<the layer named gb_temp_component>)`. Every step needs the working layer (found by name, never by being active) as recorded, reads back the layer names, the active layer, both layers' elements, contours, `autoLayer` / recipe and widths, the glyph width, the source and the glyph count, and reports `layer_added`, `built`, `moved` (with `same_as_temp_component`, `temp_still_holds_it`) or `layer_removed` (with `component_survived`, `placed_beside`). Only `removelayer` can mark the font, when the temporary layer is gone and the working layer holds the baseline plus exactly one new component; every other change is synced unmarked.
- Tests: `stub_listener_tests.py` 4412 → 4557 lines (2530–2543). Mutation run: 20 of 20 caught.

## Listener v0.180 (2026-11-18; server unchanged at v0.72): the recipe build on a glyph that is not empty, research

**`/debug/trycomponent` `stage=auto` takes `nonempty=yes`** (the user's choices of 2026-11-18: placing components into a glyph that already holds contours, components or both; research route "build in place" first). Research only: no tool, no server change; `add_component` still refuses a glyph that is not empty.
- Listener: with `nonempty=yes` the steps `setrecipe`, `setauto`, `build`, `unauto` and `clearrecipe` run on a target that holds at least one element, every one a plain contour shape (`isComponent` and `isComposite` both False) or a component of a `cpp` glyph; a Power Brush or unreadable shape, a component of another glyph, an empty target and an unreadable ink box are refused before anything is touched. `nonempty` with another stage or step, or with a value other than `yes`, is refused; without it every step behaves as before. `step=setrecipe` records the target's elements (kind, source, source layer, matrix, ink box) and outline for this listener run; every step then reports `existing_before`, `existing_after` and `existing_kept` (each recorded element found again, matrix and ink box within 0.001, and the recorded contours still in the outline, in order), with `existing_missing` and `new_elements`; `"unknown"` with `existing_note` when no `setrecipe` was recorded in this run. A build's width change is reported (`width_changed_by_build`), not counted as a side effect. `placed` (build): `existing_kept` and the new elements exactly components of the recipe's glyphs, in recipe order, at any matrix (reported). The font is marked only when that step is confirmed and `existing_kept` is true; any other change is synced unmarked. Still 6 probe calls per listener run.
- Tests: `stub_listener_tests.py` 4353 → 4412 lines (2520–2529). Mutation run: 12 of 12 caught.

## Listener v0.179 / server v0.72 (2026-11-18): `remove_component`

**A new tool removes components from a glyph** (P2.7; the user's design of 2026-11-18, [DECISIONS.md](DECISIONS.md)), through the call proven in RM 1241–1245, `layer.removeShape(component, False)`. Run live RC 1257–1264b ([LIVE-TESTS.md](LIVE-TESTS.md)); the auto-layer refusal stub-tested only.
- Listener: POST `/glyph/component/remove` takes `{"name", "index", "component", "x", "y"}` or `{"name", "components": [...]}`. Each entry names an element of `layer.shapes` by index, with the source and offset (dx, dy within 0.001) expected there; a mismatch, an index given twice, past the end or at a non-component refuses the whole call before anything changes. Also refused: more than one master, no modern layer, `autoLayer` on or an unreadable recipe, an unreadable ink box or `contoursCount`, contour counts that do not add up to the outline, and a Power Brush or other composite shape among the elements (F1: the guard's full check after the write reads the legacy layer; added in the build, not part of the approved design). Each shape's source is read again from the shape object just before the first removal. Removal runs from the highest index down, one call per entry, and stops at the first exception; a width FontLab changed is written back once (`width_changed_by_removal`, `cleanup`). `removed` only when the re-read shows the layer kept, exactly the other elements in order (kind, source, source layer, matrix), their ink boxes, the outline equal to the kept elements' contours (grouped by `contoursCount`), `autoLayer` and recipe, every source's outline, the width and the glyph count unchanged. The reply gives `entry_states` (removed, called but not confirmed, call failed, not reached), `components_after`, `empty_after`, `recipe_kept` and timing. Whenever the glyph changed it is synced and marked ("Glyphbridge remove component"); one OUTPUT line per call.
- Server: `remove_component(name, index, component, x, y, components)` checks the entries before sending (index 0–100,000, a non-empty name, x and y within ±20,000, fractions allowed, each index once, one form only), needs listener 0.179 and passes on only the known fields. `add_component`'s description and its list-form failure instruction name `remove_component` instead of "no Glyphbridge tool removes a component yet".
- Tests: `stub_listener_tests.py` 4260 → 4353 lines (2500–2510); `create_unicode_tests.py` 1420 → 1452 lines (section 43; 20e, 22r and 23b count 22 tools; 38w and 40h show the retired sentence gone). Mutation run: 32 of 32 caught (23 listener, 9 server); the first run missed "stop at the first failure", caught after case 2507n was added.

## Listener v0.178 / server v0.71 (2026-11-17): `add_component`'s single form writes the width back

**The single form now restores the advance width FontLab's build changes, as the list form and the tool's own description already said** (live 1250: `.notdef`, width 500, ended at 0 after placing `cpprs2`, `placed: false`; one run). The user approved the fix as proposed.
- Listener: after its steps, whether they succeeded or failed partway, the single form runs the list form's clean-up: `autoLayer = False` if still on, `recipe = ""` if the recipe was set but not cleared, and, whenever the recipe was set and the width differs from before, ONE `w.advanceWidth = width_before`. The reply gets `cleanup` (`auto_layer_set_back`, `recipe_cleared`, `width_restored`, each True or the failure; `auto_layer_set_back` moved there from the top level) and `width_set_by_build`, the width read before the write-back, only when it differed. The list form reports `width_set_by_build` too. "width unchanged" is still checked after the clean-up. A build that fails before placing anything now leaves the glyph as it was (recipe cleared), so the reply says nothing changed.
- Server: both forms pass on `width_set_by_build` (a finite number only); the single form's failure reply passes on `cleanup` (its known keys only); a listener 0.169–0.177 reply's top-level `auto_layer_set_back` still passes. The description's version line names 0.178 for the width write-back.
- Tests: `stub_listener_tests.py` 4240 → 4260 lines (2490–2492; 2424a–c now read `changed: false` with the recipe cleared, 2424e, 2424m and 2424p clear the recipe, 2424h is `placed: true`, 2425 counts two `recipe = ""` statements); `create_unicode_tests.py` 1409 → 1420 lines (section 42). Mutation run: 11 of 11 caught (6 listener, 5 server). Run live CC 1253–1256 ([LIVE-TESTS.md](LIVE-TESTS.md)): the width written back, `width_set_by_build` 0 and 300 (the source's advance).

## Listener v0.177 / server v0.70 (2026-11-17): components counted by `isComponent`

**A glyph's component count comes from its shapes' `isComponent`, not from FontLab's `componentsCount()`,** which read 0 on every glyph holding components (RM 1241–1246, [WATCH-POINTS.md](WATCH-POINTS.md)). The user approved the design as proposed after a check of every use: no tool decision rested on that count alone, but `check_notdef`'s evidence and `get_glyph_outline`'s note could mislead.
- Listener: `_tryshape_modern_state` sets `components` to the number of shapes in `layer.shapes` (a real list) whose `isComponent` reads True (`_layer_component_shapes`), 0 without reading `layer.shapes` when `shapesCount()` reads 0, and a "not readable: …" text when the list or a flag cannot be read. `componentsCount()` is still read, once, into `fontlab_components_count`, information and a guard only. Every guard that read `components != 0` (`move_nodes`, both forms of `add_component`, `_tryshape_modern_known_empty`, the probes) goes through `_state_has_components`: it refuses unless both counts read a plain 0, so the old refusals stand (a non-zero `componentsCount()` with no flagged shape still refuses); refusal texts name both counts (`_state_components_text`). `get_glyph_outline`'s modern `component_count` and `check_notdef`'s modern evidence now carry the shape count.
- Server: `_modern_outline_result` no longer says a component's outline "is not read by this tool", which was wrong on that route; for a count above 0 it says the outlines are included and where the sources are named, and for an unreadable count that it could not be read (text cleaned). The legacy routes keep their notes.
- Tests: `stub_listener_tests.py` 4225 → 4240 lines (2480–2482; 2316j, 2335g, 2346i show the new refusal texts; every printed state gains `fontlab_components_count`; the shapebox and notify fakes gained the `isComponent` / `shapes` that FontLab has); `create_unicode_tests.py` 1394 → 1409 lines (section 41; 11n and 25s show the new note). Mutation run: 13 of 13 caught (9 listener, 4 server). Run live CC 1248–1252 ([LIVE-TESTS.md](LIVE-TESTS.md)): the new note, "components 1" in `check_notdef`, the refusals unchanged.

## Listener v0.176 (2026-11-17; server unchanged at v0.69): research stages for removing a component

**Two gated stages of `/debug/trycomponent` for removing a component** (the user's choice of 2026-11-17: no tool removes a component, and Edit > Undo offered nothing after `add_component`, 1090). Research only: no tool, no server change. Names only first (1240, `/debug/classdir`): `flLayer.removeShape(flShape[, bool recursive=true])`, `clearComponents()`, `removeAllShapes([ShapeType])`, `flShape.remove([flObject])`.
- Listener: `stage=removeshape&target=cpp…&element=I&recursive=0|1&go=yes` makes ONE `layer.removeShape(<component I>, recursive)`, `recursive` always passed explicitly; `stage=clearcomponents&target=cpp…&go=yes` ONE `layer.clearComponents()`. The target must hold 1 to 30 elements, each a component of a cpp glyph, `autoLayer` off; the shape at I must still name the source read before. Every check before the call; counted in the probe's 6 per listener run before the glyph is read; one font open. The reply has elements, ink boxes, outline, state, `autoLayer` and recipe, width and glyph count before and after, every source's outline before and after, `call_returned`, `layer_kept`, `elements_as_expected`, `others_kept`, `empty_after`, `source_changed`, `side_effect_detected`, `removed` and `elapsed_seconds`; `removed` only when the elements left are exactly the expected ones, in order, with matrices and ink boxes unchanged, the layer kept and nothing else changed. A change is synced and marked (not marked when not confirmed). The new code sits in its own section, before the v0.155 probe section; the other stages are unchanged; `recursive` on another stage is refused.
- Tests: `stub_listener_tests.py` 4132 → 4225 lines (2470–2476; 2340c's stage list grows by the two stages). Mutation run: 13 of 14 caught; the one missed (dropping `layer_kept` from `removed`) is equivalent, since with no layer the element list cannot match; 2474n shows `layer_kept: false`. Run live RM 1240–1247 ([LIVE-TESTS.md](LIVE-TESTS.md)): `removeShape` removed exactly the component asked for (1241, 1243–1245); `clearComponents` changed nothing (1246).

## Listener v0.175 / server v0.69 (2026-11-17): underscore names refused in the list, honest states after a failed build

**`add_component`'s list form refuses source names with an underscore, and a failure reply says what the glyph holds** (the user's approved design of 2026-11-17, [DECISIONS.md](DECISIONS.md); evidence AC2 1200–1208, AC2u 1216–1235).
- Listener: `add_components` refuses a list with a source name holding `_` before anything is read or touched (`underscore_refused`, "nothing was changed"; FontLab's recipe of several glyphs reads `a_b` as a ligature of `a` and `b`, 1234). `component_states`: "not reached" only where `buildAuto()` was never called (the flag is `autoLayer = True` done); with the right element count as before, otherwise each entry is matched to an unused element of its source, in list order: "left by the build" or "missing after the build". The unused `reached` list and its states "placed by the build" / "offset set" are gone. Every failure reply past the first write gets `components_after` (`_comp_after`): per element its source, `x`, `y` and `plain_offset`, or "not a component" / "unreadable", or `{"error"}`.
- Server: `write_glyph_components` refuses an underscore name before anything is sent, also above 30 entries (no confirmation is asked); the single form is unchanged and still places such a glyph. `_COMP_LIST_STATES` gains the two states and drops the two never sent; `components_after` is passed on cleaned (`_comp_after_view`: names and errors through `_clean_font_text`, offsets only when finite numbers); the instruction asks the agent to tell the person which components are left and that no tool removes one. The description states the underscore rule, the states and `components_after`. Still needs listener 0.174 for the list (`components_after` from 0.175).
- Tests: `stub_listener_tests.py` 4113 → 4132 lines (2466–2468; 2463a–e and 2463g now show the new states); `create_unicode_tests.py` 1379 → 1394 lines (section 40; 39z7's text check follows the description). Mutation run: 17 of 17 caught (10 listener, 7 server). Not yet run live.

## Listener v0.174 / server v0.68 (2026-11-17): `add_component` with a `components` list

**Several components in one call, and no element cap** (the user's design, [DECISIONS.md](DECISIONS.md) 2026-11-17 "several components"; route proven with the probe, PC2 / PC3 1102–1177).
- Listener: `POST /glyph/component` also takes `{"name", "components": [{"component", "x", "y"}, …], "confirmed_untested_size"}` through a new function, `add_components`; the single form's code is unchanged. More than 30 entries without the flag are refused before any change (`untested_size`). Checks before the first write as the single form, each distinct source once; names may not contain `+`. Steps: recipe of the names joined by `+` (repeats kept), `autoLayer` on, ONE `buildAuto()` that must return True, `autoLayer` off, the built elements checked against the list in order, ONE `shape.transform = QTransform(…)` for each element not already at its offset. Clean-up always: `autoLayer` off if still on, `recipe = ""`, the advance width written back (`advanceWidth`); placing stops at the first failure. `placed` only when the re-read confirms the count, each source, layer, matrix and ink box, the recipe, `autoLayer`, the sources, the width and the glyph count; then marked. Reply: `component_states` (placed, at FontLab's position, not reached, unknown), `cleanup`, `build_seconds`, `elapsed_seconds`; OUTPUT line `component <glyph>: N components (verified)`.
- Both 20-element caps removed (no recorded reason): `_COMPONENT_BOX_MAX` (v0.130, the outline route; `get_glyph_outline` now gives every component its boxes and the reply `elements.boxes_seconds`) and `_TRYSHAPEBOX_MAX_SHAPES` (v0.129, `_tryshapebox_boxes`; v0.173's `max_shapes` gone).
- Server: `add_component(name, component=None, x=0, y=0, components=None, confirmed_untested_size=False)`, one form per call; above 30 without confirmation nothing is sent and the reply has `needs_confirmation` and an instruction to ask the person; the list form needs listener 0.174; success only with all seven checks; a failure returns `component_states`, `cleanup`, `checks`, `timing`. `get_glyph_outline` adds `verification.element_boxes_seconds`. The description names the list, the soft limit, repeats, the width written back, stop-then-clean-up and the request-size limit.
- Tests: `stub_listener_tests.py` 4059 → 4113 lines (2460–2465; 2150, 2425's scan region and 2452 follow the change); `create_unicode_tests.py` 1341 → 1379 lines (section 39, 32j now boxed, 32s2, 38w's signature). The single form's cases unchanged. Mutation run: 22 of 22 caught, after three gaps (a box off its matrix, a changed source, the outline timing) got cases. Run live 1178–1179: the versions, and `get_glyph_outline` of 30 components all `source_in_step` true; the list form not yet (the resumed session kept the old schema).

## Listener v0.173 (2026-11-17; server unchanged at v0.67)

**`/debug/trycomponent`: 30 components, with timing** (the user's choice of 2026-11-17, with Chinese characters in mind: test 30, with 15 as a middle control, before `add_component`'s list limit is set).
- `stage=auto` takes recipes of one to 30 glyphs; `stage=offset&element=I` works on a layer of 2 to 30 components (element 0 to 29).
- The probe reads up to 30 ink boxes through its own limit: `_tryshapebox_boxes` takes `max_shapes`, passed only by the probe. The shared `_TRYSHAPEBOX_MAX_SHAPES = 20` (set in v0.129 with no recorded reason) stays for `/debug/tryshapebox` and `add_component`.
- Timing: `build_seconds` for the `buildAuto()` call; `elapsed_seconds` for each `stage=auto` / `stage=offset` request as a whole (refusals included).
- Tests: `stub_listener_tests.py` 4045 → 4059 lines (2450–2452; 2440d, 2442c and 2445c now refuse element 30, 31 components and a 31-glyph recipe). Timing values are checked for type only. Mutation run: 10 of 10 caught. Run live 1152–1177: 15 and 30 glyphs and a repeated source as predicted, each request in milliseconds; `get_glyph_outline` hit the shared 20-element cap (1168).

## Listener v0.172 (2026-11-17; server unchanged at v0.67)

**`/debug/trycomponent`: four and five components** (the user's choice of 2026-11-17: test four and five glyphs before `add_component`'s list limit is set; the list itself is decided: a new `components` parameter).
- `stage=auto` takes recipes of one to five glyphs (`_TRYCOMP_AUTO_PARTS_MAX`); `stage=offset&element=I` works on a layer of 2 to 5 components (`_TRYCOMP_SEVERAL_MAX`, element 0 to 4). Nothing else changed.
- Tests: `stub_listener_tests.py` 4030 → 4045 lines (2447–2449; 2440d, 2442c and 2445c now refuse element 5, six components and a six-glyph recipe; the "2 to 3" and "one to three" wordings now say 5 and five). Mutation run: 6 of 6 caught. Run live 1129–1151: four and five glyphs as predicted; FontLab set the width to 500 each time.

## Listener v0.171 (2026-11-17; server unchanged at v0.67)

**`/debug/trycomponent`: several components in one glyph** (P2.7; the user's choice of 2026-11-17, after 1049 put the second component of a two-glyph recipe at (−200, 0) and set the width 0 → 500).
- `stage=auto` takes recipes of one to three glyphs; `generate` / `setgenerated` keep two.
- `stage=offset&how=assign&element=I&dx=DX&dy=DY`: on a layer of 2 or 3 components of `cpp` glyphs, each matrix a plain offset, `autoLayer` off, the shape at position I must still name the source read at I; then ONE `shape.transform = QTransform(1, 0, 0, 1, dx, dy)` on it (absolute, different from its offset; (0, 0) allowed). `offset_placed`: I's matrix reads the offset, its ink box moved by the difference, every other element (source, layer, matrix, ink box) unchanged, no side effect (width, sources, glyph count, recipe / `autoLayer`); only then is the font marked. Raw nodes reported only. Without `element=` the stage is unchanged. No new probe call for the width: `set_glyph_width` is used live.
- Tests: `stub_listener_tests.py` 3959 → 4030 lines (2440–2446; 2390g's refusal now says "one to three"). Mutation run: 20 of 20 caught. Run live PC2 1102–1128: every step as predicted (two and three components, one offset set at a time, the width set back with `set_glyph_width`).

## Server v0.67 (2026-11-17; listener unchanged at v0.170)

**`add_component`'s description corrected after test 1090** (the user's request of 2026-11-17; a text change only, no code path changed).
- The sentence "whether FontLab's Edit > Undo takes the component back is untested" becomes: Edit > Undo offers nothing to take the component back (seen live once: Undo was greyed out), and no Glyphbridge tool removes a component yet.
- Tests: `create_unicode_tests.py` 38w now checks the new sentences instead of the old one, 1341 lines as before; the version lines 0.66 → 0.67 in the same harness. Read live after a restart of Claude Desktop: the new description, and `fontlab_status` server 0.67 / listener 0.170.

## Listener v0.170 (2026-11-17; server unchanged at v0.66)

**`/debug/markswitch`: the changed mark off and on for one listener run** (S1 research; the user's choice of 2026-11-17, to make clear whether `add_component` alone brings FontLab's save question: in Demo mode a font never returns to "unchanged", and every tool that sets up a test glyph marks it).
- `GET /debug/markswitch` reads `_MARK_CHANGED`; `?on=0|1&go=yes` sets it for THIS listener run only (a restart sets it on again). No FontLab call, no font touched. While it is off, every write reply says so in `fontlab_changed_mark` ("switched off in the listener") and the server adds `save_question_note`; the OUTPUT panel prints one line at each real change of the switch.
- Tests: `stub_listener_tests.py` 3940 → 3959 lines (2430a–2433). Mutation run: 5 of 5 caught. Run live 1097–1101: the save-question pair for `add_component`.

## Listener v0.169 / server v0.66 (2026-11-17): `add_component`

**The first tool that places a component** (P2.7; design of the user, [DECISIONS.md](DECISIONS.md) 2026-11-17; the route proven with `/debug/trycomponent`, 1039–1058).
- Listener: `POST /glyph/component` `{"name", "component", "x", "y"}` (whole numbers, ±10,000). Refused before any write: no font, more than one master, the glyph missing, without a layer, not empty, or with `autoLayer` on or an unreadable recipe; the component glyph missing, the glyph itself, without plain contours only (a component, Power Brush or other composite shape refused) or without nodes, or its ink box unreadable. Steps: `recipe = component`, `autoLayer = True`, ONE `buildAuto()` that must return True, `autoLayer = False`, `shape.transform = QTransform(1, 0, 0, 1, x, y)` only for an offset, `recipe = ""`. `placed` (and `verified`) only when every check reads true: one component of the source on its layer, the offset, its `inkBox()` equal to the source's moved by (x, y), the recipe cleared, `autoLayer` off, the source, the advance width and the glyph count unchanged. After a failure once `autoLayer` was on, ONE `autoLayer = False` (`auto_layer_set_back`); nothing else restored, nothing marked. Mark title "Glyphbridge add component"; guard kind full; OUTPUT line `component <glyph>: <source> at (x, y) (verified)`.
- Server: tool `add_component(name, component, x=0, y=0)` (21 tools), needs listener 0.169; whole-number offsets (a whole float accepted); success only when the listener's `placed`, `verified` and all eight checks are true; a refusal that changed nothing is an error; a changed but unconfirmed glyph returns `steps_done`, `checks`, `elements_after` and counts as a change (an unknown outcome as uncertain). The description names the limits: one master, an empty glyph, plain source, Undo untested, the unexplained 1059.
- Tests: `stub_listener_tests.py` 3865 → 3940 lines (2420–2425f); the `move_nodes` static scan now ends where the new section starts, its output unchanged; new fake modes for the trycomponent fakes, earlier output unchanged. `create_unicode_tests.py` 1315 → 1341 lines (section 38; tool count 20 → 21). Mutation run: 29 of 29 caught (23 listener, 6 server). Run live AC 1079–1101: all as predicted except Edit > Undo, which offered nothing (1090).

## Listener v0.168 (2026-11-17; server unchanged at v0.65)

**`/debug/trycomponent stage=auto&step=clearrecipe`: can the recipe left after a build be cleared?** (the user's design choice of 2026-11-17 for the planned placing tool: research clearing the recipe first; 1057 had not shown it re-applied.)
- ONE `layer.recipe = ""` on a layer whose `autoLayer` reads False, that holds only components of `cpp` glyphs and whose recipe reads a non-empty text; read back. Refused, nothing touched: `autoLayer` on, an empty layer or a plain shape, an empty or unreadable recipe, a recipe in the request.
- `recipe_cleared`: the recipe reads `""`, the same components (source, layer, matrix) and outline, `autoLayer` still False, no side effect (width, glyph count, sources). Only then is the font marked; an outline change is synced unmarked.
- Tests: `stub_listener_tests.py` 3830 → 3865 lines (2411–2415; 2390a, b list the new step). The 0.165 call count now looks for the `setrecipe` form of `layer.recipe =`, its output unchanged. Mutation run: 8 of 10 caught; the two left (`step_took_effect` and `component_kept` dropped from the verdict) are equivalent, since either one false already makes `side_effect_detected` true. Run live 1058 (`recipe_cleared` true); 1059 refused, rightly: `cpp2tgt` no longer held components.

## Listener v0.167 (2026-11-17; server unchanged at v0.65)

**`/debug/trycomponent stage=offset`: can a placed component be given an offset?** (live 1042: a normal component of `cpp1src` at identity in `cpp1tgt2`; the user's approval of 2026-11-17: "first an offset after the build". Names only: `flShape.transform`, docstring "transform"; `flShape.applyTransform([QTransform transform])`; no `setTransform`, `translate` or `move`.)
- `stage=offset&target=cpp…&how=assign|apply&dx=DX&dy=DY&go=yes`, ONE call per request: `assign` sets `shape.transform = QTransform(1, 0, 0, 1, dx, dy)`, `apply` makes ONE `shape.applyTransform(<the same QTransform>)`. Only on a layer that holds exactly one element, a component of a `cpp` glyph at the identity matrix, with `autoLayer` False. (dx, dy) may not be (0, 0). `how` belongs to this stage only, and the stage takes no source and no recipe.
- The reply has, before and after: the element (source, layer, matrix), its ink box (`shape.inkBox()`, read only on components since 644–656), the raw nodes of `layer.getContours()`, the source's outline, the width, `recipe` / `autoLayer` and the glyph count. `offset_placed` is true when the matrix reads the offset, the ink box moved by exactly (dx, dy), the raw nodes are unchanged or moved by the offset (`raw_nodes` says which), and nothing else changed. Only then is the font marked; any other change is synced unmarked.
- Tests: `stub_listener_tests.py` 3762 → 3830 lines (2405–2410a; 2340c lists the new stage). Mutation run: 16 of 16 caught. Run live 1043–1044 (`how=assign`, one run): `offset_placed` true; `how=apply` not run. The steps of 0.165 / 0.166 also ran a two-glyph recipe, 1045–1050a.

## Listener v0.166 (2026-11-17; server unchanged at v0.65)

**`stage=auto&step=unauto|killauto`: can the component `buildAuto()` placed become a normal one?** (live 1041b, 1041c: it shows as an auto layer, its element greyed and locked; the user's approval of 2026-11-17).
- On a layer whose `autoLayer` reads True and that holds only components of `cpp` glyphs: `unauto` sets `layer.autoLayer = False` and reads it back; `killauto` makes ONE `layer.killAuto()` (its effect on the recipe is reported, not counted as a side effect). `component_kept`: the same components (source, layer, matrix) and the same outline after; `component_normal`: kept, `autoLayer` False and no side effect; only then is the font marked. Any other outline change is synced unmarked.
- Tests: `stub_listener_tests.py` 3731 → 3762 lines (2400–2404; 2390a, b list the new steps). The 0.165 checks were narrowed, their output unchanged: the static scan no longer forbids `killAuto(`, and the call count looks for `autoLayer = True`. Mutation run: 9 of 9 caught. Run live: `unauto` 1042, 1050; `killauto` 1055 (it changed nothing the probe reads).

## Listener v0.165 (2026-11-17; server unchanged at v0.65)

**`/debug/trycomponent stage=auto`, FontLab's own recipe build** (live 1037: `name_id` items gave "GlyphComponent expected", so every argument of the four-argument form is right and its "must be Int" most likely asks for the fifth; the user's choice of 2026-11-17: the recipe route next. Names only: `flLayer.recipe` QString, `flLayer.autoLayer` bool, `bool flLayer.buildAuto()`, `killAuto()`).
- `stage=auto&target=cpp…&step=S&go=yes`, ONE step per request on an existing target layer, empty for every step but `read`: `read` (`recipe`, `autoLayer`, nothing changed), `setrecipe&recipe=R` (`layer.recipe = R`, read back), `setauto` (`layer.autoLayer = True`, read back), `build&recipe=R` (`layer.buildAuto()` once, only when the recipe reads exactly R). R as for `generate`.
- Each reply has `auto_before` / `auto_after`, the elements, outline, width, the recipe glyphs and the glyph count before and after, `step_took_effect`, `outline_changed` and `side_effect_detected`; `build` adds `placed` and `component_placed`. Only a confirmed component from `build` is marked; any other outline change is synced unmarked. `killAuto()` is never called.
- Tests: `stub_listener_tests.py` 3674 → 3731 lines (2390–2399a; 2340c lists the new stage). Mutation run: 12 of 12 caught. Run live 1038–1041b, 1046–1049, 1052–1054.

## Listener v0.164 (2026-11-17; server unchanged at v0.65)

**`setgenerated&items=id`, the list's contents as the one variable** (live 1036: a whole-number width gave "must be Int!" too; FontLab's archived FontLab 7 reference gives `bool setGlyphComponents(QList result, double width, flPackage package, bool colorize)`; the user's choice of 2026-11-17: one more probe, then, if it fails, find out whether the legacy route is the only way).
- `items=id` passes each `GlyphComponent`'s `name_id` (a plain whole number up to a uint's maximum) in place of the object; a list that is not a real Python list, or a `name_id` that is not such a number, is refused before the call. `items_passed` and `call_made` name what was passed. Only `stage=setgenerated` takes it.
- Tests: `stub_listener_tests.py` 3657 → 3674 lines (2386–2389). The FontLab-like fake now holds two readings of the "must be Int" of 1033 / 1036: `width_must_be_int` (disproved by 1036; kept for the 2381 and 2384 cases, whose output is unchanged) and `items_must_be_int` (tested by 1037). Mutation run: 6 of 6 caught. Not yet run live.

## Listener v0.163 (2026-11-17; server unchanged at v0.65)

**`setgenerated&width=int`, the second argument as the one variable** (live 1035: `0` as the fourth gave "argument type must be Boolean!", so the fourth is a bool after all and 1033's "must be Int" came from the first two, most likely the width `0.0`; the user's approval of 2026-11-17).
- `width=int` passes the width as a whole number; a width that is not one is refused before the call. `call_made` names it. Only `stage=setgenerated` takes it.
- Tests: `stub_listener_tests.py` 3641 → 3657 lines (2383–2385). The FontLab-like fake now answers as live 1031, 1033, 1034 and 1035 (count, then third, then fourth, then second), so 2381d now fails with "must be Boolean" as 1035 did. Mutation run: 5 of 5 caught. Not yet run live.

## Listener v0.162 (2026-11-17; server unchanged at v0.65)

**`setgenerated&int=yes`, the fourth argument as the one variable** (live 1034: the fgId gave "Wrong argument type. flPackage expected.", so the package object is right and 1033's "must be Int" was the fourth argument, `False`; the user's approval of 2026-11-17).
- `int=yes` passes the whole number `0` in place of `False`; `call_made` names it. Only `stage=setgenerated` takes it.
- Tests: `stub_listener_tests.py` 3623 → 3641 lines (2380–2382; a fake that answers as FontLab did in 1031, 1033 and 1034). Mutation run: 5 of 5 caught. Not yet run live.

## Listener v0.161 (2026-11-17; server unchanged at v0.65)

**`setgenerated&pkg=id`, the third argument as the one variable** (live 1033: with `args=4`, "TypeError: argument type must be Int!" instead of the argument-count error; the user's approval of 2026-11-17).
- `pkg=id` passes the package's `fgId` as the third argument of `setGlyphComponents`, read as the KERNING panel refresh reads it; a value that is not a plain whole number from 0 to a uint's maximum is refused before the call. `package_fgid` and `call_made` name what was passed. Only `stage=setgenerated` takes it.
- Fixed while building: `call_returned` was read even when the call had not been made.
- Tests: `stub_listener_tests.py` 3605 → 3623 lines (2376–2378). Mutation run: 7 of 7 caught. Not yet run live.

## Listener v0.160 (2026-11-17; server unchanged at v0.65)

**`setgenerated&args=N`, the argument count as the one variable** (live 1031: FontLab's own list gave the same "IndexError: Unexpected SeqBase<T> length." as 1026; in this project that error meant a wrong argument count before, [topics/geometry.md](topics/geometry.md); the user's approval of 2026-11-17).
- `args=N` (2 to 5, default 5) calls `layer.setGlyphComponents` once with the first N of `(list, width, package, False, 0)`; `call_made` names the call. Only `stage=setgenerated` takes it; the message before `go=yes` names the count.
- Tests: `stub_listener_tests.py` 3587 → 3605 lines (2372–2375; 2360b's message). Mutation run: 6 of 6 caught. Not yet run live.

## Listener v0.159 (2026-11-17; server unchanged at v0.65)

**`setgenerated` takes the form `generateGlyph` really returns** (live 1032: a real list of one `GlyphComponent`, `name_id` 5113, identity, no width; the user's approval of 2026-11-17).
- `stage=setgenerated` also accepts a real list of 1–20 items that are all `GlyphComponent` (by `isinstance` only) and passes it as is to ONE `layer.setGlyphComponents(<list>, <the target's own advance width>, package, False, 0)`; `width_source` says so. A list with any other item, or an unreadable target width, is refused before the call.
- A pair now needs a number as its second item, so the list of two `GlyphComponent` of a two-glyph recipe is not taken for a pair.
- Tests: `stub_listener_tests.py` 3577 → 3587 lines (2371a–h); the refusal wording and the step label changed in 2365c, g, m and 2370a–c, and 2370a's `setgenerated` now places. Mutation run: 6 of 6 caught. Not yet run live.

## Listener v0.158 (2026-11-17; server unchanged at v0.65)

**`generateGlyph` results that are not a pair** (live 1030: a real list of one item; the user's approval of 2026-11-17).
- `stage=generate` / `setgenerated`: a real list or tuple that is not a pair is described item by item (`generate_returned_items`, at most 20); `setGlyphComponents` is still called only for a pair.
- Every description (also `layer.components` of 0.156) is by type only: a value is a transform only when it is an instance of the `QTransform` class (no member of an unknown object is read; the spies had caught 0.157 reading `m11` from one), a `GlyphComponent` gives its documented members, and a real tuple or list is described part by part, two levels deep at most. In the reply a transform part is `{"type", "matrix"}` (was `{"type", "value": {"matrix"}}`).
- Test fix: the static scan of the read stage (2355) had covered the 0.157 generate code too and listed its calls; it now covers the read stage only. That line was accepted unnoticed in the 0.157 update.
- Tests: `stub_listener_tests.py` 3567 → 3577 lines (2370a–e). Mutation run: 7 of 7 caught. Not yet run live.

## Listener v0.157 (2026-11-17; server unchanged at v0.65)

**`/debug/trycomponent stage=generate / setgenerated`** (P2.7; the user's approval of 2026-11-17, after 1029 read an empty `layer.components`). Names only first: `flPackage.generateGlyph(string recipe, string layer_name, FontMetrics metrics, bool rtl)` returns `(QList<GlyphComponent>, double width)`; `FontMetrics(flPackage p, string layer_name)`.
- `stage=generate&target=cpp…&recipe=R&go=yes`: `FontMetrics(package, <target's layer name>)`, then ONE `package.generateGlyph(R, layer_name, metrics, False)`. What it returns is described (a list only when it is a real Python list or tuple); the target, the recipe glyphs and the glyph count are compared before and after, and any change is `side_effect_detected`.
- `stage=setgenerated`: the same call, then ONE `layer.setGlyphComponents(<the returned list, as is>, <the returned width>, package, False, 0)`, read back as the 0.155 stages; the returned width is not counted as a side effect. `placed` = components naming the recipe glyphs, in order, at the identity matrix.
- R is one or two `cpp` glyph names joined by `+` (sent as `%2B`: a plain `+` arrives as a space and is refused), none of them the target; no `@` placement.
- Tests: `stub_listener_tests.py` 3520 → 3567 lines (2360–2368); `create_unicode_tests.py` 1314 → 1315: the no-save scan (8x) now leaves out the `/debug/trycomponent` block, and 8x1 lists that block's save / export / generate calls, where only `.generateGlyph(` may appear (it builds components and writes no file). Mutation run: 17 of 17 caught. Not yet run live.

## Listener v0.156 (2026-11-17; server unchanged at v0.65)

**`/debug/trycomponent stage=readcomponents`, read only** (P2.7; the user's approval of 2026-11-17, after 1026 and 1027 failed at argument conversion).
- `stage=readcomponents&target=cpp…&go=yes`: one font, the shared cap of 6, no source and no offset. ONE read of `layer.components` (called once with no argument if it is callable). Only a real Python list or tuple is indexed, at most 20 items; a tuple or list item is described part by part (text, numbers, a transform as its matrix), a `GlyphComponent` by `name_id`, `width_scale`, `use_anchors` and its matrix, anything else by its type name. Anything else at the top level is reported by type only. `side_effect_detected` compares the layer counts and the glyph count before and after.
- Every element listing of the probe also gives `shape_data_type`, the type name of `shape.shapeData`.
- Tests: `stub_listener_tests.py` 3501 → 3520 lines (2350–2355) and 7 version lines, `create_unicode_tests.py` 2 version lines. Mutation run: 9 of 9 caught. Not yet run live.

## Listener v0.155 (2026-11-17; server unchanged at v0.65)

**`/debug/trycomponent`, research for placing a component** (P2.7; the user's approval of 2026-11-17). Names only first (no font needed): `flLayer.addComponent` takes an `flComponent`, which is not a public name, so it is not tried; `flLayer.setGlyphComponents(QList<GlyphComponent>, double width, flPackage, bool colorize, uint flags)` and `GlyphComponent(string name)` (members `name_id`, `transform`, `width_scale`, `use_anchors`) are the first route; `flShape(flShapeData)` with `layer.addShape` the second.
- Gated probe, research only: `go=yes`, exactly one font open, `target` and `source` named `cpp…` and different, `dx` / `dy` whole numbers within ±1000, 6 calls per listener run counted before either glyph is read. The source needs one plain shape with nodes; the target needs an existing layer (a glyph with no layer is refused: the Add Component crash) with at most one plain shape.
- `stage=glyphcomponents`: `GlyphComponent(source)`, its transform set to `QTransform(1, 0, 0, 1, dx, dy)` and read back, then ONE `layer.setGlyphComponents([gc], <target advance width>, <current package>, False, 0)`. `stage=shapedata`: `flShape(<source shape>.shapeData)`, the same transform, then ONE `layer.addShape`.
- Reply: the target's elements (`is_component`, `component_glyph`, `component_layer`, `reference_count`, matrix), counts, outline and advance width before and after; the source's elements and outline before and after; the glyph count; `placed`, `existing_kept`, `source_contours_in_outline`, `side_effect_detected`, `component_placed`. A change goes through `_guard_mark` (mark title "Glyphbridge component"); only a confirmed placement is marked.
- Tests: `stub_listener_tests.py` 3439 → 3501 lines (2340–2349) and 7 version lines, `create_unicode_tests.py` 2 version lines. Mutation run: 19 of 19 caught. Not yet run live.

## Server v0.65 (2026-11-15; listener unchanged at v0.154)

**`move_nodes` notes after MN 1016–1024** (the user's approval of 2026-11-15).
- No `display_note` in a `move_nodes` reply: the listener's shared note gives repaint steps ([DECISIONS.md](DECISIONS.md), 2026-11-13); `person_note` covers the lag.
- `undo_note` in every reply whose outline changed (a verified move, and a re-read that differs with `changed: true`): FontLab's Edit > Undo lists the move but did not move the nodes back (1023); `agent_instruction` ends with "Tell the person undo_note once per conversation." The tool description says the same.
- Tests: `create_unicode_tests.py` 1308 → 1314 lines (37zm1–37zm6) and 13 version lines. Mutation run: 3 of 3 caught. Run live 1025.

## Listener v0.154 and server v0.64 (2026-11-15)

**`move_nodes` verification after the live run** (MN 1001–1015; the user's approval of 2026-11-15, [DECISIONS.md](DECISIONS.md)).
- Listener: no `layer.resetInkBox()` call (no proven effect: 1003–1006); `margins` are FontLab's values as read. Message coordinates print `0`, not `-0` (1002).
- Server: `verified` = the re-read nodes match; `left`, `right`, `ink_width` computed from the re-read nodes (exact curve extents) and FontLab's advance width (`sidebearings_source`); FontLab's own values in `fontlab_sidebearings` with `fontlab_sidebearings_current`; when they lag, `person_note` (one plain sentence) and an `agent_instruction` to say it once. `sidebearings_current`, `extent_check`, `verification_note` and `ink_box_refresh` are gone.
- Tests: `stub_listener_tests.py` 3439 lines (refresh cases renamed, 2334f the `-0` fix), `create_unicode_tests.py` 1306 → 1308 (part 37 rewritten, 37c2, 37k2). Mutation run: 13 of 13 caught. Not yet run live.

## Listener v0.153 and server v0.63 (2026-11-15)

**`move_nodes`, the first edit of an existing outline** (P2.2; design approved by the user on 2026-11-15, [DECISIONS.md](DECISIONS.md)).
- Listener: POST `/glyph/move` `{"name", "moves": [{"contour", "node", "from": {x, y}, "to": {x, y}}]}`, 1–200 moves, no node twice, `to` rounded by rule B (`coordinates_rounded`), `to` = `from` refused. The glyph needs ONE plain shape (`isComponent` and `isComposite` False), no components and an identity shape transform. Every check runs before the first node is touched: index, `from` within 0.001, and a smooth on-curve node newly off its line (draw_path's 2-degree rule; one already off before does not count). Then `node.x` / `node.y`, ONE `layer.resetInkBox()`, the re-read compared node by node (position, kind, smooth flag), and `_guard_mark` (kind `move_nodes`, full guard check, mark title "Glyphbridge move nodes"); the font is marked whenever the outline changed, confirmed or not; nothing is restored. The OUTPUT panel logs `move <glyph>: N nodes`.
- Server: tool `move_nodes(name, moves)` (20 tools), checks everything before sending, needs listener 0.153. Success: `moved`, `nodes_match`, `verified` only when the re-read outline's extent (exact curve extents) equals FontLab's left sidebearing and ink width (`sidebearings_current`, `extent_check`). A re-read that differs returns `moved: false` with `mismatches`, `before`, `after` and an instruction to move back only with the person's agreement; a refusal that changed nothing is a ToolError.
- Not in the approved design, added for safety: the identity-transform refusal (a stored node position must be the drawn one, 638), and the route name `/glyph/move` (GET `/glyph/nodes` is an older debug read).
- Tests: `stub_listener_tests.py` 3364 → 3439 lines (2332–2338), `create_unicode_tests.py` 1266 → 1306 (part 37, tool counts). Mutation run: 12 of 12 caught. Run live 1001–1002: the sidebearings were not current (see v0.154).

## Listener v0.152 (2026-11-14; server unchanged at v0.62)

**`/debug/tryedit&refresh=R`** (P2.2 research, step B2): after a confirmed edit, ONE member of the fixed table `_TRYEDIT_REFRESH` (`contour.update` with `movenode` only, `shape.update`, `shapedata.update`, `layer.update`, `glyph.update`, `layer.changed`, `shape.changed`, `layer.resetinkbox`), called once before `_guard_mark`; the sidebearings before and after it against those the edited nodes give (straight contours only), `refresh_changed_outline` as a side effect. Unknown values and `resetMetrics*` are refused; no refresh after a failed edit. Tests: `stub_listener_tests.py` 3318 → 3364 lines (2321–2331); `create_unicode_tests.py` version lines only. Mutation run: 6 of 6 caught. Run live 989–1000.

## Listener v0.151 (2026-11-14; server unchanged at v0.62)

**`/debug/tryedit`** (P2.2 research, step 2; the editing goal of 2026-11-14, [DECISIONS.md](DECISIONS.md)): ONE edit of a plain drawn glyph per call, `go=yes`, names starting with `edp`, exactly one font open, 8 per listener run counted before the glyph is read. Stages: `movenode` (`node.x`, `node.y`), `addcontour` (a fixed square through `shape.shapeData.addContour`), `removecontour` (`shape.shapeData.removeContour`), `replace` (a fixed triangle through `layer.replaceShape`). A plain glyph: one shape, `isComponent` and `isComposite` False, no components; contours only through `layer.getContours()`, nodes through `getNodeAt`. The reply has the outline before and after, `expected_after`, `mismatches`, `smooth_changed`, the glyph count before and after, `side_effect_detected` and `edited`; a change goes through `_guard_mark` and is marked as "Glyphbridge edit" (new in `_MARK_TITLES`). Never called: `font.update()`, save, `smartMove`, `smartSetXY`, `moveBy`, `decomposite`, `ejectTo`, `shapeBuilder`, `activateBuilder`. Tests: `stub_listener_tests.py` 3262 → 3318 lines (2311–2320: refusals, the four stages, sync and mark, the plain-glyph gate, failure modes, the call cap, spies and a static scan); `create_unicode_tests.py` version lines only. Mutation run: 6 of 6 caught. Not yet run live.

## Listener v0.150 and server v0.62 (2026-11-13)

**The first glyph of a new font with other fonts open** (ROADMAP P0.9; design approved 2026-11-13, [DECISIONS.md](DECISIONS.md)).
- Listener: `_package_layer_name(font, w)` takes the master name from the glyph's own package, `w.package`, with any number of fonts open. It refuses unless `CountFonts()` is a plain whole number of at least 1, the current package and the glyph's package are not null, both `fgId` values are plain numbers and equal, and the old checks hold (one master, `defaultMaster` = `master` = the one name in `masters`, glyph count and units per em). The number of workspace packages is no longer read. `_derive_layer_name` passes the wrapper on; without one the master name is not used.
- Listener: `create_font`'s front check compares the `fgId` of the new and the current package instead of `isEqual` (930, 931); the "double-click the first glyph" note is gone.
- Server: the `create_font` description drops the same sentence.
- Tests: `stub_listener_tests.py` 3252 → 3262 lines (gate cases 760–799b: new refusals 765–767i, accepted 760–760c, direct calls 796 and 796b, the scan 799b; 2304i–j now an unreadable and a bool `fgId`); `create_unicode_tests.py` 1266 lines (version lines and one note fewer in 36z). Mutation run: 11 of 11 caught. Run live 932–936.

## Listener v0.149 (2026-11-13; server unchanged at v0.61)

**`/debug/trypackage?stage=cached&go=yes`** (P0.9 research): the wrappers already in the listener's cache, at most 20, none built; each checked against its key (`fgGlyphId`) and `isValid` first, then ONE read of its package, that package's `isNull`, `fgId`, `glyphsCount`, and ONE `isEqual` against the current package; the run counter of the glyph stage. Tests: 3236 → 3252 lines (2310a–o). Mutation run: 12 of 12 caught. Run live 930, 931.

## Listener v0.148 (2026-11-13; server unchanged at v0.61)

**`/debug/trypackage?name=X&go=yes`** (P0.9 research, read only, any number of fonts open): ONE read of `flGlyph.package` of a glyph of the font in front, that package's reads, ONE `isEqual` against the current package, the font in front's glyph count, units per em and path for comparison, `CountFonts()` and the package count before and after; 20 per listener run. Tests: 3203 → 3236 lines (2309a–ae). Mutation run: 6 of 6 caught. Run live 928, 929.

## Listener v0.147 and server v0.61 (2026-11-13)

**Plainer `create_font` notes and a pointer to the OUTPUT panel** (the user's wording, 2026-11-13; CF 915–922, [DECISIONS.md](DECISIONS.md)).
- Listener: the unsaved note drops "Glyphbridge never saves". For a named font the tab note (with its two-edit Font Info workaround) and the FONTS-panel note ("sometimes even after that") become one: the temporary name may still show in the tab and the FONTS panel, it is only a display delay, Font Info shows the actual names, and saving and reopening should update the display. The temporary name is the creation family, else the creation Full name. "Should": not yet tested, FontLab runs in Demo mode ([ROADMAP.md](ROADMAP.md) P0.3).
- Server: the `create_font` instruction and description ask the agent to tell the person once per conversation that FontLab's OUTPUT panel lists every change with its warnings and is worth keeping open; the description drops the two-step workaround.
- Tests: `stub_listener_tests.py` 3206 → 3203 lines (one note fewer in 2302m, 2306, 2307), `create_unicode_tests.py` 1266 lines (the instruction texts, note counts 5 → 4); text-only change, no new guard path, so no mutation run. Run live 2026-11-13 (923–925): the reply, the instruction and the OUTPUT panel as intended.

## Listener v0.146 and server v0.60 (2026-11-12)

**`create_font` / `POST /font/create {"family"?}`** (ROADMAP P0.3 / P0.4; design approved 2026-11-12, [DECISIONS.md](DECISIONS.md)).
- Listener: ONE `flPackage()` per request, with or without other fonts open and with no per-run cap. Success only when `CountFonts()` went up by exactly one and the workspace's current package `isEqual` the new one; otherwise `created: false` with the reason, and nothing is named or marked. With `family`: `tfn`, `ffn`, `psn`, `sgn` as Build Names gives them, each read back; then the legacy `font.info.familyName`, written only when the font in front still reads the new package's own family; then, only when all five read back equal, ONE `flItems.notifyChangesApplied('Glyphbridge create font', <the package>, False)` (switch `_MARK_CHANGED`). Without `family` nothing is written or marked. `notes` holds what the person must be told (unsaved; the tab title and the FONTS panel lag, with the Font Info workaround of 910; with other fonts open, the first glyph (288) and keeping the window in front); the activity log prints one line and each note in the OUTPUT panel.
- Family check: printable ASCII, no edge space, none of `[](){}<>/%`, and a PostScript name (family without spaces + "-Regular") of at most 63 characters, so at most 55 characters without spaces. This corrects the approved "58 characters", which let the PostScript name reach 66. One check, `_family_name_error`, now serves both this route and the probe `/debug/tryfont?stage=construct_named`, whose own limit of 58 (since v0.142) is gone (the user's approval, the same day).
- Server: `create_font(family=None)`, needs listener 0.146; the same checks before anything is sent; `person_notes` and an instruction to relay every one; with a name, the offer to explain Font Info's Names page (2026-11-11). A font made but not confirmed is reported and counted as a change; an unknown outcome as an uncertain one.
- Tests: `stub_listener_tests.py` 3108 → 3206 lines (2302a–2308d; the probe's 2298c and 2298d now test 56 and 55 characters, 2298r and 2298s are new), `create_unicode_tests.py` 1222 → 1266 lines (36a–36z2, end to end through the real listener included); other output changed only in version lines. Mutation run: 19 of 19 caught (13 listener, 6 server). Not yet run live.

## Listener v0.145 (2026-11-12; server unchanged at v0.59)

**`/debug/tryfont?stage=construct_named&mark=yes`** (NM 912–913, [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8k).
- After the four names read back equal, ONE `flItems.notifyChangesApplied('Glyphbridge test', <the package just made>, False)` on that package object, in the same request; `mark` is off by default and refused when neither empty nor `yes`. No mark when a name assignment failed, none without `flItems`; a mark error is reported in `mark.error` and the construct stays counted. Reason: 912 and 913 showed that this mark brings FontLab's save question back for a font named through the API, with one font open; with several open, which font it lands on is untested.
- Tests: 3095 → 3108 lines (2301a–m). Mutation run: 10 of 10 caught in the new switch, with a clean control run. Run live (914, one run): beside two other fonts only the new font was marked and asked to save.

## Listener v0.144 (2026-11-12; server unchanged at v0.59)

**`/debug/trynames?stage=title`** (NM 902–904, [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8k).
- ONE `flPackage.title_name(True|False)` (`full=yes|no`, default yes), gated by `go=yes`, 3 per listener run, one font open; the reply holds the returned text and `elidedName` before and after. `stage=state` also reads `elidedName` (`elided_name`). Reason: a Full name typed in Font Info changed the tab's title (902) and API writes never did.
- Tests: 3078 → 3095 lines (2300a–q; `title` joins the stage lists and the counters). Mutation run: 10 of 10 caught in the new stage, with a clean control run. Run live (905, 908; three calls, one run each).

## Listener v0.143 (2026-11-11; server unchanged at v0.59)

**`/debug/trynames?stage=info_set`** (NM 879–880, [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8k).
- ONE `flPackage.info.F = V` for F = `openTypeNamePreferredFamilyName` or `openTypeNamePreferredSubfamilyName`, with the value checks of `set`; 3 per listener run. Every `trynames` reply now also reads both (an `info` part, in `changed_readings` too). Refused before any call when the package has no usable `info` object.
- Tests: 3066 → 3078 lines (2299a–l; every state shows the `info` part). Mutation run: 35 of 35 caught in `trynames`, 9 of 9 in `construct_named`, each with a control run. Not yet run live.

## Listener v0.142 (2026-11-11; server unchanged at v0.59)

**`/debug/tryfont?stage=construct_named&family=F&go=yes`** (NM 878).
- ONE `flPackage()`, then in the same request the names Build Names gives: `tfn` = F, `ffn` = F + " Regular", `psn` = F without spaces + "-Regular", `sgn` = F, each read back. Shares the once-per-run limit of `construct`; the flag is set before the constructor runs. F: 1–58 printable ASCII characters, no edge space.
- Tests: 3047 → 3066 lines (2298a–q; the unknown-stage message of 726 changed). Mutation run: 9 of 9 caught, a control run matched. Live 878: all four names read back, but the tab and the FONTS panel showed the old names.

## Listener v0.141 (2026-11-11; server unchanged at v0.59)

**`trynames?stage=refresh` takes `which=applied|readed|added`** (NM 874–876): `flItems.notifyChangesApplied('Glyphbridge test', <flPackage>, False)`, `notifyPackageReaded(<flPackage>)`, `notifyPackageAdded(<flPackage>)`, 3 each per run.
- Tests: 3035 → 3047 lines (2297a–l). Mutation run: 30 of 30 caught, a control run matched. Live 874–876: `applied` turned the font's icon blue; none redrew the FONTS panel.

## Listener v0.140 (2026-11-11; server unchanged at v0.59)

**`trynames?stage=refresh` takes `which=model|properties|changed`** (NM 867–869): `flItems.notifyModelChanged()`, `flItems.notifyPropertiesChanged(<flPackage>)`, `flPackage.changed()`, 3 each per run.
- Tests: 3019 → 3035 lines (2296a–p). The static scan 2212 of `/debug/trynotify` ended at the next probe after it, which now includes `trynames` and its deliberate `changed()`: it ends where `trynames` begins. The fake package prints as `<TNPkg>`, not with a memory address. Mutation run: 27 of 27 caught, a control run matched. Live 867–869: none redrew the FONTS panel.

## Listener v0.139 (2026-11-11; server unchanged at v0.59)

**`/debug/trynames` gains two gated stages** (NM 864–866, [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8k).
- `stage=store&go=yes`: ONE `flPackage.store_font_info(<the package's fgPackage>)`, refused before the call when `store_font_info` is missing or `fgPackage` is not a font object. `stage=legacy_set&field=familyName&value=V&go=yes`: ONE `font.info.familyName = V`, with the value checks of `set` and `read_back_equal` against the legacy field. 3 each per listener run; every name read before and after. An unknown stage now lists all five stages.
- Tests: `stub_listener_tests.py` 3000 → 3019 lines (2295a–s; the counter dictionary gained two keys; the static scan allows one `store_font_info` lookup and the two setters). Mutation run: 23 of 23 caught, a control run matched. Live 864–866.

## Listener v0.138 (2026-11-11; server unchanged at v0.59)

**`/debug/trynames?stage=refresh` takes `which=content|package|packages`** (NM 862, 863).
- `package`: ONE `flItems.notifyPackageUpdated(<package fgId>)`; `packages`: ONE `flItems.notifyPackagesUpdated()`, no argument; `content`, the default, as in 0.137. 3 per `which` and listener run, replacing the shared 6; an unknown `which` is refused before anything is called.
- Tests: 2984 → 3000 lines (2294a–p; the counter dictionary changed shape). Mutation run: 17 of 17 caught, a control run matched. Live 862, 863, 866.

## Listener v0.137 (2026-11-11; server unchanged at v0.59)

**New research probe `/debug/trynames`** (P0.4, a `create_font` that can be given a name; NM 851–861).
- `stage=state`, read only, no `go`: the package's `psn ffn tfn tsn sgn` and `fileName`, and the legacy `font.info` family, style, Full name and PostScript name. `stage=set&field=F&value=V&go=yes`: ONE assignment of one package name; 1–63 printable ASCII characters, no leading or trailing space, no space in `psn`; 10 per listener run. `stage=refresh&go=yes`: ONE `flItems.notifyPackageContentUpdated(<package fgId>)`, 6 per run. Exactly one font open (the gate of `/debug/trysync`); the counter is raised before the call.
- Tests: 2951 → 2984 lines (2292a–2293e). The probe's variable is named `notifier`, not `items`, because 2291v counts the product route's own call text. Mutation run: 12 of 12 caught, a control run matched (the first run without one compared unmasked output, [LESSONS.md](LESSONS.md)).

## Server v0.59 (2026-11-11; listener unchanged at v0.136)

**`get_glyph_sidebearings` no longer claims to show what FontLab's panel shows** (PB2 820, 827, [topics/reading.md](topics/reading.md) §8p).
- The description and the reply's `note` said the values are "exactly what FontLab's editor panel shows". They are FontLab's exact values; its editor panel and font grid bar show sidebearings rounded down to whole units (61.75 as 61, −38.25 as −39). Both texts now say so, and the description tells the agent to give the exact value and say that the panel shows it rounded down.
- Tests: `create_unicode_tests.py` stays at 1222 lines; 9t (the `note`) changed, the rest only in version lines. Text only, no new code path, so no mutation run. Live 829, 830: the reply carries the new note; the description in a Claude Code session after one restart was still the old one.

## Server v0.58 (2026-11-10; listener unchanged at v0.136)

**The `draw_path` texts state the export result** (EX 779–791, [topics/geometry.md](topics/geometry.md) §8g).
- `_OPEN_CONTOUR_INSTRUCTION`: no longer "has NOT been tested"; it now says that FontLab 8.9.5's export (TrueType and OpenType PS, default settings) dropped open contours without a warning, that a glyph made only of them came out empty, that they must be closed or turned into outlines first, and that other export settings were not tested.
- The `draw_path` description says the same in one sentence.
- Tests: `create_unicode_tests.py` stays at 1222 lines; 29d (the instruction) and 29zg (the description check, now "export drops them" and "old 'not been tested' gone") changed, the rest only in version lines. No new code path, so no mutation run. Live 800, 801: the reply carries the new text; the description in a Claude Code session after one restart was still the old one.

## Server v0.57 (2026-11-10; listener unchanged at v0.136)

**The icon note is retired, and a request that changed nothing no longer calls the panel stale** ([DECISIONS.md](DECISIONS.md)).
- `_ICON_MAY_LAG_KERNING = False` (749–753); the `set_kerning` description no longer mentions the icon's lag. The note's code stays and is tested with the switch on.
- Point (1) of a request that changed nothing: "The value was already set, so FontLab was not asked to refresh its KERNING panel." (746).
- Tests: `create_unicode_tests.py` 1217 → 1222 lines; other output changed only in the version lines, 34k and 35e. Mutation run: 15 of 15 caught. Live 748, 754.

## Listener v0.136 / server v0.56 (2026-11-10)

**A kerning write that changed an entry refreshes FontLab's KERNING panel** ([DECISIONS.md](DECISIONS.md), goal 8).
- **Listener:** `/kerning/set` makes one `flItems.notifyPackageContentUpdated(<package fgId>)` after the changed mark, on the package the write used, when at least one entry is known to have changed, also when the request stopped partway. An `fgId` that is not a plain number fitting a `uint` means no call and a reason. The reply gains `fontlab_panel_refresh` (`called`, `reason`, `call_error`). `_REFRESH_KERNING_PANEL = False` switches it off.
- **Server:** forwards the field, type-checked; point (1) of the instruction says FontLab was asked to refresh the panel when the call was made without error; the `set_kerning` description says so.
- Tests: `stub_listener_tests.py` 2924 → 2951 lines, `create_unicode_tests.py` 1204 → 1217; other output changed only in the version lines and the new field. Mutation run: 36 of 36 caught. Live 744–747, 749–753; the failure paths are stub-tested only.

## Listener v0.135 (2026-11-10; server unchanged at v0.55)

**`/debug/trynotify` can pass FontLab's small ids** (research for goal 8).
- `stage=ids` reads the object ids, `fgId` and `fgGlyphId`, and asks `findPackageId` and `isEqual`; `which=font_selected`; `id_from=object|fg` for the calls that take an id; a number that does not fit a `uint` is refused before any call.
- Tests: `stub_listener_tests.py` 2885 → 2924 lines; other output changed only in the version lines, the two new counters and the error wording. Mutation run: 34 of 34 caught, after one added case. Live 736–743.

## Server v0.55 (2026-11-10; listener unchanged at v0.134)

**The icon note, and a truthful reply when nothing changed** ([DECISIONS.md](DECISIONS.md)).
- When a kerning write was marked, the `set_kerning` instruction gains point (4): the changed icon may stay dark until the mouse moves near the font's title, and a dark icon does not mean the change failed; said once per package. `_ICON_MAY_LAG_KERNING = False` retires it.
- When no entry changed, point (2) says the request adds nothing that needs saving, instead of the warning about closing (720).
- Tests: `create_unicode_tests.py` 1192 → 1204 lines, part 33 extended; other output changed only in the version lines and in 33y. Mutation run: 19 of 19 caught. Live 727, 728.

## Listener v0.134 / server v0.54 (2026-11-10)

**A kerning write that changed an entry marks the font as changed** ([DECISIONS.md](DECISIONS.md), S1).
- **Listener:** `/kerning/set` makes one `flItems.notifyChangesApplied("Glyphbridge kerning", <flGlyph>, False)` when at least one entry is known to have changed, also when the request stopped partway. Target: the left glyph of the first changed pair, then its right glyph, then the sides of later changed pairs, never `.notdef`, at most 20 tried; `via_glyph` names it. The loop is shared with the delete's mark (`_mark_through_first`).
- **Server:** `set_kerning` forwards `fontlab_changed_mark`; point (2) of its instruction says FontLab was told when the mark was made, and keeps the old warning otherwise; `save_question_note` follows as for other writes.
- Tests: `stub_listener_tests.py` 2861 → 2885 lines, `create_unicode_tests.py` 1181 → 1192; other output changed only in the version lines and in the new field of the `/kerning/set` replies. Mutation run: 23 of 23 caught. Live 718–721; the fallback to other glyphs, a failed notification and the cap of 20 are stub-tested only.

## Listener v0.133 / server v0.53 (2026-11-09)

**A verified delete marks the font as changed** ([DECISIONS.md](DECISIONS.md), S1).
- **Listener:** after a delete confirmed by the re-read: one `flItems.notifyChangesApplied("Glyphbridge delete", <flGlyph>, False)` on the first surviving glyph that is not `.notdef` and has a modern active layer, at most 20 tried, reported in `fontlab_changed_mark` with `via_glyph`. With none to notify: `called` false and the reason. `_MARK_CHANGED = False` switches it off.
- **Server:** forwards `via_glyph`, type-checked; `save_question_note` follows as for other writes; the `delete_glyph` description explains it.
- Tests: `stub_listener_tests.py` 2843 → 2861 lines, part 33 in `create_unicode_tests.py` 1176 → 1181; other output changed only in the version lines. Mutation run: 14 of 14 caught. Live 688–691c; a failed notification and the cap of 20 are stub-tested only.

## Server v0.52 (2026-11-09; listener unchanged at v0.132)

**`save_question_note` no longer warns wrongly** ([DECISIONS.md](DECISIONS.md), S1).
- **Server:** the note comes only when the mark call was not made or failed. `glyph_has_changes` stays in `fontlab_changed_mark` as information; it read false while the mark worked (668).
- Tests: line counts unchanged; `create_unicode_tests.py` output changed in the version lines and in 33d, 33e, 33j, which lost the note. Mutation run: 6 of 6 caught. Live 670–682: no note on 20 marks; `glyph_has_changes` never read false there; it did in the setup of 688, with no note.

## Listener v0.132 / server v0.51 (2026-11-09)

**Tool writes mark the font as changed** ([DECISIONS.md](DECISIONS.md), S1).
- **Listener:** after a verified, synced write of `create_glyph` with its layer, width, sidebearings, `draw_polygon`, `draw_path` or Unicode: one `flItems.notifyChangesApplied(title, <flGlyph>, False)`, reported in `fontlab_changed_mark` (`called`, `reason`, `call_error`, `glyph_has_changes`). A write that changed nothing, was not confirmed, is not synced or has no layer is not marked and says why. Kerning writes and deletes are not marked. `_MARK_CHANGED = False` switches it off.
- **Server:** forwards the field, type-checked, and adds `save_question_note` to a real change that was not confirmed marked. **Known fault:** `glyph_has_changes` read false while the mark worked (668), so the note can warn wrongly.
- Tests: `stub_listener_tests.py` 2806 → 2843 lines, part 33 in `create_unicode_tests.py` (1159 → 1176); other output changed only in the version lines and the reasons on `create_glyph` without a layer. Mutation run: 33 of 33 caught, after one added case. Live: `create_glyph` only (668, 669); the other writes, the error paths and the skip paths are stub-tested only.

## Listener v0.131 (2026-11-09; server unchanged at v0.50)

**A research probe for S1** ([WATCH-POINTS.md](WATCH-POINTS.md)); no product route changed.
- **Listener:** gated `/debug/trynotify`: `stage=state` reads `isChanged`, `hasChanges`, `hasHistoryStates`, `currentHistoryState()` and `initialHistoryState()` of the package, workspace and one glyph; `stage=call&which=...` makes ONE call from a fixed list of `flItems` notifications, on the class or on `flItems.instance()`. One font open, `go=yes`, 20 state reads and 3 per call in a listener run.
- Tests: `stub_listener_tests.py` 2757 → 2806 lines; other output changed only in the version lines. Mutation run: 25 of 25 caught. Live 659b–667: only `which=changes_applied` on the class was called; the other four calls, `on=instance` and the error paths are stub-tested only.

## Listener v0.130 / server v0.50 (2026-11-09)

**A component is checked on its own and against its source** ([topics/reading.md](topics/reading.md), [DECISIONS.md](DECISIONS.md)).
- **Listener:** for a component only, each outline read adds `ink_box` (one `shape.inkBox()`) and `source_ink_box` (one `layer.inkBox()` on the source's active layer, when its name equals `component_layer`). At most 20 elements; an unreadable box is `{"error"}`.
- **Server:** an outer box that fits with and without the transforms is settled element by element (`element_boxes_checked`). Each component says `source_in_step`: true, false or `"unknown"`. False makes the read `unverified`, gives both boxes and an `agent_instruction`. Both checks cover plain offsets only. `set_glyph_sidebearings` has a `component_note`. An older listener gets the previous behaviour.
- Tests: part 32 in `create_unicode_tests.py` (1109 → 1159 lines); other output changed only in the version lines, the list of `inkBox` calls (1675) and the sidebearing reply. Mutation run: 40 of 40 caught, after three added cases. Live 651–656; the error paths and a vertical offset are stub-tested only.

## Listener v0.129 (2026-11-09; server unchanged at v0.49)

**A research route, `/debug/tryshapebox`** (read only, gated, P1.1; [topics/reading.md](topics/reading.md)).
- **`stage=shapebox`:** one `shape.inkBox()` per element of the modern active layer, used only when `layer.shapes` is a real list of at most 20. **`stage=dependencies`:** one `flGlyph.isUnbindedDependecies()`.
- Both need `go=yes` and exactly one font open, at most 12 per stage and listener run, counted before the call. Layer counts and advance width are compared before and after (`side_effect_detected`). Never called: `bindDependencies`, `update`, `changed`, `resetInkBox`, `font.update()`, save.
- Tests: cases 2130–2168 in `stub_listener_tests.py` (2714 → 2757 lines); other output changed only in the version lines and the list of `inkBox` calls (1675). Mutation run: 23 of 23 caught, after one mutation that had changed a comment was aimed at the call. Live 644–650.

## Listener v0.128 / server v0.49 (2026-11-09)

**`get_glyph_outline` says when a glyph holds a component** (gap found in 607; [topics/reading.md](topics/reading.md)).
- **Listener:** `_describe_modern_glyph` reads `shape.shapeData.componentGlyph` and `componentLayer`, for a component only; a failed read gives `component_error`, never an empty name.
- **Server, modern-first branch:** each element gains `is_component` (`"unknown"` when the flag could not be read) and, for a component, `component_glyph` and `component_layer`; one note per component names its source. When the element list cannot be used, the note says that whether the glyph holds components is unknown.
- **Wording:** the `get_glyph_outline` and `draw_polygon` descriptions are corrected; a description no longer prints `-0` for an offset.
- Tests: part 31 in `create_unicode_tests.py` (1082 → 1109 lines); other output changed only in the version lines and the two "unknown" notes. Mutation run: 23 of 23 caught, after one added case. Live 624–626 afterwards, one master; the failure paths and the `-0` fix are stub-tested only.

## Listener v0.127 / server v0.48 (2026-11-09)

**`create_glyph` gives the new glyph its layer** (the Add Component crash, [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §9; live 612–619).
- **Listener `POST /glyph/create`:** after the glyph is known to exist, in a font with exactly one master, `_create_glyph_layer` creates the layer with the existing `_modern_edit_target(name, create_layer=True)` and syncs it with `_guard_mark`. The reply adds `layer_created` and `layer_name_source`. When no layer can be made (several masters, an unreadable master count, a layer name that cannot be determined, any error), the glyph is still created and the reply adds `layer_note` with the reason.
- **Server `create_glyph`:** forwards these fields, type-checked; with `layer_note` the `agent_instruction` tells the agent to warn the person not to use Add Component on that glyph. The tool description says so. The `draw_polygon` description, which still says a new glyph has no layer, was left unchanged.
- Tests: server and listener part 30 in `create_unicode_tests.py` (1054 → 1082 lines); other output changed only in the version lines. Mutation run: 20 of 20 caught. Live 620–623 afterwards, one master; `layer_note` is stub-tested only.

## Listener v0.126 / server v0.47 (2026-11-04)

**`draw_path` draws open contours** (P2.1; research 586–594, [topics/geometry.md](topics/geometry.md) §8g).
- **The request:** a contour is a point list (closed, as before) or `{"points": [...], "closed": false}` (open, from the first point to the last); `{"points": [...]}` or `"closed": true` means closed. Open and closed contours can be mixed in one call, still one shape into an empty glyph.
- **Rules for an open contour**, checked by the server before sending and again by the listener: 2 to 500 points, at least 2 different positions after rounding; no `c1` / `c2` on the first point (no closing segment); no smooth first or last point (one neighbour). Inner smooth points use the existing check, without wrapping round.
- **Listener `POST /glyph/path`:** builds an open contour with `_path_build_contour(…, closed=False)`; its `closed` flag must read False detached and on the layer, otherwise nothing is reported as drawn; the reply lists `open_contours`; the activity log line counts them ("1 open"). Closed contours are unchanged.
- **Server `draw_path`:** needs listener 0.126 only when a contour is open (refused before sending otherwise); the reply adds `closed` per contour, `open_contours_note`, and an `agent_instruction` to tell the person that open contours have no fill and that what FontLab does with them on export is untested. The tool's input schema takes both contour forms.
- Tests: listener 2090–2122 (2676 → 2714 lines), server 29a–29zz (1018 → 1054); other output changed only in the version lines and the `draw_path` signature (13zf). Mutation run: 17 of 17 killed, both unmutated controls passed. Not yet live-checked at release; live 595–603 afterwards.

## Listener v0.125 (2026-11-04; server unchanged at 0.46)

**`/debug/tryopen`, a gated research probe for P2.1 (drawing open contours).** Does a contour that is never closed stay open once attached?
- `stage=detached|draw`, `name=ocp…`, `kind=line|curve`, `go=yes`. Fixed shapes: `line` the open V of 581, `curve` the open arch of 583. The one-font gate of `/debug/trysync`; at most 6 calls per listener run, counted before anything is created or built.
- `detached` builds the contour with `_path_build_contour(…, closed=False)` and reads it back; the glyph is not touched. `draw` builds it the same way into a glyph whose modern layer is known to be empty (a missing layer is created, as `draw_path` does), attaches it only when the detached contour reads `closed` false with the expected positions and node kinds, reads the layer back (`layer_closed`, `layer_mismatches`, `drawn`), and marks the glyph for the guard. Smooth flags are reported, not required.
- `_path_build_contour` gains `closed=True` (default); `draw_path` and `draw_polygon` are unchanged (stub 2081, 2082).
- Tests: listener 2050–2085 (2636 → 2676 lines); other output changed only in the version lines. Mutation run: 13 of 13 killed, the unmutated control passed. Never run in FontLab at release; live 586–594 afterwards.

## Server v0.46 (2026-11-04; listener unchanged at 0.124)

**Open contours, read** (P1.4; live 581: an open straight V, `verified`; 583: an open cubic arch, `unverified` in 0.45).
- **`_contour_pieces`** parses an open contour (`closed` false) from its first node to its last, with no closing segment; both ends must be on-curve, otherwise the reply says "an open contour whose first or last node is not on-curve". A `closed` flag that is not a bool is named as such. So an open curve gets its exact extents and can be `verified` against FontLab's margins and `inkBox()`.
- **`svg_path`** for open contours, straight and curved, without the closing Z (`_svg_path(…, closed=False)`).
- **Direction:** `direction_computed` is "not applicable (open contour)" and `flag_follows_known_inversion` null; FontLab's own flag stays listed.
- **A note** names the open contours; the `get_glyph_outline` description says how they are read.
- Closed contours are unchanged; the legacy route's "assumed closed" note is unchanged.
- Tests: server 28a–28z (2636 + 58 + 90 + 1018 lines); 14n (an open inner contour, margins of another shape) now reads "does not match" instead of "not computed". Mutation run: 11 of 11 killed, the unmutated control passed.
- Not yet live-checked at release; live 579–585 afterwards.

## Server v0.45 (2026-11-04; listener unchanged at 0.124)

**`set_kerning` polished from the live checks 565–574** ([topics/kerning.md](topics/kerning.md) §14).
- **Whole units:** a value that is not a whole number is refused before anything is sent (FontLab stores kerning in whole units, 567–569); `-12.0` counts as whole.
- **Panel wording** (reply and tool description): FontLab applies the value at once, but the KERNING panel misses a new pair and keeps a listed pair's old value until the person switches to another open font and back (with one font open: File > New Font, then back) or saves and reopens the font (566, 573, 574).
- **A failed pair that changed** names what its entry holds now ("the entry now holds -13").
- **`matched_by`** in the reply, as in `get_kerning`.
- **Messages:** a listener refusal that already says "nothing was set" no longer gets "Nothing was changed." added; `get_kerning`'s refusal ends with a full stop before the font note.
- Tests: server 27za–27zs; 27f and 27p use whole numbers now (2636 + 58 + 90 + 973 lines). Other output changed only in the version lines, 19an / 19ao / 19x28 (the full stop) and `matched_by` in the 27 replies. Mutation run: 9 of 9 killed.
- Live-checked 2026-11-04 (575, 576).

## Listener v0.124 / server v0.44 (2026-11-04)

**`set_kerning`: the first kerning write tool** (glyph : glyph pairs, current master; research KW 542–564, [topics/kerning.md](topics/kerning.md) §13, §14).
- **Listener `POST /kerning/set`** `{"pairs": [[left, right, value], ...]}`: the font and table are matched as `/kerning/pairs` matches them (shared helper `_kern_table_target`; the read itself is unchanged). Refused with nothing set: bad input (HTTP 400; a pair twice, a value that is not a finite number), no font, an unmatched font, a name that is not a glyph, |value| > the package's `upm`, an unreachable `set`. Per pair: the effective value before (shared `_kern_effective`, as the read gives it) and the exact entry, ONE `set(((left, False), (right, False)), float(value))`, then the exact entry and the effective value again. `set` only when the exact entry equals the value and FontLab applies it from the glyph : glyph entry; the first pair that is not stops the request, the rest are `not attempted`. Reply: `before`, `after`, `changed`, `exception_over_class` per pair, `table_size_before` / `_after` / `_as_expected`. Activity log: `kerning A:V: 0 -> -50 (verified)`. No `Update()`, `font.update()` or save.
- **Server tool `set_kerning(pairs, confirmed_large_write)`**: checks names and values before sending; more than 250 pairs need the person's approval; needs listener 0.124. A failed pair raises an error that says which pairs were set and counts the change (or an uncertain one). The `agent_instruction` and the tool description tell the agent to say that the KERNING panel lists such pairs only after save and reopen, that closing asks no save question and loses them, and that Undo cannot take them back.
- Tests: listener 2000–2047 (2018b/c, 2025b/c, 2013b–o); server 27a–27zz (2636 + 58 + 90 + 953 lines). Existing output changed only in the version lines, the read scan 1180 (`target`, a dict) and the tool counts (17 → 18). Mutation run: 28 of 28 killed (a first run left three survivors; cases 2018c, 2025b and 2025c were added).
- Live-checked 2026-11-04 (565–573, [topics/kerning.md](topics/kerning.md) §14).

## Listener v0.123 (2026-11-04; server unchanged)

**`/debug/trykernrefresh`, a gated probe: can the KERNING panel be made to list a pair written through the API?** ([topics/kerning.md](topics/kerning.md) §13).
- `stage=container|update|changed&go=yes`: ONE `flPackage.kerningContainer()`; `update` then calls `fontlab.Update(container)` once, `changed` calls `container.changed()` once. A container that is `None`, null or of unknown null state gets no call. Before and after: the `isChanged` / `hasChanges` flags of the package and the container, and `len()` of the current master's table. The one-font gate of `/debug/trysync`; 6 requests per listener run, counted before the first call. Never `Update()` without an argument, `UpdateAll`, `Update` with the font or package, `container.update`, `remove`, `release`, `setFlag`, the history calls, a kerning setter or `font.update()` (spies and a static scan). No product route changed.
- Tests: listener 1712–1736 and 1718b (2526 + 58 + 90 + 888 lines). Existing output changed only in the version lines. Mutation run: 15 of 15 killed (a first run left one survivor, the uncallable `changed`; case 1718b was added).
- Live 2026-11-04 (553–556): every call harmless; no call made the panel list the pair.

## Listener v0.122 (2026-11-04; server unchanged)

**`/debug/trysetkern`, a gated probe that writes one kerning pair** ([topics/kerning.md](topics/kerning.md) §13).
- `a=A&b=B&value=N&form=tuple|flags&go=yes`: ONE `flPackage.kerning(current master).set(key, value)`, with `form=tuple` the key `(a, b)` and with `form=flags` the key `((a, False), (b, False))`. Before and after: `get(((a, False), (b, False)))` and `len()` of the table; the reply carries `set_returned`, `read_back_matches` and `table_size_changed`. Refused: without `go=yes`; other than exactly one font open; a name that is not a glyph of the font; a name that any group of ONE `getAllGroups()` also carries, or a group list of unknown shape (defect B); a value that is not a finite decimal number or exceeds the package's `upm` either way. When the read before fails, `set` is not called. 10 requests per listener run, counted before the first kerning call. Never `remove`, `clear`, `setPlainPairs` or another setter, `font.update()`, `Update()`.
- Tests: listener 1677–1711 (2496 + 58 + 90 + 888 lines). Existing output changed only in the version lines; the trypkgkern scans 1273 and 1327 now end where the new section starts. Mutation run: 20 of 21 killed; the survivor (`isfinite` removed) is equivalent, since the character rule already refuses `nan` and `inf`.
- Live 2026-11-04 (544–551, 557–560): the `tuple` form works; `set` returns `None`; the pair is saved, and the KERNING panel lists it after save and reopen.

## Listener v0.121 / server v0.43 (2026-11-04)

**The vertical extent checked against FontLab's own ink box; exact quadratic extents** (facts 519–533, [topics/reading.md](topics/reading.md) §8p).
- **Listener `/glyph/outline`** (the modern-only route): `fontlab_ink_box`, from `layer.inkBox()` called once with no argument on the same modern layer, as raw rectangle getters (`left`, `right`, `top`, `bottom`, `width`, `height`), or `{error}`. The outline is answered all the same when the call fails. No legacy member is touched.
- **Server, quadratic extents:** `_cubic_contour_pieces` became `_contour_pieces`, which also parses quadratic contours (implied on-curve points halfway between two off-curve points), and `_quad_extremes` adds each segment's extreme. Quadratic contours get `ink_bbox_exact: true`, an `svg_path` with `Q` pieces, and the horizontal check; contours that mix cubic and quadratic points stay `unverified`. This applies to every modern-layer answer, the stale-view fallback included.
- **Server, vertical check** (`source: "modern"`): the computed box is compared with FontLab's ink box at 0.05, its lower and upper y taken by `min` / `max` (Qt names the sides y-down). `verified` needs both checks (`y_extent_checked: true`, `ink_box_vs_fontlab`); a vertical mismatch is `unverified` with both numbers. The vertical check also decides between the raw and the transformed reading. Without a usable box (an older listener, a failed call, a box that is not the exact extents) the check stays horizontal and `y_extent_note` says why. The `get_glyph_outline` description says so.
- Tests: listener 1668–1676; server 26a–26zz (2443 + 58 + 90 + 888 lines). Existing output changed only in the version lines and 14j (a quadratic contour is now parsed: its true extent no longer matches the fake's margins). Mutation run: 11 of 11 killed.
- Live-checked 2026-11-04 (V121, 534–541): all five test glyphs `verified` with the vertical extent checked, `A` intact after a create.

## Listener v0.120 / server v0.42 (2026-11-04)

**F1: a glyph with modern nodes is read and sync-checked without the legacy layer** (facts 332–496, [topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8l: touching `glyph.layer` or reading `glyph.layers` of a Power Brush glyph, then any `font.update()`, flattens it; `glyph.width`, `glyph.components` and the name are safe).
- **Listener `/glyph/outline`** (`layer=body|active`): when the glyph's modern active layer holds nodes, the reply comes from the modern layer only: `source: "modern"`, `modern_outline`, `elements` (from `_describe_modern_glyph`, without the legacy comparison), `component_count` and `shape_count` from the modern counts. No `glyph.layer`, `glyph.layers`, `bodyLayer`, `findNode` or legacy margins. An unreadable modern node count or outline gives an error, never a legacy fallback. The legacy reader runs only when the modern side cannot be reached, when the modern layer is missing or empty, for `layer=strict|glayer`, and for `modern=no`. Module switch `_MODERN_FIRST` (shipped `True`; the stub tests turn it off for the older legacy-reader cases).
- **Listener `/font/notdef`:** a `.notdef` whose modern layer holds nodes or components is judged from the modern counts (`source: "modern"`); otherwise the legacy check runs as before.
- **Listener sync check** (`_guard_classify`, used by the auto sync after every modern write and by the guard before `font.update()`): after a width or sidebearing write only the legacy `glyph.width` is compared with the modern advance width. Drawings and new layers keep the full check; a glyph registered by one stays "full" while it is remembered (`_guard_register`).
- **Listener `/debug/readmodern?stage=box&go=yes`** (gated): `layer.boundingBox()` and `layer.inkBox()` on the modern layer, as plain rectangles.
- **Server `get_glyph_outline`:** a `source: "modern"` reply gets the element transforms applied by contour counts and is checked against the modern left sidebearing and ink width. Raw and transformed coordinates are both checked; only an unambiguous match is `verified`. `verification.y_extent_checked` is `false` on this route. With `GLYPHBRIDGE_MODERN=0` the legacy reply carries a note that a Power Brush glyph may now be flattened. Older listeners are answered as before.
- Tests: listener 1630–1667; server 25a–25w (2432 + 58 + 90 + 850 lines). Existing output changed only in the version lines and the `/debug/readmodern` stage message. Mutation run: 20 of 20 killed.
- Not yet live-tested.

## Listener v0.119 (2026-11-03; server unchanged)

**`/debug/tryrefresh`, a gated experiment for F1** ([topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8l): can a refresh of only the changed glyph replace the whole-font `font.update()` of the legacy writes?
- `stage=create&name=N&how=Update_flGlyph|none&go=yes`: `font.createGlyph(N)`, then with `Update_flGlyph` one `fontlab.Update` on the new glyph's modern object. `stage=unicode&name=N&value=V&go=yes`: `glyph.unicode = V` (1 to 1114111), then one `fontlab.Update` on that glyph's modern object; nothing is set when the modern object cannot be reached, and no `Update` follows a failed set. The one-font gate of `/debug/trysync`; each mode once per listener run, counted before the first change. Never `font.update()`, `glyph.update()`, `UpdateAll()`, the assign family, delete, save or export (spies and a static scan). No product route changed.
- Tests: listener 1590–1624 (2386 + 58 + 90 + 825 lines). Existing output changed only in the version lines. Mutation run: 13 of 13 killed.
- Live 2026-11-03 (FontLab 8.9.5, 436–453): the probe worked as specified; what it showed is in [LIVE-TESTS.md](LIVE-TESTS.md), F1.

## Listener v0.118 / server v0.41 (2026-11-03)

**PostScript names as FontLab's Font Info shows them (design C, research 291–300).** Test 298 set the PostScript field to `W6aTest-Regular` in Font Info; the legacy `font.info.postscriptFontName` still read `Unnamed1-Regular`, while the font package's `psn` read `W6aTest-Regular` (300).
- **Listener `/font/current`:** adds `package_names` (`psn`, `ffn`, `tfn`, `tsn`, `sgn`) and `package_matched_by`, read from the workspace's current package only when it is proven to be this font: the only font open (`_trysync_target`), or with several fonts the same non-empty path (`_kern_package_by_path`). Otherwise `package_names_unavailable` with the reason (two unsaved fonts, a count that is not a positive number, a null package). Each name is read once; a callable is never called; a value that is not text becomes null and is listed in `package_name_errors`.
- **Server `_clean_font`:** the fixed check that turned any PostScript name starting with "Unnamed" into null is removed. `postscript_font_name` and `postscript_full_name` come from `psn` / `ffn` when available; `postscript_names_source` names the view; `legacy_postscript_*` and a note appear when the legacy view differs. Without the package the legacy values are kept, with a note that this view can lag behind Font Info and why. The `get_current_font` description tells the agent not to call a name "unset" or "a placeholder".
- Tests: listener 1579–1589 and 1585b; server 24a–24h and 24b2 (2328 + 58 + 90 + 825 lines). Existing output changed otherwise only in the version lines and the first `/font/current` line (the old stub has no `CountFonts`). Mutation run: 16 of 16 killed; the first run's two survivors (a count of −1; a differing full name) led to 1585b and 24b2.
- Live 2026-11-03, listener only (FontLab 8.9.5): 301 two unsaved fonts gave `package_names_unavailable` with the path reason; 302 with one font left, `psn` `W6aTest-Regular`, matched as the only font. Server v0.41, live 2026-11-03 (303, through Claude Code, a new unsaved font alone): `get_current_font` gave `Unnamed-Regular` / `Unnamed Regular` with `postscript_names_source` "font package (as FontLab's Font Info shows them)" and no `legacy_*` fields, as predicted.

## Listener v0.117 (2026-11-03)

**One gated `keys()` call for the font-info research.** `/debug/fontdir?stage=keys&attr=NAME&members=PATH&go=yes`: the `memberdir` path rules; the object at the end must have a public, callable `keys`, called once without arguments and only with exactly `go=yes` (otherwise the reply says what it would call). A plain list or tuple of text is returned (at most 200 entries, with the count); anything else by its type only, never iterated. `has_key`, `value`, `asDict` and `del` are never called. Tests 1563–1578; guard check 1033 now reads "read-only but for the gated keys stage". Mutation run: 15 of 15 killed. Live: 297, 298 (`fgStringDict.keys()`, [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §10).

## Listener v0.116 (2026-11-03)

**`stage=memberdir` takes a dotted path of up to 3 steps** (`members=dict.flags`). Each step is a public plain identifier in `dir()` of the step before, read once; a plain value or a callable (never called) ends the walk; `path_types` lists the earlier steps' types. Written with tuples so the older guard scans (1032, 1053) still flag nothing. Tests 1547–1562. Mutation run: 12 of 12 killed. Live: 295, 296.

## Listener v0.115 (2026-11-03)

**`/debug/fontdir?stage=memberdir`:** one member of an attribute's sub-object, names only (type, docstring, public names; no value, no call, no `len`, no container access). Tests 1534–1546. Mutation run: 10 of 10 killed. Live: 294 (`font.info.dict`).

## Listener v0.114 / server v0.40 (2026-11-03)

**No fixed names (decision of 2026-11-03).**
- **Listener:** the delete dialog no longer says "Claude (via Glyphbridge)" and "the current font". `_deletion_text` names the client the request named (the activity log's cleaned `X-Glyphbridge-Client`), or says "A request through Glyphbridge asks …"; the font as family and style (or "a font without a name"), its file name, "not saved to a file yet", or "its file could not be read"; and "1 of N open fonts, the one whose window is in front" when several are open. `_REQUEST_FONT` keeps `saved` and `file` for this; the headers never carry the file name.
- **Server:** `SAVE_SHORTCUT` is read from the operating system at startup (Cmd+S on macOS, Ctrl+S otherwise) and used in `SAVE_REMINDER`, the `save_note` and the 8 tool descriptions that name it; all 17 tools register through `_tool()`, which fills the placeholder.
- Tests: listener 1520–1533 (with 1526b, 1528b); server part 23. Mutation run: 13 of 13 killed. Real MCP SDK: 17 tools, 8 naming Ctrl+S, no placeholder left.
- Live 2026-11-03 (listener 0.118 / server 0.41, FontLab 8.9.5, through Claude Code, a new unsaved font alone, prefixes `w7a_`, `w7b_`): 304 / 307 `create_glyph`, 305 / 308 `delete_glyph` with Yes (2 → 1 glyphs each). The 308 dialog, from the user's screenshot, title "Glyphbridge: Confirm Deletion", default No: "local-agent-mode (via Glyphbridge) is requesting to delete the glyph 'w7b_one' from the font "Unnamed Regular" (not saved to a file yet).", as predicted. 306: `finish_changes` counted 2 changes, reminder with Ctrl+S; the loaded tool descriptions named Ctrl+S. 331 (three fonts, testfont in front): the dialog ended "(file savedtestfont.vfc; 1 of 3 open fonts, the one whose window is in front)", the file name without its path, as predicted ([LIVE-TESTS.md](LIVE-TESTS.md), T5). Not seen live: Cmd+S, a missing client name.

## Server v0.39 (2026-11-03)

**An error reply names its font too (test 277).** The first call after a font window switch failed ("No glyph named …") and carried no font fields, while the server had already recorded the new font, so the switch was reported nowhere.
- **Server:** `_with_font` appends the `font_note` to the message of a `ToolError` raised by the tool, by changing the same exception object (an `OutcomeUnknown` keeps its class and still counts as an uncertain change). Unchanged: errors raised before any listener call, errors without a note (one font, no switch), errors with no font open or from an older listener, and all successful replies. The listener stays at 0.113.
- Tests: server part 22: 22o now prints the message; new 22w–22z, 22w2, 22w3, 22x2 (805 lines). Existing output changed otherwise only in the version lines. Mutation run: 4 of 4 killed (no note appended; a new exception losing the class; the note appended without a `font_note`, killed only by a crash; only `OutcomeUnknown` caught).
- Live 2026-11-03 (tests 282–284, FontLab 8.9.5, two copies of the test font): after one click on the other tab, a read of a missing glyph ended with the switch note ("another font with the same name … from a different file"); the next read showed no `font_changed`.
- Correction to v0.38 below: the font headers never carry the path, but `fontlab_status` and `get_current_font` do report it (test 273).

## Listener v0.113 / server v0.38 (2026-11-03)

**Every reply names its font (goal 5, ROADMAP P0.5 (a)).**
- **Listener:** `_open_font()` and the kerning route remember the font a request used (`_note_request_font`: `font.info.familyName` / `styleName` without control characters, at most 100 characters each; the first 12 hex digits of the SHA-1 of `font.path`, or `none` for an empty or unreadable path; `CountFonts()`). `_build_response()` sends them as `X-Glyphbridge-Font` (family and style, percent-encoded, joined by `/`), `X-Glyphbridge-Font-Key` and `X-Glyphbridge-Fonts-Open` (only when the count is a plain number). `_route()` and `_handle()` forget the font at each request, so `/health`, `/version`, the probes and a request that used no font get no headers. JSON replies are unchanged; the path never leaves the listener.
- **Server:** `_do_request` records the headers of each listener reply; every tool returns through `_with_font`, which adds `font` and `fonts_open`, and `font_note` when several fonts are open, the font has no path, or the font changed. `font_changed` (from / to) compares with the previous tool call in this server process: the path hashes decide when both exist, otherwise the names (two unsaved fonts of the same name cannot be told apart, and the note says so; the same name from another file is named as such). A change inside one call adds `font_changed_during_call`, and on a write `change_target_uncertain`. A refusal still updates the remembered font; an older listener adds nothing.
- Tests: listener cases 1510–1519c, and 1424 now shows `font.info` read with one font open. Server part 22 (22a–22v). Existing output changed otherwise only in the version lines. Mutation run: 23 of 23 killed (10 listener, 13 server); the first run's two survivors (no reset per tool call; names deciding over path hashes) led to cases 22t–22v.
- Live 2026-11-03 (tests 269–272, FontLab 8.9.5): no font open gave no font fields; one font was named without a note; a switch between Arial and the test font was reported in both directions with the note.

## Listener v0.112 / server v0.37 (2026-11-03)

**`get_kerning` with several fonts open (T5).**
- **Listener `/kerning/pairs`:** with one font open nothing changes (`_trysync_target`, the package path is not read). With two or more, the new `_kern_package_by_path` takes the workspace's current package only when the current font's `path` is a non-empty string, the package is not null, and its `path` is the same non-empty string; otherwise it refuses, naming the check that failed, and suggests bringing a saved font to the front or closing the other fonts. `CountFonts()` below 1 is refused. `packages()` is not used on this route. The reply adds `fonts_open`, `matched_by` (`"only font"` or `"path"`) and `family_name` (`font.info.familyName`, or null).
- **Server:** passes `fonts_open`, `matched_by` and `family_name` on (odd values become null). With more than one font open, the instruction says which font was read (the one whose window is in front, matched by its file path) and asks the agent to name it. The tool description no longer says "Exactly one font must be open"; it says the tool reads the font in front and may refuse with several fonts open.
- Tests: listener cases 1447 and 1447b now read (matching paths), new 1447c–1447p (one font never reads the package path; two fonts read it once; differing, empty, `None`, unreadable or non-text paths; a null or unknown package; `CountFonts()` −1; `packages()` unused); every kerning reply line gained the three fields; the static scan lists `path` among the font members read. Server cases 19dn–19ds, and 19x29 checks the new sentence. Existing output changed otherwise only in the version lines. Mutation run: 12 of 12 killed (8 listener, 4 server).
- Live 2026-11-03 (tests 265–268, FontLab 8.9.5): Arial in front read with `matched_by` `path` and its known values; the test font in front read after one click; a new unsaved font in front (3 fonts) refused with the path reason.

## Listener v0.111 / server v0.36 (2026-11-03)

**`/debug/tryfont?stage=state` tells packages apart (T5)**; the server is unchanged.
- The current package is also reported with its `path` and `fileName` (the same `_tryfont_read` as the `construct` stage), because its `name` is empty even for a saved font (test 261). The type name of what `flWorkspace.packages()` returns is reported as `packages_type`; it is never iterated or indexed (an unproven container call, [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §10). The `construct` and `attach` stages show the same fields in their workspace snapshots.
- Tests: cases 732b (a new package: empty path, a failing `fileName` reported as text) and 732c (a saved package: its path and file name, no forbidden call). Existing output changed only in the version lines. Mutation run: 3 of 3 killed (no `path` read, no `packages_type`, `fileName` read from `name`).
- Live 2026-11-03 (T5, tests 262–264, Arial and `savedtestfont.vfc` open): `path` matched `CurrentFont()`'s path in each state, `fileName` ends in `.xfo`, `packages_type` is `list`.

## Listener v0.110 / server v0.36 (2026-11-03)

**One launcher, shown briefly and alike on Windows and macOS.**
- **Server:** reads one level only (`LAUNCHER_LEVELS = 1`): the second name only said how the app itself was opened (Explorer, launchd, a terminal), and Explorer's own names follow the system language. The file name is sent unchanged.
- **Listener:** shows the launcher without one final `.exe` (any case) and in capitals (`claude.exe` -> `CLAUDE`; a macOS name has no extension), at most 40 characters; from an older server's `a < b` only the first name. Lines: `Connected at … - first request (GET /health) from "local-agent-mode" | CLAUDE.` and, for a later new pair, `[glyphbridge] local-agent-mode | CLAUDE` (without a name: `[glyphbridge] CLAUDE`). The Connected line no longer says "(the name the client gave, shortened as in the log)", "started by" or "to this FontLab session".
- Tests: cases 1490 (display rule: `.exe` case, `x.exe.exe`, `é`, `ß`, an older two-name value) and 1491–1497 updated; server part 21 walks give one name. Existing output changed otherwise only in the Connected lines and the version lines. Mutation run: 41 of 42 killed (26 listener, 16 server); the first run's survivor S3 (an unreadable start time on the first launcher accepted) led to the walk case "level 1 start unreadable"; S5 (the venv skip after a name) is equivalent with one level.
- Live 2026-11-03 (tests 240–242, Arial), every line as predicted: the Code tab's `fontlab_status` gave `Connected at 03:16:41 - first request (GET /health) from "local-agent-mode" | CLAUDE.`; `curl` gave `[Glyphbridge] 03:16:55 reads: font info 1`; the Desktop chat (241) gave only `[local-agent-mode > Glyphbridge] 03:17:33 reads: font info 1` (same pair, no second line). Not live: macOS, a second pair in one listener run.

## Listener v0.109 / server v0.35 (2026-11-03)

**Facts only about who sent a request:** no guessed client name, and the programs that started the server.
- **Listener, no guesses:** a line without a client name starts with `[Glyphbridge]` (was `[unknown agent > Glyphbridge]`; test 236 showed the sender was `curl`). The `.notdef` dialog no longer ends with "(Shown once per font per session by Glyphbridge, because an AI agent read this font.)"; it still appears at most once per font and listener run.
- **Listener, launcher:** reads the `X-Glyphbridge-Launcher` header (percent-decoded, control characters removed, at most 90 characters). The first time a client name comes with a new launcher value in a listener run, it prints `[glyphbridge] New client: <name>, started by <launcher>` (without a name: `New client, started by …`), after the pending summaries and in every log mode. The first pair is named in the "Connected" line instead. No header, no line. Summaries still split by client name only.
- **Server:** reads once at startup (never on import) the file names of the two programs above its process, and sends them as `X-Glyphbridge-Launcher: claude.exe < claude.exe`. File names only: no path, argument, environment variable or user name. Windows: one Toolhelp process snapshot plus each process's start time; in a venv, one parent with the server's own file name (the venv launcher) is skipped. A parent that started after its child (a reused process id), or whose start time is unreadable, ends the walk. macOS: libproc `proc_pidinfo`, written and stub-tested, never run on a Mac. Other systems, or any failure: no header. Tool schemas unchanged.
- Tests: listener cases 1490–1499, server part 21 (21a–21f, with a privacy scan of the launcher code). Existing output changed only in the version lines, the 86 `unknown agent` prefixes and the two `.notdef` texts. Mutation run: 33 of 33 killed (17 listener, 16 server; two first survivors led to cases 1491b and the walk "a python further up"). The real Windows calls (`_windows_process_info`) and the macOS calls are not reachable by stubs.
- Before the build, outside FontLab: a research script read `claude.exe < explorer.exe` above the Desktop chat's servers and `claude.exe < claude.exe` above the Code sessions' servers; the built reader gave `powershell.exe < cmd.exe` and `bash.exe < bash.exe` from two shells.
- Live 2026-11-03 (tests 237–239, Arial): the Code tab's `fontlab_status` gave the Connected line with `started by claude.exe < explorer.exe`. The prediction `claude.exe < claude.exe` was **wrong**: the call came through a server the Desktop app started, not the one the Code session started from `.mcp.json` (process list). The Desktop chat (238) gave no new line, as revised: same launcher. `curl` (239) gave `[Glyphbridge] 02:13:19 reads: font info 1`.

## Listener v0.108 / server v0.34 (2026-11-03)

**Two more stages for `/debug/features` (K11)**; the server is unchanged.
- `stage=shape&tag=T&go=yes`: the size, the number of lines that start with `pos`, `enum pos`, a `pos` with a class on the left, `lookup`, `lookupflag`, `script`, `language`, `subtable`, a class definition (`@name =`) or `#`, and the first 300 characters.
- `stage=lines&tag=T&contains=a,b,c&go=yes`: the size, and only the lines that name 1–3 glyph or class names (`A-Z a-z 0-9 . _ - @`, 1–63 characters) as whole words: at most 20 per name, each cut at 200 characters. Only `stage=lines` takes `contains`.
- The same calls, gate, one-font rule and cap (10 requests per listener run, all stages together) as v0.107.
- Tests: cases 1470–1485; existing output changed in the version lines, the reworded go and stage messages (1440–1443) and the scan of 1466 (the helper's local names). Mutation run: 25 of 25 killed (13 of v0.107, 12 new), each by a case, not only by a scan.
- Live 2026-11-03 on Arial: tests 233 (`shape`) and 234 (`lines`), [topics/kerning.md](topics/kerning.md) §11.

## Listener v0.107 / server v0.34 (2026-11-03)

**A gated research probe of the font's OpenType feature code (K11)**; the server is unchanged.
- New route `/debug/features`, from the names-only tests 158 and 230 on Arial (`font.features` is an `fgOTLayout`, `len` 29). `stage=tags&go=yes` calls `keys()` once and returns the tags and their count. `stage=size&tag=T&go=yes` calls `keys()`, then `has_key(T)` only when T is one of the tags, then `get_feature(T)` only when that answers `True`, and returns the size of that feature's code only (characters, lines, lines with the word `pos`), never the text. Tag: 1–4 characters from `A-Z a-z 0-9`. Exactly one font must be open; 10 requests per listener run, counted before the first call; `len(features)` before and after (`side_effect_detected`). Never called: `clear`, `remove`, `set_feature`, `set_prefix`, `get_prefix`.
- Tests: cases 1440–1468; existing output changed only in the version lines. The scan slice of case 1409 now ends before the new probe. Mutation run: 13 of 13 killed.
- Live 2026-11-03 on Arial (FontLab 8.9.5): test 231 gave 29 tags, `kern` among them; test 232 gave `kern` 52,450 characters, 1,558 lines, 1,417 with `pos`; `side_effect_detected` false both times.

## Listener v0.106 / server v0.34 (2026-11-02)

The shown client name leaves out the config entry name; the server is unchanged.
- Claude Code and the Claude Desktop chat both send `local-agent-mode-glyphbridge-fontlab` (tests 225–226), so lines read `[local-agent-mode-glyphbridge-fontlab > Glyphbridge]`. `_act_client` now leaves out `glyphbridge-fontlab` (`ENTRY_NAME`, any capitalization, whole word only, with the separators next to it); a name that is only that is kept. The "Connected" line uses the same short name and says so.
- The startup "Try:" line names the file: "All routes are listed at the top of glyphbridge_fontlab_mcp_listener.py."
- Tests: cases 1434–1436; existing output changed in the version, startup and "Connected" lines. Mutation run: 5 of 5 killed.
- Live check 2026-11-02 (test 229): both lines read `local-agent-mode`, as predicted.

## Listener v0.105 / server v0.34 (2026-11-02)

**"No font open" on every product route (P0.2), and the client's name in the activity log.**
- **Listener, P0.2:** `_open_font()` answers "no font" when `CountFonts()` is the int 0; otherwise `CurrentFont()` decides, as before. The 13 product code paths that called `CurrentFont()` use it, so every product route answers `{"open": false}` without touching FontLab's placeholder font. The kerning route keeps its own check; the debug probes are unchanged.
- **Listener, activity log:** every line starts with `[<client> > Glyphbridge]`, the name from the `X-Glyphbridge-Client` header (percent-decoded, control characters removed, at most 40 characters; `unknown agent` without one). The summaries are printed when the client changes. A read answered `open: false` (replies up to 4096 bytes are checked) is listed under "no font open", not as a read, and adds no kerning pairs. The "Connected" line names the client.
- **Server:** every tool takes the MCP context (`ctx: Context | None = None`, filled in by the SDK; the tool schemas and descriptions are byte-identical to 0.33) and records the app's `title`, else its `name`; every listener request sends it, percent-encoded. `--check` sends `glyphbridge --check`. The name is the app's claim, not checked, and names the app, not the model.
- Tests: listener cases 1420–1433, server part 20 (20a–20f), and an in-memory run with the real MCP SDK. Existing output changed in version lines, printed signatures, the activity prefix and case 761 (now refused as "no font open"). Mutation run: 10 of 10 killed.
- Live checks 2026-11-02 (tests 225–228, FontLab 8.9.5): both Claude apps send `local-agent-mode-glyphbridge-fontlab`; with the only font closed, `fontlab_status` gave `font_open: false`, a width read and a create were refused, and the log read `reads: no font open: font info 1, width 1` and `REFUSED create kn6A: no font is open`; Arial reopened gave the K2 values unchanged.

## Listener v0.104 / server v0.33 (2026-11-01)

**The fix of kerning defects A and B** ([ROADMAP.md](ROADMAP.md) P0.8; the facts it rests on: [topics/kerning.md](topics/kerning.md) §9.7–§9.9).
- **Listener `/kerning/pairs`** reads `flPackage.kerning(current master)` and never the legacy `font.kerning` (defect A). A glyph's classes come from its `kerningLeft` / `kerningRight` group ids, named by ONE `getAllGroups()` per request, only when an id is not 0. Each pair is asked with explicit keys in FontLab's order, glyph : glyph, glyph : class, class : glyph, class : class; the first entry that exists answers (defect B: a plain name tuple is never sent). New fields: `master`, `master_count`, and per result `source` plus `left_class` / `right_class` when a class answered. No entry: value 0, `source` "none"; an entry that holds 0 keeps its source. An unreadable, unlisted or twice-listed class id is an error for that pair. **Exactly one font must be open** (stricter than before, until T5).
- **Server `get_kerning`** needs listener 0.104 (older ones are refused: they can give false zeros and class values). It checks `source` and the class names (anything else is an error entry), passes `master` / `master_count`, says "this master has no kerning at all" only for an empty master's table, and notes when a font has several masters. Timeout `5 + pairs/50` s (was `/100`). The tool docstring and agent instruction tell the agent to report the source and never guess.
- Tests: the `/kerning/pairs` section was rewritten around the master's table (same cases 1140–1225, values unchanged, new fields), plus cases 1430–1459 (order of entries, defect B, explicit 0, Both class, bad ids, class list failures, one font, masters); server part 19 gained 19x01–19x29. Spies abort on the legacy table, a plain key, or any package member outside the allow-list. Mutation run: 39 of 39 killed (29 listener, 10 server).
- Live checks 2026-11-01 (tests 219–223, FontLab 8.9.5): the GUI-kerned test font read every source kind as predicted, a class edit showed at once, two open fonts were refused, Arial's 13 K2 pairs kept their values, and the Desktop agent reported sources without guessing ([topics/kerning.md](topics/kerning.md) §10).

## Listener v0.103 / server v0.32 (2026-11-01)

Research probes for P0.8 step (d) ([ROADMAP.md](ROADMAP.md)); no product route changed; the server is unchanged.
- **New gated probe `/debug/trykerngroups`** (R1): where FontLab keeps a kerning group's members and side. `stage=all&contains=…`: one `flPackage.getAllGroups()`, only the entries whose group or member names equal a token (at most 20; members cut at 50). `stage=modes&contains=…`: the master's `kerning.groups`, one `values()`, and the seven `fgGroup` members of the first and the matching entries, read as attributes; a callable is reported, never called. `stage=glyph&name=N`: the legacy glyph's `kerningLeft` / `kerningRight` (are they group ids?). Only a real Python list or tuple is ever looked into. One-font gate, 10 requests per listener run counted before the first native call, `len` of the master's table and of its groups before and after. Never called: `keys`, `items`, `asDict`, `has_key`, `clear`, `remove`, `rename`, `findGroup`, `deleteGroups`, `autoKern`, any subscript of a native object.
- **`/debug/trypkgkern`** (R2): in `mode=flags`, a side flagged T may name a class. Only the name rule is checked for it, and the reply lists it under `class_names_not_checked`. Tuple mode and F sides still require glyph names.
- Tests: cases 1370–1410 with allow-list spies (any other member, a subscript or an iteration of a fake native object aborts the run) and a static scan, plus R2 cases 1411–1419 (81 lines in all). Existing output changed only in version lines. Mutation run: 40 of 40 killed (the first run left the 20-entry cut of `stage=modes` alive; case 1380b now covers it).
- Live check 2026-11-01 (tests 198–204, FontLab 8.9.5, the step (c) test font): all three stages and the class-name keys answered without a side effect; `getAllGroups()` and `values()` returned real lists, the latter of tuples, not `fgGroup` objects ([topics/kerning.md](topics/kerning.md) §9.9).

## Listener v0.102 / server v0.32 (2026-11-01)

The **activity log** in FontLab's OUTPUT panel ([ROADMAP.md](ROADMAP.md) P6.1). No route and no reply changed; the server is unchanged.
- `_handle` passes every served request and its reply to `_activity_note` before sending. One timestamped line per change: create, delete, Unicode, width, sidebearings, polygon and path drawing, a shown `.notdef` dialog, and every `/debug/...` request with `go=yes`. Lines say "verified" only where the reply's own re-read says so; refusals (400), failures (500), "no font is open", NOT DONE results, declined deletes, unsynced or warned results and probes are always printed.
- Against flooding: a run of verified changes of one kind shows 3 lines, then one "N more like this, all verified" line. Deletes never collapse. Reads (`/health`, `/version` and `/shutdown` excepted) are counted by kind and printed as one "reads:" line, kerning with its pair count. Both summaries are printed before a different change, after 10 s without a request (checked by the poll timer), and at `/shutdown`. *10 s, not the proposed 2 s:* an agent's tool calls arrive seconds apart, so 2 s would break most runs.
- Built only from the request and the reply, never a `fontlab` call; both entry points swallow their own errors. ASCII only. Switch `_ACTIVITY_LOG = "normal" | "writes" | "off"`.
- Tests: cases 1336–1360 (126 lines) with a fixed clock: every route's reply shapes, runs, idle flushes, modes, broken input, a raising print (the reply is still sent), the end-to-end path through `_handle` and `_poll`, a check that every reply field the log reads exists in the listener, and a static scan (no `fontlab` call in the log block). Existing output changed only in version lines. Mutation run: 31 of 32 killed; the survivor (the tick ignoring `pending`) is equivalent.
- Live check 2026-11-01 (test 190, FontLab 8.9.5, a new font): 5 creates, a drawing, 5 widths, an outline read, a declined delete and a refused width gave 14 OUTPUT lines exactly as predicted; the width summary came 10 s after the last request.

## Listener v0.101 / server v0.32 (2026-11-01)

No route changed; the server is unchanged.
- `_poll` stops as soon as `_sock` is `None`. Before, a `GET /shutdown` handled inside the poll loop was followed by `_sock.accept()` on `None`, and FontLab's OUTPUT panel showed an `AttributeError` traceback after "Listener stopped." (seen live). It was harmless: the timer was already stopped and the reply sent.
- The first-request line no longer says "an AI agent (Claude)": any local client can send the first `GET /health`. It now reads "Connected at HH:MM:SS - first request (GET /health) from a local client to this FontLab session."
- The startup "Try:" line listed 7 old routes, the delete route among them. It now names `GET /health` and `GET /version` and points to the route list at the top of the file.
- Tests: cases 1328–1335 (16 lines) drive `_poll` with fake sockets (a `/shutdown` among later requests, a `/shutdown` as the 8th request, a call after `stop()`) and check `start()` and the first-request line. The old code fails case 1328 with the live traceback. Mutation run: 5 of 5 killed.
- Live check 2026-11-01 (test 189, FontLab 8.9.5, after a full FontLab restart): the three OUTPUT lines as predicted, `fontlab_status` read 0.101, and no traceback after `/shutdown`.

## Listener v0.100 / server v0.32 (2026-11-01)

Versions are compared part by part: **0.100 follows 0.99** (the server reads `(0, 100)`).
- The gated `/debug/trypkgkern` replaces `mode=glyph` with `&mode=flags&flags=FF|FT|TF|TT`. It asks `get(((a, flag), (b, flag)))` with F = False and T = True. That's the form `fgKerning.get` named when it refused the `fgKerningObjectPair` of v0.99 (test 183). No `fontgate` object is built any more.
- Tests: the v0.99 section (cases 1311–1329, 24 lines) is replaced by the flags cases 1311–1327 (28 lines); the static scan of case 1273 accepts the probe's own flag table. Mutation run: 9 of 9 killed.

## Listener v0.99 / server v0.32 (2026-11-01)

The gated `/debug/trypkgkern` gets `&mode=glyph` (default `tuple`, unchanged); no product route and no server change.
- `mode=glyph` asks both tables with ONE `fontgate.fgKerningObjectPair(a, b, 'glyphMode', 'glyphMode')`, the documented way to say that a name is a glyph (test 181; defect B, [topics/kerning.md](topics/kerning.md) §9). The constructor comes from the already loaded `fontgate` module (never imported) and is called once, after the request counter; a constructor error or a `None` result means no `get` is called.
- Every reply now carries `mode`. Tests: 25 new lines (cases 1311–1329) and one changed line (case 1232 shows `mode`). Mutation run: 13 of 13 killed.

## Listener v0.98 / server v0.32 (2026-11-01)

One new **names-only probe**; no product route and no server change.
- `GET /debug/moddir` lists names in modules FontLab has **already** loaded: matching module names, matching names inside one module, or the docstrings of one entry (as `/debug/classdir`). `?stage=kerntype` gives the type and module of `font.kerning`. *Why:* test 177 found that `fgKerningObjectPair` is not a name of the `fontlab` module (defect B, [topics/kerning.md](topics/kerning.md) §9).
- It never imports, constructs or calls anything; it needs 1 to 3 filter tokens and never returns a whole module or the whole module list (at most 100 modules, 200 names).
- `debug_class_probe` takes an optional module; `/debug/classdir` is unchanged.
- Tests: 42 new lines (cases 1280–1310). Mutation run: 21 of 21 killed.

## Listener v0.97 / server v0.32 (2026-11-01)

One new **gated research probe**; no product route and no server change.
- `GET /debug/trypkgkern?a=NAME&b=NAME[&master=NAME]&go=yes` reads one pair from `flPackage.kerning(master)` next to the legacy `font.kerning`. *Why:* in live tests 169 and 170, a class pair made in FontLab's GUI was invisible to `font.kerning`.
- Same one-font gate as `/debug/trysync`. At most 20 requests per listener run, counted before the call. The only calls are `pkg.masters`, `pkg.master`, `pkg.kerning(master)`, `len()` and `get((a, b))`.
- Tests: 56 new lines in the listener harness (cases 1230–1274). Mutation run: 31 of 32 killed; the survivor (`len()` returning a bool) is equivalent.

## Listener v0.96 / server v0.32 (2026-11-01)

Housekeeping. **No behaviour change**: a comparison of the parsed code with v0.95 / v0.31 shows it identical apart from the version constants.
- The version history moved out of both module docstrings and into the archive (about 11,000 words).
- The listener's route list is now complete and correct. It covers all 51 registered routes and adds the kerning routes and the `/debug/fontdir`, `/debug/trykern` and `/debug/trygroups` probes. It also fixes a `/version` example that said 0.67.
- One listener comment that pointed at the old history now points at [topics/reading.md](topics/reading.md) §6.
- The test expectations changed in version lines only (30 lines).

## Listener v0.95 / server v0.31 (2026-10-27)

`get_kerning`: no pair cap, an approval threshold at 250 pairs (`confirmed_large_read`), and `POST /kerning/pairs` for large reads. Details: [topics/kerning.md](topics/kerning.md).
