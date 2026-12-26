# How Glyphbridge can get better at editing existing fonts

The agent's ranked list of 2026-12-25, made and saved at the user's request. **All seven items are built.** It follows the earlier list in [ROADMAP.md](ROADMAP.md) P2.13. When an item is built or dropped, say so in its row; the details belong in its topic file.

## The list

| # | Improvement | As of 2026-12-25 | What you would gain | FontLab research first? | Status |
|---|---|---|---|---|---|
| 1 | **Safer clean-up of points** | One of two doubled nodes goes without changing the shape; a missing extreme comes with the number the insert tool needs. Before, a curve could be flattened | Clean-up you can trust | One short live check | **built** 2026-12-25, listener 0.340 / server 0.188 ([topics/geometry.md](topics/geometry.md)) |
| 2 | **Move chosen points by an amount, in several letters at once** | `shift_points`: up to 200 letters in one call, by a zone or by point numbers, handles included, and it can be taken back. Before, one hand-worked call per letter | "Make all descenders 20 units longer" in a few steps | No, only a live check once built | **built** 2026-12-25, `shift_points`, server 0.189 ([topics/transforms-and-undo.md](topics/transforms-and-undo.md) §11) |
| 3 | **Before-and-after picture for a list of letters** | `shift_points` and `edit_glyphs` (slant, scale and the like) show all letters, 60 a page, the outline before the change in red. Before, only numbers | You judge the whole set by eye before anything changes | No | **built** with item 2, also for `edit_glyphs` |
| 4 | **Accents follow when the letter changes** | `shift_points` moves the accents and the letters' anchors along, in the same picture and call. Before, each accent had to be removed and added again | Raise the x-height and the accents move up by the same amount, keeping your fine placement | No, only a live check once built | **built** 2026-12-26, listener 0.341–0.342 / server 0.191–0.192 ([topics/transforms-and-undo.md](topics/transforms-and-undo.md) §12) |
| 5 | **List of possibly forgotten kerning** | `find_forgotten_kerning` lists pairs whose look-alikes are kerned, and accented letters that miss their base letter's kerning. Before, only the collision list was built | For example, "`Á V` has no kerning, but `A V` does" | No | **built** 2026-12-26, server 0.193 ([topics/spacing.md](topics/spacing.md) §11) |
| 6 | **Letters with two accents** (Vietnamese) | `build_accented_letters` plans them too: two accents that do not touch stand as in the letters with one, a tone at a circumflex or breve is a draft by a measured rule. Before, it refused them | 60 more letters from one picture | No, but how designers stack accents was measured first | **built** 2026-12-26, server 0.194 ([topics/accented-letters.md](topics/accented-letters.md)) |
| 7 | **Stem weight, overlaps, components into outlines** | `remove_overlaps` and `adjust_stems` let FontLab's own actions do it, with a picture first. Before, no tool | The large design changes | Yes, done 2026-12-26 | overlaps and stems **built** 2026-12-26, listener 0.346 / server 0.195, italics listener 0.347 / server 0.197 ([topics/font-actions.md](topics/font-actions.md)); components into outlines **built** 2026-12-26, `components_to_outlines`, listener 0.365 / server 0.204 (§8 there) |

**Next:** nothing chosen; the last tool still has to run through Claude Code. FontLab's Undo in the Font window can still throw work away; `restore_lost_work` puts it back ([topics/transforms-and-undo.md](topics/transforms-and-undo.md) §13, §15).

## Still open in the built items

- **Items 1 to 3** ran live as a script and, on 2026-12-26, through Claude Code (CL 4365–4374, [LIVE-TESTS.md](LIVE-TESTS.md)), items 2 and 3 also on Arial Italic (IT 4375–4384). Not run: other AI apps, an italic with cubic curves, macOS.
- **Item 1:** a doubled pair marked smooth on both nodes, and one doubled on every master, were not seen live. A segment of 1 unit has no rule of its own, only advice.
- **Item 2:** one master per call. Where a zone's edge cuts through a curve the letter refuses, and the tool names edges that work; such letters need a call of their own.
- **Item 4** ran live as a script and through Claude Code (AF 4388–4395, NL 4396–4406). Accents follow in `shift_points` alone: a letter changed with another tool or by hand leaves them behind. After a large raise the gaps need a look: designers often set an accent closer to a taller letter.
- **Item 6** ran live as a script and through Claude Code, in one font (TA 4415–4423, TD 4424–4428). Missing: an italic, a design file, other AI apps. Capitals come out taller than many designers', who flatten the accents there.
- **Item 5** ran live as a script and through Claude Code (FK 4407–4414). It finds about a third of what was hidden on purpose; values that merely look inconsistent are not searched for.
- **Item 7** ran live as a script and through Claude Code (OJ, LN 4460–4491; stems that lean, and so italics, SL 4492–4509): Bahnschrift with 12 masters, an italic, test fonts. In an old-style italic (Caslon) FontLab finds only part of a letter's stems. Diagonal strokes keep their thickness, so `v w x y k` have to be done by hand. Missing: a design file.
- **Item 3:** no picture for sidebearings, widths or anchors. The red line ran along the sides of a stem that only got longer; put right in server 0.190 (4383–4385).
- **To confirm:** the agent's choices marked "not yet reviewed" in [DECISIONS.md](DECISIONS.md).

## Notes

- **Item 1 was a fault in our own tool** (seen in FontLab, 4324, 4325). The planning code of `remove_nodes` was run on test shapes outside FontLab: between two curves, a curve became a straight line, about 74 units off. Fixed since; with a listener before 0.340, check the picture (`preview_edit`) before removing a doubled node.
- **Why item 2 carries over the change, not the shape:** The arch of `n` matches `h` exactly in only 7 % of 348 installed fonts, and `m` in none.
- **Automatic repair of a whole font dropped in the ranking.** Most finished fonts have no clear mistakes, or only a few ([topics/drawing-problems.md](topics/drawing-problems.md)).
- **A further idea, not ranked: work on the points selected in FontLab.** One could then say "move these up 10". It needs a short test of whether Glyphbridge can see the selection.

## What the list rests on

The ranking: the code and records of listener 0.339 / server 0.187, FontLab's public API documentation, and offline measurements of finished, installed fonts; design files may differ. Nothing was tried in FontLab for the list itself, and the measuring scripts were not kept in the repository.
