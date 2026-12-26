# Spacing: measuring pairs and suggesting kerning

How `measure_pair_spacing` (server 0.114; the suggestion rests on the smallest gaps since 0.126) works, what was proven live, and its limits, the research for a kerning scan (§6–8), the scan's collision list, `scan_kerning_collisions` (server 0.119, §9), and how likely a flagged pair is in real text (§10). The user's design choices: [DECISIONS.md](../DECISIONS.md), 2026-12-12. How kerning itself is read and written: [kerning.md](kerning.md). Word budget: 6,000 ([MARKDOWN-MAP.md](../MARKDOWN-MAP.md)).

## 1. What it computes

The server computes everything from replies it already trusts: the outline read (`get_glyph_outline`), the advance width and FontLab's sidebearings in that reply, and the kerning `get_kerning` reads. The listener is unchanged and no new FontLab call is made. A call reads the pairs' kerning (and the references') in at most two requests, and each glyph's outline once.

- **Profile of a glyph:** its leftmost and rightmost ink at every whole font unit of its height, and at the exact height of every node and every curve extreme. Lines are interpolated and curves solved exactly (safeguarded Newton steps on pieces that are monotonic in y); cubic and quadratic segments both. Open contours have no ink and are left out, with a note.
- **Profile check:** the profile's extremes must reproduce FontLab's own left and right sidebearings within 0.05 units, the tolerance of the outline read. This makes the measurement rest on FontLab's numbers, not on the server's alone.
- **Raw gap** at one height, where both glyphs have ink: the left glyph's white space (advance width minus its rightmost ink) + the kerning + the right glyph's white space (its leftmost ink). The pair is measured over the heights both ink boxes share. `smallest_gap` is refined to 0.01 units between neighbouring heights; `mean_gap` is the mean over whole-unit heights.
- **Depth-limited gap:** each glyph's white space is measured from its outermost ink (its sidebearing line) and cut off at `depth`; a height where a glyph has no ink counts the full depth. The kerning is added after the cut, so each unit of kerning changes the mean by exactly one unit. Since 0.126 it is a measurement only.
- **Target and suggestion (since 0.126):** `suggested_kerning` is the reference pairs' mean kerning plus a quarter of the difference between their mean smallest gap without kerning and the pair's own, in whole units, halves rounded away from zero as FontLab stores kerning (567–569). The references are those named, else the pair's own glyphs against themselves, which the reply says. So a reference pair keeps its kerning, and a pair looser than the references is not pulled closer than they are. `target` gives the two means (`smallest_gap_unkerned`, `kerning`) and each reference's own. Until 0.125 the suggestion brought the depth-limited mean to the references'; why it changed: [kerning-research.md](kerning-research.md).
- **Collision and distance:** `collides` when the suggestion leaves no horizontal gap at some height, with `collision_limit`; `closest_distance` is the shortest distance in any direction between the outlines (curves flattened into pieces of at most 2 units).
- **Rows:** every 2 % of the em by default (`step`).

## 2. What it refuses, and when it gives no suggestion

Never a gap of 0 in place of a reading. Not measured, with the reason: a composite glyph on FontLab's older read route (that route returns no component ink; the modern route reads components in place), an empty glyph, two glyphs that share no height, a pair whose kerning could not be read. The whole call is refused when its reads come from different fonts or masters. More than 50 pairs, or more than 500 rows (the rows are then left out, the summaries kept), need the person's approval. No suggestion unless every outline involved, the references' included, is `verified` and passes the profile check, and (since 0.126) none when the pair or a reference has ink at no common height.

## 3. Live record (PS 2834–2851, [LIVE-TESTS.md](../LIVE-TESTS.md))

- **Geometry, one master (2837–2842, one run each):** rectangles, a T beside a cubic ring, a "what if" value, the self-pair fallback and an empty `.notdef`: every value as predicted from the agent's own sampling of the exact curves.
- **Two masters (2845–2846, one run each):** on the current master and on a named one that is not current; FontLab's current master stayed.
- **Arial, quadratic outlines (2849, script):** all 256 measurements `verified`.

## 4. The default depth (2849 and 2851, one font)

Since server 0.126 the depth no longer drives the suggestion; this section records the basis of 0.114–0.125.

On Arial, 32 pairs the designer kerned (14 capital, 18 capital–lowercase) were split in two. The depth was chosen on one half from eight values (5 to 30 % of the em) and judged on the other half. 15 % was best (mean distance from the designer's values 55.4 units in 2048 on the tuning half, 53.7 on the other); 10 % gave 62.9, 12.5 % 48.2. At 10 % and below some suggestions for kerned pairs were not negative. The suggestions over-kerned pairs with an open side against a slanted or open shape (L:T, L:Y, L:y, T:y, T:r, T:u) and under-kerned A:V and V:A. So the suggestion is a starting point that needs the designer's eye, and one font is not enough to settle the default.

**Unkerned pairs (2851, the same method with 8 pairs Arial leaves unkerned split into both halves):** at 15 % the tool suggested kerning for all eight (P:a −171, F:a −246; 102.1 units from 0 on average); at 12.5 % 71.9, at 10 % 51.1. Counting every pair, 12.5 % was best on the tuning half (61.9 against 63.1) and on the other half (54.5 against 65.0). Server 0.115's texts quoted 54 units, which holds for kerned pairs only. **Since server 0.116 the default is 12.5 %**, the user's choice after this run and R1 (§6), where 12.5 % beat 15 % in every font; its texts give about 2.5 % of the em and warn about unkerned pairs (V116 2862).

## 5. Limits and open questions

- Horizontal slices: on an italic font they do not follow the slanted sidebearings, so the profile check may fail there for that reason (not tested).
- Until 0.125 the self-pair fallback was loose for a glyph with open sides (2841: −9 against −85 with a reference). With 0.126's rule, self-pairs came closer to designers' kerning on average than common references, on font files ([kerning-research.md](kerning-research.md)); Fenix is an exception (below).
- A suggestion can collide, and the tool does not adjust it: Gabriola's `T:R` was suggested 0 with `collides` true, while it needs at least +72 (`collision_limit`) to leave a gap (2886c, [LIVE-TESTS.md](../LIVE-TESTS.md)). Since server 0.118 the agent is told to say so, name `collision_limit` beside the suggestion and leave the choice to the person, since an overlap can be the designer's intent (the user's choice; as a script 2888; followed in Claude Desktop's chat, 2889).
- On Fenix's capital diagonals (2994, one run, references H‑H and O‑O) the default depth suggested +6 for W‑A and A‑V, where the designer kerned −48 and −56: the opposite direction, 5.4–6.2 % of the em away. Not explained; no other depth or reference was tried ([LIVE-TESTS.md](../LIVE-TESTS.md)). With 0.126's rule: −37 and −45 with H‑H and O‑O, −63 and −71 with self-pairs, as computed from the font file and then run live (3106).
- Not run: a composite on the older route against FontLab, components on the modern route, more than one font tuned, three masters, several fonts open with an unsaved one in front.
- Candidates, none chosen: tuning on more fonts; a different target for pairs with open sides; italic support.

## 6. R1: learning from the designer's decisions (research, 2852–2861)

The user's direction of 2026-12-12 ([DECISIONS.md](../DECISIONS.md)): suggestions consistent with the decisions human designers made. R1 asked whether a pair's kerning can be predicted from the designer's other pairs in the same font. A scratch script read all 2,704 pairs among A–Z and a–z and the 52 outlines, with the server's own code, and judged four predictors on a held-out half ([LIVE-TESTS.md](../LIVE-TESTS.md)):

- **(a) the tool's method of 0.114–0.125,** a fixed depth with references: held-out error about 2.5 % of the em at 12.5 % and 3 % at 15 %; 12.5 % was better in every font. It suggests kerning for nearly every pair: precision 0.02 (Arial), 0.05 (Candara), 0.16 (Gabriola).
- **(b) depth, a no-kerning band and a target per case fitted on the font:** mostly learnt to suggest 0, and missed the kerned pairs.
- **(c1) nearest neighbours:** the weighted kerning of the five pairs whose depth-limited gap profiles are closest. Best of the four in every font; against suggesting 0 everywhere it won only on Gabriola (Arial 3.0 against 1.9; Candara a tie, below). On Gabriola (622 of the letter pairs kerned): error 9.2 units of 4096 on all pairs (0 everywhere: 16.7), 26.6 on kerned pairs, precision 0.79, recall 0.71. On Candara (115 kerned): precision 0.55, recall 0.62, and no better than 0 everywhere over all pairs.
- **(c2) neighbours by profile shape:** between (a) and (c1).

**Limits:** one run per font, letters only, a 50/50 split. c1 needs a font that already holds many of the designer's decisions; a font not yet kerned needs a fallback. Georgia's table kerns capitals against small caps only, so its letters gave nothing to learn from (2854–2857); whether it kerns letters through OpenType feature code is open (K11, [kerning.md](kerning.md) §11). Not designed or built: a choice of the user, one question at a time.

## 7. R2: a kerning scan (research, 2864–2875)

The design ([DECISIONS.md](../DECISIONS.md), 2026-12-12): a scan flags possibly missed and possibly inconsistent pairs from the designer's own look-alike pairs. R2 tested it with a scratch script (not committed) on the server's own read and profile code, read-only ([LIVE-TESTS.md](../LIVE-TESTS.md)). Each font was read once and saved; the tests changed only the script's copy: 10 % of the kerned pairs hidden (list (i) should flag them) or shifted by 3 % of the em (list (ii) should), three samples each, at agreement 0.6, 0.8 and 1.0, with classmates counted separately and once. The script counted a pair as kerned from 1 % of the em, unlike the design (any value other than 0).

- **Look-alikes by side (the engine):** a2:b2, where a2's right side and b2's left side are among the 8 nearest to a's and b's (side profiles every 2 % of the em, cut at 25 %); the 5 nearest such pairs are the evidence. A scan of 11,236 pairs took 0.03 s; reading costs 0.035 s (Arial) to 0.09 s (Gabriola, R2w) per glyph, so about 600 glyphs fit in one call. R1's whole-pair profiles found no more and take about 17 s for 2,704 pairs (2867); a penalty for heights where only one side has ink cut false look-alikes and recall alike (2866).
- **Unkerned look-alikes counted as 0 (2864–2873):** every font's strongest "inconsistent" flags told the designer to remove deliberate kerning: Gabriola `T:A −270`, `P:A −250`; Candara `f:A −41`; Arial `A:V −152`, outvoted by the unkerned accented As; R2w's Cyrillic pairs near −400 (2875). In Arial list (i) found 0–2 % of the hidden pairs, and `Aacute:V` was not flagged.
- **Only kerned look-alikes as evidence (2874, the design since):** no flag told the designer to remove kerning. List (i) found 55 % of the hidden pairs in Gabriola, 47 % in Candara, 23 % in Arial, and flagged `Aacute:V`, `Aacute:T`, `L:Yacute`, `T:d`, `T:q`, `Y:n` and accented copies of kerned pairs (Arial: 22 flags among the letters, 183 with Latin-1). List (ii) flagged 0–1 untouched pairs and found 10–58 % of the shifted values.
- **Classes:** counting classmates once lowered Gabriola's flags (list (i) from 9 to 2 at agreement 0.8, 2865) and changed little in 2874.
- **Limits:** one run per font, letters and Arial's Latin-1; a flag may rest on one look-alike; flags were judged only against hidden and shifted values, never by a designer. Eight accented I's in Arial and 152 of Gabriola's base glyphs read `unverified` and were left out (`verified` since server 0.153, 3623–3626, [reading.md](reading.md)).

**R2w (2875)**, a parallel session's run of the same engine on Gabriola's 854 base glyphs: 488,601 pairs read in 7.4 s, outlines in 76 s; on a held-out half, precision 0.64 and recall 0.72 over all glyphs, 0.84 and 0.72 at high confidence; its ten strongest findings all suggested removing the designer's kerning.

## 8. R3 and R4: the evidence rule, the person's judgment, collisions and pictures (research, 2876–2884)

**R3 (2876–2879)**, on R2's saved data: a pair counts as kerned when its value is not 0, and list (i) needs at least N kerned look-alikes with nearly the same sides. Gabriola's `r:c −40` and `v:o −30` left list (i), and its untouched flags fell from 22 to 2. At N = 1 list (i) found 33 % of the hidden pairs in Gabriola, 40 % in Candara and 28 % in Arial, and flagged 22 untouched pairs in Arial's letters (183 with Latin-1); at N = 2, 10 (21), and at N = 3 none in any font. Two or more look-alikes drop exactly the accented copies of kerned pairs (`Aacute:V` rests on `A:V` alone).
- **The person's judgment:** all 22 of Arial's flags at N = 1 are real misses (the round group `T:d`, `V:q`, `T:C`, `W:c` and the like; the stem group `Y:n`, `T:m`, `W:n` and the like), 10 of them resting on one look-alike. Given after the agent's typographic reading, so not blind. Gabriola's five flags could not be judged from their numbers: a designer judges by eye ([DECISIONS.md](../DECISIONS.md), 2026-12-12).

**R4 (2880–2884)**, collisions and pictures:
- **Collisions** from the saved profiles: a pair whose ink spans overlap at some height at the current kerning. Gabriola: 198 of 2,704 letter pairs, among them `T:R` (the person's picture) and many under its swash `Q`; Candara none; Arial 8 (`f:Y`, `f:V`, `f:W`, `f:T`, `f:f`, `r:w`, `r:f`, `A:A` at the baseline). 0.7–1.2 s per font. The profiles hold only each height's outermost ink, so an overlap of spans is not yet proven touching ink.
- **Pictures:** a scratch rasteriser with Python's standard library alone (curves flattened, nonzero fill, 4 × 4 samples a pixel, PNG) drew lines of glyphs from the outline reads, advance widths and kerning in 0.06–0.09 s; Gabriola's `xpRTRN` matched the person's screenshot by eye, the `T:R` clash and the `Q` tail under `j` and `f` visible. Server 0.117's `render_glyph_line` drew byte-identical to 2884 as a script (2885); in a new Claude Code session the agent received it and the person saw it in the Code tab (2887, 2026-12-14), and in Claude Desktop's chat it shows inside the tool result (2886); not yet tried: other AI apps.

## 9. The collision list: `scan_kerning_collisions` (server 0.119; R5 2890–2896, V119 2897–2901)

**What it does.** Every ordered pair of a named glyph set (A–Z and a–z by default, at most 300 glyphs) is checked at its current kerning. A pair is flagged when it leaves no horizontal gap at some height where both glyphs have ink: §1's raw gap, 0 or less, the measure of `collides` (§5). It reads only: the kerning of every pair in one request, each outline once. The reply holds at most 50 flags, deepest overlap first, with the total; more after the person's yes; a picture of the first 10. Whether the outlines cross, touch or only pass each other comes from §5's closest distance, searched only 1 unit far (`contact`). Remembering a clash marked as intended ([DECISIONS.md](../DECISIONS.md), 2026-12-12) was not built in 0.119; it came with server 0.120 (below).

**Speed (R5).** The exact check of every pair took 9.6 s on Gabriola, where 1,162 of 2,704 pairs pass the sidebearing bound (their smallest sidebearings plus the kerning are 0 or less). A second filter in bands of 1 % of the em found the same 198 flags in 0.08 s (2890b). Reading costs about 0.035 s a glyph; the tool's whole call took 0.4–10.5 s (2897–2901). The closest distance of a deep clash in a complex outline costs about 60 ms unbounded, 20 ms within 1 unit.

**What R5 and V119 showed:**
- Gabriola 198 (the `Q` swash under `J`, `j`, `f`; `f` against capitals at its hook; `T:R`), Arial 8 and 70 with Latin-1 (accented copies; circumflexes that meet, `Icircumflex:Icircumflex`), Arial Italic 12, Bahnschrift 1 (`Y:Y` touching at exactly 0, at +60, on Regular and Light), Candara 0, Segoe Script 923.
- **Intent may outnumber fault in some fonts** (the agent's reading of the counts and pictures, not yet judged by the person): Segoe Script's flags are mostly its joins (`t`'s crossbar reaching back into the letter before), and Gabriola's deepest are its swash `Q`. A scan of such a font needs the remembered "intended" marks of the design.
- **Italic:** all of Arial Italic's letters passed the profile check, so its sidebearings in FontLab are the horizontal ones (2891); §5's doubt about slanted fonts held for none tested.
- **The picture:** at 90 px a line Gabriola's `Q:J` clash was a few pixels wide (2897); at 150 px with the pairs side by side, placed by their ink, the swashes show (2897b). Ink more than 0.35 em below the baseline can run into the next line or past the picture's edge, as in `render_glyph_line`. The picture departs from the design's (every flag, in context, at its current and suggested kerning): the user chose every flag as a bare pair at its current kerning ([DECISIONS.md](../DECISIONS.md), 2026-12-14), built in server 0.120.

**Where an intended mark can live (SR1 2906–2910, names only):** `flPackage.packageLib` (font-wide) and `masterLib` (per master), both documented `dict(name, QVariant)`, and the legacy `fgFont.lib`, an `fgLib` ("Dictionary with font- or glyph-related data"), empty in Bahnschrift; `note` is free text and `setProperty` an object property. Whether `packageLib` is live or a copy, whether the two are one store and whether a write marks the font changed needed a gated probe. **SR2 (2911–2915, listener 0.245):** `packageLib` is a real dict and a copy: a key added to it is kept only when the dict is assigned back (`pkg.packageLib = d`), then it reads back, with no other key touched; the legacy `lib` did not show it (two stores, or a lagging view), and `isChanged` stayed false, so a product write needs the change mark the kerning writes use. Which store is saved, and survival across File > Save, cannot be tested here (Demo mode).

**Server 0.120 / listener 0.246 (V120 2916–2921):** the flags are ranked by §10's tables (common first), every shown flag is drawn, and pairs marked with `mark_intended_collisions` are left out; on Gabriola 60 of 198 flags were common in its five languages and its `Q` swashes fell below them (2919). A mark alone brought FontLab's save question on an unchanged Arial (SQ 2923–2925). **Server 0.165 (IM 3775–3779):** `intended.pairs` gives each marked pair's overlap on the master read, deepest first, and `intended.marks_cover` says with several masters that the marks cover all of them.

**Not yet seen** (it has run in ChatGPT Desktop since, CG 2926–2935): the tool in Claude Desktop's chat; a font whose composites use FontLab's older read route (`not_checked`, stub-tested only); a set near 300 glyphs on a real font.

## 10. R6: likely and unlikely collisions (research, 2902–2905)

The user's direction of 2026-12-14: an agent must tell likely trouble from unlikely trouble, language by language (Gabriola's `Q` swash pairs collide but hardly occur in English). R6 counted letter pairs inside words in twelve public-domain books in English, French, German, Spanish and Italian ([LIVE-TESTS.md](../LIVE-TESTS.md)), and re-ranked R5's flags: tier first (*common*, at least 1 in 10,000 letter pairs; *rare*; *unseen*), then depth.

- **Depth order hides the likely flags:** 40 of Gabriola's 47 English-common flags lie beyond depth rank 50, `T:R` (common in all-caps text in all five languages) at 121. By tier, `T:W`, `R:A`, `T:Y` (caps), `f:l`, `r:y`, `r:v`, `r:w` come first, and the swash pairs, unseen everywhere, last.
- **Language matters:** `f:f` is unseen in Spanish, `r:w` common only in English and German, `r:y` only in English; 31 of Gabriola's flags change between common and unseen.
- **Likely is not faulty:** Segoe Script's common flags lead with its joins (`o:t`, `e:t`), so the intended mark (§9) is still needed.
- **The line is fragile:** `g:y` (145 in 2.2 million English pairs) fell just under it; a reply would need each pair's frequency, not the tier alone.
- **Not known to the tables:** ligatures in the font (`f:l`, `f:f`), proper names, how much text is set in capitals; old spellings and fiction only, a small German sample. Not designed or built at the time; the tables shipped in server 0.120 (§9).

**Widened (R6b, 2905):** twelve more public-domain books, all authors dead by 1955, raised German to 2.0 million letter pairs, French 1.5, Spanish 2.4 and Italian 1.7. English and the swash pairs did not change, but up to 55 of Gabriola's flags moved in one language (Spanish), most from unseen to rare: in a larger sample rare pairs appear through names, loanwords and quotations, so "unseen" only means "not in this sample". Few flags crossed the common line, which held. Roman numerals in chapter headings (`X:V`) inflate capital pairs. A reply may therefore need two tiers, common and uncommon, with each pair's frequency (decided 2026-12-14 and built in server 0.120, §9).

## 11. Possibly forgotten kerning: `find_forgotten_kerning` (server 0.193; FK 4407–4414)

**The rule** is R3's (§8): a pair without a kerning entry is listed when a pair of look-alikes has kerning. a2:b2 counts when a2's right side is among the 8 most like a's, b2's left side among the 8 most like b's, and both differences together are at most 1 % of the em (white space every 2 % of the em, cut at 25 %; the mean over the heights where either glyph has ink). The 5 nearest count, pairs of one kerning entry once; 4 of 5 must agree on closer or wider; the suggestion is the middle of those values. An entry of 0 is a choice (FontLab keeps a typed one, 4228) and is only counted. Largest value first.

**Measured offline** (2026-12-26; 59 installed families with independent kerning, one font each, letters only; `scripts/kerning-research/fk_*.py`):
- It gives exactly the 22 Arial pairs of 2878, all judged real by the person.
- A median of 35 pairs a font, over 50 in 25 of the 59. Of a tenth of the entries hidden on purpose it finds 35 %.
- **How many look-alikes:** one is enough. 9 % of the pairs resting on one are kerned by at least 40 % of the families, 13 % of those resting on more, 2 % of unkerned pairs at random. This share is a rough sign, not a hit rate: it favours pairs everyone kerns.
- **Order:** by size of the value 37 % of the first ten are such pairs, with common letter pairs first 25 % (before classmates were counted once).
- **A looser rule** (the mean instead of the sum) lists 118 a font for 51 % found.
- **Inconsistent values, not built:** a kerned pair against at least two kerned look-alikes, off by 1.5 % of the em: 15 % of values shifted by 3 % found.

**Accented letters** are left out of the look-alikes and compared with their base letter, for every accented letter of the font whose base letter is named (by its Unicode decomposition; letters with a horn are not, since the horn changes the side). Where one lacks kerning it nearly always lacks all of that side (Palatino 99 of 101 sides, Caladea 166 whole and none partly), so letters lacking the same pairs share one entry, with the base letter's kerning group when it has one. Values that would leave no gap are marked, for up to 300 outlines a call and 40 s.

**The picture** follows the design of 2026-12-12: each pair between H or n, now and with the suggested value.
