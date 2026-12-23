# Refusal register: retired rows

Rows moved out of [topics/refusals.md](../topics/refusals.md) once no tool refused their case any more, with the date and the live run that closed them. The evidence stays in the file each row links to.

## Moved on 2026-11-26, after MS 1857–1895 ([LIVE-TESTS.md](../LIVE-TESTS.md))

The rows as they stood, with "stub-tested only" replaced by the live run and the last two columns brought up to date.

| Case | Refused by | Handled by | What would lift it | Evidence |
|---|---|---|---|---|
| Several shapes in the glyph | none since listener 0.215 / server 0.94 (before: `move_nodes` WX 1688, `add_contours` AD2 1684 and WX 1686, `remove_contours`) | `move_nodes`, `add_contours` (`shape` with two or more plain shapes), `remove_contours`, all 0.215 (live MS 1857–1895; research ED8 1815–1827, ED9 1836–1837); `add_component`, `remove_component` | lifted: MS 1857–1895 | [geometry.md](../topics/geometry.md) |
| Components beside the edited shape | none since listener 0.215 for components moved by an offset (before: `move_nodes` 1021, `add_contours`, `remove_contours`, refused as several shapes, RX4 1791, RX5 1802–1804) | `move_nodes`, `add_contours`, `remove_contours` 0.215 (live MS 1857–1895; research ED8 1815–1827); `add_component`, `remove_component` | lifted: MS 1857–1895 | [reading.md](../topics/reading.md), [geometry.md](../topics/geometry.md) |

## Moved on 2026-12-23, after MK 3326 and 3332 ([LIVE-TESTS.md](../LIVE-TESTS.md))

| Case | Refused by | Handled by | What would lift it | Evidence |
|---|---|---|---|---|
| Intended collisions on a font with several masters | `mark_intended_collisions` and the scan's marks read (listener 0.246; the scan then reports the marks as not read) | none | a run on two masters (decision B) | [spacing.md](../topics/spacing.md) §9 |

## Moved on 2026-12-23, after CM 3369–3375 ([LIVE-TESTS.md](../LIVE-TESTS.md))

`add_component` beside existing content, the last tool in the row, runs on several masters since listener 0.277.

| Case | Refused by | Handled by | What would lift it | Evidence |
|---|---|---|---|---|
| A tool not yet run on a font with several masters (decision B, 0.224) | `add_component` beside existing content only: the build fails there (3339, refused live 3345) | every other glyph and kerning tool, on FontLab's current master: MM 2046–2062; since 0.274 `add_component` into an empty glyph, `remove_component`, `expand_transformation` (CM 3337–3348); since listener 0.270 the ten outline tools (MX 3274–3305); since 0.272 `get_kerning_groups`, `remove_kerning`, class sides, the four group tools and `mark_intended_collisions` (MK 3317–3332) | another way to build the component, then a live run on two masters | [masters.md](../topics/masters.md) §15–17 |
