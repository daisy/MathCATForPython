# MathCAT 0.8.0-alpha.1 -- development build of `main`

> **These notes were written with AI help (Claude) from the MathCAT commit history**,
> including changes that were pushed directly as well as pull requests. The
> [commits in daisy/MathCAT](https://github.com/daisy/MathCAT/commits/main) are the source of truth.

This development build uses MathCAT's `main` branch (MathCAT version `0.8.0-alpha.1`).
It has everything in 0.7.9, which is now a release candidate, plus the changes below.
For what is new in 0.7.9 itself, see the
[0.7.9 release candidate](https://github.com/daisy/MathCATForPython/releases/tag/rc-0.7.9).
Fixes that were made in both are not listed here.

## What's changed since 0.7.9

### User-facing highlights

* **Speech**
  * New language: **Uzbek** (SimpleSpeak)
  * Improvements to **German**, **Japanese**, **Polish** and **Spanish**
  * Numbers can be grouped as in India (12,34,567) or in fours (1,2345,6789)
  * Numbers written with another country's decimal mark keep their value
  * "∃!" is read as "there exists a unique"
* **Braille**
  * A large **Nemeth** update, tested with the examples in the 2022 Nemeth code book
* **Navigation**
  * Move to the first or last cell of a table column
  * The minus sign of a negative number can be reached
* **Reliability**
  * Math from KaTeX, Temml and MathJax is understood better
  * Braille is generated faster

### Speech (all languages)

* **Digit grouping** — groups other than threes are read as one number. By default this depends on the language: 12,34,567 for languages such as Hindi and Tamil and for Indian English, and 1,2345,6789 for Chinese, Japanese and Korean. The new preference `DigitGrouping` (Auto, 3, Indian, 4) changes this. It is not in the NVDA settings dialog yet.
* **Decimal marks** — a number written with another country's marks keeps its value. For example, "2.5" was read as "25" in German. The Arabic decimal and group marks (٫ and ٬) are recognized in every language.
* **"∃!"** — read as "there exists a unique" instead of "there exists factorial". Most of the translations still need to be checked by a speaker of the language.
* **Units and currencies** — a number and its unit or currency symbol written together, such as "5 kg", "1 €" or "-$5" in one element, are read as an amount. Abbreviations with periods are recognized as units: "2 yd." is "2 yards" and "10 m.p.h." is "10 miles per hour". "5 Å" is "5 angstroms".
* **Probability** — "P(Y = 1 | X = 2)" is no longer mistaken for chemistry, so the bar is read as "given" instead of "divides".
* **Bars** — a line drawn above or below an expression with `menclose` is read the same way as a bar over or under it.
* **Chains of relations** — "x < y = z" is treated as one chain, as "x = y = z" already was, so there are fewer pauses.
* **Derivatives** — "d/dx + y" is no longer read as the derivative of y (English, Spanish, Hungarian, Norwegian and Swedish).
* **Ratios** — ":" is read as a ratio in lists such as "15:9, 10:6".
* **Long division** — a problem with no quotient no longer says "none".

### Speech (by language)

* **Uzbek** — new: speech (SimpleSpeak) and navigation in the Latin alphabet. It still needs to be listened to and reviewed by native speakers.
* **German** — definite integrals say their domain or bounds; "real part" and "imaginary part" say what they are the part of; negative exponents say "hoch" once; tables without brackets say their size; a literal "!" is "Ausrufezeichen"; bold symbols, arrows and quotation marks have correct names.
* **Japanese** — function names such as max, min, sup, inf and det have Japanese names instead of being spelled out; ft², in³ and similar units use 平方 and 立方; roots read literally say the index first; the word order for something above or below an expression is natural; words that the Open JTalk voice misread are fixed.
* **Polish** — accents, bars, arrows, and things above or below an expression are read with the right position and grammar; boxes and partial borders are read better.
* **Spanish** — a chain of relations is read as "0 es menor o igual que x, que es menor que 1"; "mcd" and "mcm" are only abbreviated in Terse; roots read literally say the index first; styled capital thetas are no longer read as a final sigma; names of superscripts, accents, technical symbols, Greek letters and enclosed characters were reviewed.
* **Hungarian** — fixed the wording for something above and below an expression.

### Navigation

* Shift+Home and Shift+End move to the first and last cell of a table column.
* Zooming into a negative number such as -13 goes to the minus sign first, instead of straight to 13.
* Undoing the last move also goes back to the same character.
* Leaving navigation forgets where you were but keeps your placemarkers.
* Ctrl+Shift+Home and Ctrl+Shift+End, which are not implemented yet, give an error message instead of crashing.
* Navigation commands do less repeated work.

### Braille

* **Nemeth** — checked against more than 1,000 examples from the 2022 Nemeth code book, using the MathML that Temml, MathJax and KaTeX each make for them. A few examples do not pass, mostly because the MathML does not say enough or the code is unclear.
  * **Numbers** — numbers grouped with spaces, numerals that use letters as digits, and typeform changes inside a number
  * **Words and abbreviations** — abbreviations with periods, punctuation, possessives and plurals, and phrases in scripts
  * **Typeforms** — bold and italic words, phrases and expressions; italics are only shown when they mean something
  * **Spacing** — ellipses and long dashes, shapes used as signs, function names with scripts, and units
  * **Scripts** — level indicators after spaces, ellipses and left scripts
  * **Things above and below** — bars, dots, arrows and comparison signs over or under other signs, and more than one level of them
  * **Vertical bars** — "such that" and "given" bars, and bars next to each other
  * **Long division** — uses the division sign
  * **Characters** — hundreds of accented Latin letters, accented Greek letters, đ, ħ, ß, æ, œ and þ, more shapes, arrows and negated signs; many of these came out as hex codes
* **LaTeX and ASCIIMath** — when something is both above and below an expression, the part above is no longer left out.
* Braille is generated faster, because most characters now take a shortcut.

### NVDA addon (MathCATForPython)

* No changes to the add-on's own features since 0.7.9. The changes above come from MathCAT.
* The machine translations of the add-on's settings and help that were added to 0.7.9 are not in this build yet.

### Reliability and canonicalization

* **KaTeX** — "|x|" was read as "divides x divides", accented words such as "café" were split into letters and accents, and expressions such as `\overset{a=3}{x}` were read as plain text. These are fixed, as are double bars such as "‖x‖".
* **Norms** — "∥x∥ + ∥y∥" could be read as just "norm of x"; the rest of the expression is no longer lost.
* Calling MathCAT with no rules directory or before any math is set gives an error message instead of a crash.
* Merging pauses no longer removes the space before the next word in the text sent to the voice.

### API changes

These matter to programs that call MathCAT, not to NVDA users.

* New `GetNavigationHighlightIds()` returns `(ids, character)`: the ids of the elements to highlight for the navigation node, and the character to highlight in a leaf (0 means all of it). If navigation is on something that has no element of its own, such as v₀ in v₀², it returns the elements in it (the "v" and the "0").
* Every id that MathCAT returns is now an id in the MathML. A node that intent made has the id of the element it came from plus an offset (1, 2, ...), instead of a made-up id such as `msubsup-indexed-by`.
* `GetNavigationMathMLId()` and `GetNavigationMathML()` return that offset, which was always 0 for such a node. `GetNavigationMathML()` returns the intent node for one.
* The navigation commands `ReadStart`, `ReadEnd`, `ReadLineStart` and `ReadLineEnd` work.
* MathCAT no longer hides crash messages from the program that uses it, when the crash is not in MathCAT.
* The rule files changed, so use the `Rules` directory that comes with this build.

### Internals

* MathCAT needs Rust 1.95 or later.
* More than 1,000 examples from the 2022 Nemeth code book were added as tests for each of Temml, MathJax and KaTeX.
* The rule coverage report suggests English tests for translated rules that have no test.
* A guide for starting a new language with AI help.
* Many internal clean-ups, dependency updates and CI improvements.

### Docs

* The README was rewritten, and a security policy (`SECURITY.md`) was added.
* The guide for callers describes how to highlight the navigation node.
* A list of the braille codes and guides used to check MathCAT's braille.

## Contributors

Thanks to everyone who contributed since 0.7.9: NSoiffer, moritz-gross, pablgonz,
yasumorishima, michaldziwisz, DanielMSK1202, hammera and jay23606.
