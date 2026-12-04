# DL4 plan: deleting without `font.update()` (research, listener 0.229)

> **Moved here from `mental-model/DL4-PLAN.md` on 2026-12-04, when DL4 ended; unchanged except for this note and the relative links.** Outcome: DL4a ran as planned (2328–2341), then DL4a2 and DL4a3; no control flattened, because the arming recipe below differs from DL2 round 4's. The rounds were then run with DL2 round 4's recipe as DL4r1 (calibration), DL4r2 (`how=plain`) and DL4r4 (`how=modern`), 2369–2407. DL4b (`notify`) and DL4d (`/debug/trycreate how=notify`) were not run, the user's choice. Records: [LIVE-TESTS.md](../LIVE-TESTS.md) (2328–2407); facts: [topics/fonts-and-sync.md](../topics/fonts-and-sync.md) §8l.

The plan of the DL4 rounds, written 2026-12-04 for a new session. It is a working plan: the results go to [LIVE-TESTS.md](../LIVE-TESTS.md) and [topics/fonts-and-sync.md](../topics/fonts-and-sync.md) §8l, and this file moves to `archive/` when DL4 ends ([MARKDOWN-MAP.md](../MARKDOWN-MAP.md)). Background: DL2 and DL3 ([LIVE-TESTS.md](../LIVE-TESTS.md), 2223–2327); the probe: [CHANGELOG.md](../CHANGELOG.md) 0.229 and [topics/server-and-endpoints.md](../topics/server-and-endpoints.md) §3.

## Rules for every round

- Follow [AGENTS.md](../../AGENTS.md): state each prediction in chat before its call, one GUI action at a time, say what not to touch.
- FontLab runs in Demo mode; DL4 needs no File > Save stage, so it should be completable on this PC.
- Each round starts from a fresh FontLab start: quit FontLab without saving, reopen it, start the listener from the Scripting panel; leave Claude Desktop running. Then touch nothing in FontLab until asked.
- Arming, as in DL3b: the person draws `{p}_a` (Create Blank, one Power Brush stroke, default brush 50), closes its tab, then makes `{p}_b` with Create Blank, opens it and draws one stroke. No tool reads `{p}_a` before the probe.
- Probe targets are named `_nodlg` (the probes ask nothing); the control glyph `_yes` (the person clicks Yes in `delete_glyph`'s question).
- After each round: `finish_changes`, its reminder in bold.

## The read script

Write it to the session's scratchpad and run it with the repository's venv (`python -I script.py <glyph> <test>`). One GET, read only:

```python
import json, sys, urllib.parse, urllib.request
name = sys.argv[1]
req = urllib.request.Request("http://127.0.0.1:8765/glyph/outline?name=" + urllib.parse.quote(name),
                             headers={"X-Glyphbridge-Client": "glyphbridge-research"})
body = json.loads(urllib.request.urlopen(req, timeout=15).read().decode("utf-8"))
nodes = [n for c in (body.get("modern_outline") or {}).get("contours", []) for n in c.get("nodes", [])]
frac = sum(1 for n in nodes if float(n["x"]) % 1 or float(n["y"]) % 1)
print("test", sys.argv[2], "wrapper", body.get("wrapper"), "nodes", len(nodes), "with fractions", frac,
      "smooth", sum(1 for n in nodes if n.get("smooth")), "margins", (body.get("modern_outline") or {}).get("margins"))
for s in ((body.get("elements") or {}).get("shapes") or []):
    print("  shape: is_component", s.get("is_component"), "is_composite", s.get("is_composite"))
```

**Flattened** means: the same node count, 0 nodes with fractions, `is_composite: false`; FontLab's ELEMENTS panel shows a plain contour.

## DL4a (`dl4a_`, 2328–2341): `/debug/trydelete how=plain`

| # | Step | Predicted |
|---|---|---|
| 2328 | `fontlab_status` | listener 0.229 / server 0.102, no font open |
| 2329 | `create_font`, no name | "Unnamed Regular", one master, 1 glyph |
| 2330–2332 | `create_glyph` `dl4a_k`, `dl4a_p1_nodlg`, `dl4a_x2_yes` | each created and synced |
| 2333 | person: draws `dl4a_a`; screenshot with ELEMENTS and numbers | brush row (FontLab's baseline) |
| 2334 | `list_glyphs` | `.notdef`, `dl4a_k`, `dl4a_p1_nodlg`, `dl4a_x2_yes`, `dl4a_a` |
| 2335 | person: closes `dl4a_a`'s tab; makes and draws `dl4a_b`; screenshot | armed |
| 2336 | `/debug/trydelete?name=dl4a_p1_nodlg&how=plain&go=yes` | calls `font.removeGlyph(name)` only; `deleted: true`, 6 → 5; `side_effect_detected: false`; no question |
| 2337 | first read of `dl4a_a` | intact, `built`, brush element |
| 2338 | person: clicks the "Unnamed Regular" tab, no cell; screenshot of the grid | weak: `dl4a_p1_nodlg`'s cell gone, counter x/5 |
| 2339 | control: `delete_glyph dl4a_x2_yes`, person clicks Yes | deleted, mark via `dl4a_k` |
| 2340 | read of `dl4a_a` | flattened |
| 2341 | person: closes all glyph tabs, double-clicks `dl4a_a`'s cell; ELEMENTS | plain contour, 2337's node count |

**Reading the outcome:**
- Intact and the grid drops the glyph: `removeGlyph` alone is a fix candidate; DL4b still runs for comparison.
- Intact but the grid keeps the glyph: a refresh is needed; DL4b and DL4c decide.
- Flattened at 2337: `removeGlyph` itself flattens, unlike FontLab's own delete; DL4c becomes the main candidate.
- The control does not flatten: the glyph was not armed; run the round again as `dl4a2_`.

## The later rounds (planned in full before each starts, the same shape)

- **DL4b** (`dl4b_`): `/debug/trydelete how=notify`.
- **DL4c** (`dl4c_`): `/debug/trydelete how=modern`, the first live call of `flPackage.deleteGlyph`.
- **DL4d** (`dl4d_`): `/debug/trycreate how=notify`, with the grid check for the new glyph.

Then the fix design, the user's choice: which call replaces `font.update()` in `delete_glyph`, `create_glyph`, `set_glyph_unicode` and the legacy width route.
