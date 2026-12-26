# Expanding element transforms, FontLab's Undo, and transforms of a whole glyph

What FontLab does when an element transform is expanded, through its GUI and through the API, and how its Edit > Undo relates to edits made through the API. Everything here comes from research probes (listener 0.218–0.220) and FontLab's GUI, one run each, on plain straight shapes in a font with one master, FontLab 8.9.5 in Demo mode. The tool built on it, `expand_transformation` (listener 0.221 / server 0.98), is in §4. The runs: XT, XT2, XT3 and XT4, 1952–1981 in [LIVE-TESTS.md](../LIVE-TESTS.md); the probes: [server-and-endpoints.md](server-and-endpoints.md) §3; the calls' review state: [FONTLAB-API-RULES.md](../FONTLAB-API-RULES.md); what is still open: [WATCH-POINTS.md](../WATCH-POINTS.md).

## 1. Expanding a transform

- **FontLab's Element > Expand Transformation** moves the element's transform into its nodes and leaves the identity: the stored nodes take the drawn positions, and the outline, the sidebearings and the ink box stay (1956). The command is greyed out on a shape without a transform (1967, 1981). Edit > Undo reverses it (1957).
- **Through the API, `shape.applyTransform()` with no argument does the same** (1959, 1968, 1969, 1972, 1976), offsets included (1972, 1976). It returns `None`. Bottom nodes may read −0.0.
- **Both round the expanded nodes to whole units.** A square scaled, slanted 5° and rotated 15° came out at (136, 54), (387, 121), (338, 398), (87, 330) through the API (1975) and, node for node, through the GUI (1981), where the exact positions were (135.570, 53.646), (386.711, 120.939), (337.904, 397.739), (86.763, 330.446): the outline moved by up to 0.446 units. The rounding happens in the call itself, before the sync (1975). With whole-number results nothing moves (1956, 1959, 1972, 1976).
- **After an API expansion FontLab's transform panel can stay stale** (it showed 150 % after 1959) until a later event; the data is current.
- `shape.applyTransform(<its own transform>)` was built into the probe as a control (`how=own`) but not run live.

## 2. FontLab's history

- **Glyphs, layers, shapes, contours and nodes each list history members** (names only, 1952): `hasHistoryStates`, `currentHistoryState()`, `initialHistoryState()`, `historyStates(bool)`, `restoreHistoryState(uint)` and others. The reads run without a crash and return plain numbers and real lists of numbers (1966). The numbers look like positions in one shared counter.
- **`historyStates(True)` holds the states up to the current one; `historyStates(False)` holds the undone ones too** (1970). The lists are not in a fixed order (1966, 1969).
- **A GUI edit records a state on the shape** (1967). The glyph holds its own states; the layer held states only once (1972).
- **An API edit records no state** (1968), also between `flItems.notifyEditActionStarted()` and `notifyEditActionFinished()` (1969, both returned `None`).

## 3. The change mark and Edit > Undo

Glyphbridge's change mark, `flItems.notifyChangesApplied(title, …)`, is what makes FontLab ask to save after a tool write ([server-and-endpoints.md](server-and-endpoints.md) §2). Its title also becomes an Edit menu entry, title-cased ("Undo Glyphbridge Expand", 1961; "Glyphbridge Move Nodes", 1023).

| Mark | Where FontLab records a state | Edit > Undo after an API expansion |
|---|---|---|
| standard: `(title, <glyph>, False)` | the glyph only (1968, 1969) | the glyph's history steps back, the outline stays expanded: nothing visible is reversed (1962, 1970) |
| `(title, <glyph>, True)`, recursive | the glyph, the layer and the shape (1972) | **reversed**: transform and nodes restored; Redo restores the expansion (1973, 1974) |
| `(title, <shape>, False)` | the shape only (1976) | **damaging**: the transform is restored but the nodes are not, so the old transform applies to the expanded nodes (1977). Never used in a tool ([FONTLAB-API-RULES.md](../FONTLAB-API-RULES.md) §9) |

- **Undo restores values in single precision:** m11 1.4700000286 for 1.47, x 170.0000029 for 170 (1973), the same after an accidental GUI Undo (1979). The panel then showed a right sidebearing of −465 for 464.0000086.
- **Why the recursive mark works,** as read from the history values: before the API edit, the shape's current state is the one its last GUI edit recorded (1968, 1969); the recursive mark records the state after the edit on top of it, so Undo has the earlier state to return to. Whether this holds after other writes (widths, drawing, node moves, components, kerning) is untested.

## 4. The tool, `expand_transformation`, live (XT5 1982–2024)

One run each, one master, Demo mode; the design: [DECISIONS.md](../DECISIONS.md) (2026-11-26 and 2026-11-27); every step: [LIVE-TESTS.md](../LIVE-TESTS.md).
- **The preview predicts FontLab's rounding exactly:** the tool maps each node by the transform and rounds it to the nearest whole unit; FontLab stored the same numbers on a rotated and slanted square (1994) and on a cubic curve.
- **Control points are rounded too** (1999): (618.69, 101.79) became (619, 102). Research had seen only on-curve nodes rounded.
- **Edit > Undo takes the tool's expansion back, and Redo brings it again** (1990, 1991): the Edit menu names it "Glyphbridge Expand Transformation", the mark's title. After a list of three glyphs, what one Undo reverses was not tried.
- **What it leaves alone:** a component beside the expanded shape and its source glyph stay unchanged (2004, 2005).
- **macOS, FontLab 8.4.2** (listener Mac fork 0.223 / server 0.99, 2026-11-30, 3045–3048, one run, one straight shape scaled 133 %, one master): the preview predicted the stored nodes, the expansion was `verified`, and Edit > Undo and Redo behaved as above; Undo again restored single-precision values.
- **In FontLab's window** (3043 and the user's observation): the TRANSFORM panel at the right rewrites the nodes; the element bar under the glyph sets the element's transform, which can be expanded.

## 5. What FontLab does to a whole glyph (TG 4023–4033)

Research for a transform tool ([ROADMAP.md](../ROADMAP.md) P2.12 (b)), one run each on one straight glyph with one master, by FontLab's window; every step: [LIVE-TESTS.md](../LIVE-TESTS.md).
- **Order and signs:** scale, then slant, then rotation (computed from the matrix of 1975); a positive slant leans right, a positive rotation turns counterclockwise.
- **Rounding:** every node to the nearest whole unit, as a computed matrix with one rounding at the end gives.
- **Two ways, two results:**

| | TRANSFORM panel | Tools > Actions |
|---|---|---|
| turns or scales about | the reference point of the outline's box | with bottom left and Baseline: 0,0 |
| advance width | stays | Scale with "Scale metrics": scaled; Slant, Rotate: stays |
| anchors | stay | Scale (with "Scale metrics") and Slant (with "Slant anchors"): follow, rounded; Rotate: stay |
| glyph guides | stay | Scale: follow; Slant, Rotate: stay |

- **A flip in the panel keeps the contours' directions** (4027): the nodes are mirrored and their order reversed, the start node stays, as `contour.reverse()` leaves it (3116). It flips about the center of the box, whatever the reference point.
- **Edit > Undo after an action** brought back the outline (after Scale the guide too) but not the width or the anchor (4030, 4032); the width had been set through the API, so whether FontLab always does so is open.

## 6. Moving an anchor through the API (TA 4034–4039)

By probe, one run each ([LIVE-TESTS.md](../LIVE-TESTS.md)); the calls: [FONTLAB-API-RULES.md](../FONTLAB-API-RULES.md).
- **`anchor.point = QPointF(x, y)` moves an anchor in place,** on a master that is not current too; nothing else on the glyph changes. The tool is to use it, with whole units (agent's choice): it keeps the anchor, its order and its formula, where removing and adding makes a new one.
- **An axis with a formula cannot be moved:** FontLab's sync puts it back and keeps the formula, which goes on following the width. The tool is to leave that axis alone and name the anchor (agent's choice, not yet reviewed).
- **A guide with a formula** gives an `flExpression` object; the tool leaves it to FontLab, which moved it with the new width (4054). Its `expression({})` gives the text (4062); the tools read it since listener 0.327 (4063–4070), and `add_component` keeps the guide and its formula (4067–4069).
- **`guide.applyTransform` scales a glyph guide.**
- **An open glyph's canvas can keep drawing the anchor at its old place;** the ANCHORS & PINS panel shows the new one.

## 7. The tool, `transform_glyph` (listener 0.325 / server 0.176, TT 4040–4056, TC 4057–4061)

The design: [DECISIONS.md](../DECISIONS.md), 2026-12-25; every step: [LIVE-TESTS.md](../LIVE-TESTS.md). The listener maps the exact positions step by step and rounds once, so the nodes equal FontLab's own for scale, slant, rotation and flip (§5).
- **Whole glyph:** about 0,0, a mirror about the center of the outline; the width follows a horizontal scale, anchors every step, guides a scale. **Named contours:** about their own center; the rest stays. **`about`:** any point; the width then stays.
- **Components:** a whole glyph that holds one is only moved, the component's offset with it. Scaling the source changes every glyph that uses it.
- **Taking it back:** `undo_contours` for the outline, `set_glyph_width` for the width, `edit_anchors` for the anchors (since listener 0.329).
- **On every master** each uses its own center; masters that do not match are refused only when contours are named.

## 8. Many glyphs in one call, `edit_glyphs`, and composites (listener 0.328 / server 0.178, LA 4072–4115)

**What FontLab does with a composite when the left sidebearing of a part changes** (typed in its window, 4077, twice): the part's component gets the opposite offset, so the composite keeps its look, spacing and width. An automatic layer is rebuilt from its parts and follows (4078), also after a tool's change (4079), both sidebearings (4177). Without a recipe FontLab does not rebuild it but keeps its look (4177); the tools do the same since listener 0.332 (4185). New Glyph builds `Aacute` with ordinary components; Glyph > Auto Layer makes it automatic. A right sidebearing touches no composite (4074).

**The tools do the same** (4080–4082, 4088, 4098–4100): `set_glyph_sidebearings` and `edit_glyphs` find every glyph that uses the changed one, set its component's offset back through its own transform (a scaled or mirrored one too), and read each back. Only the master edited is touched.

**`edit_glyphs`:**
- **Transform:** parts first, then the glyphs that use them. All parts of an accented glyph must be in the list; its offset is then mapped by the steps without their move, so accents land within a rounding unit or two (177 glyphs of Arial, slant 10°: 0.94 units at most). Glyphs outside the list that use an edited one change too and are named.
- **Sidebearings:** composites first, then their parts, so a glyph and its composite in one list each move once (4083).
- **FontLab's lag:** after a transform FontLab's own margins are old for a while. Plain glyphs are therefore measured from their nodes; a composite whose numbers fit no part as drawn is recognised (4086).
- **Composites left behind (4094), and why:** the listener keeps an index of the glyphs during a request, or a big font takes seconds per glyph. When the check right after `fontlab.Update` takes the glyph from that index, FontLab does not carry the edit on to the glyphs built from it, even for a list of one; when it fetches the glyph from `font.glyphs` again, it does (4107–4112, with a control on the same copy of Arial). A walk through the glyphs before the `Update`, at the change mark or at the end of the request did not help. Why FontLab behaves so is not known.
- **What the tool does about it:** each edited source gets the `shape.applyTransform()` of [masters.md](masters.md) §19 on the current master too; then every glyph built from it is checked, and one still behind gets its own width written again. 747 glyphs checked, none behind (4096); on untouched letters none either (4114). Fetching each glyph afresh gave the same outlines but took 19 s instead of 3.4 s (4113).
- **The tools for one glyph are not concerned:** `move_nodes`, `transform_glyph` and eight others left no composite behind, on a used and on a freshly opened copy of Arial (4104, 4106).
- **Time:** 177 glyphs: slant 3.4 s; left sidebearing 20 s, since every composite is synced once for each part that changes. FontLab does not answer meanwhile.

**Kerning** can take up a sidebearing change so that kerned pairs stay as they are: `keep_spacing` ([kerning.md](kerning.md) §21).

**Linked sidebearings** (`=name` typed in FontLab; SL 4181–4191, listener 0.332 / server 0.182): FontLab takes the value from the link at each sync, per master. A write to a linked side does not last, so the tools refuse it; a glyph linked to the changed one follows. A composite with a link of its own first gets its component moved back, then the glyph is synced and the link moves the composite as a whole: in the other order its accent ends up off center (4183). After a transform of a linked glyph the reply can only warn (`linked_metrics`, 4190).

## 9. Changing anchors, `edit_anchors` (listener 0.329 / server 0.179, AE 4116–4125)

- **Calls:** `anchor.point` to move, `addAnchor` of a new `flPinPoint`, `removeAnchor`. A rename makes a new anchor at the same place and removes the old one, so it comes last in the list.
- **Words** (left, center, right; bottom, middle, top) measure the ink as drawn, components and curve extremes included, from the nodes, so FontLab's lagging boxes do not matter. An accent in the glyph counts.
- **Accented letters:** one with an automatic layer follows at once: `Aacute` moved its accent by the 40 units its base's anchor moved (4118). Without a matching pair of names FontLab placed the accent elsewhere, and back when the name was back (4119, 4120). Ordinary components do not move; the reply names the glyphs.
- **Taking it back:** the reply holds each anchor's old place; `edit_anchors` sets it again. A removed anchor's formula is lost.
- **On every master** each glyph is measured on that master (4121, 4125).
- **Time:** 177 glyphs of Arial, 3.5 s (4124).

## 10. Copying an outline, `copy_outline` (listener 0.330 / server 0.180, CO 4151–4162)

- **Independent, not a reference:** the contours are built anew from the points read, never from the original's shape data, which FontLab would share. A later edit of one leaves the other alone (4154).
- **Exact points:** `flContour(points)` rounds; x and y set on each node afterwards keep fractions ([geometry.md](geometry.md)). Order: build, curves or point types, smooth flags, points on the curve, control points. The limits of the drawing tools (whole units, number of points, the 2 degrees of a smooth node) do not apply.
- **Everything is read, checked and built once, detached, on every master before a glyph is made.** At the end contours, elements, anchors, guides and width are read back, and the original is compared with what it was.
- **Components** go through `add_component`, one by one. Each is compared with its glyph as it is now: FontLab can hold the original behind its part, and then the two look different (4152; `behind_note`).
- **Beside an outline:** into the glyph's only plain shape, so that a counter cuts; as a new shape when there are several, or a transformed one. The number of contours must match, so the same call cannot add twice (4155).
- **Time in Arial (4,652 glyphs):** 1.6 to 1.9 s for a new glyph, 0.7 s beside.

## 11. The same points in many glyphs, `shift_points` (server 0.189, SP 4351–4364)

- **A zone or numbers.** A zone (`above`, `below`, `left_of`, `right_of`) takes the same place in every glyph; its edge itself is outside. A cubic control point goes with its node, a TrueType one by its own place. With `points` the control points beside a named node go along.
- **Would a zone fit real letters?** Offline, 285 upright installed fonts, 2 % of the em: longer descenders leave all curves even in 98 % of letters with PostScript curves and 82 % with TrueType ones, a higher x-height in 92 and 85 %. `y` fails most, then `v w x z`, and `a s` in TrueType fonts. The edge decides: Arial's `g` breaks at −40 and works at −18, so the refusal names the nearest edges that work (4359).
- **No kink in any glyph.** A node beside a curve whose sides are in line within 2 degrees must stay so, marked smooth or not (4360); the listener alone looks at marked ones only. One glyph that fails stops the call.
- **Only what was shown, once:** the plan (font, master, every point with its place) must equal the last preview's. So a repeated call moves nothing twice (4353).
- **In an italic, move along the slant.** In Arial Italic, 100 straight down broke the curves of `g`, `j` and `y`; with 21 to the left as well `g` and `j` stayed even, and only `y` needed another edge (4376–4379). Raising `m` and `n` by 40 likewise needed 8 to the right (4381, 4382).
- **Taking back:** the zone moved along when it holds exactly the points that moved, else their numbers. Exact but for points that stood on a fraction of a unit.
- **What stays:** widths, guides, Font Info's heights; accents and anchors before listener 0.341 / server 0.191 (§12). The reply names the glyphs built from the changed ones, nested ones too.
- **The picture:** at most 60 glyphs a page, the result grey, today's outline red where it differs; of a straight line only the stretch the new outline does not cover (server 0.190, 4383, 4384). For `edit_glyphs` the steps are worked out in the server as the listener does them, before rounding (4357).
- **Time:** 200 glyphs of Arial, 23 s; a preview that expects more than 40 s refuses and says how many fit.

## 12. Accents that follow their letter (listener 0.341 / server 0.191, AF 4388–4395; NL 4396–4405)

- **The rule:** in a glyph built from a changed letter, a part whose lowest point is at or above the letter's middle follows when the letter's top moves; one whose highest point is at or below it, when the bottom moves; by exactly the shift, sideways included. A letter's top moves when all its highest points do, so raising one of two stems moves no accent.
- **Accents on accents:** a glyph whose accent followed is itself a letter with a moved top for the glyph built from it (`aringacute`). An accent on one that stays, stays.
- **Anchors** of the letters and of the glyphs built from them follow by the same rule; one exactly at the middle stays. An axis with a formula, or a name held twice, is left and named.
- **Left and named (`accents_left`):** a part across the middle that is no letter (`uni037C`); an accent drawn in the outline; a scaled or turned letter; a brush; an automatic layer, which FontLab rebuilds by the anchors.
- **What it rests on** (offline, 222 installed fonts, 52 families, each counted once): of the parts beside a letter 81 % stand in the upper half, 17 % in the lower, 2 % across, most of them second letters. Letters of like height carry an accent at exactly the same height in 89 % of pairs. Between letters 60 or more units (of 1000) apart the accent stands a little closer to the taller one, 16 at the median.
- **The way back** uses the list of what followed; once all is back the list is dropped (server 0.192), since after a call that had stopped it left accents out (4401). After another shift or a restart of the AI app the rule decides afresh, and in digraphs such as `ij` a few anchors can differ (4393).
- **The listener** sets each component's offset (`shape.transform`, scale and turn kept) and reads the glyph back. The outline of a component whose source is itself built from others is not compared (4389, 4397).
- **FontLab redraws in two steps** (4399, 4400): after an outline changes on the current master, glyphs built from it show it at once, those built from these, at any depth, only at the next `fontlab.Update` of any glyph. So since listener 0.342 every request of any tool that changed ink ends with one more `Update` of the glyph it wrote last.
- **Time:** the lowercase of Arial with 171 accented letters and 987 anchors, 9 s.

## 13. FontLab's Undo can delete what Glyphbridge added (DC 4515–4522, UL 4524–4531, US 4532–4542, 2026-12-26)

**In the Font window, undoing the first step FontLab has recorded for a font brings back the font's first state,** as it was opened or created. Glyphbridge's writes are not in that history, so they go with it. The usual way there: Glyphbridge adds glyphs or kerning, the person then uses one FontLab command and undoes it.

- **Lost:** every glyph and kerning pair added by our tools; in a font made with `create_font` everything, its name included. **Redo does not bring them back** (4516, 4517, 4521).
- **Kept:** a new width on a glyph that was there before (4521). Outlines, anchors, Unicode values and kerning groups were not tried.
- **Undoing any later step keeps the font's glyphs and kerning,** also what our tools added after it (4527, 4530, 4531); only the glyph that step ran on can go back to an earlier state (4534, 4535).
- **Not caused by our actions:** FontLab's own Contour > Remove Overlap was enough (4518). `remove_overlaps` and `adjust_stems` lead there too, through the Undo entries they leave (4517).
- **The order is that of time, not of the selection:** with `ac1x` selected, Undo took back `ac2x` (4517). Until server 0.198 the `undo_note` of `remove_overlaps` said "the letter in front", which holds for a glyph window only.
- **How to see it:** `flPackage.currentHistoryState` is 0 until FontLab has recorded a step.

**What does not help:** a change mark on the whole font, plain or recursive. The menu shows it, but the position stays 0 (4524, 4525).

**What helps** (built in listener 0.350 / server 0.198):
- **A recording step:** one of FontLab's own actions with Undo on, on a glyph where it changes nothing. The person's own Undo then no longer reaches the first state (4529, 4530; 0.04 s with 4,653 glyphs). The step shows as "Undo Action: Remove Overlap"; undoing the only one still empties the font, several give as many harmless presses (4531).
- **`do_undo` false** for our actions: no entry at all (4526), so they need a `take_back` of their own.

**As built** (`_undo_step` in the listener):
- After a request that changed the font, once its reply is sent, Adjust Stems runs with a rule no stem meets (`9999-9999=+1`), at most once in 5 seconds per font, **ten times at the first change in a font.** One step would itself be the first one: a single Undo right after our work then lost it (4540), where without steps Undo is greyed out (4541). With ten, nine Undos lose nothing and the tenth everything (4542). The entry reads "Undo Action: Adjust Stems". It succeeded when `currentHistoryState` moved.
- **Undoing a step puts the glyph it ran on back as it was at that glyph's step before** (4534, 4535). So the glyph is chosen in this order: `.notdef` and others our tools have not written; one unchanged since its own step; one that never took a step, the one written longest ago first; the rest. In a font drawn wholly with Glyphbridge one glyph can still lose its last edits that way. After a restart of the listener it no longer knows what was written.
- No glyph can take it in a font without one that has a layer; glyphs of components, Power Brushes and automatic layers are passed over. If a step ever changes its glyph, no more are made in that listener run.
- `/changes` tells the steps, the glyph and the last result (`undo_step`).

**What stays:** the steps only put more presses before the loss; undoing the oldest still removes our work, and that way did not exist in an opened font before 0.350. A real cure would renew FontLab's first state after our work. `flPackage.checkInitHistoryState(uint)` is a candidate by its name alone; never called. `finish_changes` tells the agent never to advise that. Whether saving alone helps is not tested.
