# Accented letters: where an accent belongs

The offline research of 2026-12-25, what FontLab does itself (AB 4250–4255), and the tool built on both, `build_accented_letters` (the user's choice, [ROADMAP.md](../ROADMAP.md) P2.13), at the end. How a component is placed: [reading.md](reading.md). Which letters a font lacks, and their parts: `find_characters`, [reading.md](reading.md). Scripts: [accent-research](../../scripts/accent-research/README.md).

## What was measured

The accents that designers placed in the installed TrueType fonts: 251 fonts (about 104 families) with at least 20 accented letters built from one base and one accent. A rule had to say where the accent stands while the letter was hidden. Errors are in thousandths of the em, the larger of sideways and upright; each font counts once.

**Limits:** finished fonts, not design files; the anchors are the mark positions in the font file, not the `top` / `_top` a designer puts into a `.vfc`; one accent only (two accents: their own section below); PostScript fonts hold no components and are left out.

## What was found

- **The width is the base letter's** in 98.9 % of the letters.
- **The upright position is nearly always exact** where the same accent stands on a letter of like height elsewhere in the font. Errors are sideways.
- **The base and the accent each shift the place.** Best rule: center of the base, plus how far this base's other accents stand off it, plus how far this accent stands off other bases. With both known: 76 % within 10, 98 % within 40. Without the base's share, on a slightly larger set that holds the letters with a form of their own too: 47 % and 84 %.
- **Where both apply, the font's own accents beat its anchors:** 78 % against 50 % within 10. Where the base or the accent is new to the font, the anchors are better, 49 % against 36 % (only the Western letters known).
- **A font can test itself:** where the rule finds three existing accents within 10, the new letter is within 40 in 99 %.

**The case that matters: a font has only the Western letters (U+00C0–00FF) and needs U+0100–017F.** Own accents where base and accent are known, else anchors, else own accents:

| | placed | within 10 | within 20 | within 40 |
|---|---:|---:|---:|---:|
| all letters | 91 % | 45 % | 67 % | 86 % |
| base and accent both known (one letter in nine) | | 70 % | 85 % | 96 % |
| fonts with mark anchors | 92 % | 49 % | 70 % | 88 % |
| fonts without | 89 % | 36 % | 59 % | 81 % |
| Polish | 94 % | 41 % | 63 % | 83 % |
| Turkish | 100 % | 36 % | 57 % | 81 % |
| Czech | 93 % | 45 % | 69 % | 88 % |
| Hungarian (double acute) | 100 % | 23 % | 30 % | 61 % |

So one letter in three is more than 2 % of the em off: good enough to start from, not to accept unseen.

- **The accent's glyph** (a font can have a flatter one for capitals): the one that letters of the same case use is right in 88 %.
- **Letters with a form of their own:** the caron beside the stem in `ď`, `ľ`, `Ľ`, `ť` and the turned comma over `ģ` follow no such rule. Ogonek and cedilla touch the letter: anchors place them within 40 in 78 %, the font's own cedillas in 62 %. What can be done for them: next section.
- **Unicode takes `Ł`, `ł`, `Ø`, `Đ` and `ı` not apart.** `Đ` and `ı` can still be made from the font's own glyphs (next section).

## Letters that base + accent does not cover (2026-12-25, `forms.py`, `drafts.py`, `drafts2.py`, `western.py`)

The user asked what the tool can do for them instead of leaving them out. 322 fonts (140 families) for how they are made, 240 upright ones (139 families) for places and sizes; each family counts once.

**`Ģ Ķ Ļ Ņ Ŗ` carry a comma, not a cedilla,** although Unicode names it cedilla: the mark is the one of `Ș` in 88 % (`Ķ`, `Ņ`) and the cedilla of `Ç` in 7–8 %. The first proposal, a letter that already carries the same mark, would have given them the cedilla of `Ç`. `Ş` and `Ţ` do carry it (100 % and 90 %).

**One mark serves a whole group:** `Ķ` and `Ņ` share it in 95 %, `ď` and `ľ` in 96 %, `ď` and `ť` in 87 %, `ľ` and `Ľ` in 89 %.

**A stand-in from the font's own glyphs, against the designer's letter.** Place: the center of the mark, sideways and upright, in thousandths of the em. Size: width and height both within a quarter.

| letters | stand-in | place | within 40 | size |
|---|---|---|---:|---:|
| `Ş ş Ţ ţ` | cedilla | centered, upright as it stands | 95, 98, 86, 53 % | 70–89 % |
| `Ą ą Ę ę Į į Ų ų` | ogonek `˛` | right edge at the foot's right edge (`Ų`: centered) | 81, 78, 83, 48, 70, 83, 69, 67 % | 94–100 % |
| `Ģ Ķ ķ Ļ ļ Ņ ņ Ŗ Ș ș Ț ț` | comma at 87 % width, 65 % height | centered, 55 below the baseline | 68–90 % | 56–62 % |
| `ŗ` | the same | the same; designers set it under the stem, about 90 to the left | 12 % | 58 % |
| `ď ľ` | right quote at 87 %, 78 % | 50 beside the stem, top level with it | 80 % | 54 % |
| `Ľ ť` | the same | 115 and 74 beside; `ť` 100 higher | 47, 38 % | 53–56 % |
| `ģ` | left quote at 88 %, 74 % | centered, 55 above | 75 % | 57 % |

- **`Đ` is drawn exactly as `Ð`** in 80 %, **`ı` as `i` without its dot** in 83 %.
- **`Ł ł Đ đ Ħ ħ Ŧ ŧ` mostly keep the base's nodes** (share of families where at least 80 % of them stay: `Ł` 86 %, `ł` 80 %, `Đ` 78 %, `Ħ` 75 %, `Ŧ` 80 %, `ŧ` 86 %, `đ` 55 %, `ħ` 46 %), so a copy of the base plus a bar is the designers' way. No rule for the bar's place, length or slant was measured.
- **`ď` and `ľ` are wider than their base** (medians 69 and 57), `Ľ` and `ť` are not.
- **What a font without the letter has to lend** (173 families with the Western letters): the cedilla 67 of 67, the comma 71 of 71, `Ð` 58 of 58, `i` 27 of 27, the right quote 63 of 67, the left quote 69 of 73; but the ogonek only 31 of 66, the double acute 30 of 65.

**Limits:** sizes and gaps were taken from the fonts they were then tested on; upright TrueType fonts only; a mark merged into the outline could not be measured (about half of the ogonek and cedilla letters, `ę` 74 %). The three fonts of the pictures looked at (Arial, Georgia, Times New Roman) are not a sample.

## What FontLab does itself (Font > New Glyph > Create, AB 4250–4255, [LIVE-TESTS.md](../LIVE-TESTS.md))

- **With a matching pair** (`top` on the base, `_top` on the accent) the accent's anchor lands exactly on the base's, so an offset computed from the two anchors is FontLab's own (4250).
- **Without one,** a lone anchor on either side included, it centers the accent's shape on half the base's advance width, and raises it over a capital by cap height less x-height (4251–4255). In the installed fonts, on the letters above, that is within 10 sideways in 34 %, the font's own accents in 52 %, anchors in 70 %.
- The new letter is made of ordinary components with the base's width. A lone anchor of the base is copied into it (4252).

## The tool, `build_accented_letters` (listener 0.337 / server 0.186)

**Steps.** The agent names the characters; the preview gives a picture and a list; the person corrects (`adjust`) and agrees; the call with `preview=false` builds exactly what was shown. The server remembers the last preview of the font in front. Before the first change the listener compares the base, the accent and their parts with their state in the picture (SHA-1 of width, parts and outline), and the server the two anchors a place rests on. A change of the font's other accented letters is not noticed: what was shown is built.

**Every letter gets one of these:**

1. **Ready:** the place rests on, in this order: a designer's anchor pair (`top` and `_top`); the font's own accents where letter and accent are both in use; the anchors FontLab made (`t.uni0302`); the font's own accents otherwise. Also `Đ` from `Ð`, and `ı` from `i` when its dot is a contour of its own.
2. **Draft:** the letters of the table above, by rules refined since (below), unless anchors place them; and FontLab's own way where the font shows no accent at all. The accent's glyph: the one its group uses already, else the font's own, else a stand-in.
3. **Drawn with the person:** `Ł ł đ Ħ ħ Ŧ ŧ` and letters without parts. The stroke is previewed on the base glyph, so that no bare `L` stands under the name of `Ł`.
4. **One mark first:** the mark's name and the letters it opens up.

**Details that matter:**

- **A stand-in is one new glyph for all letters that use it,** named as in FontLab's own recipes (`Resources/Data/alias.dat`): `commaaccent` (U+0326, the value FontLab ties to that name), `caron.salt`, `commaaccent.salt`. FontLab's recipes borrow the same way: `Dcroat` from `Eth`, `Lcaron` with `quoteright`, `gcommaaccent` with `quoteleft`. A change of the mark in FontLab's window reaches its letters at once; one made by a tool did in the one run tried (4265).
- **An accent built from another glyph** (`acutecomb` from `acute`) is taken apart: `add_component` places plain glyphs only.
- **Accented letters drawn as one outline** count as evidence too, when the base stands in them unchanged.
- **Accents that stand apart from the others when new:** the double acute 38 to the right, the macron 18 and the dot 11 higher (medians).
- **Under a letter** the comma and cedilla hang under the middle of its foot, the lowest 12 %, not of the whole letter, the comma 50 below the baseline (the study's stand-in above had 55) and, under `K`, `R` and `k`, 24, 24 and 19 further left. Sideways within 20 in upright fonts: `ŗ` from 5 % to 66 %, `Ç` from 16 % to 59 %, `ț` from 45 % to 55 %. `N n L l` keep the whole letter. The ogonek is centered under the foot of `I i U` and 41 to the right of it under `e`; elsewhere it ends at the foot's right edge. In an italic the marks follow the lean of the stems.
- **Look closely** (red dot): a rule tried on three letters that exist is off by more than 10; neither letter nor accent in use; no accents at all; `ŗ ť Ľ ę`.

**The tool's own planning against the designers' letters** (243 fonts, 90 families, italics included, reduced to their Western letters; `dump.py`, `judge.py`). The rules and offsets were tuned on these same fonts, so expect a little less elsewhere; when it was run, `ŗ` and `ę` did not carry the look-closely mark yet:

| | within 10 | within 20 | within 40 |
|---|---:|---:|---:|
| ready, no mark | 46 % | 71 % | 89 % |
| ready, look closely | 29 % | 52 % | 77 % |
| draft | 18 % | 41 % | 70 % |

Of the letters asked for 57 % were ready, 27 % drafts, 14 % to draw, 1 % lacked a mark, 1 % could not be planned.

**Live** (BL 4256–4270, [LIVE-TESTS.md](../LIVE-TESTS.md)): 59 letters in 1.8 s in a small font; 1.5 s each in Arial with 4,652 glyphs, so a request stops after about 25 there and the reply names the rest.

## Letters with two accents (server 0.194; `stacks.py`, `stacks_rules.py`, `stacks_judge.py`)

Measured on the 132 installed fonts (36 families) with at least 40 such letters; each family counts once, thousandths of the em.

**How designers build them:**

- **Accents that do not touch stand as in the letters with one:** the tone of `ớ` as in `ó`, the dot of `ậ` as in `ạ` (medians 0). That is 28 of the 60 Vietnamese letters.
- **A tone at a circumflex or breve, the other 32, is a design of its own.** 28 of 33 families set the acute to the right of the circumflex, 22 the grave to its left (7 right, 4 over it); over a breve the tones stand near the middle. Acute and grave are smaller, about 0.78 wide and 0.76 high; hook and tilde nearly full size.
- **The fonts' own anchors do not show this:** in 24 families they put the acute 4 to 75 right of the middle, the finished letters about 190.
- **`â` often changes too:** its circumflex stays within 10 in 56 % of the small letters and 34 % of the capitals, where many flatten it.
- **One pair is alike on all letters of a case:** the place in `ấ` gives `ế` within 40 in 98 %.

**What the tool does,** in this order: the same two accents on another letter of the font, the very same parts when they are components (ready); the same from the other case (draft); the rule, medians of the families (draft): the acute's left edge 36 inside the circumflex's right side, its foot 50 below the circumflex's top; the grave's right edge 55 inside its left side; the hook 55 inside the right side and 68 below; the tilde over the middle, 21 above; over a breve the acute 41 right, the grave 39 left, the hook 8 right and 20 below, the tilde 5 right and 27 above. Two other accents above (`ǖ`, `ḗ`): the second over the middle of the first, 30 above it, with the look-closely mark. Acute and grave are copies at 0.8 × 0.77 (`acute.small`).

**The tool's own planning against the designers' letters** (fonts with these letters taken out; the rule's numbers come from the same fonts, and some families are close relatives, so expect a little less elsewhere):

| | within 10 | within 20 | within 40 |
|---|---:|---:|---:|
| horn and tone, ready | 78 % | 87 % | 94 % |
| one above, one below, ready | 92 % | 94 % | 96 % |
| tone, copied from another letter of the case, ready | 71 % | 86 % | 97 % |
| tone, a capital from the small letter, draft | 17 % | 33 % | 55 % |
| tone by the rule, draft | 7 % | 17 % | 51 % |
| two others above by the rule, draft | 8 % | 18 % | 43 % |

Italics do about as well as upright fonts; moving the tone along the slant did not help. A font with U+0000–017F alone gets 24 of the 60 letters; the rest wait for a hook, a dot below, and `Ơ ơ Ư ư`, which have to be drawn.

**Live** (TA 4415–4423, [LIVE-TESTS.md](../LIVE-TESTS.md)): Georgia, 45 letters, every place as planned from its file; 23 letters in 3.0 s. `shift_points` lists the new letters among those whose accents follow (4423, preview only). Through Claude Code (TD 4424–4428): a macron over a diaeresis, an acute over a macron, each where a separate calculation from the font file put it; `ǖ` corrected and built, then `ȫ ǟ` ready and `Ǖ` a draft after it.

**Open:** several masters; a cedilla or ogonek with another accent; a rule for the stroke; a design file; an italic; other AI apps. Letters with one accent through Claude Code: 4318–4322.
