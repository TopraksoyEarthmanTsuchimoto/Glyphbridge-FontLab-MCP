# Decisions archive

Superseded decisions, and decisions no longer relevant to current work. Active decisions: [DECISIONS.md](../DECISIONS.md).

| Date | Decision | Reason | Superseded by |
|---|---|---|---|
| 2026-10-27 | From "kerning", the threshold, full text: **There are no hard limits, but there is a threshold at 250 pairs.** Above it the agent must warn the person, say how many pairs and why, and ask. Only after a yes may it repeat the call with `confirmed_large_read=true`. | The user's words: "Let there be no hard limits and let there be a threshold at 250." | 2026-12-16: 750 pairs for a kerning read; 250 stays for writes, removals and groups |
| 2026-12-14 | From "the collision list built first, `scan_kerning_collisions`" (server 0.119): **built without remembering a clash the person marks as intended; the reply says so.** | Where that mark is kept was open; R5's Segoe Script (923 flags, most of them its joins in the agent's reading, not yet judged by the person) shows it matters. | "Likely and unlikely collisions" (2026-12-14), built in server 0.120 / listener 0.246: the marks are stored in the font and the scan leaves them out. Moved here on 2026-12-15. |
| 2026-12-05 | How the Power Brush risk is told (listener 0.232 / server 0.104), full text: **The person is told in two places: the root README's "Known risk: Power Brush glyphs", and the agent once per conversation, before the first `create_glyph`, `delete_glyph` or `set_glyph_unicode`, in every font; the same facts in both, without repeating "never saves", which the README and every tool description already say.** | The user's choices: the README informs before anyone installs, the chat when it matters; the wording names the tested sequence as an example, since which FontLab step arms a glyph is open, and covers glyphs already drawn with the brush. Not chosen: FontLab's OUTPUT panel. | Superseded on 2026-12-07 by "the Power Brush issue is told by the root README alone" (server 0.107). Moved here on 2026-12-07. |
| 2026-12-04 | A temporary F1 fix: no legacy display refresh (listener 0.230 / server 0.103), full text: **`create_glyph`, `delete_glyph`, `set_glyph_unicode` and the legacy width route never call `font.update()` (option 1 of three), until a final design after the deferred research.** *Reason:* the user's choice, with no time for the research first; DL4 (2388–2405) and DL3a (2307) kept an armed Power Brush glyph intact without the call; the update guard's skip was already in use. Not chosen: `delete_glyph` alone (option 2), an agent warning with no code change (option 3). **The agent warns the person once per conversation, before the first `create_glyph`, `delete_glyph` or `set_glyph_unicode`, what will definitely happen and what could happen; each reply that changed the font repeats it, also from `set_glyph_width`'s rare legacy route. In every font, not only fonts with Power Brush glyphs; temporary: it goes, or keeps only its grid part, once R-E proves the save question and the final design is built.** *Reason:* the user's requirement with option 1, and choice (a) after a coherence check: the grid may lag and the save question is untested in every font, a brush glyph may be drawn later in the conversation, and detecting one needs a whole-font read. Consistent with "speak only about real issues" (2026-11-21): a possible loss of work, said once, where it matters. `finish_changes` stays the one bold save reminder per package. | As given in each part. | 2026-12-05: the display refresh is back, the risk told in the README and in chat ([DECISIONS.md](../DECISIONS.md)). Moved here on 2026-12-05 |
| 2026-11-30 | The Mac visit stays on FontLab 8.4.2: **The visit continues with the FontLab 8.4.2 installed on that Mac; results there are recorded with that version.** | The user's choice, after the agent recommended 8.9.5 so that macOS would be the one difference from Windows. A failure there may come from the version. | No longer relevant: the visit ended on 2026-12-03. Moved here on 2026-12-03, at the end of the documents check. |
| 2026-11-27 | Save tests wait for a later computer, also on the Mac, full text: **The Mac visit ([archive/MAC-SESSION-PLAN-visit-2026-11-30.md](MAC-SESSION-PLAN-visit-2026-11-30.md)) ran macOS-specific tests only. File > Save and save-question tests are put off, although FontLab there can save; they may run on a third computer later.** Reading the save reminder's Cmd+S is not a save test and stays. | the user's choice, to spend the Mac time on macOS questions. | no longer relevant: the Mac visit ended on 2026-12-03 (moved 2026-12-04); this PC is covered by "research on a PC where FontLab cannot save" (2026-11-11) |
| 2026-11-21 | From "the `.notdef` notice", first bullet, full text of its second sentence: **A missing or empty `.notdef` reaches the person through the chat (the agent's instruction) and one line in FontLab's OUTPUT panel, once per font.** | The user's choice: the dialog blocked FontLab and the call, repeated the chat, and made agents avoid `get_current_font`; OUTPUT is the place for Glyphbridge warnings (2026-11-13). | 2026-11-24, "speak only about real issues": an empty `.notdef` only in a mature font |
| 2026-11-21 | From "the `.notdef` notice", the urgency bullet, its first sentence in full: **Urgency by the font's state, not the person's skill: missing is always flagged clearly; empty is called a likely oversight only in a mature font, otherwise one light sentence.** | The user's choice over kerning and a glyph count. | 2026-11-24: otherwise not raised |
| 2026-11-21 | From "the `.notdef` notice", the explanation bullet: **`create_font`'s reply mentions the new font's empty `.notdef` once.** | The user's choice. | 2026-11-24: no mention |
| 2026-11-21 | From "the `.notdef` notice", full text: **Experts switch the automatic checks off with `GLYPHBRIDGE_NOTDEF_WARN=0`, documented in the install guide; `check_notdef` still answers on request.** | (none given) | 2026-11-24: a setting for scripts, documented in topics/server-and-endpoints.md only |
| 2026-11-21 | From "self-closing dialogs, the design": the `.notdef` notice was one of the self-closing dialogs ("OK (44)" on its button), and **a `.notdef` notice that closed by itself counts as shown for that font; the agent tells the person in the chat.** | The user's choice; otherwise the notice could return at every tool call. | "The `.notdef` notice: no dialog from reads" (2026-11-21, [DECISIONS.md](../DECISIONS.md)): the notice is no longer a dialog. |
| 2026-11-18 | One layer for every `add_component` target (listener 0.187 / server 0.74), full text: **Both routes, both forms, accept only a glyph with exactly one layer, the active one; anything else is refused before any change.** | In NB 1353 an empty active layer beside a full one took the empty route, and the component named that layer as its source's. The user chose this rule (A) over requiring only the master layer active (B): it is the rule proven in 1351. | Not superseded: in force. Merged on 2026-11-18 into "`add_component` for a glyph that is not empty" ([DECISIONS.md](../DECISIONS.md)). |
| 2026-11-18 | `add_component` for a glyph that is not empty (listener 0.186 / server 0.73), full text: **`add_component` is extended, not joined by a new tool:** an empty target keeps its route, a target with content gets the temporary-layer route inside the same request (`placement`). *Reason:* one tool for agents; run C showed the route is safe only when nothing falls between its steps. **A failure partway restores the glyph fully:** the components the call added are removed with `removeShape`, the temporary layer removed, the width written back, and a re-read confirms (`restore.restored`). *Reason:* `removeShape` is proven exact (RM, RC); a half-built glyph is left to nobody. **A target may hold contours, components and Power Brush shapes; Power Brush was researched first** (listener 0.185, PB 1328–1345). No `inkBox()` is called on a brush shape. **The full sync check for every target, brush targets included.** *Reason:* PB-F kept its brush through two updates; one rule for all writes. F1 is not isolated: a brush flattened in later use reopens this. **Both forms on a target with content,** with the list form's rules (soft limit 30, no underscore names). The list form there is stub-tested only until its first live check. | The user's answers, one question at a time; the build approved as proposed. In the build, the reply field is `placement` (`route` already existed), and each new component names its source's own layer. | Not superseded: in force. Merged on 2026-11-18 into "`add_component` for a glyph that is not empty" ([DECISIONS.md](../DECISIONS.md)); the list form ran live in NB 1350. |
| 2026-11-18 | Placing components into a glyph that is not empty (research, listener 0.180–0.184), full text: **Scope: a target holding contours, components or both.** *Reason:* the user's choice. **Not by the recipe build on that glyph:** it replaced the layer's contents (NE 1268, [topics/reading.md](../topics/reading.md)). **Routes in this order: a temporary layer in the target glyph; then setting the shapes aside and putting them back; then a component shape made directly. A scratch glyph only if all three fail.** | The user's choice; a scratch glyph would need a hidden delete in every call (the F1 risk of `delete_glyph`) and could be left behind by a failure. | Not superseded: in force; the scope widened to Power Brush shapes (0.185 / 0.186). Merged on 2026-11-18 into "`add_component` for a glyph that is not empty" ([DECISIONS.md](../DECISIONS.md)). |
| 2026-11-13 to 2026-11-18 | Word budgets raised by the user's choice, full text: **CURRENT-STATUS.md 2,500, then 2,750, then 3,000; DECISIONS.md 2,500, then 2,800; PROJECT.md 1,000; MARKDOWN-MAP.md 1,000; WATCH-POINTS.md 2,500; WHAT-WORKS.md 2,250, then 2,500, then 3,000 (2026-11-18, at 2,426 words).** Nothing was trimmed or moved for any of them. **CHECKLIST.md 1,500 (from 1,400), 2026-11-17,** after its tidy-up (row 85 split from row 83, a status legend) reached 1,411 words; chosen over moving "How to test a scenario" to RUNBOOK.md. **DECISIONS.md 3,000 (from 2,800, the active part), 2026-11-17,** at 2,722 words, before the design of `remove_component` adds its entry; nothing was trimmed or moved. **DECISIONS.md 3,500 (from 3,000, the active part), 2026-11-18,** at 2,984 words; nothing was trimmed or moved. **CHECKLIST.md 1,750 (from 1,500), 2026-11-18,** at 1,492 words, after the NB results (1346–1353) were added to row 85; nothing was trimmed or moved. | The user's choice each time. | Not superseded: in force. Condensed on 2026-11-18 into "Word budgets" ([DECISIONS.md](../DECISIONS.md)); current values in [MARKDOWN-MAP.md](../MARKDOWN-MAP.md). |
| 2026-11-17 | The WHAT-WORKS.md budget, second raise of the day: **The word budget of [WHAT-WORKS.md](../WHAT-WORKS.md) is 2,500 (was 2,250).** Nothing was trimmed or moved for it. | the user's choice, with the file at 2,176 words after the consistency fixes of 2026-11-17. | condensed on 2026-11-17 into "2026-11-13 to 2026-11-17: word budgets raised by the user's choice" ([DECISIONS.md](../DECISIONS.md)) |
| 2026-11-17 | The CURRENT-STATUS.md budget, second raise of the day: **The word budget of [CURRENT-STATUS.md](../CURRENT-STATUS.md) is 3,000 (was 2,750); the reference totals in [MARKDOWN-MAP.md](../MARKDOWN-MAP.md) are now 13,150 and 12,650.** Nothing was trimmed or moved for it. | the user's choice, with the file at 2,700 words after the consistency fixes of 2026-11-17. | condensed on 2026-11-17 into "2026-11-13 to 2026-11-17: word budgets raised by the user's choice" ([DECISIONS.md](../DECISIONS.md)) |
| 2026-11-17 | `add_component`, several components (design, not yet built), full text: **A list per call:** a new `components` parameter (`component`, `x`, `y` each); the single form stays, one form per call. • **Soft limit 30:** tested at 2–5, 15 and 30, the sizes between assumed safe. Above 30 the first call changes nothing; the agent tells the person that only up to 30 was tested, asks, and repeats with a confirmation flag after a yes. **No hard ceiling** but the listener's request-body size. • **Repeated sources allowed.** • **The width is read before, written back after, and confirmed.** • **A failure partway: placing stops, then the auto layer is switched off, the recipe cleared and the width put back;** each component and step reported, nothing else restored. • **The element reader gets no element limit and reports its timing,** replacing both 20-element caps, none with a recorded reason: `_COMPONENT_BOX_MAX` (v0.130, `get_glyph_outline`) and `_TRYSHAPEBOX_MAX_SHAPES` (v0.129, `add_component`'s source, the probes). | (1) one recipe build placed them all (1110–1177). (2) the user's rule, with Chinese characters in mind; the ask-first precedent of kerning reads. (3) separate components, each movable alone (1172–1177). (4) FontLab set 500 every time (1110–1172). (5) no proven way to remove a component (1090). (6) above 20 `source_in_step` was "unknown" (1168); 30 boxes took under 10 ms. For all: the user's answers, one question at a time. | Not superseded: built in listener 0.174 / server 0.68; condensed on 2026-11-17 into "placing components, `add_component`" ([DECISIONS.md](../DECISIONS.md)) |
| 2026-11-17 | `add_component`, version 1 (design, not yet built), full text: **One component per call, into an existing, empty glyph layer**, at a whole-unit offset set after the build. • **After a failure past `autoLayer = True`, the tool sets it back to False, reads back and reports;** no automatic restore of the outline. • **The leftover recipe is researched before the build** (done: `recipe = ""` cleared it, 1058). • **With several fonts open, the tool follows the font in front,** with a two-font live check in its first live round. | (1) only that was proven with the width unchanged; a two-glyph recipe sets its own offset and width (1049). (2) one proven write leaves the glyph editable instead of a locked auto layer (1055a). (4) the rule of the other write tools ([PROJECT.md](../PROJECT.md), goal 5). For all: the user's answers, one question at a time. | Built in listener 0.169 / server 0.66; "one component per call" widened by the `components` list (0.174 / 0.68); the research and the two-font check done (1058, 1091–1095). Condensed on 2026-11-17 into "placing components, `add_component`" ([DECISIONS.md](../DECISIONS.md)) |
| 2026-11-17 | Placing components goes the modern way, full text: **Components are placed through FontLab's recipe build (`recipe`, `autoLayer = True`, `buildAuto()`, `autoLayer = False`); the legacy `fgComponent` route is not probed.** Revisit only if the modern route cannot do what a tool needs (for example offsets or several components). | the user's question whether legacy was the only way; the modern route worked (1041b–1042b, [topics/reading.md](../topics/reading.md)) and the modern-API-first decision applies. | Not superseded: in force; offsets and several components since proven by the modern route. Condensed on 2026-11-17 into "placing components, `add_component`" ([DECISIONS.md](../DECISIONS.md)) |
| 2026-11-17 | The CURRENT-STATUS.md budget: **The word budget of [CURRENT-STATUS.md](../CURRENT-STATUS.md) is 2,750 (was 2,500).** Nothing was trimmed or moved for it; moving the finished "Components (P1.1)" item to the archive was offered instead. | the user's choice, with the file at 2,492 words. | condensed on 2026-11-17 into "2026-11-13 to 2026-11-17: word budgets raised by the user's choice" ([DECISIONS.md](../DECISIONS.md)) |
| 2026-11-17 | The DECISIONS.md budget: **The word budget of this file's active part is 2,800 (was 2,500).** Nothing was trimmed or moved for it; condensing the 2026-11-15 entries was offered instead. | the user's choice, with the file at 2,528 words. | condensed on 2026-11-17 into "2026-11-13 to 2026-11-17: word budgets raised by the user's choice" ([DECISIONS.md](../DECISIONS.md)) |
| 2026-11-17 | The WHAT-WORKS.md budget: **The word budget of [WHAT-WORKS.md](../WHAT-WORKS.md) is 2,250 (was 2,000).** Nothing was trimmed or moved for it. | the user's choice, with the file at 1,960 words. | condensed on 2026-11-17 into "2026-11-13 to 2026-11-17: word budgets raised by the user's choice" ([DECISIONS.md](../DECISIONS.md)) |
| 2026-11-15 | move_nodes tells the person that Undo does not take a move back (server 0.65), full text: **No `display_note` in a `move_nodes` reply; `undo_note` wherever the outline changed, told once per conversation.** | `display_note` gave repaint steps, against the decision of 2026-11-13; Edit > Undo lists a tool move but left the nodes moved (1023). The user approved the change. | Not superseded: in force, condensed on 2026-11-17 into "`move_nodes`, the first edit tool" ([DECISIONS.md](../DECISIONS.md)) |
| 2026-11-15 | move_nodes is confirmed by its re-read nodes (listener 0.154 / server 0.64), full text: **`verified` means the re-read nodes match; the sidebearings are computed from them and FontLab's advance width; FontLab's own values are shown apart, with one plain note for the person when they lag. No refresh call.** | FontLab's sidebearings and ink box lag after an API node move and nothing tried refreshes them (MN 1001–1015); the user approved the change. | Not superseded: in force, condensed on 2026-11-17 (as above) |
| 2026-11-15 | move_nodes, the first edit tool (listener 0.153 / server 0.63), full text: **Each move gives `from` and `to`; a `from` that differs from the node refuses the whole call.** • **No automatic restore when the re-read differs;** the font is marked whenever its outline changed. • **One plain shape only, for now.** | (1) a stale read becomes a refusal, not a wrong edit. (2) a restore is an untested second write; the person decides. (3) only that was probed; each shape may carry its own transform. For all: the user's answers, one question at a time. | Not superseded: in force, condensed on 2026-11-17 (as above) |
| 2026-11-15 | move_nodes, the first edit tool (listener 0.153 / server 0.63), one of its lines: ~~`flLayer.resetInkBox()` refreshes the sidebearings after the moves~~ superseded the same day, below. | the user's answers, one question at a time (the entry's reason for all its lines). | "move_nodes is confirmed by its re-read nodes (listener 0.154 / server 0.64)", 2026-11-15, now in "`move_nodes`, the first edit tool" ([DECISIONS.md](../DECISIONS.md)); the line moved here on 2026-11-17 |
| 2026-11-14 | The DECISIONS.md budget: **The word budget of this file's active part is 2,500 (was 2,200); the reference totals in [MARKDOWN-MAP.md](../MARKDOWN-MAP.md) are now 12,350 and 11,850.** Nothing was archived for it. | the user's choice, with the file at 2,157 words. | condensed on 2026-11-17 into "2026-11-13 to 2026-11-17: word budgets raised by the user's choice" ([DECISIONS.md](../DECISIONS.md)) |
| 2026-11-14 | The PROJECT.md and MARKDOWN-MAP.md budgets: **The word budget of [PROJECT.md](../PROJECT.md) is 1,000 (was 850) and that of [MARKDOWN-MAP.md](../MARKDOWN-MAP.md) is 1,000 (was 900); the reference totals in MARKDOWN-MAP.md are now 12,050 and 11,550.** Nothing was trimmed or moved for it. | the user's choice, with the files at 819 and 868 words. | condensed on 2026-11-17 into "2026-11-13 to 2026-11-17: word budgets raised by the user's choice" ([DECISIONS.md](../DECISIONS.md)) |
| 2026-11-14 | The WATCH-POINTS.md budget: **The word budget of [WATCH-POINTS.md](../WATCH-POINTS.md) is 2,500 (was 2,200).** Nothing was trimmed or moved for it; the rule of 2026-11-12 (an entry holds the open question only) stays. | the user's choice, with the file at 2,154 words. | condensed on 2026-11-17 into "2026-11-13 to 2026-11-17: word budgets raised by the user's choice" ([DECISIONS.md](../DECISIONS.md)) |
| 2026-11-13 | The CURRENT-STATUS.md budget: **The word budget of [CURRENT-STATUS.md](../CURRENT-STATUS.md) is 2,500 (was 2,200); the reference totals in [MARKDOWN-MAP.md](../MARKDOWN-MAP.md) are now 11,800 and 11,300.** Nothing was trimmed or moved for it. | the user's choice, with the file at 2,158 words. | condensed on 2026-11-17 into "2026-11-13 to 2026-11-17: word budgets raised by the user's choice" ([DECISIONS.md](../DECISIONS.md)) |
| 2026-11-11 | New fonts made by an agent, full text: **A font made through Glyphbridge should match one made with File > New Font as closely as FontLab allows, and making one while other fonts are open must become reliable** (the create-font tool, [ROADMAP.md](../ROADMAP.md) P0.3). Where the API result differs from the GUI's, the difference is recorded and the person is told. • **The Font window's encoding: agent-made fonts need no step (they open with None); setting the box of a GUI-made font through the API is won't-fix for now.** The only route found is the Font window's Qt widget, kept as a candidate in P0.3. • **Names: when the person has given no name, the new font gets FontLab's own (`Unnamed`, `Unnamed1`, …, as with File > New Font); when the person asks for a name, the tool sets it as Font Info would. Whenever font names come up, the agent asks whether the person wants the fields of Font Info's Names page explained, and explains them on request.** | (1) The user's requirement, so that what an agent does resembles what the person would do by hand; part of goal 5 in [PROJECT.md](../PROJECT.md). The names already match (NF 831–835). (2) File > New Font ignores the "Default: Encoding" preference (840), and driving FontLab's widgets is fragile across versions, for the gain of a few clicks ([topics/fonts-and-sync.md](../topics/fonts-and-sync.md) §8k, E1). (3) The user's requirements (2026-11-11); Font Info opens on that page, which confuses new users. | Not superseded: condensed in [DECISIONS.md](../DECISIONS.md) on 2026-11-13 by the user's choice, to stay within its budget; the rules are kept there. |
| 2026-11-09 to 2026-11-10 | Tool writes, FontLab's save question and the KERNING panel (S1; listener 0.132–0.136 / server 0.51–0.57), full text as condensed on 2026-11-11 from six entries (those are further down): **Goals: FontLab offers its save question for every tool change, as for a GUI change, and a kerning pair written by a tool shows in the KERNING panel at once** ([PROJECT.md](../PROJECT.md), goals 7 and 8). • **After a verified write the listener makes one `flItems.notifyChangesApplied` call:** for a synced glyph write on that glyph (0.132); for a delete on the first surviving glyph that is not `.notdef` and has a modern layer (0.133); for a kerning write that changed an entry on a glyph of a changed pair, left side first (0.134). At most 20 glyphs are tried and `via_glyph` names the one used; a request that changed nothing makes no call. After such a kerning write it also makes one `notifyPackageContentUpdated(<package fgId>)` (0.136). Nothing is ever saved. • **Replies say what was done (`fontlab_changed_mark`, `fontlab_panel_refresh`), never what FontLab shows; `save_question_note` depends only on whether the mark call was made without an error.** • **Switches** `_MARK_CHANGED` and `_REFRESH_KERNING_PANEL`; `_ICON_MAY_LAG_KERNING = False` since server 0.57, after five runs in a row blue at once (748–753). Where the icon is not reliably immediate after another kind of tool write, the agent tells the person, once per package; the kerning check is repeated on each new FontLab version ([RUNBOOK.md](../RUNBOOK.md) §13, 3g). | (1) Closing lost tool work silently (S1); a designer could take a valid pair for missing, or kern it again. (2) Each call brought FontLab's question or panel back where a control did not (657–667, 684–688, 713–721, 738–743). The user approved each design as proposed. (3) No reading follows FontLab's icon or panel (659, 668). | Not superseded: condensed again in [DECISIONS.md](../DECISIONS.md) on 2026-11-13 by the user's choice, to stay within its budget; the rules are kept there. |
| 2026-11-12 | Watch points hold the open question only, one of its sentences: **The budget stays 2,200** (raised to 2,500 on 2026-11-14: the budget entry above). | the user's choice over a seventh raise. | the WATCH-POINTS.md budget of 2026-11-14 (2,500, above); the sentence moved here on 2026-11-17, the rule itself stays in [DECISIONS.md](../DECISIONS.md) |
| 2026-11-12 | The WHAT-WORKS.md budget: **the word budget of [WHAT-WORKS.md](../WHAT-WORKS.md) is 2,000 (was 1,700)** ([MARKDOWN-MAP.md](../MARKDOWN-MAP.md)). | The user's choice, with the file at 1,619 words before the live checks of `create_font`. | Not superseded: in force, stated in [MARKDOWN-MAP.md](../MARKDOWN-MAP.md). Moved here on 2026-11-12 by the user's choice, to tidy [DECISIONS.md](../DECISIONS.md). |
| 2026-11-12 | The CURRENT-STATUS.md budget: **the word budget of [CURRENT-STATUS.md](../CURRENT-STATUS.md) is 2,200 (was 2,000); the reference totals in [MARKDOWN-MAP.md](../MARKDOWN-MAP.md) are now 11,500 and 11,000.** | The user's choice; the file stood at 1,918 words with live research under way. Finished items still move to the archive. | Not superseded: in force, stated in [MARKDOWN-MAP.md](../MARKDOWN-MAP.md). Moved here on 2026-11-12 by the user's choice, to tidy [DECISIONS.md](../DECISIONS.md). |
| 2026-11-11 | New fonts: **the unnamed and the named route ship together, in one build after the naming research** ([ROADMAP.md](../ROADMAP.md) P0.4). | The user's choice. | No longer relevant: done, both routes built in listener 0.146 / server 0.60 (2026-11-12). Moved here on 2026-11-12 by the user's choice, to tidy [DECISIONS.md](../DECISIONS.md). |
| 2026-11-10 | The WHAT-WORKS.md budget: **the word budget of [WHAT-WORKS.md](../WHAT-WORKS.md) goes from 1,500 to 1,700** ([MARKDOWN-MAP.md](../MARKDOWN-MAP.md)). | The user's choice, with the file at 1,433 words before the PB2 results (802–812) were added. | Superseded on 2026-11-12: raised to 2,000 (the first row of this table). Moved here on 2026-11-11 by the user's choice, to keep [DECISIONS.md](../DECISIONS.md) within its budget. |
| 2026-11-10 | The icon note is retired for kerning writes (server 0.57): **`_ICON_MAY_LAG_KERNING = False`: a marked kerning write no longer tells the person that the icon may lag.** **Where the icon is not reliably immediate after another kind of tool write, the agent still tells the person, once per package.** The kerning test is repeated on each new FontLab version and when the marking code changes ([RUNBOOK.md](../RUNBOOK.md) §13, 3g). No reading follows the icon (659). | The rule of the earlier policy was met: five live runs in a row blue at once, new and changed pairs, the mouse outside FontLab (749–753), and again in a freshly started FontLab (748). It superseded "the changed icon can lag behind a tool write" (2026-11-10, below). | Not superseded: in force, condensed on 2026-11-11 into "tool writes, FontLab's save question and the KERNING panel" in [DECISIONS.md](../DECISIONS.md); this is its full text. |
| 2026-11-10 | A kerning write refreshes the KERNING panel (listener 0.136 / server 0.56): **after a kerning write that changed an entry, and after its changed mark, the listener makes one `notifyPackageContentUpdated(<package fgId>)`; `fontlab_panel_refresh` says what was done, never what the panel shows.** `_REFRESH_KERNING_PANEL = False` switches it off. **Goal: a kerning pair written by a tool shows in FontLab's KERNING panel at once, without a save and reopen** ([PROJECT.md](../PROJECT.md), goal 8). | Goal 8; this call listed new pairs and new values at once (738, 741–743), the object `id` is refused (732). The goal is the user's: until then a designer can take a valid pair for missing, or kern it again. The user approved the design as proposed. | Not superseded: in force, condensed on 2026-11-11 (as above); this is its full text. |
| 2026-11-10 | A kerning write is marked through a glyph of a changed pair (listener 0.134 / server 0.54): **a kerning write that changed an entry makes one `notifyChangesApplied` call, on the left glyph of the first changed pair, then its right glyph, then the sides of later changed pairs, never `.notdef`, at most 20 tried; `via_glyph` names it. A request that changed nothing makes no call. The reply says what was done and never claims FontLab's icon or question.** | A kerning write has no glyph of its own to report; the call brought the save question back (713–717, 718–721). The user approved the design as proposed. | Not superseded: in force, condensed on 2026-11-11 (as above); this is its full text. |
| 2026-11-09 | A delete is marked through a surviving glyph (listener 0.133 / server 0.53): **after a verified delete the listener makes one `notifyChangesApplied` call on the first surviving glyph that is not `.notdef` and has a modern layer, at most 20 tried; `via_glyph` names it. When none can be notified, the reply gets `save_question_note`.** | A deleted glyph cannot be reported, and this brought the save question back (684–688). The user approved the design as proposed. | Not superseded: in force, condensed on 2026-11-11 (as above); this is its full text. |
| 2026-11-09 | The save question for every tool change (server 0.52): **Goal: FontLab offers its save question for every tool change, as it does for a GUI change** ([PROJECT.md](../PROJECT.md), goal 7). **`save_question_note` depends only on whether the mark call was made without an error; `glyph_has_changes` stays in the reply as information.** | The goal is the user's: FontLab does not treat API writes like GUI writes, so closing can lose tool work silently (S1). `glyph_has_changes` read false while the mark worked (668), and no reading follows FontLab's icon (659). The user approved the fix as proposed. | Not superseded: in force, condensed on 2026-11-11 (as above); this is its full text. |
| 2026-11-09 | Tool writes mark the font as changed (listener 0.132 / server 0.51): **after a verified, synced glyph write, the listener makes one `flItems.notifyChangesApplied` call, so that FontLab asks to save on close; nothing is ever saved. The reply says what was done (`fontlab_changed_mark`) and never claims FontLab's icon or question; a write it could not mark gets `save_question_note`.** Kerning writes were not marked at first (superseded by "a kerning write is marked through a glyph of a changed pair", 2026-11-10). `_MARK_CHANGED = False` switches it off. | Closing lost tool work silently (S1); the call brought the question back and a control without it did not (657–667). The user approved the design as proposed. | Not superseded: in force, condensed on 2026-11-11 (as above); this is its full text. |
| 2026-11-10 | The changed icon can lag behind a tool write (server 0.55): **where FontLab's changed icon is not reliably immediate after a kind of tool write, the agent tells the person, once per package of changes: the icon may stay dark until the mouse moves near the font's title, which can make FontLab redraw it, and a dark icon does not mean the change failed.** Today this covers `set_kerning` (719, 722, 723, 725, 726 needed a hover; 724 did not). **A kind of write observed as immediate gets no such note.** Glyph writes: blue with the mouse on Claude Desktop and FontLab unfocused (668, 669, 677–681, conditions by the user's recollection). Deletes: blue at once (688), but always after the person's click on Yes in FontLab's dialog, so the lag would not be seen in use. **The note is retired by evidence, not by a reading:** no reading follows the icon (659). `_ICON_MAY_LAG_KERNING = False`, with its own entry, after five live runs in a row blue at once, mixing new and changed pairs, with the mouse outside FontLab. The test is repeated on each new FontLab version and when the marking code changes. | The user's policy; a verified write with a dark icon looks like nothing happened. | "The icon note is retired for kerning writes" (2026-11-10, server 0.57), [DECISIONS.md](../DECISIONS.md), after 749–753. |
| 2026-11-09 | The live-proven record gets its own file: **The live-proven record and the version needs move unchanged to [WHAT-WORKS.md](../WHAT-WORKS.md) (budget 1,500), which is not a core file. CURRENT-STATUS.md keeps a summary by area, and [AGENTS.md](../../AGENTS.md) says when to read the file.** | The user's choice; the record grows with every milestone, and most sessions need only one area of it. | Not superseded: in force, stated in [AGENTS.md](../../AGENTS.md) and [MARKDOWN-MAP.md](../MARKDOWN-MAP.md). Moved here on 2026-11-10 by the user's choice, to tidy [DECISIONS.md](../DECISIONS.md). |
| 2026-11-09 | A new glyph gets its layer (listener 0.127 / server 0.48): **`create_glyph` creates the glyph's layer at once in a font with one master. When it cannot, the glyph is still created and the reply says why, with a warning about Add Component.** | Add Component crashes FontLab on a glyph with no layer (612–619); refusing the create would remove what works today in order to protect a later GUI step. The user approved the design as proposed. | Not superseded: in force, stated in [topics/names-unicode.md](../topics/names-unicode.md) and [FONTLAB-API-RULES.md](../FONTLAB-API-RULES.md) §9. Moved here on 2026-11-10 by the user's choice, to tidy [DECISIONS.md](../DECISIONS.md). |
| 2026-11-09 | **The word budget of CURRENT-STATUS.md goes from 1,800 to 2,000.** | The user's choice, so that important findings are never cut to fit a budget. | Not superseded: in force, stated in [MARKDOWN-MAP.md](../MARKDOWN-MAP.md). Moved here on 2026-11-09 by the user's choice, to keep [DECISIONS.md](../DECISIONS.md) well within its budget. |
| 2026-11-09 | **The word budget of DECISIONS.md goes from 2,000 to 2,200.** | The user's choice, with the active part 30 words below the old budget. | Not superseded: in force, stated in [MARKDOWN-MAP.md](../MARKDOWN-MAP.md). Moved here on 2026-11-09 by the user's choice, to keep [DECISIONS.md](../DECISIONS.md) well within its budget. |
| 2026-11-09 | **The word budget of WATCH-POINTS.md goes from 1,800 to 2,200.** | The user's choice. | Not superseded: in force, stated in [MARKDOWN-MAP.md](../MARKDOWN-MAP.md). Moved here on 2026-11-09 by the user's choice, to keep [DECISIONS.md](../DECISIONS.md) well within its budget. |
| 2026-11-09 | [WATCH-POINTS.md](../WATCH-POINTS.md) has a budget of 1,800 words, raised from 1,500. | The user's choice, after tests 638–643 added two open entries. | Not superseded: in force, stated in [MARKDOWN-MAP.md](../MARKDOWN-MAP.md). Moved here on 2026-11-09 to keep [DECISIONS.md](../DECISIONS.md) within its budget, by the user's choice. |
| 2026-11-04 | Open contours in `draw_path` (listener 0.126 / server 0.47): **A contour given as `{"points": [...], "closed": false}` is drawn open; a plain list stays closed**, so existing calls are unchanged. An open contour may not carry `c1` / `c2` on its first point or be smooth at an end. Every reply with an open contour tells the agent to say that open contours have no fill and that what FontLab does with them on export is untested. | The user approved the design as proposed; the facts are 586–603. | Not superseded: in force, stated in [topics/geometry.md](../topics/geometry.md). Moved here on 2026-11-09 by the user's choice, to keep [DECISIONS.md](../DECISIONS.md) well within its budget. |
| 2026-11-04 | Whole kerning units (server 0.45): **`set_kerning` refuses a value that is not a whole number, before anything is sent**, instead of rounding it. | FontLab stores kerning in whole units, rounded to the nearest with halves away from zero (567–569); the tool must never write a value nobody asked for. The user approved it as proposed. | Not superseded: in force, stated in [topics/kerning.md](../topics/kerning.md). Moved here on 2026-11-09 by the user's choice, to keep [DECISIONS.md](../DECISIONS.md) well within its budget. |
| 2026-11-04 | The kerning write tool (listener 0.124 / server 0.44): **`set_kerning` writes glyph : glyph pairs only, in the current master, with the `flags` key `((left, False), (right, False))`**; class names are not accepted. | The `flags` form names both sides as glyphs, so a glyph named like a class never means the class (defect B); `set` accepts it (564). | Not superseded: in force, stated in [topics/kerning.md](../topics/kerning.md). Moved here on 2026-11-09 by the user's choice, to keep [DECISIONS.md](../DECISIONS.md) well within its budget. |
| 2026-11-04 | The kerning write tool (listener 0.124 / server 0.44): **All checks run before the first write; the first pair not confirmed by the re-read stops the request**, and the reply names the pairs that were set. | The user's choice (2026-11-04); more predictable for the designer than continuing. | Not superseded: in force, stated in [topics/kerning.md](../topics/kerning.md). Moved here on 2026-11-09 by the user's choice, to keep [DECISIONS.md](../DECISIONS.md) well within its budget. |
| 2026-11-04 | The kerning write tool (listener 0.124 / server 0.44): **Not gated, like other reversible value writes; more than 250 pairs need the person's approval**, as for reads. Every reply tells the agent to say that the KERNING panel lists the pairs only after save and reopen (since server 0.45 also after a switch to another font and back; 573, 574), that closing asks no save question, and that Undo cannot take them back. | The user approved the design as proposed; the facts are KW 557–563. | Not superseded: in force, stated in [topics/kerning.md](../topics/kerning.md). Moved here on 2026-11-09 by the user's choice, to keep [DECISIONS.md](../DECISIONS.md) well within its budget. |
| 2026-11-04 | **`verified` on the modern route needs the vertical extent too, checked against FontLab's own `inkBox()`**; without a usable box the reply says `y_extent_checked: false` and why. *Supersedes* the horizontal-only check of the F1 fix (archived). (Listener 0.121 / server 0.43.) | `inkBox()` equalled the exact extents on five glyphs with no F1 (519–533); FontLab displays no vertical ink number to compare with (533). | Not superseded: in force, stated in [ARCHITECTURE.md](../ARCHITECTURE.md). Moved here on 2026-11-09, as above. |
| 2026-11-04 | **Quadratic outlines are checked from their exact extents, computed by the server.** (Listener 0.121 / server 0.43.) | The user's choice; `inkBox()` agreed with them (522, 526). | Not superseded: in force, stated in [topics/reading.md](../topics/reading.md). Moved here on 2026-11-09, as above. |
| 2026-11-04 | **A glyph with modern nodes is read from the modern layer only**; when that read fails the reply is an error, never a legacy fallback. (The F1 fix, listener 0.120 / server 0.42.) | Touching `glyph.layer` or reading `glyph.layers` of a Power Brush glyph lets the next `font.update()` flatten it (332–496). | Not superseded: in force, stated in [ARCHITECTURE.md](../ARCHITECTURE.md). Moved here on 2026-11-09, as above. |
| 2026-11-04 | **After a width or sidebearing write the sync check compares only the legacy width**; drawings and new layers keep the full check. (The F1 fix, listener 0.120 / server 0.42.) | The same facts; `glyph.width` is safe (486–488). | Not superseded: in force, stated in [FONTLAB-API-RULES.md](../FONTLAB-API-RULES.md) §10. Moved here on 2026-11-09, as above. |
| 2026-11-02 | **The log shows the name the app sends by itself** (MCP `clientInfo`), without the config entry name `glyphbridge-fontlab`. No label is set in the MCP configs. | The user's choice: an ambiguous automatic name such as `local-agent-mode` is enough, and the configs stay untouched. | Not superseded: in force, stated in [topics/server-and-endpoints.md](../topics/server-and-endpoints.md) §4. Moved here on 2026-11-09, as above. |
| 2026-11-04 | Word budgets: [CURRENT-STATUS.md](../CURRENT-STATUS.md) 1,800, [DECISIONS.md](../DECISIONS.md) 2,000 (active part), [CHECKLIST.md](../CHECKLIST.md) 1,400, [WATCH-POINTS.md](../WATCH-POINTS.md) 1,500 (were 1,350, 1,700, 1,300 and 1,250; CURRENT-STATUS.md was first raised to 1,600 and DECISIONS.md to 1,900 the same day). | The user's choice, as the kerning-write results (tests 542–560) and then the open-contour work brought these files near their limits. | Not superseded: in force, stated in [MARKDOWN-MAP.md](../MARKDOWN-MAP.md). Moved here on 2026-11-06 to keep [DECISIONS.md](../DECISIONS.md) within its budget, by the user's choice. |
| 2026-11-01 | Repository workflow (migration day): **No test may depend on the local file `savedtestfont.vfc` in the end.** Live tests build their reference glyphs in a fresh disposable font. `savedtestfont.vfc` may be used until it is no longer useful. Font files (`*.vfc`, `*.vfj`) are ignored by git. | People who fork the repository must find everything they need in it ([ROADMAP.md](../ROADMAP.md) §11). | Not superseded: in force, stated in [ROADMAP.md](../ROADMAP.md) §11 and `.gitignore`. Moved here on 2026-11-10 by the user's choice, to tidy [DECISIONS.md](../DECISIONS.md). |
| 2026-11-01 | Repository workflow (migration day): **`.gitignore` lists only what this project produces.** | The generic Python template made the repository look less maintained. | Not superseded: in force in the repository. Moved here on 2026-11-09 by the user's choice. |
| 2026-11-01 | Repository workflow (migration day): The other choices of that day (`tests/README.md`, the project folder, `.mcp.json`, `Notes\`) are in force and archived. |  | Not superseded: in force. Moved here on 2026-11-09 by the user's choice. |
| 2026-11-01 | `tests/README.md` stays in `tests/`, an exception to the "all Markdown in `mental-model/`" rule. | The user's choice, so it stays next to the harnesses it describes. | Not superseded: in force, listed in [MARKDOWN-MAP.md](../MARKDOWN-MAP.md). Moved here on 2026-11-06, as above. |
| 2026-11-01 | The project folder is the cloned repository. The scripts stay at the root, and the server uses its own `venv` there (ignored by git). | `run_all.py` reads the scripts from the parent of `tests/`, and the MCP configs point at the root. | Not superseded: in force, stated in [ARCHITECTURE.md](../ARCHITECTURE.md). Moved here on 2026-11-06, as above. |
| 2026-11-01 | Claude Code uses a committed `.mcp.json` with relative paths. | It works without user-specific paths in a public repository (verified). | Not superseded: in force. Moved here on 2026-11-06, as above. |
| 2026-11-01 | The old `Notes\` folder stays out of the repository. | The user's choice. | Not superseded: in force. Moved here on 2026-11-06, as above. |
| 2026-11-03 | Proven container calls on native objects: **Container access (`[]`, `get`, `keys`, `values`, `items`, `has_key`, iteration) on a native FontLab object is forbidden until proven, per object and call form.** The proven calls form one table in [FONTLAB-API-RULES.md](../FONTLAB-API-RULES.md) §10, with their test numbers. This replaces the blanket ban and its two one-off exceptions (the kerning `get`, the K11 `keys()`). | The user's choice, the tidiest option. The ban rests on one crash (`font.shapes`), the `keys()` exception was noticed only after the live runs, and one proof path keeps the rules and the reports consistent. | Not superseded: in force, stated in [FONTLAB-API-RULES.md](../FONTLAB-API-RULES.md) §10. Moved here on 2026-11-10 by the user's choice, to tidy [DECISIONS.md](../DECISIONS.md). |
| 2026-11-03 | Names read at the moment: **Not pursued** (the user's choice): the fixed "all 132 groups of Arial" in a debug note, and "FontLab 8" in tool descriptions and the unreachable message (the project's scope; no fact can be read there). |  | Not superseded: a closed choice. Moved here on 2026-11-09 by the user's choice. |
| 2026-11-03 | Who sent a request, facts only. **A missing client name stays missing:** the log line starts with `[Glyphbridge]`; the `.notdef` dialog drops its closing line about "an AI agent". **The server sends the file name of the program that started it (option C)**, read once at startup with the standard library on Windows and macOS; the listener shows it without `.exe`, in capitals, once per new pair. Only file names: no path, argument, environment variable, user name or other app's file; a failure shows nothing. | The user's choice; the listener cannot know an agent sent a request (test 236: `curl`). For option C: a system fact, no new dependency. Rejected: command lines, app configs, self-naming, `psutil`. | Not superseded: in force, stated in [topics/server-and-endpoints.md](../topics/server-and-endpoints.md) §4 and [topics/notdef.md](../topics/notdef.md). Moved here on 2026-11-04 to keep [DECISIONS.md](../DECISIONS.md) within its budget, by the user's choice. |
| 2026-11-04 | The deferral of File > Save tests is lifted for one case: save and reopen of a disposable font after an API kerning write (KW 557–560). | The user's choice, to tell a stale KERNING panel from a pair FontLab keeps apart. | "Save tests are a preference, not a rule" (2026-11-04, [DECISIONS.md](../DECISIONS.md)), the same day. |
| 2026-10-24 | File > Save tests (T9 and similar) are deferred until the user says otherwise. | Not recorded (v10 session). | "Save tests are a preference, not a rule" (2026-11-04, [DECISIONS.md](../DECISIONS.md)). |
| 2026-11-04 | `verified` on the modern route checks the horizontal extent only, and the reply says `y_extent_checked: false`, until a vertical check is built (the F1 fix, listener 0.120 / server 0.42). | Approved with the build, when no FontLab box was proven; 519 later found `inkBox()`. | 2026-11-04: the vertical check against `inkBox()` (listener 0.121 / server 0.43, [DECISIONS.md](../DECISIONS.md)). Moved here on 2026-11-04. |
| 2026-11-03 | K15 (a kerning POST body near and above the 1,000,000-byte limit, about 30,000 pairs) will not be run; the limit stays stub-tested only. | The user's choice: it adds no significant value, since agents read only the pairs a task needs and more than 250 needs the person's approval (K8), and 2,000 pairs already read in under 0.1 s (K14). | Not superseded: settled; K15 is recorded as dropped in [LIVE-TESTS.md](../LIVE-TESTS.md) and [CHECKLIST-closed-rows.md](CHECKLIST-closed-rows.md). Moved here on 2026-11-04. |
| 2026-11-01 | The repository is the source of truth. The project follows [HOW-TO-GET-ORGANIZED.md](../HOW-TO-GET-ORGANIZED.md), with all documentation in `mental-model/`. Supersedes "the milestone summary is the single source of truth". | Milestone summaries had grown to about 28,000 words, and every new chat had to rebuild the context. | Not superseded: in force, stated in [AGENTS.md](../../AGENTS.md) (session procedure) and [HOW-TO-GET-ORGANIZED.md](../HOW-TO-GET-ORGANIZED.md). Moved here on 2026-11-04 to keep one copy. |
| 2026-11-01 | The repository is public. Live files contain no personal paths, names, time zones or locales. The v11 summary snapshot was trimmed of those details before the first push. | The user's choice. | Not superseded: in force, stated in [AGENTS.md](../../AGENTS.md) (where the knowledge lives). Moved here on 2026-11-04 to keep one copy. |
| from the start (exact date not recorded) | TypeRig is not adopted. The project uses FontLab's own API, learned through staged probes. | Not recorded. | Not superseded: in force, stated in [PROJECT.md](../PROJECT.md) (non-goals). Moved here on 2026-11-04 to keep one copy. |
| listener v0.47 / server v0.11 (exact date not recorded) | The config entry name `glyphbridge-fontlab` and the server name "Glyphbridge FontLab" were kept when the scripts were renamed. | Not recorded. | Not superseded: the names are still in use; a past rename, no longer relevant to current work. Moved here on 2026-11-04. |
| 2026-11-03 | The WATCH-POINTS.md budget goes from 950 to 1,250 words. | The user's choice, after the F1 replay (375–404) brought the file to 936 of 950 words, with a new entry on the `.notdef` warning still to record. | Not superseded: in force; the budget is in [MARKDOWN-MAP.md](../MARKDOWN-MAP.md). |
| 2026-11-03 | The WATCH-POINTS.md budget goes from 750 to 950 words. | The user's choice, after tests 273–281 brought the file to 656 words with 10 open entries. | The row above (950 to 1,250, the same day). Moved here on 2026-11-03. |
| 2026-11-03 | The DECISIONS.md budget (active part) goes from 1,350 to 1,450 words, then on the same day to 1,700; the reference totals become 10,050 including the root README, and 9,550 for the startup core files. Three entries move to this archive: the CLAUDE.md and CHECKLIST.md budgets of 2026-11-01 and the K-series priority of 2026-10-27. | The user's choice; after the watch-points decision the file used 1,313 of 1,350 words, with the decision on `get_kerning` and several fonts still to come; that decision left 36 words, hence 1,700. | Not superseded: in force; the budget is in [MARKDOWN-MAP.md](../MARKDOWN-MAP.md). Moved here on 2026-11-03. |
| 2026-11-03 | The watch points move from CURRENT-STATUS.md to a new WATCH-POINTS.md (budget 750 words, not a startup core file); CURRENT-STATUS keeps the number of open entries and a link; the list of test numbers in use moves to LIVE-TESTS.md; the CURRENT-STATUS budget stays at 1,350. | The user's idea: CURRENT-STATUS had reached 1,338 of 1,350 words, a third of it watch points, and observations not yet explained are one kind of fact with their own life. | Fulfilled: [WATCH-POINTS.md](../WATCH-POINTS.md) holds its own rules; the 750 became 950 (row above). Moved here on 2026-11-03. |
| 2026-11-01 | The user commits and pushes with GitHub Desktop; agents do not commit unless asked. | Not recorded. | Not superseded: in force, stated in [AGENTS.md](../../AGENTS.md) (Git). Moved here on 2026-11-03 to keep one copy. |
| 2026-10-24 (v10) | The user may restart FontLab without saving at any moment, so live tests must be re-runnable and must state their stage. | Not recorded. | Not superseded: in force, stated in [AGENTS.md](../../AGENTS.md) (working agreements). Moved here on 2026-11-03 to keep one copy. |
| v8 era (October 2026, exact day not recorded) | The approval phrase for builds is "Yes. Build vX as described." Nothing is built before it. | Not recorded. | Not superseded: in force, stated in [AGENTS.md](../../AGENTS.md) (working agreements). Moved here on 2026-11-03 to keep one copy. |
| 2026-11-03 | The CURRENT-STATUS.md budget goes from 1,250 to 1,350 words, and the DECISIONS.md budget (active part) from 1,200 to 1,350; the reference totals become 9,700 including the root README, and 9,200 for the startup core files. | The user's choice; CURRENT-STATUS used 1,197 of 1,250 words and DECISIONS 1,207 of 1,200, with the rest of the K-series and the T-series still to record. | Not superseded: still in force, and the budgets are recorded in [MARKDOWN-MAP.md](../MARKDOWN-MAP.md); moved here on 2026-11-03 to keep the active part within budget. |
| 2026-11-01 | `get_kerning` (listener 0.104 / server 0.33) refuses when not exactly one font is open, and says so. | It reads `flPackage.kerning(master)` of the workspace's current package, and which package belongs to `CurrentFont()` with several fonts open was unproven (T5). | 2026-11-03: superseded by the path match of listener 0.112 / server 0.37 ([DECISIONS.md](../DECISIONS.md), "several open fonts"). |
| 2026-11-01 | The CURRENT-STATUS.md budget goes from 900 to 1,000 words, then to 1,250; the reference totals become 9,450 including the root README, and 8,950 for the startup core files. | The file used 845 of 900 words, then 935 of 1,000, with the activity log, P0.8 and the rest of the K-series still to record; the user's choice. | 2026-11-03: 1,250 to 1,350, with DECISIONS.md 1,200 to 1,350 (the row above). |
| 2026-11-01 | The CURRENT-STATUS.md budget goes from 800 to 900 words; the reference totals become 9,100 including the root README, and 8,600 for the startup core files. | The K-series records had used 736 of 800 words; the user's choice. | 2026-11-01: 900 to 1,000, then 1,250 ([DECISIONS.md](../DECISIONS.md)); moved here on 2026-11-03 to keep the active part within budget. |
| 2026-11-01 | Listener versions continue 0.100, 0.101, … Versions are compared part by part, so the server reads `(0, 100)` as newer than `(0, 99)` (verified live: no `compatibility_note`). | The user's choice. | Not superseded: still in force and in use (0.100 to 0.110); moved here on 2026-11-03 to keep the active part within budget. |
| 2026-11-01 | The code comments are tidied (listener 0.96, server 0.32, built in commit 23fc0c4). Each module docstring's version history moves to `archive/` (with a short live changelog from then on), and the listener's endpoint list is corrected and completed. | About 11,000 words of history sat at the top of the two scripts. | Fulfilled: built in commit 23fc0c4; the live changelog is [CHANGELOG.md](../CHANGELOG.md). Moved here on 2026-11-03 to keep the active part within budget. Its standing rule on tool docstrings and `#` comments returned to [DECISIONS.md](../DECISIONS.md) on 2026-11-06. |
| 2026-11-01 | P0.8 (the fix of kerning defects A and B) comes before the remaining K tests (K10 to K16); for now it supersedes the order "K-series, then T-series" of 2026-10-27. | The user's choice; `get_kerning` could report false zeros and wrong values. | 2026-11-01: fulfilled. Built in listener 0.104 / server 0.33, live tests 219–223; the 2026-10-27 order (K-series, then T-series) applies again. |
| 2026-11-01 | The activity log in FontLab's OUTPUT panel (listener v0.102, ROADMAP P6.1) comes before P0.8. Policy: one short line per change, refusals and declined deletes always shown, runs of the same operation and all reads summarised, "verified" only from the listener's own re-read. | The user's choice; the person should see in FontLab what an agent changes. | 2026-11-01: fulfilled. Built in listener 0.102 and live-checked (test 190); "kerning fix first" (the row above) applied again. |
| 2026-11-01 | CLAUDE.md joins the core set with a 200-word budget; the reference totals become 8,700 words including the root README, and 8,200 for the startup core files. | Claude Code reads CLAUDE.md automatically, so it costs context in every session. | Not superseded: the budget is still in force and recorded in [MARKDOWN-MAP.md](../MARKDOWN-MAP.md); the totals were raised later (10,050 / 9,550 since 2026-11-03). Moved here on 2026-11-03 to keep the active part within budget. |
| 2026-11-01 | The CHECKLIST.md budget goes from 1,000 to 1,300 words; the reference totals become 9,000 including the root README, and 8,500 for the startup core files. | The first version used 994 of 1,000 words, which left no room for new scenarios. | Not superseded: the budget is still in force and recorded in [MARKDOWN-MAP.md](../MARKDOWN-MAP.md); the totals were raised later (10,050 / 9,550 since 2026-11-03). Moved here on 2026-11-03 to keep the active part within budget. |
| 2026-10-27 (v11) | Priority: the K-series of kerning live tests comes before the T-series. | Not recorded. | Fulfilled: the K-series is done (K15 dropped, the row of 2026-11-03 above), and the T-series followed. Moved here on 2026-11-03. |
| 2026-10-24 (v10) | Do not deliver `tests.zip` or any test files unless the user asks; the tests stay in the chat sandbox. | Keep the hand-offs small. | 2026-11-01: the tests live in the repository's `tests/`. |
| v8 era (October 2026, exact day not recorded) | Deliver only the changed scripts after a build. The whole test folder, the checklist and the summary are delivered once, at hand-off. | The file upload/download workflow of plain chat. | 2026-11-01: agents edit files in the repository; the user commits. |
| v8–v11 | The milestone summary is the single source of truth. A new chat reads it completely first. | No shared file system between chats. | 2026-11-01: the repository workflow ([HOW-TO-GET-ORGANIZED.md](../HOW-TO-GET-ORGANIZED.md)). |
| v8–v11 | Project files at a fixed path on the old PC; the Claude Desktop config at `%APPDATA%\Claude`. | The old machine's layout. | 2026-11-01: the repository folder, and the Store build's own config location ([RUNBOOK.md](../RUNBOOK.md)). |
| v8–v11 | Scripts were developed and tested in Claude's sandbox (`/bin/sh`, no process substitution). | Plain-chat tooling. | 2026-11-01: tests run locally with the repository venv (PowerShell / Git Bash). |
| v9 | Test 136a will be run in a new chat; other work may come first. | | v10: superseded by tests 139a / 139b and 142. |

## Moved on 2026-11-19 (budget), still in force

The entry below was moved from [DECISIONS.md](../DECISIONS.md) to keep it within its budget; it is not superseded, and a short pointer stays there.

### 2026-11-17: placing components, `add_component` (listener 0.169–0.175 / server 0.66–0.69)

Condensed on 2026-11-17 from three entries, all built; full text: [archive/DECISIONS-ARCHIVE.md](DECISIONS-ARCHIVE.md).
- **The modern route: FontLab's recipe build (`recipe`, `autoLayer = True`, `buildAuto()`, `autoLayer = False`); the legacy `fgComponent` route is not probed.** *Reason:* the user asked whether legacy was the only way; the modern route worked (1041b–1042b, [topics/reading.md](../topics/reading.md)) and the modern-API-first decision applies. Revisit only if it cannot do what a tool needs.
- **Into an existing, empty glyph layer, at whole-unit offsets set after the build; one form per call: a single component (`component`, `x`, `y`) or a `components` list; repeated sources allowed.** *Reason:* only that was proven with the width unchanged (1049); one recipe build placed them all (1110–1177); repeats are separate components, each movable alone (1172–1177).
- **Soft limit 30** (tested at 2–5, 15 and 30, the sizes between assumed safe): above it the first call changes nothing; the agent tells the person that only up to 30 was tested, asks, and repeats with a confirmation flag after a yes. **No hard ceiling** but the listener's request-body size. *Reason:* the user's rule, with Chinese characters in mind; the ask-first precedent of kerning reads.
- **The width is read before, written back after, and confirmed.** *Reason:* FontLab set 500 every time (1110–1172).
- **A failure partway: placing stops, then the auto layer is switched off, the recipe cleared and the width put back, each component and step reported; nothing else is restored.** *Reason:* `autoLayer = False` leaves the glyph editable, not a locked auto layer (1055a); `recipe = ""` clears the leftover recipe (1058); no proven way to remove a component (1090; since then `remove_component`, 0.179).
- **With several fonts open, the tool follows the font in front.** *Reason:* the rule of the other write tools ([PROJECT.md](../PROJECT.md), goal 5); live with two fonts (1091–1095).
- **The element reader has no element limit and reports its timing,** replacing both 20-element caps, none with a recorded reason (`_COMPONENT_BOX_MAX`, v0.130; `_TRYSHAPEBOX_MAX_SHAPES`, v0.129). *Reason:* above 20 `source_in_step` was "unknown" (1168); 30 boxes took under 10 ms.
- **In the list form a source name with an underscore is refused before anything changes; after a failed build each entry's state is matched by source name, and the reply lists what the glyph holds** (0.175 / 0.69). *Reason:* FontLab's recipe reads `a_b` as a ligature of its parts (1234); a placed component was called "not reached" (1200–1208).
- *Reason for all but the first:* the user's answers, one question at a time.

## Merged on 2026-11-20: components, each entry in full

The component entries of [DECISIONS.md](../DECISIONS.md), merged there into one entry ("2026-11-09 to 2026-11-18: components") to keep it within its budget (approved by the user on 2026-11-20). They are not superseded: the rules still in force are summarized in the merged entry, and the full text, reasons and evidence are here, unchanged except for the link paths. The fourth entry, placing components (2026-11-17), is above in "Moved on 2026-11-19 (budget), still in force".

### 2026-11-18: `add_component` for a glyph that is not empty (research listener 0.180–0.185; built listener 0.186–0.187 / server 0.73–0.74)

Merged on 2026-11-18 from three entries; full text: [archive/DECISIONS-ARCHIVE.md](DECISIONS-ARCHIVE.md).
- **Researched in the user's route order: a temporary layer in the target glyph; then setting the shapes aside and putting them back; then a component shape made directly; a scratch glyph only if all three fail.** *Reason:* FontLab's recipe build on that glyph replaced its contents (NE 1268, [topics/reading.md](../topics/reading.md)); a scratch glyph would need a hidden delete in every call (the F1 risk of `delete_glyph`) and could be left behind by a failure. The first route worked (TL 1294–1300).
- **`add_component` is extended, not joined by a new tool:** an empty target keeps its route, a target with content gets the temporary-layer route inside the same request (`placement`). *Reason:* one tool for agents; run C showed the route is safe only when nothing falls between its steps.
- **A failure partway restores the glyph fully:** the components the call added are removed with `removeShape`, the temporary layer removed, the width written back, and a re-read confirms (`restore.restored`). *Reason:* `removeShape` is proven exact (RM, RC); a half-built glyph is left to nobody.
- **A target may hold contours, components and Power Brush shapes; Power Brush was researched first** (listener 0.185, PB 1328–1345). No `inkBox()` is called on a brush shape.
- **The full sync check for every target, brush targets included.** *Reason:* PB-F kept its brush through two updates; one rule for all writes. F1 is not isolated: a brush flattened in later use reopens this.
- **Both forms on a target with content,** with the list form's rules (soft limit 30, no underscore names); the list form there live since NB 1350.
- **Every target, both routes, both forms, needs exactly one layer, the active one; anything else is refused before any change** (0.187 / 0.74). *Reason:* in NB 1353 an empty active layer beside a full one took the empty route, and the component named that layer as its source's. The user chose this rule (A) over requiring only the master layer active (B): it is the rule proven in 1351.
- *Reason for all:* the user's answers, one question at a time; each build approved as proposed. In the build, the reply field is `placement` (`route` already existed), and each new component names its source's own layer.

### 2026-11-18: removing components, `remove_component` (listener 0.179 / server 0.72)

- **A component is named by its index in `get_glyph_outline`'s element list, with the source and offset expected there; any mismatch refuses the whole call before anything changes.** *Reason:* a stale read becomes a refusal, as with `move_nodes`' `from`; two copies of one source at one place stay apart.
- **One form per call: `component` or a `components` list. In a list every index refers to the glyph as read before the call, every entry is checked first, and removal runs from the highest index down. No size limit.**
- **Any glyph holding a component is accepted, also one with contours; every other element is confirmed unchanged.** A Power Brush shape is refused (F1; added in the build).
- **A target whose auto layer is on is refused; a leftover recipe is kept and reported.** *Reason:* an auto layer is FontLab's to rebuild; RM tested only glyphs with it off.
- **The call is `layer.removeShape(component, False)`.** *Reason:* it removed exactly the component asked for (RM 1241–1245), `recursive` made no difference, and `clearComponents()` changed nothing (1246).
- **The font is marked whenever the outline changed; a width FontLab changed is written back once and reported.** *Reason:* the precedents of `move_nodes` and `add_component`.
- *Reason for the rest:* the user's answers, one question at a time.

### 2026-11-09: components against their source (listener 0.130 / server 0.50)

- **A composite found behind its source reads `unverified`, with both boxes and an instruction to tell the person.** *Reason:* its numbers match what FontLab holds, but can change at the next GUI edit (638–653). The user approved the design as proposed.
- **The per-element and in-step checks cover plain offsets only;** anything else stays as before and says `"unknown"`. *Reason:* only offsets were tested.

## Merged and condensed on 2026-11-24, each entry in full

Moved from [DECISIONS.md](../DECISIONS.md) when it was regrouped by theme (the user's choice of 2026-11-24), unchanged except for the link paths and the heading level. The `.notdef` entries of 2026-11-21 and 2026-11-24, the two dialog entries of 2026-11-21, and the two exceptions to the rule against personal data were merged there; the five tool entries (kerning groups renamed and removed, class kerning, `remove_kerning`, `get_kerning_groups`, `create_font`) were condensed to decision and reason. The `.notdef` entry of 2026-11-21 is the version narrowed on 2026-11-24; its earlier wording is in the table at the top of this file.

### 2026-11-24: speak only about real issues, when they matter (built, server 0.84)

- **Glyphbridge raises only what stands in the way of the person's progress, at the moment it matters; chores are never pushed.** An empty `.notdef` in a font still in progress (not mature, or maturity unknown) is not raised: the automatic checks tell the agent to say nothing, and nothing is noted in FontLab's OUTPUT panel. It is raised once per font when the font is mature; a missing `.notdef` is still said clearly. *Reason:* the user's goal of 2026-11-24: guidance only when issues show up, no chores unless needed to make progress.
- **`check_notdef` answers about an empty `.notdef` only when the person asked;** an agent that calls it on its own says nothing about one in a font in progress. *Reason:* a question deserves an answer; an unasked check is still a chore.
- **`create_font` no longer mentions the new font's empty `.notdef`.** *Reason:* normal for a new font, and nobody asked.
- **`GLYPHBRIDGE_NOTDEF_WARN=0` is a setting for scripts and automation,** documented in [topics/server-and-endpoints.md](../topics/server-and-endpoints.md) only. *Reason:* the user's choice (a line in the root README was too insignificant); with fonts in progress left alone, designers have nothing to switch off.
- Open: whether a missing `.notdef` is a real issue depends on what FontLab's export does without one (not seen live; an export is probably blocked in Demo mode).

### 2026-11-21: the `.notdef` notice: no dialog from reads, urgency by the font's state (built, listener 0.203 / server 0.83; narrowed 2026-11-24, above)

- **No read tool shows a `.notdef` dialog** (`get_current_font`, `get_glyph_outline(".notdef")`, `check_notdef`). A missing `.notdef`, or an empty one in a mature font, reaches the person through the chat (the agent's instruction) and one line in FontLab's OUTPUT panel, once per font (an empty one in any font until 2026-11-24). *Reason:* the user's choice: the dialog blocked FontLab and the call, repeated the chat, and made agents avoid `get_current_font`; OUTPUT is the place for Glyphbridge warnings (2026-11-13).
- **The one dialog kept: deleting `.notdef`.** `delete_glyph(".notdef")` gets its own confirmation text (every font needs it as glyph 0), default No. *Reason:* the person is at a decision point in FontLab already.
- **Urgency by the font's state, not the person's skill:** missing is always flagged clearly; empty is called a likely oversight only in a mature font, otherwise not raised (2026-11-24). **Mature:** the font has all 26 uppercase and 26 lowercase English letters (by Unicode, U+0041–005A and U+0061–007A) and at least one of them is drawn (a node or a component on its modern layer). *Reason:* the user's choice over kerning (a monospaced font may be finished without it) and a glyph count (placeholders); the drawn check stops at the first drawn letter and runs only when `.notdef` is empty.
- **The agent adapts the explanation:** by default one sentence and an offer to say more; none for a person who shows font-production experience; an empty `.notdef` in an early font is never presented as an error. *Reason:* the user's choice; no skill profile is stored.
- **The automatic checks can be switched off with `GLYPHBRIDGE_NOTDEF_WARN=0`** (a setting for scripts since 2026-11-24); `check_notdef` still answers on request.
- **"Already noted" is remembered per font by its package `fgId`, not its file path.** *Reason:* all unsaved fonts shared one slot, and the agent was then told a notice had been shown for a font that never had one (found 2026-11-21).

### 2026-11-21: self-closing dialogs (research SC 1588–1593; built, listener 0.203 / server 0.83)

- **Every Glyphbridge dialog (the Yes/No of `delete_glyph` and `remove_kerning_group`) closes by itself after 45 s, counted as no answer.** *Reason:* the user's choice over 40 s; with the server's margin the whole call stays under the shortest AI-app limit (60 s), and the slowest answer seen took 34 s (GT 1568).
- **The default button counts down ("No (44)"), and the text says what happens without an answer.** *Reason:* the user's choice over a fixed sentence, so a dialog never vanishes by surprise. A label changed once a second while the dialog waits was seen live (CD 1596–1598). The closing itself uses the pure Qt connection (SC 1590–1592), so it never depends on the countdown.
- **No answer in time: the reply says so and that nothing changed (`not_answered_in_time`); the agent tells the person and asks before trying again, saying they will have 45 s.** *Reason:* the user's choice over one automatic retry.
- **The server waits 55 s (was 120 s); the 45 s is set in the server and sent with each request; the dialog tools refuse a listener without self-closing dialogs.** *Reason:* the user's choice; the listener answers right after its dialog closes, so past 55 s FontLab is busy or frozen, reported as an unknown outcome while the AI app still listens.
- The `.notdef` notice is no longer a dialog (the next entry above).

### 2026-11-21: AI apps' time limits: a dialog that closes itself, and the change count in the listener (research TO, TO2, SC 1577–1593)

- **No tool call may outlast a fixed time budget below the shortest limit of any AI app: a dialog the listener shows closes by itself within that budget and counts as no answer (option C).** *Reason:* the user's choice over handing the answer to a second call (options A, B): one call, one honest outcome, and a late Yes can no longer act unseen. The limits differ by app and version (Code tab 60 s, Desktop chat about 80 s, ChatGPT Desktop documented 60 s) and are out of Glyphbridge's control, so no app-specific tests are needed. SC 1590–1593: both timer forms close a waiting dialog on time. The budget and the wording are a design to come.
- **The change count behind the save reminder moves from the server into the listener, per font (option i).** *Reason:* the user's choice: an AI app can replace the server process at any time, losing the count and the reminder (TO 1582), and one server can serve two apps (TO2 1587); the reminder concerns the font, whichever app changed it. Reading FontLab's own unsaved state (option ii) stays a later refinement; its reset on save cannot be proven in Demo mode.

### 2026-11-20: renaming and removing kerning groups (research listener 0.199, GE0–GK 1499–1545; built listener 0.200 / server 0.82)

- **Two tools, `rename_kerning_group` and `remove_kerning_group`, one group per call.** *Reason:* the user's choices (A, A); removing is a different act from renaming, as with `remove_kerning` (2026-11-19).
- **`remove_kerning_group` takes `pairs`, required, `"keep"` or `"delete"`, with no default.** *Reason:* the user's choice; the two change kerning a lot in opposite directions (GE 1518, 1520; GL; GK).
- **A removal asks Yes/No in FontLab, default No; a rename asks nothing.** *Reason:* the user's choice; no tool can bring a removed group back, while a rename is undone by renaming back.
- **A new name that is also a glyph's name is allowed, with a note (`same_name_glyph`); one that is any group's or class's name is refused.** *Reason:* the user's choice; FontLab names classes after a member, and the kerning tools mark a class side with `@`.
- **After a change: the mark through one member glyph, ONE `notifyPackageContentUpdated(<package fgId>)`, and a read of one member's group id (`fontlab_caught_up`).** *Reason:* without the refresh FontLab's panels and the glyphs' ids lag until a font switch (GE 1512–1516); with it they caught up (GR, GL, GK). The rename reports the new id (GE 1511).

### 2026-11-20: the repository's GitHub address

The rule against personal data in live files ([AGENTS.md](../../AGENTS.md)) gets a second exception: the repository's own GitHub address, which contains the owner's account name, where install instructions or links need it (today the root README). *Reason:* a public repository cannot be installed or linked without its address.

### 2026-11-20: class kerning in `set_kerning` and `remove_kerning` (research listener 0.193, CW 1409–1417; built listener 0.194 / server 0.78)

- **The two tools are extended; no new tools.** *Reason:* a class entry is the same call with a different key (CW); one place for agents, and the mark, refresh, approval and stop rules carry over. Glyph-only calls keep their path, calls and replies.
- **A side written `@name` (the ASCII `@`) is a kerning group;** it must be confirmed by `items()` and `getAllGroups()` and stand on a side that fits (left or both on the left, right or both on the right), else the request is refused before any write. *Reason:* `@` cannot occur in a glyph name; it replaces "class names are not accepted" with "accepted only when marked and confirmed".
- **The 250 approval counts entries;** the reply names each class's side and member count and says how far the value reaches; member pairs are not read.
- **A class pair is verified by its exact entry and one sample glyph pair** (the first member of each class side that is a glyph of the font): `applied`, or `covered` by the sample's own exception; `entry_before` allows a revert.
- **A glyph side named like a kerning group is written as the glyph, with a note** (`write @name to kern the group`). Limit, found in the build: only the class list the request already read is used, so no FontLab call is added; a glyph that is not a member of its namesake group gets no note.
- **Whole units:** the existing refusal of a fraction covers class values, so FontLab's rounding of them needs no research.
- *Reason for the rest:* the user's answers, one question at a time.

### 2026-11-19: removing kerning pairs, `remove_kerning` (research listener 0.191, KD 1380–1390, KDC 1391–1397; built listener 0.192 / server 0.76)

- **A tool of its own; `set_kerning` stays unchanged.** *Reason:* removing is a different act from setting a value; a separate name keeps an agent from removing a pair by passing 0; `set_kerning` is live-proven.
- **A pair with no glyph : glyph entry gets a note, not an error; the other pairs go on.** When a class gives the pair its value, the note names the class and the value that still applies.
- **A glyph : glyph exception over a class may be removed; the reply reports the class value that applies again** (`class_value_applies`). *Reason:* KDC 1395–1397 ([topics/kerning.md](../topics/kerning.md) §16): only the exception went, the class value applied again, the panel showed the class row.
- **More than 250 pairs need the person's approval** (`confirmed_large_write`), as `set_kerning`.
- **The first removal that cannot be confirmed stops the request;** the pairs before it are reported removed, the rest `not attempted`, as `set_kerning`.
- **The call is `remove(((left, False), (right, False)))`; its return value is ignored, only the re-read counts** (the entry `None` after, `len()` one lower). *Reason:* defect B; the return value follows the form, not the outcome (1387, 1390).
- **After a removal that changed the table: the mark (`notifyChangesApplied`) and the panel refresh (`notifyPackageContentUpdated`), as `set_kerning`;** no change, no calls. The mark for a removal alone is untested (Demo mode).
- *Reason for the rest:* the user's answers, one question at a time.

### 2026-11-19: the author's name in LICENSE

The rule against personal data in live files ([AGENTS.md](../../AGENTS.md)) gets one exception: the author's name as the copyright holder in the LICENSE file. Nothing else personal goes there or anywhere else (no e-mail address, user name or path). Reason: a license needs a named copyright holder; the user's choice before adding LICENSE.

### 2026-11-19: kerning group membership, `get_kerning_groups` (P1.6; research listener 0.188–0.189; built listener 0.190 / server 0.75)

- **The side comes from the modern `items()` of the master's kerning groups (route C), not from the legacy `kerningLeft` / `kerningRight` nor from `values()` matched by members.** *Reason:* the user's choice; one modern call gives name, members and side (KG 1373–1375, [topics/kerning.md](../topics/kerning.md) §9.10).
- **A read tool of its own; `get_kerning` stays unchanged.** *Reason:* separate reply shapes and limits; `get_kerning` is live-proven.
- **Every kerning group may be listed; above 250 groups only after the person's approval** (`confirmed_large_read`, the rule of 2026-10-27). **The full list includes members.**
- **Kerning groups only.** OpenType classes and Glyph tags are not read by this tool. **Glyphbridge must eventually work with OpenType classes too, through a tool of their own** ([ROADMAP.md](../ROADMAP.md) P1.7).
- **Every read is cross-checked with `getAllGroups()`;** a group whose sources disagree is reported with both versions, never settled by the tool.
- **An unknown name is an error for that name only;** the other names are read, and a glyph in no kerning group gets a plain note.
- *Reason for the rest:* the user's answers, one question at a time; the font and master matching follow `get_kerning`.

### 2026-11-12: the create-font tool (listener 0.146 / server 0.60)

- **`create_font` works whether or not other fonts are open, and may make more than one font per listener run;** the once-per-run limit stays on the probe. *Reason:* the user's choice; 834 and 835 made two fonts in one FontLab session, and the native reference belongs to FontLab, not to the listener.
- **A named font also gets the legacy `font.info.familyName`,** written only when the font in front reads the new font's own family. *Reason:* the user's choice (option A): the server names a font from it, and the FONTS panel gave the font its own line only with it (885). Risk: it reverted once (872).
- **A family name gives a PostScript name of at most 63 characters and holds none of `[](){}<>/%`; one check serves `create_font` and the `/debug/tryfont` probe.** *Reason:* the user's approval; the approved "58 characters" let the PostScript name reach 66, and PostScript names may not hold those characters.
- **What can be improved goes to [ROADMAP.md](../ROADMAP.md) (P0.5c, P0.9, P0.10); what cannot is told to the person, in the agent's reply and in FontLab's OUTPUT panel.** *Reason:* the user's rule.

## Moved and condensed on 2026-12-04, each entry in full

Moved from [DECISIONS.md](../DECISIONS.md) to keep it within its budget (the user's approval of 2026-12-04), unchanged except for the link paths. Still in force; [DECISIONS.md](../DECISIONS.md) keeps each one condensed under the same heading. "Above" in the `add_contours` entry means in DECISIONS.md.

### 2026-12-03: the Windows and Mac forks merged; the Mac visit's builds are named "Mac fork"

- **The Mac visit's results, made on a clone of `ac42a24` before the Windows work of 2026-11-28 was committed, are kept as their own commit, unchanged, and merged into `main` by a merge commit; the merged code is listener 0.226 / server 0.102. A bare version number means the Windows line; the Mac visit's builds are written "Mac fork 0.223", "Mac fork 0.224" and "Mac fork server 0.100", and its records keep the numbers FontLab showed. The Mac fork's stub cases moved to free numbers (3130–3136, 3140–3146, part 61).** *Reason:* the user's approval of the merge plan ("Yes. Build v0.226 / v0.102 as described."): both forks had built different code under the same numbers and used the same stub case numbers, which git merged without a conflict. *To avoid it:* commit and push before working on another computer ([archive/MAC-SESSION-PLAN-visit-2026-11-30.md](MAC-SESSION-PLAN-visit-2026-11-30.md), W1).

### 2026-11-19: Glyphbridge Community Source-Available License

- **Glyphbridge uses custom source-available terms, not an OSI open-source license.** Eligible users are individuals acting on their own behalf, schools and non-profits of any size, and organizations with fewer than 10 people (owners, employees, and regular freelancers; not customers or one-time suppliers). Larger organizations other than schools and non-profits need a separate license. Eligible commercial use is free; Glyphbridge itself cannot be sold, while users may sell work made using it.
- **Free copies and modified forks may be shared under the unchanged license,** with the copyright notice retained, changes identified, and no claim that a fork is official. Modified forks may be public, but use rights remain limited to eligible users. Unmodified copies may not be re-hosted as separate downloads; direct people to the official installation page.
- **The effect of an eligible organization's later growth is intentionally unspecified.** The four URL placeholders remain for now, and the values section is non-binding. License text: [LICENSE](../../LICENSE). *Reason:* the user's stated access and sharing goals.

### 2026-11-25: `remove_contours`, the third edit tool (research listener 0.207–0.209, ED5–ED7 1694–1719; built listener 0.210 / server 0.91)

- **A call that removes every contour is allowed and leaves the glyph empty, with no shape (choice C).** *Reason:* every tool then treats the glyph as a new empty one; ED7 (1715, 1717) showed that FontLab's sync removes the shape left with no contour, so no `removeShape` call is needed.
- **Each contour to remove is named by `index`, `node_count` and its first node `start`, with `expected_contours` for the glyph; any mismatch refuses the whole call (choice B).** *Reason:* removing cannot be undone (Edit > Undo offered nothing, 1703), and a count alone does not catch a contour reordered or redrawn since the read.
- **FontLab asks Yes/No on every call, as `delete_glyph` does (choice B).** *Reason:* one general rule: a tool that destroys drawn work asks in FontLab.
- **The same cases as `add_contours` (`_EDIT_ACCEPTS`); the glyph is checked again after the Yes; contours go highest index first; verified as `add_contours` is, plus 0 shapes after the sync when all go; the removed contours are returned.** *Reason:* one reply shape for the edit tools; the person may edit the glyph while the question is open.
- *Reason for all:* the user's answers, one question at a time.

### 2026-11-24: `add_contours`, the second edit tool (research listener 0.206, ED4 1657–1664; built listener 0.207 / server 0.89)

- **A tool of its own, not a mode of `draw_path`.** *Reason:* `draw_path`'s refusal of a glyph that is not empty stays a safety net; adding is a different FontLab call (`shape.shapeData.addContour` on the existing shape) with a different check.
- **Curved and open contours were researched by probe before the build** (choice B). *Reason:* each half was proven apart, their combination was not.
- **A shape with its own transform, several shapes, a component and a Power Brush shape are refused**, as by `move_nodes` ([topics/refusals.md](../topics/refusals.md)). *Reason:* only one plain shape without a transform was seen; Power Brush risks the person's work (F1). Several shapes and components: lifted by the entry of 2026-11-25 and 2026-11-26 above.
- **Verified as `move_nodes` is:** the re-read nodes; sidebearings computed from them, FontLab's lagging values shown apart; `undo_note`; marked whenever the outline changed. *Reason:* the same lag (ED2–ED4); one reply shape for both edit tools.
- **`expected_contours` is required.** *Reason:* a contour placed against a stale read lands wrongly yet reads `verified`; a count needs nothing from FontLab that lags.
- **`draw_path`'s input; new contours last, in order; 2,000 nodes counted over the whole glyph.** *Reason:* the cap protects the request time.
- *Reason for all:* the user's answers, one question at a time.

## Moved on 2026-12-12 (budget), still in force

The entry below was moved from [DECISIONS.md](../DECISIONS.md) to keep it within its budget; it is not superseded, and a short pointer stays there. Links adjusted to this folder.

### 2026-11-20: whole-unit widths in `set_glyph_width` (listener 0.197 / server 0.80)

- **A requested width is rounded to the nearest whole unit, a half rounding up (rule B), and the reply says so** (`width_rounded`). *Reason:* the user's choice (B) over refusing a fraction as `set_kerning` does: FontLab's own width field rounds a typed 437.5 to 438 (AW2 1456), while `advanceWidth = 437.5` through the API left FontLab's two views apart (AW 1449).
- **A width that moved, but not to the request, is reported as changed, counted and marked; "NOT changed" only when the width did not move.** *Reason:* the design rule ([PROJECT.md](../PROJECT.md)); the reply of 1449 was false.
- **FontLab's OUTPUT line does not show the rounding; only the chat reply (`width_rounded`) does.** *Reason:* the user's choice (2026-11-20, after AW3 1462): the server rounds before the listener sees the value, and showing it there would need a server change, which was not wanted.


## Condensed on 2026-12-23, each entry in full

Condensed in [DECISIONS.md](../DECISIONS.md) (budget; the user's "Apply it all"). Still in force; links adjusted to this folder.

### 2026-11-27 and 2026-11-28: fonts with several masters (research MM 2046–2062, MR–MR9 2070–2148; first build listener 0.224 / server 0.100, run live MM2 2149–2184)

Facts: [topics/masters.md](../topics/masters.md). Condensed on 2026-12-07; full text: [archive/DECISIONS-ARCHIVE.md](DECISIONS-ARCHIVE.md) ("Tidied on 2026-12-07").

**Which master**
- **B as the base: a write goes to the current master, and the reply names it. A tool not yet seen on a font with two masters refuses on such a font until a run has shown what it does.** *Reason:* MM saw five write tools change only the current master; FontLab stays the oracle for the rest.
- **Masters by name (choice d): tools address a master by name, by default FontLab's current master; glyph layers are looked up by that name, not `activeLayer`, and kerning uses that master's own table.** *Reason:* selecting a glyph without the current master's layer moved FontLab's current master while other glyphs kept theirs, so glyph and kerning tools would have written different masters (2085–2088).
- **Refined 2026-11-28 (the build approval): reads look a master's layer up by name and change nothing; a write to the current master first makes its layer the glyph's active one (`flLayer.setActive()`).** *Reason:* some calls act on the active layer only (`flGlyph.setSB`); layers added through the API need a sync at once (MR7–MR9).
- **Goal: writes to chosen masters, and structural edits (contours, components) on every master at once; researched first.** *Reason:* a contour added to one master breaks interpolation (2059).

**Telling the person**
- **The agent tells the person once per conversation per font which master it works on, again when the current master changes between calls, and always when FontLab carries a write to another master; the facts stay in every reply (choice b).** *Reason:* speak when it matters (2026-11-21); FontLab carried a width to an empty master layer (2056).
- **Refined 2026-11-28, after MM2 (choices b and i): a write is refused once, with nothing changed, while FontLab's current master has not been named to the agent for that font: when it changed since the last call (b), and when none has been named yet in this server process (i). The agent tells the person, then repeats the call.** *Reason:* the person heard of a change of master only after the write that met it (2182); the cost is one extra call after a switch.
- **Refined 2026-12-07 (after DU 2697–2714): `delete_glyph` and `set_glyph_unicode` stay without the master check and without a refusal.** *Reason:* neither writes to a particular master; one run each left the other glyphs read unchanged ([topics/masters.md](../topics/masters.md) §12).

**The `master` parameter**
- **Refined 2026-12-05 (the build approval of listener 0.233 / server 0.105): (1) one mechanism: the named master replaces the current one where the layer is chosen; (2) ten tools: the six glyph writes that run on two masters, `get_glyph_outline`, `get_glyph_width`, `get_kerning` and glyph : glyph `set_kerning`; (3) no master check when a master is named; (4) a font with one master accepts its own name; (5) a failure about the master is reported, not blocked.** *Reason:* one mechanism reuses every route's checks; the person's request already names the master; a block would keep state for a case never seen.
- **Refined 2026-12-07 (after V108): a write with `master` makes no layer switch. It writes to the named master's layer directly; `set_glyph_sidebearings` moves the outline by one layer transform, then the width, from the box of the nodes, not `inkBox()`. A write that still moves FontLab's master refuses on such a glyph instead.** *Reason:* the switch itself moved FontLab's master (2559, 2590c); a refusal would block the commonest request, the glyph the person is looking at; `inkBox()` lags after a node edit (2473).
- **Built 2026-12-07 (the agent's choices in autonomous mode, confirmed by the user that day):** (a) on a master that is not current `set_glyph_sidebearings` takes layers of plain shapes with identity transforms only; (b) its shift and width are whole units, and the reply says `sidebearings_rounded` when that differs; (c) naming FontLab's current master behaves as no name; (d) a `master` parameter needs listener 0.239. *Reason:* (a) `applyTransform` on other shapes was never probed; (b) as the width and drawing tools write; (c) aligning to the current master cannot move it; (d) an older listener switches layers.

**Reading, sync and new glyphs**
- **Refined 2026-12-05 (the build approval of listener 0.234): on a font with several masters no legacy route stands in where the modern one gave no answer; with a master named, it may only on a font with exactly one master.** *Reason:* FontLab's legacy view can show another master (2074), so a fallback could read or write the wrong one under the right name.
- **Refined 2026-12-07 (option A; listener 0.236 / server 0.108): an outline read of a layer that is not the glyph's active one takes FontLab's horizontal values from that layer's own ink box and advance width; when the box disagrees with the nodes the read stays `unverified` with the lag note.** *Reason:* the user's choice over skipping the horizontal check there; that it applies also with no master named is the agent's choice, confirmed by the user.
- **Sync check (choice ii): the legacy node comparison is skipped, the font is marked after a verified edit, and the reply says the legacy check does not apply; the sync advice ("open the glyph, then any request") is corrected.** *Reason:* the legacy view showed another master (2074, 2076a), and `font.update()` lost nothing (2078, 2079).
- **A new glyph gets a layer for every master, as FontLab's Font > New Glyph does (choice a).** *Reason:* a missing layer refuses drawing (2062), risks the Add Component crash ([FONTLAB-API-RULES.md](../FONTLAB-API-RULES.md) §9) and can split the current master (2085–2087).
- **Refined 2026-12-05 (after the MR10 repeat): whether layer counts leave out service layers such as `#instance` ([topics/masters.md](../topics/masters.md) §9) is decided later, after a research run on a font with one master.** *Reason:* layers are looked up by name, so nothing built needs the answer.

- *Reason for all:* the user's answers, one question at a time.

### 2026-11-21 and 2026-11-24: speak only about real issues; the `.notdef` notice (built, listener 0.203 / server 0.83–0.84)

Merged on 2026-11-24; each entry in full: [archive/DECISIONS-ARCHIVE.md](DECISIONS-ARCHIVE.md) ("Merged and condensed on 2026-11-24").
- **Glyphbridge raises only what stands in the way of the person's progress, at the moment it matters; chores are never pushed.** *Reason:* the user's goal of 2026-11-24: guidance only when issues show up, no chores unless needed to make progress.
- **No read tool shows a `.notdef` dialog** (`get_current_font`, `get_glyph_outline(".notdef")`, `check_notdef`). *Reason:* the user's choice (2026-11-21): the dialog blocked FontLab and the call, repeated the chat, and made agents avoid `get_current_font`.
- **What is raised depends on the font's state, not the person's skill:** a missing `.notdef` always, clearly; an empty one only in a mature font, as a likely oversight. Each reaches the person once per font, through the chat (the agent's instruction) and one line in FontLab's OUTPUT panel, the place for Glyphbridge warnings (2026-11-13). An empty `.notdef` in a font still in progress (not mature, or maturity unknown) is not raised: the automatic checks tell the agent to say nothing, nothing is noted in FontLab, and `create_font` does not mention it. **Mature:** the font has all 26 uppercase and 26 lowercase English letters (by Unicode, U+0041–005A and U+0061–007A) and at least one of them is drawn (a node or a component on its modern layer). *Reason:* the user's choices; maturity over kerning (a monospaced font may be finished without it) and a glyph count (placeholders); the drawn check stops at the first drawn letter and runs only when `.notdef` is empty.
- **`check_notdef` answers about an empty `.notdef` only when the person asked;** an agent that calls it on its own says nothing about one in a font in progress. *Reason:* a question deserves an answer; an unasked check is still a chore.
- **The agent adapts the explanation:** by default one sentence and an offer to say more; none for a person who shows font-production experience; an empty `.notdef` is never presented as an error. *Reason:* the user's choice; no skill profile is stored.
- **The one `.notdef` dialog kept: deleting it.** `delete_glyph(".notdef")` gets its own confirmation text (every font needs it as glyph 0), default No. *Reason:* the person is at a decision point in FontLab already.
- **"Already noted" is remembered per font by its package `fgId`, not its file path.** *Reason:* all unsaved fonts shared one slot, and the agent was then told a notice had been shown for a font that never had one (found 2026-11-21).
- **`GLYPHBRIDGE_NOTDEF_WARN=0` switches the automatic checks off; it is a setting for scripts and automation,** documented in [topics/server-and-endpoints.md](../topics/server-and-endpoints.md) only; `check_notdef` still answers on request. *Reason:* the user's choice (a line in the root README was too insignificant); with fonts in progress left alone, designers have nothing to switch off.
- Open: whether a missing `.notdef` is a real issue depends on what FontLab's export does without one (not seen live; an export is probably blocked in Demo mode).

### 2026-11-24: both counts, through a change log

- **The change count is kept on both sides; the listener's record decides.** Supersedes nothing: it refines option (i) of 2026-11-21. *Reason:* the user's choice after the discussion of 2026-11-24. The listener knows what FontLab executed, per font and client; only the server knows which replies never came back.
- **The mechanism: a change log with an ID per write.** The server sends a unique ID with each write, and a server-run ID made once per server process. The listener logs what it executed (ID, font `fgId`, client, kind, one sequence number per listener run, a run ID). The server keeps the IDs that got no reply and a bookmark per font. *Reason:* one mechanism resolves every disagreement, saving development time (the user's aim).
- **Five general rules:**
  1. The listener decides whether a change happened; an unanswered ID is asked about.
  2. When in doubt, remind; changes are matched by ID, never added together.
  3. Unknown is said, never zero.
  4. Bookmarks, no reset.
  5. Another client's changes are named, not hidden.
- **The user's choices (2026-11-24), one question at a time:** the log keeps the last **1,000 entries** per listener run (about 1 MB, estimated, to be measured), each font's running total always kept, older entries reported as dropped; **one sequence number per listener run**, so the server keeps one bookmark; a server process without a bookmark **reminds once about earlier changes still in the log**, saying they may already be saved. *Reason:* a new session and a replaced server process look the same to the server, and staying silent would bring back TO 1582.
- **A write counts one change per listener request, as the log records it** (server 0.99, after XT5 2024, where an expansion of three glyphs gave 23 against 25). *Reason:* rule 1, the listener's record decides; the kerning writes and `add_component`'s list already counted so.

### 2026-11-26 and 2026-11-27: a tool that expands element transforms (research listener 0.218–0.220, XT–XT4 1952–1981; built listener 0.221 / server 0.98, run live XT5 1982–2024)

- **Glyphbridge is to offer FontLab's Expand Transformation as a tool. It must be feature rich, and agents must offer it at the moment it helps, explaining in plain words what it does and why it may be needed.** *Reason:* the user's requirements; an expansion is permanent unless Undo reaches it ([topics/transforms-and-undo.md](../topics/transforms-and-undo.md)).
- **When the agent offers it:** (1) an edit tool meets a shape with a transform: the agent offers to expand first (choice A); editing through the transform is a later research item (B); (2) the person asks for it; (3) in passing, once per glyph per conversation, for a glyph the task touches: a scale of 80–120 % on either axis (100 % excluded), a rotation or slant up to 15°, or a pure offset (no scale, rotation or slant) whose horizontal and vertical parts are each at most 10 % of the em; components are not mentioned; (4) tidiness: optional, as a suggestion, never as a warning.
- **Components are refused in the first build; their expansion is researched later.**
- **The first build:** a preview; scope one shape, a glyph's transformed plain shapes, or a list of glyphs; the old transform in every reply; Undo through the recursive mark; a rounding report. **Scheduled enhancements:** restoring a returned transform; a font-wide finder.
- **Approval in chat only, no FontLab dialog; a list of more than 30 glyphs needs explicit approval** (the Undo check this rested on passed, XT5 1990, 1991).
- **Every offer states three facts:** what becomes permanent, the largest rounding shift, how to take it back; the background adapts as for `.notdef` (2026-11-21).
- *Reason:* the user's answers, one question at a time (2026-11-27).

### 2026-11-25 and 2026-11-26: several shapes in the three edit tools (research listener 0.213–0.214, ED8–ED10 1807–1856; built listener 0.215 / server 0.94)

- **Contours keep `get_glyph_outline`'s glyph-wide numbers; a contour drawn by a component is refused.** *Reason:* the agent edits with the numbers it reads; a component's contours are its source glyph's own (ED8 1815, 1825), so editing one would change every glyph that uses the source.
- **`add_contours` adds into the only plain shape; with two or more plain shapes it needs `shape`, the element index.** *Reason:* one numbering for the agent, and an explicit choice only where the glyph leaves one to make.
- **Two or more plain shapes are included** (after ED9 1833–1839). *Reason:* the user's choice once the probe had edited either of two plain shapes.
- **Beside the edited shape only components moved by an offset and plain shapes without a transform; anything else refuses the whole call.** *Reason:* only those were seen live; lifting the rest needs a probe run of its own.
- **`remove_contours` may empty one plain shape among several; verified only if that shape is gone after the sync and every other shape and source is unchanged.** *Reason:* the one-shape rule (choice C, 2026-11-25) applied to several shapes; an emptied shape beside others was not seen before the build.
- **A glyph of components only gets ONE new plain shape after them for `add_contours`** (research first: ED10 1849, 1850). *Reason:* the user's choice after the probe added such a shape without touching the components or their sources.
- **Every edit also checks the other shapes (kind, source, offset, contour count) and every component's source glyph; a change there makes the call unverified, nothing restored.** *Reason:* the edit tools' rule of no automatic restore (2026-11-15), extended to the shapes a call must not touch.
- *Reason for all:* the user's answers, one question at a time. The same rules hold for the seven newer edit tools since 0.264 / 0.133.
- **After MS (listener 0.216 / server 0.95): a component's contour is refused before any other check, naming the source glyph to edit instead; `add_contours` always reports in `shape` the shape that received the contours** (MS 1870, 1871). *Reason:* the stale-request advice sent the agent into a loop of reading and retrying, and the agent should never have to work out where its contours went; the user's choice A, 2026-11-26.

## Moved on 2026-12-26 (budget), still in force

Word for word from DECISIONS.md.

### 2026-11-30: `.mcp.json` keeps the Windows path; a macOS venv gets a link

- **The repository's `.mcp.json` keeps `venv/Scripts/python.exe`. On macOS the venv gets a link at that path, `venv/Scripts/python.exe` → `../bin/python`, made in the README's macOS step 2 and RUNBOOK step 5 (MC 3003).** *Reason:* the user asked for a fix that covers every Mac, not one machine. `.mcp.json` takes one command, and `venv/` is not in git. Rejected: a local-scope entry (one Mac only), an environment variable in the command (apps opened from the Dock may not see it), a system Python (no name is the same on both systems, and it would bypass the venv). Windows is unchanged.

### 2026-11-26: GEMINI.md, notes for Gemini in Antigravity only

A root file beside CLAUDE.md and CODEX.md, named in AGENTS.md's startup line. *Reason:* Antigravity loads AGENTS.md and GEMINI.md by itself and ignores other names such as ANTIGRAVITY.md (its documentation; checked 2026-11-26), so the file needs no import, and one would load AGENTS.md twice; named after the model family, as Gemini CLI's own file is. Rules for every agent stay in AGENTS.md.

### 2026-11-20: CODEX.md, notes for Codex only

A root file beside CLAUDE.md, named in AGENTS.md's startup line. *Reason:* Codex loads only one instruction file per folder (AGENTS.md here) and has no import syntax, per its documentation; named CODEX.md after the agent, not the app. Rules for every agent stay in AGENTS.md.

## Budget history (moved from MARKDOWN-MAP on 2026-11-17)

The budget history as MARKDOWN-MAP.md held it, moved unchanged except for the link paths. Later changes: [DECISIONS.md](../DECISIONS.md) until 2026-11-20; since then the section "Budget changes since 2026-11-13" at the end of this file.

Not core, but budgeted: the root [README.md](../../README.md), the end-user install guide, has a budget of 500, and [WATCH-POINTS.md](../WATCH-POINTS.md) a budget of 2,500 (2026-11-03, raised from 750 to 950 and then to 1,250 the same day, [archive/DECISIONS-ARCHIVE.md](DECISIONS-ARCHIVE.md); 2026-11-04, raised to 1,500, the same archive; 2026-11-09, raised to 1,800, the same archive, and then to 2,200, [archive/DECISIONS-ARCHIVE.md](DECISIONS-ARCHIVE.md); 2026-11-14, raised to 2,500, [DECISIONS.md](../DECISIONS.md)). [WHAT-WORKS.md](../WHAT-WORKS.md) has a budget of 2,500 (2026-11-09, 1,500, [archive/DECISIONS-ARCHIVE.md](DECISIONS-ARCHIVE.md); 2026-11-10, raised to 1,700, the same archive; 2026-11-12, raised to 2,000, the same archive; 2026-11-17, raised to 2,250 and then to 2,500, [DECISIONS.md](../DECISIONS.md)).

**Reference totals:** 13,450 words including the root README, and 12,950 for the startup core files. These are reference figures, not caps. The guide's starting budgets totalled 8,500 and 8,000. On 2026-11-01, CLAUDE.md (200) was added, CHECKLIST.md was raised from 1,000 to 1,300 and CURRENT-STATUS.md from 800 to 1,250. On 2026-11-03, CURRENT-STATUS.md was raised to 1,350 and DECISIONS.md from 1,200 to 1,350, then to 1,450 and 1,700 (those entries are in [archive/DECISIONS-ARCHIVE.md](DECISIONS-ARCHIVE.md)). On 2026-11-04, CURRENT-STATUS.md was raised to 1,600 and then 1,800, DECISIONS.md to 1,900 and then 2,000, and CHECKLIST.md to 1,400 ([archive/DECISIONS-ARCHIVE.md](DECISIONS-ARCHIVE.md)). On 2026-11-09, CURRENT-STATUS.md was raised to 2,000 and DECISIONS.md to 2,200 ([archive/DECISIONS-ARCHIVE.md](DECISIONS-ARCHIVE.md)). On 2026-11-12, CURRENT-STATUS.md was raised to 2,200 ([archive/DECISIONS-ARCHIVE.md](DECISIONS-ARCHIVE.md)). On 2026-11-13, CURRENT-STATUS.md was raised to 2,500 ([DECISIONS.md](../DECISIONS.md)). On 2026-11-14, PROJECT.md was raised from 850 to 1,000 and MARKDOWN-MAP.md from 900 to 1,000, then DECISIONS.md from 2,200 to 2,500 ([DECISIONS.md](../DECISIONS.md)). On 2026-11-17, DECISIONS.md was raised from 2,500 to 2,800, then CURRENT-STATUS.md from 2,500 to 2,750 and later to 3,000, and CHECKLIST.md from 1,400 to 1,500, and DECISIONS.md from 2,800 to 3,000 ([DECISIONS.md](../DECISIONS.md)).

## Budget changes since 2026-11-13

Moved from [DECISIONS.md](../DECISIONS.md) on 2026-11-20 (the user's choice), unchanged except for the link paths; new budget changes are added here, newest first. Rows above that say "condensed … into" a DECISIONS.md entry on word budgets now point here. Current values: [MARKDOWN-MAP.md](../MARKDOWN-MAP.md).

### 2026-12-27: CHECKLIST.md budget 3,400 → 3,900

The user's request ("CHECKLIST.md budget +500"), after the records of tests 4700–4704 left the file at 3,394 words. Nothing was moved. CHECKLIST.md is a startup core file, so the reference totals become 43,000 and 40,550.

### 2026-12-26: DECISIONS.md budget 17,500 → 19,000, WHAT-WORKS.md budget 7,750 → 9,250, FONTLAB-API-RULES.md budget 10,500 → 12,000, the root README.md budget 2,100 → 2,200

The user's choice and figures, after the documents health check left the four files close to their limits: 17,403, 7,734, 10,430 and 2,089 words. Reference totals then 42,500 and 40,050.

### 2026-12-26: the root README.md budget 2,000 → 2,100, CHECKLIST.md budget 3,250 → 3,400, CURRENT-STATUS.md budget 7,700 → 8,000

The user's choice ("moderate amount of budget raises" for the three; the agent chose the figures). The root README, at 1,999 words, needed the warning that FontLab's Undo can delete added glyphs and kerning; CHECKLIST.md stood at 3,244 and CURRENT-STATUS.md at 7,578. Reference totals then 40,900 and 38,550.

### 2026-12-25: DECISIONS.md budget 16,000 → 17,500

The user's request ("Raise the budget of DECISIONS.md +1500"), after a health check of the documents found the file at 15,904 of 16,000 words. Nothing was trimmed or moved. DECISIONS.md is a startup core file, so the reference totals become 40,350 and 38,100.

### 2026-12-25: DECISIONS.md budget 15,000 → 16,000, ARCHITECTURE.md budget 2,100 → 2,600

The user's request ("DECISIONS.md budget +1000", "ARCHITECTURE.md budget +500"), at 14,845 and 2,045 words, after the build proposal for keeping the kerned spacing in `edit_glyphs` showed both files near their limits. Nothing was trimmed or moved.

### 2026-12-24: DECISIONS.md budget 13,750 → 15,000

The user's request ("Set the budget of DECISIONS.md to 15000"), after nine entries were moved or condensed the same day ("Moved and condensed on 2026-12-24", below), which brought the file from 13,738 to 13,190 words; they stay there. DECISIONS.md is a startup core file, so the reference totals become 37,350 and 35,100.

### 2026-12-24: CURRENT-STATUS.md budget 6,000 → 7,700, MARKDOWN-MAP.md 1,500 → 1,750, FONTLAB-API-RULES.md 9,500 → 10,500, topics/reading.md 7,250 → 9,000, topics/masters.md 6,000 → 6,500

The user's request, after the session-end report showed the files at 5,997, 1,443, 9,402, 7,244 and 5,975 words. The same day sections 8 and 10 of topics/masters.md moved to [masters-research.md](masters-research.md) and two dead ends of topics/reading.md to [reading-research.md](reading-research.md), since both files had been over; they stay there. CURRENT-STATUS.md and MARKDOWN-MAP.md are startup core files, so the reference totals become 36,100 and 33,850.

### 2026-12-23: WHAT-WORKS.md budget 6,750 → 7,750, topics/kerning.md budget 7,500 → 8,250, DECISIONS.md budget 12,500 → 13,750

The user's request ("WHAT-WORKS.md +1000, kerning.md +750, DECISIONS.md +1250"), after a list of the files still above 90 % of their budget: 6,380, 6,941 and 11,360 words after the same day's tidy-up. Nothing was moved. DECISIONS.md is a startup core file, so the reference totals become 34,150 and 31,900.

### 2026-12-23: the root README.md budget 1,750 → 2,000

The user's choice ("Raise to 2,000"), after the same day's tidy-up left the file at 1,735 of 1,750 words: it is the page people install from, and what remains is mostly install steps and known limits. Not a startup core file, but counted in the first reference total: the totals become 32,900 and 30,650.

### 2026-12-23: FONTLAB-API-RULES.md budget 9,000 → 9,500

The user's choice ("Apply it all"), after a budget review found the file at 8,874 of 9,000 words, with a row to come for each newly proven call; those rows protect against crashes and cannot be moved out. The same day the history of three passages on legacy calls was condensed, the full text in [WHAT-WORKS-and-others-full-texts-2026-12-23.md](WHAT-WORKS-and-others-full-texts-2026-12-23.md). The same review tidied the root README.md, DECISIONS.md, WHAT-WORKS.md, PROJECT.md, mental-model/README.md, topics/geometry.md and topics/server-and-endpoints.md instead of raising their budgets. Not a startup core file: the reference totals stay 32,650 and 30,650.

### 2026-12-15: topics/kerning.md budget 6,750 → 7,500

The user's request ("raise the budget of topics/kerning.md to 7500"), after a budget report found the file at 6,144 of 6,750 words with the kerning tools still being built. The same day the icon note of server 0.55, retired in 0.57, moved word for word to [kerning-research.md](kerning-research.md) §14, and §19's "the server waits up to 120 s" was corrected for server 0.83. A topic file is not a startup core file: the reference totals stay 32,650 and 30,650.

### 2026-12-15: topics/geometry.md budget 6,750 → 7,500

The user's request ("Increase the budget of topics/geometry.md to 7500"), after the same day's tidy-up left the file at 6,212 of 6,750 words: it had taken the lag sightings moved from WATCH-POINTS.md (164 words), and moved the B1–B2 refresh research and the v8 session's change-counter fact to [geometry-research.md](geometry-research.md). A topic file is not a startup core file: the reference totals stay 32,650 and 30,650.

### 2026-12-15: AGENTS.md budget 1,750 → 2,000

The user's choice, after a budget report found the file at 1,575 of 1,750 words. Nothing was moved: every line is a rule in force, and AGENTS.md is the one file every agent loads by itself, so a rule moved out would reach Codex and Antigravity only through the session procedure. AGENTS.md is a startup core file, so the reference totals become 32,650 and 30,650.

### 2026-12-15: WORK-MODES.md budget 600 → 750

The user's choice, after a budget report found the file at 537 of 600 words. The same day the Supervised-mode recap was cut to its pointer, "Everything in AGENTS.md as written." (the rules it repeated are in AGENTS.md). Not a startup core file: the reference totals stay 32,400 and 30,400.

### 2026-12-15: CHECKLIST.md budget 2,750 → 3,250

The user's request ("Do the proposed trims then raise the budget to 3250."), after a budget report found the file at 2,612 of 2,750 words. The same day rows 31 and 91 were trimmed to their status, open items and a link to the evidence, the full rows moved word for word to [CHECKLIST-closed-rows.md](CHECKLIST-closed-rows.md). CHECKLIST.md is a startup core file, so the reference totals become 32,400 and 30,400.

### 2026-12-15: FONTLAB-API-RULES.md budget 8,500 → 9,000

The user's choice, after a budget report found the file at 8,247 of 8,500 words, with a table row to come for each newly proven call. The same day 109 words were removed that each live elsewhere: a second, outdated row for the recursive `notifyChangesApplied` (the current row stays), the live-test questions rule (DECISIONS.md, 2026-11-25) and the gating sentence (ARCHITECTURE.md); and the `create_font` rule was corrected from `isEqual` to `fgId` (listener 0.150). Not a startup core file: the reference totals stay 31,900 and 29,900.

### 2026-12-15: ARCHITECTURE.md budget 1,900 → 2,100

The user's choice, after a budget report found the file at 1,865 of 1,900 words, with a Tools-table row to come for each new tool. The same day 67 words were removed that each live in another file: the components rules (DECISIONS.md), the master check's version note (topics/server-and-endpoints.md §2) and the master-parameter tool count's history (CHANGELOG.md, per the decision of 2026-11-20). ARCHITECTURE.md is a startup core file, so the reference totals become 31,900 and 29,900.

### 2026-12-15: topics/fonts-and-sync.md budget 8,000 → 9,000

The user's choice, after a budget report found the file at 7,952 of 8,000 words. The grouping reading of NM 879–886 and 323 (135 words), which the file itself marked as superseded by NM 894–914, moved the same day to [fonts-and-sync-research.md](fonts-and-sync-research.md) §8k, word for word. A topic file is not a startup core file, so the reference totals stay 31,700 and 29,700.

### 2026-12-15: topics/server-and-endpoints.md budget 8,000 → 9,000

The user's choice, after a budget report found the file at 7,952 of 8,000 words with the kerning tools still being built. Two passages of §4 (the activity log's proof and its live sightings, 209 words) moved the same day to [server-and-endpoints-research.md](server-and-endpoints-research.md) §4, word for word. A topic file is not a startup core file, so the reference totals stay 31,700 and 29,700.

### 2026-12-15: DECISIONS.md budget 11,000 → 12,500

The user's choice, after a budget report found DECISIONS.md at 10,960 of 11,000 words, grown from 9,492 since 2026-12-12 with the kerning work still going on. One superseded bullet (server 0.119's scan without intended marks) moved to the table at the top of this file the same day; every other entry is in force. DECISIONS.md is a startup core file, so the reference totals become 31,700 and 29,700.

### 2026-12-15: CLAUDE.md budget 200 → 300

The user's choice, after a budget report named CLAUDE.md the tightest file (197 of 200 words). Not chosen: moving its three restart notes to RUNBOOK.md, which would take Claude-only facts out of the startup read and break the pattern of CODEX.md and GEMINI.md, which keep their own restart notes. Nothing was moved. CLAUDE.md is a startup core file, so the reference totals become 30,200 and 28,200.

### 2026-12-13: `icons/LOGO.md` budget 250

The user's approval of v1, for a concise description of the logo artwork and its color. The linked file raises the overall reference total from 29,850 to 30,100 words; the startup core total stays 28,100. Nothing was moved.

### 2026-12-12: DECISIONS.md budget 9,500 → 11,000, the root README.md budget 1,500 → 1,750, mental-model/README.md budget 750 → 1,000

The user's request ("Raise the budget of DECISIONS.md and set it to 11000. Set root README budget to 1750. Set mental-model/README.md budget to 1000."), after the report of `measure_pair_spacing` named all three as tight, at 9,492, 1,460 and 725 words. Nothing was moved for it (earlier the same day one DECISIONS.md entry, 2026-11-20 on whole-unit widths, had been moved to this file to stay within 9,500). DECISIONS.md and mental-model/README.md are startup core files, so the reference totals become 29,850 and 28,100.

### 2026-12-08: the root README.md budget 1,250 → 1,500

The user's choice, made before the build of installer v1 ("Let the tight budget of README be raised to make enough room"), over moving the per-app steps by hand to a linked file; the figure was set from the real count after the build, 1,422 words. Nothing was moved. The reference total including the root README becomes 27,850; the core total stays 26,350.

### 2026-12-08: ARCHITECTURE.md budget 1,700 → 1,900, CHECKLIST.md budget 2,500 → 2,750

The user's request, at 1,693 and 2,253 words, after the live check of the listener-start tool (2821–2826) was recorded; the figures were proposed by the agent and approved. Nothing was moved. Both are startup core files, so the reference totals become 27,600 and 26,350.

### 2026-12-08: CHECKLIST.md budget 2,250 → 2,500, mental-model/README.md budget 700 → 750

The user's request, at 2,230 and 697 words, when the live checks of the listener's automatic start (2815–2820) were recorded: CHECKLIST.md's row 91 left under 20 words of room, and the developer README's status paragraph took a clause on the automatic start (the alternatives offered: moving that paragraph's Mac sentence to the archive, or leaving the clause until the tool's live check). Nothing was moved. Both are startup core files, so the reference totals become 27,150 and 25,900.

### 2026-12-07: the root README.md budget 1,200 → 1,250

The user's choice, at 1,166 words, when the list of what an agent can do was brought up to date and the several-masters limit got its full list of refused tools, bringing it to 1,213; the alternative, leaving out the sentence on naming a master and tightening approved wording, was declined. The reference totals become 26,850 and 25,600.

### 2026-12-07: the root README.md budget 1,100 → 1,200

The user's choice, at 983 words, when a "Known limits" section (the Power Brush paragraph moved into it, its label kept for stub test 62h) brought it to 1,166; the alternative, leaving out the items on several open fonts and the tested platforms, was declined. The root README counts in the total including it, not in the startup core files, so the reference totals become 26,800 and 25,600.

### 2026-12-07: WHAT-WORKS.md budget 5,750 → 6,750

The user's request, at 5,699 words, after V112 (2784–2804) left 51 words of room; nothing was moved. WHAT-WORKS.md is not a startup core file, so the reference totals stay 26,700 and 25,600.

### 2026-12-07: ARCHITECTURE.md budget 1,600 → 1,700

The user's choice, at 1,595 words, when a tidy-up (the listener's `/restart` start, the header paragraph split into four bullets, the routes no tool calls added to the table) brought it to 1,631; the alternative, cutting the `add_component` cell's details (kept in WHAT-WORKS.md and the topic files), was declined. ARCHITECTURE.md is a startup core file, so the reference totals become 26,700 and 25,600.

### 2026-12-07: AGENTS.md budget 1,500 → 1,750, MARKDOWN-MAP.md budget 1,250 → 1,500

The user's choice, at 1,449 and 1,240 words, right after the work modes were added, which left 51 and 10 words of room; nothing was moved. Both are startup core files, so the reference totals become 26,600 and 25,500.

### 2026-12-07: WORK-MODES.md budget 600 (new file)

The user's approval of the plan that created the file, at 428 words. WORK-MODES.md is not a startup core file, so the reference totals stay 26,100 and 25,000.

### 2026-12-07: DECISIONS.md budget 8,500 → 9,500

The user's choice, at 8,494 words, when the decision of 2026-12-07 (the Power Brush issue told by the root README alone, server 0.107) was to be recorded; nothing was moved. DECISIONS.md is a startup core file, so the reference totals become 26,100 and 25,000.

### 2026-12-05: WATCH-POINTS.md budget 4,000 → 5,000

The user's request, at 3,923 words, after the MR10 repeat, FI, FW, V232 and IN1 (2456–2512) added an entry and left another (`glyph_has_changes` on a new font's first glyph, 2492, 2506) without room. Nothing was removed or moved. Not a startup core file, so the reference totals stay 25,100 and 24,000.

### 2026-12-03: CURRENT-STATUS.md budget 5,500 → 6,000

The user's request, at 5,454 words, at the end of the session that removed the root README's macOS note and corrected 18 stale claims in the documents; nothing was moved. CURRENT-STATUS.md is a startup core file, so the reference totals become 25,100 and 24,000.

### 2026-12-03: MAC-SESSION-PLAN.md archived, its budget of 3,000 retired

The plan moved to [MAC-SESSION-PLAN-visit-2026-11-30.md](MAC-SESSION-PLAN-visit-2026-11-30.md) after the visit and the merge, as its section 9 said (the user's approval of 2026-12-03). Not a startup core file, so the reference totals stay 24,600 and 23,500.

### 2026-12-03: the budgets of the two forks merged

Both forks raised budgets from the same base without knowing of each other: Windows on 2026-11-28, the Mac on 2026-11-30 (the entries above). At the merge (listener 0.226 / server 0.102) each file keeps the higher of the two: WHAT-WORKS.md 5,750 (Windows; the Mac had 5,500); CURRENT-STATUS.md 5,500 (both); the others as raised on the Mac. The reference totals are the Mac's, 24,600 including the root README and 23,500 for the startup core files (Windows' 23,650 and 22,750 counted only its own raise). No budget was raised at the merge itself.

### 2026-11-30: WATCH-POINTS.md budget 3,250 → 4,000

The user's request, at 3,225 words, after the Mac visit added entries. Nothing was removed or moved. Not a startup core file, so the reference totals stay 24,600 and 23,500.

### 2026-11-30: nine budgets raised

The user's choice, over removing three words from WHAT-WORKS.md or raising that budget alone: "we should raise the budget of the docs that are too close to their limit". Raised: every budgeted file with under 5% or under 30 words free, except MAC-SESSION-PLAN.md (2,906 of 3,000; only its progress line changes before it is archived). Nothing was removed or moved. Word counts at the time:
- WHAT-WORKS.md 4,750 → 5,500, at 4,753 words (over)
- topics/kerning.md 6,000 → 6,750, at 5,976
- root README.md 900 → 1,100, at 873 (its macOS section is due to be rewritten after the Mac visit)
- GLOSSARY.md 500 → 600, at 473
- topics/reading.md 6,500 → 7,250, at 6,452
- topics/geometry.md 6,000 → 6,750, at 5,923
- DECISIONS.md 7,750 → 8,500, at 7,613
- topics/fonts-and-sync.md 7,250 → 8,000, at 7,100
- CURRENT-STATUS.md 5,000 → 5,500, at 4,769

Reference totals 23,150 → 24,600 including the root README, and 22,250 → 23,500 for the startup core files.

### 2026-11-28: CURRENT-STATUS.md budget 5,000 → 5,500

The user's choice, at 4,993 words, over moving the finished MS2 item to the archive, at the end of the session that built listener 0.225 / server 0.101; nothing was moved. CURRENT-STATUS.md is a startup core file, so the reference totals become 23,650 and 22,750.

### 2026-11-28: WHAT-WORKS.md budget 4,750 → 5,750

The user's choice, at 4,745 words, after the MM2 record (2149–2184) was added; nothing was moved. WHAT-WORKS.md is not a startup core file, so the reference totals stay 23,150 and 22,250.

### 2026-11-27: MAC-SESSION-PLAN.md created with a budget of 3,000

The user's choice, at 2,732 words, over 2,500 with cuts. Not a startup core file, so the reference totals stay 23,150 and 22,250.

### 2026-11-27: AGENTS.md budget 1,250 → 1,500

The user's choice, at 1,248 words, found by the session-start check of that day; nothing was moved. AGENTS.md is a startup core file, so the reference totals become 23,150 and 22,250.

### 2026-11-26: FONTLAB-API-RULES.md budget 7,500 → 8,500

The user's choice, at 7,464 words, after the records of XT–XT4 1952–1981 added four research rows and a dead end. Not a startup core file, so the reference totals are unchanged.

### 2026-11-26: topics/server-and-endpoints.md budget 6,000 → 8,000

The user's choice, at 5,959 words, after the records of FC 1945–1951. The file is not a startup core file, so the reference totals are unchanged.

### 2026-11-26: root README.md budget 800 → 900

The user's choice, at 776 words, before the coherence fixes of that day (a typo, the macOS heading, "Show breakdown", and how to add the entry to a config file that already holds other servers, for Antigravity and Claude Desktop). The root README is not a startup core file, so the reference totals become 22,900 and 22,000.

### 2026-11-26: GEMINI.md budget 500

A new startup core file at its first budget, as CODEX.md had; the file's own decision stays in [DECISIONS.md](../DECISIONS.md) ("GEMINI.md, notes for Gemini in Antigravity only"). Reference totals then 22,800 and 22,000.

### 2026-11-26: DECISIONS.md budget 6,250 → 7,750

The user's choice, at 6,233 words, after the Antigravity research of that day. DECISIONS.md is a startup core file, so the reference totals become 22,300 and 21,500.

### 2026-11-26: CURRENT-STATUS.md budget 4,100 → 5,000

The user's choice, at 4,095 words. CURRENT-STATUS.md is a startup core file, so the reference totals become 20,800 and 20,000.

### 2026-11-26: MARKDOWN-MAP.md budget 1,000 → 1,250

The user's choice, at 969 words, after the trims of that day added the research archive files and the topic-file budgets to the map. MARKDOWN-MAP.md is a startup core file, so the reference totals become 19,900 and 19,100.

### 2026-11-26: FONTLAB-API-RULES.md budget 6,000 → 7,500, nothing moved

The user's choice, at 7,087 words. Nothing could move without weakening a rule: the rules themselves; the table of proven calls, from which alone a product route may take a call (its "research only" rows also record calls that are safe but useless); the inventory of legacy calls in use (goal 6); the dead ends ("do not retry"). Two passages that could have moved (the "Check file identity" rule, which AGENTS.md also holds, and the history in the `glyph.width` row) would have saved about 280 words; splitting the table into a file of its own was offered and not chosen. The headroom is for new rows: each proven call adds about 50 words. Not a startup core file, so the reference totals stay 19,650 and 18,850.

### 2026-11-26: topics/reading.md budget 6,000 → 6,500

The user's choice, after the trim of that day (7,533 → 6,388 words: live step records, probe runs and superseded readings moved word for word to [reading-research.md](reading-research.md)). Kept in the live file on purpose: the dead ends of the component API, the recipe-build sequence and the temporary-layer route that `add_component` uses, and the brush-reopen facts. Not a startup core file, so the reference totals stay 19,650 and 18,850.

### 2026-11-26: topics/fonts-and-sync.md budget 6,000 → 7,250

The user's choice, after the trim of that day (7,938 → 7,096 words: evidence runs, the v10 probe record and a finished probe moved word for word to [fonts-and-sync-research.md](fonts-and-sync-research.md)). Kept in the live file on purpose: the font-naming research (NM; the only record of the Build Names rule, of the calls that do not redraw the FONTS panel, and of the grouping and tab-title findings) and F1 (still open, referenced from other files). Not a startup core file, so the reference totals stay 19,650 and 18,850.

### 2026-11-26: a budget of 6,000 for FONTLAB-API-RULES.md and each topic file

The user's choice, after asking whether the unbudgeted files that had grown large should be left alone. The rule: a file that agents read whole has a budget; a log (LIVE-TESTS.md, CHANGELOG.md) and the archive do not. Proposed at 5,000; the user set 6,000, so that no function or coherence is lost. Over budget when set: topics/kerning.md 11,590 (trimmed the same day: its research moved word for word to [kerning-research.md](kerning-research.md)), topics/server-and-endpoints.md 8,431, topics/fonts-and-sync.md 7,938, topics/reading.md 7,533, FONTLAB-API-RULES.md 7,087, topics/geometry.md 6,554; each gets its own trim plan. These files are not startup core files, so the reference totals stay 19,650 and 18,850.

### 2026-11-25: CHECKLIST.md budget 1,750 → 2,250

The user's choice, at 1,723 words, after the record of ED8 1807–1832 (row 30), before the design of several shapes in the edit tools. CHECKLIST.md is a startup core file, so the reference totals become 19,650 and 18,850.

### 2026-11-25: WHAT-WORKS.md budget 3,500 → 4,750

The user's choice, at 3,476 words, before the live checks of `add_contours` (listener 0.207 / server 0.89), whose results are due there. WHAT-WORKS.md is not a startup core file, so the reference totals stay 19,150 and 18,350.

### 2026-11-24: DECISIONS.md budget 5,500 → 6,250

The user's choice, at 4,869 words, right after the file was regrouped by theme (11 entries merged or condensed, their full text in "Merged and condensed on 2026-11-24" above). Reference totals now 19,150 and 18,350.

### 2026-11-24: DECISIONS.md budget 5,250 → 5,500

The user's choice, at 5,296 words, after the entry "speak only about real issues, when they matter" (server 0.84); chosen over moving the 2026-11-12 create-font tool entry (185 words, still in force) to this archive. Reference totals now 18,400 and 17,600.

### 2026-11-21: DECISIONS.md budget 4,500 → 5,250

The user's choice, at 4,479 words, after the entry on AI apps' time limits (a dialog that closes itself, the change count in the listener) and before the designs of both. Reference totals now 18,150 and 17,350.

### 2026-11-20: WATCH-POINTS.md budget 2,500 → 3,250

The user's choice, at 2,466 words, after the two entries of the live tests GT 1546–1576 (a group's id following its name; the client's time limit during a FontLab dialog). WATCH-POINTS.md is not a startup core file, so the reference totals stay 17,400 and 16,600.

### 2026-11-20: CURRENT-STATUS.md budget 3,000 → 4,100

The user's choice, at 2,850 words, after the live tests of `rename_kerning_group` and `remove_kerning_group` (1546–1576), whose record would have brought the file to about 2,970; chosen over moving the finished "Kerning feature order" paragraph of "Resume here" to the archive. Reference totals now 17,400 and 16,600.

### 2026-11-20: root README.md budget 700 → 800

The user's choice, at 691 words, found by a health check of the documents. The root README is not a startup core file, so only the first reference total changes: now 16,300 and 15,500.

### 2026-11-20: AGENTS.md budget 1,100 → 1,250, CODEX.md budget 350 → 500

The user's choice, with both files at their budgets (1,100 and 350 words), found by a check of every budgeted file. Reference totals now 16,200 and 15,500.

### 2026-11-20: GLOSSARY.md created with a budget of 500

The user's choice, at 409 words, to keep it a list of pointers to the files where each code is defined.

### 2026-11-20: DECISIONS.md budget 4,000 → 4,500

The user's choice, at 4,030 words, over moving an older entry to this archive, after the entry for class kerning in `set_kerning` and `remove_kerning` (listener 0.194 / server 0.78). Reference totals now 15,900 and 15,200.

### 2026-11-20: WHAT-WORKS.md budget 3,000 → 3,500

The user's choice, at 2,895 words, before the build of listener 0.194 / server 0.78 (class sides in the kerning write tools), whose live results will add to the kerning entries. WHAT-WORKS.md is not a startup core file, so the reference totals stay 15,400 and 14,700.

### 2026-11-20: CODEX.md budget 350

A new startup core file at its first budget; the file's own decision stays in [DECISIONS.md](../DECISIONS.md) ("CODEX.md, notes for Codex only"). Reference totals then 15,400 and 14,700.

### 2026-11-20: AGENTS.md budget 950 → 1,100

The user's choice, at 1,054 words, over moving the "Commands" section to RUNBOOK.md. *Reason:* AGENTS.md gained general rules from a review of another agent's session and from Claude's private memory; it is the one file every agent loads, so its rules stay in it.

### 2026-11-13 to 2026-11-18: word budgets

Condensed on 2026-11-17 and 2026-11-18; each raise in full, with the file's word count at the time: [archive/DECISIONS-ARCHIVE.md](DECISIONS-ARCHIVE.md). Current budgets: [MARKDOWN-MAP.md](../MARKDOWN-MAP.md).
- **Every raise was the user's choice; nothing was trimmed or moved for any of them.** CURRENT-STATUS.md 2,500, 2,750, 3,000; DECISIONS.md 2,500, 2,800, 3,000, 3,500, 4,000 (the active part; 4,000 on 2026-11-18 at 3,326 words, after the tidy-up); PROJECT.md 1,000; MARKDOWN-MAP.md 1,000; WATCH-POINTS.md 2,500; WHAT-WORKS.md 2,250, 2,500, 3,000; CHECKLIST.md 1,500 (chosen over moving "How to test a scenario" to RUNBOOK.md), 1,750; root README.md 600 (2026-11-18 at 494 words, chosen over moving the macOS section, to make room for the ChatGPT Desktop install step), 700 (the same day at 595 words, so that every AI app gets an equal install section).
- 2026-12-23: `topics/masters-all-at-once.md`, a new file, 2,000 (the user's go for the proposal of `all_masters`): `topics/masters.md` had 156 words left of its 6,000.

## Replaced on 2026-12-07 by the write with no layer switch, each entry in full

- **Refined 2026-12-05 (after the MR10 repeat 2456–2479, [topics/masters.md](../topics/masters.md) §8): in the second build, `set_glyph_sidebearings` sets a master that is not current by route A: make that master's layer active, `setSB`, make the earlier layer active again; the build then re-reads the active layer and FontLab's current master and reports a failed switch-back as an error. Whether layer counts leave out service layers such as `#instance` (§9) is decided later, after a research run on a font with one master.** *Reason:* the user's choices: route A is the call the tool already uses, and FontLab computes the sidebearings itself, while route B depends on `inkBox()`, which lagged after node edits (2468, 2469a, 2473); the build looks layers up by name, so it does not need the counting answer.
- **Refined 2026-12-05 (the build approval of listener 0.233 / server 0.105): (1) one mechanism, switch for the call (D1): the named master replaces the current one where the layer is chosen, a write makes its layer active and switches back afterwards; (2) ten tools: the six glyph writes that run on two masters, `get_glyph_outline`, `get_glyph_width`, `get_kerning` and glyph : glyph `set_kerning`; (3) no master check when a master is named; (4) a font with one master accepts its own name; (5) a failed switch back is reported, not blocked.** *Reason:* the user's choices, one question at a time: one mechanism reuses every route's checks (D2, editing the layer directly, would rewrite them); the person's request already names the master; a block would keep state for a case never seen, and a master click or the next write aligns the glyph anyway.

## Tidied on 2026-12-07: each rewritten or reworded entry as it stood, in full

All stay in force; the current wording is in [DECISIONS.md](../DECISIONS.md). In these copies a heading is one level lower.

#### 2026-12-07: two work modes, supervised and autonomous

- **Supervised mode stays the default. "Autonomous mode on." lets the agent build, write documents and run live tests without approvals until "Supervised mode on." or the session's end; it stops only for serious design questions and the other cases in [WORK-MODES.md](../WORK-MODES.md), and reports every choice it made on its own judgment.** *Reason:* the user's request: the approval phrase is right in certain cases, but long stretches of work should pause only for serious design questions. The user kept three defaults: the mode ends with the session, gated probes still stop it, and its own decisions are marked not yet reviewed.
- **In autonomous mode the agent may also act in FontLab's GUI by desktop control (clicks, keystrokes, menus, FontLab's own dialogs, the listener's restart). It never answers a permission or approval prompt of any app, and stops before a GUI click that saves a font, or that discards unsaved work in a font that is neither empty nor a disposable test font.** *Reason:* the user's request (same day); answering permission prompts is a fixed rule of the agent's that no project setting changes, and the two clicks cannot be undone.

#### 2026-12-07: agents see and arrange FontLab through two scripts

- **On Windows an agent takes a screenshot with `scripts/capture-fontlab.ps1` whenever what FontLab shows could be useful, reads the image itself and answers from it before asking the user. It may minimize, restore and maximize FontLab and move its panels with `scripts/fontlab-window.ps1` without asking; clicks and keystrokes inside FontLab still need the user's request. The rule is in [AGENTS.md](../../AGENTS.md).** *Reason:* the user's request, so that agents get visual feedback from FontLab without the user's help, and can move a panel that hides something. Not chosen for this: desktop control, which needs an approval each session and takes over the screen; it stays for GUI actions the user asks for.

#### 2026-11-27 and 2026-11-28: fonts with several masters (research MM 2046–2062, MR–MR9 2070–2148; first build listener 0.224 / server 0.100, run live MM2 2149–2184)

Facts: [topics/masters.md](../topics/masters.md).
- **B as the base: a write goes to the current master, and the reply names it. A tool not yet seen on a font with two masters refuses on such a font until a run like MM has shown what it does.** *Reason:* MM saw five write tools change only the current master; FontLab stays the oracle for the rest.
- **Goal: writes to chosen masters, structural edits (contours, components) on every master at once; researched first.** *Reason:* a contour added to one master breaks interpolation (2059).
- **The agent tells the person once per conversation per font which master it works on, again when the current master changes between calls, and always when FontLab carries a write to another master; the facts stay in every reply (choice b).** *Reason:* speak when it matters (2026-11-21); FontLab carried a width to an empty master layer (2056, 2056c).
- **Sync check (choice ii): on a font with several masters the legacy node comparison is skipped, the font is marked after a verified edit, the reply says the legacy check does not apply, and the sync advice ("open the glyph, then any request") is corrected. A new `mm2_` run after the build repeats a node move and a `font.update()` as the control.** *Reason:* the legacy view showed another master (MR 2074, 2076a), and `font.update()` lost nothing (MR2 2078, 2079).
- **A new glyph gets a layer for every master, as FontLab's Font > New Glyph does (choice a); research first.** *Reason:* FontLab's New Glyph made both layers (2081); a missing layer refuses drawing (2062), risks the Add Component crash ([FONTLAB-API-RULES.md](../FONTLAB-API-RULES.md) §9) and can split the current master (2085–2087).
- **Masters by name (choice d): every tool addresses a master by name, by default FontLab's current master; glyph layers are looked up by that name, not `activeLayer`, and kerning uses that master's own table. Until d is built, a write refuses when the glyph's active layer differs from FontLab's current master (the interim guard). A research probe comes first (a listener build).** *Reason:* selecting a glyph without the current master's layer moved FontLab's current master while the other glyphs kept theirs, so glyph and kerning tools would have written different masters (2085–2088); one mechanism also serves the goal above.
- **Refined 2026-11-28 (the build approval): reads look a master's layer up by name and change nothing; a write first makes that layer the glyph's active layer (`flLayer.setActive()`), then acts as before. This replaces the interim guard. Writing to a master that is not current (a `master` parameter) is a second build, after research of such a write.** *Reason:* some calls act on the active layer only (`flGlyph.setSB`); `setActive()` aligned a glyph, and selecting it no longer split FontLab's master (MR6 2119–2122); layers added through the API need a sync at once (MR7–MR9).
- **Refined 2026-11-28, after MM2 (choices b and i): a write on a font with several masters is refused once, with nothing changed, while FontLab's current master has not been named to the agent for that font: when it changed since the last call (b), and when none has been named yet in this server process (i). The refusal names the master; the agent tells the person, then repeats the call.** Built in listener 0.225 / server 0.101; in effect since listener 0.227 (MM3 2185, run live 2186), for `set_glyph_width` on an empty glyph since 0.228 (2190). *Reason:* in MM2 the change of master was detected only by the write that met it (2182), so the person heard of it after the change; (b) over a plain note (a), and (i) over letting the first write through (ii), so that the person always hears before a change, at the cost of one extra call after a master switch.
- **Refined 2026-12-05 (after the MR10 repeat): whether layer counts leave out service layers such as `#instance` ([topics/masters.md](../topics/masters.md) §9) is decided later, after a research run on a font with one master.** *Reason:* the build looks layers up by name, so it does not need the counting answer. (Its route A for `set_glyph_sidebearings` was replaced on 2026-12-07; full text: [archive/DECISIONS-ARCHIVE.md](DECISIONS-ARCHIVE.md).)
- **Refined 2026-12-05 (the build approval of listener 0.233 / server 0.105): (1) one mechanism: the named master replaces the current one where the layer is chosen; (2) ten tools: the six glyph writes that run on two masters, `get_glyph_outline`, `get_glyph_width`, `get_kerning` and glyph : glyph `set_kerning`; (3) no master check when a master is named; (4) a font with one master accepts its own name; (5) a failure about the master is reported, not blocked.** *Reason:* the user's choices, one question at a time: one mechanism reuses every route's checks; the person's request already names the master; a block would keep state for a case never seen. (The switch of the active layer in (1) and its switch back in (5) were replaced on 2026-12-07; full text: [archive/DECISIONS-ARCHIVE.md](DECISIONS-ARCHIVE.md).)
- **Refined 2026-12-05 (the build approval of listener 0.234): on a font with several masters no legacy route stands in where the modern one gave no answer, whether a master is named or not; with a master named, it may stand in only on a font with exactly one master.** *Reason:* the health check of the 0.233 build: FontLab's legacy view can show another master (MR 2074), so the outline read's fallback and the legacy width route could read or write the wrong master under the right name; one general rule over a fix per route (the user's choice).
- **Refined 2026-12-07 (option A; listener 0.236 / server 0.108): an outline read of a layer that is not the glyph's active one takes FontLab's horizontal values from that layer's own ink box and advance width; when the box disagrees with the nodes the read stays `unverified` with the lag note.** *Reason:* the user's choice over skipping FontLab's horizontal check there (B): the glyph's sidebearings follow the active layer (MO1), and A keeps a check wherever FontLab's own box is current. That it applies to any layer that is not active, also with no master named, is the agent's choice, autonomous mode, confirmed by the user on 2026-12-07.
- **Refined 2026-12-07 (after V108): a write with `master` makes no layer switch. It writes to the named master's layer directly (by name: the width, nodes, contours, a drawing); `set_glyph_sidebearings` moves the outline by route B (one layer transform, then the width), taking the box from the nodes, not `inkBox()`. Research first: each write on a glyph that is selected and current, with a control glyph that is neither, FontLab's current master read after each. A write that still moves the master refuses on such a glyph instead. When built, this replaces route A (2026-12-05) and the switch in (1) of the build approval of 2026-12-05, whose texts then move to the archive.** *Reason:* the user's choice ("Yes, no switch") over refusing such a write: the switch itself moved FontLab's master (MP2 2559, MO1 2590c); a refusal would block the commonest request (the glyph the person is looking at) and needs a reading of the selected or current glyph that was never probed; a node move by name on the selected glyph left the master in place (MR10 2468); `inkBox()` lags after a node edit (2473).
- **Built 2026-12-07 (listener 0.239 / server 0.109, autonomous mode). The agent's choices, confirmed by the user on 2026-12-07:** (a) on a master that is not current `set_glyph_sidebearings` takes layers of plain shapes with identity transforms only; (b) its shift and width are whole units, and the reply says `sidebearings_rounded` when that differs from the request; (c) naming FontLab's current master still behaves as no name (the glyph is aligned to it); (d) a `master` parameter needs listener 0.239. *Reason:* (a) `applyTransform` on components, brush shapes or transformed shapes was never probed; (b) whole units, as the width and drawing tools write; (c) aligning to the current master cannot move it; (d) an older listener switches layers.
- **Refined 2026-12-07 (after DU 2697–2714): `delete_glyph` and `set_glyph_unicode` stay without the master check and without a refusal on a font with several masters.** *Reason:* the user approved the recommendation: neither writes to a particular master, which is what the check tells the person about, and one run each on two masters left the other glyphs read unchanged ([topics/masters.md](../topics/masters.md) §12).
- *Reason for all:* the user's answers, one question at a time.

#### 2026-11-26 and 2026-11-27: a tool that expands element transforms (research listener 0.218–0.220, XT–XT4 1952–1981; built listener 0.221 / server 0.98, run live XT5 1982–2024)

- **Glyphbridge is to offer FontLab's Expand Transformation as a tool. It must be feature rich, and agents must offer it at the moment it helps, explaining in plain words what it does and why it may be needed. Its design follows a discussion of the cases where it saves the day, held after the research.** *Reason:* the user's requirements; an expansion is permanent unless Undo reaches it ([topics/transforms-and-undo.md](../topics/transforms-and-undo.md)).
- **When the agent offers it:** (1) an edit tool meets a shape with a transform: the agent offers to expand first (choice A); editing through the transform is a later research item (B); (2) the person asks for it; (3) in passing, once per glyph per conversation, for a glyph the task touches: a scale of 80–120 % on either axis (100 % excluded), a rotation or slant up to 15°, or a pure offset (no scale, rotation or slant) whose horizontal and vertical parts are each at most 10 % of the em; components are not mentioned; (4) tidiness: optional, as a suggestion, never as a warning.
- **Components are refused in the first build; their expansion is researched later.**
- **The first build:** a preview; scope one shape, a glyph's transformed plain shapes, or a list of glyphs; the old transform in every reply; Undo through the recursive mark; a rounding report. **Scheduled enhancements:** restoring a returned transform; a font-wide finder.
- **Approval in chat only, no FontLab dialog; a list of more than 30 glyphs needs explicit approval. If the build's Undo check fails, this choice returns to the user.** **The Undo check passed** (XT5 1990, 1991): the chat-only approval stands.
- **Every offer states three facts:** what becomes permanent, the largest rounding shift, how to take it back; the background adapts as for `.notdef` (2026-11-21).
- *Reason:* the user's answers, one question at a time (2026-11-27).

#### 2026-11-21: dialogs and AI apps' time limits (research TO, TO2, SC, CD 1577–1598; built, listener 0.203 / server 0.83)

Merged on 2026-11-24; each entry in full: [archive/DECISIONS-ARCHIVE.md](DECISIONS-ARCHIVE.md) ("Merged and condensed on 2026-11-24").
- **No tool call may outlast a fixed time budget below the shortest limit of any AI app: a dialog the listener shows closes by itself within that budget and counts as no answer (option C).** *Reason:* the user's choice over handing the answer to a second call (options A, B): one call, one honest outcome, and a late Yes can no longer act unseen. The limits differ by app and version (Code tab 60 s, Desktop chat about 80 s, ChatGPT Desktop documented 60 s) and are out of Glyphbridge's control, so no app-specific tests are needed.
- **Every Glyphbridge dialog (the Yes/No of `delete_glyph` and `remove_kerning_group`) closes by itself after 45 s, counted as no answer.** *Reason:* the user's choice over 40 s; with the server's margin the whole call stays under the shortest AI-app limit (60 s), and the slowest answer seen took 34 s (GT 1568).
- **The default button counts down ("No (44)"), and the text says what happens without an answer.** *Reason:* the user's choice over a fixed sentence, so a dialog never vanishes by surprise. A label changed once a second while the dialog waits was seen live (CD 1596–1598). The closing itself uses the pure Qt connection (SC 1590–1592), so it never depends on the countdown.
- **No answer in time: the reply says so and that nothing changed (`not_answered_in_time`); the agent tells the person and asks before trying again, saying they will have 45 s.** *Reason:* the user's choice over one automatic retry.
- **The server waits 55 s (was 120 s); the 45 s is set in the server and sent with each request; the dialog tools refuse a listener without self-closing dialogs.** *Reason:* the user's choice; the listener answers right after its dialog closes, so past 55 s FontLab is busy or frozen, reported as an unknown outcome while the AI app still listens.
- **The change count behind the save reminder moves from the server into the listener, per font (option i); its design follows.** *Reason:* the user's choice: an AI app can replace the server process at any time, losing the count and the reminder (TO 1582), and one server can serve two apps (TO2 1587); the reminder concerns the font, whichever app changed it. Reading FontLab's own unsaved state (option ii) stays a later refinement; its reset on save cannot be proven in Demo mode.

#### 2026-11-14: editing existing glyphs

- **AI agents must be able to edit an existing glyph through Glyphbridge: move nodes, add a contour to an existing shape, redraw an outline in place; in the end, every kind of glyph manipulation.** Every edit is verified by a re-read, and the layer guard's refusal is lifted only by a tool built for that edit. *Reason:* the user's requirement; today an agent must delete a glyph and draw it again.

#### 2026-11-01: kerning groups

- **AI agents must be able to see which groups have which members** ([ROADMAP.md](../ROADMAP.md) P1.6; proposed first and built only after approval). *Supersedes* "group membership is deliberately not read". *Reason:* K9 and the KERNING panel method depended on membership, which only FontLab's Classes panel could show; the members of one group are a small read.

## Condensed on 2026-12-14, the merged text in full

Condensed in [DECISIONS.md](../DECISIONS.md) to make room for the decisions on likely and unlikely collisions (budget). Still in force.

### 2026-11-21: dialogs and AI apps' time limits (research TO, TO2, SC, CD 1577–1598; built, listener 0.203 / server 0.83)

Merged on 2026-11-24; each entry in full: this file ("Merged and condensed on 2026-11-24").
- **No tool call may outlast a fixed time budget below the shortest limit of any AI app: a dialog the listener shows closes by itself within that budget and counts as no answer (option C).** *Reason:* the user's choice over handing the answer to a second call (options A, B): one call, one honest outcome, and a late Yes can no longer act unseen. The limits differ by app and version (Code tab 60 s, Desktop chat about 80 s, ChatGPT Desktop documented 60 s) and are out of Glyphbridge's control, so no app-specific tests are needed.
- **Every Glyphbridge dialog (the Yes/No of `delete_glyph` and `remove_kerning_group`) closes by itself after 45 s, counted as no answer.** *Reason:* the user's choice over 40 s; with the server's margin the whole call stays under the shortest AI-app limit (60 s), and the slowest answer seen took 34 s (GT 1568).
- **The default button counts down ("No (44)"), and the text says what happens without an answer.** *Reason:* the user's choice over a fixed sentence, so a dialog never vanishes by surprise. A label changed once a second while the dialog waits was seen live (CD 1596–1598). The closing itself uses the pure Qt connection (SC 1590–1592), so it never depends on the countdown.
- **No answer in time: the reply says so and that nothing changed (`not_answered_in_time`); the agent tells the person and asks before trying again, saying they will have 45 s.** *Reason:* the user's choice over one automatic retry.
- **The server waits 55 s (was 120 s); the 45 s is set in the server and sent with each request; the dialog tools refuse a listener without self-closing dialogs.** *Reason:* the user's choice; the listener answers right after its dialog closes, so past 55 s FontLab is busy or frozen, reported as an unknown outcome while the AI app still listens.
- **The change count behind the save reminder moves from the server into the listener, per font (option i; the design: "both counts", 2026-11-24).** *Reason:* the user's choice: an AI app can replace the server process at any time, losing the count and the reminder (TO 1582), and one server can serve two apps (TO2 1587); the reminder concerns the font, whichever app changed it. Reading FontLab's own unsaved state (option ii) stays a later refinement; its reset on save cannot be proven in Demo mode.

## Superseded on 2026-12-23 (a font's names are the ones Font Info shows, everywhere)

Moved from [DECISIONS.md](../DECISIONS.md) unchanged except for the link paths.

From "2026-11-03: names read at the moment, not fixed strings":

- **PostScript names come from the font package** (design C, listener 0.118 / server 0.41): the values FontLab's Font Info shows; no name is reported as "not set", since whether FontLab derived it or a person typed it cannot be read. *Reason:* tests 291–300 found no such marker, and showed the legacy `font.info` disagreeing with Font Info (298).

From "2026-11-03: several open fonts" (matching by path alone; since listener 0.267 the font's id comes first):

- **`get_kerning` with several fonts open** (listener 0.112 / server 0.37, tests 265–268): it uses the current package only when its `path` is not empty and equals the current font's path, and otherwise refuses with the reason. *Supersedes* "kerning reads need exactly one open font" (2026-11-01, archived). *Reason:* the user approved it after T5 (262–264) showed that both views follow the font window in front and that `path` tells the fonts apart.

### 2026-12-17: `get_current_font` counts glyphs from the font package with one font open (listener 0.251)

- **`glyph_count` is `flPackage.glyphsCount` when exactly one font is open, otherwise the legacy count, and the reply names which.** *Reason:* agent's choice, autonomous mode, not yet reviewed: the live runs cover only one font open (3107–3115).

### 2026-12-24: the agent's choices on Font Info's metrics, as they stood before the user's review (listener 0.311 / server 0.163)

- **Agent's choices, autonomous mode, not yet reviewed:** `get_design_measurements` says when its Font Info values come from the older view; the weight class stays with the older view; the metrics of a master that is not current are not read, since that would switch FontLab's master.

### 2026-12-15: a kerning group's last member stays (replaced on 2026-12-24, listener 0.315 / server 0.166), as it stood

- **A `move` that would empty the old group is refused, as are a `move` out of a Kerning both group for a left or right group and removing a group's last member.** *Agent's choice, autonomous mode, not yet reviewed.* *Reason:* no empty member list was ever assigned through the API, and FontLab's GUI was not seen moving a glyph out of a both group; FontLab's own Move leaves an emptied group in place with its kerning (2959), the behaviour to copy once an empty list is proven. **Since then:** the empty list is proven by probe (listener 0.314, KE 3780–3793); lifting the refusal in the tools is the user's choice, not yet made.

## Moved on 2026-12-24 for the word budget, still in force

### 2026-11-20: `get_glyph_width` reads `advanceWidth`, cross-checked with the legacy width (design B; listener 0.198 / server 0.81)

- **The width is FontLab's modern `advanceWidth`; the legacy `glyph.width` is still read, and shown only when the two differ by 0.01 or more, with a note and an instruction to tell the person both and not choose one.** *Reason:* the user's choice (B over A, modern only): which value FontLab saves is open (AW 1449, [WATCH-POINTS.md](../WATCH-POINTS.md)), so hiding a disagreement would break the design rule ([PROJECT.md](../PROJECT.md)); the extra read is F1-safe (486–496) and AW4 (1470–1489) found both reads equal on the glyph kinds tried. The cross-check may be dropped once a save test settles the stored value, as a decision of its own.
- **When the modern side cannot be reached (no wrapper, no active modern layer, no number), the legacy width is the answer, and the reply says so.** *Reason:* goal 6 replaces a legacy call only where the modern one works; a glyph with no layer was not reached in AW4; the path ran live on `.notdef` in AW5 (1494).

## Moved and condensed on 2026-12-24, each entry in full

Moved here word for word (budget; the user's "Archive all nine"); only the link paths are adjusted. The first five are shortened in [DECISIONS.md](../DECISIONS.md) and stay in force there. The last two are carried out and no longer listed there: PROJECT.md names kerning on several masters as in scope, and `get_kerning_groups` exists. The two width decisions of 2026-11-20, until now also pointers in DECISIONS.md, are only here since then, still in force: "Moved on 2026-12-12" and "Moved on 2026-12-24 for the word budget", above.

### 2026-12-16: a kerning read asks above 750 pairs (server 0.125)

- **`get_kerning` asks the person above 750 pairs in one call (250 until server 0.124). Writing and removing kerning, reading kerning groups and changing their members still ask above 250.** *Reason:* the user's choice ("Yes, 750"), from an estimate of reply size (750 pairs about 20,000 tokens, from sample entries, not a real reply); the other limits stay, the write ones because there the question protects the font. That Claude Code cuts a tool reply over 25,000 tokens is the agent's general knowledge, not checked. *Checked 2026-12-16 (3101c–d):* 750 pairs read without approval and 751 were refused; the 750-pair reply (81,086 characters) arrived complete, but Claude Code saved it to a file. Its limit is therefore under 79 KB; what it counts was not established.

### 2026-12-15: where the pictures are in ChatGPT Desktop (server 0.121; CG 2926–2935)

- **Both picture tools share one sentence: show the picture in the answer; if the app keeps it only in the tool result, say so and tell the person to open it; never claim it is in the answer when it is not (server 0.121).** *Reason:* the user's "Yes. Build v0.121 as described." after ChatGPT kept the picture in a folded card and once said it was shown (2933, 2934).
- **B, built in server 0.122 (2936); A dropped (the user's choice of 2026-12-15: no README note, the README's ChatGPT text unchanged).** The choice after 2935, both A and B: A, a note in the root README for ChatGPT users that the pictures sit in the folded tool card; B, the picture sentence moved to a short `picture_note` field at the top of the two tools' replies (server 0.122, built after the exact phrase). *Reason:* the user's choice after 2935, where ChatGPT ignored 0.121's sentence; A helps now, B is a cheap experiment.

### 2026-12-12: the direction for kerning work; suggestions only with the person's permission

- **AI agents are to take on the tedious kerning work between every possible glyph pair, inspect existing kerning and comment on it, and catch kerning a tired human inspector missed; their suggestions are to be consistent with the decisions human designers made; the aim is the most beautiful font possible.** *Reason:* the user's words. This reaches beyond goal 3 of [PROJECT.md](../PROJECT.md) (only the pairs the task needs) and its non-goal on large reads; changing them is the user's choice, proposed after the design. First research: R1 ([topics/spacing.md](../topics/spacing.md) §6).
- **A tool may make suggestions, a judgment labelled as computed rather than FontLab's own; an agent applies one only after the person's permission.** *Reason:* the user's choice, which settles the conflict with the design rule that a reply says only what FontLab confirms.

### 2026-12-12: measuring pairs and suggesting kerning, `measure_pair_spacing` (server 0.114–0.116)

- **A read-only tool computes a pair's horizontal gaps from FontLab's outlines, sidebearings and kerning, and suggests a kerning value.** *Reason:* the user's choices, one question at a time: a suggestion (C, "as powerful as possible"); every 1 unit plus every node and curve-extreme height, the smallest gap to 0.01, rows every 2 % of the em (A); white space limited to a depth, where both glyphs have ink (A); the depth a share of the em, its default from a benchmark (A); the target from named reference pairs, the pair's own glyphs as a stated fallback (A).
- **Allowed on several masters from the start, an exception to decision B** (the user's choice A): it reads only through two routes run live on two masters. It lifts nothing for `get_glyph_sidebearings` or `get_kerning_groups`, whose own routes have not run there.
- **The default depth is 12.5 % of the em** (server 0.116). *Reason:* the user's choice, after Arial with its unkerned pairs (2851) and R1, where 12.5 % beat 15 % in every font; it replaced 0.115's 15 %, the agent's choice in autonomous mode, chosen on Arial's kerned pairs only (2849). Details: [topics/spacing.md](../topics/spacing.md). *Since server 0.126 (2026-12-16) the depth no longer drives the suggestion; it sets `mean_limited_gap`.*

### 2026-12-08: the installer (installer v1.0; ROADMAP P8)

- **One standard-library Python script, `install.py`, for Windows and macOS; it keeps one row per config file, and each Yes/No question names every app that reads that file.** *Reason:* the user's choice of one general mechanism over a script per system and a rule per app; adding an app is one row.
- **Grok Build gets two rows: its terminal (`~/.grok/config.toml`) and its desktop app, which shares `~/.cursor/mcp.json` with Cursor.** *Reason:* the user's choice ("Yes, both rows"); designers will mostly use the desktop app, and writing Cursor's file under a question that named only Grok would change an app the person did not choose. *Checked 2026-12-16 (GB 2995–2998):* the desktop app is `Cursor.exe` under the name Grok Build and read `~/.cursor/mcp.json`, not `~/.grok/config.toml`; the two-row design stands.
- **A user's download holds only what runs: `export-ignore` leaves the developer documents, tests and agent files out of GitHub's archives; a clone keeps everything.** *Reason:* the user's choice; the agent files would steer a user's agent into developer procedures. Not chosen: copying the runtime files to a separate install folder.
- **The root README's budget was raised to fit the installer** ([archive/DECISIONS-ARCHIVE.md](DECISIONS-ARCHIVE.md), budget changes, 2026-12-08). *Reason:* the user's choice over moving the steps by hand to a linked file.
- Not built, each a later proposal: a Claude Desktop extension (`.mcpb`) as a release file, `uvx` from a published package ([ROADMAP.md](../ROADMAP.md) P8.6).

### 2026-12-05: kerning on fonts with several masters is in scope

- **Multi-master kerning is no longer a non-goal of the kerning tools ([PROJECT.md](../PROJECT.md)); what is built and what still refuses: [topics/kerning.md](../topics/kerning.md) §8.** *Reason:* the user's choice, resolving the contradiction found in the 0.233 health check: since listener 0.233 / server 0.105, `get_kerning` and `set_kerning` take a `master` parameter.

### 2026-11-01: kerning groups

- **AI agents must be able to see which groups have which members** (built as `get_kerning_groups`, 2026-11-19). *Supersedes* "group membership is deliberately not read". *Reason:* K9 and the KERNING panel method depended on membership, which only FontLab's Classes panel could show; the members of one group are a small read.
