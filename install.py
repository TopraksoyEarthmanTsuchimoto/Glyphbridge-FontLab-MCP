"""
Glyphbridge-FontLab-MCP  -  installer (v1.0.2)
===============================================
Sets up Glyphbridge on this computer (Windows or macOS) in one run:

  Windows:  py install.py              macOS:  python3 install.py

1. Checks: Python 3.14 or newer, not run as Administrator (Windows) or root (macOS).
2. The server's own Python: creates the folder "venv" next to this file if it is missing and installs the MCP SDK
   (mcp==2.2.0) into it. A working venv is left as it is.
3. FontLab: copies the listener and the auto-start file into FontLab 8's Scripts folder. An older copy is kept as
   <name>.glyphbridge-backup. FontLab's own files there are not touched.
4. AI apps: for each config file it finds, it asks Yes/No and names every app that reads that file. For a Yes it adds
   only the "glyphbridge-fontlab" entry, after a backup (<file>.glyphbridge-backup-<date>-<time>), and keeps everything
   else in the file. It refuses while an app that reads the file is running, leaves a file it cannot read untouched,
   and never replaces an existing entry with other paths without asking.
5. A summary with the next steps.

Run it again at any time: what is already right stays unchanged, so this is also how to update.

Options:
  --dry-run        show what would be done, change nothing
  --home FOLDER    use FOLDER in place of your user folder (for trying the installer on copies of config files);
                   the running-app check is skipped then

Standard library only. It never touches a font, never starts or stops FontLab or the listener, and changes no file
outside the ones named above. Version history: mental-model/CHANGELOG.md in the repository.
"""

import codecs
import datetime
import glob
import json
import ntpath
import os
import posixpath
import shutil
import subprocess
import sys

INSTALLER_VERSION = "1.0.2"   # keep identical to the header line "installer (vX.Y.Z)" (a test compares them)
MIN_PYTHON = (3, 14)
MCP_REQUIREMENT = "mcp==2.2.0"
MCP_VERSION = "2.2.0"
SERVER_NAME = "glyphbridge-fontlab"
SERVER_FILE = "glyphbridge_mcp_server.py"
LISTENER_FILE = "glyphbridge_fontlab_mcp_listener.py"
TOGGLE_FILE = "Glyphbridge - start listener automatically every time FontLab starts (toggle on-off).py"
FONTLAB_FILES = (LISTENER_FILE, TOGGLE_FILE)


# ------------------------------------------------------------------------------------------------ the config files ----
# One row per config file. "apps" is what the Yes/No question names: every app that reads this file.
# "fields": the keys Glyphbridge's entry gets there. "running": (executable name, part of its path or None), lower case.
# "create": whether the file may be made when it is missing (only where the app's documentation says so, or the app
# made its folder). "found": folders (relative to the base folders) whose existence shows that the app is installed.
# The Grok Build (terminal) row has none: ~/.grok is also made by Grok Build's desktop app for its own files (GB 2995),
# so only an existing config.toml or the "grok" command on the PATH shows the terminal app (installer 1.0.2).
ROWS = (
    {"key": "claude", "apps": "Claude Desktop", "format": "json", "fields": ("command", "args", "cwd"),
     "win": {"candidates": (("localappdata", "Claude-Data", "*", "claude_desktop_config.json"),
                            ("localappdata", "Packages", "Claude_*", "LocalCache", "Roaming", "Claude", "claude_desktop_config.json"),
                            ("appdata", "Claude", "claude_desktop_config.json")),
             "found": (("localappdata", "Claude-Data"), ("localappdata", "Packages", "Claude_*"), ("appdata", "Claude"),
                       ("localappdata", "AnthropicClaude"), ("localappdata", "Claude")),
             "create": False,
             "running": (("claude.exe", "\\windowsapps\\claude_"), ("claude.exe", "\\anthropicclaude\\"))},
     "mac": {"candidates": (("home", "Library", "Application Support", "Claude", "claude_desktop_config.json"),),
             "found": (("home", "Library", "Application Support", "Claude"),),
             "create": True,
             "running": (("claude", "claude.app/contents/macos/"),)},
     "manual": "Add it by hand in Claude Desktop: Settings > Developer > Edit Config"},
    {"key": "chatgpt", "apps": "ChatGPT Desktop and Codex", "format": "toml", "fields": ("command", "args", "cwd"),
     "win": {"candidates": (("home", ".codex", "config.toml"),), "found": (("home", ".codex"),), "create": False,
             "running": (("chatgpt.exe", None), ("codex.exe", None))},
     "mac": {"candidates": (("home", ".codex", "config.toml"),), "found": (("home", ".codex"),), "create": False,
             "running": (("chatgpt", None), ("codex", None))},
     "manual": "Start ChatGPT Desktop once, quit it fully and run the installer again, or add it by hand to ~/.codex/config.toml"},
    {"key": "antigravity", "apps": "Antigravity", "format": "json", "fields": ("command", "args", "cwd"),
     "win": {"candidates": (("home", ".gemini", "config", "mcp_config.json"),), "found": (("home", ".gemini", "config"),),
             "create": True, "running": (("antigravity ide.exe", None), ("antigravity.exe", None), ("agy.exe", None))},
     "mac": {"candidates": (("home", ".gemini", "config", "mcp_config.json"),), "found": (("home", ".gemini", "config"),),
             "create": True, "running": (("antigravity ide", None), ("antigravity", None), ("agy", None))},
     "manual": "Start Antigravity once, quit it fully and run the installer again, or add it by hand to ~/.gemini/config/mcp_config.json"},
    {"key": "grok", "apps": "Grok Build (terminal)", "format": "toml", "fields": ("command", "args"),
     "win": {"candidates": (("home", ".grok", "config.toml"),), "found": (), "create": True,
             "path_command": "grok", "running": (("grok.exe", None),)},
     "mac": {"candidates": (("home", ".grok", "config.toml"),), "found": (), "create": True,
             "path_command": "grok", "running": (("grok", None),)},
     "manual": "Add it by hand to ~/.grok/config.toml"},
    {"key": "cursor", "apps": "Grok Build's desktop app and Cursor", "format": "json", "fields": ("type", "command", "args"),
     "win": {"candidates": (("home", ".cursor", "mcp.json"),), "found": (("home", ".cursor"),), "create": True,
             "running": (("cursor.exe", None),)},
     "mac": {"candidates": (("home", ".cursor", "mcp.json"),), "found": (("home", ".cursor"),), "create": True,
             "running": (("cursor", None),)},
     "manual": "Add it by hand to ~/.cursor/mcp.json"},
)


# ----------------------------------------------------------------------------------------------------- pure helpers ----
def path_module(platform):
    return ntpath if platform == "win" else posixpath


def server_entry(repo, platform, fields):
    """The values Glyphbridge's entry gets, for one config file (only the keys in fields)."""
    pm = path_module(platform)
    python = pm.join(repo, "venv", "Scripts", "python.exe") if platform == "win" else pm.join(repo, "venv", "bin", "python")
    full = {"type": "stdio", "command": python, "args": [pm.join(repo, SERVER_FILE)], "cwd": repo}
    return {k: full[k] for k in fields}


def same_path(a, b, platform):
    if not isinstance(a, str) or not isinstance(b, str):
        return False
    if platform == "win":
        return ntpath.normcase(ntpath.normpath(a)) == ntpath.normcase(ntpath.normpath(b))
    return posixpath.normpath(a) == posixpath.normpath(b)


def entry_matches(existing, wanted, platform):
    """True when every key Glyphbridge writes already has the wanted value (other keys in the entry do not matter).
    A missing "cwd" counts as matching: the server reads no file relative to its working folder, and entries made
    before the README named "cwd" have none (seen on this project's own Claude Desktop config, 2026-12-08)."""
    if not isinstance(existing, dict):
        return False
    for key, value in wanted.items():
        if key == "cwd" and key not in existing:
            continue
        have = existing.get(key)
        if key == "args":
            if not isinstance(have, list) or len(have) != len(value) or not all(same_path(h, v, platform) for h, v in zip(have, value)):
                return False
        elif key in ("command", "cwd"):
            if not same_path(have, value, platform):
                return False
        elif have != value:
            return False
    return True


def _decode(raw):
    """bytes -> (text, had_bom, newline) or None when the file is not UTF-8."""
    had_bom = raw.startswith(codecs.BOM_UTF8)
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return None
    return text, had_bom, ("\r\n" if "\r\n" in text else "\n")


def _encode(text, had_bom):
    return (codecs.BOM_UTF8 if had_bom else b"") + text.encode("utf-8")


def _result(status, new_raw=None, existing=None, reason=""):
    return {"status": status, "new": new_raw, "existing": existing, "reason": reason}


def merge_json(raw, wanted, platform, replace=False):
    """Add Glyphbridge's entry under "mcpServers" in a JSON config.
    status: added | unchanged | different (an entry with other values; replaced only with replace=True) | replaced | invalid."""
    decoded = _decode(raw)
    if decoded is None:
        return _result("invalid", reason="the file is not UTF-8 text")
    text, had_bom, nl = decoded
    if text.strip():
        try:
            data = json.loads(text)
        except ValueError as e:
            return _result("invalid", reason=f"the file is not valid JSON ({e})")
    else:
        data = {}
    if not isinstance(data, dict):
        return _result("invalid", reason="the file does not hold a JSON object")
    servers = data.get("mcpServers", {})
    if not isinstance(servers, dict):
        return _result("invalid", reason='its "mcpServers" is not an object')
    existing = servers.get(SERVER_NAME)
    if existing is not None and entry_matches(existing, wanted, platform):
        return _result("unchanged", existing=existing)
    if existing is not None and not replace:
        return _result("different", existing=existing)
    entry = dict(existing) if isinstance(existing, dict) else {}
    entry.update(wanted)
    servers = dict(servers)
    servers[SERVER_NAME] = entry
    data = dict(data)
    data["mcpServers"] = servers
    out = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    return _result("replaced" if existing is not None else "added", new_raw=_encode(out.replace("\n", nl), had_bom),
                   existing=existing)


def toml_value(value):
    """A TOML value for a string or a list of strings (JSON string escapes are valid TOML basic-string escapes)."""
    if isinstance(value, list):
        return "[" + ", ".join(json.dumps(v, ensure_ascii=False) for v in value) + "]"
    return json.dumps(value, ensure_ascii=False)


def toml_block(wanted, nl="\n"):
    lines = [f"[mcp_servers.{SERVER_NAME}]"] + [f"{k} = {toml_value(v)}" for k, v in wanted.items()]
    return nl.join(lines) + nl


def _without_entry(data):
    """A copy of the parsed TOML without Glyphbridge's entry (to prove that nothing else changed)."""
    data = dict(data)
    servers = data.get("mcp_servers")
    if isinstance(servers, dict) and SERVER_NAME in servers:
        servers = {k: v for k, v in servers.items() if k != SERVER_NAME}
        if servers:
            data["mcp_servers"] = servers
        else:
            del data["mcp_servers"]
    return data


def _is_header_of_entry(line):
    s = line.strip()
    if not (s.startswith("[") and not s.startswith("[[")):
        return False
    inner = s[1:s.index("]")] if "]" in s else ""
    parts = [p.strip() for p in inner.split(".")]
    return len(parts) == 2 and parts[0] == "mcp_servers" and parts[1].strip("\"'") == SERVER_NAME


def merge_toml(raw, wanted, platform, replace=False):
    """Add Glyphbridge's table [mcp_servers.glyphbridge-fontlab] to a TOML config. The standard library reads TOML but
    cannot write it, so the text is appended (or the entry's own lines replaced) and the result is parsed again: it must
    hold the wanted entry and everything else exactly as before, or nothing is written. Statuses as merge_json."""
    import tomllib
    decoded = _decode(raw)
    if decoded is None:
        return _result("invalid", reason="the file is not UTF-8 text")
    text, had_bom, nl = decoded
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError as e:
        return _result("invalid", reason=f"the file is not valid TOML ({e})")
    servers = data.get("mcp_servers", {})
    if not isinstance(servers, dict):
        return _result("invalid", reason='its "mcp_servers" is not a table')
    existing = servers.get(SERVER_NAME)
    if existing is not None and entry_matches(existing, wanted, platform):
        return _result("unchanged", existing=existing)
    if existing is not None and not replace:
        return _result("different", existing=existing)
    if existing is None:
        if not text:
            sep = ""
        elif text.endswith(nl + nl):
            sep = ""
        elif text.endswith("\n"):
            sep = nl
        else:
            sep = nl + nl          # the file may end without a newline (seen on macOS, 3082)
        new_text = text + sep + toml_block(wanted, nl)
    else:
        lines = text.split(nl)
        heads = [i for i, line in enumerate(lines) if _is_header_of_entry(line)]
        if len(heads) != 1:
            return _result("manual", existing=existing,
                           reason="its Glyphbridge entry is not written as one [mcp_servers.glyphbridge-fontlab] table")
        start = heads[0] + 1
        end = start
        while end < len(lines) and not lines[end].strip().startswith("["):
            end += 1
        body = lines[start:end]
        insert_at = 0
        for key, value in wanted.items():
            hits = [i for i, line in enumerate(body) if line.strip().split("=")[0].strip() == key and "=" in line]
            new_line = f"{key} = {toml_value(value)}"
            if len(hits) == 1:
                body[hits[0]] = new_line
            elif not hits:
                body.insert(insert_at, new_line)        # missing keys go first, in the usual order
                insert_at += 1
            else:
                return _result("manual", existing=existing, reason=f'its Glyphbridge entry sets "{key}" more than once')
        new_text = nl.join(lines[:start] + body + lines[end:])
    try:
        new_data = tomllib.loads(new_text)
    except tomllib.TOMLDecodeError:
        return _result("manual", existing=existing, reason="the changed file would not be valid TOML")
    new_entry = new_data.get("mcp_servers", {}).get(SERVER_NAME)
    if (not isinstance(new_entry, dict) or any(new_entry.get(k) != v for k, v in wanted.items())
            or _without_entry(new_data) != _without_entry(data)
            or (existing is not None and {k: v for k, v in new_entry.items() if k not in wanted}
                != {k: v for k, v in existing.items() if k not in wanted})):
        return _result("manual", existing=existing, reason="the change could not be made without touching other settings")
    return _result("replaced" if existing is not None else "added", new_raw=_encode(new_text, had_bom), existing=existing)


def merge(fmt, raw, wanted, platform, replace=False):
    return (merge_json if fmt == "json" else merge_toml)(raw, wanted, platform, replace)


def entry_text(fmt, wanted):
    """The entry as a person would paste it by hand."""
    if fmt == "toml":
        return toml_block(wanted)
    return json.dumps({"mcpServers": {SERVER_NAME: wanted}}, indent=2, ensure_ascii=False) + "\n"


def is_running(row_running, process_paths):
    """Names of running processes that match a row (process_paths: full executable paths, any case)."""
    hits = []
    for path in process_paths:
        low = path.lower()
        base = low.replace("\\", "/").rsplit("/", 1)[-1]
        for name, part in row_running:
            if base == name and (part is None or part in low):
                hits.append(path.replace("\\", "/").rsplit("/", 1)[-1])
    return sorted(set(hits))


# ------------------------------------------------------------------------------------------------------ the computer ----
class Places:
    """The folders the installer uses. With --home every folder lives inside that one folder."""

    def __init__(self, platform, home=None):
        self.platform = platform
        self.fake = home is not None
        self.home = os.path.abspath(home) if home else os.path.expanduser("~")
        if platform == "win":
            if self.fake:
                self.localappdata = os.path.join(self.home, "AppData", "Local")
                self.appdata = os.path.join(self.home, "AppData", "Roaming")
                self.documents = os.path.join(self.home, "Documents")
            else:
                self.localappdata = os.environ.get("LOCALAPPDATA") or os.path.join(self.home, "AppData", "Local")
                self.appdata = os.environ.get("APPDATA") or os.path.join(self.home, "AppData", "Roaming")
                self.documents = windows_documents() or os.path.join(self.home, "Documents")
            self.scripts = os.path.join(self.documents, "FontLab", "FontLab 8", "Scripts")
        else:
            self.localappdata = self.appdata = self.documents = None
            self.scripts = os.path.join(self.home, "Library", "Application Support", "FontLab", "FontLab 8", "Scripts")

    def join(self, parts):
        base = {"home": self.home, "localappdata": self.localappdata, "appdata": self.appdata}[parts[0]]
        return os.path.join(base, *parts[1:])


def windows_documents():
    """The real Documents folder (it may be redirected, for example to OneDrive). None when it cannot be read."""
    try:
        import ctypes
        from ctypes import wintypes

        class GUID(ctypes.Structure):
            _fields_ = [("Data1", ctypes.c_uint32), ("Data2", ctypes.c_uint16), ("Data3", ctypes.c_uint16),
                        ("Data4", ctypes.c_ubyte * 8)]
        folder = GUID(0xFDD39AD0, 0x238F, 0x46AF, (ctypes.c_ubyte * 8)(0xAD, 0xB4, 0x6C, 0x85, 0x48, 0x03, 0x69, 0xC7))
        out = ctypes.c_wchar_p()
        shell32 = ctypes.WinDLL("shell32")
        shell32.SHGetKnownFolderPath.argtypes = [ctypes.POINTER(GUID), wintypes.DWORD, wintypes.HANDLE,
                                                 ctypes.POINTER(ctypes.c_wchar_p)]
        if shell32.SHGetKnownFolderPath(ctypes.byref(folder), 0, None, ctypes.byref(out)) != 0:
            return None
        value = out.value
        ctypes.WinDLL("ole32").CoTaskMemFree(out)
        return value
    except Exception:
        return None


def process_paths(platform):
    """Full executable paths of the running processes, or None when they cannot be read."""
    try:
        if platform == "mac":
            p = subprocess.run(["ps", "-axo", "comm="], capture_output=True, text=True, timeout=20)
            return [line.strip() for line in p.stdout.splitlines() if line.strip()] if p.returncode == 0 else None
        import ctypes
        from ctypes import wintypes
        k32 = ctypes.WinDLL("kernel32", use_last_error=True)
        k32.OpenProcess.restype = wintypes.HANDLE
        k32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
        k32.QueryFullProcessImageNameW.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR,
                                                   ctypes.POINTER(wintypes.DWORD)]
        k32.CloseHandle.argtypes = [wintypes.HANDLE]
        pids = (wintypes.DWORD * 16384)()
        needed = wintypes.DWORD()
        if not k32.K32EnumProcesses(pids, ctypes.sizeof(pids), ctypes.byref(needed)):
            return None
        paths = []
        for pid in pids[:needed.value // ctypes.sizeof(wintypes.DWORD)]:
            handle = k32.OpenProcess(0x1000, False, pid)        # PROCESS_QUERY_LIMITED_INFORMATION
            if not handle:
                continue
            try:
                buf = ctypes.create_unicode_buffer(1024)
                size = wintypes.DWORD(1024)
                if k32.QueryFullProcessImageNameW(handle, 0, buf, ctypes.byref(size)):
                    paths.append(buf.value)
            finally:
                k32.CloseHandle(handle)
        return paths
    except Exception:
        return None


def is_elevated(platform):
    try:
        if platform == "mac":
            return os.geteuid() == 0
        import ctypes
        return bool(ctypes.WinDLL("shell32").IsUserAnAdmin())
    except Exception:
        return False


def locate_config(row, places, use_path=True):
    """Where a row's config file is. Returns (state, path):
    file (use path) | new (path does not exist yet and may be made) | ambiguous | unknown (installed, no usable file) | absent."""
    spec = row[places.platform]
    found = []
    for parts in spec["candidates"]:
        found += [p for p in sorted(glob.glob(places.join(parts))) if os.path.isfile(p)]
    if len(found) == 1:
        return "file", found[0]
    if len(found) > 1:
        return "ambiguous", found
    installed = any(glob.glob(places.join(parts)) for parts in spec["found"])
    if not installed and use_path and spec.get("path_command") and shutil.which(spec["path_command"]):
        installed = True
    if not installed:
        return "absent", None
    if spec["create"] and len(spec["candidates"]) == 1:
        return "new", places.join(spec["candidates"][0])
    return "unknown", None


def write_atomic(path, data):
    """Write to a temporary file next to the target, then replace the target, so a failure never leaves half a file."""
    tmp = path + ".glyphbridge-tmp"
    with open(tmp, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def backup_name(path, now):
    return f"{path}.glyphbridge-backup-{now:%Y%m%d-%H%M%S}"


def copy_plan(repo, scripts):
    """[(file, status)] for the FontLab files: missing-folder | new | unchanged | changed."""
    if not os.path.isdir(scripts):
        return [(name, "missing-folder") for name in FONTLAB_FILES]
    plan = []
    for name in FONTLAB_FILES:
        target = os.path.join(scripts, name)
        if not os.path.exists(target):
            plan.append((name, "new"))
        else:
            with open(os.path.join(repo, name), "rb") as a, open(target, "rb") as b:
                plan.append((name, "unchanged" if a.read() == b.read() else "changed"))
    return plan


def copy_files(repo, scripts, plan):
    for name, status in plan:
        target = os.path.join(scripts, name)
        if status == "changed":
            shutil.copyfile(target, target + ".glyphbridge-backup")
        if status in ("new", "changed"):
            with open(os.path.join(repo, name), "rb") as f:
                write_atomic(target, f.read())


# --------------------------------------------------------------------------------------------------------- the run ----
def ask(question):
    try:
        answer = input(question + " [y/N] ")
    except EOFError:
        answer = ""
    print()
    return answer.strip().lower() in ("y", "yes")


def venv_python(repo, platform):
    return (os.path.join(repo, "venv", "Scripts", "python.exe") if platform == "win"
            else os.path.join(repo, "venv", "bin", "python"))


def venv_mcp_version(python):
    """The MCP SDK version in the venv, '' when it is not installed, None when that Python does not run."""
    try:
        p = subprocess.run([python, "-c", "import importlib.metadata as m\ntry:\n import mcp\n print(m.version('mcp'))\n"
                            "except ImportError:\n print('')"], capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.SubprocessError):
        return None
    return p.stdout.strip() if p.returncode == 0 else None


def main(argv=None):
    # Send each line at once, also into a pipe: otherwise pip's output (a child process) comes before ours (2832)
    try:
        sys.stdout.reconfigure(line_buffering=True)
    except (AttributeError, ValueError, OSError):
        pass
    argv = sys.argv[1:] if argv is None else argv
    dry = "--dry-run" in argv
    home = None
    if "--home" in argv:
        i = argv.index("--home")
        if i + 1 >= len(argv):
            print("--home needs a folder.")
            return 2
        home = argv[i + 1]
    unknown = [a for a in argv if a not in ("--dry-run", "--home") and a != home]
    if unknown:
        print("Unknown option:", " ".join(unknown), "- the options are --dry-run and --home FOLDER.")
        return 2

    print(f"Glyphbridge installer v{INSTALLER_VERSION}" + ("  (dry run: nothing will be changed)" if dry else ""))
    print()

    # 1. checks ---------------------------------------------------------------------------------------------------
    if sys.platform == "win32":
        platform = "win"
    elif sys.platform == "darwin":
        platform = "mac"
    else:
        print("This installer supports Windows and macOS. FontLab 8 has no Linux version.")
        return 2
    if sys.version_info[:2] < MIN_PYTHON:
        print(f"Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]} or newer is needed; this is Python {sys.version.split()[0]}.")
        print("Install a newer Python from python.org, then run the installer with it.")
        return 2
    if is_elevated(platform):
        print("Please do not run the installer as " + ("Administrator" if platform == "win" else "root") + ".")
        print("Open a normal " + ("PowerShell" if platform == "win" else "Terminal") + " window and run it again.")
        return 2
    repo = os.path.dirname(os.path.abspath(__file__))
    missing = [n for n in (SERVER_FILE,) + FONTLAB_FILES if not os.path.isfile(os.path.join(repo, n))]
    if missing:
        print("These Glyphbridge files are missing next to the installer:", ", ".join(missing))
        print("Download Glyphbridge again and run the installer from its folder.")
        return 2
    places = Places(platform, home)
    if places.fake:
        print("Using", places.home, "in place of your user folder; the running-app check is skipped.")
        print()
    problems = []

    # 2. the server's Python ---------------------------------------------------------------------------------------
    print("1. The server's Python (the folder venv)")
    python = venv_python(repo, platform)
    have = venv_mcp_version(python) if os.path.exists(python) else None
    if os.path.exists(python) and have is None:
        print("   The venv folder exists but its Python does not run (a venv copied from another computer does not work).")
        print("   Delete the folder", os.path.join(repo, "venv"), "and run the installer again.")
        print()
        print("Stopped: nothing else was changed.")
        return 1
    if have == MCP_VERSION:
        print(f"   Ready (MCP SDK {have}): unchanged.")
    elif dry:
        print("   Would " + ("create the venv and " if not os.path.exists(python) else "") + f"install {MCP_REQUIREMENT}.")
    else:
        if not os.path.exists(python):
            print("   Creating the venv ...")
            if subprocess.run([sys.executable, "-m", "venv", os.path.join(repo, "venv")]).returncode != 0:
                print("   Could not create the venv. Stopped: nothing else was changed.")
                return 1
        print(f"   Installing {MCP_REQUIREMENT} ...")
        subprocess.run([python, "-m", "pip", "install", "--disable-pip-version-check", MCP_REQUIREMENT])
        have = venv_mcp_version(python)
        if have != MCP_VERSION:
            print(f"   The MCP SDK is not ready (found: {have or 'nothing'}). Check the internet connection and run the "
                  "installer again. Stopped: nothing else was changed.")
            return 1
        print(f"   Ready (MCP SDK {have}).")
    print()

    # 3. FontLab ---------------------------------------------------------------------------------------------------
    print("2. FontLab's Scripts folder:", places.scripts)
    plan = copy_plan(repo, places.scripts)
    if plan[0][1] == "missing-folder":
        print("   The folder does not exist. Start FontLab 8 once, quit it, then run the installer again.")
        problems.append("FontLab's Scripts folder was not found")
    else:
        if not dry:
            copy_files(repo, places.scripts, plan)
        words = {"new": "Would copy:" if dry else "Copied:", "unchanged": "Unchanged:",
                 "changed": "Would update:" if dry else "Updated (the older copy is kept as <name>.glyphbridge-backup):"}
        for name, status in plan:
            print("  ", words[status], name)
    print()

    # 4. the AI apps -----------------------------------------------------------------------------------------------
    print("3. AI apps")
    running = None if places.fake else process_paths(platform)
    added = []
    now = datetime.datetime.now()
    for row in ROWS:
        state, where = locate_config(row, places, use_path=not places.fake)
        wanted = server_entry(repo, platform, row["fields"])
        label = row["apps"]
        if state == "absent":
            print(f"   {label}: not found on this computer.")
            continue
        if state in ("ambiguous", "unknown"):
            why = ("several config files were found: " + "; ".join(where)) if state == "ambiguous" else \
                "its config file was not found"
            print(f"   {label}: {why}. Nothing changed.")
            print(f"     {row['manual']}. The entry:")
            print("     " + entry_text(row["format"], wanted).replace("\n", "\n     ").rstrip())
            problems.append(f"{label}: added by hand only")
            continue
        raw = b""
        if state == "file":
            with open(where, "rb") as f:
                raw = f.read()
        result = merge(row["format"], raw, wanted, platform)
        print(f"   {label}: {where}")
        if result["status"] == "unchanged":
            print("     Glyphbridge is already set up here: unchanged.")
            continue
        if result["status"] in ("invalid", "manual"):
            print(f"     Nothing changed: {result['reason']}. To add Glyphbridge by hand, use:")
            print("     " + entry_text(row["format"], wanted).replace("\n", "\n     ").rstrip())
            problems.append(f"{label}: not changed ({result['reason']})")
            continue
        busy = [] if running is None else is_running(row[platform]["running"], running)
        if result["status"] == "different":
            print("     It already has a Glyphbridge entry with other values:")
            print("       now:  " + json.dumps(result["existing"], ensure_ascii=False))
            print("       new:  " + json.dumps(wanted, ensure_ascii=False))
        if dry:
            what = {"added": "would add the Glyphbridge entry" + (" (a new file)" if state == "new" else ""),
                    "different": "would ask whether to replace those values"}[result["status"]]
            print("     " + what[0].upper() + what[1:] + (f"; it is running now ({', '.join(busy)}), so a real run "
                                                          "would ask you to quit it first" if busy else "") + ".")
            continue
        if busy:
            print(f"     Not changed: it is running ({', '.join(busy)}). Quit it fully (tray icon too), then run the "
                  "installer again.")
            problems.append(f"{label}: running, not changed")
            continue
        if running is None and not places.fake and not ask(f"     I cannot see which apps are running. Is {label} fully "
                                                             "quit (tray icon too)?"):
            problems.append(f"{label}: not changed")
            continue
        if result["status"] == "different":
            if not ask("     Replace those values with the new ones?"):
                print("     Left as it was.")
                continue
            result = merge(row["format"], raw, wanted, platform, replace=True)
            if result["status"] not in ("replaced",):
                print(f"     Nothing changed: {result['reason']}.")
                problems.append(f"{label}: not changed ({result['reason']})")
                continue
        elif not ask(f"     Add Glyphbridge for {label}?"):
            print("     Left as it was.")
            continue
        if state == "file":
            shutil.copy2(where, backup_name(where, now))
        else:
            os.makedirs(os.path.dirname(where), exist_ok=True)
        write_atomic(where, result["new"])
        print("     Done" + (f" (backup: {os.path.basename(backup_name(where, now))})" if state == "file" else "") + ".")
        added.append(label)
    print()

    # 5. summary ---------------------------------------------------------------------------------------------------
    if dry:
        print("Dry run: nothing was changed.")
        return 0
    print("Next steps:")
    if added:
        print("- Fully quit each app you just set up, its tray or menu bar icon too, and start it again: " + "; ".join(added) + ".")
    print("- Start FontLab 8. To start the Glyphbridge listener automatically from then on, choose once:")
    print("  Scripts > Glyphbridge - start listener automatically every time FontLab starts (toggle on-off).")
    print("- Then ask your AI app, for example: \"Check the FontLab connection\".")
    if problems:
        print()
        print("Not done:")
        for p in problems:
            print("-", p)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
