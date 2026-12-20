# MathCAT 0.7.9 beta: what's new since 0.7.7

This beta of the MathCAT NVDA add-on uses MathCAT 0.7.9-beta.1. These notes describe the changes since the 0.7.7 release that you can hear or feel in braille, first as a summary and then in detail.

Please report problems with speech, braille or navigation at [MathCAT issues](https://github.com/daisy/MathCAT/issues), and problems with the NVDA add-on itself at [MathCATForPython issues](https://github.com/daisy/MathCATForPython/issues).

> These notes were written with AI help (Claude) from the commit history and pull request descriptions, and the pull requests are the final word on what changed. Numbers such as [#1309](https://github.com/daisy/MathCAT/pull/1309) link to MathCAT pull requests. Every commit since 0.7.7 is listed with its category in [release-notes/0.7.9/changes-since-0.7.7.md](https://github.com/daisy/MathCATForPython/blob/beta-0.7.9/release-notes/0.7.9/changes-since-0.7.7.md).

## Summary

**NVDA add-on**
- With MathCAT's language set to "Use Voice's Language (Auto)", each expression is now read in its own language. Before, every expression was read in the language of the first one.
- The braille display no longer shows the expression twice when you start navigating.
- New MathCAT logo, the settings dialog opens centered on the screen, and updated translations of the add-on.

**New languages**
- Japanese, Simplified Chinese (Mainland China) and Persian.

**Updated languages**
- Large updates to Spanish, Japanese, Norwegian Bokmål, Polish, Swedish, Hungarian, German and Russian, and smaller ones to most other languages.

**Speech**
- Units and currencies are recognized more often and spoken more naturally, with correct singular and plural forms and "per".
- "a ≡ b (mod n)" is read as a congruence.
- An inverse function such as f⁻¹(x) is read as an inverse function for any function name.
- Elementary math (column addition, subtraction, multiplication and long division) can be read and explored.
- Less clutter: no "comma" between the rows of a plain table and no "none" for an empty script.

**Navigation**
- Systems of equations can be explored one equation at a time, and elementary math cell by cell.
- Parts that say nothing are skipped, and several navigation errors are fixed.

**Braille**
- Nemeth was checked against the examples in the Nemeth Code 2022 and many fixes were made.
- UEB follows the current ICEB (GTM) and BANA guidance, including grade 1 indicators, and function names such as "sin" and "arctan" are no longer contracted.
- CMU (Spanish and Portuguese) was checked against the CMU book, with many fixes.
- Script and other styled letters were fixed in several braille codes.

**Chemistry**
- Every equilibrium arrow is spoken, mhchem arrows from MathJax 4 are recognized, and large or nested chemistry no longer slows MathCAT down.

**Math from MathJax 4, LaTeX and other tools**
- Arrows, `\mid`, `\vec`, Greek Σ and Π used as sum and product, and functions written like (sin² + cos²)(θ) are read correctly.

**Reliability and speed**
- Very large or deeply nested math no longer makes MathCAT hang, several crashes are fixed, and switching between languages is faster.

## Details

### NVDA add-on

- **"Use Voice's Language (Auto)":** MathCAT picks the language for each expression from its `lang` attribute, or from the voice if there is none. Before, the language of the first expression read was kept for the rest of the session. The voice still switches when an expression's language differs from the voice's ([add-on #142](https://github.com/daisy/MathCATForPython/issues/142)).
- **Braille:** entering math navigation showed the expression twice (for example "2x+1 = 2" for "x+1 = 2"), and each navigation key added another copy. The math is now shown once and updated in place ([add-on #136](https://github.com/daisy/MathCATForPython/issues/136)).
- New MathCAT logo with dark mode and high-DPI support, and a version label in the settings dialog. The settings dialog opens centered on the screen.
- Updated translations of the add-on, including Russian documentation.

### Languages

**New: Japanese.** A complete translation, checked entry by entry by a Japanese translator ([#936](https://github.com/daisy/MathCAT/pull/936) and about 90 later pull requests). Readings are written so that the Open JTalk voice pronounces them correctly. Units, limits, sums and products, relations, matrices, calculus, elementary math, Roman numerals, trig name variants (cosec, cotan, arctg, ...) and chemistry arrows all have Japanese readings.

**New: Simplified Chinese** (Mainland China terminology) speech and navigation ([#1056](https://github.com/daisy/MathCAT/pull/1056), [#1046](https://github.com/daisy/MathCAT/pull/1046)).

**New: Persian** speech and navigation, including Persian and Arabic-Indic digits ([#1290](https://github.com/daisy/MathCAT/pull/1290)).

**Spanish** (the largest update):
- Speech and navigation rules brought in line with English ([#945](https://github.com/daisy/MathCAT/pull/945), [#955](https://github.com/daisy/MathCAT/pull/955)), with elementary math and the new navigation phrases ([#1136](https://github.com/daisy/MathCAT/pull/1136), [#1146](https://github.com/daisy/MathCAT/pull/1146)).
- Words from the Iberoamerican unified math code (CMU 2024), including function names such as argumento, rotacional and gradiente ([#963](https://github.com/daisy/MathCAT/pull/963), [#1238](https://github.com/daisy/MathCAT/pull/1238)).
- Units and currencies: gender and plural agreement ("un grado Celsius", "luxes", "kelvins"), SI names for squared and cubed units ("metro cuadrado"), "por" between units, units with no number in the singular, and many new units and currencies ([#984](https://github.com/daisy/MathCAT/pull/984), [#990](https://github.com/daisy/MathCAT/pull/990), [#1006](https://github.com/daisy/MathCAT/pull/1006), [#1009](https://github.com/daisy/MathCAT/pull/1009), [#1082](https://github.com/daisy/MathCAT/pull/1082), [#1237](https://github.com/daisy/MathCAT/pull/1237)). `$` is "peso" ([#1229](https://github.com/daisy/MathCAT/pull/1229)).
- Ordinals written in math (1.º, 2.ª, 3.er) ([#999](https://github.com/daisy/MathCAT/pull/999), [#1022](https://github.com/daisy/MathCAT/pull/1022)), partitives in -avo up to 1/99 for ClearSpeak fractions ([#1178](https://github.com/daisy/MathCAT/pull/1178)), and signed numbers in parentheses as "negativo"/"positivo" (Verbose) ([#974](https://github.com/daisy/MathCAT/pull/974)).
- Chemistry arrows, bonds and hydrates as taught in school and by ONCE ([#972](https://github.com/daisy/MathCAT/pull/972)); dates and times ([#992](https://github.com/daisy/MathCAT/pull/992), [#1159](https://github.com/daisy/MathCAT/pull/1159)); calculus ([#1160](https://github.com/daisy/MathCAT/pull/1160)); limsup and liminf as "límite superior/inferior" ([#1081](https://github.com/daisy/MathCAT/pull/1081)); "caso 1" in piecewise functions ([#1024](https://github.com/daisy/MathCAT/pull/1024)); "f compuesta con g" ([#1021](https://github.com/daisy/MathCAT/pull/1021)); ∡ as "medida del ángulo" ([#1180](https://github.com/daisy/MathCAT/pull/1180)).
- "de el" is contracted to "del" ([#1170](https://github.com/daisy/MathCAT/pull/1170)), and empty script positions say "vacío" ([#1086](https://github.com/daisy/MathCAT/pull/1086)).
- Translation review of the symbol names ([#1025](https://github.com/daisy/MathCAT/pull/1025), [#1085](https://github.com/daisy/MathCAT/pull/1085), [#1250](https://github.com/daisy/MathCAT/pull/1250), [#1254](https://github.com/daisy/MathCAT/pull/1254)).

**Norwegian Bokmål:** a large update: units ("per" in unit quotients, "Wh", currency amounts followed by units), intents, matrices and tables, calculus (derivatives, partial derivatives, integrals), repeating decimals, and ⊥ as "vinkelrett på" ([#1222](https://github.com/daisy/MathCAT/pull/1222), [#1261](https://github.com/daisy/MathCAT/pull/1261)).

**Polish:** units inflected by the numeral and in the accusative after "na" ([#744](https://github.com/daisy/MathCAT/pull/744), [#745](https://github.com/daisy/MathCAT/pull/745)); a derivative of order √2 is told apart from a second derivative; repeating decimals read digit by digit; tables, overviews, multiscripts, ㏂/㏘ and chemistry arrows improved; sums and products fixed ([#738](https://github.com/daisy/MathCAT/pull/738), [#783](https://github.com/daisy/MathCAT/pull/783), [#1272](https://github.com/daisy/MathCAT/pull/1272)).

**Swedish:** an update of most of the rule files ([#1264](https://github.com/daisy/MathCAT/pull/1264)), and a typo that could stop speech fixed ([#1040](https://github.com/daisy/MathCAT/pull/1040)).

**Hungarian:** brought up to date with the English rules several times, with elementary math, calculus, tables and units ([#944](https://github.com/daisy/MathCAT/pull/944), [#1156](https://github.com/daisy/MathCAT/pull/1156), [#1245](https://github.com/daisy/MathCAT/pull/1245), [#1252](https://github.com/daisy/MathCAT/pull/1252)).

**German:** fixes to powers and roots, transpose, vector norm, rpm, "negativ positiv", chemistry arrows and states of matter; ClearSpeak subsets and supersets, fractions, Log and intervals; currency symbol placement.

**Russian:** repeating decimals such as 0,58(003), derivatives, one-sided limits, more currencies, chemistry annotations, ё spellings, and W3C intents ([#798](https://github.com/daisy/MathCAT/pull/798), [#939](https://github.com/daisy/MathCAT/pull/939), [#1162](https://github.com/daisy/MathCAT/pull/1162)). Limits and norms from TeX are recognized ([#840](https://github.com/daisy/MathCAT/pull/840)).

**Other languages:** French navigation was reviewed ([#951](https://github.com/daisy/MathCAT/pull/951)), and units after a number work in Vietnamese ([#1218](https://github.com/daisy/MathCAT/pull/1218)). Greek, Indonesian and the other languages also get the changes below.

**In all languages:**
- Congruences ("a ≡ b (mod n)") ([#1309](https://github.com/daisy/MathCAT/pull/1309)). The new words are marked as not yet checked by a native speaker.
- Every chemistry equilibrium arrow is spoken ([#1314](https://github.com/daisy/MathCAT/pull/1314)), and ISO names such as arsinh are read like arcsinh ([#1288](https://github.com/daisy/MathCAT/pull/1288)).
- `∣` in P(A ∣ B) is read "given", like `|` ([#1168](https://github.com/daisy/MathCAT/pull/1168)).

### Speech

**Units and currencies**
- Units are recognized in more places, including after a power of ten (2.5 × 10³ m) ([#1219](https://github.com/daisy/MathCAT/pull/1219)), and "times" is not said between units.
- Singular and plural follow the number in each language, including compound units, and a currency symbol before a variable ($x) is read in the right order.
- Parentheses around units are silent with "/" (5 J/(kg·K)), and "times" is not said before a unit after brackets ("(1.2 ± 0.1) m") ([#1248](https://github.com/daisy/MathCAT/pull/1248)).
- ㏂ and ㏘ are "a.m." and "p.m." in English, not attometers and picometers ([#1075](https://github.com/daisy/MathCAT/pull/1075)). μ is a unit prefix.

**Functions, sets and relations**
- f⁻¹(x) is read as an inverse function for any function name; "arc" is said only for trig functions ([#1216](https://github.com/daisy/MathCAT/pull/1216)).
- (g/f)(x), (fg)(x) and (sin² + cos²)(θ) are read as a function applied to x ([#1188](https://github.com/daisy/MathCAT/pull/1188)).
- "a ≡ b (mod n)" and "a ≡ b mod n" are read as congruences: "17 is congruent to 2, modulo 5" ([#1309](https://github.com/daisy/MathCAT/pull/1309)).
- `{x ∣ x > 0}` reads "the set of all x such that x is greater than 0", and in Spanish, Portuguese and French "/" can mean "such that" in a set ([#1168](https://github.com/daisy/MathCAT/pull/1168), [#1279](https://github.com/daisy/MathCAT/pull/1279)).
- `!!` is "double factorial" ([#837](https://github.com/daisy/MathCAT/pull/837)), and ∶ (ratio) is spoken.
- Limits and norms written in TeX are recognized ([#840](https://github.com/daisy/MathCAT/pull/840)).

**Tables, scripts and layout**
- A plain (unfenced) table no longer says "comma" between rows, and a one-column table no longer says "1 columns" ([#915](https://github.com/daisy/MathCAT/pull/915)). An `array` is read as an array.
- A matrix in parentheses raised to a power no longer says "TEMP NAME of" ([#763](https://github.com/daisy/MathCAT/pull/763)).
- An element with one script before or after it no longer says "none" for the empty script ([#1249](https://github.com/daisy/MathCAT/pull/1249)), and `mmultiscripts` with any number of scripts is read correctly ([#1083](https://github.com/daisy/MathCAT/pull/1083)).
- The table overview counts rows and columns correctly ([#1164](https://github.com/daisy/MathCAT/pull/1164)).

**Elementary math**
- Column addition, subtraction, multiplication and long division (`mstack`, `mlongdiv`) are read, with carries, borrows and repeating decimals, in every language ([#1135](https://github.com/daisy/MathCAT/pull/1135), [#1138](https://github.com/daisy/MathCAT/pull/1138), [#1198](https://github.com/daisy/MathCAT/pull/1198)).

**Other**
- The italic h (ℎ) is read as h, not Planck's constant ([#1226](https://github.com/daisy/MathCAT/pull/1226)).
- Explicit `intent` attributes are no longer overridden by MathCAT's own guesses (fix for [#940](https://github.com/daisy/MathCAT/pull/940)), and intents with no arguments or with nested arguments no longer stop speech ([#1316](https://github.com/daisy/MathCAT/pull/1316), [#1327](https://github.com/daisy/MathCAT/pull/1327)).

### Navigation

- Each row of a system of equations is one equation that you can explore, and zooming into an aligned equation goes one level at a time ([#1140](https://github.com/daisy/MathCAT/pull/1140)).
- Elementary math can be navigated by cell, row, line and long-division part ([#1135](https://github.com/daisy/MathCAT/pull/1135)).
- Parts that say nothing (invisible operators, silent intents) are skipped, and "end of math" is said only at the real edge ([#1203](https://github.com/daisy/MathCAT/pull/1203)).
- Simple mode: zooming into a table row goes to the first cell without saying the column twice ([#1192](https://github.com/daisy/MathCAT/pull/1192)).
- Toggle speak mode turns speech back on with the second press ([#1234](https://github.com/daisy/MathCAT/pull/1234)).
- Navigation errors are fixed when switching to Character mode on a subscript with a superscript ([#1233](https://github.com/daisy/MathCAT/pull/1233)), when going to a placemarker after a new expression is loaded ([#1319](https://github.com/daisy/MathCAT/pull/1319)), when zooming on a currency such as $3 ([#1008](https://github.com/daisy/MathCAT/pull/1008)), and when navigating an intent on a leaf such as gcd or on the `math` element.
- Navigation braille highlights the right part when navigation is on a part that MathCAT made, and the table row separator is not part of the highlight ([#1311](https://github.com/daisy/MathCAT/pull/1311)).

### Braille

**Nemeth**
- Checked against the examples in the Nemeth Code 2022 (Rules 3–24), with many fixes: abbreviations and units spacing, omissions and print spaces, characters such as ∎, ‰ and Å, negated signs, and new characters ([#1259](https://github.com/daisy/MathCAT/pull/1259)).
- Bold minus, double bars and arrows, and boldface only for the signs the code lists ([#1236](https://github.com/daisy/MathCAT/pull/1236), [#1240](https://github.com/daisy/MathCAT/pull/1240)). Arrows and ⊁ follow Rule 22 ([#1147](https://github.com/daisy/MathCAT/pull/1147)).
- Styled Greek letters, Russian letters, Fraktur digits and math italic letters ([#1095](https://github.com/daisy/MathCAT/pull/1095), [#1228](https://github.com/daisy/MathCAT/pull/1228)).
- No omission sign for spaces at the start or end of the math ([#1276](https://github.com/daisy/MathCAT/pull/1276)).

**UEB**
- Grade 1 indicators follow GTM 1.7 (2025) and BANA's 2026 guidance; equilibrium arrows don't get one ([#1287](https://github.com/daisy/MathCAT/pull/1287), [#1291](https://github.com/daisy/MathCAT/pull/1291)).
- Function names such as sin, arctan and min are not treated as words, so they are not contracted (UEB 2025 update, [#892](https://github.com/daisy/MathCAT/pull/892)). Separate letter variables are not contracted together (v = st), nor are letters in a capital passage ([#1287](https://github.com/daisy/MathCAT/pull/1287)).
- GTM Section 3 (2018): triple bar "similar to", the bullet operator, and "(mod 4)" ([#1291](https://github.com/daisy/MathCAT/pull/1291)).
- Script letters, styled nabla, theta and kappa fixed, and a stray character removed ([#1230](https://github.com/daisy/MathCAT/pull/1230)).

**CMU (Spanish and Portuguese)**
- Many fixes and tests from the CMU book: a blank between an amount and its unit, ordinals, the "tends to" arrow, Fraktur, ∣, ∠ and ℃, "/" as "such that", and "mod" ([#1177](https://github.com/daisy/MathCAT/pull/1177), [#1181](https://github.com/daisy/MathCAT/pull/1181), [#1229](https://github.com/daisy/MathCAT/pull/1229), [#1279](https://github.com/daisy/MathCAT/pull/1279), [#1285](https://github.com/daisy/MathCAT/pull/1285)).
- Bold is not marked by default; a new `CMU_Bold` setting can turn it on ([#1279](https://github.com/daisy/MathCAT/pull/1279)).
- The characters ~ and ∼ were wrong ([#1053](https://github.com/daisy/MathCAT/pull/1053)).

**LaTeX and ASCIIMath**
- H₂O and Na⁺ keep their `_` and `^` ([#1247](https://github.com/daisy/MathCAT/pull/1247)); "mod" is spaced ([#1284](https://github.com/daisy/MathCAT/pull/1284)); invisible brackets `{: :}` are used for undelimited tables ([#1032](https://github.com/daisy/MathCAT/pull/1032)); bold digits and a stray marker character are fixed ([#874](https://github.com/daisy/MathCAT/pull/874), [#876](https://github.com/daisy/MathCAT/pull/876)); 10 000 is `10\ 000` ([#1227](https://github.com/daisy/MathCAT/pull/1227)).

**Other codes**
- Script letters were wrong in Vietnamese, French, CMU, Russian and Swedish braille ([#1235](https://github.com/daisy/MathCAT/pull/1235)); "mod" is spaced in Swedish braille ([#1285](https://github.com/daisy/MathCAT/pull/1285), [#1318](https://github.com/daisy/MathCAT/pull/1318)); Russian braille brailles spaces as blanks ([#1162](https://github.com/daisy/MathCAT/pull/1162)).

### Chemistry

- Every equilibrium arrow (⇋, ⥂, ⥄ and others) is spoken instead of stopping speech ([#1314](https://github.com/daisy/MathCAT/pull/1314)).
- mhchem's equilibrium arrows and MathJax 4's arrow characters are recognized ([#1251](https://github.com/daisy/MathCAT/pull/1251)).
- Tables whose cells look like chemistry, such as (AB)ᵢⱼ, are read correctly ([#1323](https://github.com/daisy/MathCAT/pull/1323)).
- The state "(ac)" (aqueous in Spanish and Portuguese) is recognized ([#1166](https://github.com/daisy/MathCAT/pull/1166)).
- Deeply nested formulas and tables no longer take a very long time ([#1210](https://github.com/daisy/MathCAT/pull/1210), [#1212](https://github.com/daisy/MathCAT/pull/1212)).

### Math from MathJax 4, LaTeX and other tools

- MathJax 4's arrow characters and `\ce{...}` chemistry are handled.
- `\mid` (∣) in sets and probabilities ([#1168](https://github.com/daisy/MathCAT/pull/1168)); `\vec` and other combining arrow accents ([#1067](https://github.com/daisy/MathCAT/pull/1067)).
- Greek Σ and Π used as sum and product are read as sum and product ([#958](https://github.com/daisy/MathCAT/pull/958)), and many mis-mapped Greek math letters are fixed ([#769](https://github.com/daisy/MathCAT/pull/769)).
- "arc sin" with a space is one function name ([#1167](https://github.com/daisy/MathCAT/pull/1167)), and Roman numerals are recognized without being confused with names such as "mcd" ([#1239](https://github.com/daisy/MathCAT/pull/1239), [#1249](https://github.com/daisy/MathCAT/pull/1249)).
- Named HTML entities longer than 10 letters ([#922](https://github.com/daisy/MathCAT/pull/922)), `mfenced` separators ([#895](https://github.com/daisy/MathCAT/pull/895)), ellipses written as `<mo>...</mo>` ([#1055](https://github.com/daisy/MathCAT/pull/1055)) and primes with an author's intent ([#1169](https://github.com/daisy/MathCAT/pull/1169)) are handled.

### Reliability and speed

- Some very large or deeply nested math made MathCAT take exponential time. The size of the output is now limited ([#1215](https://github.com/daisy/MathCAT/pull/1215)), and the chemistry cases are fixed ([#1210](https://github.com/daisy/MathCAT/pull/1210), [#1212](https://github.com/daisy/MathCAT/pull/1212)).
- Several crashes and failures to speak are fixed: a `|` before a closing bracket ([#873](https://github.com/daisy/MathCAT/pull/873)), chemistry with prescripts ([#1071](https://github.com/daisy/MathCAT/pull/1071)), wrong digit ranges in some languages ([#875](https://github.com/daisy/MathCAT/pull/875)), and the intent and navigation cases above.
- With "Use Voice's Language (Auto)", MathCAT no longer reloads its rules when the language changes but uses the same rule files, for example "en-us" and "en" ([#1325](https://github.com/daisy/MathCAT/pull/1325)), and the speech style, decimal separator and "/" as "such that" follow the detected language ([#1297](https://github.com/daisy/MathCAT/pull/1297), [#1326](https://github.com/daisy/MathCAT/pull/1326)).

### For developers

- `set_mathml` and the other API calls return an error for input whose speech, braille or intent tree would be far larger than the MathML ([#1215](https://github.com/daisy/MathCAT/pull/1215)).
- `LanguageAuto` (with `Language: Auto`) now sets the speech files, the decimal separator and language-dependent parsing ([#1297](https://github.com/daisy/MathCAT/pull/1297), [#1325](https://github.com/daisy/MathCAT/pull/1325), [#1326](https://github.com/daisy/MathCAT/pull/1326)).
- SAPI5 output has valid pause and end tags ([#1320](https://github.com/daisy/MathCAT/pull/1320)). The text-to-speech option of `mathml2text` was removed ([#935](https://github.com/daisy/MathCAT/pull/935)).
- Rules can be embedded per language and braille code with `lang-*` and `braille-*` features ([#816](https://github.com/daisy/MathCAT/pull/816)).

## Thanks

Thanks to everyone who contributed to MathCAT since 0.7.7: yasumorishima, NSoiffer, pablgonz, moritz-gross, hammera, michaldziwisz, MartheGjelstad, dkager, trypsynth, Kostenkov-2021, TimArborealis, AmirStillAlive, cary-rowen, wittjeff, shunito, antocreadev, Seyamalam, ModeEric, davidcarlisle, jiajunz-work, olivierthiffault, masonium, mixa2010, doctorcolossus, AdamMagued, lexoliu, AnGabSS, dtsengchromium, Johannes Randén, and the translators of the NVDA add-on.
