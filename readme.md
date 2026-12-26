# MathCAT

* Author: Neil Soiffer
* NVDA compatibility: 2025.1 or later. One add-on works with both 32-bit and 64-bit NVDA.
* Download [stable version (0.7.7)][1]
* Download [release candidate (0.7.9-rc.1)][2]

MathCAT replaces MathPlayer because MathPlayer is no longer supported. MathCAT generates speech and braille from MathML. The speech for math produced by MathCAT is enhanced with prosody so that it sounds more natural. The speech can be navigated in three modes using the same commands as MathPlayer. In addition, the navigation node is indicated on a braille display.

The supported languages are: Chinese (Simplified), Chinese (Traditional), English, Finnish,
French, German, Greek, Hungarian, Indonesian, Japanese, Norwegian, Persian, Polish,
Portuguese (Brazilian), Russian, Spanish, Swedish, and Vietnamese.

The supported braille codes are: Nemeth, UEB Technical, CMU (Spanish/Portuguese),
French, Russian, Swedish, and Vietnamese braille code standards.
Also supported are the German/Austrian braille code standards for ASCIIMath and LaTeX math markup.

Other language and braille code translations are in progress.

MathCAT has a number of configuration options that control speech, navigation, and braille.
Many of these can be set in the MathCAT settings dialog (found in the NVDA Preferences menu).
For more information on these settings, see the [MathCAT documentation](https://nsoiffer.github.io/MathCAT/users.html).
The documentation includes a link to [a table listing all of the navigation commands in MathCAT](https://nsoiffer.github.io/MathCAT/nav-commands.html).

Note: MathCAT is a general library for generating speech and braille from MathML. It is used by other AT projects besides NVDA. For information on the MathCAT project in general, see the main [MathCAT Documentation page](https://nsoiffer.github.io/MathCAT).

Who should use MathCAT:

* Those who use one of the supported languages or braille codes.
* Those who need high quality Nemeth braille (MathPlayer's Nemeth is based on liblouis' Nemeth generation which has a number of significant bugs that are technically difficult to fix).
* Those who use Eloquence as a voice
* Those who are reading PDF or HTML documents whose source is LaTeX that has turned on tagging. Those documents make use of a new MathML feature for expressing author intents, which can improve speech.

Who should NOT use MathCAT:

* Anyone who prefers Access8Math (for speech or other features)

## MathCAT Update Log

### Version 0.7.9 (release candidate 1)

These are the changes since version 0.7.7.

#### User-facing highlights

* **Speech**
  * New languages: **Japanese**, **Simplified Chinese** and **Persian**
  * Big updates to **Spanish**, **Norwegian**, **Russian**, **Polish**, **Hungarian** and **Swedish**
  * Units and currencies are recognized and spoken much better
  * Long division and stacked addition/subtraction are spoken in every language
* **Braille**
  * Many **Nemeth** fixes, checked against the 2022 Nemeth code examples
  * **UEB** updated to the latest Guidance for Technical Material (GTM)
  * Much better **CMU** coverage
  * Script letters fixed in every braille code
* **Navigation**
  * Systems of equations are navigated one equation at a time
  * Things that say nothing are skipped
  * Long division and stacked arithmetic can be navigated by digit, row and column
* **NVDA addon**
  * **Language: Auto** now finds the language for each expression
  * The math braille is updated in place
  * Released on NVDA's **beta** channel
* **Reliability**
  * Very large or deeply nested math can no longer make MathCAT hang or crash

#### Details

##### Speech (all languages)

* **Elementary math** — long division and stacked addition, subtraction and multiplication (`mstack` and `mlongdiv`) are spoken, with carries, borrows and repeating decimals.
* **Congruences** — "a ≡ b (mod n)" and "a ≡ b mod n" are spoken as congruences ("a is congruent to b modulo n").
* **Inverse functions** — f⁻¹(x) is read as an inverse function for any function name. "arc" is only said for trig functions, so "arc f" and "arc the log of x" are gone.
* **Functions** — (g/f)(x), (fg)(x) and (sin² + cos²)(θ) are read as a function applied to the argument. ISO names such as arsinh are read like arcsinh.
* **Units and currencies** — recognized in more places, with the right plural (and, in languages that need it, the right gender), including in compound units such as "kilometres per hour". Brackets around units are silent, as in 5 J/(kg·K). "μ" works as a unit prefix. Currency amounts such as "$x" are read in the right order and number. There is no extra "times" before a unit, so "(1.2 ± 0.1) m" no longer says "times metres".
* **Scripts** — when there is only one pair of scripts before or after the base, an empty script is no longer read as "none".
* **Italic h** — read as "h", not as the Planck constant.
* **Greek letters** — many bold, italic and other styled Greek letters were read as the wrong letter; Greek Σ and Π used as sum and product are read as sum and product.
* **Arrays** — an array is read as "array with ..." instead of "table with ...".
* **Chemistry** — every equilibrium arrow is spoken, including the new Unicode 17 arrows and the ones MathJax 4 makes; "(ac)" is recognized as aqueous in Spanish and Portuguese.
* **Tables** — the number of rows and columns comes from the table itself, so row labels are not counted as a column.
* **SAPI 5 voices** — pause tags are now correct, which fixes speech problems with some SAPI 5 voices.
* **Language: Auto** — the detected language is used for language-specific choices, such as whether "/" means "such that"; switching between languages that share rule files is faster.

##### Speech (by language)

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

##### Navigation

* Each language's navigation words now come from one shared set of navigation rules.
* A system of equations is navigated one equation at a time, and zooming into an aligned equation goes one level at a time.
* Things that say nothing (such as invisible operators) are skipped when zooming and moving.
* In Simple mode, zooming into a table row no longer says the column twice.
* Zooming into a currency amount such as $3, and into things with an author intent such as gcd, works; the intent name is said when zooming in and out.
* Switching to Character mode keeps your place; the second press of "toggle speech mode" turns speech back on; a new expression clears the placemarkers.
* The braille highlight follows the navigation node more accurately.

##### Braille

* **Nemeth** — checked against the 2022 Nemeth code examples (characters, units and abbreviations, omissions, print spaces, negated signs); bold signs, styled letters (Greek, Russian, italic, Fraktur) and arrows are fixed.
* **UEB** — updated to GTM Section 3 (2018 update), GTM 1.7, BANA 2026 guidance and the 2025 UEB update: where grade 1 indicators go, function names such as sin are not treated as words, the ellipsis, arrows, script letters, and tables without brackets on both sides.
* **CMU** — many additions: a space between a number and its unit, more symbols (angles, °C, negated relations, aleph, the universal set), ordinals, "/" as "such that", and abbreviated forms.
* **Script letters** — fixed in Vietnamese, French, CMU, Russian and Swedish braille (some came out as hex codes).
* **Russian** — spaces become braille blanks.
* **LaTeX and ASCIIMath** — chemistry scripts such as H₂O and Na⁺ are written correctly; "mod" is spaced from its operands; tables without brackets and invisible brackets `{: :}` are supported; "~" is written correctly; single characters are no longer put in quotes.
* An undefined character is written as `\xhhhh`.

##### NVDA addon (MathCATForPython)

* **Language: Auto** — finds the language for each expression. Before, every expression used the language of the first one.
* **Braille** — the math braille region is updated in place instead of adding a copy.
* **Beta channel** — release candidates are on NVDA's beta channel. NVDA needs plain version numbers, so this release candidate is version 0.7.9.

##### Reliability and canonicalization

* Very large or deeply nested math could make MathCAT take an extremely long time. Speech and braille are now limited relative to the size of the MathML, and chemistry recognition no longer slows down on deeply nested math. Very long rows are spoken and navigated much faster: one test took about 15 seconds and now takes less than one.
* Two problems that closed the program using MathCAT, such as NVDA, are fixed. Math that is nested too deeply (more than about 128 levels) now gives an error message, and math that already has MathCAT's own `data-from-mathml` attribute is read correctly.
* An "f" followed by a group of primes, such as f″, no longer makes MathCAT hang.
* An intent without arguments inside another intent, and `mprescripts` with nothing after it, no longer cause a crash.
* "∣" (`\mid`) is read as "|" in set builders and in P(A ∣ B).
* Function names such as "mcd" are no longer read as Roman numerals; "Fe^{III}" reads "3".
* A prime with an author intent, a ":" in a time, and "arc" followed by a trig name are handled correctly.
* Vector arrows from KaTeX are recognized as vectors, and the arrows MathJax 4 uses are handled.
* MathCAT no longer replaces an author's intent with its own guess, and an intent on the `math` element no longer causes a crash.

##### Internals

* Many internal clean-ups and dependency updates.

##### Docs

* The Pitch preferences are documented correctly (a percentage change, default 0).
* Translators can mark entries as unverified or verified, and can define contractions such as Spanish "del".

### Version 0.7.7

#### User-facing highlights

* **NVDA addon**
  * **Single universal addon** with both 32- and 64-bit binaries
  * A **new logo** with hi-DPI rendering, dark-mode contrast pill, and **rules-engine version label**
  * Last tested on **NVDA 2026.2**
* **Languages**
  * New: Greek, French, Hungarian, Polish, Russian, **Brazilian Portuguese**
  * Improvements German, Norwegian, Swedish, Traditional Chinese
  * Translated navigation rules
  * Column/row separator announcements
* **Braille**
  * New: Russian, **French braille**
  * Major **UEB** BANA/ICEB updates
  * Nemeth 2022-ish fixes
  * Nemeth **⋄** fix
  * LaTeX italic Greek (`\mathmit` removed)
  * Unicode ranges
  * `BrailleCode` refactor
* **Content**
  * Augmented matrices
  * Chemistry (atomic-number scoring, arc-like symbols)
  * Multi-line script positions
  * Currency/mtext cleanup
  * SSML fix
  * `uptack` → “perpendicular”
* **Packaging**
  * **Minified `Rules-minimized.zip`**
  * Unified Rust rules packaging for CI, include-zip, and releases
* **Quality**
  * Fuzzing
  * Better errors
  * Dual `no-unsafe` CI track
  * CI on all branches and PRs
  * Navigation-braille fix on `no-unsafe`
  * `zip` 9 security update

#### Details

##### NVDA addon (MathCATForPython)

* **Single addon build** — one `.nvda-addon` ships both `libmathcat_py_x86.pyd` and `libmathcat_py_x64.pyd`; a bitness-aware loader picks the correct binary at runtime (#108)
* **Preferences dialog** — new MathCAT logo artwork; sharp hi-DPI rendering via `BitmapBundle`; light rounded pill behind the logo on dark backgrounds; **MathCAT rules-engine version** shown below the logo (#109)
* **Compatibility** — `addon_lastTestedNVDAVersion` updated to **2026.2**
* **CI / release workflow** — automatic builds and pre-releases on all branches (not just `main`); per-branch release tags; consolidated `build-addon` job; l10n sync remains main-only and no longer blocks builds on feature/release branches

##### Languages & speech

* **Polish (`pl`)** — new; unit plurals and case (e.g. “62 mile na godzinę”, “2 sekundy”, “2 lata”); augmented matrices say “separator” for the vertical bar
* **French (`fr`)** — new
* **Greek (`el`)** — new
* **Hungarian (`hu`)** — new
* **Russian (`ru`)** — new; speech changes merged (#689)
* **Brazilian Portuguese (`pt`)** — new (#729, #736); ClearSpeak, SimpleSpeak, and navigation; characters without a Portuguese reading still fall back to English
* **Norwegian (`nb`)** — speech + navigation enhancements; navigation zoom no longer says “in” for prefix/silent intents (e.g. “b” instead of “in b” for `-b`)
* **Swedish (`sv`)** — translation update (#682); same navigation zoom fix as Norwegian
* **German (`de`)** — digit rules, units, and other speech fixes; set grammar; unit plurals and definitions; absolute-value ending; integral/logical symbols; “ray” → “Strahl”; “ruthe” → “Rute”; inverse grammar fixes; common fractions “Drittel” / “Zehntel”
* **Traditional Chinese (`zh-tw`)** — navigation / related rule updates; translation refresh from English (2026-06-15 baseline, #618)
* **English** — core concept names (#381); principal Log vs log; identity / **augmented matrices**; black circled Latin letters; circled-number support; unit-definition cleanups; ratio is “the ratio of 6 to 3” (terse: “ratio 6 to 3”)
* **Navigation rules** — initial multi-language translation of navigation command names
* **Cross-language** — column and row **separator announcements** in matrices/tables (#679); **multi-line script positions** (mtable or nested munder/mover) separated by commas; **`uptack` (`⊥`)** speaks as “perpendicular” (#330); non-terse **square root** speech restored (#668); **`lg`** recognized as ASCIIMath function; better speech for missing/parse-error characters
* **Intent** — inference tweaks; `definitions.yaml` uses `:` for argument glue and `|` for verbosity, with the function-application word in `FunctionApplicationWord`; intents aligned to core concepts with tests

##### Braille

* **Russian** — new
* **French braille** — new braille code with rules, unicode tables, and chemistry tests (initial release; some open questions remain)
* **Nemeth** — 2022-oriented updates (ellipses, multipurpose between scripts, currency, typeform prefs cleanup, bugfixes); fixed braille for **⋄** (diamond operator, #703)
* **UEB** — updated to latest **BANA/ICEB** guidance:
  * Grade-1 indicator rules revised; new **G1 BANA/GTM mode** preference
  * Expanded grade-2 contractions; fixed **be / con / dis** contractions at word starts
  * **mtable** row-start and row-terminator handling for linear braille (some rules provisional, pending ICEB feedback)
  * New accented-letter patterns (e.g. **Ñ**) and **Hebrew alphabet** indicator
  * Narrowed overly broad pseudo-script rule (also cleaned up in other braille codes)
* **LaTeX** — dropped non-standard `\mathmit`; italic Greek, including pi, uses the upright command (#857)
* Unicode tables — **collapse to ranges** + range fixups
* Refactor — **`BrailleCode` trait + registry**
* Table-related braille/rules work
* Remove incomplete **ASCIIMath-fi** packaging that broke builds

##### Canonicalization, chemistry, robustness

* Chemistry — mmultiscripts/scripts merge, atomic-number scoring and lookup table, chem-element intent/heuristics, chem test fixes; prescripts matching atomic number boost chemistry detection; primes on chem symbols (e.g. `R'`) no longer rejected
* **Arc-like symbols** — merge under restricted conditions (#698); arc look-alike chars fixed after canonicalization change
* Bad mmultiscripts / empty bases / `data-split` cleanup
* Currency symbols split out of `mtext` / `mi` / `mn`; less aggressive `?` fill-in
* Empty `<mi>` / degree edge cases; mtext-as-number → `mn` where appropriate
* Stronger panic/error reporting (tests + containers)
* **SSML** — stopped incorrectly escaping SSML (#585)
* **Navigation braille (`no-unsafe`)** — the focused node is copied into the temporary document, so navigation braille no longer panics or attaches the wrong node (#827)

##### Internals

* Rust **edition 2024**; `lazy_static` → **`LazyLock`**; API cleanups (`AsRef<str>`, etc.)
* **anyhow** instead of error-chain
* Optional **`no-unsafe`** via `sxd-document-no-unsafe` / `sxd-xpath-no-unsafe` (default = classic mode)
* **Rules packaging** — unified Rust `package-rules` for CI, `include-zip`, and release zips; **`Rules-minimized.zip`** (flow-style YAML) for smaller downloads
* **`zip` 8.2 → 9.0.5** — security update
* CI — build/test/clippy for default **and** `no-unsafe`; fuzz both configs; CI on all branches and PRs; Python tooling CI; coverage; pre-release fixes
* **cargo-fuzz** harness, dictionary, corpus cache, regression helpers
* **audit-translations** and related Python/uv tooling; new **`--exclude`** option with tests
* Parallel tests — serialized rules unzip/YAML reads to avoid races
* Duplicate English `unicode-full.yaml` entries that repeated `unicode.yaml` were removed

##### Docs

* README / product-page copy; AT notes (JAWS, Orca, Kurzweil, etc.)
* User guides / translators’ guide work; example HTML for translator testing
* New logo with hi-DPI rendering, dark-mode contrast pill on many pages.
* User guide and translator’s guide revisions; updated acknowledgements (Greek translators, Math4VIP for German); project URLs moved to the DAISY org (#732); MathCAT demo link in developer docs

### Version 0.7.5

#### Bug Fixes and Enhancements

* Fixed bug in MathCAT dialog that prevented proper selection of Norwegian
* Fixed bug in German translation for division involving units (=> "pro")
* If MathML is directly embedded inside of a MathML leaf element, it will be spoken well.
* Improved Chemistry so that if the intent property `:chemical-formula` is used, it is inherited and overrides heuristics to determine if something is a chemical formula. For example, "A=B" will now speak "=" as "double bond" If some parent is marked with `intent=':chemical-formula'`.
* For ASCIIMath, added translations for chars with umlauts and also for ß (goes to "ss" because there is no defined ASCIIMath encoding for it)
* Added literal speech for"×", "‼", and "/" to English.

#### API Additions

* Added calls for `GetSupportedLanguages`, `GetSupportedSpeechStyles`, and `GetSupportedBrailleCodes`.

### Version 0.7.2

* Added German translation. There is still more work to do on this, but I'm told it is usable.
* Added Norwegian translation
* Improved reading of "neuter" units
* Changed some character wording ("if and only if", "implies", "triangle")
* Fix problems with the zip files and regional variants. This should allow en-gb and zh-tw to be available.
* Fixed bugs in navigating in character mode and simple mode.
* Changed the names of some characters to be more semantic (e.g., "long double left right arrow" is not "if and only if").
* Add some "literal" (not semantic) names for characters for LiteralSpeak and navigation.
* Fixed some bugs dealing with "intent"
* Fix a bug with generating id's that could cause a crash once every 36^4 times
* Add another heuristic to prevent something from being a potential function (when the potential function name appears within the argument)
* Fixed reading of a degree symbol followed by "F" or "C".
* Corrected the rule for what is allowed for "intent"
* Improved the inference rules for units (supports "mi" if it is marked as "normal")
* Fixed a navigation bug with log, ln, and lg
* Improved error messages -* these should aid in reporting problems in speech and navigation
* Improved speech for fractions that involve units ("meters *per* second")
* Many improvements to the recognition of Chemistry
* Fixed a Nemeth bug where a script end and baseline indicator were emitted when neither should have been present.
* Added varepsilon character to UEB
* Fixed off-by-one error when computing what to highlight in braille.
* Add definitions for "ⅆ", "ⅇ", "ⅈ" to braille codes

### Version 0.6.10

* Update manifest to indicate compatibility with 2025.1, no external changes
* Because of internal NVDA changes to some speech engines, you may need to tweak MathCAT's "PauseFactor" setting
* Internal improvements to type hints and doc strings thanks to @seanbudd and @RyanMcCleary

### Version 0.6.9

* Update manifest to indicate compatibility with 2025.1
* Fix unhandled exception when opening up a new user preference file
* Strip '_' and '-' from unmatched intent names (and literals). For example "my-function" should be "my function".
* Add rule for "x check" (inverted hat)
* Add rule for repeating decimals for 'en'. This only handles the line over the repeating part, not other notations.

### Version 0.6.8

Lots of changes because it has been a while since the last official release.

#### Speech

* Added "LiteralSpeak" style that does not infer what the meaning of the math and therefore, how that meaning spoken.
* Added Swedish to supported languages.
* Added Finnish to supported languages.
* For Vietnamese, added optional pitch change and beep for capital letters
* MathCAT will switch the voice when reading math if a different language from the current voice was set in the preference dialog.
* Added a en-UK variant with some British ways to speak bracketing chars.
* Added English rules for div, grad, and curl (calculus)
* Added English rule for $P(A|B)$ so that | is spoken as "given"
* Added more cases where invisible times is spoken (before roots)
* In terse mode, integer subscripts are spoken as "x 1" instead of "x sub 1".
* Added ability for authors to insert pauses (English only at the moment)
* Added a pause before row/equation/line labels
* Changed the speech for ≈ from "congruent to" to "approximately equal to"
* Added inference for cross-product and dot-product
* Added inference for div, grad, and curl
* Added special speech for zero, identity, and diagonal matrices in English
* Be more restrictive when inferring a table
* Changed speech for the general cases of `mover` and `munder` from "modified x with y above it" to "quantity x with y above it"
* Improved rule for {} so that it isn't always spoken as "set of ...". It could just be bracketing chars.
* Tweaked the speech for ∈ inside of a set so that the word "is" is dropped when part of a set -* "the set of all x is an element of ..." sounds poor.
* Improved rule for chemistry recognition for atomic numbers.
* Update to speech hint property names in the proposed MathML Core property list
* Add speech for coordinates ("the point at 1 comma 2")
* Added pauses for a ","
* Added an experimental `:pause-long`, `:pause-medium`, `:pause-short` for intent
* Added an 'xlong' pause
* Increased the meaning of short/medium/long pauses from 150ms/300ms/600ms to 200ms/400ms/800ms. As always, these are scaled to the speech rate.
* In MathML 4, `mlabedtr` is deprecated. A workaround is to use the intent property `:equation-label` on an `mtd` and this is now supported
* Added speech for units (e.g., "km", "in") -* won't work for single letter units such as "m" and "s" unless marked as a unit
* Terse mode now says "of" for functions except for trig/log functions. It was a little too terse before.

#### Navigation

* Added "Speech" to copy menu when navigating so that you can copy out the text used to speak the focus point in the expression being explored.
* Substantial rewrite of the navigation rules so that follow the inferred meaning. For example, if MathCAT says "absolute value of x" and you "zoom in", then you move to the "x", not to a vertical bar. As another example, if MathCAT determines that a table consists of rows of equations, navigation won't concatenate the columns so that the table acts like there is only one column.
* "Speak Overview" didn't do anything (fixed). Overviews remain under-developed.

#### Braille

* Added support for Finnish version of AsciiMath braille.
* Added support for Swedish braille.
* Added support for Vietnamese accents position for Vietnamese braille vowel "rhymes".
* Added preferences so that Nemeth users can remap typeforms (e.g, map BlackBoard Bold to a different character).
* Changed Blackboard typeform indicator to reuse italic indicator instead of reusing the script indicator. By changing the Nemeth typeform values in NVDA's addon subdirectory `addons\MathCAT\globalPlugins\MathCAT\Rulesprefs.yaml or adding it to `%AppData%\MathCAT\prefs.yaml`, you can restore the old mapping.

#### Other

* All the language and braille Rule files are zipped up per directory and unzipped on demand.
  * This currently saves ~5mb when Rules.zip is unzipped, and will save even more as more languages and braille codes are added.
  * If you know certain languages or braille code will definitely be used (e.g., it is the default), then the files in those directories can be manually unzipped to save a few tens of milliseconds the first time the language/braille code by that user.
* Added new preference DecimalSeparator.
  * The default value is Auto, with other values being ".", ",", and "Custom". The first three values set DecimalSeparators and BlockSeparators.
  * Auto sets those preferences based on the value of the Language pref. For some language such as Spanish, , is used in some countries and . is used in others. In this case, it is best to set the language to also include the country code (e.g, es-es or es-mx) to ensure the right value is used.
* Added more Unicode chars to include both all Unicode chars marked as "Sm" and those with a mathclass (except Alphabetic and Glyph classes) in the Unicode standard.
* Add support for some (upcoming) new Unicode characters (equilibrium arrows and others) used in Chemistry into UEB and Nemeth
* Fixed a bug with double-struck numbers for Nemeth.
* Several fixes for recognizing chemistry.

#### Fixes

* Fixed bug with espeak where it would slow down
* Forgot to implement relative slowdown when navigating -* fixed
* Fixed sans-serif indicator for Nemeth braille.
* Fixed a bug where empty cells in a table that is piecewise, m:system-of-equations or lines were spoken.
* Fixed bug where open/closed intervals were inferred when brackets/parens were nested (can't be an interval).
* Fixed a bug in UEB where passage mode should have been used for capitals.
* Fixed a crash with UEB in certain conditions with runs of capital letters.
* Fixed bug in Navigation of tables (previously reported "Error in Navigation").
* Fixed bug moving to previous/next column in tables when at a table row level.
* Fixed bug when trying to correct bad MathML representation of chemistry inside of the base of a script.
* Fixed Vietnamese braille for "/".
* In the dialog code, the file location and %APPDATA% are now used to find the Rules and prefs files.
* After changing how prefs work in a previous version, I forgot to change MathRate and PauseFactor to be numbers, not strings.
* Fixed bug in the braille Rules (missed change from earlier) where a third argument should have been given to say to look in the Braille definitions.yaml files and not the speech ones when looking up the value of a definition.
* Cleaned up use of definitions.yaml.
* Fixed some bugs in the MathML cleanup for "," decimal separators.
* Found a bug in braille highlighting when nothing is highlighted (maybe never happens which is why I didn't see it in practice?)
* Fixed "Describe" mode so that it works -* it is still very minimal and probably not useful yet
* Add space after math speech to work around a MS Word bug that concatinates the next character in the text onto the math.

### Version 0.5.6

* Added Copy As... to the MathCAT dialog (in the "Navagation" pane).
* Fixed a bug where the language reverted to English when changing speech styles.
* Fixed a bug with navigation and braille
* Fixed some Asciimath spacing problems.
* Improved chemistry recognition
* Updated MathCAT to new BANA Nemeth chemistry spec (still only single line and special case style/font changes not handled)
* Fix a crash when non-ASCII digits (e.g., bold digits) are used in numbers
* Don't use italic indicators in braille codes when the math alphanumeric italic chars are used
* Some other smaller bug fixes that weren't reported by users

### Version 0.5.0

* Added German LaTeX braille code. Unlike other braille codes, this generates ASCII chars and uses the current braille output table to translate the characters to braille.
* Added (expermental) ASCIIMath braille code. Like the LaTeX braille code, this generates ASCII chars and uses the current braille output table to translate the characters to braille.
* Added "CopyAs" preference that supports copying as MathML, LaTeX, or ASCIIMath using cntl+C when focused on MathML (as before). The currently focused node is copied. Note: this is only listed in the prefs.yaml file and is not exposed (yet) in the MathCAT Preferences dialog.

### Version 0.4.2

* Fixed language switching when voice changes and MathCAT language is "Auto"
* Added more checks for $Impairments to improve reading when it is not set for those who are blind
* Nemeth: fix for "~" when it isn't part of an mrow
* UEB: character additions, "~" spacing fix if prefix, xor fix,
* MathML cleanup for accented vowels (mainly for Vietnamese)
* Major rewrite of preference reading/updating code with big speedup -* added `CheckRuleFiles` pref to control which files are checked for updates
* Added two new interface calls -* enables setting the navigaton location from the braille cursor (not part of MathCAT addon yet)

### Version 0.3.11

* Upgraded to python 3.11 and verified working with NVDA 2024.1
* Fix bugs in Vietnamese braille and also in Speech, mostly for chemistry.
* Fix broken braille when braille code and dependent language don't match (specifically Vietnam braille and Vietnamese speech)
* Fix whitespace bug in HTML inside of tokens
* Improve roman numeral detection

### Version 0.3.9

* Added Traditional Chinese translation (thanks to Hon-Jang Yang)
* Fixed bug with navigating into the base of a scripted expression that has parenthesis
* Significantly changed the way whitespace is handled. This mainly affects braille output (spaces and "omission" detection).
* Improved recognition of chemistry
* UEB braille fixes that came up from adding chemistry examples
* UEB fixes for adding auxillary parenthesis in some cases

### Version 0.3.8

Braille:

* Dialog has been internationalized for several languages (many thanks to the translators!)
* Initial implementation of CMU -* the braille code used in Spanish and Portuguese speaking countries
* Fix some UEB bugs and added some characters for UEB
* Significant improvements to Vietnamese braille

Other fixes:

* Change relative rate dialog slider to have a maximum value of 100% (now only allows setting slower rates). Also, added step sizes so it is easier to raise/lower the rate significantly.
* Fix eSpeak bug that sometimes cut off speech when the relative rate was changed
* Improvements to Vietnamese speech
* Fixed bug with OneCore voices saying "a"
* Fixed some navigation bugs when `AutoZoomOut` is False (not the default)
* Fix updating around language changes and some other dialog changes so they take effect immediately upon clicking "Apply" or "OK".
* Added an "Use Voice's Language" option so that out of the box, MathCAT will speak in the right language (if there is a translation)
* Several improvements for cleaning up poor MathML code

### Version 0.3.3

This release has a number of bug fixes in it. The major new features and bug fixes are:

* Added Spanish Translation (thanks to Noelia Ruiz and  María Allo Roldán)
* Modified navigation so that it starts zoomed in one level
* Added cntrl+alt+arrow as a way to navigate tabular structures. These keys should be more memorable because they are used for table navigation in NVDA.
* Worked around NVDA bug for eSpeak voices that caused them to slow down when the relative MathRate was set to be slower than the text speech rate.
* Worked around a OneCore voice problem so that they will speak the long 'a' sound.

There are lots of small tweaks to the speech and some bug fixes for both Nemeth and UEB.

Note: there is now an option to get Vietnam's braille standard as braille output. This is still a work in progress and is too buggy to be used other than for testing. I expect the next MathCAT release will contain a reliable implementation.

### Version 0.2.5

* More improvements chemistry
* Fixes for Nemeth:
* * Added "omission" rules
* * Added some rules for English Language Indicators
* * Added more cases where the Mulitpurpose indicator is needed
* * Fixes related to Nemeth and punctuation

### Version 0.2

* Lots of bug fixes
* Improvements to speech
* A preference setting to control the duration of pausing (works with changes to relative speech rate for math)
* Support to recognize chemistry notation and speak it appropriately
* Translations to Indonesian and Vietnamese

## Development Environment

How to set up your developer environment:

1. Install Python 3.13 (64-bit) for NVDA 2026, or Python 3.11 (32-bit) for NVDA 2025.
1. Set up your virtual environment.
    * `python -m venv .venv`
1. Install python dependencies to `.venv`.
    * Activate the virtual environment
    `.venv\Scripts\activate`
    * Install lint dependencies
    `pip install ruff pre-commit pyright` (see `pyproject.toml` for the settings used)
1. Import NVDA code.
    * NVDA source code needs to be discoverable to get type hints, namespace resolution, code completion, and other IDE hints.
    * The relative path `../nvda/source` is included in the pyright configuration in `pyproject.toml`.
    * The [NVDA repository](https://github.com/nvaccess/nvda) should be cloned into the same parent directory.
    i.e. as a sibling to this repository.
    Alternatively, update `../nvda/source` in `pyproject.toml` to another location where the NVDA repository has been cloned.

[1]: https://github.com/daisy/MathCATForPython/releases/download/V0.7.7/MathCAT-0.7.7.nvda-addon
[2]: https://github.com/daisy/MathCATForPython/releases/download/rc-0.7.9/MathCAT-0.7.9.nvda-addon
