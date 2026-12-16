# Kerning research: proposing kerning for letter pairs

Research of 2026-12-16 toward a better kerning tool. **Of its proposals, only design (a), the suggestion, is built** (server 0.126). How kerning is read and written today: [kerning.md](kerning.md). How `measure_pair_spacing` works: [spacing.md](spacing.md).

## Method and limits

- Kerning and outlines were read **from font files** with fontTools, A–Z and a–z only (accents only in the accent test). GPOS `kern` only, not the old `kern` table; class kerning flattened to pairs.
- About 70 installed font files, in rounds (predictions: see the rounds below). FontLab reads, one font: records 3100 and 3102–3106 in [LIVE-TESTS.md](../LIVE-TESTS.md).
- Values are per 1000 units of the em. "Top pairs" is the share of the highest-ranked pairs that the designer kerned by -20 or tighter, taking as many pairs as the font has kerns of -40 or tighter.
- The research scripts are in [scripts/kerning-research](../../scripts/kerning-research/README.md); their data outputs are not committed.

## Findings

- **Fonts agree on which pairs get kerned** (first ten): 140 pairs kerned in at least 8 fonts, 123 with the same sign in all. Mostly T, Y, V, W, L, A, F and P with lowercase and round letters.
- **Mirrors are not symmetric:** in most of those fonts only about 30–45 % of pairs kerned both ways (A:V, V:A) agree within 30 %. Never mirror a value.
- **The closest gap judges a pair far better than the average gap.** Closest gap: the smallest horizontal gap over the heights both glyphs share, which `measure_pair_spacing` reports as `smallest_gap`. On 29 fonts r was 0.78 against 0.33 for a copy of the tool's current rule (depth-limited mean, H and n references). Alone it put 38 % of the top pairs right on 12 mixed-case families not used for tuning.
- **A list of pairs beats shapes for choosing.** The list: how other fonts kerned that exact letter pair.
- **Shapes help with the value**, not with choosing.
- **The closest gap over-kerns when used directly as a value.** Kerning a pair by the whole difference between its closest gap and that of H:H and n:n gave an error of 58 on 11 test families, against 35 for one fixed guess. The scale fitted to designers' values from a near-identical measure was about a third. Used at a quarter of its size, though, it beat every other rule tested that needs no data (design (a), below).

## The shippable case: built from fonts taken as open-licensed (one file states no licence)

Pair list and models from 11 fonts (Noto Serif, Noto Sans, Rubik Regular and Bold, Miriam Libre, Caladea, DejaVu Sans, Linux Libertine, Linux Biolinum, Amiri, Frank Ruhl Hofshi), scored on 11 other families:

| Method | Top pairs | Value error |
|---|---|---|
| Pair list alone | 73 % | 22.8 |
| Straight-line model | 70 % | 20.3 |
| Decision-tree model | 70 % | 18.6 |
| One fixed value | – | 33.1 |

- The tree model beat the fixed value in 9 of the 11 fonts. These fonts kern mostly large pairs, so the errors are larger than in other rounds and do not compare.
- Trained on all 44 fonts of that round, commercial ones included: 78 % and 18.8 (an upper bound).
- **Licences:** values learnt from fonts whose licences are not checked do not ship ([DECISIONS.md](../DECISIONS.md), 2026-12-12). The licence fields of the installed files (read 2026-12-16): OFL (alone or with the GPL) in eight of the 11, Apache 2.0 in Caladea, its own terms in DejaVu, and none in Frank Ruhl Hofshi, which has a copyright line only.
- **Open:** whether values from commercial fonts whose licences have been checked may ship.

## Calibration, classes, accents

- **Calibration:** scaling the model by the median of (designer's value / model's value) over about 50 answered pairs cut the value error from 11.4 to 10.2 (30 fonts) and from 23.4 to 18.3 (10 others, better in only 6). A scale and offset fitted by least squares on a few answers was much worse than none.
- **Classes** from the shapes of the letters' sides: about 2 pairs per entry cost a point or so; about 4 lost much. Within A–Z and a–z this cannot show what classes save on accented letters.
- **Accents** (69 files, base pairs of -20 or tighter or +20 or wider, Latin-1 and Latin Extended-A): the accented pair had the base value in 72 %, none in 26 %, another value in 2 %. In the 45 fonts that do kern accents: the base value in 96 %. Other values were mostly on j and i, then a and e.
- **The accent rule** (the person likes it): an accented letter takes its base letter's kerning, **unless the two would collide** (3100). Avoiding overlap is not enough: in Myriad Pro the designer left a clear gap.
- **Myriad Pro carries its accents through kerning groups** (3100, 3102). Of 137 accented pairs with a base pair to compare, 118 read the very same `class : class` entry as the base pair, 14 read none (all `Ycircumflex`, which is in neither of Y's groups) and 5 read an entry of their own: three `F` + accented `A` pairs with the base value, `T:egrave` (-68 for -71) and `T:agrave` (-36 for -64). The 24 accented-i pairs had no base pair in the set. So where a font has groups, carry the rule by membership, not by copying pair values; a glyph added to a group takes its entries at once (V248 2965–2966, [kerning.md](kerning.md)).

## Tried and dropped

- Removing each letter's habitual spacing from the gaps (median polish): r fell from 0.62 to 0.38; that row and column pattern is the kerning itself.
- Blending the pair list with the tree model: no gain in ranking.
- A clip ceiling calibrated per font, or set from the font's spacing: unneeded with the closest gap.

## The method that has held so far

1. Pick pairs from the open-font pair list.
2. Propose a value from shape measures; label it a starting point.
3. After about 50 answers, rescale the remaining proposals.
4. Carry each value to the accented letters, check each for collision and a visible gap, and flag i and j.

**Not tested:** writing kerning; any of this in FontLab beyond 3100 and 3102–3106; italics live; whether a designer agrees with the proposals; all-capitals fonts (too few to judge); non-Latin letters.

## The rounds: fonts and results

"Held" and "wrong" mark only predictions that the saved session transcript holds as written before their run: round 1's font survey, round 2's first run and round 6. The transcript holds no predictions for the other runs, so those give results only.

**1. Ten Regular fonts:** Minion Pro, Adobe Garamond, Adobe Caslon, Chaparral, Noto Serif, Myriad Pro, Calibri, Noto Sans, Rubik, Verdana.
- Survey. Held: at least 10 installed families have a `kern` table or a GPOS `kern` feature (Tahoma has the table, Georgia the feature).
- Results: shared pairs, A:W and W:a smaller than the rest; geometry r of 0.5–0.7 in nine of ten (Noto Sans lowest, Chaparral next); mirrors mostly disagree; sans fonts fit no better than serifs.

**2. Ten more:** Constantia, Segoe UI, Corbel, Candara, Trebuchet, Caladea, Miriam Libre, Trajan, DejaVu Sans, Georgia.
- Held: the shared pairs have the same sign in nearly all (Trajan 72 of 85); the best clip differs by font.
- Wrong: Trebuchet was to kern at least 100 letter pairs (70); values were to stay within half to one and a half times the first ten's (DejaVu 1.8, Trebuchet 1.5, Candara 0.47); geometry r was to be 0.5–0.7 (0.47–0.83); Trajan was to fit best and fitted worst; Georgia's missing letter pairs were to be a reading bug (its kerning pairs capitals with small caps, 2854–2857).
- Further results: the best clip does not follow the font's own gap (0.6–1.9 times it); ranking by geometry alone put 44 % of the top pairs right; one run was void (a scale fitted on all pairs flagged nothing).

**3. Ten held out:** Minion Italic, Myriad Bold, Nueva Condensed, Bahnschrift, Linux Libertine, Linux Biolinum, Rubik Bold, Tekton Bold, Lithos, Gabriola.
- Removing each letter's habitual spacing hurt; weighting tight spots raised r from 0.55 to 0.75; the best setting was nearly the closest gap (r 0.81, 61 % of top pairs). The value error fell only 4–6 %, no better than a fixed guess. A copy of the tool's rule reached r 0.33.

**4. Fifteen new families:** Rosewood, Javanese Text, Sitka, Charlemagne, Segoe Print, Blackoak, Meiryo, Yu Mincho, Nachlieli, Birch, Giddyup, Arial Black, Amiri, Frank Ruhl Hofshi, Stencil. Rosewood, Charlemagne and Stencil counted as all capitals (x taller than 90 % of H).
- The model with the pair list reached r 0.81 and 78 % of top pairs; the list alone 76 %; the closest gap alone 38 %. Fresh-font values beat a fixed guess on average (12.9 against 17.2), in 8 of 12 fonts. A scale and offset from 50 answers failed; the median ratio gave 11.4, from 12.9.

**5. Fifteen more:** Adobe Hebrew, Adobe Devanagari, Adobe Arabic, Yu Gothic, Reem Kufi, Segoe Script, Mesquite, Poplar, Impact, Palatino, Cooper Black, Hobo, Times New Roman, Arial, Kozuka Mincho.
- The open-font list put 73 % of the top pairs right. Decision trees gained under 2 points on the earlier 44. Classes cost little at 2 pairs per entry (designers' values moved under 5 units) and much at 4. Trained on open fonts only, the value error was 18.6.

**6. Ten untouched files:** Times New Roman, Arial and Palatino (Bold and Italic of each), Segoe Script Bold, Brush Script, Kozuka Gothic, Sans Serif Collection. Mostly siblings of round 5, not independent designs.
- Held: calibration from 50 answers cut the value error by 11–22 %; in fonts that kern accents, 96 % of accented pairs carried the base value (predicted at least 85 %; over all 69 files only 72 %), with exceptions on i and j.
- Wrong: blending the pair list with the trees was to add 2–4 points; it lost 1 on 30 older fonts and gained 2 on 9 new ones.

**Not independent, or unread:**
- Meiryo's Latin follows Verdana (kerning correlation 0.99); the results barely change without it.
- Adobe Hebrew, Devanagari and Arabic carry Minion's Latin kerning (0.98–1.00) and were left out of round 5's scores.
- Impact (0.93 with Nueva Condensed) and Reem Kufi (0.90 with Javanese Text) were under the 0.95 cut and counted.
- Minion Italic, Myriad Bold and Rubik Bold in round 3 are siblings of fonts used for tuning.
- Georgia gave no letter pairs. An earlier run had found that its table kerns capitals against small caps only ([spacing.md](spacing.md) §6), so this was probably not a reading fault.

## Suggestion values: today's rule against the closest gap (2026-12-16)

Measured offline with the server's own measuring code. The copy matched FontLab on record 3100, on record 2994 (Fenix), and on seven Myriad letter pairs (3103). No predictions are recorded for these runs. Values per 1000; A–Z and a–z unless said.

| New rule against today's | 11 families | 29 more fonts |
|---|---|---|
| Median error, pairs the designer kerned | 36.8 → 20.4 | 21.7 → 11.1 |
| Mean error, all pairs | 15.8 → 9.2 | 15.6 → 9.2 |
| Unkerned pairs given 20 or more | 23 % → 13 % | 23 % → 11 % |
| Designers' kerns of 20 or more found | 48 % → 86 % | 44 % → 86 % |
| Suggestions of -20 or tighter that collide | 10.0 % → 0.8 % | 4.7 % → 0.0 % |
| All pairs colliding at the suggestion | 3.6 % → 3.6 % | 1.7 % → 1.0 % |

- **Big kerns** (-60 or tighter): the new rule applies about half the designer's value, today's about a fifth (measured with the first formula).
- **Punctuation** (letters with . , - : quotes, 11 families): kerned 43.2 → 32.6, all pairs 29.7 → 14.7, unkerned given 20 or more 51 % → 21 %. Suggesting nothing scores 3.6 on all pairs. **Figures:** only two fonts kern them; no conclusion, and neither rule knows tabular figures.
- **One italic**, Minion Pro Italic: kerned 19.0 → 7.0, unkerned given 20 or more 46 % → 17 %.
- **References:** self-pairs scored better than H:H with n:n, or references chosen by case (20.6 against 24.1 and 26.7, first formula). Fenix is an exception: with H‑H and O‑O the new rule gives -37 and -45 for W‑A and A‑V against the designer's -48 and -56; with self-pairs -63 and -71.
- **Tried and not taken:** a softened closest gap (no better); zeroing values under 15 (removed a third to a half of designers' kerns); scaling today's rule (found 5 % of kerns); a scale refitted on 10 licence-checked fonts (0.225, no real difference from 0.25); a floor of 0.58 of the H:H / n:n gap (on Myriad's `T`, `V`, `Y` + `idieresis` it would set 113, 99, 88 where the designer set 68, 66, 52).
- **The first formula** took a quarter of the references' kerning too (20.6 and 11.6). It suggested a quarter of a reference pair's own value, so it was replaced; the replacement was chosen after seeing the test fonts. On pairs with a kerned self-pair it is looser than the designers by 4.9 on average.
- **Limits:** the 11 families had been scored before, so neither set is untouched.

## Design (a): the suggestion rests on the closest gap (built in server 0.126)

The user chose to replace today's basis (option (a)) over adding a second value. Listener unchanged.

**Rule.** suggested = mean kerning of the references + 0.25 × (mean smallest gap of the references without kerning − the pair's smallest gap without kerning), rounded to whole units, halves away from zero. References as today: those given, else the pair's own glyphs against themselves. So a reference pair keeps its kerning, and a pair looser than the references is never pulled closer than they are.

**Cases.** No suggestion, with the reason, when the pair or a reference has no height where both glyphs have ink. A collision is reported as today (`collides`, `collision_limit`), not corrected.

**Reply.** `target` becomes the references' mean smallest gap, their mean kerning, the source, and each reference's pair, kerning and smallest gap. `mean_limited_gap`, `depth` and the profile's `limited_gap` stay as measurements; `depth` no longer changes the suggestion (it replaces the 2026-12-12 choice of a depth as the suggestion's basis).

**Text.** The description and the agent instruction say: how the value is computed; that it typically missed the designer by 1–2 % of the em on kerned pairs, asks for about half on big kerns, and gives most unkerned pairs a small value (about 1 in 9 gets 2 % or more); that self-pairs scored better than common references, so references are for a spacing the person wants.

**Tests.** New hand-worked predictions for every measuring case that prints a suggestion; a new fixture for `suggestion_beyond_upm`; new cases for a reference pair keeping its kerning and for no smallest gap; mutations on the share, on the references' kerning and on the old basis.

**Documents.** [spacing.md](spacing.md) §1, §4 and §5 (its Fenix line), [DECISIONS.md](../DECISIONS.md), [CHANGELOG.md](../CHANGELOG.md), [CURRENT-STATUS.md](../CURRENT-STATUS.md), [WHAT-WORKS.md](../WHAT-WORKS.md) after the live check.

**Live check** (read-only, expected values stated in chat first): on Myriad Pro A:V -48, T:o -32, L:T -25, V:A -49, Y:o -48, T:T 38, n:n 0, and with `idieresis` T 19, V 5, Y -3, all three colliding (limits 28, 14, 3); on Fenix W:A -63 and A:V -71, and with H‑H and O‑O -37 and -45. They held as a script on Myriad Pro (3104) and through Claude Code on Myriad Pro and Fenix (3105–3106).
