# Decisions

Active decisions only, grouped by theme, newest first within each theme. Each entry gives the date, the decision and the reason. Other files cite an entry by its date, so every entry keeps its date in its heading, and a merged entry keeps all of its dates. Superseded or no longer relevant entries, and the full text of merged or condensed ones, move to [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md). Where the chat-era record gives no exact day, the entry says so.

**Budget changes are not recorded here** (the user's choice of 2026-11-20, unlike HOW-TO-GET-ORGANIZED.md): each one, with its date and reason, goes to "Budget history" in [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md); current values are in [MARKDOWN-MAP.md](MARKDOWN-MAP.md). *Reason:* a budget's history is not an active decision, and its rules are in [AGENTS.md](../AGENTS.md).

**Themes:** [Principles and working rules](#principles-and-working-rules) · [Talking to the person](#talking-to-the-person) · [Fonts](#fonts) · [Glyphs](#glyphs) · [Kerning](#kerning) · [Visual identity](#visual-identity) · [Repository and documents](#repository-and-documents)

## Principles and working rules

### 2026-12-16: each computer's facts stay in its own file

- **A computer's own facts (FontLab version, Demo mode, test files) live in `local/LOCAL-MACHINE.md`, in a folder git ignores, and agents follow that file (an agent that finds none creates it empty, and asks when a task first needs a fact). CURRENT-STATUS.md (Environment) is the record of the founding PC.** *Reason:* a fork's agent must not take the founding developer's PC for its own.

### 2026-12-08: the installer (installer v1.0; ROADMAP P8)

- **One standard-library Python script, `install.py`, for Windows and macOS; it keeps one row per config file, and each Yes/No question names every app that reads that file.** *Reason:* the user's choice of one general mechanism over a script per system and a rule per app; adding an app is one row.
- **Grok Build gets two rows: its terminal (`~/.grok/config.toml`) and its desktop app, which shares `~/.cursor/mcp.json` with Cursor.** *Reason:* the user's choice ("Yes, both rows"); designers will mostly use the desktop app, and writing Cursor's file under a question that named only Grok would change an app the person did not choose.
- **A user's download holds only what runs: `export-ignore` leaves the developer documents, tests and agent files out of GitHub's archives; a clone keeps everything.** *Reason:* the user's choice; the agent files would steer a user's agent into developer procedures. Not chosen: copying the runtime files to a separate install folder.
- Not built, each a later proposal: a Claude Desktop extension (`.mcpb`) as a release file, `uvx` from a published package ([ROADMAP.md](ROADMAP.md) P8.6).

### 2026-12-07: the listener can start automatically every time FontLab starts (listener 0.244 / server 0.113)

- **Opt-in, off until turned on: a marked block in FontLab's own `startupScript.py` starts the deployed listener 3 s after FontLab starts, once per FontLab session.** *Reason:* the user's request (ROADMAP P7); research 2805–2814 found this file to be FontLab's own startup mechanism.
- **One mechanism, three ways in: the Scripts-menu file "Glyphbridge - start listener automatically every time FontLab starts (toggle on-off)", the tool `set_listener_starts_with_fontlab`, which asks Yes/No in FontLab before it changes the file, and editing by hand.** *Reason:* the user's words: people want to install it differently, most with the fewest clicks; a tool is the only way every agent can reach.
- **Only a listener started that way writes its OUTPUT lines straight into the panel's text box; one started by hand prints, as before. The mode is stated in words in the start line and in `/health`, and passed on through `/restart`.** *Reason:* the user's choice; nothing printed shows before the first Run (2808, 2809), and the hand-started route stays proven. Not chosen: switching routes at the first Run (state to get wrong), one route for every listener.
- **The names say what it does ("automatically every time FontLab starts", "no manual start needed").** *Reason:* the user's choice over "auto-start".

### 2026-12-07: two work modes, supervised and autonomous

- **Supervised mode stays the default. "Autonomous mode on." lets the agent work without approvals, in FontLab's GUI too, until "Supervised mode on." or the session's end. What it does without asking, what stops it and how its own choices are marked: [WORK-MODES.md](WORK-MODES.md).** *Reason:* the user's requests: the approval phrase is right in certain cases, but long stretches of work should pause only for serious design questions. The user kept three defaults: the mode ends with the session, gated probes still stop it, and its own decisions are marked not yet reviewed. It never answers a permission prompt (a fixed rule of the agent's that no project setting changes) and stops before a click that saves a font or discards real unsaved work, which cannot be undone.

### 2026-12-07: agents see and arrange FontLab through two scripts

- **On Windows an agent looks at FontLab and arranges its window and panels with two scripts, without asking; clicks and keystrokes inside FontLab still need the user's request (the rule: [AGENTS.md](../AGENTS.md)).** *Reason:* the user's request, so that agents get visual feedback from FontLab without the user's help. Not chosen for this: desktop control, which needs an approval each session and takes over the screen.

### 2026-12-06: one tool call at a time (server 0.106)

- **The server runs one tool call at a time; a call that cannot start within 5 s is refused before anything is sent, saying nothing was read or changed.** *Reason:* the user's approval of the build, after the review of MP1 2527 showed that parallel calls shared the state of the call in progress; 5 s plus a dialog tool's own call stays under the AI apps' 60 s, and the listener serves one request at a time anyway.

### 2026-11-30: restarting the listener on macOS (Mac fork listener 0.224, in 0.226; run live 3050–3052)

- **On macOS only, the listener allows its port to be reused (`SO_REUSEADDR`) before binding. A failed bind makes one connection to the port, sending nothing, and says which case it is; if that check itself fails, it says so.** *Reason:* the user's approval, after 3016 and 3038 showed advice to reopen FontLab, which would lose unsaved work. Not on Windows, where the same option could let two listeners share the port (general behaviour, not tested here). Not chosen: changing the messages only and keeping the wait.

### 2026-11-26: every request for a user action says when

A restart or GUI request says whether to act now or after which step or check, and what not to touch until the next step ([AGENTS.md](../AGENTS.md), the restart rule). *Reason:* the AG3 request named what to restart and what to leave running, but not when, while its first reading depended on Antigravity making no call before the cache was read; the user chose one rule for every user action over one for restarts only.

### 2026-11-25: questions in FontLab during live tests

- **Each test glyph is named after the button the person clicks:** `_yes` or `_yesall` for Yes, `_no` for No, `_nodlg` where no question may appear (if one does: No, and say so), `_noanswer` where the person clicks nothing and lets the question close by itself (added 2026-11-25, the user's choice, for RX4); any other name: No. The person reports the glyph names seen and the buttons clicked, never test numbers. The agent states the plan, stops, and starts the questions only after the person's "go"; one "go" covers the run. First used in RX2 1738–1752 ([LIVE-TESTS.md](LIVE-TESTS.md)).
- *Reason:* the user's words: it is extremely difficult for people to match test numbers with the dialogs that appear (RX 1728–1737, where a Yes could not be tied to a step).

### 2026-11-20: FontLab's Python documentation may be read, never as proof

- **An agent may read FontLab's Python documentation as a source of names and descriptions (step 1 of the proving steps), never as proof** ([FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §10). Facts recorded before this date all come from probes. *Reason:* the earlier ban was a limit of the chat-era sandbox; the site loads in the built-in browser (checked 2026-11-20) and documents `flGlyph.advanceWidth`; but its examples use container access that crashed FontLab, and its FontLab version is not stated, so FontLab stays the oracle.

### 2026-11-18: every AI app is treated equally

The docs name AI apps side by side, never one "instead of" another. Shared steps are written for "your AI app", and each app gets a section of the same rank ([/README.md](../README.md)). Apps may be listed in an order, but none is presented as the default. Reason: the user's choice, after ChatGPT Desktop joined Claude Desktop as a tested client.

### 2026-11-14: editing existing glyphs

- **AI agents must be able to edit an existing glyph through Glyphbridge: move nodes, add a contour to an existing shape, redraw an outline in place; in the end, every kind of glyph manipulation.** Every edit is verified by a re-read, and the layer guard's refusal is lifted only by a tool built for that edit. *Reason:* the user's requirement; until then an agent had to delete a glyph and draw it again.

### 2026-11-11: research on a PC where FontLab cannot save

- **While FontLab runs in Demo mode, the agent tells the user before any live research starts whether it strictly needs a File > Save stage. When it does not, the agent says so, and that the research should then be completable on this PC. Research that needs a save waits for the user's choice** (for example, a PC with a fully functional FontLab). *Reason:* the user's rule. FontLab's Demo mode cannot save, and by FontLab's documents not export or print either (corrected 2026-12-27; its licence forbids getting around this, so an export stage waits as a save stage does), and the project may later continue on a PC where FontLab is fully functional. This narrows "save tests are a preference, not a rule" (2026-11-04) on such a PC, it does not replace it.

### 2026-11-09 to 2026-11-10: tool writes, FontLab's save question and the KERNING panel (S1; listener 0.132–0.136 / server 0.51–0.57)

Condensed on 2026-11-11 from six entries and again on 2026-11-13; full text: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md). How the calls work: [topics/server-and-endpoints.md](topics/server-and-endpoints.md) §2.
- **FontLab offers its save question for every tool change, and a tool-written kerning pair shows in the KERNING panel at once** ([PROJECT.md](PROJECT.md), goals 7 and 8). After a verified write the listener makes one FontLab notification; nothing is ever saved. *Reason:* closing lost tool work silently (S1).
- **Replies say what was done, never what FontLab shows.** *Reason:* no reading follows FontLab's icon or panel (659, 668).
- **Switches** `_MARK_CHANGED`, `_REFRESH_KERNING_PANEL`, `_ICON_MAY_LAG_KERNING` (false since server 0.57). Where the icon may lag after another kind of write, the agent tells the person once per package; the kerning check is repeated on each new FontLab version ([RUNBOOK.md](RUNBOOK.md) §13, 3g).

### 2026-11-04: save tests are a preference, not a rule

- **File > Save tests are avoided by preference, not forbidden.** One runs when it answers a question better than other means, and only after the user agrees to that test. The person saves through FontLab's GUI, to a disposable file outside the repository; no tool saves (save policy below). First case: KW 557–560, save and reopen after an API kerning write ([topics/kerning.md](topics/kerning.md) §13). *Supersedes* "File > Save tests are deferred" (2026-10-24) and that day's one-case exception (both archived). *Reason:* the user's choice, after that test showed the KERNING panel was only stale.

### 2026-11-04: the modern API first

- **Prefer FontLab's modern API. A legacy call is used only where the modern one is missing or proven worse, and the reason and test number are recorded** in [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §10. Legacy calls in use before this decision stay until each is reviewed; until then their record says "not yet reviewed". **Goal:** every legacy call that might safely be replaced is replaced ([PROJECT.md](PROJECT.md), goal 6). *Reason:* the user's choice, after reviewing where both APIs can do a task: the legacy view can be stale or disagree with what FontLab shows (sidebearings, `font.info`, kerning), and touching it caused F1.

### 2026-11-04: macOS compatibility

- **Glyphbridge is kept macOS-compatible, although for now it can be tested only on Windows.** Where the code depends on the operating system (file locations, shortcuts, process calls), it handles macOS with the standard library as well. Such a macOS path is stub-tested where possible and recorded in [CHANGELOG.md](CHANGELOG.md) as never run on a Mac; nothing is called working on macOS before a live run there. Earlier cases: the launcher name (server 0.35 / 0.36) and the save shortcut (server 0.40). *Reason:* the user's choice: running tests on macOS may become possible only in the future. Live runs on a Mac began on 2026-11-30 (MC, [LIVE-TESTS.md](LIVE-TESTS.md)); the rule stands.

### 2026-11-03: names read at the moment, not fixed strings

- **Text shown to the person or the agent names things from facts read at that moment** (the client's own name, the font's name and file, the system's save shortcut), never from fixed strings. A name the sender gives is shown as given, ambiguous ones such as `local-agent-mode` included; a missing one stays missing. *Reason:* the user's rule after test 290, where the delete dialog said "Claude" whoever sent the request. Built in listener 0.114 / server 0.40.

### 2026-11-03: several open fonts

- **`get_kerning` with several fonts open uses the current package only when it is shown to be the font in front's: by its id (since listener 0.267), else by the same non-empty path; otherwise it refuses with the reason.** *Reason:* the user's approval after T5 (262–264); the id: 2026-12-23. The entry in full: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Superseded on 2026-12-23").
- **Goal: every operation works with 2, 3 or more fonts open, without confusion.** Closing the other fonts is the last resort, only where it is the only way to a goal. Then the tool tells the person to close them, and why: a limitation of how FontLab is built, shown by research, which Glyphbridge cannot work around. Until research has shown that, the message says the case is not supported yet. *Reason:* the user's choice, within the design rule of honest messages ([PROJECT.md](PROJECT.md)).

### October 2026: v8 session (exact day not recorded)

- **Tests with glyphs above about 150 nodes go to the very end** (the LAST block). *Reason:* they are costly in tokens and time.

### October 2026: server v0.18 (exact day not recorded)

- **Save policy.** No Glyphbridge tool ever saves the font, and none may be built that does; saving is the person's duty. After a package of changes the agent shows **one** bold reminder in chat, through `finish_changes`: never one per step, and never as a FontLab dialog. *Reason:* the user wants full control over what is kept.

### Standing design choices (from the start; exact dates not recorded)

- **The project builds its own bridge** instead of a third-party FontLab MCP server. *Reason:* that server reported false successes. This leads to the design rule in [PROJECT.md](PROJECT.md).
- **Width and Unicode writes are not confirmation-gated; delete is** (a Yes/No dialog in FontLab), as are removing a kerning group and removing contours (2026-11-20, 2026-11-25). *Reason:* the first two are reversible.

## Talking to the person

### 2026-12-24: no research question in a tool's reply (server 0.162)

- **`render_glyph_line` no longer has the agent ask whether the picture appeared; no other question replaces it, and `picture_note` stays as it is.** *Reason:* the user found the question awkward in Antigravity's answer; it served our own testing, and the answer never reaches the project. Not chosen: rewording the question; rewording or removing `picture_note`, which keeps an agent from claiming a picture the person cannot see (2933).

### 2026-12-15: where the pictures are in ChatGPT Desktop (server 0.121; CG 2926–2935)

- **A reply that carries a picture begins with a short `picture_note`: show the picture in the answer; if the app keeps it only in the tool result, say so; never claim it is in the answer when it is not (server 0.122). The root README gets no note for ChatGPT users.** *Reason:* the user's choices, after ChatGPT kept the picture in a folded card and ignored the same sentence elsewhere in the reply (2933–2936). Full text: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md).

### 2026-11-30 and 2026-12-03: on macOS, warn that FontLab's question can stay behind the AI app (Mac fork server 0.100, in 0.102)

- **On macOS, the tools that ask a Yes/No question in FontLab tell the agent to warn the person beforehand, and the unanswered reply repeats it (option A).** *Reason:* the user's choice ("option A will be enough") after 3029 and 3057. Not chosen: bringing the question or FontLab to the front (unresearched, may not be possible, would interrupt typing) and a README note alone. The root README's macOS steps held such a note too; it was removed on 2026-12-03 (the user's choice: the README is for installation, and the agent warns).

### 2026-11-26: fonts of the same name in the change reports (server 0.96–0.97)

- **When two or more fonts with changes share a name, every report row or entry of theirs carries `same_name`, the times of its first and last change, and `in_front`; `fonts_changed` lists one object per font (Option 2).** *Reason:* the user's choices after AG2 (1931) and 1935–1944 (1942, 1944): two unsaved fonts are both called "Unnamed Regular", and a list of names merged them. Whether a font not in front is still open is not checked. Run live 1935–1944 and FC 1945–1951.

### 2026-11-21 and 2026-11-24: speak only about real issues; the `.notdef` notice (built, listener 0.203 / server 0.83–0.84)

Merged on 2026-11-24, condensed on 2026-12-23; full text: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Condensed on 2026-12-23").
- **Glyphbridge raises only what stands in the way of the person's progress, at the moment it matters; chores are never pushed.** *Reason:* the user's goal of 2026-11-24.
- **No read tool shows a `.notdef` dialog.** *Reason:* it blocked FontLab, repeated the chat and made agents avoid `get_current_font`. The one dialog kept: `delete_glyph(".notdef")`, with its own text, default No.
- **A missing `.notdef` is always raised, clearly; an empty one only in a mature font, as a likely oversight, never as an error; in a font in progress, or of unknown maturity, nothing is said.** Each reaches the person once per font (told apart by the package's `fgId`), in chat and as one OUTPUT line. **Mature:** all 26 uppercase and 26 lowercase English letters (by Unicode), at least one of them drawn. *Reason:* the user's choices, over kerning or a glyph count as the sign.
- **`check_notdef` answers about an empty `.notdef` only when the person asked.** *Reason:* a question deserves an answer; an unasked check is still a chore.
- **The agent adapts the explanation:** one sentence and an offer to say more; none for a person who shows font-production experience. No skill profile is stored.
- **`GLYPHBRIDGE_NOTDEF_WARN=0` switches the automatic checks off, for scripts and automation only** ([topics/server-and-endpoints.md](topics/server-and-endpoints.md)).
- Open: whether a missing `.notdef` is a real issue depends on what FontLab's export does without one (not seen live).

### 2026-11-24: both counts, through a change log

Condensed on 2026-12-23; full text: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Condensed on 2026-12-23"). How it works: [topics/server-and-endpoints.md](topics/server-and-endpoints.md) §2.
- **The change count is kept on both sides, matched by an ID per write; the listener's record decides.** *Reason:* the listener knows what FontLab executed, per font and client; only the server knows which replies never came back.
- **Five general rules:** (1) the listener decides whether a change happened, and an unanswered ID is asked about; (2) when in doubt, remind, and match changes by ID, never add them together; (3) unknown is said, never zero; (4) bookmarks, no reset; (5) another client's changes are named, not hidden.
- **The log keeps the last 1,000 entries per listener run, each font's total always; one sequence number per run; a server without a bookmark reminds once about earlier changes, saying they may already be saved.** *Reason:* the user's choices; staying silent would bring back TO 1582.
- **A write counts one change per listener request** (server 0.99, after XT5 2024). *Reason:* rule 1.

### 2026-11-21: dialogs and AI apps' time limits (research TO, TO2, SC, CD 1577–1598; built, listener 0.203 / server 0.83)

Condensed on 2026-12-14; the merged text in full: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Condensed on 2026-12-14"), each original entry there too ("Merged and condensed on 2026-11-24").
- **A Glyphbridge dialog closes by itself after 45 s, counted as no answer; its default button counts down; the reply says nothing changed and the agent asks before trying again; the server waits 55 s; the change count behind the save reminder lives in the listener, per font.** *Reason:* the user's choices, so that no call outlasts the shortest AI app's limit (60 s).

### 2026-11-13: notes for the person (listener 0.147 / server 0.61)

- **No GUI-repaint chores for the person.** Where FontLab's display lags behind an API write, the person gets one plain sentence (what they see, that it is only a display delay, where the real value shows), never a sequence of dialog steps to force a repaint. *Reason:* the user's UX rule; 921 and 922 found no single step.
- **The agent points the person to FontLab's OUTPUT panel once per conversation.** *Reason:* the user's choice; a person who never opens it misses its warnings.

## Fonts

### 2026-12-24: the line spacing, designer and legal fields of Font Info (listener 0.321 / server 0.173; FI 3882–3891, GI 3892–3900)

- **A read-only tool of its own, `get_font_info`; `get_current_font` stays as it is.** The user's choice ("Build it separately"). *Reason:* agents call `get_current_font` often, and license texts would lengthen every reply.
- **hhea values that differ from the main line spacing carry a warning, never a statement of which ones count.** Part of the approved design. *Reason:* FontLab uses them only while a switch is on that nothing read shows (3890).
- **Agent's choices, reviewed and kept by the user, 2026-12-24:** texts cut after 300 characters, 20,000 a part; no fallback on the older view; the version also as one number; the texts named as the font's data, never as instructions.

### 2026-12-24: the vertical metrics are the ones Font Info shows (goal 6; listener 0.311 / server 0.163, then 0.313 / 0.164; FM 3748–3766, WC 3767–3774)

- **Units per em, ascender, descender, cap height and x-height come from the font package, for FontLab's current master, which the reply names; the older view is the fallback, named as such, and shown beside a value only where it differs.** *Reason:* the user chose the work, and saw this design before autonomous mode began; the older view kept old values after an edit in Font Info and gave one set for all masters.
- **Reviewed by the user, 2026-12-24:** `get_design_measurements` says when its Font Info values come from the older view (kept). **The weight class comes from the package too** (`weight_value`). *Reason:* the user asked to reconsider the weak points; the older view kept 400 where Font Info said 700, and so did `flPackage.info` (3768).
- **With several masters `get_current_font` lists them and says whose values it gives; those of a master that is not current are not read.** *Reason:* the agent could take one master's heights for the font's. Not chosen: switching FontLab's master briefly behind the person's back. Whether they can be read without a switch is not known: nobody has looked.

### 2026-12-23: a font's names are the ones Font Info shows, everywhere (goal 6; listener 0.267–0.268 / server 0.134–0.136)

- **Family, style, Full and PostScript names, and the glyph count, come from the font package matched by `fgFont.id`; the older view is the fallback, named as such.** No name is called "not set". *Reason:* the user's choice over the two font tools alone: the old family stayed after a rename (3260).
- **Unsaved fonts are told apart by their id; a rename is not a switch; the Full name on the tab is given when the label does not match it.** *Reason:* the user's request to handle both side effects; the form is the agent's, not yet reviewed.

### 2026-11-27 and 2026-11-28: fonts with several masters (research MM 2046–2062, MR–MR9 2070–2148; first build listener 0.224 / server 0.100, run live MM2 2149–2184)

Facts: [topics/masters.md](topics/masters.md). Condensed on 2026-12-07 and 2026-12-23; full text: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Condensed on 2026-12-23").

**Which master**
- **A write goes to FontLab's current master, or to the one the call names; the reply names it. Masters are addressed by name, never through `activeLayer`; kerning uses that master's own table. A tool not yet seen on two masters refuses there until a run has shown what it does.** *Reason:* FontLab stays the oracle; selecting a glyph without the current master's layer moved FontLab's master while other glyphs kept theirs (2085–2088).
- **Reads change nothing; a write to the current master first makes its layer the active one.** *Reason:* some calls act on the active layer only (MR7–MR9).
- **Goal: writes to chosen masters, and structural edits on every master at once; researched first.** *Reason:* a contour added to one master breaks interpolation (2059).

**Telling the person**
- **The agent names the master once per conversation per font, again when it changes, and always when FontLab carries a write to another master (2056). A write is refused once, with nothing changed, while FontLab's current master has not been named to the agent (refined 2026-11-28); `delete_glyph` and `set_glyph_unicode` are exempt (refined 2026-12-07).** *Reason:* the person heard of a change of master only after the write that met it (2182); the two exempt tools write to no particular master.

**The `master` parameter** (refined 2026-12-05 and 2026-12-07)
- **One mechanism: the named master replaces the current one where the layer is chosen, without the master check; naming the current master behaves as no name; a font with one master accepts its own name; a failure about the master is reported, not blocked.** *Reason:* every route's checks are reused, and the request already names the master.
- **A write with `master` switches no layer; one that would still move FontLab's master refuses.** *Reason:* the switch itself moved FontLab's master (2559, 2590c).
- **On a master that is not current, `set_glyph_sidebearings` takes plain shapes with identity transforms only, in whole units.** *Reason:* `applyTransform` on other shapes was never probed.

**Reading, sync and new glyphs**
- **No legacy route stands in where the modern one gave no answer on a font with several masters** (refined 2026-12-05). *Reason:* the legacy view can show another master (2074). For the same reason the legacy sync comparison is skipped there, and the reply says so.
- **An outline read of a layer that is not active takes its horizontal values from that layer; when they disagree with the nodes it stays `unverified`** (refined 2026-12-07).
- **A new glyph gets a layer for every master, as FontLab's Font > New Glyph does.** *Reason:* a missing layer refuses drawing, risks the Add Component crash ([FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §9) and can split the current master.
- **Ten outline tools opened on 2026-12-23 after their run (MX 3274–3305), on the current master; only `draw_path` takes `master`; the descriptions say that masters which no longer match may stop interpolating.** *Reason:* agent's choice, autonomous mode, not yet reviewed: decision B lifts a tool once run; a `master` parameter on the other nine is a choice of its own. **Since then:** the other nine take `master` too (next entry).
- **The other nine take `master` too (the user's go, 2026-12-23, listener 0.279 / server 0.141), after their run (NM 3376–3388).** *Reason:* without it a person has to switch masters in FontLab before each edit. The question of `remove_contours` names the master (agent's choice, autonomous mode, not yet reviewed): the contour may not be on the master the person sees.
- **The kerning removals, class sides, group tools and intended marks opened the same day (MK 3317–3332), on the current master, behind the master check; a group edit never touches another master, and the agent says so.** *Reason:* agent's choice, autonomous mode, not yet reviewed: each master has its own groups, so doing it on every master at once is the goal above, a design of its own. **Since then:** with `all_masters` a group edit covers every master (0.301 / 0.151, below).
- **The kerning group tools, `remove_kerning` and class sides take `master` too (the user's choice, 2026-12-23, listener 0.292 / server 0.147), after their run (KN 3497–3507).** *Reason:* a group could be changed on another master only after a click in FontLab. **On a master that is not current a group is read from that master's own groups alone and said to be `one_source`, never `confirmed`; every other master is compared before and after** (agent's choice, autonomous mode, not yet reviewed; it stood in the proposal before the build). *Reason:* FontLab's class list shows the current master only (3325). Not chosen: switching FontLab's master briefly for the second source.
- **An edit that leaves the masters unlike each other says so, likely cases included (the user's choice, 2026-12-23, listener 0.294 / server 0.148).** *Reason:* FontLab shows a reversed contour or a moved start point as matching while its interpolation destroys the glyph (3530), and a wrong "probably" costs only a glance. Not chosen: only what is certain. **Told only when the edit changed it, after the same change was made on the other masters; contour order counts as a likely case; a line against a curve is a word in the table, no warning; the tools refuse while `#instance` is FontLab's current master** (agent's choices, autonomous mode, not yet reviewed). *Reason:* one call per master always differs in between; 3543, 3544, 3545.
- **One edit on every master in one call, `all_masters`, on the seven tools that name something every master has (the user's go, 2026-12-23, listener 0.297 / server 0.149).** *Reason:* the goal above; one call per master takes a read and a call each, and the glyph does not match in between. **Only when the person asks for it; without it one master, and the agent asks first when they did not say. Masters that do not match are refused, likely cases included. After a failure halfway it stops and reports, and puts nothing back** (more automatic edits after an unexpected failure could do more damage). Not included: tools that need other coordinates on each master (drawing, `add_contours`, `replace_contours`, `move_nodes`, `add_component`); `remove_component`, `expand_transformation` and the kerning groups followed (next entry). **Any master edited while the question of `remove_contours` is open stops the removal; a node already smooth as asked is passed over on that master** (agent's choices, autonomous mode, not yet reviewed).
- **`all_masters` also on `remove_component`, `expand_transformation` and the four kerning group writes, in one build (the user's choice, 2026-12-23, listener 0.301 / server 0.151). A group that is missing or differs on one master refuses the whole call (the user's choice).** *Reason:* all or nothing, as the seven tools; one group name can hold different glyphs on two masters (3512). Not chosen: applying the change where it fits. **The rest is the agent's choice, autonomous mode, not yet reviewed; it stood in the proposal before the build:** removal and expansion need the same elements, not matching node numbers; a source used twice and partly named is refused; `master` with `all_masters` only for removal (whose offsets); limits count once; a failure halfway puts nothing back ([topics/masters-all-at-once.md](topics/masters-all-at-once.md) §5).
- **Whether layer counts leave out service layers such as `#instance` is decided later, after a run on a font with one master.**
- *Reason for the rest:* the user's answers, one question at a time.

### 2026-11-13: a package is told apart by its fgId (listener 0.150 / server 0.62)

- **The first glyph of a new font takes its layer name from the glyph's own package (`flGlyph.package`), with any number of fonts open, only when that package's `fgId` equals the current package's. No product code uses `flPackage.isEqual`; `create_font` compares `fgId` as well.** *Reason:* `w.package` named the glyph's own font, and `isEqual` called two different packages equal (930, 931); the user approved the design as proposed.

### 2026-11-12: the create-font tool (listener 0.146 / server 0.60)

Condensed on 2026-11-24; full text: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Merged and condensed on 2026-11-24").
- **`create_font` works with or without other fonts open, and may make more than one font per listener run;** the once-per-run limit stays on the probe.
- **A named font also gets the legacy `font.info.familyName`, written only when the font in front reads the new font's own family; a family name is refused when its PostScript name would exceed 63 characters or it holds any of `[](){}<>/%`.**
- **What can be improved goes to [ROADMAP.md](ROADMAP.md); what cannot is told to the person, in the agent's reply and in FontLab's OUTPUT panel.**
- *Reason for all:* the user's choices and approvals (834, 835, 872, 885).

### 2026-11-11: new fonts made by an agent

Condensed on 2026-11-13; full text: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md).
- **An agent-made font matches one made with File > New Font as closely as FontLab allows, also with other fonts open; a difference is recorded and the person is told.** Carried out by `create_font` (0.146–0.150). *Reason:* the user's requirement (goal 5, [PROJECT.md](PROJECT.md)).
- **The Font window's encoding of a GUI-made font: won't-fix for now** (agent-made fonts open with None). *Reason:* only FontLab's Qt widget can set it, fragile across versions ([topics/fonts-and-sync.md](topics/fonts-and-sync.md) §8k, E1).
- **Names: with no name given, FontLab's own (`Unnamed`, `Unnamed1`, …); a name asked for is set as Font Info would set it. Whenever font names come up, the agent offers to explain the fields of Font Info's Names page.** *Reason:* the user's requirements; that page confuses new users.

## Glyphs

### 2026-12-27: new letters in TrueType fonts (listener 0.366 / server 0.207; TT 4688–4699)

- **The agent draws cubic curves; the server converts them** (`draw_path` with `truetype=true`), at most 1 unit off, and the listener writes them in one step. Approved as described. *Reason:* both kinds of curves were written and edited correctly in a TrueType font (4688–4694), but a font of two kinds is unproven on export; and placeholder shapes left FontLab's sidebearings behind for a while (4691).
- **`preview_new_glyph` shows the converted shape,** made by the same code. *Reason:* the designer chooses the shape that is written.
- **Not automatic:** without `truetype=true` cubic curves are drawn as before, and `curves_note` tells of the other kind.
- **`add_contours` and `replace_contours` got the same (listener 0.367 / server 0.208, 4705–4710).** The proposal was shown to the user, who then turned autonomous mode on; `replace_contours` was the agent's addition to it. *Reason:* the same gap, one conversion for all three. Agent's choice, autonomous mode, not yet reviewed: the note compares with the glyph's other contours first, and with the font only beside lines alone.
- **Agent's choices, not yet reviewed:** at most 8 quadratic pieces a curve; half a unit is tried before one unit; a node that whole units turn by more than 2 degrees loses its smooth mark and is named, not refused.

### 2026-12-27: missing letters in the font's own style, `study_typeface` and `preview_new_glyph` (server 0.205)

- **The font's overall style is always honoured; look-alike glyphs are evidence, never shapes to copy. Where several good solutions exist, the agent shows them with reasons and the designer chooses, by style or by glyph; no one designer's taste becomes a default.** The user's words and choices. *Reason:* a professional result, and the freedom of other designers.
- **The agent must see every page of the font and give each decision its evidence before it may show a drawing; nothing is written before the choice.** Part of the approved design. *Reason:* in blind tests the font itself guided better than other fonts, a catalogue or predicted numbers ([topics/missing-glyphs.md](topics/missing-glyphs.md)).
- **Agent's choices, not yet reviewed:** listed there, under "What is built".

### 2026-12-26: `remove_overlaps` and `adjust_stems` (listener 0.346 / server 0.195; RA 4429–4459, OJ 4460–4470)

- **Two tools, both through FontLab's own actions, with a picture first; Change weight stays out.** The user's choice ("Build both tools"), on the agent's proposal. *Reason:* Adjust stems reaches the asked thickness exactly; Change weight missed it by far and leaves a scale on the shape (4434).
- **The preview runs on a temporary layer of the glyph and is taken away again; only what it showed is carried out, once.** Part of that proposal. *Reason:* FontLab ignores a copy that is in no font (4441).
- **Letters with diagonal strokes are named, not refused.** Part of that proposal. *Reason:* FontLab leaves diagonals alone, so an alphabet would come out uneven unnoticed.
- **Agent's choices, autonomous mode, not yet reviewed:** a glyph the action cannot take is left alone and named, and the others go on; ranges of one direction may not meet; `keep_sidebearings` is off unless asked for; accented letters on a master that is not current keep their width and are named; more than 30 glyphs need the person's yes, the widened ones included.
- **Server 0.196, agent's choice, autonomous mode, not yet reviewed:** a letter one of whose straight stems FontLab would bend, or not change as asked, is left alone and named; a stem is a stroke that leans as the font does or by at most 5 degrees, anything else a diagonal. *Reason:* FontLab does it right only for exactly upright and level stems (4483, 4484), and the result looked verified.
- **Listener 0.347 / server 0.197: stems that lean are changed along their lean, by a way of our own over FontLab's action, and `take_back=true` restores the last change.** The user's choice ("Build italic stems"), on the agent's proposal with its trials. *Reason:* an italic could not be served at all, and FontLab's Undo does not cover points we move (4501).
- **Agent's choices there, autonomous mode, not yet reviewed:** a smooth join may come out bent by at most 3.5 degrees, else the letter is left alone; in an italic a stroke within 1 degree of upright is a stem, one that leans otherwise a diagonal; an old-style italic is served with the middle of its slants and a warning; sidebearings are kept to whole units; `take_back` needs no preview, but the person's yes above 30 glyphs; where FontLab's result differs from its preview, the points are put where the preview showed them.
- **Listener 0.350 / server 0.198: after our changes FontLab records steps of its own, and the two action tools leave no Undo entry; `remove_overlaps` gets `take_back`.** The user's choice ("Build both"), Power Brush and several masters to be checked later. *Reason:* one Undo of FontLab's own could delete all glyphs and kerning we added, without Redo ([topics/transforms-and-undo.md](topics/transforms-and-undo.md) §13). Not chosen: a change mark on the font (no effect, 4524, 4525).
- **Agent's choices there, autonomous mode, not yet reviewed:** ten steps at the first change in a font (one alone made a single Undo fatal, 4540), then at most one in 5 seconds, not one per call as proposed; Adjust Stems with a rule nothing meets; the order of the glyphs it runs on. **Since 0.354:** at most ten in a font, made before an edit that Undo can take back.

### 2026-12-26: `components_to_outlines` (listener 0.365 / server 0.204; CB, CO 4643–4663)

- **Components become outlines after a picture and always the person's yes; directions put right, no anchors added, overlaps left; `take_back` builds the components again; one master only.** The user approved the design. *Reason:* the glyph stops following its base letters.
- **Agent's choices, autonomous mode, not yet reviewed:** deeper glyphs are opened first; the preview names sidebearings FontLab will show otherwise; an own outline that could not be built again leaves the glyph alone.

### 2026-12-26: `restore_lost_work`, a safety net against Undo in the Font window (listener 0.359 / server 0.201; SN 4596–4611)

- **The listener remembers what the tools added, in memory only; a loss is told once; it comes back after a preview and a yes, never by itself; what is there again stays.** The user approved the design. *Reason:* FontLab offers no cure.
- **Agent's choices, autonomous mode, not yet reviewed:** a loss is known by FontLab's position, no higher than when the work was last seen, not by 0 alone (4600); "perhaps by hand" where it cannot be told.
- **Since listener 0.360 / server 0.203 also a drawing that Undo emptied: told once, back only into a glyph that is still empty; no safety step on an empty glyph.** The user approved the design. *Agent's choices, not yet reviewed:* known by the layer's history number, since the approved sign, the font's position moving back, misses Undo followed by Redo (4618, 4620); ten steps after a restore (4621).

### 2026-12-26: Edit > Undo takes back an edit of one glyph (listener 0.357 / server 0.199; UN, UB 4553–4595)

- **The edit tools leave Undo entries that work, and the safety steps get rarer; several masters and Power Brush glyphs stay out.** The user's choice ("Let us do what we can without several-masters and Power Brush checks"). *Reason:* a person expects Ctrl+Z to work where they look.
- **Agent's choices, autonomous mode, not yet reviewed:** only on a glyph whose window was opened before, since one Undo emptied a glyph drawn earlier (4583); an entry "Before …" at every edit; calls for several glyphs and sidebearings that move accents keep the plain mark; the root README says it.

### 2026-12-26: letters with two accents in `build_accented_letters` (server 0.194; TA 4415–4423)

- **The letter with one accent stays as it is. A second accent that touches nothing stands as in the letter that has it alone; a tone at a circumflex or breve as on another letter of the font with the same two, else by a measured rule, as a draft; acute and grave there as smaller copies, one new glyph each.** Proposed to the user, who turned autonomous mode on in answer. *Reason:* 34 families of installed fonts ([topics/accented-letters.md](topics/accented-letters.md)).
- **Anchors do not place a tone at a circumflex or breve,** although they come first elsewhere. Part of that proposal. *Reason:* fonts' own anchors put it in the middle on top; 28 of 33 families set the acute beside the circumflex.
- **A correction of one letter moves the others with the same two accents, capitals after small letters;** an entry of their own stops it. Part of that proposal.
- **Agent's choices, autonomous mode, not yet reviewed:** the smaller copies are named `.small`; a capital copies a small letter counted from the circumflex's top, as the rule does, so that it stands the same in the preview and after building in steps (*reason:* 4418; counted from its foot it was within 40 in 60 % instead of 55 %); `ơ` without a horn glyph is named as a letter to draw, not as a missing horn.

### 2026-12-26: accents and anchors follow their letter in `shift_points` (listener 0.341 / server 0.191; AF 4388–4395)

- **By default a part in the upper half of a letter follows when the letter's top moves, one in the lower half when its bottom moves, by exactly the same amount; accents on accents and the letters' own anchors too; `accents=false` leaves them.** The user's approval of the design ("build it as described"). *Reason:* 98 % of the parts beside a letter stand wholly above or below its middle, and second letters across it (222 installed fonts, 52 families), so place decides and no list of names is needed; the preview shows the accents before anything changes.
- **What cannot follow is left and named, and does not stop the call.** Part of that design. The person's yes counts the accented letters too.
- **Agent's choices, autonomous mode, not yet reviewed:** the top moves only when all its highest points do; an accent standing on one that stays, stays; an anchor exactly at the middle stays; the way back uses the list of what followed, kept until the next shift or a restart.
- **Listener 0.342 / server 0.192, agent's choices, autonomous mode, not yet reviewed:** every request that changed ink ends with one more `fontlab.Update`, in all tools, not only this one (*reason:* FontLab otherwise shows letters built through another letter with the old outline, NL 4399, 4400; it cost no measurable time); the late outline of such a component is not compared; the list of what followed is dropped once all is back.

### 2026-12-26: red in the pictures only where the outline really goes (server 0.190; IT 4383–4385)

- **Of a straight line only the stretch that the new outline does not cover is red, with half a unit allowed; a changed curve is red as a whole.** The user asked for the fix; the form is the agent's choice, autonomous mode, not yet reviewed. *Reason:* a stem that only got longer had red sides (4371), and whole units put a slanted stem about 0.1 off its old line. "The shape stays" is said only when nothing is more than 0.01 off.

### 2026-12-25: the same points moved in many glyphs, `shift_points` (server 0.189; SP 4351–4364)

- **A zone, or points by number; control points go along; preview first; all or nothing; the person's yes above 30 glyphs; one master.** The user's choice, with a before-and-after picture of all letters ("Add the list picture"). *Reason:* "make all descenders 20 longer" took one hand-worked call per letter.
- **Agent's choices, autonomous mode, not yet reviewed:** `edges_that_work` in a refusal; an even joint counts without a smooth mark; only the last preview can be carried out, once; `edit_glyphs` shows the picture for `steps` only.

### 2026-12-25: one of two nodes in one place, `remove_nodes` (listener 0.340 / server 0.188; DN 4324–4350)

- **Only the node goes; the lines and curves beside it stay.** The user's choice of the work ("Start item 1"). *Reason:* FontLab's Backspace does the same (4327, 4328). The straight edge at a corner between a line and a curve (2026-12-23) stays for nodes that stand apart.
- **Agent's choices, autonomous mode, not yet reviewed:** `all_masters` refuses a node doubled on some masters only, since the shape would change on the others (4339); a quadratic pair with a curve without length between is refused until a probe; a segment of 1 unit gets no rule of its own, only advice.

### 2026-12-25: 0 removes every Unicode value (listener 0.339 / server 0.187; UC 4271–4313)

- **`set_glyph_unicode` with 0 removes all values of a glyph; any other value replaces the first and keeps the rest, which the reply names.** The user asked for the probe and the fix; the rule is the agent's choice, autonomous mode, confirmed by the user on 2026-12-25. *Reason:* FontLab does the same when its own field is emptied (4293). Not chosen: removing the first value only. No tool can put several back, so the description tells the agent to ask the person first when a glyph has several.

### 2026-12-25: missing accented letters in one go, `build_accented_letters` (listener 0.337 / server 0.186; BL 4256–4270)

- **One tool, a picture first; it builds only letters the person has seen, exactly as shown. The agent names the characters; no language lists.** The user's choice ("The plan looks nice", "Build it as described").
- **Every letter gets an action, none is just left out:** ready, draft (a borrowed accent or a general rule), drawn with the person, or one mark to draw first. The user's question, and choice of the answer. *Reason:* a refusal leaves the person alone with the letter.
- **The accent's place, in this order:** a designer's anchors; the font's own accents where letter and accent are both in use; the anchors FontLab made; the font's own accents otherwise; FontLab's own way. Part of that design; [topics/accented-letters.md](topics/accented-letters.md) has the measurements.
- **Agent's choices, autonomous mode, not yet reviewed:** the look-closely mark also where the font's own accents disagree, beside `ŗ ť Ľ ę`, which the user was told of; `commaaccent` carries U+0326, as FontLab gives it; corrections count from the proposed place; the plan lives in the server's memory, so a restart asks for a new preview.

### 2026-12-25: a picture of an edit before it is made, `preview_edit` (listener 0.336 / server 0.185; PE 4238–4249)

- **One read-only tool that takes an edit tool's name and arguments; it writes nothing, and a refused edit gives its reason instead of a picture.** The user's choice ("Build it as described"). *Reason:* a designer judges by eye. Not chosen: a preview parameter on each of the seven tools, whose descriptions are long already.
- **Left out:** `set_smooth`, since FontLab turns the handles itself, and edits that leave the shape. Part of that design. Lists of glyphs (`edit_glyphs`) could follow.
- **Agent's choices, autonomous mode, not yet reviewed:** red only where the outline changes; the result's own node numbers in the picture; one master a picture; x-height and cap height not drawn; no preview needed before an edit.
- **The user's order, 2026-12-25:** this first, then missing accented letters in one go; the trial on a real design file deferred ([ROADMAP.md](ROADMAP.md) P2.13).

### 2026-12-25: sidebearings that keep the spacing by kerning (listener 0.333–0.334 / server 0.183; KP 4192–4221)

- **An option of `edit_glyphs`, only when asked for: `kerned` (the usual one) keeps every kerned pair's spacing, `all` every pair's. In a kerned font the agent asks first.** The user's design choice ("Accept the design"). *Reason:* the user adjusts sidebearings in fonts already kerned; the kerned pairs were judged by eye, and an unkerned one shows the sidebearing itself.
- **A kerning group listed in part is refused unless `split_groups`.** Part of that design. *Reason:* entries of their own cut the glyphs off from later changes to the group.
- **Three exceptions, for this option only (the user's choice):** it computes kerning values, from FontLab's own and read back (kerning rule 5); its reads need no approval above 750 pairs, since they never reach the chat; "kerned" means any entry, one of 0 included, unlike the scan of 2026-12-12.
- **After a failure halfway nothing is put back; the reply gives the kerning still to write.** Part of that design, as on 2026-11-15.
- **Changed after the user's yes: an entry that becomes 0 cannot be kept, as the design had it, since FontLab drops it (4205); the reply names it, and a pair whose group has kerning refuses the call, all such pairs named (0.334).** Confirmed by the user ("Keep and improve"). *Reason:* it stays exact. Not chosen: 1 or −1 instead of 0; a hidden list of kerned pairs in the font; rebuilding the group's kerning.
- **One master is enough for now; fonts with several masters stay refused.** The user's choice, 2026-12-25.
- **Only a 0 set by a script goes; one typed in FontLab's KERNING panel stays (4228). The replies say so, and a change names the pairs whose own 0 it replaces (0.335 / 0.184).** Agent's choice, autonomous mode, confirmed by the user on 2026-12-25. *Reason:* no tool can put such a 0 back (4230).
- **Agent's other choices, autonomous mode, not yet reviewed:** the names `keep_spacing` and `split_groups`; an entry whose remaining pairs all move alike is changed itself, also a group's; automatic glyphs only with the recipe `base+mark` or the base; `set_kerning` with 0 removes the entry, and is refused where a class kerns the pair.

### 2026-12-25: linked sidebearings are refused, not overwritten (listener 0.332 / server 0.182; SL 4181–4191)

- **A sidebearing or width that a link sets is refused with the link named; an automatic layer without a recipe keeps its look.** The user's choice ("Fix both first"). *Reason:* FontLab puts a linked value back; removing a link is a design decision of the person's.
- **Agent's choices, autonomous mode, not yet reviewed:** the side that is not linked can be set; `set_glyph_width` and `edit_glyphs` follow the same rule; one linked glyph refuses the whole `edit_glyphs` list, as every other case does; a transform or node edit of a linked glyph is done and only warns, or slanting a font with links would be impossible.

### 2026-12-25: no tool renames a glyph (server 0.181; RG 4135–4148, RP 4169–4173, RS 4174)

- **The person renames in FontLab's own Rename Glyph window; the tool descriptions say how, and what to check before and after.** The user's choice ("Yes, guidance only"). *Reason:* that window carries kerning, groups, recipes, alternates and feature code along. `flPackage.renameGlyph` carries only components, and deletes or renames another glyph that has the name; feature code a tool may not write, so it would have to refuse every glyph a feature names. Open again if many glyphs of fonts without features are to be renamed.

### 2026-12-25: copying an outline, `copy_outline` (listener 0.330 / server 0.180; CO 4151–4162)

- **An independent copy; into a new or empty glyph with width and anchors; nothing overwritten, `beside` only when asked; Unicode, pairs, features and guides stay behind.** The user's choice ("Build as designed"). *Reason:* FontLab's own Duplicate Glyph does the same (DG 4144–4147).
- **Kerning groups off by default,** unlike FontLab, with the original's groups named in the reply. The user's choice. *Reason:* kerning must not change unasked.
- **Agent's choices, autonomous mode, not yet reviewed:** `target_contours` is needed with `beside`, so a repeated call cannot add the copy twice; beside ONE plain shape the contours go into that shape, so that a counter cuts; an element's own transform is applied to the points; an anchor's formula is left out, the anchor kept; an empty target with an anchor of the same name is refused; `kerning_groups` not with `beside`.

### 2026-12-25: changing anchors, `edit_anchors` (listener 0.329 / server 0.179; AE 4116–4125)

- **One tool for set, rename and remove, on one or many glyphs; positions as numbers or as words of the glyph's own outline; a preview and the person's yes above 30 glyphs; words, renames and removals on every master at once, numbers not.** The user's choice ("Yes, build it"). *Reason:* "`top` centered, 20 above every capital" is one call, and FontLab's Add Named Anchor window offers the same nine places; the right number differs from master to master.
- **Pins, guides and entering formulas are left out.** Part of that proposal.
- **Agent's choices, autonomous mode, not yet reviewed:** a glyph with an automatic layer is refused (FontLab rebuilds it without anchors of its own, 3366); an anchor with a formula is not renamed; an anchor name may stand in one edit per glyph and call; a renamed anchor comes last in the list; an anchor on a glyph without an outline is allowed with numbers.

### 2026-12-25: one change to many glyphs, `edit_glyphs`, and composites that stay as they are (listener 0.328 / server 0.178; LA 4072–4115)

- **A new left sidebearing leaves the glyph's composites as they are; automatic layers are FontLab's.** The user's choice, both parts in one build. *Reason:* FontLab's own window does so (4077, 4078); the tool had put accents off center (4073).
- **One tool for many glyphs, with three kinds of change; preview first; the person's yes for a transform that is no move and above 30 glyphs; all glyphs checked before the first change; at most 200 glyphs and about 40 s; one master per call.** The user's choice (the order of P2.12: this first, then anchors, then copying and renaming; taking back the last edit skipped).
- **Accented glyphs in a transform: all their parts must be in the list; no mirror.** From the proposal. *Reason:* only then is the offset's new place certain.
- **Agent's choices, autonomous mode, not yet reviewed:** a component that is scaled, rotated or mirrored is compensated too, where the proposal refused it (in Arial `uni042F`, a mirrored R, would have blocked every change to `R`); the glyphs built from edited ones are brought up to date after a transform (the faster of two ways that work, 4113, 4114); new sidebearings are not SET on a composite whose FontLab numbers are known to be old, an amount can be added; the same "add" again is refused unless `repeat` is true; old outlines are not returned.

### 2026-12-25: transforming a whole glyph or chosen contours, `transform_glyph` (listener 0.325 / server 0.176; TG 4023–4033, TT 4040–4056, TC 4057–4061)

- **On a whole glyph the tool works as FontLab's Tools > Actions: about 0,0; the width scales with the horizontal scale; the glyph's guides follow a scale only. Anchors follow every whole-glyph transform.** The user's choice ("use this design"). *Reason:* FontLab leaves anchors behind when it rotates or flips, and accents would then attach in the wrong place.
- **Mirroring: about the center of the outline, the contours' directions kept.** Part of that design. *Reason:* as FontLab's flip (4027).
- **On chosen contours the width, anchors and guides stay;** they turn about their own center, or a point the call gives. Part of that design. *Reason:* FontLab's TRANSFORM panel leaves all three alone too.
- **From the proposal before the test, not singled out for a decision:** the steps of one call are rounded once; a repeated call is refused; the old outline is returned; small tilts of short handles are reported, not refused; components are refused at first except for a move; one master, a named one, or all.
- **Agent's choices, autonomous mode, not yet reviewed:** a call with `about` leaves the width; the same request on the outline it left is refused unless `repeat` is true; an axis or a guide with a formula stays FontLab's and is named; the whole glyph on every master needs no matching masters; the limits (10 steps, scale 1–1000 %, slant 60°, 5,000 nodes); a contour that would collapse is refused.

### 2026-12-24: TrueType curves in the edit tools (listener 0.323 / server 0.175; QD 3923–3972, QE 3973–4000)

- **All seven newer edit tools take quadratic contours, and `set_glyph_sidebearings` works from the nodes there.** The user's choice ("Build both"). *Reason:* most of them refused every finished TrueType font.
- **A point of `replace_contours` may have `off`; `draw_path` and `add_contours` do not take it.** (With `truetype=true` both convert since 2026-12-27, TT.) The user's choice ("Add it"). *Reason:* without it a quadratic contour can be neither redrawn nor put back.
- **Agent's choices, autonomous mode, not yet reviewed:** a removed node leaves the control points of both sides, not a fitted curve; a line becomes a curve with one control point; a contour of lines alone follows the glyph's other contours, else cubic; a node sharing a single control point with another smooth node is refused; a contour that starts off the curve is refused by all but `set_start_point`.

### 2026-12-24: which characters a font has, and one glyph as a large picture (server 0.172, `align` 0.174; FC 3870–3880, AL2 3914–3922)

- **Two read-only tools, `find_characters` and `render_glyph_shape`.** The user chose the work and saw this design before autonomous mode began. *Reason:* the codepoints were already read but could not be asked for, and some shapes are hard to judge from coordinates.
- **No lists of languages: the agent names the characters and says so.** Part of that design. *Reason:* it works for every language and claims nothing the font does not show.
- **Agent's choices, reviewed and kept by the user, 2026-12-24:** `not_known` instead of missing after an incomplete read; the parts of a missing letter by Unicode's own decomposition; characters found are listed up to 200 asked for; the overlay as a red outline from x = 0; x-height and cap height for FontLab's current master only; nodes left out above 600.
- **Two different glyphs can be lined up in the picture by their left edges or centers, `align`; x = 0 stays the default, and the legend says that a red line alone on the grey edge means the outlines coincide.** The user's choice, 2026-12-24 ("Build both"). *Reason:* from x = 0 a different sidebearing looks like a different shape; two masters stay at x = 0, where the distance is what really changes.
- **Agent's choices, autonomous mode, not yet reviewed:** `align` is refused for two masters of one glyph; a stray open contour does not count for the edges; the reply gives the shift and tells the agent to name it.

### 2026-12-24: finding drawing problems (listener 0.319 / server 0.170; offline research; DP 3844–3853)

- **A read-only tool, `find_drawing_problems`: mistakes; probable leftovers, named only where they are the exception in their font (at most 2 %); common kinds as the font's habit in one line; slight kinks only counted.** The user's approval of the design ("Build it"). *Reason:* in 435 fonts mistakes are rare, while the other kinds are also ways of drawing ([topics/drawing-problems.md](topics/drawing-problems.md)).
- **Agent's choices, autonomous mode, not yet reviewed:** "shows nothing" only after comparing the filled shape with and without the contour, since a test of its edges called visible crossbars invisible; a `master` parameter, as the other reads; at most 20 places are always listed; a tenth for turned contours; FontLab's own FontAudit is not read (filling it changes the glyph object, and nobody has probed it).

### 2026-12-24: comparing the masters of a font (listener 0.317 / server 0.168, then 0.318 / 0.169; MF 3816–3822, CM 3823–3839)

- **A read-only tool, `compare_masters`: the whole font or named glyphs, every pair of masters, only the glyphs with a finding, sorted by how certain it is; it repairs nothing.** The user's approval of the design ("Build it"), after timing it. *Reason:* only the edit tools said whether masters match, and only after an edit.
- **A master without a layer in a glyph is counted, not reported as a fault; an empty layer beside drawn masters is.** Part of the approved design. *Reason:* six of Bahnschrift's twelve masters have no layer in 913 glyphs (3821).
- **The reply names the odd masters and, apart, those `in_between`; the list of `pairs` is gone.** The user's choice, after 3832. *Reason:* up to 33 pairs hid that the three Bold masters differ.
- **FontLab is not asked about every pair (agent's choice, autonomous mode, not yet reviewed).** *Reason:* half the time, the same answers in five fonts (3836–3838).
- **Agent's choices, autonomous mode, not yet reviewed:** 100 findings a page; names up to 20 glyphs, then their number; `look_at_component`; a line against a curve is listed as a fact, since it interpolates cleanly (3544).

### 2026-12-24: outlines of several glyphs in short (server 0.167; CO 3805–3815)

- **A read-only tool of its own, `get_compact_outlines`; `get_glyph_outline` stays unchanged, for one glyph in full.** The user's choice ("Build the new tool"). *Reason:* a to z of Arial took 93,782 characters, now 7,523; a mode would give one tool two kinds of reply.
- **Agent's choices, autonomous mode, not yet reviewed:** the contour text begins with its direction; 500 names; pages of about 20,000 characters or 30 s; a glyph that cannot be read is named and the others go on, but a failure at the first glyph, or a listener that is gone, ends the call.

### 2026-12-24: measuring a font's design (server 0.160; DM 3730–3741)

- **One read-only tool, `get_design_measurements`: the font from reference letters, or named glyphs one by one.** The user's approval of the design. *Reason:* an agent worked proportions out from coordinates, slowly and with errors.
- **What has no clear answer is null with a reason, never a guess; a stem that differs is named, never called wrong; the drawn height stands beside Font Info's.** Part of the approved design.
- **A round stroke is measured from the outer extreme to the counter's.** Part of the approved design. *Reason:* cut at one height, the sides of Times New Roman's `o` gave 189 and 190 where its points give 186.
- **Agent's choices, shown to the user with the design:** the name, the reference letters, a difference from 3 % on, 60 glyphs at most. **Not yet reviewed:** only `verified` outlines are measured; Font Info's values are left out for a master that is not current.

### 2026-12-24: reading OpenType features and classes (listener 0.309 / server 0.158; OF 3688–3722)

- **One read-only tool, `get_opentype_features`, apart from the kerning tools:** an overview; one feature's code with its shared lookups; the substitutions that name a glyph; a class's glyphs. The user's approval of the design.
- **Feature code may be given in pages of one named feature;** never the whole code at once. The user's change of the rule of 2026-11-03. *Reason:* `ss02` or `smcp` cannot be understood from sizes and single lines.
- **The agent gets FontLab's own statements; what cannot be followed is named, never reported as "none".** Part of the approved design.
- **Position rules are counted, not listed,** by the kind of rule, not by the feature's name. *Reason:* Calibri's `ss07` and `ss08` hold position rules, and Arial's `kern` alone has 1,558 lines (the agent's choice, autonomous mode, not yet reviewed).
- **A contextual rule that replaces several glyphs, a list among them, is marked `result_uncertain`** (the agent's choice, autonomous mode, not yet reviewed). *Reason:* FontLab's code for Arial and Calibri names one result where the font file has several (3716, 3717).

### 2026-12-24: reading anchors and guides (listener 0.305 / server 0.156; AN4 3662–3675)

- **A tool of its own, `get_anchors_and_guides`, in two stages: the glyphs' own first, the guides of the whole font later, after research.** The user's approval. *Reason:* the first needs no new FontLab call; `get_glyph_outline` is long enough without them.
- **A guide's angle as FontLab's panel shows it**, not as the API gives it (the person sees the panel). The agent's choice, approved by the user on 2026-12-24.
- **At most 275 glyph names in one call** (the user, 2026-12-24; the agent had chosen 200), all on one page (agent's choice, not yet reviewed).
- **Pins left out for now, and the description says so; to be done later** (the user, 2026-12-24): [ROADMAP.md](ROADMAP.md), P1 item 8.
- **Font guides stay unread; stage 2 is parked** (the user, 2026-12-24, after AN5 3676–3684). *Reason:* FontLab 8.9.5 gives their names but not their positions. `get_anchors_and_guides` stays as it is.

### 2026-12-24: a table of the whole font (listener 0.304 / server 0.155; GT2 3642–3658)

- **A new tool, `get_glyph_table`, with totals, filters and pages; `list_glyphs` stays a plain list of names.** The user's approval of the design. *Reason:* an agent could not learn which glyphs are empty, have no codepoint or use a component without reading them one by one.
- **Agent's choices, approved by the user on 2026-12-24:** three kinds more than designed (`no_layer`, `power_brush`, `unreadable`) and `limit=0` for the totals alone; the listener reads every glyph in each call, so that the totals always cover the font (0.5 s for Arial); no approval question for a large read, since a page holds at most 500 rows.

### 2026-12-23: a glyph whose accent sticks out can be `verified` (server 0.153; OV 3614–3626)

- **FontLab's ink box confirms the outline and the sidebearings must be explained exactly by the other elements; `left`, `right` and `ink_width` stay FontLab's values, and `sidebearings_leave_out` names the accent.** *Reason:* agent's choice, autonomous mode, not yet reviewed: every number of FontLab's is still reproduced, as [PROJECT.md](PROJECT.md) asks of `verified`, and the person sees the values FontLab shows. Not chosen: sidebearings computed from the whole ink.
- **On a master that is not current the values stay those of its ink box, accent included, and the replies say so (2026-12-24, server 0.154).** *Reason:* agent's choice, autonomous mode, not yet reviewed: FontLab's own sidebearings follow the active layer, so what it would leave out there cannot be read. Not chosen: guessing the accent from its name.

### 2026-12-23: `replace_contours` (research 3203–3210; built listener 0.262 / server 0.132)

- **The tool replaces only the contours the agent names; the others stay as they are, in their order.** *Reason:* the user's choice ("Named contours"), on the agent's recommendation: changing one contour does not mean sending the others again. Not chosen: always the whole outline.
- **FontLab asks no question first.** *Reason:* the user's choice ("Don't ask"), on the agent's recommendation: the reply's `undo_contours` puts the old outline back.
- **A contour that could not be put back exactly is refused, pointing to `remove_contours`, which asks; closed stays closed, open stays open; one plain shape, one master.** *Reason:* agent's choice, autonomous mode, not yet reviewed: it keeps the reason above true (0 of 71 contours of a real font refused). **Since then:** several shapes (0.264 / 0.133), several masters (0.270 / 0.137) and quadratic contours (0.323 / 0.175) are accepted; today's limits: [refusals.md](topics/refusals.md).

### 2026-12-23: `convert_segments` and `set_smooth` (research 3176–3184; built listener 0.260 / server 0.131)

- **A corner between two curves made smooth turns both handles, as FontLab does.** *Reason:* the user's choice ("Turn both handles"), on the agent's recommendation: the change is shared between the two sides and matches FontLab. Not chosen: keep one handle, turn the other.
- **Two tools; a segment named by its start node; what already is as asked is refused; the limits of `insert_nodes`; no question in FontLab.** *Reason:* agent's choice, autonomous mode, not yet reviewed: as the other node tools, and the tools themselves take each change back. **Since then:** several shapes (0.264 / 0.133), several masters (0.270 / 0.137) and quadratic contours (0.323 / 0.175) are accepted; today's limits: [refusals.md](topics/refusals.md).

### 2026-12-23: `insert_nodes` and `remove_nodes` (research 3127–3152; built listener 0.257 / server 0.129)

- **A tool that removes a node keeps a curve in its place, as FontLab's Backspace does, not the straight edge that `removeNodesBetween` leaves.** *Reason:* the user's choice ("Keep a curve"), on the agent's recommendation: a designer expects Backspace's result, and a straight edge flattens a round shape (3137, 3142). Not chosen: the straight edge; refusing nodes beside curves for now.
- **At a corner between a line and a curve it leaves a straight edge, as Backspace does (3147).** *Reason:* the user's choice ("Straight edge"), on the agent's recommendation: one curve cannot follow a sharp corner (about 24 units off on the shape computed). Not chosen: a curve in every case.
- **No Yes/No question in FontLab before a removal; the reply lists what went.** *Reason:* the user's choice ("Don't ask"), on the agent's recommendation: a small, frequent edit, as `move_nodes`.
- **The listener computes the handles by its own best fit, not FontLab's formula; one insert per segment and no neighbouring removals in a call; the limits of `reverse_contours`.** *Reason:* agent's choice, autonomous mode, not yet reviewed: FontLab's formula is not known and the own fit follows the old outline as closely (Round E); the rest is what the research saw. **Since then:** several shapes (0.264 / 0.133), several masters (0.270 / 0.137) and quadratic contours (0.323 / 0.175) are accepted; today's limits: [refusals.md](topics/refusals.md).

### 2026-12-17: `reverse_contours` and `set_start_point` (research 3116–3120; built listener 0.253 / server 0.127)

- **Two tools, contours named as `remove_contours` names them.** *Reason:* the user's choice (2026-12-17).
- **No FontLab question; one plain shape, one master, no quadratic points, a new start on closed contours only; node 0 refused.** *Reason:* agent's choice, autonomous mode, not yet reviewed: the same tools take each change back, and only what the research saw is accepted. **Since then:** several shapes (0.264 / 0.133), several masters (0.270 / 0.137) and quadratic contours (0.323 / 0.175) are accepted; today's limits: [refusals.md](topics/refusals.md).

### 2026-12-07: sidebearings from the nodes on plain shapes (listener 0.242 / server 0.111)

- **On a layer of plain shapes `set_glyph_sidebearings` works from the nodes, in whole units, on the current master too; every other layer keeps `setSB`, whose error now names the known cause and that a repeat set it.** *Reason:* the user's choice after MM4 found `setSB` writing a wrong width right after a node move. Not chosen: a second write in the same call (the glyph briefly wrong), compensating the values (rests on a model), a clearer error alone. Known leftover, all still on `setSB`: a glyph with a component beside its outline, Power Brush and transformed shapes (quadratic outlines too until listener 0.323). Agent's choices, autonomous mode, confirmed by the user on 2026-12-07: an outline the nodes cannot decide goes to `setSB` instead of being refused; on plain shapes a negative total width is refused; the new error sentence, reworded for clarity at the user's request (listener 0.243).

### 2026-12-07: anchors and glyph guides follow a sidebearing change (listener 0.241 / server 0.110)

- **`set_glyph_sidebearings` moves the glyph's anchors and own guides with the outline, as a value typed into FontLab's sidebearing box does; font guides stay. No option to leave them behind, and no new reply field: the description says they are not re-read.** The agent's choice, autonomous mode, confirmed by the user on 2026-12-07. *Reason:* FontLab is the oracle (AN 2727, AN2 2737); leaving anchors behind misplaces attached accents. The user had approved the test probe, not this fix.

### 2026-12-07: the Power Brush issue is told by the root README alone (server 0.107)

- **The root README's "Known issue: Power Brush glyphs" (since 2026-12-07 an item of its "Known limits" section) tells the person, in calm words with the same facts and unknowns; no tool asks the agent to raise it in chat.** *Reason:* the user's choice: the notice in chat read as needlessly alarming to end users, and was given in every font, also where it could not apply. *Supersedes* the second bullet of 2026-12-05 (archived).

### 2026-12-05: the display refresh is back; the Power Brush risk is accepted (listener 0.232 / server 0.104)

- **`create_glyph`, `delete_glyph`, `set_glyph_unicode` and the legacy width route call `font.update()` again, skipped only while a changed glyph may be unsynced (the guard of 0.87). The Power Brush risk is accepted.** *Reason:* the user's choice, after learning that 0.230 skipped the refresh in every font, not only where there is a risk; the research for a final design (open questions 1, 2, 3 and 5 in the session of 2026-12-05) would take about one to two weeks. *Supersedes* the temporary fix of 2026-12-04 (archived).

### 2026-11-30: a legacy glyph id of 0 (built, Mac fork listener 0.223, in 0.226; run live 3016–3025)

- **When the legacy glyph id reads 0, the modern glyph is accepted by its name alone, built on every use and never stored (design A); with any other id nothing changes.** *Reason:* the user's approval of design A: it needs no FontLab call unseen on macOS, and two fonts cannot share a stored object. Not chosen: design B (stored under font and name), which avoids the extra native references but needs a package-id read never run on a Mac. Evidence: [LIVE-TESTS.md](LIVE-TESTS.md), 3012–3015.

### 2026-11-26 and 2026-11-27: a tool that expands element transforms (research listener 0.218–0.220, XT–XT4 1952–1981; built listener 0.221 / server 0.98, run live XT5 1982–2024)

Condensed on 2026-12-23; full text: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Condensed on 2026-12-23").
- **Glyphbridge offers FontLab's Expand Transformation as a tool, and agents offer it when it helps, in plain words.** *Reason:* the user's requirements; an expansion is permanent unless Undo reaches it ([topics/transforms-and-undo.md](topics/transforms-and-undo.md)).
- **When it is offered:** (1) an edit tool meets a shape with a transform (editing through the transform is later research); (2) the person asks; (3) in passing, once per glyph per conversation, for a glyph the task touches: a scale of 80–120 % on either axis (100 % excluded), a rotation or slant up to 15°, or a pure offset of at most 10 % of the em each way; (4) tidiness: a suggestion, never a warning.
- **Every offer states** what becomes permanent, the largest rounding shift and how to take it back.
- **Approval in chat only, no FontLab dialog; a list of more than 30 glyphs needs explicit approval.** *Reason:* Edit > Undo reverses it (XT5 1990, 1991).
- **Components are refused for now.** Scheduled: restoring a returned transform; a font-wide finder.
- *Reason for the rest:* the user's answers, one question at a time (2026-11-27).

### 2026-11-25 and 2026-11-26: several shapes in the three edit tools (research listener 0.213–0.214, ED8–ED10 1807–1856; built listener 0.215 / server 0.94)

Condensed on 2026-12-23; full text: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Condensed on 2026-12-23"). The same rules hold for the seven newer edit tools since 0.264 / 0.133.
- **Contours keep `get_glyph_outline`'s glyph-wide numbers; a contour drawn by a component is refused before any other check, naming the source glyph to edit instead.** *Reason:* a component's contours are its source's own, so an edit would change every glyph that uses it (ED8 1815, 1825); a stale-request hint had sent the agent into a loop (MS 1870).
- **`add_contours` adds into the only plain shape, needs `shape` with two or more, makes ONE new plain shape in a glyph of components only, and always reports in `shape` where the contours went.** *Reason:* an explicit choice only where the glyph leaves one to make.
- **Beside the edited shape only components moved by an offset and plain shapes without a transform; anything else refuses the whole call.** *Reason:* only those were seen live.
- **`remove_contours` may empty one plain shape among several; verified only if that shape is gone after the sync and everything else is unchanged.**
- **Every edit also checks the other shapes and every component's source; a change there makes the call unverified, nothing restored.** *Reason:* no automatic restore (2026-11-15).
- *Reason for the rest:* the user's answers, one question at a time.

### 2026-11-25: `remove_contours`, the third edit tool (research listener 0.207–0.209, ED5–ED7 1694–1719; built listener 0.210 / server 0.91)

- **Removing every contour is allowed and leaves the glyph empty, with no shape (C); each contour named by `index`, `node_count` and `start`, with `expected_contours`, any mismatch refusing the whole call (B); FontLab asks Yes/No on every call (B); the same cases as `add_contours` (`_EDIT_ACCEPTS`), the glyph checked again after the Yes, contours highest index first, verified as `add_contours` is plus 0 shapes after the sync when all go, the removed contours returned.** Each choice with its reason: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Moved and condensed on 2026-12-04"). *Reason for all:* the user's answers, one question at a time.

### 2026-11-24: `add_contours`, the second edit tool (research listener 0.206, ED4 1657–1664; built listener 0.207 / server 0.89)

- **A tool of its own, not a mode of `draw_path`; curved and open contours probed first; `expected_contours` required; `draw_path`'s input, new contours last, 2,000 nodes over the whole glyph; verified as `move_nodes` is; a shape with its own transform, a component and a Power Brush shape refused (several shapes: lifted 2026-11-25 and 2026-11-26).** Each choice with its reason: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Moved and condensed on 2026-12-04"). *Reason for all:* the user's answers, one question at a time.

### 2026-11-09 to 2026-11-18: components (P2.7; listener 0.130–0.187 / server 0.50–0.74)

Merged on 2026-11-20 from four entries: placing components (2026-11-17), a target that is not empty and `remove_component` (both 2026-11-18), components against their source (2026-11-09). Each in full, with its reasons and evidence: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md). Facts: [topics/reading.md](topics/reading.md); limits: [WHAT-WORKS.md](WHAT-WORKS.md).
- **Placing (`add_component`):** FontLab's recipe build at whole-unit offsets; one component or a `components` list; soft limit 30, with the person's approval above it; the width read before, written back and confirmed; underscore names refused in a list; the font in front is used.
- **A target with content:** the same tool, through a temporary layer (`placement`); the target needs exactly one layer, the active one, or the call is refused before any change; a failure partway restores the glyph fully. A Power Brush shape flattened in later use reopens this (F1).
- **Anchors and guides (the user's choice, 2026-12-23, listener 0.283):** the glyph's own stay as they are; the source's anchors are never copied, in any case. *Reason:* FontLab's build brings them in some cases only and unmoved by the offset (3409, 3411, 3431). It replaces the refusal of 0.277, made because the build deletes the glyph's own (3366). The reply field `source_anchors_left_out`, and `placement` "temporary layer" for an empty glyph that holds anchors or guides: agent's choice, autonomous mode, not yet reviewed.
- **Removing (`remove_component`):** by index, with the source and offset expected there; any mismatch refuses the whole call; the call is `layer.removeShape(component, False)`; a list runs from the highest index down, with no size limit; an auto layer that is on, or a Power Brush shape, is refused.
- **A composite read behind its source is `unverified`,** with both boxes and an instruction to tell the person; the in-step checks cover plain offsets only.
- *Reason for all:* the user's answers, one question at a time.

### 2026-11-15: `move_nodes`, the first edit tool (listener 0.153–0.154 / server 0.63–0.65)

Condensed on 2026-11-17 from three entries; full text: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md).
- **Each move gives `from` and `to`; a `from` that differs from the node refuses the whole call.** *Reason:* a stale read becomes a refusal, not a wrong edit.
- **No automatic restore when the re-read differs;** the font is marked whenever its outline changed. *Reason:* a restore is an untested second write; the person decides.
- **One plain shape only, for now.** *Reason:* only that was probed; each shape may carry its own transform.
- **`verified` means the re-read nodes match; the sidebearings are computed from them and FontLab's advance width; FontLab's own values are shown apart, with one plain note for the person when they lag. No refresh call** (0.154 / 0.64). *Reason:* FontLab's sidebearings and ink box lag after an API node move and nothing tried refreshes them (MN 1001–1015).
- **No `display_note`; `undo_note` wherever the outline changed, told once per conversation** (server 0.65). *Reason:* `display_note` gave repaint steps, against the decision of 2026-11-13; Edit > Undo lists a tool move but left the nodes moved (1023).
- *Reason for all:* the user's answers and approvals.

## Kerning

### 2026-12-26: possibly forgotten kerning, `find_forgotten_kerning` (server 0.193; FK 4407–4411)

- **The missed list of 2026-12-12 as a read-only tool of its own, and a second list, new: accented letters that lack their base letter's kerning, with the base letter's group.** The user's approval of the proposal. *Reason:* pair by pair, Arial's accented letters gave over 180 flags; adding a letter to a group gives it all pairs at once.
- **The list of inconsistent values is not built.** Part of the proposal. *Reason:* it found 15 % of the values changed on purpose.
- **One look-alike is enough; largest value first; an entry of 0 is left out** (the first settles the question left open on 2026-12-12). Part of the proposal. *Reason:* measured on 59 families ([topics/spacing.md](topics/spacing.md) §11); FontLab keeps a typed 0 (4228).
- **Agent's choices, autonomous mode, not yet reviewed:** accented letters lacking the same pairs share one entry (322 sides in Arial, 29 entries; the proposal had one line per letter and side); every accented letter of the font whose base letter is named is compared, not only named ones; letters with a horn are left out; `first_flag` pages both lists together.

### 2026-12-16: the kerning research scripts are kept in the repository

- **The research scripts are kept in [scripts/kerning-research/](../scripts/kerning-research/README.md), outside the tool and its tests; their outputs, which hold font data, are never committed.** *Reason:* the user's choice ("Yes, copy them"), so the research can be repeated and later kerning work can start from it.

### 2026-12-16: values quoted as test evidence may stay in the documents

- **A few kerning values from a font whose licence is not checked may be quoted in documents and test records; whole kerning tables from such fonts stay out of the repository, and the 2026-12-12 rule on shipped values stands.** *Reason:* the user's choice ("keep them"), on the agent's recommendation: records compared with FontLab cannot be checked without their numbers, and earlier records quote values the same way.

### 2026-12-16: the kerning suggestion rests on the smallest gaps (server 0.126)

- **`measure_pair_spacing` suggests the references' mean kerning plus a quarter of the difference between their mean smallest gap without kerning and the pair's own; the depth-limited mean stays as a measurement.** *Reason:* the user's choice (design (a): replace the basis, not add a second value). On font files the old rule missed designers' kerning on kerned pairs by about twice as much, and a quarter of the smallest-gap difference was the best rule tested that needs no shipped data ([topics/kerning-research.md](topics/kerning-research.md)).
- **A colliding suggestion is still reported, not moved (the 0.118 choice stands), with no minimum-gap floor.** *Reason:* accepted with the design; a floor at the designers' 5th percentile would have set far more than Myriad Pro's designer did on `T`, `V`, `Y` + `idieresis`.

### 2026-12-16: a kerning read asks above 750 pairs (server 0.125)

- **`get_kerning` asks the person above 750 pairs in one call (250 until server 0.124). Writing and removing kerning, reading kerning groups and changing their members still ask above 250.** *Reason:* the user's choice ("Yes, 750"), from an estimate of reply size (750 pairs about 20,000 tokens, from sample entries, not a real reply); the other limits stay, the write ones because there the question protects the font.

### 2026-12-15: a glyph already in a kerning group on the same side (research listener 0.247; 2938–2957)

- **A tool that puts glyphs into a kerning group refuses a glyph that is already in another kerning group on the same side, naming the glyph and its group, unless the caller says `move` (out of the old group) or `keep` (in both).** *Reason:* the user's choice ("Refuse unless told"), after FontLab's own Classes panel asked Cancel / Keep / Move for such a glyph (2956), while the API assignment kept it in both groups silently (2949); FontLab then applied the newer group to it (2952, 2954; one run). Not chosen: always move (FontLab's default button); refuse with no keep option.
- **Two tools: `create_kerning_group` (name, side, glyphs) and `change_kerning_group_members` (group, add, remove), each with `existing`.** *Reason:* the user's choice ("Two tools"): it matches how a designer asks, a forgotten member cannot be dropped by accident, and a new group always names its side. Not chosen: one tool replacing the whole member list; one tool that creates a group a typo names.
- **A `move` or a removal may take a kerning group's last member: the group stays, empty, with its kerning, and the reply names it (the user's choice, 2026-12-24, listener 0.315 / server 0.166; KE 3780–3793, KL 3794–3801).** *Reason:* FontLab's own Move does the same (2959), and the refusal left no way to move a last member. It replaces the agent's refusal of 2026-12-15 ([archive](archive/DECISIONS-ARCHIVE.md)). The agent asks whether to keep or remove such a group.
- **A `move` out of a Kerning both group for a left or right group stays refused.** *Agent's choice, autonomous mode, not yet reviewed.* *Reason:* the glyph would lose its class on the other side too, and FontLab's GUI was not seen doing it.

### 2026-12-14: likely and unlikely collisions (research R6 2902–2905)

- **An agent tells likely trouble from unlikely trouble, language by language: pairs such as `Q:j`, `Q:J`, `Q:f`, `q:j` may collide by their nature but hardly occur in English; French, German, Spanish, Italian and the other Latin-script languages are judged each on its own.** *Reason:* the user's words.
- **That knowledge comes from built-in letter-pair tables and the agent's judgment together (C): the tables give a repeatable order; the agent adds what they cannot know (ligatures in the font, names and acronyms, text set in capitals).** *Reason:* the user's choice, research first: R6 put 40 of Gabriola's 47 English-common flags beyond depth rank 50 ([topics/spacing.md](topics/spacing.md) §10).
- **The tables may ship: counts only, with the list of the 24 public-domain books and the script that recounts them.** *Reason:* the user's choice (option 1): every author died by 1955, so the books are public domain in the EU and the US; counts are facts about a text (the agent's reading, not legal advice); the licence rule of 2026-12-12 is met.
- **Two tiers per language, common (at least 1 in 10,000 letter pairs) and uncommon; each flag carries its frequency per language; flags common in any of the font's languages come first, then the rest, each by depth.** *Reason:* the user's choice (B): the common line held when the sample grew, the rare/unseen line did not (R6b 2905).
- **The languages: those the person names; otherwise those whose marker letters the font has (German ß ä ö ü, French é è ê ç œ, Spanish ñ ¿ ¡ á í ó ú, Italian ì ò; English with A–Z), found in the scan's own text read; the reply says how they were chosen, the agent confirms once, and languages the font covers without a table are named.** *Reason:* the user's choice (D): the font shows the designer's intent at almost no cost.
- **A clash the person marks as intended is stored in the font itself, through FontLab's API; the scan leaves such clashes out and counts them.** *Reason:* the user's choice (A), so the mark travels with the font, chosen knowing it cannot yet be tested here.
- **Marking a clash as intended is a tool of its own (`mark_intended_collisions`, with `remove`); the scan only reads the marks.** *Reason:* the user's choice (B): the scan stays a read, the write gets its own reply, change mark and save reminder, as the kerning tools do.
- **The marks live in `flPackage.packageLib` under one Glyphbridge key, as a text the listener writes and reads back; the font is marked changed through a glyph of a marked pair; font-wide, and refused on a font with several masters until run there (decision B; opened 2026-12-23, MK 3317–3332).** *Reason:* agent's choice, autonomous mode, not yet reviewed: SR2 2911–2915 (a dict copy assigned back whole reads back, the legacy `lib` does not show it, the write alone leaves `isChanged` false); text values were the only ones tried.
- **The scan says that the marks cover every master, and gives the overlap of each pair it leaves out on the master it read (the user's choice, 2026-12-24, server 0.165).** *Reason:* a clash accepted on one master may be a fault on another, and the reply gave only the pair's name.
- **Each flag carries one frequency per language (`likelihood_per_10000`) and `common_in`, not a nested tier per language.** *Reason:* agent's choice, autonomous mode, not yet reviewed: the same information at about 150 characters a flag instead of 400 (measured), and the 50-flag cap exists for token cost.
- Open: whether the mark survives File > Save and reopening (not testable on the founding PC, Demo mode).

### 2026-12-14: the collision list built first, `scan_kerning_collisions` (server 0.119; research R5 2890–2896, V119 2897–2901)

- **The collision list comes first, as a tool of its own, not a mode of `measure_pair_spacing`.** *Reason:* the user's choice, on the agent's recommendation that a mode would change what a single-pair reply means.
- **A pair is flagged at a smallest horizontal gap of 0 or less, the measure of `measure_pair_spacing`'s `collides`; flags are ordered by depth of overlap; `contact` says overlap, touch (a gap of 0) or reach past without touching.** *Reason:* agent's choice, autonomous mode, not yet reviewed: one measure in both tools; R5's touches at exactly 0 (Bahnschrift's `Y:Y`) are real meetings of outlines.
- **At most 300 glyphs a call.** *Reason:* agent's choice, autonomous mode, not yet reviewed: R5's times leave room below R2's estimate of 600 for a slow font.
- **The collision list's picture: every flag in a reply, drawn as a bare pair at its current kerning; a flag in context is drawn with `render_glyph_line` on request. The other two lists keep the 2026-12-12 wording (current and suggested kerning).** *Reason:* the user's choice (B) of 2026-12-14: 50 pairs in context do not fit one picture, a collision has no suggested value, and a picture of 10 of 50 left the rest to be judged from numbers; at 90 px Gabriola's `Q:J` clash was a few pixels wide (2897). Built in server 0.120 (V120 2916–2922).

### 2026-12-12: a kerning scan, the design (the collision list built, server 0.119, the missed list 0.193, the inconsistent not built; research R2 2864–2874, R2w 2875)

- **The first job is inspecting existing kerning: a scan flags pairs whose kerning disagrees with the designer's own look-alike pairs.** *Reason:* the user's choice (A) over learned values for named pairs (B) and kerning a font not yet kerned (C); R1 supports A best, and C has nothing to learn from.
- **Two lists, possibly missed and possibly inconsistent; each flag shows its look-alike pairs with their values and the value they suggest.** *Reason:* the user's choice; the person judges the evidence, not only the verdict.
- **The agent names the glyphs, A–Z and a–z by default; a set too large for one call is refused, saying how large a set fits.** *Reason:* the user's choice; R2 measured reading at 0.035–0.09 s per glyph and the scan itself under 0.1 s.
- **A scan reads without asking; its reply holds at most 50 flags per list, strongest first, with each list's total; more only after the person's yes.** *Reason:* the user's choice; the reads never reach the chat, so the token cost behind the 250-pair rule (2026-10-27; 750 for reads since 2026-12-16) lies in the reply. This changes goal 3 and a non-goal of [PROJECT.md](PROJECT.md) for scans.
- **Classes: each flag gives the value's source and both glyphs' classes and suggests a glyph : glyph value; where a class applies, the reply says the write creates an exception and that changing the class may be the better fix.** *Reason:* the user's choice; adding a glyph to a class is a write no tool does yet. *Checked 2026-12-16:* a tool now does, for kerning groups (`change_kerning_group_members`, server 0.123); this unbuilt design was not revisited.
- **Only kerned look-alikes are evidence, with agreement among them: an unkerned pair is flagged when a look-alike with nearly the same sides is kerned; a kerned pair is compared only with kerned look-alikes.** *Reason:* the user's choice after R2, replacing the same day's per-flag agreement over all look-alikes: unkerned look-alikes outvoted deliberate kerning in every font (Arial's `A:V −152` flagged for removal), and FontLab cannot tell a deliberate 0 from a forgotten pair; a wrong "add" flag costs the person a glance, a wrong "remove" flag their trust or the font.
- **Collisions are a third list: pairs whose outlines clash at the current kerning, found from FontLab's outlines; a suggestion that would make a clash is marked; a clash the person marks as intended is not raised again for that font.** *Reason:* the user's choice and words: detecting glyph clashes is one of the agent's primary goals, and a collision may be intentional (R4: Gabriola's `T:R`, and its swash `Q` under `j` and `f`).
- **Every flag comes with a picture: the pair in a short line of context, at its current and its suggested kerning, drawn from FontLab's outlines.** *Reason:* the user's choice; a designer judges by eye, and Gabriola's flags could not be judged from their numbers (R3). R4 drew such lines with Python's standard library in under 0.1 s; whether a tool's picture shows in the chat is open (a research build).
- Open: how many look-alikes a flag needs (R3: two or more drop the accented copies of kerned pairs, and the person judged all 22 of Arial's flags at one right); the inconsistent list's low power; "kerned" as any value other than 0. Facts: [topics/spacing.md](topics/spacing.md) §7.

### 2026-12-12: the person's kerning principles (design input for the kerning tools)

- **Kerning aims at a reading experience like calm, smooth water. The designer respects each glyph's perceived presence and its center of gravity (from surface area, emphasis or visual activity) and keeps that center even and consistent; collisions and unusual spacing may be intentional. Values are precise whole units (8, 9, 11, 12), never rounded to tens. A designer judges by eye, by intuition and instinct, not from numbers alone.** *Reason:* the user's words; the kerning tools are to become powerful and useful for typeface designers, and these are the measures they serve.
- **Agents may learn from many fonts to improve kerning judgment, as research; values learnt from fonts whose licences are not checked do not ship with Glyphbridge.** *Reason:* the user's note; licences of commercial fonts may forbid shipping what is derived from them (the agent's caution, not contradicted).

### 2026-12-12: the direction for kerning work; suggestions only with the person's permission

- **AI agents are to take on the tedious kerning work between every possible glyph pair, inspect existing kerning and comment on it, and catch kerning a tired human inspector missed; their suggestions are to be consistent with the decisions human designers made; the aim is the most beautiful font possible.** *Reason:* the user's words. First research: R1 ([topics/spacing.md](topics/spacing.md) §6).
- **A tool may make suggestions, a judgment labelled as computed rather than FontLab's own; an agent applies one only after the person's permission.** *Reason:* the user's choice, which settles the conflict with the design rule that a reply says only what FontLab confirms.

### 2026-12-12: measuring pairs and suggesting kerning, `measure_pair_spacing` (server 0.114–0.116)

- **A read-only tool computes a pair's horizontal gaps from FontLab's outlines, sidebearings and kerning, and suggests a kerning value; the target comes from named reference pairs, the pair's own glyphs as a stated fallback.** *Reason:* the user's choices, one question at a time. What the suggestion rests on since server 0.126: the entry of 2026-12-16; the depth (12.5 % of the em) now only sets `mean_limited_gap`.
- **Allowed on several masters from the start, an exception to decision B** (the user's choice): it reads only through two routes run live on two masters.
- Full text: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md); facts: [topics/spacing.md](topics/spacing.md).

### 2026-11-20: renaming and removing kerning groups (research listener 0.199, GE0–GK 1499–1545; built listener 0.200 / server 0.82)

Condensed on 2026-11-24; full text: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Merged and condensed on 2026-11-24").
- **Two tools, `rename_kerning_group` and `remove_kerning_group`, one group per call. A removal requires `pairs`, `"keep"` or `"delete"`, with no default, and asks Yes/No in FontLab (default No); a rename asks nothing.** *Reason:* removing differs from renaming; keep and delete change kerning a lot in opposite directions (GE 1518, 1520); a removed group cannot be brought back, a rename is undone by renaming back.
- **A new name that is also a glyph's name is allowed, with a note (`same_name_glyph`); one that is any group's or class's name is refused.** *Reason:* FontLab names classes after a member, and the kerning tools mark a class side with `@`.
- **After a change: the mark, one panel refresh (`notifyPackageContentUpdated`) and a check that FontLab caught up (`fontlab_caught_up`).** *Reason:* without the refresh FontLab's panels and the glyphs' group ids lag until a font switch (GE 1512–1516).
- *Reason for the rest:* the user's choices, one question at a time.

### 2026-11-20: class kerning in `set_kerning` and `remove_kerning` (research listener 0.193, CW 1409–1417; built listener 0.194 / server 0.78)

Condensed on 2026-11-24; full text: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Merged and condensed on 2026-11-24").
- **The two tools are extended; no new tools. A side written `@name` is a kerning group,** confirmed by both of FontLab's sources and standing on a side that fits, else the request is refused before any write. *Reason:* a class entry is the same call with a different key (CW); `@` cannot occur in a glyph name.
- **The 250 approval counts entries; a class pair is verified by its exact entry and one sample glyph pair; a glyph side named like a group is written as the glyph, with a note; class values are whole units, as glyph values are.**
- *Reason for the rest:* the user's answers, one question at a time.

### 2026-11-19: removing kerning pairs, `remove_kerning` (research listener 0.191, KD 1380–1390, KDC 1391–1397; built listener 0.192 / server 0.76)

Condensed on 2026-11-24; full text: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Merged and condensed on 2026-11-24").
- **A tool of its own; `set_kerning` stays unchanged.** *Reason:* removing is a different act from setting a value; a separate name keeps an agent from removing a pair by passing 0.
- **It follows `set_kerning`'s rules:** approval above 250 pairs (`confirmed_large_write`), a stop at the first removal that cannot be confirmed, and the mark and panel refresh after a change. **A pair with no entry gets a note, not an error; removing an exception over a class reports the class value that applies again** (`class_value_applies`, KDC 1395–1397).
- **Only the re-read counts, never the return value of FontLab's call.** *Reason:* defect B; the return value follows the form, not the outcome (1387, 1390).
- *Reason for the rest:* the user's answers, one question at a time.

### 2026-11-19: kerning group membership, `get_kerning_groups` (P1.6; research listener 0.188–0.189; built listener 0.190 / server 0.75)

Condensed on 2026-11-24; full text: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Merged and condensed on 2026-11-24").
- **A read tool of its own; the side comes from the modern `items()` (route C); every read is cross-checked with `getAllGroups()`, and a group whose sources disagree is reported with both versions, never settled by the tool.** *Reason:* one modern call gives name, members and side (KG 1373–1375); `get_kerning` stays as it is.
- **Every group may be listed, above 250 groups only after the person's approval; the list includes members; an unknown name is an error for that name only.**
- **Kerning groups only. Glyphbridge must eventually work with OpenType classes too, through a tool of their own** ([ROADMAP.md](ROADMAP.md) P1.7).
- *Reason for the rest:* the user's answers, one question at a time.

### 2026-10-27: kerning (v11 session)

- **Read only the pairs a task needs, never the whole kerning table or font.** *Reason:* token cost.
- **There are no hard limits. Since 2026-12-16 a read of kerning pairs asks above 750 (the entry of that date); what else counted against 250 still does.** Above a limit the agent warns the person, says how many and why, asks, and repeats the call with the confirmation only after a yes. The wording of 2026-10-27: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md).

## Visual identity

### 2026-12-13: Glyphbridge visual identity

- **Use deep teal `#146B68` as the primary brand color and document the current mark in [icons/LOGO.md](../icons/LOGO.md).** *Reason:* the color expresses Glyphbridge’s reliable connection between AI agents and FontLab, and its focus on verified results; the existing logo uses teal side panels around its black-and-white `gb` mark.

## Repository and documents

### 2026-12-27: release v0.11.0 without a check in a second AI app

- **v0.11.0 goes out with the new tools run as scripts and through Claude Code only; the check in a second AI app is deferred, and the release notes and the root README say where they were tried.** The user's choice; no reason was given. *Reason for releasing now* (the agent's advice, accepted): in v0.10.0 Undo in the Font window could delete work the tools added.

### 2026-11-19, 2026-11-20 and 2026-12-12: exceptions to the rule against personal data

Merged on 2026-11-24; each entry in full: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Merged and condensed on 2026-11-24").
The rule against personal data in live files ([AGENTS.md](../AGENTS.md)) has three exceptions: **the author's name as the copyright holder in the LICENSE file** (2026-11-19), **the repository's own GitHub address**, which contains the owner's account name, where install instructions or links need it, today the root README (2026-11-20), and **web addresses on the author's own domain in the LICENSE file** (identity, contact, installation and donation pages; 2026-12-12). Nothing else personal goes there or anywhere else (no e-mail address, user name or path). *Reason:* a license needs a named copyright holder (the user's choice before adding LICENSE); a public repository cannot be installed or linked without its address; a licence copy in a downloaded archive is never updated, so its addresses must be ones the author can repoint (the user filled them on 2026-12-12).

### 2026-12-07: the root README speaks to end users only

- **The root README holds only what concerns the person using Glyphbridge: what it can do, a "Known limits" section, installation and starting the listener. How it was tested (Demo mode, FontLab versions), tool names and developer steps (the macOS link for Claude Code's `.mcp.json`) stay in the developer documents.** *Reason:* the user's choice on 2026-12-07, which removed six such statements; the details remain in [RUNBOOK.md](RUNBOOK.md), [topics/refusals.md](topics/refusals.md) and [WHAT-WORKS.md](WHAT-WORKS.md).

### 2026-12-03: a shared file name is written with its path in link text

- **Where several files share a name (seven README.md files), link text names the file by its path from the repository root, `/README.md` for the root one; the rule is in MARKDOWN-MAP.md's header.** *Reason:* an agent read the budget of `mental-model/README.md` (700) as the root README's (1,100) and told the user twice that the root README was over budget ([LESSONS.md](LESSONS.md), "Budgets"). The archive keeps its old link texts.

### 2026-12-03: the Windows and Mac forks merged; the Mac visit's builds are named "Mac fork"

- **A bare version number means the Windows line; the Mac visit's builds are written "Mac fork 0.223", "Mac fork 0.224" and "Mac fork server 0.100". Commit and push before working on another computer.** The merge itself: [CHANGELOG.md](CHANGELOG.md) 0.226; the entry in full: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Moved and condensed on 2026-12-04"). *Reason:* both forks had built different code under the same numbers.

### 2026-11-24: refusals tracked in one register

- **Every case a tool refuses, or no tool supports yet, is listed in [topics/refusals.md](topics/refusals.md), with what would lift it. When a case becomes possible in one tool, the agent proposes lifting it in every other tool that refuses it, or says why not ([AGENTS.md](../AGENTS.md)). A shared table in the code of what each edit tool accepts, with a stub test of every tool against every case, was built with the add-contour tool (`_EDIT_ACCEPTS`, listener 0.207).** *Reason:* the user's choice; the add-contour tool is the third edit tool to refuse the same cases, and a lifted case was remembered nowhere.

### 2026-11-20: version history lives in WHAT-WORKS.md and CHANGELOG.md

- **Goals, scope, architecture and the map describe the current state; which version brought what is recorded in [WHAT-WORKS.md](WHAT-WORKS.md)'s version table and [CHANGELOG.md](CHANGELOG.md), and moves into the archive are recorded in the archive files themselves.** *Reason:* release-by-release text in PROJECT.md, ARCHITECTURE.md and MARKDOWN-MAP.md grew with every build and pushed them toward their budgets; the user approved removing it from each (2026-11-20). **Since 2026-12-24** (the user's choice) the table's rows for listener 0.104 to 0.224 are in the [archive](archive/WHAT-WORKS-and-others-full-texts-2026-12-23.md): they matter only for a listener older than 0.225.

### 2026-11-19: Glyphbridge Community Source-Available License

- **Custom source-available terms, not an OSI license: free for individuals, schools, non-profits and organizations of fewer than 10 people; larger organizations need a separate license; Glyphbridge itself cannot be sold; forks may be shared under the unchanged license.** Text: [LICENSE](../LICENSE); the entry in full: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Moved and condensed on 2026-12-04"). *Reason:* the user's access and sharing goals.

### 2026-11-12: watch points hold the open question only

- **An entry in [WATCH-POINTS.md](WATCH-POINTS.md) holds what is open and what would settle it; the evidence lives in the topic file it links to.** *Reason:* the user's choice over a seventh raise: the file had grown by collecting the story of each run. Nothing is cut; evidence moves, word for word where the topic file lacks it.

### 2026-11-01: code comments and tool docstrings

- **MCP tool docstrings are the agents' tool descriptions, so a tidy-up leaves them as they are. `#` comments stay next to the code they protect**; only references to session and test numbers shrink to the fact. *Reason:* about 11,000 words of history sat at the top of the two scripts; that tidy-up is archived.
