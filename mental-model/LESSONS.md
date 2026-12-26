# Lessons learned

Incidents and method lessons from the chat-era sessions up to v11, plus the migration day. The rules they produced live in [AGENTS.md](../AGENTS.md) and [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md). This file keeps the *why*.

## Incidents

- **A patch script emptied a harness.** An invalid argument to `open(path, "w", ...)` raised its error *after* the file had been truncated. That emptied a harness and its expected-output file, and `run_all.py` then reported a vacuous "PASS (0 lines)".
  *Lesson:* compute the complete new content first, validate every argument, keep a backup, and check file sizes afterwards. `run_all.py` now refuses to PASS, or to `--update`, on empty, crashing or Traceback output.
- **Files changed between turns (v8 provenance incident).** The working server and one harness changed without any edit in that conversation.
  *What worked:*
  - rebuild the backup from the untouched originals (a backup made after the change is worthless)
  - read the whole diff
  - verify every helper name and listener reply key the new code relies on
  - run the harnesses, and fix test fakes instead of accepting changed expectations
  - mutation-test, then adopt it and tell the user plainly

  In the repository, `git diff` against the last commit does this job.
- **Context resets (v9, v11).** Twice a session lost its scratchpad or context.
  *What worked:* rebuild from the last test set plus the recorded added blocks, then verify line counts, case numbers and md5 before continuing. Nothing was lost. The repository now makes this unnecessary.
- **The "uniXXXX names are not mapped" mistake.** An early test concluded FontLab ignores `uniXXXX` names, but another glyph already held the codepoint. FontLab *skips* automatic codepoints that are already taken.
  *Lesson:* change one variable at a time and rule out the obvious alternative before recording a fact. Details: [topics/names-unicode.md](topics/names-unicode.md).
- **A console encoding showed a correct run as FAIL.** A non-UTF-8 Windows code page turned a printed `é` into `�`.
  *Lesson:* `run_all.py` forces UTF-8. Never `--update` over such a diff.
- **A follow-up message slipped (v11).** The deploy steps for a build were sent only after the user asked.
  *Lesson:* every build turn ends with what changed, the deploy steps and the next live checks.
- **The Add Component crash (2026-11-09).** FontLab crashed five times when a component was added to a glyph made by `create_glyph`. The first suspect, `font.update()`, looked convincing and was wrong: a run without it crashed the same way (617). The cause was the glyph having no layer, and the fix was built only after a run with a layer did not crash (619, 620).
  *Lesson:* a good suspect is still a guess. Add back one factor at a time until the result changes. Details: [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md) §9, [LIVE-TESTS.md](LIVE-TESTS.md).

## Method lessons

- **FontLab is the oracle; stubs are not FontLab.** Several theories that looked right in stubs were wrong live ([FONTLAB-API-RULES.md](FONTLAB-API-RULES.md), §9).
- **For a crash that might be ours, first repeat the steps with no tools and no listener.** That shows which side to look at before any theory is built (613–615).
- **Windows' Application log gives a crash's address.** The same address across runs shows it is the same fault, even when the steps look different (Event ID 1000).
- **Predict before you measure.** For curve tests, compute the exact extents independently and write them down before drawing. Agreement only means something then.
- **Predictions must include how FontLab stores numbers.** The T4 prediction for sidebearings 50 / 60 shifted the nodes by the exact −52.1548; FontLab moved them by a whole −52 (test 145c). Ask whether a target can be reached in whole units before predicting it.
- **A write can land in the element transform, not in the nodes.** In 145f the node list of `A` was unchanged while its margins had moved: `setSB` had set the Power Brush element's dx to −142. Read the element matrix before concluding anything from node lists.
- **Mutation testing finds missing tests.** A surviving mutation showed, for example, that a shipped default was tested only after the harness had already changed it.
- **A GUI that did not change does not prove a write failed.** FontLab caches editor numbers per tab ([topics/fonts-and-sync.md](topics/fonts-and-sync.md), §8f).
- **Stale tool descriptions:** after a server update Claude Desktop showed old tool texts; what to do: [CLAUDE.md](../CLAUDE.md).
- **Test the oracle's own method.** The KERNING panel filter was assumed to ignore group members, and conclusions about zeros rested on that for a whole session; two filters (tests 166–167) showed it does match members ([topics/kerning.md](topics/kerning.md), §8). Check what a GUI filter matches before reading anything into a missing row.
- **A name can mean a glyph or a class.** FontLab names a class after its first member, and `get` then reads that name as the class (defect B, [topics/kerning.md](topics/kerning.md) §9). Test with class names that cannot collide with glyph names, and change only the name to check.
- **An error message can document the API.** `get` refused a documented pair object, and its `TypeError` named the form it does accept (test 183); one more probe then settled it.
- **Big payloads** (for example 990-node drawings) are generated and checked by a script before sending, because `nodes_match` only compares against what was sent.

## P0.8 sessions (2026-11-01)

- **Check how the GUI recorded an entry before building on it.** Alt + Left arrow on a pair whose entry was glyph : class made a glyph : glyph entry, not the class : glyph exception the test needed. The panel showed it (plain names, no class count) and one explicit-key read confirmed it before any conclusion was drawn ([topics/kerning.md](topics/kerning.md) §9.9).
- **Rule out the age of an entry.** "The glyph : class exception wins" also fitted "the older entry wins"; removing it and making it again, newer, settled it (tests 211–213).
- **A GUI instruction must be checked for its side effects before it is given.** The Text tool was suggested for a screen check but hides the text bar; the Element tool shows it but moves the selected outline with arrow keys; Ctrl+Z was suggested as cleanup although it can undo a kerning edit. Name the tool that shows what is needed, and what not to press with it.
- **Incident: test edits through shell heredocs.** One heredoc did not parse at all; another turned an escaped `\n` in a test value into a real line break, and the harness crashed with a SyntaxError (caught by its exit code before any `--update`). Write test code with a file tool, or compute it in a script that asserts every anchor.

## Migration day (2026-11-01)

- **Copied virtual environments do not travel.** `pyvenv.cfg` points at the old machine's Python. Create a fresh venv.
- **The Store (MSIX) Claude Desktop reads its config from its own data folder, not from `%APPDATA%\Claude`.** A config written to the documented path was silently ignored. The location was found in Claude Desktop's own `main.log`. Use Settings > Developer > Edit Config ([RUNBOOK.md](RUNBOOK.md)).
- **Claude Code and the Desktop chat are configured separately.** The Code tab worked through `.mcp.json` while the chat still had no server.

## Components session (2026-11-09)

- **A GUI instruction must name something that tells the two states apart.** "Check that the panel says `mx1dieresis`" passed on the source glyph as well as on the component, so a scale meant for the component went onto the source (655). "It is already selected" had also stopped being true by the time it was acted on (631). The tab title would have told them apart.
- **A mutation that survives may have changed a comment.** One target string first occurred in a header comment, so the code was never mutated. Aim mutations at the code, and read a survivor before trusting or dismissing it.
- **After repeated wrong predictions about a cause, stop proposing causes and run a control.** Three explanations of why tool edits missed the composites failed in turn (638b, 640, 642); keeping Ü untouched as a control in 642 showed more than any of them. A later read that compares two numbers FontLab gives (650) found a way to detect the miss without explaining it.
- **Read a reply's code before saying what it lacks.** "`delete_glyph` has no warning at all" was said because `save_question_note` was missing; the reply does carry the general save instruction, and whether FontLab asks had never been tested (683). Name the exact warning that is missing, and say what was checked.
- **A save gives a clean start for one write.** The person's Ctrl+S turned FontLab's changed icon dark, so each write could be seen alone, which had been thought to need gated probes (677–681).
- **Record the mouse and the focus in icon tests.** The conditions of 668–688 came from the user's memory only, and a delete turned out to differ from the glyph writes: its click on Yes is a FontLab event.
- **Do not build a cause on one result.** The focus idea rested on 724 and was dropped at 725; the prediction that followed from it was wrong.
- **A control separates a tool's effect from FontLab's own.** A brush glyph no tool wrote to (712) showed that the fractions at load do not need a tool write.
- **`run_all.py` shows at most 60 lines of a diff.** The lines that mattered (33d, 33e, 33j) came after version lines and were cut off. Compare the whole output with the expected file before `--update`.

## KERNING panel session (2026-11-10)

- **A call that failed has not tested the idea behind it.** `notifyPackageContentUpdated` raised `SystemError` with the object id (732) and could have been written off with the others that showed no row. The docstring asked for a `uint`, and the id was a 13-digit object id. With `fgId` the same call was the one that worked (738). Compare what a call received with what its docstring asks for before recording "no effect".

## Open contours and rotation session (2026-11-10)

- **Start a timed read only after the person has read the steps and says "go".** In 769 the first timer ran out while the person was still reading, so its reads came before Apply and settled nothing.
- **Read after each GUI change, not only at the end.** In 771 the scale was lost after two field edits in the small element panel, and which edit dropped it cannot be told.
- **For an unattended read, ask the listener's route directly.** `--check` also calls `get_current_font`, which could open the `.notdef` dialog (until listener 0.202) and block every request after it; `GET /glyph/outline?name=…` reads only the glyph (769).

## Export and brush session (2026-11-10)

- **Read the file itself to tell saving from loading.** FontLab's reading of a reopened file mixes what was written with what loading does. A read-only standard-library reader of the exported `.ttf` / `.otf` (784, 789) and a `.vfj` saved as text (796) showed where each change happens: open contours are lost at export, brush fractions appear at load.
- **Name a FontLab menu item only as seen in the version in use.** A step said "File > Open…", which FontLab 8.9.5 does not have: fonts open with File > Open Fonts…, and File > Open is a submenu (811, [RUNBOOK.md](RUNBOOK.md)). Earlier records that said "File > Open" were corrected.
- **A settings panel can act on the glyph in front.** Setting the Brush panel's size back resized the stroke of the glyph in front at once, though nothing was selected (821). Change such settings only with an empty glyph in front, and re-read after each GUI change.
- **Pick a negative value to tell truncation from rounding down.** Positive fractions read the same either way; −38.25 showed −39, and the RUNBOOK's "truncated" was wrong (827).
- **The expected test files had CRLF line endings then** (LF since, `.gitattributes`). A plain `diff` of a harness's direct output against them shows every line as changed; use `diff --strip-trailing-cr`. The "Connected at" time differs only in a direct run, since `run_all.py` masks it.

## New-font and naming session (2026-11-11)

- **Read only after the person confirms a dialog has closed.** The first read of 845 came before Font Info's OK took effect and showed the old names; the user noticed, and the read was repeated. From 848 on, each step asked the person to say when the dialog had closed.
- **A guard test can count call text.** The new probe reused the product route's exact call text `items.notifyPackageContentUpdated(pid)`, and 2291v, which counts it, failed. Name a probe's variables apart from the product's (`notifier`).
- **A mutation run needs a control run.** The first run of 0.137 compared output in which the "Connected at" time was not masked, so every mutant looked caught; a control without a mutation showed it. Each run since starts with the control.
- **Question the assumed source of a display before hunting for a trigger.** Nine redraw calls failed (856–869) because the premise was untested; the user's question whether the family name is what the FONTS panel shows led to File > New Font (871) and the real finding: the panel rebuilds on a font added or closed.
- **A static scan bounded by "the next section" grows when code is inserted.** 2212 scanned up to the next probe and began to include `trynames`, which calls `changed()` on purpose (0.140). Bound a scan by its own section's end.
- **A fake object printed with its memory address makes output differ between runs.** The fake package printed `<__main__.TNPkg object at 0x…>` in 2296; give it a `__repr__` and run the suite twice to check for determinism.

## Grouping-key session (2026-11-12)

- **A test of "kept or rebuilt" must start with values that differ.** 887 and 888 asked whether the legacy family survives a close and a listener restart while every family name read "Nm Four", so a kept value and one rebuilt from the package looked the same; both are void. 889 wrote a value that differed from every package name, and 890–893 then gave an answer.
- **Re-read the earlier tests on a subject before calling it settled.** The FONTS panel's grouping key was recorded as "the legacy family" from 883 against 886, in six files, although 323 had grouped two fonts with different legacy families. It was found an hour later, by chance, while evidence was being moved, and corrected. Search the test records for the subject first.

## Tab-title and save-question session (2026-11-12, tests 894–914)

- **A rule fitted after the runs is a hypothesis.** Three models of the FONTS panel were fitted to the earlier runs and dropped in a row (any name matches; Full name or legacy family; one add behind), each refuted by the next prediction made beforehand. The survivor (a close or a Font Info edit refreshes the panel) has two counter-cases (896, 914) and is recorded as a hypothesis.
- **A test sequence can use up its own limit.** The first stub cases for `trynames?stage=title` ran into the 3-per-run counter, so the later cases never reached their code, and the pass line alone hid it. Read the new output lines, and reset the counters between cases.
- **A probe that needs exactly one font cannot test several fonts.** Which font a mark lands on with other fonts open could only be asked after a small build (0.145, `construct_named&mark=yes`); decide early whether a question is about one font or several.
- **An equality call is evidence only after it has answered false.** `isEqual` was recorded as proven (736) and used in `create_font` after it had only compared a package with itself; asked about two different packages it said true (930, 931). Before relying on a "same?" call, run it once on a pair that must differ, and name the alternative a positive result leaves open (928 and 929 could not tell "the glyph's own package" from "the current package" until 930 read a wrapper of a font not in front).
- **When the person goes one step ahead, record it as its own row.** The extra Font Info round in 907 was kept as 907b and confirmed 902 from the other side; say what it showed before continuing.

## Placing a component (2026-11-17, tests 1026–1042b)

- **Search the records before a probe.** Test 1027 re-ran `flShape(flShapeData)`, a dead form already recorded in [topics/geometry.md](topics/geometry.md), and the meaning of 1026's "Unexpected SeqBase<T> length." (a wrong argument count) was recorded there too. Search the documents for the call and for the error text first.
- **An error message names the first check that failed, not always the argument you changed.** 1033's "must be Int" was read as the fourth argument (0.162), then as the width (0.163); it was neither (1035–1037). Change one argument per run and compare the messages before naming the culprit.
- **Review the full, untruncated diff before `--update`.** A filtered and cut view hid a changed test line in the 0.157 update; it was found and fixed in 0.158.

## The 0.175 build (2026-11-17)

- **The cut view was `run_all.py`'s own.** It shows only the first 60 lines of a diff; for 0.175 those held only version lines, and the six intended state changes lay below the cut. They were found by diffing the full harness output against the expected file. The rule of the 0.157 lesson above stands; [tests/README.md](../tests/README.md) now names the limit.
- **Write test code to a file, not through a shell heredoc.** A heredoc turned `\n` and `\x07` in new test lines into real characters (a syntax error and a raw control byte); a script written to a file and run from there did not.

## Whole-unit widths (2026-11-20, tests 1459–1467)

- **Predict a log line from the process that writes it.** 1462 predicted "rounded from 437.5" in FontLab's OUTPUT line, but the server rounds before it calls the listener, which writes that line and only saw 438. Before predicting a reply or a log, check which process sees the raw value.

## Group-editing research (2026-11-20, GE–GK 1505–1545)

- **Save a probe's reply to a file before parsing it, and start each command with an absolute `cd`.** In GK 1539 a command ran from the folder an earlier command had left; the parsing step failed, and the reply of a write was lost, though the write ran. The state had to be re-read instead (1539b).

## Change-log session (2026-11-24, CL 1618–1629)

- **A restart request names each part.** 1628 needed only Claude Desktop restarted, with the listener still running so its change log kept `clg3`. The step said "after Claude Desktop is fully quit and reopened" but not to leave the listener alone. After "restarted everything", `changes_by_font` was missing and `other_changes` was empty, most likely because the listener was restarted too. That voided the test. Rule: [AGENTS.md](../AGENTS.md).

## W2 session (2026-11-27, 2040–2045)

- **Say how soon a command returns before a timed GUI step.** In 2043 the person was to run the listener "right after" a stop command returned. It returned within a second, which the request had not said, so the run was void.
  *Lesson:* a request that times a GUI step after a command says when the command returns and what shows it, and the person prepares the click first (the mouse on the button).
- **A timing run needs a lead time and a still screen.** In 2040 the person switched windows during the run, so "FontLab in front" was void.
  *Lesson:* a timing command waits before its first call, and the request says: no switching, no screenshot, until it ends.

## MM session (2026-11-27, 2046–2062)

- **Check a plan's calls against each tool's preconditions.** The MM plan drew into glyphs it never created and gave a width that drawing does not set; 2046 was refused, and four steps (2046a, 2046b, 2047a, 2047b) were added during the run.
  *Lesson:* before a run, read the description of each tool in the plan and list the state it needs.

## Mac merge session (2026-12-03)

- **A visit started from an unpushed state.** The Mac cloned `ac42a24` while the Windows work of 2026-11-28 was still uncommitted (MAC-SESSION-PLAN W1 was skipped). Both forks built listener 0.223 and 0.224 and server 0.100 with different code and used the same stub case numbers; git merged the duplicate case numbers without a conflict.
  *Lesson:* commit and push before working on another computer, and check there that the last commit is the one expected. After merging two forks, look for duplicate version and test numbers: git cannot see them.
- **A moved passage can split a bold span.** The move of 2026-11-28 took a span's closing `**` to the archive and left its opener behind, so the page showed literal asterisks; on 2026-12-03 the agent claimed text was bold that was not.
  *Lesson:* before and after moving text, check that each line of the passage and of what remains has an even number of `**`, and close a cut span on both sides.
- **Overlapping edits: name the words each side loses.** Resolving the merge, the agent shortened or dropped Mac text in four places and told the user only afterwards; the user accepted the result.
  *Lesson:* a merge plan lists, for each overlap, the words dropped or condensed from each side before anything is written.

## MM3 session (2026-12-03, 2185–2219)

- **A check passed its stub tests and never ran live.** Listener 0.225's master check read a header that the request handler stored and `_route` then cleared at its first line, so no write was refused in FontLab (2185). The stub tests called the check directly, after setting the header by hand.
  *Lesson:* test new per-request state through `_handle`, the way a real request reaches it, not only the function that uses it.
- **A fallback turned a new refusal into a write.** `set_glyph_width` took any refusal that carried the glyph, for an empty glyph, as leave for the legacy width route, so 0.227's master refusal became an unmarked write (2190).
  *Lesson:* when adding a refusal, read every caller's fallback for what it does with that refusal.

## Budgets (2026-12-03)

- **The root README's budget read from the wrong row.** MARKDOWN-MAP's core table listed `mental-model/README.md` as `[README.md](README.md)` with 700 words. An agent took that row for the root README (budget 1,100, given in the prose below the table) and told the user twice that the root README was over budget; the user then nearly lowered its budget.
  *Lesson:* read a budget by the file's path, not its name. Link text now gives the path wherever a file name is used more than once (MARKDOWN-MAP's header).

## DL2–DL3 session (2026-12-03 to 2026-12-04, 2223–2327)

- **A candidate from the code fitted the old run exactly and fell at the first reading.** In DL every candidate coincided; the code suggested a fourth (a rebuilt modern object after a delete) that matched all three glyphs of DL, and round 1 refuted it at once (`cached`, 2233).
  *Lesson:* a perfect fit to an old run is a reason to test, not evidence; when candidates coincided, give each its own round and keep a control in the same run.
- **The person's GUI steps varied, and the controls kept the rounds readable.** In DL3 the second glyph opened in the first glyph's tab (2305), and the person closed a tab first (2321); each round's `font.update()` control showed the glyph was armed all the same.
  *Lesson:* ask the person to report any extra GUI step, and plan a control into every round so that a variation becomes a finding, not a lost round.
- **New stub cases took numbers already in use.** The 0.229 cases were numbered 3128–3135, which the Mac fork's moved cases (3130–3136) already used; found when one case printed twice.
  *Lesson:* before numbering new stub cases, list the numbers in every `expected_*.txt` and start above them.
- **A static scan counted words, and a helper broke a product scan.** The first scan of `/debug/trydelete` counted `font.update()` in comments and messages (6 for one call); the research helper's `items.notifyPackageContentUpdated(pid)` doubled a text that two product checks require to occur once (2291v, 2293e).
  *Lesson:* scan code tokens only (comments and strings dropped), and keep research code from repeating the exact text a product check counts.

## DL4 session (2026-12-04, 2328–2407)

- **Three rounds were spent on an arming recipe that had drifted.** The DL4 plan copied DL3b's arming (the first glyph's tab closed) and put a read and a grid check before the control; in DL4a–DL4a3 no control flattened, so none could judge a candidate. A calibration round with DL2 round 4's recipe flattened at once (2378), and the candidates were then judged in one round each.
  *Lesson:* before testing candidates against an effect, run one calibration round that reproduces the effect with the exact recipe of the run that showed it, and keep every step between the cause and the control out of the round unless it is the variable.

## No-switch build (2026-12-07, NW 2670–2689)

- **A new value put into an old reply field took the old field's meaning.** 0.238 filled `margins` with figures computed from the nodes; the server shows that field as FontLab's own (`fontlab_sidebearings`, `fontlab_sidebearings_current`), so the reply said FontLab confirmed numbers it had never given. The stubs passed; only reading a live reply showed it (2674–2679).
  *Lesson:* before changing what fills a reply field, read how the other process labels it, and compare a live reply's labels with where each number came from.

## Two masters, Unicode and delete (2026-12-07, DU 2697–2714)

- **An agent could not answer the question its own tool call raised** (2636), so a delete test seemed to need the person's click. Asked to do it alone, the agent called server 0.109's `delete_glyph` from a script run in the background, and clicked Yes through desktop control while it waited (2709).
  *Lesson:* when the user asks for this, start the tool's function as a background script, then click within the 45 s; record that it ran as a script, not as the app's tool.

## Predictions that never reached chat (2026-12-07, AN3, MM4, MM5)

- **Predictions the agent thought it had stated were never in a reply.** For AN3, and for most of MM4 and all of MM5, they existed only as hidden notes or scratch files; MM4's one prediction written as reply text (2757) did reach chat. The agent reported "everything matched my predictions" and wrote that into the AN3 record, and disputed the reviewer until it checked the saved transcript. A prediction counts only as reply text in the message that makes the call, before the call.

## Anchor session (2026-12-07, AN 2715–2741)

- **A reply said `verified` while anchors were left behind.** `set_glyph_sidebearings` re-reads sidebearings and width only. The loss showed when anchors were watched on screen and the same change was typed into FontLab's own box. The agent had expected the fault in the other route.
  *Lesson:* for a write tool, make the same change once in FontLab's GUI on a glyph that holds more than an outline (anchors, guides) and compare everything on it, not only what the reply reads.

## Wording build and tidy-up (2026-12-07)

- **A line-ending check misread the files.** `grep -c $'\r'` in Git Bash reported a CR on every line of two LF files, so a script wrote them back with CRLF; Git's warning showed it.
  *Lesson:* count line endings in the file's bytes with Python before a script rewrites a file, and keep what is there.
- **The expected test output was updated while the printed diff was cut off;** the full files were compared with a backup only afterwards.
  *Lesson:* when a diff is truncated, compare the whole output before `--update`, not after.

## Documents and V112 (2026-12-07)

- **A README label change broke a stub test.** Moving the Power Brush paragraph and dropping "Known issue:" failed test 62h, which looks for that label; the server code and DECISIONS.md also name it.
  *Lesson:* before rewording a heading or label in the root README, search the tests and the code for it.
- **A claim in chat had no evidence.** During V112 the agent wrote that the server had run four calls one at a time; nothing in the replies showed it, and the claim was withdrawn.
  *Lesson:* report only what a reply or record shows.

## Research hooks in FontLab (2026-12-07 to 2026-12-08)

- **Two probe runs were lost to a reading mistake.** In 2810 and the first try of 2812 the probe called Qt properties (`objectName`, `document`) as methods; PythonQt gives them as plain values, so each run failed in the probe before testing anything, and FontLab had to be restarted again.
  *Lesson:* read Qt members through a helper that calls only what is callable, and run a probe's own reads against a stub before asking for a restart.
- **An untried call went into product code.** The OUTPUT box writer of listener 0.244 was first built with `QTextCursor.atBlockStart()`, never run in FontLab, while `toPlainText()` had worked live in 2811–2814; the stub tests caught it before deployment.
  *Lesson:* in product code, prefer the call a live run used over a neater one that has not run in FontLab.

## A prediction that was never said (2026-12-08, V113)

- **A result was reported as predicted when no prediction had been sent.** Between 2822's call and 2823's, the agent's wording of the prediction stayed in its hidden notes; it then wrote "2822 and 2823 matched their predictions" and a record row to match. A reviewing model saw no such text, and the saved transcript confirmed it. Only "no question should appear", from the session's test plan, had been said.
  *Lesson:* when two calls follow in one turn, send the second one's prediction as reply text too, and check the saved transcript before writing a "Predicted" cell ([CLAUDE.md](../CLAUDE.md)). Text written between two calls may not be saved: for 4001–4022 the predictions were written that way and a search of the transcript found none. To make them count, end a reply with them and run the calls in the next turn.

## Documents health check and two thresholds (2026-12-16)

- **A corrected claim survived in a reply.** Server 0.105 dropped "other masters are not covered" from `get_kerning`'s description but not from its reply, and the test checked only the description; the sentence stayed until 0.124.
  *Lesson:* when a claim changes, test the reply text too.
- **A move dropped two open items.** A scripted move of finished status items to the archive left two open observations out of the new short entry.
  *Lesson:* list each moved item's open points and check that every one survives in its short entry or a named live file.
- **A moved threshold hollowed out a test.** Raising the read limit to 750 left a wrapper check at 251 pairs, outside the edited block, which would then have proved nothing; the diff review before `--update` showed it.
  *Lesson:* search the whole harness for the old boundary.
- **Two sessions shared one working tree.** A second session announced the test number the first was holding, and corrected itself after reading CURRENT-STATUS; both edited the status and decision files.
  *Lesson:* reserve a test number in CURRENT-STATUS first, and re-read shared files before each edit.

## Inserting and removing nodes (2026-12-23, 3127–3174)

- **A fit called "best" had only been checked on easy shapes.** 0.257's fit matched every test shape, but on a real letter it had stopped early (3168); nothing said so, because the reply reported a small gap.
  *Lesson:* test an optimiser on a case whose answer is known (an exact split must give its own handles back), and on a real outline, before calling its result the closest.
- **A surviving mutation led to the worse fault.** Looking for a shape that needed a safety check turned up handles thousands of units away, in the released version too.
  *Lesson:* do not wave a survivor through as harmless; search random input for a case that needs the line. A distance between two outlines is measured both ways.
- **A rule fitted to the data afterwards failed its first prediction, three times** (the rounding chain 3140, the Schneider variant 3150, the corner explanation 3151).
  *Lesson:* choosing among many variants finds one that fits by chance; only a prediction made before the next run counts.

## Reading whole fonts (2026-12-24, 3823–3869)

- **A total was given as proof although it leaves out the very thing in question.** "4,101 − 60 = 4,041 contours" was to show that FontLab drops contours of one point; the tool's total never counts such contours, and the font file, which has them, gave 4,041 too. Two reviewers saw it.
  *Lesson:* before a number counts as evidence, compute it on the control where the thing is present.
- **"Every file is within its word budget" was said from a list of counts.** `topics/reading.md` had been over since before the first commit of that day's work, `topics/masters.md` since `4d87f4a`.
  *Lesson:* compare each count with its budget in [MARKDOWN-MAP.md](MARKDOWN-MAP.md) by script, `topics/` included, before each commit.
- **A search for a quote found the search itself.** To prove that predictions stood in the saved transcript, a `grep` looked for their words; the command that held those words was saved too, so every count was 1, and a test record said something false (DN, corrected 2026-12-25). Read only the message texts, with their times, and look for them before the run (2026-12-25).
