# Decisions

Active decisions only, grouped by theme, newest first within each theme. Each entry gives the date, the decision and the reason. Other files cite an entry by its date, so every entry keeps its date in its heading, and a merged entry keeps all of its dates. Superseded or no longer relevant entries, and the full text of merged or condensed ones, move to [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md). Where the chat-era record gives no exact day, the entry says so.

**Budget changes are not recorded here** (the user's choice of 2026-11-20, unlike HOW-TO-GET-ORGANIZED.md): each one, with its date and reason, goes to "Budget history" in [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md); current values are in [MARKDOWN-MAP.md](MARKDOWN-MAP.md). *Reason:* a budget's history is not an active decision, and its rules are in [AGENTS.md](../AGENTS.md).

**Themes:** [Principles and working rules](#principles-and-working-rules) · [Talking to the person](#talking-to-the-person) · [Fonts](#fonts) · [Glyphs](#glyphs) · [Kerning](#kerning) · [Visual identity](#visual-identity) · [Repository and documents](#repository-and-documents)

## Principles and working rules

### 2026-12-16: each computer's facts stay in its own file

- **A computer's own facts (FontLab version, Demo mode, test files) live in `local/LOCAL-MACHINE.md`, in a folder git ignores, and agents follow that file (an agent that finds none creates it empty, and asks when a task first needs a fact). CURRENT-STATUS.md (Environment) is the record of the founding PC.** *Reason:* a fork's agent must not take the founding developer's PC for its own.

### 2026-12-08: the installer (installer v1.0; ROADMAP P8)

- **One standard-library Python script, `install.py`, for Windows and macOS; it keeps one row per config file, and each Yes/No question names every app that reads that file.** *Reason:* the user's choice of one general mechanism over a script per system and a rule per app; adding an app is one row.
- **Grok Build gets two rows: its terminal (`~/.grok/config.toml`) and its desktop app, which shares `~/.cursor/mcp.json` with Cursor.** *Reason:* the user's choice ("Yes, both rows"); designers will mostly use the desktop app, and writing Cursor's file under a question that named only Grok would change an app the person did not choose. *Checked 2026-12-16 (GB 2995–2998):* the desktop app is `Cursor.exe` under the name Grok Build and read `~/.cursor/mcp.json`, not `~/.grok/config.toml`; the two-row design stands.
- **A user's download holds only what runs: `export-ignore` leaves the developer documents, tests and agent files out of GitHub's archives; a clone keeps everything.** *Reason:* the user's choice; the agent files would steer a user's agent into developer procedures. Not chosen: copying the runtime files to a separate install folder.
- **The root README's budget was raised to fit the installer** ([archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md), budget changes, 2026-12-08). *Reason:* the user's choice over moving the steps by hand to a linked file.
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

- **While FontLab runs in Demo mode, the agent tells the user before any live research starts whether it strictly needs a File > Save stage. When it does not, the agent says so, and that the research should then be completable on this PC. Research that needs a save waits for the user's choice** (for example, a PC with a fully functional FontLab). *Reason:* the user's rule. FontLab's Demo mode does everything except save files, and the project may later continue on a PC where FontLab is fully functional. This narrows "save tests are a preference, not a rule" (2026-11-04) on such a PC, it does not replace it.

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
- **PostScript names come from the font package** (design C, listener 0.118 / server 0.41): the values FontLab's Font Info shows; no name is reported as "not set", since whether FontLab derived it or a person typed it cannot be read. *Reason:* tests 291–300 found no such marker, and showed the legacy `font.info` disagreeing with Font Info (298).

### 2026-11-03: several open fonts

- **`get_kerning` with several fonts open** (listener 0.112 / server 0.37, tests 265–268): it uses the current package only when its `path` is not empty and equals the current font's path, and otherwise refuses with the reason. *Supersedes* "kerning reads need exactly one open font" (2026-11-01, archived). *Reason:* the user approved it after T5 (262–264) showed that both views follow the font window in front and that `path` tells the fonts apart.
- **Goal: every operation works with 2, 3 or more fonts open, without confusion.** Closing the other fonts is the last resort, only where it is the only way to a goal. Then the tool tells the person to close them, and why: a limitation of how FontLab is built, shown by research, which Glyphbridge cannot work around. Until research has shown that, the message says the case is not supported yet. *Reason:* the user's choice, within the design rule of honest messages ([PROJECT.md](PROJECT.md)).

### October 2026: v8 session (exact day not recorded)

- **Tests with glyphs above about 150 nodes go to the very end** (the LAST block). *Reason:* they are costly in tokens and time.

### October 2026: server v0.18 (exact day not recorded)

- **Save policy.** No Glyphbridge tool ever saves the font, and none may be built that does; saving is the person's duty. After a package of changes the agent shows **one** bold reminder in chat, through `finish_changes`: never one per step, and never as a FontLab dialog. *Reason:* the user wants full control over what is kept.

### Standing design choices (from the start; exact dates not recorded)

- **The project builds its own bridge** instead of a third-party FontLab MCP server. *Reason:* that server reported false successes. This leads to the design rule in [PROJECT.md](PROJECT.md).
- **Width and Unicode writes are not confirmation-gated; delete is** (a Yes/No dialog in FontLab), as are removing a kerning group and removing contours (2026-11-20, 2026-11-25). *Reason:* the first two are reversible.

## Talking to the person

### 2026-12-15: where the pictures are in ChatGPT Desktop (server 0.121; CG 2926–2935)

- **Both picture tools share one sentence: show the picture in the answer; if the app keeps it only in the tool result, say so and tell the person to open it; never claim it is in the answer when it is not (server 0.121).** *Reason:* the user's "Yes. Build v0.121 as described." after ChatGPT kept the picture in a folded card and once said it was shown (2933, 2934).
- **B, built in server 0.122 (2936); A dropped (the user's choice of 2026-12-15: no README note, the README's ChatGPT text unchanged).** The choice after 2935, both A and B: A, a note in the root README for ChatGPT users that the pictures sit in the folded tool card; B, the picture sentence moved to a short `picture_note` field at the top of the two tools' replies (server 0.122, built after the exact phrase). *Reason:* the user's choice after 2935, where ChatGPT ignored 0.121's sentence; A helps now, B is a cheap experiment.

### 2026-11-30 and 2026-12-03: on macOS, warn that FontLab's question can stay behind the AI app (Mac fork server 0.100, in 0.102)

- **On macOS, the tools that ask a Yes/No question in FontLab tell the agent to warn the person beforehand, and the unanswered reply repeats it (option A).** *Reason:* the user's choice ("option A will be enough") after 3029 and 3057. Not chosen: bringing the question or FontLab to the front (unresearched, may not be possible, would interrupt typing) and a README note alone. The root README's macOS steps held such a note too; it was removed on 2026-12-03 (the user's choice: the README is for installation, and the agent warns).

### 2026-11-21 and 2026-11-24: speak only about real issues; the `.notdef` notice (built, listener 0.203 / server 0.83–0.84)

Merged on 2026-11-24; each entry in full: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Merged and condensed on 2026-11-24").
- **Glyphbridge raises only what stands in the way of the person's progress, at the moment it matters; chores are never pushed.** *Reason:* the user's goal of 2026-11-24: guidance only when issues show up, no chores unless needed to make progress.
- **No read tool shows a `.notdef` dialog** (`get_current_font`, `get_glyph_outline(".notdef")`, `check_notdef`). *Reason:* the user's choice (2026-11-21): the dialog blocked FontLab and the call, repeated the chat, and made agents avoid `get_current_font`.
- **What is raised depends on the font's state, not the person's skill:** a missing `.notdef` always, clearly; an empty one only in a mature font, as a likely oversight. Each reaches the person once per font, through the chat (the agent's instruction) and one line in FontLab's OUTPUT panel, the place for Glyphbridge warnings (2026-11-13). An empty `.notdef` in a font still in progress (not mature, or maturity unknown) is not raised: the automatic checks tell the agent to say nothing, nothing is noted in FontLab, and `create_font` does not mention it. **Mature:** the font has all 26 uppercase and 26 lowercase English letters (by Unicode, U+0041–005A and U+0061–007A) and at least one of them is drawn (a node or a component on its modern layer). *Reason:* the user's choices; maturity over kerning (a monospaced font may be finished without it) and a glyph count (placeholders); the drawn check stops at the first drawn letter and runs only when `.notdef` is empty.
- **`check_notdef` answers about an empty `.notdef` only when the person asked;** an agent that calls it on its own says nothing about one in a font in progress. *Reason:* a question deserves an answer; an unasked check is still a chore.
- **The agent adapts the explanation:** by default one sentence and an offer to say more; none for a person who shows font-production experience; an empty `.notdef` is never presented as an error. *Reason:* the user's choice; no skill profile is stored.
- **The one `.notdef` dialog kept: deleting it.** `delete_glyph(".notdef")` gets its own confirmation text (every font needs it as glyph 0), default No. *Reason:* the person is at a decision point in FontLab already.
- **"Already noted" is remembered per font by its package `fgId`, not its file path.** *Reason:* all unsaved fonts shared one slot, and the agent was then told a notice had been shown for a font that never had one (found 2026-11-21).
- **`GLYPHBRIDGE_NOTDEF_WARN=0` switches the automatic checks off; it is a setting for scripts and automation,** documented in [topics/server-and-endpoints.md](topics/server-and-endpoints.md) only; `check_notdef` still answers on request. *Reason:* the user's choice (a line in the root README was too insignificant); with fonts in progress left alone, designers have nothing to switch off.
- Open: whether a missing `.notdef` is a real issue depends on what FontLab's export does without one (not seen live; an export is probably blocked in Demo mode).

### 2026-11-26: fonts of the same name in the change reports (server 0.96–0.97)

- **When two or more fonts with changes share a name, every report row or entry of theirs carries `same_name`, the times of its first and last change, and `in_front`; `fonts_changed` lists one object per font (Option 2).** *Reason:* the user's choices after AG2 (1931) and 1935–1944 (1942, 1944): two unsaved fonts are both called "Unnamed Regular", and a list of names merged them. Whether a font not in front is still open is not checked. Run live 1935–1944 and FC 1945–1951.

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

### 2026-11-21: dialogs and AI apps' time limits (research TO, TO2, SC, CD 1577–1598; built, listener 0.203 / server 0.83)

Condensed on 2026-12-14; the merged text in full: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Condensed on 2026-12-14"), each original entry there too ("Merged and condensed on 2026-11-24").
- **A Glyphbridge dialog closes by itself after 45 s, counted as no answer; its default button counts down; the reply says nothing changed and the agent asks before trying again; the server waits 55 s; the change count behind the save reminder lives in the listener, per font.** *Reason:* the user's choices, so that no call outlasts the shortest AI app's limit (60 s).

### 2026-11-13: notes for the person (listener 0.147 / server 0.61)

- **No GUI-repaint chores for the person.** Where FontLab's display lags behind an API write, the person gets one plain sentence (what they see, that it is only a display delay, where the real value shows), never a sequence of dialog steps to force a repaint. *Reason:* the user's UX rule; 921 and 922 found no single step.
- **The agent points the person to FontLab's OUTPUT panel once per conversation.** *Reason:* the user's choice; a person who never opens it misses its warnings.

## Fonts

### 2026-12-17: `get_current_font` counts glyphs from the font package with one font open (listener 0.251)

- **`glyph_count` is `flPackage.glyphsCount` when exactly one font is open, otherwise the legacy count, and the reply names which.** *Reason:* agent's choice, autonomous mode, not yet reviewed: the live runs cover only one font open (3107–3115).

### 2026-11-27 and 2026-11-28: fonts with several masters (research MM 2046–2062, MR–MR9 2070–2148; first build listener 0.224 / server 0.100, run live MM2 2149–2184)

Facts: [topics/masters.md](topics/masters.md). Condensed on 2026-12-07; full text: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Tidied on 2026-12-07").

**Which master**
- **B as the base: a write goes to the current master, and the reply names it. A tool not yet seen on a font with two masters refuses on such a font until a run has shown what it does.** *Reason:* MM saw five write tools change only the current master; FontLab stays the oracle for the rest.
- **Masters by name (choice d): tools address a master by name, by default FontLab's current master; glyph layers are looked up by that name, not `activeLayer`, and kerning uses that master's own table.** *Reason:* selecting a glyph without the current master's layer moved FontLab's current master while other glyphs kept theirs, so glyph and kerning tools would have written different masters (2085–2088).
- **Refined 2026-11-28 (the build approval): reads look a master's layer up by name and change nothing; a write to the current master first makes its layer the glyph's active one (`flLayer.setActive()`).** *Reason:* some calls act on the active layer only (`flGlyph.setSB`); layers added through the API need a sync at once (MR7–MR9).
- **Goal: writes to chosen masters, and structural edits (contours, components) on every master at once; researched first.** *Reason:* a contour added to one master breaks interpolation (2059).

**Telling the person**
- **The agent tells the person once per conversation per font which master it works on, again when the current master changes between calls, and always when FontLab carries a write to another master; the facts stay in every reply (choice b).** *Reason:* speak when it matters (2026-11-21); FontLab carried a width to an empty master layer (2056).
- **Refined 2026-11-28, after MM2 (choices b and i): a write is refused once, with nothing changed, while FontLab's current master has not been named to the agent for that font: when it changed since the last call (b), and when none has been named yet in this server process (i). The agent tells the person, then repeats the call.** *Reason:* the person heard of a change of master only after the write that met it (2182); the cost is one extra call after a switch.
- **Refined 2026-12-07 (after DU 2697–2714): `delete_glyph` and `set_glyph_unicode` stay without the master check and without a refusal.** *Reason:* neither writes to a particular master; one run each left the other glyphs read unchanged ([topics/masters.md](topics/masters.md) §12).

**The `master` parameter**
- **Refined 2026-12-05 (the build approval of listener 0.233 / server 0.105): (1) one mechanism: the named master replaces the current one where the layer is chosen; (2) ten tools: the six glyph writes that run on two masters, `get_glyph_outline`, `get_glyph_width`, `get_kerning` and glyph : glyph `set_kerning`; (3) no master check when a master is named; (4) a font with one master accepts its own name; (5) a failure about the master is reported, not blocked.** *Reason:* one mechanism reuses every route's checks; the person's request already names the master; a block would keep state for a case never seen.
- **Refined 2026-12-07 (after V108): a write with `master` makes no layer switch. It writes to the named master's layer directly; `set_glyph_sidebearings` moves the outline by one layer transform, then the width, from the box of the nodes, not `inkBox()`. A write that still moves FontLab's master refuses on such a glyph instead.** *Reason:* the switch itself moved FontLab's master (2559, 2590c); a refusal would block the commonest request, the glyph the person is looking at; `inkBox()` lags after a node edit (2473).
- **Built 2026-12-07 (the agent's choices in autonomous mode, confirmed by the user that day):** (a) on a master that is not current `set_glyph_sidebearings` takes layers of plain shapes with identity transforms only; (b) its shift and width are whole units, and the reply says `sidebearings_rounded` when that differs; (c) naming FontLab's current master behaves as no name; (d) a `master` parameter needs listener 0.239. *Reason:* (a) `applyTransform` on other shapes was never probed; (b) as the width and drawing tools write; (c) aligning to the current master cannot move it; (d) an older listener switches layers.

**Reading, sync and new glyphs**
- **Refined 2026-12-05 (the build approval of listener 0.234): on a font with several masters no legacy route stands in where the modern one gave no answer; with a master named, it may only on a font with exactly one master.** *Reason:* FontLab's legacy view can show another master (2074), so a fallback could read or write the wrong one under the right name.
- **Refined 2026-12-07 (option A; listener 0.236 / server 0.108): an outline read of a layer that is not the glyph's active one takes FontLab's horizontal values from that layer's own ink box and advance width; when the box disagrees with the nodes the read stays `unverified` with the lag note.** *Reason:* the user's choice over skipping the horizontal check there; that it applies also with no master named is the agent's choice, confirmed by the user.
- **Sync check (choice ii): the legacy node comparison is skipped, the font is marked after a verified edit, and the reply says the legacy check does not apply; the sync advice ("open the glyph, then any request") is corrected.** *Reason:* the legacy view showed another master (2074, 2076a), and `font.update()` lost nothing (2078, 2079).
- **A new glyph gets a layer for every master, as FontLab's Font > New Glyph does (choice a).** *Reason:* a missing layer refuses drawing (2062), risks the Add Component crash ([FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §9) and can split the current master (2085–2087).
- **Refined 2026-12-05 (after the MR10 repeat): whether layer counts leave out service layers such as `#instance` ([topics/masters.md](topics/masters.md) §9) is decided later, after a research run on a font with one master.** *Reason:* layers are looked up by name, so nothing built needs the answer.

- *Reason for all:* the user's answers, one question at a time.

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

### 2026-12-07: sidebearings from the nodes on plain shapes (listener 0.242 / server 0.111)

- **On a layer of plain shapes `set_glyph_sidebearings` works from the nodes, in whole units, on the current master too; every other layer keeps `setSB`, whose error now names the known cause and that a repeat set it.** *Reason:* the user's choice after MM4 found `setSB` writing a wrong width right after a node move. Not chosen: a second write in the same call (the glyph briefly wrong), compensating the values (rests on a model), a clearer error alone. Known leftover, all still on `setSB`: a glyph with a component beside its outline, Power Brush and transformed shapes, and quadratic (TrueType) outlines. Agent's choices, autonomous mode, confirmed by the user on 2026-12-07: an outline the nodes cannot decide goes to `setSB` instead of being refused; on plain shapes a negative total width is refused; the new error sentence, reworded for clarity at the user's request (listener 0.243).

### 2026-12-07: anchors and glyph guides follow a sidebearing change (listener 0.241 / server 0.110)

- **`set_glyph_sidebearings` moves the glyph's anchors and own guides with the outline, as a value typed into FontLab's sidebearing box does; font guides stay. No option to leave them behind, and no new reply field: the description says they are not re-read.** The agent's choice, autonomous mode, confirmed by the user on 2026-12-07. *Reason:* FontLab is the oracle (AN 2727, AN2 2737); leaving anchors behind misplaces attached accents. The user had approved the test probe, not this fix.

### 2026-12-07: the Power Brush issue is told by the root README alone (server 0.107)

- **The root README's "Known issue: Power Brush glyphs" (since 2026-12-07 an item of its "Known limits" section) tells the person, in calm words with the same facts and unknowns; no tool asks the agent to raise it in chat.** *Reason:* the user's choice: the notice in chat read as needlessly alarming to end users, and was given in every font, also where it could not apply. *Supersedes* the second bullet of 2026-12-05 (archived).

### 2026-12-05: the display refresh is back; the Power Brush risk is accepted (listener 0.232 / server 0.104)

- **`create_glyph`, `delete_glyph`, `set_glyph_unicode` and the legacy width route call `font.update()` again, skipped only while a changed glyph may be unsynced (the guard of 0.87). The Power Brush risk is accepted.** *Reason:* the user's choice, after learning that 0.230 skipped the refresh in every font, not only where there is a risk; the research for a final design (open questions 1, 2, 3 and 5 in the session of 2026-12-05) would take about one to two weeks. *Supersedes* the temporary fix of 2026-12-04 (archived).

### 2026-11-30: a legacy glyph id of 0 (built, Mac fork listener 0.223, in 0.226; run live 3016–3025)

- **When the legacy glyph id reads 0, the modern glyph is accepted by its name alone, built on every use and never stored (design A); with any other id nothing changes.** *Reason:* the user's approval of design A: it needs no FontLab call unseen on macOS, and two fonts cannot share a stored object. Not chosen: design B (stored under font and name), which avoids the extra native references but needs a package-id read never run on a Mac. Evidence: [LIVE-TESTS.md](LIVE-TESTS.md), 3012–3015.

### 2026-11-26 and 2026-11-27: a tool that expands element transforms (research listener 0.218–0.220, XT–XT4 1952–1981; built listener 0.221 / server 0.98, run live XT5 1982–2024)

- **Glyphbridge is to offer FontLab's Expand Transformation as a tool. It must be feature rich, and agents must offer it at the moment it helps, explaining in plain words what it does and why it may be needed.** *Reason:* the user's requirements; an expansion is permanent unless Undo reaches it ([topics/transforms-and-undo.md](topics/transforms-and-undo.md)).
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

### 2026-12-23: `replace_contours` (research 3203–3210; built listener 0.262 / server 0.132)

- **The tool replaces only the contours the agent names; the others stay as they are, in their order.** *Reason:* the user's choice ("Named contours"), on the agent's recommendation: changing one contour does not mean sending the others again. Not chosen: always the whole outline.
- **FontLab asks no question first.** *Reason:* the user's choice ("Don't ask"), on the agent's recommendation: the reply's `undo_contours` puts the old outline back.
- **A contour that could not be put back exactly is refused, pointing to `remove_contours`, which asks; closed stays closed, open stays open; one plain shape, one master.** *Reason:* agent's choice, autonomous mode, not yet reviewed: it keeps the reason above true (0 of 71 contours of a real font refused).

### 2026-12-23: `convert_segments` and `set_smooth` (research 3176–3184; built listener 0.260 / server 0.131)

- **A corner between two curves made smooth turns both handles, as FontLab does.** *Reason:* the user's choice ("Turn both handles"), on the agent's recommendation: the change is shared between the two sides and matches FontLab. Not chosen: keep one handle, turn the other.
- **Two tools; a segment named by its start node; what already is as asked is refused; the limits of `insert_nodes`; no question in FontLab.** *Reason:* agent's choice, autonomous mode, not yet reviewed: as the other node tools, and the tools themselves take each change back.

### 2026-12-23: `insert_nodes` and `remove_nodes` (research 3127–3152; built listener 0.257 / server 0.129)

- **A tool that removes a node keeps a curve in its place, as FontLab's Backspace does, not the straight edge that `removeNodesBetween` leaves.** *Reason:* the user's choice ("Keep a curve"), on the agent's recommendation: a designer expects Backspace's result, and a straight edge flattens a round shape (3137, 3142). Not chosen: the straight edge; refusing nodes beside curves for now.
- **At a corner between a line and a curve it leaves a straight edge, as Backspace does (3147).** *Reason:* the user's choice ("Straight edge"), on the agent's recommendation: one curve cannot follow a sharp corner (about 24 units off on the shape computed). Not chosen: a curve in every case.
- **No Yes/No question in FontLab before a removal; the reply lists what went.** *Reason:* the user's choice ("Don't ask"), on the agent's recommendation: a small, frequent edit, as `move_nodes`.
- **The listener computes the handles by its own best fit, not FontLab's formula; one insert per segment and no neighbouring removals in a call; the limits of `reverse_contours`.** *Reason:* agent's choice, autonomous mode, not yet reviewed: FontLab's formula is not known and the own fit follows the old outline as closely (Round E); the rest is what the research saw.

### 2026-12-17: `reverse_contours` and `set_start_point` (research 3116–3120; built listener 0.253 / server 0.127)

- **Two tools, contours named as `remove_contours` names them.** *Reason:* the user's choice (2026-12-17).
- **No FontLab question; one plain shape, one master, no quadratic points, a new start on closed contours only; node 0 refused.** *Reason:* agent's choice, autonomous mode, not yet reviewed: the same tools take each change back, and only what the research saw is accepted.

### 2026-11-25: `remove_contours`, the third edit tool (research listener 0.207–0.209, ED5–ED7 1694–1719; built listener 0.210 / server 0.91)

- **Removing every contour is allowed and leaves the glyph empty, with no shape (C); each contour named by `index`, `node_count` and `start`, with `expected_contours`, any mismatch refusing the whole call (B); FontLab asks Yes/No on every call (B); the same cases as `add_contours` (`_EDIT_ACCEPTS`), the glyph checked again after the Yes, contours highest index first, verified as `add_contours` is plus 0 shapes after the sync when all go, the removed contours returned.** Each choice with its reason: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Moved and condensed on 2026-12-04"). *Reason for all:* the user's answers, one question at a time.

### 2026-11-24: `add_contours`, the second edit tool (research listener 0.206, ED4 1657–1664; built listener 0.207 / server 0.89)

- **A tool of its own, not a mode of `draw_path`; curved and open contours probed first; `expected_contours` required; `draw_path`'s input, new contours last, 2,000 nodes over the whole glyph; verified as `move_nodes` is; a shape with its own transform, a component and a Power Brush shape refused (several shapes: lifted 2026-11-25 and 2026-11-26).** Each choice with its reason: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Moved and condensed on 2026-12-04"). *Reason for all:* the user's answers, one question at a time.

### 2026-11-20: `get_glyph_width` reads `advanceWidth`, cross-checked with the legacy width (design B; listener 0.198 / server 0.81)

- **The width is FontLab's modern `advanceWidth`; the legacy `glyph.width` is still read, and shown only when the two differ by 0.01 or more, with a note and an instruction to tell the person both and not choose one.** *Reason:* the user's choice (B over A, modern only): which value FontLab saves is open (AW 1449, [WATCH-POINTS.md](WATCH-POINTS.md)), so hiding a disagreement would break the design rule ([PROJECT.md](PROJECT.md)); the extra read is F1-safe (486–496) and AW4 (1470–1489) found both reads equal on the glyph kinds tried. The cross-check may be dropped once a save test settles the stored value, as a decision of its own.
- **When the modern side cannot be reached (no wrapper, no active modern layer, no number), the legacy width is the answer, and the reply says so.** *Reason:* goal 6 replaces a legacy call only where the modern one works; a glyph with no layer was not reached in AW4; the path ran live on `.notdef` in AW5 (1494).

### 2026-11-20: whole-unit widths in `set_glyph_width` (listener 0.197 / server 0.80)

Moved on 2026-12-12 to keep this file within its budget, still in force: a requested width is rounded to a whole unit, a half up, and the reply says so; full text: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md).

### 2026-11-15: `move_nodes`, the first edit tool (listener 0.153–0.154 / server 0.63–0.65)

Condensed on 2026-11-17 from three entries; full text: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md).
- **Each move gives `from` and `to`; a `from` that differs from the node refuses the whole call.** *Reason:* a stale read becomes a refusal, not a wrong edit.
- **No automatic restore when the re-read differs;** the font is marked whenever its outline changed. *Reason:* a restore is an untested second write; the person decides.
- **One plain shape only, for now.** *Reason:* only that was probed; each shape may carry its own transform.
- **`verified` means the re-read nodes match; the sidebearings are computed from them and FontLab's advance width; FontLab's own values are shown apart, with one plain note for the person when they lag. No refresh call** (0.154 / 0.64). *Reason:* FontLab's sidebearings and ink box lag after an API node move and nothing tried refreshes them (MN 1001–1015).
- **No `display_note`; `undo_note` wherever the outline changed, told once per conversation** (server 0.65). *Reason:* `display_note` gave repaint steps, against the decision of 2026-11-13; Edit > Undo lists a tool move but left the nodes moved (1023).
- *Reason for all:* the user's answers and approvals.

### 2026-11-09 to 2026-11-18: components (P2.7; listener 0.130–0.187 / server 0.50–0.74)

Merged on 2026-11-20 from four entries: placing components (2026-11-17), a target that is not empty and `remove_component` (both 2026-11-18), components against their source (2026-11-09). Each in full, with its reasons and evidence: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md). Facts: [topics/reading.md](topics/reading.md); limits: [WHAT-WORKS.md](WHAT-WORKS.md).
- **Placing (`add_component`):** FontLab's recipe build at whole-unit offsets; one component or a `components` list; soft limit 30, with the person's approval above it; the width read before, written back and confirmed; underscore names refused in a list; the font in front is used.
- **A target with content:** the same tool, through a temporary layer (`placement`); the target needs exactly one layer, the active one, or the call is refused before any change; a failure partway restores the glyph fully. A Power Brush shape flattened in later use reopens this (F1).
- **Removing (`remove_component`):** by index, with the source and offset expected there; any mismatch refuses the whole call; the call is `layer.removeShape(component, False)`; a list runs from the highest index down, with no size limit; an auto layer that is on, or a Power Brush shape, is refused.
- **A composite read behind its source is `unverified`,** with both boxes and an instruction to tell the person; the in-step checks cover plain offsets only.
- *Reason for all:* the user's answers, one question at a time.

## Kerning

### 2026-12-16: the kerning research scripts are kept in the repository

- **The research scripts are kept in [scripts/kerning-research/](../scripts/kerning-research/README.md), outside the tool and its tests; their outputs, which hold font data, are never committed.** *Reason:* the user's choice ("Yes, copy them"), so the research can be repeated and later kerning work can start from it.

### 2026-12-16: values quoted as test evidence may stay in the documents

- **A few kerning values from a font whose licence is not checked may be quoted in documents and test records; whole kerning tables from such fonts stay out of the repository, and the 2026-12-12 rule on shipped values stands.** *Reason:* the user's choice ("keep them"), on the agent's recommendation: records compared with FontLab cannot be checked without their numbers, and earlier records quote values the same way.

### 2026-12-16: the kerning suggestion rests on the smallest gaps (server 0.126)

- **`measure_pair_spacing` suggests the references' mean kerning plus a quarter of the difference between their mean smallest gap without kerning and the pair's own; the depth-limited mean stays as a measurement.** *Reason:* the user's choice (design (a): replace the basis, not add a second value). On font files the old rule missed designers' kerning on kerned pairs by about twice as much, and a quarter of the smallest-gap difference was the best rule tested that needs no shipped data ([topics/kerning-research.md](topics/kerning-research.md)).
- **A colliding suggestion is still reported, not moved (the 0.118 choice stands), with no minimum-gap floor.** *Reason:* accepted with the design; a floor at the designers' 5th percentile would have set far more than Myriad Pro's designer did on `T`, `V`, `Y` + `idieresis`.

### 2026-12-16: a kerning read asks above 750 pairs (server 0.125)

- **`get_kerning` asks the person above 750 pairs in one call (250 until server 0.124). Writing and removing kerning, reading kerning groups and changing their members still ask above 250.** *Reason:* the user's choice ("Yes, 750"), from an estimate of reply size (750 pairs about 20,000 tokens, from sample entries, not a real reply); the other limits stay, the write ones because there the question protects the font. That Claude Code cuts a tool reply over 25,000 tokens is the agent's general knowledge, not checked. *Checked 2026-12-16 (3101c–d):* 750 pairs read without approval and 751 were refused; the 750-pair reply (81,086 characters) arrived complete, but Claude Code saved it to a file. Its limit is therefore under 79 KB; what it counts was not established.

### 2026-12-15: a glyph already in a kerning group on the same side (research listener 0.247; 2938–2957)

- **A tool that puts glyphs into a kerning group refuses a glyph that is already in another kerning group on the same side, naming the glyph and its group, unless the caller says `move` (out of the old group) or `keep` (in both).** *Reason:* the user's choice ("Refuse unless told"), after FontLab's own Classes panel asked Cancel / Keep / Move for such a glyph (2956), while the API assignment kept it in both groups silently (2949); FontLab then applied the newer group to it (2952, 2954; one run). Not chosen: always move (FontLab's default button); refuse with no keep option.
- **Two tools: `create_kerning_group` (name, side, glyphs) and `change_kerning_group_members` (group, add, remove), each with `existing`.** *Reason:* the user's choice ("Two tools"): it matches how a designer asks, a forgotten member cannot be dropped by accident, and a new group always names its side. Not chosen: one tool replacing the whole member list; one tool that creates a group a typo names.
- **A `move` that would empty the old group is refused, as are a `move` out of a Kerning both group for a left or right group and removing a group's last member.** *Agent's choice, autonomous mode, not yet reviewed.* *Reason:* no empty member list was ever assigned through the API, and FontLab's GUI was not seen moving a glyph out of a both group; FontLab's own Move leaves an emptied group in place with its kerning (2959), the behaviour to copy once an empty list is proven.

### 2026-12-14: likely and unlikely collisions (research R6 2902–2905)

- **An agent tells likely trouble from unlikely trouble, language by language: pairs such as `Q:j`, `Q:J`, `Q:f`, `q:j` may collide by their nature but hardly occur in English; French, German, Spanish, Italian and the other Latin-script languages are judged each on its own.** *Reason:* the user's words.
- **That knowledge comes from built-in letter-pair tables and the agent's judgment together (C): the tables give a repeatable order; the agent adds what they cannot know (ligatures in the font, names and acronyms, text set in capitals).** *Reason:* the user's choice, research first: R6 put 40 of Gabriola's 47 English-common flags beyond depth rank 50 ([topics/spacing.md](topics/spacing.md) §10).
- **The tables may ship: counts only, with the list of the 24 public-domain books and the script that recounts them.** *Reason:* the user's choice (option 1): every author died by 1955, so the books are public domain in the EU and the US; counts are facts about a text (the agent's reading, not legal advice); the licence rule of 2026-12-12 is met.
- **Two tiers per language, common (at least 1 in 10,000 letter pairs) and uncommon; each flag carries its frequency per language; flags common in any of the font's languages come first, then the rest, each by depth.** *Reason:* the user's choice (B): the common line held when the sample grew, the rare/unseen line did not (R6b 2905).
- **The languages: those the person names; otherwise those whose marker letters the font has (German ß ä ö ü, French é è ê ç œ, Spanish ñ ¿ ¡ á í ó ú, Italian ì ò; English with A–Z), found in the scan's own text read; the reply says how they were chosen, the agent confirms once, and languages the font covers without a table are named.** *Reason:* the user's choice (D): the font shows the designer's intent at almost no cost.
- **A clash the person marks as intended is stored in the font itself, through FontLab's API; the scan leaves such clashes out and counts them.** *Reason:* the user's choice (A), so the mark travels with the font, chosen knowing it cannot yet be tested here.
- **Marking a clash as intended is a tool of its own (`mark_intended_collisions`, with `remove`); the scan only reads the marks.** *Reason:* the user's choice (B): the scan stays a read, the write gets its own reply, change mark and save reminder, as the kerning tools do.
- **The marks live in `flPackage.packageLib` under one Glyphbridge key, as a text the listener writes and reads back; the font is marked changed through a glyph of a marked pair; font-wide, and refused on a font with several masters until run there (decision B).** *Reason:* agent's choice, autonomous mode, not yet reviewed: SR2 2911–2915 (a dict copy assigned back whole reads back, the legacy `lib` does not show it, the write alone leaves `isChanged` false); text values were the only ones tried.
- **Each flag carries one frequency per language (`likelihood_per_10000`) and `common_in`, not a nested tier per language.** *Reason:* agent's choice, autonomous mode, not yet reviewed: the same information at about 150 characters a flag instead of 400 (measured), and the 50-flag cap exists for token cost.
- Open: whether the mark survives File > Save and reopening (not testable on the founding PC, Demo mode).

### 2026-12-14: the collision list built first, `scan_kerning_collisions` (server 0.119; research R5 2890–2896, V119 2897–2901)

- **The collision list comes first, as a tool of its own, not a mode of `measure_pair_spacing`.** *Reason:* the user's choice, on the agent's recommendation that a mode would change what a single-pair reply means.
- **A pair is flagged at a smallest horizontal gap of 0 or less, the measure of `measure_pair_spacing`'s `collides`; flags are ordered by depth of overlap; `contact` says overlap, touch (a gap of 0) or reach past without touching.** *Reason:* agent's choice, autonomous mode, not yet reviewed: one measure in both tools; R5's touches at exactly 0 (Bahnschrift's `Y:Y`) are real meetings of outlines.
- **At most 300 glyphs a call.** *Reason:* agent's choice, autonomous mode, not yet reviewed: R5's times leave room below R2's estimate of 600 for a slow font.
- **The collision list's picture: every flag in a reply, drawn as a bare pair at its current kerning; a flag in context is drawn with `render_glyph_line` on request. The other two lists keep the 2026-12-12 wording (current and suggested kerning).** *Reason:* the user's choice (B) of 2026-12-14: 50 pairs in context do not fit one picture, a collision has no suggested value, and a picture of 10 of 50 left the rest to be judged from numbers; at 90 px Gabriola's `Q:J` clash was a few pixels wide (2897). Built in server 0.120 (V120 2916–2922).

### 2026-12-12: a kerning scan, the design (the collision list built, server 0.119; the missed and inconsistent lists not built; research R2 2864–2874, R2w 2875)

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

- **AI agents are to take on the tedious kerning work between every possible glyph pair, inspect existing kerning and comment on it, and catch kerning a tired human inspector missed; their suggestions are to be consistent with the decisions human designers made; the aim is the most beautiful font possible.** *Reason:* the user's words. This reaches beyond goal 3 of [PROJECT.md](PROJECT.md) (only the pairs the task needs) and its non-goal on large reads; changing them is the user's choice, proposed after the design. First research: R1 ([topics/spacing.md](topics/spacing.md) §6).
- **A tool may make suggestions, a judgment labelled as computed rather than FontLab's own; an agent applies one only after the person's permission.** *Reason:* the user's choice, which settles the conflict with the design rule that a reply says only what FontLab confirms.

### 2026-12-12: measuring pairs and suggesting kerning, `measure_pair_spacing` (server 0.114–0.116)

- **A read-only tool computes a pair's horizontal gaps from FontLab's outlines, sidebearings and kerning, and suggests a kerning value.** *Reason:* the user's choices, one question at a time: a suggestion (C, "as powerful as possible"); every 1 unit plus every node and curve-extreme height, the smallest gap to 0.01, rows every 2 % of the em (A); white space limited to a depth, where both glyphs have ink (A); the depth a share of the em, its default from a benchmark (A); the target from named reference pairs, the pair's own glyphs as a stated fallback (A).
- **Allowed on several masters from the start, an exception to decision B** (the user's choice A): it reads only through two routes run live on two masters. It lifts nothing for `get_glyph_sidebearings` or `get_kerning_groups`, whose own routes have not run there.
- **The default depth is 12.5 % of the em** (server 0.116). *Reason:* the user's choice, after Arial with its unkerned pairs (2851) and R1, where 12.5 % beat 15 % in every font; it replaced 0.115's 15 %, the agent's choice in autonomous mode, chosen on Arial's kerned pairs only (2849). Details: [topics/spacing.md](topics/spacing.md). *Since server 0.126 (2026-12-16) the depth no longer drives the suggestion; it sets `mean_limited_gap`.*

### 2026-12-05: kerning on fonts with several masters is in scope

- **Multi-master kerning is no longer a non-goal of the kerning tools ([PROJECT.md](PROJECT.md)); what is built and what still refuses: [topics/kerning.md](topics/kerning.md) §8.** *Reason:* the user's choice, resolving the contradiction found in the 0.233 health check: since listener 0.233 / server 0.105, `get_kerning` and `set_kerning` take a `master` parameter.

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

### 2026-11-01: kerning groups

- **AI agents must be able to see which groups have which members** (built as `get_kerning_groups`, 2026-11-19). *Supersedes* "group membership is deliberately not read". *Reason:* K9 and the KERNING panel method depended on membership, which only FontLab's Classes panel could show; the members of one group are a small read.

### 2026-10-27: kerning (v11 session)

- **Read only the pairs a task needs, never the whole kerning table or font.** *Reason:* token cost.
- **There are no hard limits. Since 2026-12-16 a read of kerning pairs asks above 750 (the entry of that date); what else counted against 250 still does.** Above a limit the agent warns the person, says how many and why, asks, and repeats the call with the confirmation only after a yes. The wording of 2026-10-27: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md).

## Visual identity

### 2026-12-13: Glyphbridge visual identity

- **Use deep teal `#146B68` as the primary brand color and document the current mark in [icons/LOGO.md](../icons/LOGO.md).** *Reason:* the color expresses Glyphbridge’s reliable connection between AI agents and FontLab, and its focus on verified results; the existing logo uses teal side panels around its black-and-white `gb` mark.

## Repository and documents

### 2026-12-07: the root README speaks to end users only

- **The root README holds only what concerns the person using Glyphbridge: what it can do, a "Known limits" section, installation and starting the listener. How it was tested (Demo mode, FontLab versions), tool names and developer steps (the macOS link for Claude Code's `.mcp.json`) stay in the developer documents.** *Reason:* the user's choice on 2026-12-07, which removed six such statements; the details remain in [RUNBOOK.md](RUNBOOK.md), [topics/refusals.md](topics/refusals.md) and [WHAT-WORKS.md](WHAT-WORKS.md).

### 2026-12-03: a shared file name is written with its path in link text

- **Where several files share a name (four README.md files), link text names the file by its path from the repository root, `/README.md` for the root one; the rule is in MARKDOWN-MAP.md's header.** *Reason:* an agent read the budget of `mental-model/README.md` (700) as the root README's (1,100) and told the user twice that the root README was over budget ([LESSONS.md](LESSONS.md), "Budgets"). The archive keeps its old link texts.

### 2026-12-03: the Windows and Mac forks merged; the Mac visit's builds are named "Mac fork"

- **A bare version number means the Windows line; the Mac visit's builds are written "Mac fork 0.223", "Mac fork 0.224" and "Mac fork server 0.100". Commit and push before working on another computer.** The merge itself: [CHANGELOG.md](CHANGELOG.md) 0.226; the entry in full: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Moved and condensed on 2026-12-04"). *Reason:* both forks had built different code under the same numbers.

### 2026-11-30: `.mcp.json` keeps the Windows path; a macOS venv gets a link

- **The repository's `.mcp.json` keeps `venv/Scripts/python.exe`. On macOS the venv gets a link at that path, `venv/Scripts/python.exe` → `../bin/python`, made in the README's macOS step 2 and RUNBOOK step 5 (MC 3003).** *Reason:* the user asked for a fix that covers every Mac, not one machine. `.mcp.json` takes one command, and `venv/` is not in git. Rejected: a local-scope entry (one Mac only), an environment variable in the command (apps opened from the Dock may not see it), a system Python (no name is the same on both systems, and it would bypass the venv). Windows is unchanged.

### 2026-11-26: GEMINI.md, notes for Gemini in Antigravity only

A root file beside CLAUDE.md and CODEX.md, named in AGENTS.md's startup line. *Reason:* Antigravity loads AGENTS.md and GEMINI.md by itself and ignores other names such as ANTIGRAVITY.md (its documentation; checked 2026-11-26), so the file needs no import, and one would load AGENTS.md twice; named after the model family, as Gemini CLI's own file is. Rules for every agent stay in AGENTS.md.

### 2026-11-24: refusals tracked in one register

- **Every case a tool refuses, or no tool supports yet, is listed in [topics/refusals.md](topics/refusals.md), with what would lift it. When a case becomes possible in one tool, the agent proposes lifting it in every other tool that refuses it, or says why not ([AGENTS.md](../AGENTS.md)). A shared table in the code of what each edit tool accepts, with a stub test of every tool against every case, was built with the add-contour tool (`_EDIT_ACCEPTS`, listener 0.207).** *Reason:* the user's choice; the add-contour tool is the third edit tool to refuse the same cases, and a lifted case was remembered nowhere.

### 2026-11-20: version history lives in WHAT-WORKS.md and CHANGELOG.md

- **Goals, scope, architecture and the map describe the current state; which version brought what is recorded in [WHAT-WORKS.md](WHAT-WORKS.md)'s version table and [CHANGELOG.md](CHANGELOG.md), and moves into the archive are recorded in the archive files themselves.** *Reason:* release-by-release text in PROJECT.md, ARCHITECTURE.md and MARKDOWN-MAP.md grew with every build and pushed them toward their budgets; the user approved removing it from each (2026-11-20).

### 2026-11-20: CODEX.md, notes for Codex only

A root file beside CLAUDE.md, named in AGENTS.md's startup line. *Reason:* Codex loads only one instruction file per folder (AGENTS.md here) and has no import syntax, per its documentation; named CODEX.md after the agent, not the app. Rules for every agent stay in AGENTS.md.

### 2026-11-19, 2026-11-20 and 2026-12-12: exceptions to the rule against personal data

Merged on 2026-11-24; each entry in full: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Merged and condensed on 2026-11-24").
The rule against personal data in live files ([AGENTS.md](../AGENTS.md)) has three exceptions: **the author's name as the copyright holder in the LICENSE file** (2026-11-19), **the repository's own GitHub address**, which contains the owner's account name, where install instructions or links need it, today the root README (2026-11-20), and **web addresses on the author's own domain in the LICENSE file** (identity, contact, installation and donation pages; 2026-12-12). Nothing else personal goes there or anywhere else (no e-mail address, user name or path). *Reason:* a license needs a named copyright holder (the user's choice before adding LICENSE); a public repository cannot be installed or linked without its address; a licence copy in a downloaded archive is never updated, so its addresses must be ones the author can repoint (the user filled them on 2026-12-12).

### 2026-11-19: Glyphbridge Community Source-Available License

- **Custom source-available terms, not an OSI license: free for individuals, schools, non-profits and organizations of fewer than 10 people; larger organizations need a separate license; Glyphbridge itself cannot be sold; forks may be shared under the unchanged license.** Text: [LICENSE](../LICENSE); the entry in full: [archive/DECISIONS-ARCHIVE.md](archive/DECISIONS-ARCHIVE.md) ("Moved and condensed on 2026-12-04"). *Reason:* the user's access and sharing goals.

### 2026-11-12: watch points hold the open question only

- **An entry in [WATCH-POINTS.md](WATCH-POINTS.md) holds what is open and what would settle it; the evidence lives in the topic file it links to.** *Reason:* the user's choice over a seventh raise: the file had grown by collecting the story of each run. Nothing is cut; evidence moves, word for word where the topic file lacks it.

### 2026-11-01: code comments and tool docstrings

- **MCP tool docstrings are the agents' tool descriptions, so a tidy-up leaves them as they are. `#` comments stay next to the code they protect**; only references to session and test numbers shrink to the fact. *Reason:* about 11,000 words of history sat at the top of the two scripts; that tidy-up is archived.
