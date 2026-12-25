# Glyph creation, names and Unicode

**A new glyph's layer (listener 0.127 / server 0.48, live 620–623):** in a font with one master, `create_glyph` also creates the glyph's layer and syncs it; the reply gives `layer_created` and `layer_name_source`. When it cannot, the glyph is still created and `layer_note` gives the reason (live 691a: the first glyphs of a new font while another font is open; such a glyph is not marked; fixed in listener 0.150, where such a glyph gets its layer and the mark, 933, 935). Why: [FONTLAB-API-RULES.md](../FONTLAB-API-RULES.md) §9. Older text below that says a new glyph has no layer describes earlier versions.

> Moved from milestone summary v11 (§8) on 2026-11-01, edited only where the chat-era workflow or a personal path no longer applies. The original section numbers are kept, so older cross-references such as "section 8p" still resolve: [MARKDOWN-MAP.md](../MARKDOWN-MAP.md) lists which file holds each section. Snapshot: [archive/milestone-summary-v11.md](../archive/milestone-summary-v11.md).

## 8. Glyph creation, names and Unicode (live-verified, test font; listener 0.50 / 0.51, server v0.13 to v0.16; server v0.17 and v0.18 are stub-tested only). Sections 8b to 8h below cover the geometry work of v0.52 to v0.82

**FontLab assigns the codepoint by itself from the name:** `B` 66, `C` 67, `D` 68, `eacute` 233, `uni00E9` 233, `uni0043` 67, `u1F600` 128512, and even LOWERCASE hex: `uni00e8` 232,
`uni00e7` 231. Made-up and suffixed names (`zzcontrol`, `B.alt`, `A.alt`, `m-n_o.p`, `9lives`, `.hidden`) get none. The codepoint is already readable inside the same create call.

**FontLab SKIPS the automatic codepoint when another glyph already holds it** (five observations): `B` created after `B.alt` was given 66; `C` after `uni0043` (67); `eacute` after `uni00E9` (233);
and, in the two early runs, `uni00E9` after `eacute` (233). The new glyph is created with no Unicode. **Lesson:** those two early runs were first read as "FontLab does not map uniXXXX names"
(wrong: `eacute` held 233). A negative live result must be checked for confounders, and a claim recorded only after a controlled run (here: `uni00E9` created on a font where nothing held 233).

**Duplicates by hand:** `set_glyph_unicode` accepts a codepoint another glyph holds, silently; both then report it. The v0.50+ reply names the other holders (`also_held_by`, `duplicate_warning`).

**Clearing:** setting a codepoint to 0 clears it (FontLab then reads back none). Until listener 0.51 the tool compared the re-read `None` with 0 and reported a failure although the codepoint HAD been cleared.

**FontLab keeps ONLY `A-Z a-z 0-9 . _ -` in a glyph name and silently strips everything else it is given, then creates THAT glyph:** non-ASCII letters, spaces, and `# / * : + @ ! $ % & ( ) ~ =` were all
stripped (a name ending in a non-ASCII e lost it; `a b` became `ab`; `a#b/c*d:e` became `abcde`; a lone non-ASCII letter became an EMPTY name, a glyph that no tool can address or delete because names must
not be empty). Accepted unchanged: `m-n_o.p`, a leading digit, a leading period, names of 64 and 130 characters (these stay hints in `name_warnings`: no leading digit, no leading period except `.notdef`,
at most 63 characters). Not probed: quotes, backslash, `[ ] { } < > , ; ? ^ |` and the backtick (refused by the safe-set rule anyway).

**What the tools do with this:** the server refuses any name with a character outside the safe set BEFORE calling FontLab, with a message that names the characters, says what FontLab would have created and
gives advice that fits (accented letter -> `eacute` / `uni00E9`; spaces -> `_` or `-`; punctuation -> leave out). The listener check `created_under_other_names` stays as a safety net (live: the error then says
that FontLab DID create a glyph, under which name). When a single-character or `uniXXXX` / `uXXXX` name comes back unencoded, the listener scans for holders (the server passes `scan_unicode`) and the
instruction tells the agent to ask the person, not to set it. For a plain multi-character name that comes back unencoded (it may be an Adobe Glyph List name FontLab skipped, e.g. `eacute`) the instruction
warns about the skip rule. Lowercase-hex names get a hint (convention says UPPERCASE; FontLab maps them anyway; other tools may not). Seen live in its full wording: `create_glyph('uni00e8')` returned the hint naming `uni00E8`, and FontLab assigned 232 (1403, 2026-11-19; one run, one master, Demo mode).

**Not tested / open:** secondary codepoints outside `get_glyph_table`, which lists them since server 0.155 (`glyph.unicodes` reads as a plain list of ints, right on four Arial glyphs, 3645, and as empty when there is none; `flGlyph` has no codepoint member, 3642; the scan reads only the primary `glyph.unicode`); standard Adobe Glyph List names that FontLab does not map at all (the server cannot tell them
from non-standard names); the stripped-character set beyond the list above; an older listener with a newer server (decided: no practical benefit; the `compatibility_note` and the `unknown` /
`unavailable` replies are stub-tested only); the `scan_error` / unreadable-glyph paths (stub-tested only).

**Renaming a glyph (RG 4135–4143, 2026-12-25, FontLab 8.9.5, one master, one run each, [LIVE-TESTS.md](../LIVE-TESTS.md)).** No tool does it ([DECISIONS.md](../DECISIONS.md)); `create_glyph`'s description gives the agent the steps (4174). FontLab's own **Glyph > Rename Glyph…** with its default ticks:
- carries the new name into components, kerning pairs, kerning groups, automatic-layer recipes (`A+acute` becomes `A.old+acute`) and feature code; outline, width and Unicode stay;
- greys out its button for a name that is in use;
- **empties the feature code when the font's features have never been compiled** (4136, 4142, 4143). After one compile in the Features panel (▶) the code survives, also features added later and not compiled (4139–4141). In Arial, opened from a file, nothing was lost, and alternates were renamed too (4148).

**By API, `flPackage.renameGlyph(fgGlyph glyph, string name, bool rename)`** (RP 4169–4173, by probe, one master): the name changes and components follow; outline, width and Unicode stay. **Kerning pairs, kerning groups, recipes and feature code keep the old name**, whatever the third setting, and no feature code is lost. The third setting is about a name in use: on, the other glyph is moved aside as `name.1`; **off, the other glyph is deleted without a word.** It answers `True` in every case. So a tool that uses it must check that the name is free and update the rest itself; feature code it may not write ([FONTLAB-API-RULES.md](../FONTLAB-API-RULES.md)).

**Duplicating a glyph (DG 4144–4150, 2026-12-25, one master, one run each).** FontLab's own **Glyph > Duplicate Glyph…** makes by default an independent copy: outline, width and anchors, an automatic layer stays automatic; not the Unicode value, not the direct kerning pairs, no feature rule. A tool of our own for this: `copy_outline` ([transforms-and-undo.md](transforms-and-undo.md) §10). FontLab's copy joins the original's kerning groups, **but not a group made by `create_kerning_group` until the Classes panel has been opened once** (4146, 4150).
