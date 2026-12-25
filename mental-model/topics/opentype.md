# OpenType features and classes

How FontLab gives the font's feature code, and how `get_opentype_features` reads it. Kerning in that code: [kerning.md](kerning.md) §11. The runs: [LIVE-TESTS.md](../LIVE-TESTS.md), OF 3688–3729.

## What FontLab gives

(OF 3688–3714, 2026-12-24, Arial, Calibri and new fonts, FontLab 8.9.5.)

- **One feature's text is not enough to know its rules.** Arial's `smcp` is three lines between classes (`sub @smcp by @smcp2;`), and `ss02` and `unic` hold only `lookup ss02_unic;`. That block stands in the PREFIX, which `get_prefix()` gives.
- **The classes** the code names stand in FontLab's class list, with the glyph counts of the font file; `getAllGroups()` gives an OpenType class with the kerning flag false and leaves a glyph tag out (3702). It keeps the members' order and repeated names, on which a class : class rule depends: 81 of 81 Arial pairs, and 50 of 161 more, equal the font file's (3705–3707).
- **`get_prefix()`** (listener 0.308) gives FontLab's shared code: first every OpenType class of the panel as `@name = [...];`, then the PREFIX with classes defined in the code, which `getAllGroups()` lacks, and the shared lookups (3703, 3710–3712). In Arial it is 134,403 characters. FontLab writes the text anew for each call, with the current time; an untouched font stayed unmarked (3713, 3714). A font without code gives a template, not an empty text (3709).
- **`font.features` is current except while someone types:** a feature added in the panel shows at once, a typed line only after the cursor leaves the editor; compiling is not needed (3700, 3701).
- `flPackage.featuresContainer()` is documented to return a plain `flObject` (names only, 3698).
- **For a finished font the code is FontLab's own rewriting of the font's tables, and one kind of rule loses its detail** (3716, 3717): a contextual rule that replaces several glyphs, a list among them, names one result where the file has one for each glyph of the list.

## The tool (listener 0.309, server 0.158; mark classes since 0.159)

- **The listener** (`GET /font/features?part=prefix`, `part=code&start=I`) gives the text of the font in front whole, in portions of at most 400,000 characters or 1 s, and nothing else. The calls: `keys()`, `has_key(tag)`, `get_feature(tag)`, `get_prefix()`.
- **The server** reads the code statement by statement and answers four questions: the overview; one feature's code with the shared lookups it uses; the substitutions that name a glyph; a class's glyphs. The agent gets FontLab's own statements, in pages of 200 (at most 500) and about 20,000 characters.
- **Classes come from the code alone,** the panel's OpenType classes included, so FontLab's class list is not needed.
- **Mark classes** are made by `markClass` statements, each adding glyphs, and not by `@name = [...]`. Server 0.158 passed them over and called them undefined (3725); since 0.159 they are read. In Arial (70 names) and Calibri (139) every one holds the same glyphs as a mark class of the font file. Three classes of each file are missing from the code, because no feature uses their lookups.
- **A lookup is followed to its features,** also when only a contextual rule calls it (`only_in_context`). Script and language are given as the code writes them.
- **Never "none" when something could not be followed:** an undefined class or lookup, one defined twice, an included file, a variation block and code that does not close are named in `not_determined`.
- **FontLab's Rename Glyph can empty feature code** that was never compiled: [names-unicode.md](names-unicode.md).
- **Left out:** position rules (kerning, marks) are counted, not listed; what an app switches on and what FontLab exports are not read.
