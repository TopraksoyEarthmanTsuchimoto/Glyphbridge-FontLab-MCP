# Research scripts: drawing missing glyphs in a font's style

Offline and read-only towards fonts; not part of the product. The results: [mental-model/topics/missing-glyphs.md](../../mental-model/topics/missing-glyphs.md).

**How to run.** They need Python with fontTools, numpy, scipy and matplotlib, which the repository's `venv` does not have (FreeCAD's bundled Python has them). They write large files with font outlines beside themselves (`.pkl`, pictures, downloaded fonts), and git ignores only some of these kinds here: **copy the folder to `local/missing-glyph-research/` and run them there, never here.** On the founding PC that folder also holds all data and pictures. They are quick research code: file names link them, and later scripts load earlier ones, so keep them together. Run them in the order below.

**Pilot and drawing trials**
- `pilot.py`: letters from parts of others; its outline helpers serve all other scripts. `sources.py`: general proportions, own letters, sister style.
- `prep.py`, `look.py` (`look_as.py`), `score.py`, `widths.py`: first trial. Each `prep` picks fonts blind and puts the hidden letters into `sealed/`.
- `prep2.py`, `draw3.py`, `look3.py`, `score3.py`: second trial, three fonts.
- `prep6.py`, `repl5.py` (one font replaced), `look6.py`, `open_reh.py`, `mk2.py`, `score6.py`: rehearsal test. It also needs `v1.json` and `reh.json`, the drawings themselves (only in `local/`).
- `guide.py`: which glyph predicts which stroke ending (about 80 s).

**Catalogue**
- `cat_load.py`, `cat_style.py`, `zoom.py`, `sheets.py`: the distinct designs, their styles (corrected by hand in `sheets.py`), every letter as a picture.
- `cat_class.py`, `cat_fix.py`, `cat_table.py`, `cat_look.py`, `cat_page.py`: constructions, corrections by hand, frequencies and test, lookups, the page `catalogue.png`. The hand corrections name designs by number: on another PC the numbers differ.
- `fresh.py`, `pick20.py`, `ask20.py`, `z20.py`, `score20.py`: the test on 20 fonts that programs bring along.
- `gf_list.py`, `gf_get.py`: the newest Google Fonts (network). `exam_make.py`, `truth35.py`, `exam_lib.py`, `objections.py`, `exam_score.py`: the exam for other agents.

**Look-alikes**
- `la_pool.py`, `la_test.py`, `la_pic.py`: the pool, matching by black area, picture.
- `ch_feat.py`, `ch_match.py`, `ch_match2.py` (the version in use), `la_test2.py`, `la_pic2.py`: matching by character, the Bold-finds-Regular test, widths again, `lookalikes2.png`.
- `eye_prep.py`, `eye_score.py`: the eye test. The first picks 12 fonts blind and seals the answers; the second also needs the locked estimates and the person's sorting (only in `local/`).
- `con_prep.py`, `con_score.py`: the construction test, in the same way. Without arguments the first seals candidates and draws them; with numbers it drops those and draws all sheets.

**The critic**
- `crit.py measure` (about four minutes, writes `crit.pkl`), `crit_test.py`, `crit_chk.py`: designers' letters, faults and the old drafts.
- `dr_prep.py` (with `con_prep_seen.py`, the fonts already met), `dr_out.py` (outlines of visible letters), `dr_num.py`, `dr_fix.py`, `dr_score.py`: the drawing test. They also need `dr_draft.py`, the drafts themselves (only in `local/`).

**Cyrillic and Greek**
- `cg_load.py`, `cg_prep.py`, `cg_score.py`: the fonts with all three scripts, the sealed test, its score. `cg_out.py`, `cg_draw.py`, `cg_blind.py`: outlines of visible letters, the drawings and the blind picture. The answers and drawings are only in `local/`. Run them with `-X utf8`.

## The exam's question sheet, to give another agent (ChatGPT, Gemini)

Give it the five pictures `exam/sheet1.png` to `sheet5.png` (35 fonts, seven a page) and this text; do not mention the catalogue.

> You are taking a blind test about type design. Five pictures show 35 fonts, numbered 1 to 35. Each font is shown on two lines: small letters, then capitals, figures and ? & $. Five letters have been left out on purpose: a, g, J, M, Q. From the style of the visible letters, predict how the designer built the five missing letters. Work by eye only; do not search for the fonts. For every font give 9 answers, each exactly one of the listed codes:
> 1. style: "serif", "sans", "slanted serif", "slanted sans" or "hand/display" (handwriting, script, pixel or decorative)
> 2. a_storeys: "2" (two-storey a) or "1" (a round bowl with a stem)
> 3. a_foot: "tail" (a serif, spur or tail sticks out to the right at the foot of the stem) or "none"
> 4. g_storeys: "2" (binocular g with a lower loop) or "1" (one bowl with a hook tail)
> 5. J_foot: "line" (stands on the baseline) or "below" (goes clearly below it)
> 6. J_top: "bar" (a bar or serif at the top) or "plain"
> 7. M_sides: "upright" (outer strokes parallel, allowing for the slant of an italic) or "splayed"
> 8. M_middle: "down" (the middle vertex reaches the baseline) or "above"
> 9. Q_tail: "outside" (touches the bowl or lies outside or below it) or "enters" (cuts into or across the inside of the bowl)
>
> Answer as one JSON object for all 35 fonts: {"1": ["serif","2","tail","2","line","bar","upright","down","outside"], "2": [...], ...}

Save the answer as `exam/answers_NAME.json`; `objections.py NAME` lists the catalogue's objections for a second round, saved as `exam/second_NAME.json`; add NAME to the list in `exam_score.py`.
