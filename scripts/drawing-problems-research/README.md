# Research scripts: drawing problems in installed fonts

Offline and read-only; not part of the product. The results: [mental-model/topics/drawing-problems.md](../../mental-model/topics/drawing-problems.md). They need Python with fontTools, which the repository's `venv` does not have.

- `scan.py [glyphs per font]`: reads the installed Windows fonts with eight processes (500 glyphs a font: about 20 s) and writes `scan.json` into the current folder. Always the basic Latin letters, the rest evenly spread.
- `rules.py`: what a set of rules would report per font, from `scan.json`.
- Known limits of `scan.py`: it looks at five points of a contour only, so it calls contours hidden that show in fonts with overlapping strokes (the variable ones, left out of the results); it counts no one-point contours in PostScript fonts. The tool's rules judge both rightly; in FontLab, though, the tool saw none of the one-point contours of the TrueType fonts tried, since FontLab dropped them on opening.
- `control.py`: runs the scanner on two small fonts with one known problem per glyph.
