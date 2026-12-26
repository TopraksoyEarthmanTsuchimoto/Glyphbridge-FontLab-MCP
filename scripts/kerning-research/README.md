# Kerning research scripts

The programs behind [topics/kerning-research.md](../../mental-model/topics/kerning-research.md), kept so the research can be repeated. **Not part of Glyphbridge**, not tested by `tests/`, and rough: written during one research day, kept as they ran (only paths made general).

- **Python packages:** `fontTools` and `numpy`; `matplotlib` for the two `decide*` scripts. The repository's `venv` does not install them. Run the scripts from this folder.
- **Fonts are not in the repository.** The scripts read installed fonts and need the same ones, listed by round in [kerning-research.md](../../mental-model/topics/kerning-research.md). Without them a script fails or scores fewer fonts.
- **Windows is assumed:** fonts are read from `C:\Windows\Fonts` (Fenix also from the per-user font folder). `fl_read.py` also needs FontLab with the listener running; it only reads.
- **Outputs stay out of git** (`.gitignore` here): they hold kerning read from installed fonts, some of them commercial.
- **Order:** `analyze.py` and `second.py` write the pair data that most later scripts read. `kern_lib.py` and `geom_lib.py` are shared helpers. `suggest*.py` compare suggestion rules; `suggest.py` uses the server's own measuring code.
- Only some were rerun after copying: `analyze`, `second`, `exp`, `learn`, `decide`, `suggest6`, `suggest9`, `suggest10`, `suggest12`, `decide2`, `fl_gap`.
- **`fk_*.py`** (2026-12-26, for `find_forgotten_kerning`, [spacing.md](../../mental-model/topics/spacing.md) §11), in this order: `fk_extract` reads every installed font; `fk_first`, `fk_order` and `fk_rule` try the rule on one font per family; `fk_expect` works out what the tool should list. Only `fk_rule` counts the pairs of one kerning entry once, and only it shifts values both ways for the inconsistent list.
