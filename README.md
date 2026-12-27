# Glyphbridge-FontLab-MCP

Lets AI agents read and edit fonts open in **FontLab 8** through the Model Context Protocol (MCP). Two parts work together: a **listener** that runs inside FontLab, and an **MCP server** that your AI app starts.

What an agent can do today:

- **Read a font:** outlines, widths, sidebearings, Unicode values, anchors and guides, kerning pairs and groups, OpenType features and classes, line spacing, designer, copyright and license; a table of all glyphs; design measurements (heights, overshoot, stem widths, slant).
- **Check a font:** which characters it lacks, likely drawing mistakes, masters that do not go together, pairs that collide, kerning that may have been forgotten. Mark the clashes you intend (a swash, a joining script), and later scans leave them out.
- **Show pictures:** a glyph large with its nodes, also over another master; an outline edit before it is made; a line of glyphs, at its current kerning or at values you want to try.
- **Add glyphs:** create and delete glyphs; draw straight and curved outlines, closed or open, with TrueType curves where the font uses them; design missing letters in the font's own style, or build missing accented letters, both shown as pictures first; copy an outline to another glyph; place and remove components.
- **Edit outlines,** TrueType curves too: move, insert and remove nodes, turn lines into curves and back, make nodes smooth; add, remove, reverse or redraw contours; move, scale, slant, rotate or mirror a glyph or some of its contours; join overlapping contours; make stems thicker or thinner; turn components into outlines; expand element transformations.
- **Change many glyphs at once:** slant, scale, move or re-space up to 200 glyphs, or move the same part of many letters, accents included.
- **Space and kern:** set widths and sidebearings, also while kerned pairs keep their spacing (fonts with one master); set and remove kerning between glyphs or kerning classes; create, rename and remove kerning groups and change their members; measure the white space between two glyphs and get a suggested kerning value.
- **Also:** set codepoints; add, move, rename and remove anchors; create a new font.

**Glyphbridge never saves your font.** You save it yourself (File menu, or Ctrl+S; Cmd+S on macOS).

Before you work on an important font, read the [known limits](#known-limits): when Undo does not help, and a known issue with Power Brush glyphs.

License: [LICENSE](LICENSE). Glyphbridge is free, commercial use included, for individuals, schools, non-profits and organizations with fewer than 10 people. A larger organization needs a separate license: see the contact page in the LICENSE. It is source-available, not open source in the OSI sense: you may change it and share copies and forks at no charge, but not sell it, or post an unmodified copy as a download of its own: link to the [official installation page](https://glyphbridge.manheart-earthman.download/installation/) instead.

## Requirements

Make sure you have these installed on your computer before installing Glyphbridge:
- FontLab 8
- Python 3.14 or newer (3.15 tested)
- An AI app that can start a local (stdio) MCP server. Tested: Claude Desktop, ChatGPT Desktop, Antigravity, Grok Build's desktop app

## Install Glyphbridge on Windows (tested)

When the three requirements are ready, choose one of these options:

**Option 1:** open the AI agent of your choice and type *"Tell me how to install and use https://github.com/TopraksoyEarthmanTsuchimoto/Glyphbridge-FontLab-MCP on this computer"*.

**Option 2:** use the installer:

1. Open the [Releases page](https://github.com/TopraksoyEarthmanTsuchimoto/Glyphbridge-FontLab-MCP/releases), download **Source code (zip)** under Assets of the newest release, and unzip it, for example to `Documents\GitHub\Glyphbridge-FontLab-MCP`.
2. If FontLab 8 is newly installed and has never been started, start it once and quit it. The installer needs FontLab's Scripts folder, and it tells you if the folder is missing.
3. Fully quit your AI apps (**including their tray icons**).
4. Open PowerShell in that folder and run `py install.py`. It sets up the server's Python, copies the two FontLab files and asks Yes/No for each AI app it finds. It keeps a backup of every file it changes. `py install.py --dry-run` only shows what it would do.
5. Start your AI app again.

**Updating from an older version:** save your fonts and quit FontLab and your AI apps (**including their tray icons**). Download the new version, unzip it and run `py install.py` there. In a new folder, answer **Yes** when it asks whether to replace the old values, otherwise your AI app keeps using the old version. If you unzip over the old folder it does not need to ask. Then start both again.

**Option 3:** do these steps by hand:

1. Download the repository as in Option 2.
2. Open PowerShell in that folder and create the server's own Python environment:
   ```
   py -m venv venv
   .\venv\Scripts\python.exe -m pip install mcp==2.2.0
   ```
3. Copy `glyphbridge_fontlab_mcp_listener.py` and `Glyphbridge - start listener automatically every time FontLab starts (toggle on-off).py` to `Documents\FontLab\FontLab 8\Scripts\`.
4. Register the server in your AI app, with your own folder path, as described for your app below.
5. Fully quit your AI app (**including its tray icon**) and start it again.

Every app needs the same three values: `command` (the venv's `python.exe`), `args` (the full path of `glyphbridge_mcp_server.py`) and `cwd` (the repository folder). The Grok Build block leaves `cwd` out.

### Claude Desktop

Open **Settings > Developer > Edit Config** and add this inside the file's top-level braces. Keep everything else that is already in the file and make sure you don't break anything. If the file already has an `"mcpServers"` block, add only the `"glyphbridge-fontlab"` entry to it:

```json
"mcpServers": {
  "glyphbridge-fontlab": {
    "command": "C:\\path\\to\\Glyphbridge-FontLab-MCP\\venv\\Scripts\\python.exe",
    "args": ["C:\\path\\to\\Glyphbridge-FontLab-MCP\\glyphbridge_mcp_server.py"],
    "cwd": "C:\\path\\to\\Glyphbridge-FontLab-MCP"
  }
}
```

### ChatGPT Desktop

Note that there is also ChatGPT's Settings > Add-ons > MCP servers route that may work instead of copying and pasting the following. You may try whichever you like.

If you are OK with copying and pasting then open `%USERPROFILE%\.codex\config.toml` in a text editor, keep a backup, and add this block at the end of the file, outside any other section:

```toml
[mcp_servers.glyphbridge-fontlab]
command = "C:\\path\\to\\Glyphbridge-FontLab-MCP\\venv\\Scripts\\python.exe"
args = ["C:\\path\\to\\Glyphbridge-FontLab-MCP\\glyphbridge_mcp_server.py"]
cwd = "C:\\path\\to\\Glyphbridge-FontLab-MCP"
```

Use **Work** or **Codex** mode: In ChatGPT Desktop a plain chat has no Glyphbridge tools and offers to continue in Work mode. Approve each tool when asked.

### Antigravity

Quit Antigravity (if it is still open), then go to `%USERPROFILE%\.gemini\config\mcp_config.json` and open it in a text editor (it may be empty). The `"mcpServers"` block you need to put there is the same one shown for Claude Desktop. If it is empty, put the block inside top-level braces `{ }`; otherwise add only the `"glyphbridge-fontlab"` entry to its `"mcpServers"`. Start Antigravity and open **⋮ > Settings > Conversations**: under Customizations, **Show breakdown** lists `glyphbridge-fontlab`. Approve each tool when asked.

### Grok Build (the desktop app)

Grok Build's desktop app is installed as Cursor (its program is `Cursor.exe`) and reads `%USERPROFILE%\.cursor\mcp.json`, which Cursor reads too. Quit the app, then add this inside the file's top-level braces (make the file if it is missing; if it already has an `"mcpServers"` block, add only the `"glyphbridge-fontlab"` entry to it):

```json
"mcpServers": {
  "glyphbridge-fontlab": {
    "type": "stdio",
    "command": "C:\\path\\to\\Glyphbridge-FontLab-MCP\\venv\\Scripts\\python.exe",
    "args": ["C:\\path\\to\\Glyphbridge-FontLab-MCP\\glyphbridge_mcp_server.py"]
  }
}
```

Start the app again: its **MCPs** list shows `glyphbridge-fontlab`. In our test the desktop app did not read `.grok\config.toml`.

### Other AI apps

Any app that starts a local (stdio) MCP server should work with the same three values. Not tested yet: please report what works.

## Install Glyphbridge on macOS (tested with Claude Desktop, ChatGPT Desktop and Antigravity)

The same steps apply, with these differences:
- The installer: `python3 install.py` (not yet tried on macOS).
- Step 2 by hand: `python3 -m venv venv` and `venv/bin/python -m pip install mcp==2.2.0`.
- Step 3: the Scripts folder is not in Documents but in `~/Library/Application Support/FontLab/FontLab 8/Scripts/` (FontLab's **Preferences > General > Open user data folder** opens it). Then choose **Scripts > Update/Install Scripts**: no restart needed.
- Step 4: `command` is `.../venv/bin/python`, and paths use single forward slashes (no doubled backslashes). The config files: Claude Desktop `~/Library/Application Support/Claude/claude_desktop_config.json` (it usually has a `"preferences"` block already, so put a comma between it and `"mcpServers"`); ChatGPT Desktop `~/.codex/config.toml` (it appears after the app's first start); Antigravity `~/.gemini/config/mcp_config.json`.
- Step 5: quit with **Cmd+Q**. Closing Antigravity's window leaves it running in the menu bar: quit it from its menu bar icon.

Please report what works with other apps.

## Linux

FontLab 8 has no Linux version and would need Wine. This setup is not supported or tested.

## Start the listener: by hand, or automatically

1. Start FontLab with or without a font.
2. Open the **Scripting** panel, open `glyphbridge_fontlab_mcp_listener.py` and run it. The Output panel shows the listener's version.
3. In your AI app, ask for example: *"Check the FontLab connection"* or *"What is the kerning between A and V?"*

**No manual start:** choose **Scripts > Glyphbridge - start listener automatically every time FontLab starts (toggle on-off)** once. From the next FontLab start the listener starts automatically; choose it again to turn this off. Or ask your AI agent, and confirm in FontLab.

The listener only accepts connections from your own computer (`127.0.0.1:8765`).

## Trouble?

- "Cannot reach the Glyphbridge listener": start the listener (step 2 above).
- Tools missing: check the config file and its path, then fully quit your AI app (**including its tray icon**) and start it again. If tools are still missing or show old descriptions after that, quit and start it a second time. In ChatGPT Desktop, check that the chat is in Work or Codex mode.

## Known limits

- **Edit > Undo takes back a change to one glyph only in that glyph's own window**, and only if the window was open before the change. It does not cover new glyphs, kerning, changes to many glyphs at once, fonts with several masters or Power Brush glyphs: ask the agent to change those back, or close the font unsaved. Pressing Undo repeatedly in the Font window can delete glyphs and kerning the agent added, and Redo does not bring them back. The agent then notices and offers to put them back (fonts with one master, until FontLab is closed); save now and then all the same.
- **Known issue: Power Brush glyphs.** In tests, creating or deleting a glyph or setting a Unicode value through Glyphbridge sometimes turned glyphs drawn with FontLab's Power Brush into plain outlines, after brush work in FontLab on another glyph. Its cause, and whether other Glyphbridge changes do it too, are not known yet. If your font has such glyphs, save it before using Glyphbridge; a flattened glyph then comes back when you close the font without saving and reopen it.
- **Components:** adding a component keeps the glyph's own anchors and guides, but the component glyph's anchors are not copied; ask the agent to add the ones you need. Glyphs that use an edited glyph as a component normally follow the change. If one stays behind, the agent notices it when it reads that glyph.
- **Fonts with several masters:** most tools change one master at a time (the current one, or one the agent names), and each master has its own kerning groups. Some edits, kerning group changes included, can be made on every master at once when you ask for it.
- **Closing without saving:** FontLab usually asks whether to save; however there may be occasions where it could skip.
- **Kerning:** kerning is read and written in the current master, or in a master the agent names; feature (GPOS) kerning is not. On macOS, with several fonts open, this may need a font saved to a file (not tested there with the newest version).
- **Spacing pictures and collision scans** are drawn by Glyphbridge from FontLab's outlines and kerning, without hinting, not by FontLab itself. A composite glyph that FontLab reads through its older route is left out, and the reply names it. Whether the marks of intended collisions survive saving and reopening the font has not been tested yet.
- **Design measurements** are computed by Glyphbridge, not by FontLab, from Latin reference letters. What it cannot measure (the spine of S, for example) it leaves out.
- **The newest tools** (glyph table and the other overviews, the checks of masters and of drawing, missing letters, pictures of an edit, changes to many glyphs, overlaps, stems) were so far tried on Windows, with Claude Code, on finished fonts and small test fonts.
- **New letters with TrueType curves** have not yet been tried in a saved or exported font: check the exported font before you share it.
- **Several fonts open:** the tools work on the font whose window is in front. Keep it in front while the agent works.
- **Installation:** the installer is new and not yet tried on macOS; the steps by hand work on both systems. The listener must be started each time FontLab starts, unless you turn on its automatic start (above).

Developer documentation: [mental-model/README.md](https://github.com/TopraksoyEarthmanTsuchimoto/Glyphbridge-FontLab-MCP/blob/main/mental-model/README.md).
