# One edit on every master (`all_masters`)

What the tools with `all_masters=true` do on a font with several masters, and what is not known. Seven outline tools since listener 0.297 / server 0.149, six more since 0.301 / 0.151 (§5). Why it is built so: [DECISIONS.md](../DECISIONS.md) (2026-11-27 and 2026-11-28, fonts with several masters). Tests: ALL 3556–3565 and, from Claude Code, ALL2 3566–3578, on harder glyphs ALL3 3579–3593 and ES 3594–3597 ([LIVE-TESTS.md](../LIVE-TESTS.md)). What masters are and when they match: [masters.md](masters.md) §1 and §21.

## 1. The tools

`insert_nodes`, `remove_nodes`, `convert_segments`, `set_smooth`, `reverse_contours`, `set_start_point`, `remove_contours`. Each names something that every matching master has, by contour and node number. A tool that needs coordinates of its own on each master (drawing, `add_contours`, `replace_contours`, `move_nodes`, `add_component`) is called once per master.

`transform_glyph` (listener 0.325) takes `all_masters` too, each master about its own center; on a whole glyph the masters need not match (4049). `edit_anchors` (listener 0.329) takes it for words, renames and removals, each master measured on its own outline; the masters need not match (4121, 4125). `copy_outline` (listener 0.330) takes it for whole glyphs; the masters need not match (4160). `remove_overlaps` (server 0.195) takes it in its own way: every master a glyph is drawn on, one after another, a glyph it cannot clean left alone and named while the others go on ([font-actions.md](font-actions.md) §3).

## 2. What a call does

1. **One master's numbers.** The entries are those of the master named in `master`, or of FontLab's current one (`read_from` in the reply).
2. **All masters must match,** as a plain `match`. A line against a curve is refused, since its node numbers differ; so are a likely other start point and a likely other contour order, since the numbers may name other places.
3. **Each other master's coordinates** are found by the same contour and node numbers.
4. **Every check of the tool runs on every master** before the first change. One refusal refuses the call, and names the master.
5. **The edits,** one master after another in the font's order, each by master name, re-read, synced and marked as changed by the tool's own code. FontLab's current master stays (3563).
6. **The reply:** `per_master` with the places on each master, `after` for `read_from`, and `masters_match`.

- **`set_smooth`** passes over a master where the node is as asked already (`already_so`), and refuses when it is so on all (3564).
- **`remove_contours`** asks once in FontLab, naming all masters. After the Yes everything is read again; when any master changed meanwhile, nothing is removed. Run live: a Yes (3562, 3573), a No (3576) and no answer (3575). FontLab's window took no edit while the question was open (3578, one run, Windows), so the check after the Yes is a safety net, stub-tested only.
- **On a font with one master** the flag changes nothing.
- The whole edit counts as one change in `finish_changes`.

## 3. A failure halfway

The call stops at the first master that fails and puts nothing back. `masters_changed`, `stopped_at` and `not_reached` name the masters, and `before` holds the old outlines of those changed. Seen live once (3588): `Regular` changed, the call stopped there, `Bold` and `Light` untouched.

## 4. Limits

- **`remove_contours` that takes a shape's last contour** needs listener 0.300; before, the call stopped at the first master (3588, 3595).
- **Matching is partly a judgement** ([masters.md](masters.md) §21): about one swap of two contours in ten is missed, and so is a start point moved a little on a contour of many nodes. The edit would then land in another place on one master. `per_master` shows the places; the agent is told to compare them. For `reverse_contours` it was empty until server 0.150 (3570, 3574).
- **FontLab's Edit > Undo** is not expected to take the edit back; not tried.
- **Time:** 100–167 ms for three masters, 121 ms for a contour of 400 nodes (3565). More masters were not tried.
- **After `set_smooth`** the outline read can be `unverified` on every master, because FontLab's ink box lags after a node edit (3564).

## 5. Components, expansion and kerning groups (0.301 / 0.151)

`remove_component`, `expand_transformation`, `create_kerning_group`, `change_kerning_group_members`, `rename_kerning_group` and `remove_kerning_group`. None names node numbers, so each has its own condition. Everything is checked on every master before the first change; then one master after another, by name; it stops at the first failure and puts nothing back. Run live ALL4 3598–3613, as a script.

**`remove_component`.** The entries give one master's offsets; each other master's own are read. Every master needs the same elements in the same order (count, kind, component source); outlines need not match. A source used twice is refused unless every copy is named. `master` says whose offsets were given.

**`expand_transformation`.** The preview lists every master; `apply_with` carries every master's shapes and transforms, and a changed one refuses the call (3605). A master with nothing to expand is passed over; none anywhere refuses. Same element rule as above. `master` is refused. One **Edit > Undo** took back only the master shown (3603, one run). A mirrored transform on one master gave `masters_match` "different" after the expansion (3604).

**Kerning groups.** A new group needs its name free on every master; the other three need the same side and members on every master (refused on a difference, 3608). With `existing`, the other groups concerned must be the same everywhere. `remove` asks one question naming all masters and reads everything again after a Yes (3610–3612). Kerning values stay each master's own. `master` is refused. The 30-glyph and 250-member approval limits count each item once.

**Not run live:** a failure halfway, a font with one master and the flag, `existing` `move` or `keep`, `pairs` `keep`, a list of glyphs, an edit while the question is open, an AI app.
