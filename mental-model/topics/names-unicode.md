# Glyph creation, names and Unicode

**A new glyph's layer (listener 0.127 / server 0.48, live 620–623):** in a font with one master, `create_glyph` also creates the glyph's layer and syncs it; the reply gives `layer_created` and `layer_name_source`. When it cannot, the glyph is still created and `layer_note` gives the reason (live 691a: the first glyphs of a new font while another font is open; such a glyph is not marked; fixed in listener 0.150, where such a glyph gets its layer and the mark, 933, 935). Why: [FONTLAB-API-RULES.md](../FONTLAB-API-RULES.md) §9. Older text below that says a new glyph has no layer describes earlier versions.

> Moved from milestone summary v11 (§8) on 2026-11-01, edited only where the chat-era workflow or a personal path no longer applies. The original section numbers are kept, so older cross-references such as "section 8p" still resolve: [MARKDOWN-MAP.md](../MARKDOWN-MAP.md) lists which file holds each section. Snapshot: [archive/milestone-summary-v11.md](../archive/milestone-summary-v11.md).

## 8. Glyph creation, names and Unicode (live-verified, test font; listener 0.50 / 0.51, server v0.13 to v0.16; server v0.17 and v0.18 stub-tested only at the time, live since, 253–255). Sections 8b to 8h below cover the geometry work of v0.52 to v0.82

**FontLab assigns the codepoint by itself from the name:** `B` 66, `C` 67, `D` 68, `eacute` 233, `uni00E9` 233, `uni0043` 67, `u1F600` 128512, and even LOWERCASE hex: `uni00e8` 232,
`uni00e7` 231. Made-up and suffixed names (`zzcontrol`, `B.alt`, `A.alt`, `m-n_o.p`, `9lives`, `.hidden`) get none. The codepoint is already readable inside the same create call.

**FontLab SKIPS the automatic codepoint when another glyph already holds it** (five observations): `B` created after `B.alt` was given 66; `C` after `uni0043` (67); `eacute` after `uni00E9` (233);
and, in the two early runs, `uni00E9` after `eacute` (233). The new glyph is created with no Unicode. **Lesson:** those two early runs were first read as "FontLab does not map uniXXXX names"
(wrong: `eacute` held 233). A negative live result must be checked for confounders, and a claim recorded only after a controlled run (here: `uni00E9` created on a font where nothing held 233).

**Duplicates by hand:** `set_glyph_unicode` accepts a codepoint another glyph holds, silently; both then report it. The v0.50+ reply names the other holders (`also_held_by`, `duplicate_warning`).

**Removing a value (UC 4271–4313; Claude Code, 4315; 2026-12-25, FontLab 8.9.5, one master, one run each):** `set_glyph_unicode` with 0 removes it since listener 0.339 / server 0.187. Before, it wrote `glyph.unicode = 0`; that leaves U+0000 as a value (`unicodes` [0], `#0000` in FontLab's window), also on a glyph that had none, while the tool reported success. `check_glyph_unicode` and `get_glyph_table` show such a leftover; `find_characters` with `codepoints=["0000"]` lists every one, and 0 repairs it (4299, 4312b). A font can hold U+0000 on purpose (`.null`), so the reply asks first; with a real value behind the 0, that value is set instead, and stays (4310).

**Several values:** FontLab keeps a list (`glyph.unicodes`, 3642, 3645; `flGlyph` has none), the first being `glyph.unicode`. What each call does to it:

| Call on the glyph | Result |
|---|---|
| `unicodes = []` | none, from any list, a leftover 0 included: the same as emptying "New unicode" in FontLab's Rename Glyph, which removes all values (4274, 4279, 4285, 4288, 4293, 4295) |
| `unicode = v` | the first replaced, the others kept (4278); on [0] and on an empty list [v] (4287, 4289); if `v` is there already in another place, it is then there twice (4294) |
| `unicode = 0` | the first becomes U+0000 (4271, 4283, 4286) |
| `unicode = None` | an error, nothing changes (4273, 4284) |
| `killUnicode(v)` | that value goes, the others stay; 0 works on a leftover; an absent value changes nothing (4272, 4275–4277) |
| `addUnicode(v)` | added at the end, never twice (4276, 4296) |

The tool removes all values with 0, replaces the first one otherwise, never leaves a value twice or a 0 behind, and names the ones that stayed. A later value made the first is killed before it is set, so the glyph is never without a value in between (4308, 4309). Several values removed with 0 cannot be put back by a tool: it says so and asks for the person first. FontLab gave a new `uni0000` no value (4311). None of this comes back after FontLab's refresh or a listener restart, and a freed value is given to a new `uniXXXX` glyph again (4280, 4291). With a glyph open in its own tab no outline changed (4307); public code for FontLab 9 warns of that case on saving, which Demo mode cannot show.

**FontLab keeps ONLY `A-Z a-z 0-9 . _ -` in a glyph name and silently strips everything else it is given, then creates THAT glyph:** non-ASCII letters, spaces, and `# / * : + @ ! $ % & ( ) ~ =` were all
stripped (a name ending in a non-ASCII e lost it; `a b` became `ab`; `a#b/c*d:e` became `abcde`; a lone non-ASCII letter became an EMPTY name, a glyph that no tool can address or delete because names must
not be empty). Accepted unchanged: `m-n_o.p`, a leading digit, a leading period, names of 64 and 130 characters (these stay hints in `name_warnings`: no leading digit, no leading period except `.notdef`,
at most 63 characters). Not probed: quotes, backslash, `[ ] { } < > , ; ? ^ |` and the backtick (refused by the safe-set rule anyway).

**What the tools do with this:** the server refuses any name with a character outside the safe set BEFORE calling FontLab, with a message that names the characters, says what FontLab would have created and
gives advice that fits (accented letter -> `eacute` / `uni00E9`; spaces -> `_` or `-`; punctuation -> leave out). The listener check `created_under_other_names` stays as a safety net (live: the error then says
that FontLab DID create a glyph, under which name). When a single-character or `uniXXXX` / `uXXXX` name comes back unencoded, the listener scans for holders (the server passes `scan_unicode`) and the
instruction tells the agent to ask the person, not to set it. For a plain multi-character name that comes back unencoded (it may be an Adobe Glyph List name FontLab skipped, e.g. `eacute`) the instruction
warns about the skip rule. Lowercase-hex names get a hint (convention says UPPERCASE; FontLab maps them anyway; other tools may not). Seen live in its full wording: `create_glyph('uni00e8')` returned the hint naming `uni00E8`, and FontLab assigned 232 (1403, 2026-11-19; one run, one master, Demo mode).

**Marks:** FontLab gives a new glyph `commaaccent` the value U+0326 by its name; `commaaccentcomb`, `commabelow`, `uni0326`, `caron.salt` and `commaaccent.salt`, made after it, got none (4262). Its own list (`Resources/standard.nam`) ties the first four to U+0326.

**Not tested / open:** further values where a tool still reads only the first: `get_kerning`'s text mode, the `.notdef` maturity check, `keep_spacing`'s right-to-left check; no tool adds a second value or removes one of several ([refusals.md](refusals.md)); standard Adobe Glyph List names that FontLab does not map at all (the server cannot tell them
from non-standard names); the stripped-character set beyond the list above; an older listener with a newer server (decided: no practical benefit; the `compatibility_note` and the `unknown` /
`unavailable` replies are stub-tested only); the `scan_error` / unreadable-glyph paths (stub-tested only).

**Renaming a glyph (RG 4135–4143, 2026-12-25, FontLab 8.9.5, one master, one run each, [LIVE-TESTS.md](../LIVE-TESTS.md)).** No tool does it ([DECISIONS.md](../DECISIONS.md)); `create_glyph`'s description gives the agent the steps (4174). FontLab's own **Glyph > Rename Glyph…** with its default ticks:
- carries the new name into components, kerning pairs, kerning groups, automatic-layer recipes (`A+acute` becomes `A.old+acute`) and feature code; outline, width and Unicode stay;
- greys out its button for a name that is in use;
- **empties the feature code when the font's features have never been compiled** (4136, 4142, 4143). After one compile in the Features panel (▶) the code survives, also features added later and not compiled (4139–4141). In Arial, opened from a file, nothing was lost, and alternates were renamed too (4148).

**By API, `flPackage.renameGlyph(fgGlyph glyph, string name, bool rename)`** (RP 4169–4173, by probe, one master): the name changes and components follow; outline, width and Unicode stay. **Kerning pairs, kerning groups, recipes and feature code keep the old name**, whatever the third setting, and no feature code is lost. The third setting is about a name in use: on, the other glyph is moved aside as `name.1`; **off, the other glyph is deleted without a word.** It answers `True` in every case. So a tool that uses it must check that the name is free and update the rest itself; feature code it may not write ([FONTLAB-API-RULES.md](../FONTLAB-API-RULES.md)).

**Duplicating a glyph (DG 4144–4150, 2026-12-25, one master, one run each).** FontLab's own **Glyph > Duplicate Glyph…** makes by default an independent copy: outline, width and anchors, an automatic layer stays automatic; not the Unicode value, not the direct kerning pairs, no feature rule. A tool of our own for this: `copy_outline` ([transforms-and-undo.md](transforms-and-undo.md) §10). FontLab's copy joins the original's kerning groups, **but not a group made by `create_kerning_group` until the Classes panel has been opened once** (4146, 4150).
