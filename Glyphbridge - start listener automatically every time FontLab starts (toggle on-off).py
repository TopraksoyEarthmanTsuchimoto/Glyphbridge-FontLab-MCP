"""
Glyphbridge - start listener automatically every time FontLab starts (toggle on-off)
=====================================================================================
Run this file from FontLab's Scripts menu to turn ON or OFF: "the Glyphbridge listener starts automatically every time
FontLab starts". When it is on, no manual start of the listener is needed. Each run flips the setting and shows the new
state in a small message box.

What it changes: FontLab's own startup script, startupScript.py, in FontLab's local data folder (on Windows
%LOCALAPPDATA%\\FontLab\\FontLab 8\\). FontLab runs that file when it starts, and again before every Run in its Scripting
panel. Turning on adds the block below, between its two marker lines, at the end of the file; turning off removes it.
FontLab's own lines stay as they are. Before each change the file is copied to startupScript.py.glyphbridge-backup.
The file is changed only when it starts with FontLab's own first line and holds the block whole or not at all;
otherwise nothing is changed and the reason is shown.

By hand: copy the lines from BLOCK_BEGIN to BLOCK_END below (without the quotes) to the end of that file; to stop it,
delete them again.

This file is also loaded by the listener (glyphbridge_fontlab_mcp_listener.py, since v0.244) for the tool
set_listener_starts_with_fontlab, which asks Yes/No in FontLab before it changes anything. Both use the code below,
so the block cannot differ between the two ways. It never touches a font.
"""

import os
import sys

BLOCK_BEGIN = ("# >>> Glyphbridge: starts the listener automatically every time FontLab starts. "
               "Delete this block to start it by hand again. >>>")
BLOCK_END = "# <<< end of Glyphbridge block <<<"
FONTLAB_FIRST_LINE = "import fontlab, fontgate, PythonQt, FL"
BACKUP_SUFFIX = ".glyphbridge-backup"
TITLE = "Glyphbridge - start listener automatically every time FontLab starts"

# The block. It runs once per FontLab session (FontLab runs startupScript.py again before every Run in the Scripting panel; the
# builtins marker makes those runs do nothing). 3 s after FontLab starts it runs the deployed listener as the Scripting panel
# would, telling it that it was started together with FontLab; a failure is written to FontLab's OUTPUT panel. Research
# 2805-2814 (FontLab 8.9.5, Windows): before the first Run nothing printed reaches the OUTPUT panel, so the line goes straight
# into its text box.
BLOCK_LINES = [
    BLOCK_BEGIN,
    "try:",
    "    import builtins as _glyphbridge_builtins",
    "    if not getattr(_glyphbridge_builtins, '_glyphbridge_started_with_fontlab', False):",
    "        _glyphbridge_builtins._glyphbridge_started_with_fontlab = True",
    "",
    "        def _glyphbridge_note(text):",
    "            def get(obj, name):",
    "                value = getattr(obj, name)",
    "                return value() if callable(value) else value",
    "            try:",
    "                from PythonQt import QtGui as _G",
    "                boxes = []",
    "                for w in list(_G.QApplication.allWidgets()):",
    "                    try:",
    "                        if get(w, 'className') == 'QTextBrowser' and get(w, 'objectName') == 'textOutput':",
    "                            p = w.parentWidget()",
    "                            for _ in range(4):",
    "                                if p is None:",
    "                                    break",
    "                                if get(p, 'className') == 'OutputPanel':",
    "                                    boxes.append(w)",
    "                                    break",
    "                                p = p.parentWidget()",
    "                    except Exception:",
    "                        pass",
    "                if len(boxes) == 1:",
    "                    cur = _G.QTextCursor(get(boxes[0], 'document'))",
    "                    cur.movePosition(_G.QTextCursor.End)",
    "                    if boxes[0].toPlainText() and not boxes[0].toPlainText().endswith('\\n'):",
    "                        cur.insertText('\\n')",
    "                    cur.insertText(text + '\\n')",
    "                    return",
    "            except Exception:",
    "                pass",
    "            print(text)",
    "",
    "        def _glyphbridge_start():",
    "            import os as _os, sys as _sys",
    "            home = _os.path.expanduser('~')",
    "            folder = ((home, 'Library', 'Application Support', 'FontLab', 'FontLab 8', 'Scripts') if _sys.platform == 'darwin'",
    "                      else (home, 'Documents', 'FontLab', 'FontLab 8', 'Scripts'))",
    "            path = _os.path.join(*(folder + ('glyphbridge_fontlab_mcp_listener.py',)))",
    "            try:",
    "                with open(path, 'rb') as f:",
    "                    code = compile(f.read().decode('utf-8'), path, 'exec')",
    "                ns = {'__name__': '__main__', '__file__': path, '_GLYPHBRIDGE_START_MODE': 'fontlab_start'}",
    "                _glyphbridge_builtins._glyphbridge_listener_namespace = ns",
    "                exec(code, ns)",
    "            except Exception as exc:",
    "                _glyphbridge_note('[glyphbridge] The listener could not start together with FontLab: %s: %s (%s)'",
    "                                  % (type(exc).__name__, exc, path))",
    "",
    "        from PythonQt import QtCore as _glyphbridge_QtCore",
    "        _glyphbridge_QtCore.QTimer.singleShot(3000, _glyphbridge_start)",
    "except Exception:",
    "    pass",
    BLOCK_END,
]


def startup_script_path():
    """(path, None) or (None, reason): FontLab 8's startupScript.py. FontLab builds its folder as Qt's GenericDataLocation plus
    FontLab/FontLab 8 (Windows: %LOCALAPPDATA%; seen 2813, where Qt's own app folders pointed elsewhere). macOS: the same rule
    gives ~/Library/Application Support/FontLab/FontLab 8, not yet seen on a Mac."""
    try:
        from PythonQt import QtCore
        paths = QtCore.QStandardPaths
        base = paths.writableLocation(paths.GenericDataLocation)
    except Exception as exc:
        return None, f"the folder of FontLab's startup script could not be found ({type(exc).__name__}: {exc})"
    if not isinstance(base, str) or not base:
        return None, "the folder of FontLab's startup script could not be found (Qt gave no data folder)"
    return os.path.normpath(os.path.join(base, "FontLab", "FontLab 8", "startupScript.py")), None


def _split(text):
    """(lines, newline): the file's own line ending is kept."""
    newline = "\r\n" if "\r\n" in text else "\n"
    return text.split(newline), newline


def read_state(path):
    """{"state": "on" | "off" | "unknown", "path", "reason"?, "block_current"?}. Reads the file only."""
    out = {"path": path}
    if not path:
        out.update(state="unknown", reason="no path was given")
        return out
    try:
        with open(path, "rb") as f:
            raw = f.read()
    except FileNotFoundError:
        out.update(state="unknown", reason=f"FontLab's startup script was not found at {path}")
        return out
    except Exception as exc:
        out.update(state="unknown", reason=f"FontLab's startup script could not be read ({type(exc).__name__}: {exc})")
        return out
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        out.update(state="unknown", reason="FontLab's startup script is not UTF-8 text")
        return out
    lines, _nl = _split(text)
    first = lines[0].lstrip("﻿").strip() if lines else ""
    if first != FONTLAB_FIRST_LINE:
        out.update(state="unknown", reason=f"the file does not start with FontLab's own first line ({FONTLAB_FIRST_LINE!r}), "
                                           "so it is not changed")
        return out
    begins = [i for i, line in enumerate(lines) if line.strip() == BLOCK_BEGIN]
    ends = [i for i, line in enumerate(lines) if line.strip() == BLOCK_END]
    if not begins and not ends:
        out["state"] = "off"
        return out
    if len(begins) == 1 and len(ends) == 1 and begins[0] < ends[0]:
        out.update(state="on", block_current=lines[begins[0]:ends[0] + 1] == BLOCK_LINES)
        return out
    out.update(state="unknown", reason=f"the Glyphbridge block in the file is damaged ({len(begins)} start and {len(ends)} end "
                                       "marker lines), so it is not changed; repair or delete it by hand")
    return out


def set_state(path, on):
    """Turn the block on or off. {"changed": bool, "state_before", "state", "path", "backup"?, "reason"?, "error"?}.
    Nothing is written when the state is unknown or already as asked (an outdated block is replaced when turning on)."""
    before = read_state(path)
    out = {"path": path, "state_before": before["state"], "changed": False}
    if before["state"] == "unknown":
        out.update(state="unknown", error=before.get("reason"))
        return out
    want = "on" if on else "off"
    if before["state"] == want and (not on or before.get("block_current")):
        out.update(state=want, reason=f"it was already {want}; nothing was changed")
        return out
    try:
        with open(path, "rb") as f:
            raw = f.read()
        lines, nl = _split(raw.decode("utf-8"))
        if before["state"] == "on":         # the block's own lines go; everything else stays as it was
            b = next(i for i, line in enumerate(lines) if line.strip() == BLOCK_BEGIN)
            e = next(i for i, line in enumerate(lines) if line.strip() == BLOCK_END)
            lines = lines[:b] + lines[e + 1:]
        if on:                              # at the end of the file, after a line ending
            if lines[-1] != "":
                lines.append("")
            lines = lines[:-1] + BLOCK_LINES + [""]
        new = nl.join(lines).encode("utf-8")
    except Exception as exc:
        out.update(state=before["state"], error=f"the new file could not be prepared ({type(exc).__name__}: {exc}); nothing was changed")
        return out
    backup = path + BACKUP_SUFFIX
    try:
        with open(backup, "wb") as f:
            f.write(raw)
    except Exception as exc:
        out.update(state=before["state"], error=f"the backup could not be written ({type(exc).__name__}: {exc}); nothing was changed")
        return out
    out["backup"] = backup
    try:
        with open(path, "wb") as f:
            f.write(new)
    except Exception as exc:
        out.update(state="unknown", error=f"writing the file failed ({type(exc).__name__}: {exc}); the backup holds the file as it was")
        return out
    after = read_state(path)
    out["state"] = after["state"]
    out["changed"] = raw != new
    if after["state"] != want or (on and not after.get("block_current")):
        out["error"] = (f"the file was written but reads {after['state']} afterwards"
                        + (f" ({after.get('reason')})" if after.get("reason") else "") + "; the backup holds the file as it was")
    return out


def _message(result, on):
    if result.get("error"):
        return f"Nothing was turned {'on' if on else 'off'}: {result['error']}"
    if on:
        return ("ON: from the next FontLab start, the Glyphbridge listener starts automatically every time FontLab starts. "
                "You no longer need to run it from the Scripting panel.\n\nTo turn it off, run this script again.\n\n"
                f"Changed: {result.get('path')}\nBackup: {result.get('backup')}")
    return ("OFF: from the next FontLab start, start the listener yourself from the Scripting panel, as before. "
            "A listener running now keeps running until FontLab closes.\n\nTo turn it on again, run this script again.\n\n"
            f"Changed: {result.get('path')}\nBackup: {result.get('backup')}")


def toggle():
    """The Scripts-menu action: flip the setting, then say what it is now."""
    path, why = startup_script_path()
    if path is None:
        return False, f"Nothing was changed: {why}"
    state = read_state(path)
    if state["state"] == "unknown":
        return False, f"Nothing was changed: {state.get('reason')}"
    on = state["state"] == "off"
    return on, _message(set_state(path, on), on)


if __name__ == "__main__":
    _on, _text = toggle()
    print(f"[glyphbridge] {TITLE}: {_text}")
    try:
        try:
            from PythonQt.QtGui import QMessageBox
        except ImportError:
            from PythonQt.QtWidgets import QMessageBox
        QMessageBox.information(None, TITLE, _text)
    except Exception:
        pass
