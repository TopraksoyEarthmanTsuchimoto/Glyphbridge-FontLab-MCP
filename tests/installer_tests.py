"""Tests for install.py (installer v1.0): the config merges, where config files are found, the running-app match and the
FontLab file copy. Everything runs in temporary folders with invented paths: no real config, venv or FontLab folder is
read or changed, and no process is started. The venv step and the Windows / macOS system calls (Documents folder,
process list, Administrator check) are NOT covered: they need the live checks. Output is print based: review the diff
against expected_installer_output.txt before using run_all.py --update."""
import codecs, importlib.util, json, os, re, shutil, sys, tempfile, tomllib

HERE = os.path.dirname(os.path.abspath(__file__))


def find(name):
    for d in (os.path.join(HERE, ".."), HERE, os.getcwd()):
        p = os.path.join(d, name)
        if os.path.exists(p):
            return p
    raise SystemExit("cannot find " + name)


spec = importlib.util.spec_from_file_location("gb_install", find("install.py"))
ins = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ins)

TMP = tempfile.mkdtemp(prefix="gbinst-")


def show(text):
    """A path or message with the temporary folder hidden and the folder separator made the same on every machine
    (config text is printed as it is, so the escaped backslashes of Windows paths stay visible)."""
    return str(text).replace(TMP, "<tmp>").replace(os.sep, "/")


def case(label, result):
    print(f"[{label}] {result['status']}" + (f" | reason: {show(result['reason'])}" if result["reason"] else ""))
    if result["new"] is not None:
        raw = result["new"]
        print("    bom:", raw.startswith(codecs.BOM_UTF8), "| crlf:", b"\r\n" in raw)
        for line in raw.decode("utf-8-sig").replace("\r\n", "\n").rstrip("\n").split("\n"):
            print("    | " + line)


WIN_REPO = "C:\\Users\\someone\\Glyphbridge"
WIN = ins.server_entry(WIN_REPO, "win", ("command", "args", "cwd"))
WIN_CURSOR = ins.server_entry(WIN_REPO, "win", ("type", "command", "args"))
WIN_GROK = ins.server_entry(WIN_REPO, "win", ("command", "args"))
MAC = ins.server_entry("/Users/someone/Glyphbridge", "mac", ("command", "args", "cwd"))

print("== 1. version and entries")
header = re.search(r"installer \(v([0-9.]+)\)", open(find("install.py"), encoding="utf-8").read()).group(1)
print("header version equals INSTALLER_VERSION:", header == ins.INSTALLER_VERSION, ins.INSTALLER_VERSION)
print("rows:", [r["key"] for r in ins.ROWS])
print("win entry:", json.dumps(WIN))
print("win cursor entry:", json.dumps(WIN_CURSOR))
print("win grok entry:", json.dumps(WIN_GROK))
print("mac entry:", json.dumps(MAC))

print()
print("== 2. JSON merges")
case("2a empty file", ins.merge_json(b"", WIN, "win"))
case("2b whitespace only", ins.merge_json(b"  \n", WIN, "win"))
case("2c {}", ins.merge_json(b"{}", WIN, "win"))
prefs = {"preferences": {"theme": "dark"}, "mcpServers": {"other": {"command": "x"}}}
case("2d other settings kept", ins.merge_json(json.dumps(prefs).encode(), WIN, "win"))
same = {"preferences": {"a": 1}, "mcpServers": {ins.SERVER_NAME: dict(WIN)}}
case("2e already there", ins.merge_json(json.dumps(same).encode(), WIN, "win"))
case_ins = {"mcpServers": {ins.SERVER_NAME: {"command": WIN["command"].upper().replace("\\", "/"),
                                              "args": [a.lower() for a in WIN["args"]], "cwd": WIN["cwd"] + "\\"}}}
case("2f same paths in another case and with / (Windows)", ins.merge_json(json.dumps(case_ins).encode(), WIN, "win"))
case("2g same text on macOS is case sensitive",
     ins.merge_json(json.dumps({"mcpServers": {ins.SERVER_NAME: {**MAC, "cwd": MAC["cwd"].upper()}}}).encode(), MAC, "mac"))
other = {"mcpServers": {ins.SERVER_NAME: {"command": "C:\\old\\python.exe", "args": ["C:\\old\\server.py"], "cwd": "C:\\old",
                                          "env": {"GLYPHBRIDGE_NOTDEF_WARN": "0"}}}}
r = ins.merge_json(json.dumps(other).encode(), WIN, "win")
case("2h other values, not replaced", r)
print("    existing shown:", json.dumps(r["existing"]))
case("2i other values, replaced (env kept)", ins.merge_json(json.dumps(other).encode(), WIN, "win", replace=True))
case("2j invalid JSON", ins.merge_json(b'{"mcpServers": {', WIN, "win"))
case("2k a list, not an object", ins.merge_json(b"[1, 2]", WIN, "win"))
case("2l mcpServers is a list", ins.merge_json(b'{"mcpServers": []}', WIN, "win"))
case("2m not UTF-8", ins.merge_json(b'{"a": "\xff"}', WIN, "win"))
case("2n BOM and CRLF kept", ins.merge_json(codecs.BOM_UTF8 + b'{\r\n  "preferences": {}\r\n}\r\n', WIN, "win"))
case("2o Cursor and Grok desktop: type stdio", ins.merge_json(b"", WIN_CURSOR, "win"))
case("2p non-ASCII path kept as text", ins.merge_json(b"{}", ins.server_entry("C:\\Users\\Ayşe\\GB", "win", ("command",)), "win"))
case("2r no cwd, same paths: unchanged", ins.merge_json(json.dumps({"mcpServers": {ins.SERVER_NAME: {k: WIN[k] for k in ("command", "args")}}}).encode(), WIN, "win"))
case("2s other cwd: different", ins.merge_json(json.dumps({"mcpServers": {ins.SERVER_NAME: {**WIN, "cwd": "C:\\elsewhere"}}}).encode(), WIN, "win"))
case("2t Cursor entry without type: different", ins.merge_json(json.dumps({"mcpServers": {ins.SERVER_NAME: {k: WIN_CURSOR[k] for k in ("command", "args")}}}).encode(), WIN_CURSOR, "win"))
case("2q args with another length", ins.merge_json(json.dumps({"mcpServers": {ins.SERVER_NAME: {**WIN, "args": WIN["args"] + ["--check"]}}}).encode(), WIN, "win"))

print()
print("== 3. TOML merges")
case("3a empty file", ins.merge_toml(b"", WIN, "win"))
codex = b'model = "gpt"\n\n[mcp_servers.node_repl]\ncommand = "node"\n\n[mcp_servers.computer-use]\ncommand = "cu"'
case("3b other servers, no newline at the end (3082)", ins.merge_toml(codex, WIN, "win"))
case("3c ends with one newline", ins.merge_toml(b'model = "gpt"\n', WIN, "win"))
case("3d ends with a blank line", ins.merge_toml(b'model = "gpt"\n\n', WIN, "win"))
case("3e CRLF and BOM kept", ins.merge_toml(codecs.BOM_UTF8 + b'model = "gpt"\r\n', WIN, "win"))
r = ins.merge_toml(b"", WIN, "win")
print("    3a parses back to the entry:", tomllib.loads(r["new"].decode())["mcp_servers"][ins.SERVER_NAME] == WIN)
there = (b'model = "gpt"\n\n' + ins.toml_block(WIN).encode() + b'\n[other]\nx = 1\n')
case("3f already there", ins.merge_toml(there, WIN, "win"))
old = (b'model = "gpt"\n\n[mcp_servers.glyphbridge-fontlab]\n# my note\ncommand = "C:\\\\old\\\\python.exe"\n'
       b'args = ["C:\\\\old\\\\server.py"]\ncwd = "C:\\\\old"\nstartup_timeout_sec = 60\n\n[other]\nx = 1\n')
case("3g other values, not replaced", ins.merge_toml(old, WIN, "win"))
case("3h other values, replaced (comment and timeout kept)", ins.merge_toml(old, WIN, "win", replace=True))
quoted = b'[mcp_servers."glyphbridge-fontlab"]\ncommand = "C:\\\\old\\\\python.exe"\n'
case("3i quoted table name, replaced (missing keys added)", ins.merge_toml(quoted, WIN, "win", replace=True))
multiline = b'[mcp_servers.glyphbridge-fontlab]\ncommand = "old"\nargs = [\n  "old.py",\n]\ncwd = "old"\n'
case("3j args over several lines: refused, nothing written", ins.merge_toml(multiline, WIN, "win", replace=True))
inline = b'mcp_servers = { other = { command = "x" } }\n'
case("3k mcp_servers as an inline table: refused", ins.merge_toml(inline, WIN, "win"))
dotted = b'[mcp_servers]\nglyphbridge-fontlab = { command = "old" }\n'
case("3l entry as an inline table: by hand", ins.merge_toml(dotted, WIN, "win", replace=True))
case("3m invalid TOML", ins.merge_toml(b"[mcp_servers.x\ncommand = 1\n", WIN, "win"))
case("3n a sub-table [glyphbridge-fontlab.env] is kept", ins.merge_toml(
    b'[mcp_servers.glyphbridge-fontlab]\ncommand = "a"\n[mcp_servers.glyphbridge-fontlab.env]\nX = "1"\n', WIN, "win", replace=True))
case("3o mcp_servers is a string", ins.merge_toml(b'mcp_servers = "x"\n', WIN, "win"))
case("3p Grok: command and args only", ins.merge_toml(b"", WIN_GROK, "win"))
case("3q macOS paths", ins.merge_toml(b"", MAC, "mac"))

print()
print("== 4. where the config files are (temporary user folders)")


def fresh_home(name):
    h = os.path.join(TMP, name)
    os.makedirs(h)
    return h


def touch(path, data=b"{}"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "wb").write(data)


def locate_all(label, home, platform="win"):
    places = ins.Places(platform, home)
    print(f"[{label}]")
    for row in ins.ROWS:
        state, where = ins.locate_config(row, places, use_path=False)
        if isinstance(where, list):
            where = "; ".join(where)
        print(f"    {row['key']:<12} {state:<10}", show(os.path.relpath(where, home)) if isinstance(where, str) and ";" not in where
              else show(where or ""))


h = fresh_home("empty")
locate_all("4a nothing installed", h)
h = fresh_home("store")
touch(os.path.join(h, "AppData", "Local", "Claude-Data", "claude_abc", "claude_desktop_config.json"))
touch(os.path.join(h, ".codex", "config.toml"), b"")
os.makedirs(os.path.join(h, ".gemini", "config"))
os.makedirs(os.path.join(h, ".grok"))
os.makedirs(os.path.join(h, ".cursor"))
locate_all("4b this PC's layout (Store Claude, ChatGPT, Antigravity folder, Grok, Cursor folders)", h)
h = fresh_home("two")
touch(os.path.join(h, "AppData", "Local", "Claude-Data", "claude_abc", "claude_desktop_config.json"))
touch(os.path.join(h, "AppData", "Roaming", "Claude", "claude_desktop_config.json"))
locate_all("4c two Claude config files: ambiguous, nothing chosen", h)
h = fresh_home("nofile")
os.makedirs(os.path.join(h, "AppData", "Local", "Claude-Data", "claude_abc"))
os.makedirs(os.path.join(h, ".codex"))
locate_all("4d Claude and ChatGPT installed, no config file yet: by hand", h)
h = fresh_home("pkg")
touch(os.path.join(h, "AppData", "Local", "Packages", "Claude_abc", "LocalCache", "Roaming", "Claude", "claude_desktop_config.json"))
locate_all("4e the package's LocalCache file only", h)
h = fresh_home("mac")
os.makedirs(os.path.join(h, "Library", "Application Support", "Claude"))
locate_all("4f macOS: Claude's folder, no file yet: made", h, "mac")
print("    scripts folder (win):", show(os.path.relpath(ins.Places("win", h).scripts, h)))
print("    scripts folder (mac):", show(os.path.relpath(ins.Places("mac", h).scripts, h)))

h = fresh_home("grokdesktop")
os.makedirs(os.path.join(h, ".grok", "agent-host-daemon"))
os.makedirs(os.path.join(h, ".grok", "build-desktop"))
os.makedirs(os.path.join(h, ".cursor"))
locate_all("4g Grok Build's desktop app's own folders in ~/.grok: the terminal row is absent (installer 1.0.2)", h)
h = fresh_home("grokfile")
touch(os.path.join(h, ".grok", "config.toml"), b"")
locate_all("4h an existing ~/.grok/config.toml: used", h)
h = fresh_home("grokpath")
_which = ins.shutil.which
ins.shutil.which = lambda name: "C:\\fake\\grok.exe" if name == "grok" else None
state, where = ins.locate_config(ins.ROWS[3], ins.Places("win", h), use_path=True)
print("[4i the grok command on the PATH, no ~/.grok yet]", state, show(os.path.relpath(where, h)))
ins.shutil.which = lambda name: None
print("[4j no grok command, no ~/.grok]", ins.locate_config(ins.ROWS[3], ins.Places("win", h), use_path=True)[0])
ins.shutil.which = _which

print()
print("== 5. running apps")
procs = ["C:\\Program Files\\WindowsApps\\Claude_1.2.3.0_x64__abc\\app\\Claude.exe",
         "C:\\Users\\x\\AppData\\Local\\Claude-Data\\claude_abc\\claude-code\\2.1\\claude.exe",
         "C:\\Users\\x\\.local\\bin\\claude.exe",
         "C:\\Program Files\\WindowsApps\\OpenAI.Codex_26.1_x64__abc\\app\\ChatGPT.exe",
         "C:\\Users\\x\\AppData\\Local\\Programs\\Antigravity IDE\\Antigravity IDE.exe",
         "C:\\Users\\x\\AppData\\Local\\Temp\\AntigravitySetup-stable.exe"]
for row in ins.ROWS:
    print(f"    {row['key']:<12}", ins.is_running(row["win"]["running"], procs))
print("    claude code alone:", ins.is_running(ins.ROWS[0]["win"]["running"], procs[1:3]))
mac_procs = ["/Applications/Claude.app/Contents/MacOS/Claude", "/Users/x/.local/bin/claude", "/Applications/Cursor.app/Contents/MacOS/Cursor"]
for row in ins.ROWS:
    print(f"    mac {row['key']:<8}", ins.is_running(row["mac"]["running"], mac_procs))

print()
print("== 6. FontLab files")
repo = os.path.join(TMP, "repo")
os.makedirs(repo)
for n in ins.FONTLAB_FILES:
    open(os.path.join(repo, n), "wb").write(b"new " + n.encode())
scripts = os.path.join(TMP, "Scripts")
print("[6a no Scripts folder]", ins.copy_plan(repo, scripts))
os.makedirs(scripts)
open(os.path.join(scripts, "update-install.py"), "wb").write(b"FontLab's own")
plan = ins.copy_plan(repo, scripts)
print("[6b empty Scripts folder]", plan)
ins.copy_files(repo, scripts, plan)
print("    after copy:", sorted(os.listdir(scripts)))
print("[6c again]", ins.copy_plan(repo, scripts))
open(os.path.join(scripts, ins.LISTENER_FILE), "wb").write(b"older listener")
plan = ins.copy_plan(repo, scripts)
print("[6d older listener]", plan)
ins.copy_files(repo, scripts, plan)
print("    after copy:", sorted(os.listdir(scripts)))
print("    backup holds the older copy:", open(os.path.join(scripts, ins.LISTENER_FILE + ".glyphbridge-backup"), "rb").read())
print("    FontLab's own file untouched:", open(os.path.join(scripts, "update-install.py"), "rb").read())
print("    no temporary file left:", not any(n.endswith(".glyphbridge-tmp") for n in os.listdir(scripts)))

print()
print("== 7. writes and backups")
target = os.path.join(TMP, "w", "config.json")
touch(target, b'{"a": 1}')
ins.write_atomic(target, b'{"a": 2}')
print("    written:", open(target, "rb").read(), "| leftovers:", sorted(os.listdir(os.path.dirname(target))))
import datetime
print("    backup name:", show(os.path.basename(ins.backup_name(target, datetime.datetime(2026, 12, 8, 9, 5, 7)))))
print("    entry text (json):")
print("    | " + ins.entry_text("json", WIN_CURSOR).rstrip().replace("\n", "\n    | "))
print("    entry text (toml):")
print("    | " + ins.entry_text("toml", WIN_GROK).rstrip().replace("\n", "\n    | "))

print()
print("== 8. options")
for argv in (["--bogus"], ["--home"]):
    import contextlib, io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = ins.main(argv)
    print(f"    {argv}: exit {code} |", buf.getvalue().strip())

shutil.rmtree(TMP)
print()
print("done")
