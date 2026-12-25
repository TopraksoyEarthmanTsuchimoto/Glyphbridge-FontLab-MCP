# How Glyphbridge can get better at editing existing fonts

The agent's ranked list of 2026-12-25, made and saved at the user's request. **Item 1 is built; the others are not approved yet.** It follows the earlier list in [ROADMAP.md](ROADMAP.md) P2.13. When an item is built or dropped, say so in its row; the details belong in its topic file.

## The list

| # | Improvement | Today | What you would gain | FontLab research first? | Status |
|---|---|---|---|---|---|
| 1 | **Safer clean-up of points** | Removing one of two doubled nodes can flatten the curve beside it. Missing extremes are found, but not in the form the insert tool needs | Clean-up you can trust | One short live check | **built** 2026-12-25, listener 0.340 / server 0.188 ([topics/geometry.md](topics/geometry.md)) |
| 2 | **Move chosen points by an amount, in several letters at once** | One letter per call, with old and new coordinates for every point. Handles stay behind | "Make all descenders 20 units longer" in a few steps | No, only a live check once built | open |
| 3 | **Before-and-after picture for a list of letters** | The picture shows one glyph; list edits are previewed only in numbers | You judge the whole set by eye before anything changes | No | open |
| 4 | **Accents follow when the letter changes** | Ordinary accents stay where they are, so each must be removed and added again | Raise the x-height and the accents move up by the same amount, keeping your fine placement | No, only a live check once built | open |
| 5 | **List of possibly forgotten kerning** | The design was approved on 2026-12-12 ([DECISIONS.md](DECISIONS.md)), but only the collision list is built | For example, "`Á V` has no kerning, but `A V` does" | No | open |
| 6 | **Letters with two accents** (Vietnamese) | `build_accented_letters` refuses them | 60 more letters from one picture | No, but how designers stack accents must be measured first | open |
| 7 | **Stem weight, overlaps, components into outlines** | No tool | The large design changes | Yes; it may end in "not possible" | open |

**Recommended order:** item 1 first, because it is small and fixes a fault (done); then 2 and 3 together, since one call would then change many letters.

## Notes

- **Item 1 was a fault in our own tool** (seen in FontLab, 4324, 4325). The planning code of `remove_nodes` was run on test shapes outside FontLab: between two curves, a curve became a straight line, about 74 units off. Fixed since; with a listener before 0.340, check the picture (`preview_edit`) before removing a doubled node.
- **Item 2 carries over the change, not the shape.** The arch of `n` matches `h` exactly in only 7 % of 348 installed fonts, and `m` in none.
- **Automatic repair of a whole font dropped in the ranking.** Most finished fonts have no clear mistakes, or only a few ([topics/drawing-problems.md](topics/drawing-problems.md)).
- **Item 7 has a first lead.** FontLab 8's program file names a function, `flPackage.runActions`, that may run its own menu actions, such as "change weight" and "remove overlap". Nobody has tried it.
- **A further idea, not ranked: work on the points selected in FontLab.** One could then say "move these up 10". It needs a short test of whether Glyphbridge can see the selection.

## What the list rests on

The code and records of listener 0.339 / server 0.187, FontLab's public API documentation, and offline measurements of finished, installed fonts; design files may differ. Nothing was tried in FontLab for the list itself, and the measuring scripts were not kept in the repository.
