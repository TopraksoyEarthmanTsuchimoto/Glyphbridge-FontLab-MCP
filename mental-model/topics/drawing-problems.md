# Drawing problems: `find_drawing_problems`

The read-only tool (listener 0.319 / server 0.170, DP 3844–3869, [LIVE-TESTS.md](../LIVE-TESTS.md)) and the offline scan its rules come from: 435 installed font files (293 TrueType, 142 PostScript), up to 500 glyphs each, 287,638 contours ([scripts](../../scripts/drawing-problems-research/README.md)). Sizes are in thousandths of the em. Word budget: 1,000.

## What the scan found

- **Clear mistakes are rare:** 273 of 433 fonts have none in the glyphs read. Two nodes in one place: 51 fonts that are not variable; an outline that doubles back by 5 or less: 38; a few contours against the font's direction: 32; the same contour twice: 2; a contour that shows nothing: 1. Contours of one point: 70 TrueType fonts, some perhaps marks for hinting (contours of two points, and PostScript fonts, were not counted). These are facts about the files; what FontLab keeps of them: below.
- **One seen and confirmed in the files:** in four Rubik fonts the outline of `E` runs opposite to `F` and `H`.
- **Everything else is also a way of drawing.** Extremes without a node, segments of 1 unit, lines just off straight and slight kinks occur in most fonts: fixed limits would name 12 glyphs in 100 of the median font.
- **A font is consistent with itself:** of 431 fonts, 164 have a node at every extreme and 147 miss under 2 %; script and brush fonts miss 10 to 90 %, on purpose. With each font's own habit as the measure the median falls to 4 glyphs in 100, and to 2 without the kinks.
- **How sure the kinds are:** of 20 enlarged examples of each, extremes, 1-unit segments, lines off by 1 unit and short steps back looked like leftovers in most; slight kinks could not be told from intended corners, so they are only counted.

## The rules

- **Mistakes, always listed:** nodes within 0.01 units; a step back of 0.5 to 5, measured along the outline to the next real corner; the same nodes twice; a contour whose removal changes less than 1 square unit of the filled shape; an outer contour against the direction of most others (at most a tenth of them); closed contours of one or two nodes.
- **Probable leftovers:** an extreme over 2 beyond its neighbouring points; a segment up to 1.1 long; a line over 40 long and up to 1.1 off straight. Listed when at most 2 % of the font's extremes or contours have the kind, or in at most 20 places; else one line under `habits_of_this_font`.
- **Several masters:** nodes and contours count only where they meet on every master that has the same nodes. Bahnschrift has 316 doubled nodes on `Regular`; all part on another master, and none is told (3852). Overlaps are not reported.
- **Not judged:** the direction of contours that cross others or themselves; contours inside components (their source glyph is checked); Power Brush shapes.
- **"Shows nothing"** compares exact areas: the plane is cut at every node and every crossing. A test of the contour's own edges alone called the bar of an unmerged `Ш` invisible; five fixed lines per strip missed gaps between crossing strokes.
- **Stray points are those FontLab holds, not those in the file.** Opening three installed TrueType fonts, FontLab 8.9.5 dropped every contour of one point: 11 in Arial (3654), 60 in Calibri Light Italic, 9 in Liberation Mono Bold (3863–3868). It kept the eight contours of two points in the last, and the tool names them. Finding none therefore says nothing about contours of one point in the file.
- **The tool's description says so since server 0.171.** Before, it said that a stray point in a finished TrueType font "can be a mark for hinting": meant for contours of one point, which FontLab dropped in the three fonts seen.
- **An extreme at a point TrueType leaves out** (39 % of the TrueType fonts) is not counted.

## From a finding to its repair

Since listener 0.340 / server 0.188 (DN 4324–4350, [geometry.md](geometry.md)): a doubled node goes with `remove_nodes` without changing the shape; a missing extreme comes with the `fraction` that `insert_nodes` takes (none where it cannot put a node: a contour with one node on the curve, or nearer than a hundredth of the segment to its end).

## What was checked

- **Offline, with the final build:** 32,807 contours of 435 fonts and 71,033 random drawings of overlapping strokes against independent code: no contour wrongly said to show nothing, no wrong direction. A few hidden contours that share an edge go untold. Steps back: the same places as a second implementation in 97,399 glyphs.
- **In FontLab:** the raw contours equal the font files in 1,906 glyphs of two fonts (3845). FontLab's FontAudit panel names the same places for its Empty line, Short segment, Not horizontal and Extremum, and says nothing about turned, hidden and repeated contours, a step back of 4 and a kink of 6 degrees (3847).
- **Through Claude Code (3854–3868):** seven fonts, each whole-font reply equal to the one of the server code run as a script. Calibri Light Italic: 4,965 glyphs (2.4 s as a script), 272 findings on three pages, all where the same rules find them in the font file.

## Not known

- Design files (`.vfc`, `.ufo`), PostScript fonts and a contour of one node drawn in FontLab; and larger fonts live: judging takes about 23 s for a font of 20,000 dense glyphs, so a call may stop at 30 s and say so.
- **FontAudit through the API:** `flGlyph` and `flLayer` have `getAuditInfo()`, `hasFontAudit()` and `updateAudit(list(int))`, `flPreferences` has `fontAuditTests()`; names only (3844), none called.
