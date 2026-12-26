# Missing glyphs: drawing a letter as its designer would

Research of 2026-12-26, all offline, on font files. **Nothing is built, and nothing here was run in FontLab.** Scripts and how to rerun them: [missing-glyph-research](../../scripts/missing-glyph-research/README.md). The measured data, drawings and pictures hold font outlines, so they stay on the founding PC in `local/missing-glyph-research/`, which git ignores.

## The goal, in the user's words

- The agent looks at every capital, small letter, figure and punctuation glyph of the font, forms an understanding of its style, and draws the missing glyphs as the designer would, or very close. The tool should be "extremely powerful".
- **Not wanted:** building a letter from parts of others (`h` from `n` + `l`): "unacceptably crude".
- **Focus:** fonts with one master. So a sister style (Bold, Italic) cannot be counted on.

## Where it stands

| Idea | Result | Decision |
|---|---|---|
| Study every glyph, write the style down, draw, look at it in words, correct | works; most upright letters 6 to 15 % off | the core of the tool |
| List of questions (choices of construction) decided before drawing | the agent was right in 92 % this way; the list's own effect was not isolated | keep |
| Guide: which glyph predicts which stroke ending | clear, corrected a wrong conclusion | keep |
| Left sidebearing from similar letters of the same font | best of the ways tried | keep |
| Two versions where the evidence conflicts | not tested | keep (agent's proposal) |
| Rehearsal on held-back letters | no gain | dropped |
| Widths calculated from all fonts | worse than the eye | dropped as a guide |
| Catalogue of constructions with percentages | hurts a strong agent, helps a weak one | set aside (agent's suggestion; the user went on to item 2) |
| Look-alike fonts (item 2) | small gain, only with a close match | **open: the eye test** |
| Automatic critic (item 3) | not started | next after item 2 |

## Resume here

1. **The user's open question:** in the picture `lookalikes2.png`, which new matches are siblings, which only cousins? The user's distinction: some look-alikes are "similar like a sibling while others are more like a cousin".
2. **The eye test of item 2**, small, only on fonts with a close match: the agent estimates widths and proportions of hidden letters first, then sees the look-alikes' numbers. Three questions: do siblings improve the estimate, do cousins help at all, where is the line? Letters are drawn with and without the numbers only if there is a gain. No gain: drop item 2.
3. **Item 3, the critic:** learn what is normal for weight, width and white space between letters, and flag a draft outside it (a heavy `S` was seen by eye and left in, see the third trial).
4. Then propose the build, once, for all that passed. The user takes the items one at a time.

## Planned design (not approved, not built)

1. **Study:** every glyph page by page as large pictures, with height lines and widths; the agent writes down stroke endings, serifs, contrast, curves, joins, proportions. A few questions to the person (model, purpose, size, letters meant to be unusual). Related signs count: `§ $ & @ ß æ œ`, ligatures, alternates.
2. **Decide:** the list of questions; for each feature the glyphs it rests on, and those that disagree.
3. **Draw** from this font alone; letters with the most evidence first; an approved letter becomes evidence for the next.
4. **Check:** width against related letters, the draft large beside its relatives and in words. Only here do siblings speak, as a check ("in the three closest fonts `s` is 0.86 as wide as `c`; yours is 0.78"): the example numbers are invented.
5. **The person decides;** two versions where the evidence conflicts.

- **Siblings, cousins, strangers:** siblings give numbers, cousins only hints about construction, strangers are not shown. The cousin row is an assumption.
- **What would ship:** measurements only, never outlines. Fonts on the user's own computer could be measured there.
- **Two tools proposed for server 0.205** before the user asked for more study: `study_typeface` and `preview_new_glyph`, both read-only; the second refuses until all pages were seen. Then `create_glyph`, `draw_path`, `set_glyph_width`. Probably no listener change: not checked.
- **Limits known from the code:** `preview_edit` does not take `draw_path`; the drawing tools make cubic curves only, and drawing into a TrueType font was never run ([CHECKLIST.md](../CHECKLIST.md) row 43). The server's Python has neither numpy nor fontTools.
- No File > Save stage is needed, so the work fits Demo mode.

## How the drawings are scored

"Area off" is the area where drawing and original differ, as a share of the original's ink, as placed; "shifted" allows a sideways move. A pure width error costs much: thin strokes that miss each other count twice. 100 is not the maximum.

## Pilot: parts of other letters (296 upright fonts, 43 test families, medians)

| Letter from | Sans | Serif |
|---|---:|---:|
| `h` from `n` + `l` | 0.9 % | 3.1 % |
| `u` from turned `n` | 4.9 % | 11.7 % |
| `d` from turned `p` | 6.0 % | 14.7 % |
| `q` from `d` + `p` | 5.8 % | 11.8 % |
| `E` from `F` + `L` | 5.6 % | 10.1 % |
| `m` from `n` twice | 31.5 % | 17.8 % |

A width correction learned from other fonts helped only `m` (16.2 %, 10.4 %). Where `u` rebuilds well, so do `h d q` (rank correlation 0.76 to 0.85); it says nothing about `m`. The user rejected the approach.

## The drawing trials (blind: names hidden, originals opened after the drawings were final)

**First, one serif font (Adobe Kaiti Std):** `h` 0.6 %, `R` 5.8 %, `s` 35 % (29 shifted), `a` 40 % (30 shifted). The construction was right in all four; `s` and `a` were 34 and 30 units too narrow. `h` followed `n` and `l`, as the designer's does.

**Second, three fonts:**

| Font | Area off |
|---|---|
| Kozuka Gothic Medium (sans; looked like Myriad) | `k` 2.2, `G` 6.6, `s` 8.3, `a` 11.5 % |
| Poplar (heavy display) | `s` 9.7, `a` 12.1, `B` 13.4, `e` 18.0 % |
| Adobe Hebrew Italic | `R` 11.3, `a` 27.8, `g` 43.6, `s` 45.0 % |

- The worst errors were **wrong conclusions, not bad drawing:** the italic `s` ends in drops, as `c x §` do, and was drawn with the beaks of `S`; the hooked foot of Poplar's `a` stood already in `R`.
- **Advance widths by eye: typical error 9 units; calculated from the other letters: 21** (12 letters).

**Third, six fonts, the rehearsal test** (second version in brackets where changed):

| Font | Group | Area off |
|---|---|---|
| Caladea Bold | shown only | `a` 25.3 (25.3), `s` 11.4, `R` 9.3 (10.0) % |
| Patua One | rehearsed | `a` 15.1 (13.3), `s` 11.3 (12.7), `R` 7.3 (6.2) % |
| Jomhuria | shown only | `g` 7.4, `e` 12.9 (9.2), `S` 15.1 % |
| Carlito Bold | rehearsed | `g` 25.6 (21.8), `e` 10.2 (12.9), `S` 10.7 (8.5) % |
| Tekton Bold Oblique | shown only | `a` 62.3 (55.7), `k` 22.7, `S` 67.1 (71.6) % |
| Linux Biolinum Italic | rehearsed | `a` 61.5, `k` 9.1, `S` 32.3 (35.4) % |

- **Rehearsal:** draw two held-back letters unseen, see the comparison, draw the hidden letters again; the other group only saw the two letters. Mean 20.3 to 20.2 % against 25.9 to 25.4 %. Nine letters a group: a small effect could be missed.
- **Large errors:** Tekton's `a` has two storeys (drawn with one), Biolinum's `a` a tail (missed), Tekton's `S` was far too narrow although `s` and `$` are wide, Biolinum's `S` too heavy.

## What else predicts a letter (365 fonts, 76 family groups; typical error, thousandths of the em)

| | Advance | Left bearing | Right bearing | Ink width |
|---|---:|---:|---:|---:|
| general proportions | 21.2 | 14.1 | 13.5 | 28.9 |
| the font's other letters | 12.4 | 3.6 | 5.5 | 14.9 |
| the same letter in a sister style (48 groups) | 6.7 | 10.1 | 9.7 | 23.8 |

On those 48 groups the other letters give 11.6 for the advance. Hardest: `J` 50, `W` 26, `M I` 21, `g` 19.

## The guide: which glyph predicts which stroke ending (353 fonts)

Agreement of the kind of ending (soft, one corner, cut), each family group once; in brackets the share of the commonest kind, the bar to beat. "Lower" is the lower end.

| Ending | Serif (31 groups) | Italic (36) | Sans (47) |
|---|---|---|---|
| `s` upper | (77) `S` 95, lower `S` 91, `G` 88; `c` 59 | (54) `c` 94, `f` 89, lower `§` 87, lower `5 3` 86 | (70) `c G C` 97, `a` 95 |
| `s` lower | (62) lower `S` 92, `S` 91, `s` 84 | (55) `J` 92, `s` 90, `c` 87 | (70) `J` 97, `S` 96 |
| `a` upper | (48) `c` 99, lower `5` 98, lower `3` 97, `?` 94, `§` 89 | (79) `S §` 90 (13 groups) | (74) `c 3` 98, `? 2` 96 |
| `c` upper | (48) `a` 99, lower `3 5` 97 | (49) `s`, lower `§` 94 | (70) `a` 98, `f s` 97 |
| `f` | (53) `j` 94, `y` 92, `J` 90; `C` 46 | (49) `c` 92, `s` 89, `y` 88 | (59) `c` 97, `j` 96 |
| `r` | (51) `a` 82, lower `5` 81, `c` 80 | (46) `j f` 84 | (65) `y 3` 86 |
| `S` upper | (73) lower `S` 99, `s` 95, `G` 93 | (66) `C` 92, `G` 91 | (72) `G` 97, `C` 95 |
| `y` | (46) `j` 99, `f` 92 | (44) `f` 88 | (71) `s c S` 100 (14 groups) |
| `j` | (54) `y` 99, `f` 94 | (48) lower `s 5 3` 87 | (56) `c f a` 96 |
| `2` / `3` upper | each other 95 | each other 96 | `?` 100 / `a` 98 |
| foot of `a` | (60) `u d` 84, `t` 63 | (43) `d l` 90 | (76) `u` 81 |
| foot of `u` | (50) `d` 94 | (54) `n` 100 | (91) `i d` 95 |
| foot of `R` | (90) `K` 94 | (78) `K` 86 | (87) `K` 94 |

- **Corrected:** `§` had looked like the guide for `s`; that holds for italics, in serif fonts it is `S`.
- **Not predictable from inside the font:** the storeys of `g` from `a`; the lower half of a serif `g` resembles no other letter.
- **Limit:** a script counted sharp corners; its sorting was not checked by eye.

## The catalogue of constructions (item 1; 173 distinct installed designs)

Copies and weights of one design count once. Sorted by script, corrected by eye; known leftover errors (Poplar's `a`), and the joints of `k` and `K` are the least certain. Dropped as not sortable: round `w`, spur of `G`. All letters but `8` were looked at; those not listed are nearly always built alike.

Percent in serif (58) / sans (54) / slanted serif (25) / slanted sans (21) / hand or display (15):

| Choice | Forms |
|---|---|
| `a`: storeys | two-storey 100/94/16/50/50; one-storey 0/6/84/50/50 |
| `a`: foot | serif or tail 96/27/92/40/21; no tail 4/73/8/60/79 |
| `g`: storeys | one-storey 11/71/44/80/93; two-storey 89/29/56/20/7 |
| `y`: form | v-form 100/96/84/100/36; u-form 0/4/16/0/64 |
| `k`: joint | leg from the arm 70/71/60/65/36; both at the stem 30/29/24/35/50; loop 0/0/16/0/14 |
| `f`: foot | on the line 96/100/8/60/50; descends 4/0/92/40/50 |
| `t`: foot | curved 100/94/100/100/79; straight 0/6/0/0/21 |
| `l`: foot | plain 10/77/16/70/85; serif both sides 90/4/4/0/0; tail 0/19/80/30/15 |
| `n`: foot | plain 9/100/12/100/86; serif or tail 91/0/88/0/14 |
| `u`: right stem | ends on the line 100/92/100/95/79; none, only the curve 0/8/0/5/21 |
| `e`: bar | level 100/98/8/60/15; slanted 0/2/92/40/85 |
| `v`: form | pointed 100/100/68/100/71; round 0/0/32/0/29 |
| `w`: middle | full height 91/85/80/80/79; shorter 9/15/20/20/21 |
| `G`: bar | bar 97/93/96/95/93; no bar 3/7/4/5/7 |
| `I`: bars | bars or serifs 86/31/92/33/0; plain 14/69/8/67/100 |
| `J`: foot | on the line 47/89/36/90/53; descends 53/11/64/10/47 |
| `J`: top | bar or serif 95/22/92/38/50; plain 5/78/8/62/50 |
| `K`: joint | leg from the arm 59/59/40/48/20; both at the stem 41/41/60/52/80 |
| `M`: sides | upright 79/85/76/86/53; splayed 21/15/24/14/47 |
| `M`: middle | down to the line 93/54/88/52/73; stops above 7/46/12/48/27 |
| `P`: bowl | closed 86/100/80/100/100; open 14/0/20/0/0 |
| `Q`: tail | outside the bowl 72/78/96/95/40; enters the bowl 28/22/4/5/60 |
| `R`: leg | straight, slanting 81/83/92/95/20; upright 9/15/0/5/20; curved 10/2/8/0/60 |
| `W`: middle | full height 91/80/92/71/47; shorter 9/20/8/29/40; crossed 0/0/0/0/13 |
| figures | lining 90/94/76/90/80; old-style 10/6/24/10/20 |
| `0`: inside | empty 100/94/100/86/87; slash or dot 0/6/0/14/13 |
| `1`: foot | serif 88/39/92/67/40; plain 12/61/8/33/60 |
| `3`: top | round 95/85/100/90/60; flat 5/15/0/10/40 |
| `4`: top | closed 93/85/88/90/80; open 7/15/12/10/20 |

- **Clues:** in a slanted sans a slanted bar of `e` went with a one-storey `a` in 8 of 8 designs, a level bar with a two-storey one in 10 of 12; `k` and `K` usually share the joint.
- **Judged by the other families:** the commonest form right in 75 %, by style 83 %, with one clue 85 %. At least 90 % sure in 57 % of cases, then right in 95 %; the rest 61 to 80 %.

### Tested, twice

**20 fonts that programs on the PC had brought along** (`a g J M Q` hidden, 8 choices each, 158 decisions): the agent by eye 92 %, the catalogue 80 %, the catalogue overruling where at least 90 % sure 89 %: all six overrulings were wrong. The agent knew some of the fonts and had studied the catalogue; in the six it knew least it had 89 against 70 %.

**Those 20 and the 15 newest Google Fonts, three agents that did not know the catalogue** (275 decisions; they decided first, then saw its sure objections):

| Agent | Alone | After the objections | 20 older / 15 new, alone | Right in the disputes: agent, catalogue |
|---|---:|---:|---:|---:|
| Opus 5.6 | 85.5 % | 85.5 % | 89 / 81 % | 8, 4 |
| Sonnet 5.6 | 79.6 % | 80.4 % | 84 / 74 % | 9, 5 |
| Haiku 5.5 | 65.8 % | 68.4 % | 73 / 56 % | 0, 14 |

- The catalogue alone was right in 78 to 79 %. Nine answers were changed, all nine for the better. Haiku kept seven wrong ones.
- **The rule set beforehand** (a weaker agent gains at least 3 points, Opus loses nothing) was missed by half a point.
- **A design that uses it only where it helps** (the user's question) looks possible: decide first, let it ask but never overrule, and trust whoever wins the disputes. A font gave less than one dispute, so several fonts would be needed.
- **Open:** whether a weaker agent can draw at all; ChatGPT and Gemini were not run. Each agent ran once; the right answers were set by eye; several new fonts are pixel designs.

## Look-alike fonts (item 2; 281 designs: 173 installed without small capitals, 101 from programs, 15 Google)

**Matching.** First by black area: weight led, Courier got heavy fonts. The user asked for character before weight. Now 13 measures: construction choices 28 %, weight 10, stroke endings 9, slant 9, sharp or rounded corners 8, x-height 7, fixed widths 5, and 4 each for skeleton, letter widths, overall width, contrast, serifs, squareness.

**The Bold must find its own Regular** (186 tests, 57 families, tuned on half; the other half):

| | First | Among five |
|---|---:|---:|
| by black area | 24 % | 46 % |
| by character | 54 % | 85 % |

A version without a 4 % floor reached 62 % and 83 %, but ignored overall width and gave a narrow font wide matches. The test half was seen for both versions. A fault found: fixed-width fonts had excluded each other as "relatives" because their widths are equal.

**Predicting a hidden letter** (typical error, thousandths of the em, test half):

| | Similar letters, same font | All fonts | Look-alikes | Both |
|---|---:|---:|---:|---:|
| ink width | 21.8 | 16.2 | 17.0 | 14.3 |
| advance | 16.9 | 13.1 | 14.7 | 12.7 |
| left bearing | 3.2 | 4.4 | 7.5 | 4.1 |
| height of the middle | 7.3 | 4.2 | 4.7 | 3.8 |

- Both together beat all fonts in 53 of 80 family groups (43 of 81 with the first matching).
- Ink width by closeness of the best match, all fonts / look-alikes / both: closest third 14.0 / 11.3 / 11.9; middle 14.5 / 16.6 / 13.2; poorest 19.0 / 28.7 / 19.7. Hand-drawn and display fonts gain nothing.
- The agent's eye had 9 for the advance, on 12 other letters: not a direct comparison.
- **Weak still:** a bold condensed font beside a light italic, Bahnschrift for a hairline font, no real handwriting for Tekton. Adobe Devanagari and Minion may be relatives the filter missed.

## Lessons of method

- **Memory:** well-known fonts test the model's memory. Use fonts published after its training, hide names, say which look familiar; replace a font whose sister was already uncovered.
- **State the drop rule before the run.** Rehearsal, calculated widths and the catalogue all looked sensible and failed.
- **Compare with the eye, not only with an older calculation.**
- An agent that has studied a tool's data is no neutral test of that tool; a fresh one is.
- Rounded pixel drawings and scripts misjudge some letters: check every sorting by eye, before seeing whom it favours.
