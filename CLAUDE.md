@AGENTS.md

## Claude-specific notes

- A prediction counts only as reply text before its call, not a hidden note or a file; check the saved transcript before saying something was said ([LESSONS.md](mental-model/LESSONS.md)).
- The Glyphbridge tools appear as `mcp__glyphbridge-fontlab__<tool>`, both in Claude Code (from [.mcp.json](.mcp.json)) and in the Claude Desktop chat (from its config). They may be deferred: load them with ToolSearch `select:` before calling them.
- After a server change, fully quit Claude Desktop (tray too) and reopen it. Tool descriptions can stay stale until a second restart. A call that hangs right after a restart usually means an approval prompt is waiting.
- Restarting Claude Desktop also ends the running Claude Code session. Reopen it from the sidebar.
- A resumed Claude Code session keeps the tool definitions it loaded before a server change, even after restarts (1178). To use a changed tool, start a new session.
- Look at FontLab with `scripts/capture-fontlab.ps1` first and view the capture with the Read tool. The computer-use `screenshot` and `zoom` are a second route: they show the live screen, not the capture, so say which one a reading came from.
