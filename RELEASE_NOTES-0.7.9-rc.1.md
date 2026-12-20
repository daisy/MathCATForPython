# MathCAT 0.7.9-rc.1 -- release candidate

> **These notes were written with AI help (Claude) from the MathCAT pull requests and
> the 0.7.9-beta.1 notes.** The pull requests in [daisy/MathCAT](https://github.com/daisy/MathCAT)
> are the source of truth.

This release candidate builds against MathCAT's `rc-0.7.9` branch (MathCAT version
`0.7.9-rc.1`). In NVDA it is add-on version **0.7.9** on the **beta** channel, because
NVDA needs plain version numbers.

## What changed since 0.7.9-beta.1

* **Persian** — new language: speech and navigation.
* **Congruences** — "a ≡ b (mod n)" and "a ≡ b mod n" are spoken as congruences in many languages, and "mod" is spaced correctly in LaTeX, ASCIIMath, CMU and Swedish braille.
* **Language updates** — Japanese (US customary units, set and trig names, equilibrium arrows), Spanish (decimal separator said as a word, "módulo", names in the arrow and operator blocks), Russian (repeating decimals, derivatives, one-sided limits, currencies, chemistry), Polish, Swedish, Norwegian and Hungarian.
* **Braille** — Nemeth checked against the 2022 code examples; UEB checked against GTM 1.7, BANA 2026 and GTM Section 3 (2018 update); CMU gets "/" as "such that", ordinals, abbreviated forms, negated relations, aleph and the universal set.
* **Navigation** — switching to Character mode keeps your place; a new expression clears the placemarkers; the braille highlight is right for nodes made by an intent and for table row separators.
* **Fixes** — SAPI 5 pause tags; every equilibrium arrow is spoken in chemistry; an intent with no arguments on an `mrow` is treated as a single item; Language: Auto decides "/" means "such that" from the detected language, and switching languages that share rule files is faster.
* **NVDA add-on** — Language: Auto finds the language for each expression; the math braille region is updated in place.

## Everything since 0.7.7

### User-facing highlights

| Area | Since 0.7.7 |
| ---- | ----------- |
| Speech | New languages: **Japanese**, **Simplified Chinese** and **Persian**. Big updates to **Spanish**, **Norwegian**, **Russian**, **Polish**, **Hungarian** and **Swedish**. Long division and stacked addition/subtraction are spoken in every language. Congruences such as "a ≡ b (mod n)" are spoken as congruences |
| Braille | Many **Nemeth** fixes, checked against the 2022 Nemeth code examples; **UEB** updated to the latest Guidance for Technical Material (GTM); much better **CMU** coverage; script letters fixed in every braille code |
| Navigation | Systems of equations are navigated one equation at a time; things that say nothing are skipped; long division and stacked arithmetic can be navigated by digit, row and column |
| NVDA addon | **Language: Auto** now finds the language for each expression; the math braille is updated in place; released on NVDA's **beta** channel |
| Reliability | Very large or deeply nested math can no longer make MathCAT hang |

### Speech (all languages)

* **Elementary math** — long division and stacked addition, subtraction and multiplication (`mstack` and `mlongdiv`) are spoken, with carries, borrows and repeating decimals.
* **Congruences** — "a ≡ b (mod n)" and "a ≡ b mod n" are spoken as congruences ("a is congruent to b modulo n").
* **Inverse functions** — f⁻¹(x) is read as an inverse function for any function name. "arc" is only said for trig functions, so "arc f" and "arc the log of x" are gone.
* **Functions** — (g/f)(x) and (fg)(x) are read as a function applied to x. ISO names such as arsinh are read like arcsinh.
* **Units** — no extra "times" before a unit, so "(1.2 ± 0.1) m" no longer says "times metres".
* **Scripts** — when there is only one pair of scripts before or after the base, an empty script is no longer read as "none".
* **Italic h** — read as "h", not as the Planck constant.
* **Chemistry** — every equilibrium arrow is spoken, including the new Unicode 17 arrows and the ones MathJax 4 makes; "(ac)" is recognized as aqueous in Spanish and Portuguese.
* **Tables** — the number of rows and columns comes from the table itself, so row labels are not counted as a column.
* **SAPI 5 voices** — pause tags are now correct, which fixes speech problems with some SAPI 5 voices.
* **Language: Auto** — the detected language is used for language-specific choices, such as whether "/" means "such that"; switching between languages that share rule files is faster.

### Speech (by language)

* **Persian** — new: speech and navigation for ClearSpeak and SimpleSpeak, with Persian and Arabic-Indic digits.
* **Japanese** — new: speech reviewed for the Open JTalk voice; elementary math, calculus, Roman numerals, units (including US customary units), set names and trig names.
* **Simplified Chinese** — new: complete speech and navigation, using Mainland terms.
* **English** — "!!" is "double factorial"; unfenced tables no longer say "comma" between rows; "1 columns" is now "1 column"; the AM and PM symbols are read as "am" and "pm"; derivatives, partial derivatives and other calculus are read better.
* **Spanish** — a large update: units and currencies ("$" is "peso"), ordinals and fractions, dates and times, chemistry, function names used in the CMU, "de el" becomes "del", the decimal separator is said as a word ("1 coma 5"), and "mod" is "módulo".
* **Norwegian** — a large update: units and currencies, matrix row and column separators, calculus and derivatives.
* **Russian** — the Russian rules were merged and extended: calculus, repeating decimals such as 0,58(003), one-sided limits, currencies, chemistry, and the letter ё.
* **Polish** — derivatives, repeating decimals, tables, and the ClearSpeak functions setting.
* **Hungarian** — brought up to date with English: elementary math, calculus, congruences and units.
* **Swedish** — most rule files updated; a crash was fixed.
* **French** — navigation rules reviewed.
* **Chinese (Traditional)** — inverse functions are read as inverse functions.
* **Vietnamese** — units after a number are read correctly.

### Navigation

* Each language's navigation words now come from one shared set of navigation rules.
* A system of equations is navigated one equation at a time, and zooming into an aligned equation goes one level at a time.
* Things that say nothing (such as invisible operators) are skipped when zooming and moving.
* In Simple mode, zooming into a table row no longer says the column twice.
* Switching to Character mode keeps your place; the second press of "toggle speech mode" turns speech back on; a new expression clears the placemarkers.
* The braille highlight follows the navigation node more accurately.

### Braille

* **Nemeth** — checked against the 2022 Nemeth code examples (characters, units and abbreviations, omissions, print spaces, negated signs); bold signs, styled letters (Greek, Russian, italic, Fraktur) and arrows are fixed.
* **UEB** — updated to GTM Section 3 (2018 update), GTM 1.7 and BANA 2026 guidance: where grade 1 indicators go, the ellipsis, arrows, and script letters.
* **CMU** — many additions: a space between a number and its unit, more symbols (angles, °C, negated relations, aleph, the universal set), ordinals, "/" as "such that", and abbreviated forms.
* **Script letters** — fixed in Vietnamese, French, CMU, Russian and Swedish braille (some came out as hex codes).
* **Russian** — spaces become braille blanks.
* **LaTeX and ASCIIMath** — chemistry scripts such as H₂O and Na⁺ are written correctly, and "mod" is spaced from its operands.
* An undefined character is written as `\xhhhh`.

### NVDA addon (MathCATForPython)

* **Language: Auto** — finds the language for each expression. Before, every expression used the language of the first one.
* **Braille** — the math braille region is updated in place instead of adding a copy.
* **Beta channel** — release candidates are on NVDA's beta channel. NVDA needs plain version numbers, so this release candidate is version 0.7.9.

### Reliability and canonicalization

* Very large or deeply nested math could make MathCAT take an extremely long time. Speech and braille are now limited relative to the size of the MathML, and chemistry recognition no longer slows down on deeply nested math.
* "∣" (`\mid`) is read as "|" in set builders and in P(A ∣ B).
* Function names such as "mcd" are no longer read as Roman numerals; "Fe^{III}" reads "3".
* A prime with an author intent, a ":" in a time, and "arc" followed by a trig name are handled correctly.
* Vector arrows from KaTeX are recognized as vectors.

### Internals

* The text-to-speech option was removed from the core library, because a library it used had a security problem.
* Many internal clean-ups and dependency updates.

### Docs

* The Pitch preferences are documented correctly (a percentage change, default 0).
* Translators can mark entries as unverified or verified, and can define contractions such as Spanish "del".

