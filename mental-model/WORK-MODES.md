# Work modes

How much an agent may do before asking. The rule that names the modes is in [AGENTS.md](../AGENTS.md); the decision behind it is in [DECISIONS.md](DECISIONS.md) (2026-12-07). Word budget: 600 ([MARKDOWN-MAP.md](MARKDOWN-MAP.md)).

## Supervised mode (the default)

Everything in AGENTS.md as written: a code change is built only after "Yes. Build vX as described.", typed in full; files are written only after the user approves the plan; one question at a time.

## Autonomous mode

**Start and end.** It starts when the user types "Autonomous mode on." and ends at "Supervised mode on." or with the session. In Claude Code, `/aon` and `/aoff` do the same (skills in the user's Claude Code folder, outside the repository). Every session starts supervised. The agent says when the mode starts and ends.

**Without asking,** the agent:
- builds, with the version bumps, tests and deploy copy that AGENTS.md requires;
- writes documentation under the usual rules (one fact per file, word budgets, history moved to `archive/`);
- runs live tests on disposable fonts, with the predictions written in chat before each call;
- takes screenshots and arranges FontLab's windows;
- acts in FontLab's GUI by desktop control: clicks, keystrokes, menus, panels and FontLab's own dialogs, the listener's first start from the Scripting panel included (a running listener restarts on `/restart`, without the GUI). The user grants the desktop-control access once per session.

**It stops and asks one question only for:**
1. a serious design question: a choice between designs the user would notice when using the tools (a tool or parameter added, renamed or removed, a reply whose meaning changes) that DECISIONS.md and PROJECT.md do not settle;
2. anything that would change or contradict an entry in DECISIONS.md, or PROJECT.md's goals and non-goals;
3. a step that would break a fixed rule: the save policy (a GUI click that saves a font included), [FONTLAB-API-RULES.md](FONTLAB-API-RULES.md), the listener bound to 127.0.0.1 only, the public repository's privacy rule;
4. a gated debug probe (`go=yes`): a probe can crash FontLab;
5. a GUI click that discards unsaved work, or deletes something, in a font that is neither empty nor a disposable test font;
6. a step only the user can do: a permission or approval prompt of any app (desktop-control access, an AI app's tool approval, a Windows security prompt), restarting Claude Desktop or FontLab, a File > Save stage while FontLab runs in Demo mode;
7. Git: commits and pushes stay the user's in both modes.

**Smaller questions do not stop the work.** The agent takes the option it thinks best and notes it: a wording, a budget overage solved by moving text to `archive/`. A budget raise is never made; it goes into the report.

**The report** at the end of each package lists:
- the builds and their versions;
- the files changed, with word counts against budgets;
- the live tests, predicted against actual;
- every choice made on the agent's own judgment, with its reason, so the user can reverse it;
- the questions left for the user, budget raises included;
- the `finish_changes` reminder.

A decision the agent records in DECISIONS.md in this mode is marked "agent's choice, autonomous mode, not yet reviewed" until the user confirms it.
