# Research scripts: where accents stand in installed fonts

Offline and read-only; not part of the product. The results: [mental-model/topics/accented-letters.md](../../mental-model/topics/accented-letters.md). They need Python with fontTools, which the repository's `venv` does not have.

- `scan.py`: reads the accented letters of the installed Windows fonts with eight processes (about 7 s) and writes `scan.json` beside itself. That file holds font data: git ignores it, never commit it.
- `rules.py`: three simple rules, one letter hidden at a time.
- `rules2.py`: the rule with a share for the base and one for the accent.
- `rules3.py`: that rule against anchors on the same letters, and whether a font can test itself (about 45 s).
- `rules4.py`: the rule as proposed, when only the Western letters are known; by basis, accent and language.
- `rules5.py`: the same letters, sideways only, against FontLab's own placement without anchors.
- `forms.py`: how the letters are made that base + accent does not cover (4 s); writes `forms.json` (font data, ignored by git). `forms_report.py` prints it.
- `drafts.py`: stand-ins from the font's own glyphs against the designers' letters, unsized; which letters share a mark; the bar letters.
- `drafts2.py`: the same stand-ins at the size designers use, and a picture `drafts.png` (font outlines, ignored by git). Family names after the command choose the fonts of the picture, for example `Arial Georgia`.
- `western.py`: what fonts that lack these letters have to lend.
- `dump.py`, then `judge.py`: the server's own planning, run on font files reduced to their Western letters, against the designers' letters. `dump.py` needs fontTools (7 s, 84 MB of font data into `fonts/`, ignored by git); `judge.py` runs with the repository's `venv` (5 s), and takes every n-th font with a number after it.
- `stacks.py`: letters with two accents, after `dump.py`: which parts stay as in the letters with one, and where the second stands (3 s, the repository's `venv`); writes `stacks.json` (font data, ignored by git). `stacks_rules.py`: rules for the 32 letters with a tone at a circumflex or breve, each family judged by the others. `stacks_judge.py`: the server's own planning of them, on fonts that lost these letters (6 s).

Each later script loads the parts it needs from the earlier ones, so keep them in one folder.
