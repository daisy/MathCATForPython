# Changes since 0.7.7: categorized source list for the 0.7.9 release notes

This is the list the 0.7.9 release notes (`RELEASE_NOTES-0.7.9-*.md` at the top of this repository) were written from. Every commit is listed with a category, so the notes can be rebuilt or extended when more changes land, without starting over.

## What is covered

**MathCAT** (daisy/MathCAT), branch `beta-0.7.9`:
- From the 0.7.7 release, commit `46275412` ("update to actual release"). This is the release-candidate commit that set the version to 0.7.7. The `v0.7.7` tag is not used: it points at an earlier commit on `main` (version 0.7.6-rc.4), so counting from it would leave out about 80 commits from September and October that were never in the 0.7.7 release.
- Up to and including commit `c09982c9` (2026-12-18, #1328).
- All non-merge commits: `git log --no-merges 46275412..origin/beta-0.7.9`. That is 469 commits, 266 of them in the notes.

**NVDA add-on** (daisy/MathCATForPython), branch `beta-0.7.9`: from tag `V0.7.7` up to and including commit `ed27881` (see the table at the end).

## Categories

- `languages/<code>`: a change to one language's speech or navigation.
- `speech`, `navigation`, `chemistry`, `input` (how MathML from MathJax, LaTeX and other tools is read), `settings`, `reliability` (hangs, crashes, speed).
- `braille/<code>`: a change to one braille code (`several` when it affects more than one).
- `internal/<kind>`: not in the notes. `code` (refactoring), `deps`, `ci`, `tests`, `docs`, `tooling`, `version`, `translation-status` (a translator marking entries as checked, with no change in speech) and `already-released` (the same change was already in 0.7.7 through another commit).

"In notes" says whether the change is described in the release notes.

## Updating for new changes

1. List the MathCAT commits that are not in the table yet, giving the path of a MathCAT checkout with `origin/beta-0.7.9` fetched:

   ```
   python release-notes/new_changes.py path/to/MathCAT
   ```

   It prints a table row for each new commit, with the category left as `?`.
2. Give each new row a category and "In notes" value, and add the rows to the top of the MathCAT table below.
3. Add the user-facing changes to the release notes, in the summary if they are important and in the details under the same category. When the version changes (for example to 0.7.9-beta.2 or 0.7.9-rc.1), rename the notes file to match: the build puts the highest-versioned `RELEASE_NOTES-*.md` at the top of the release page.
4. Update "Up to and including" above.

## MathCAT commits

| Commit | Date | PR | Category | In notes | Title |
|---|---|---|---|---|---|
| c09982c9 | 2026-12-18 | #1328 | languages/ja | yes | ja: say 上付き for operator superscripts and 体積 for volume (#1328) |
| dd8b72b6 | 2026-12-18 | #1327 | input | yes | canonicalize: don't merge rows whose arg names differ (fixes #1257) (#1327) |
| 64dc4ed7 | 2026-12-18 | #1326 | settings | yes | With Language: Auto, decide "slash means such that" from LanguageAuto (#1326) |
| 02272594 | 2026-12-18 | #1325 | settings | yes | Skip reloading speech rules when a language change uses the same rule files (#1325) |
| d47c3c26 | 2026-12-18 | #1323 | chemistry | yes | Chemistry: parse a table cell again after undoing a chemistry parse (fixes #527) (#1323) |
| a473b80a | 2026-12-18 | #1322 | internal/docs | no | docs: Pitch and CapitalLetters_Pitch are a percentage change, default 0 (fixes #1321) (#1322) |
| 275acda6 | 2026-12-17 | #1320 | settings | yes | SAPI5: well-formed pause tags and matching end tags (fixes #1292) (#1320) |
| 660171ca | 2026-12-17 | #1319 | navigation | yes | Navigation: a new expression clears the placemarkers (fixes #1317) (#1319) |
| 52682686 | 2026-12-17 | #1318 | braille/swedish | yes | Swedish: space before infix mod (part of #1286) (#1318) |
| c975d223 | 2026-12-18 | #1315 | internal/translation-status | no | ja: mark the modulo phrase を法として as verified (#1315) |
| 2b2c8b11 | 2026-12-17 | #1316 | speech | yes | Intent: an intent with no arguments on an mrow is a leaf, not an mrow (fixes #1255) (#1316) |
| e5812494 | 2026-12-17 | #1314 | chemistry | yes | Chemistry: speak every equilibrium arrow instead of failing (fixes #1313) (#1314) |
| 18d38ad3 | 2026-12-18 | #1312 | languages/ja | yes | ja: give every equilibrium arrow a reading, and read arctg, ctg, cotg, arcctg, arccotg as trig names (#1312) |
| 8716dbac | 2026-12-17 | #1311 | navigation | yes | Navigation braille: nodes that intent made, and the table row separator in the highlight (#1311) |
| c5e9c60d | 2026-12-17 | #1285 | braille/cmu-swedish | yes | CMU, Swedish: treat "mod" like the function name "div" (#1285) |
| 4be64380 | 2026-12-17 | #1233 | navigation | yes | Navigation: keep position when switching to Character mode on an inferred node (#1233) |
| 208bc75f | 2026-12-17 | #1309 | speech | yes | Speak "a ≡ b (mod n)" and "a ≡ b mod n" as congruences (#1309) |
| 7294c564 | 2026-12-16 | #1297 | settings | yes | Prefs: keep the auto-detected language (LanguageAuto) for speech files and separators (#1297) |
| 33727f9e | 2026-12-17 | #1305 | languages/ja | yes | ja: read cosec, cotan, tang, ... like csc, cot, tan, ... (#1305) |
| 38a9f04c | 2026-12-16 | #1282 | internal/tests | no | tests/Languages/hu/elem_math.rs: added repeating decimal test (#1282) |
| 02358ae1 | 2026-12-16 | #1291 | braille/ueb | yes | UEB: GTM Section 3 (2018 update) and no grade 1 indicator before equilibrium arrows (#1291) |
| d9fa10da | 2026-12-16 | #1290 | languages/fa | yes | Add Persian (fa) speech and navigation support for MathCAT 0.7.9 (#1290) |
| dfa51f26 | 2026-12-16 | #1168 | input | yes | canonicalize: read "∣" (\mid) as "\|" in set builders and in P(A ∣ B) (#1168) |
| f7d2b67c | 2026-12-17 | #1289 | languages/ja | yes | ja: speak arcsin, arcsinh, ... written as <mi> text (#1289) |
| 5d15adfb | 2026-12-16 | #1272 | languages/pl | yes | Polish: improve ClearSpeak and SimpleSpeak speech and navigation for 0.7.9 (#1272) |
| f08550ed | 2026-12-16 | #1162 | languages/ru | yes | Improve Russian mathematical speech and braille output: (#1162) |
| ef1f4a29 | 2026-12-16 | #1264 | languages/sv | yes | Swedish update 0.7.9 (#1264) |
| 48ff51c8 | 2026-12-15 | #1288 | speech | yes | Speak the ISO inverse hyperbolic names (arsinh, ...) like arcsinh, ... (#1288) |
| 82c94aed | 2026-12-15 | #1287 | braille/ueb | yes | UEB: audit GTM tests against GTM 1.7 / BANA 2026; separate letters, element letters, function names, "mod" (#1287) |
| fbfe0913 | 2026-12-15 | #1284 | braille/latex-asciimath | yes | LaTeX, ASCIIMath: space "mod" so it isn't joined to its operands (#1284) |
| fe214d63 | 2026-12-15 | #1279 | braille/cmu | yes | CMU: "/" as "such that", typeform prefs (bold unmarked), ordinals without a period, abbreviated forms, more book tests (#1279) |
| 179f4b48 | 2026-12-15 | #1252 | languages/hu | yes | Update latest english rule related changes to the hungarian rules, and added new tests (#1252) |
| c8f5a8a6 | 2026-12-15 | #1261 | languages/nb | yes | Update nb (#1261) |
| 9850298b | 2026-12-15 | #1276 | braille/nemeth | yes | Nemeth: no omission sign for spaces at the start or end of the math when the first or last element is in an mrow (#1276) |
| 7a011f77 | 2026-12-14 | #1253 | languages/es | yes | es: mark the multiscripts texts "vacío" and "y" as translated (#1253) |
| 3588d574 | 2026-12-14 | #1254 | languages/es | yes | es: review names in the arrow and operator blocks of unicode-full.yaml (#1254) |
| 6e392638 | 2026-12-14 | #1259 | braille/nemeth | yes | Nemeth braille output: 2022 code examples -- characters, units and abbreviations, omissions, print spaces, negated signs (#1259) |
| cc17e70a | 2026-12-12 | #1251 | chemistry | yes | Equilibrium arrows: correct Unicode mappings; MathJax private-use arrows become real arrows (#1251) |
| f47d86ae | 2026-12-13 | #1234 | navigation | yes | Navigation: ToggleSpeakMode switches back on the second press (#1234) |
| acdbda95 | 2026-12-13 | #1239 | input | yes | canonicalize: a function name like mcd, or a lower case name before "(", is not a roman numeral (#1239) |
| 071bdac1 | 2026-12-13 | #1250 | languages/es | yes | es: fix odd operator names in unicode.yaml and unicode-full.yaml (#1250) |
| a1f57ae3 | 2026-12-12 | #1249 | speech | yes | Speech: one pair of multiscripts doesn't say "none" (#1142); roman numeral oxidation state with a subscript (#1249) |
| cdbe39e8 | 2026-12-12 | #1248 | speech | yes | Speech: no "times" before a unit after brackets; chemistry intent on the child of math (#1248) |
| ebc84043 | 2026-12-13 | #1245 | languages/hu | yes | Sync latest rule changes from english rules, fixing auditor warnings, and extended tests (#1245) |
| 6443e21d | 2026-12-12 | #1238 | languages/es | yes | es: function names from the CMU, and "pertenecientes a" in sets (#1238) |
| ec69b700 | 2026-12-12 | #1247 | braille/latex-asciimath | yes | LaTeX braille: keep "_" and "^" on single-character mmultiscripts scripts (#1247) |
| 9696cee0 | 2026-12-13 | #1246 | languages/ja | yes | ja: say プランク定数 for the planck-constant intent, and verify ℎ (#1246) |
| c287c13f | 2026-12-12 | #1243 | languages/ja | yes | ja: read ㏍ as ケーケー and ㍺ as 国際単位 (#1243) |
| 0064cec0 | 2026-12-12 | #1241 | internal/translation-status | no | ja: verify the black circled letters word in unicode-full.yaml (#1241) |
| 1e4aedb5 | 2026-12-12 | #1226 | speech | yes | unicode: read U+210E (italic h) as h, not Planck's constant (#1226) |
| 655b7167 | 2026-12-12 | #1237 | languages/es | yes | es: units and currencies with no number are singular, and units use their SI names (#1237) |
| 616bce80 | 2026-12-11 | #1240 | braille/nemeth | yes | Braille output: Nemeth abbreviation spacing, bold only for listed signs, arrows, undefined characters (#1240) |
| 8533c332 | 2026-12-10 | #1236 | braille/nemeth | yes | Nemeth: write boldface minus, double bars, and arrows correctly (#1236) |
| 7704b1e9 | 2026-12-10 | #1235 | braille/several | yes | Braille: fix script letters in Vietnam, French, CMU, Russian and Swedish (#1235) |
| 6d4d0a72 | 2026-12-09 | #1229 | braille/cmu | yes | CMU: ordinals, "tends to" arrow, bold and Fraktur prefixes, ℭ and 𝒫 by intent; es: $ is peso (#1229) |
| f4c055d8 | 2026-12-09 | #1230 | braille/ueb | yes | UEB: fix script letters, styled nabla and theta/kappa, and a leaked character (#1230) |
| 3250d0e6 | 2026-12-09 | #1228 | braille/nemeth | yes | Nemeth: fix styled Greek, Russian letters, fraktur digits, and math-italic letters (#1228) |
| fa43c533 | 2026-12-09 | #1227 | braille/latex-asciimath | yes | Fix ASCIIMath NBSP so 10 000 is 10\ 000, not 10\000. (#1227) |
| 9c70690e | 2026-12-10 | #1225 | languages/ja | yes | ja: say the parentheses of (fg)(x) (catch up with #1188) (#1225) |
| a642c521 | 2026-12-09 | #1222 | languages/nb | yes | Update nb (#1222) |
| 2a5e2ef0 | 2026-12-09 | #1219 | input | yes | canonicalize: infer a unit after a power of ten (scientific notation), with the CMU blank before it (#1219) |
| 649f388e | 2026-12-09 | #1218 | languages/vi | yes | DefinitionValue: read an empty dictionary as an empty map (vi units after a number) (#1218) |
| 5b678e11 | 2026-12-09 | #1216 | speech | yes | intent: read f^{-1}(x) as an inverse function, not only for trig names (#1216) |
| a8cc499e | 2026-12-09 | #1188 | input | yes | canonicalize: read (g/f)(x) and (fg)(x) as a function applied to x (#1188) |
| 5b28bdf4 | 2026-12-08 | #1215 | reliability | yes | Limit the size of the speech and the intent tree to prevent exponential-time inputs (#1215) |
| 73eb6da1 | 2026-12-09 | #1199 | internal/tests | no | tests/Languages/hu/elem_math.rs: added Neil doed english repeating numbers related test updates into the elem_math.rs hungarian file (#1199) |
| a6e3cc7f | 2026-12-09 | #1214 | languages/ja | yes | ja: say 式 for a compound base of munder/mover, not 数量 (#1214) |
| 5d0902cb | 2026-12-08 | #1171 | input | yes | canonicalize: keep ":" in a time with intent=':time' (not a ratio) (#1171) |
| 439ae338 | 2026-12-08 | #1187 | languages/es | yes | es: say the parentheses of a function like (fg) in (fg)(x) (#1187) |
| 5e396db7 | 2026-12-08 | #1178 | languages/es | yes | es: partitives in -avo up to 1/99 for ClearSpeak ordinal fractions (RAE) (#1178) |
| fa2dc49e | 2026-12-08 | #1177 | braille/cmu | yes | CMU: add ∣, ∠ (with auxiliary parentheses) and ℃, and add the blank after \| only before dots 1, 2 or 3 (#1177) |
| ae724128 | 2026-12-08 | #1181 | braille/cmu | yes | CMU: put a blank between the amount and the unit, as in appendix 1.1 (#1181) |
| 1e23475f | 2026-12-08 | #1176 | braille/several | yes | braille: read the italic h (U+210E) as h, like the other italic letters (#1176) |
| 731a5f33 | 2026-12-08 | #1207 | languages/es | yes | es: remove the temporary arc-trig rules (fixed by #1167) and don't count a row label as a column in the table overview (#1207) |
| 3ca47e59 | 2026-12-08 | #1212 | chemistry | yes | Chemistry: scan each table once so nested tables don't take exponential time (#1212) |
| 364a2582 | 2026-12-08 | #1170 | speech | yes | speech: add optional word contractions for a language (es: "de el" -> "del") (#1170) |
| 099d06f7 | 2026-12-08 | #1210 | chemistry | yes | Chemistry: score a script's base once so nested bases don't take exponential time (#1206) (#1210) |
| 83d5f43c | 2026-12-08 | #1169 | input | yes | canonicalize: don't turn a prime with an author intent into a superscript (#1169) |
| c55e4d32 | 2026-12-08 | #1167 | input | yes | canonicalize: merge "arc" with the trig name when there is a space between them (#1167) |
| fb792d23 | 2026-12-08 | #1203 | navigation | yes | Navigation: skip what says nothing (silent intents and invisible operators) (#1203) |
| 56048dc4 | 2026-12-09 | #1201 | languages/ja | yes | ja: say バツじるし for a menclose crossed out both ways (#1201) |
| fd838117 | 2026-12-09 | #1200 | internal/translation-status | no | ja: mark the spell entries in ClearSpeak_Rules.yaml and general.yaml as verified (#1200) |
| 639697fd | 2026-12-07 | #1198 | navigation | yes | Elementary math: fix two small speech/navigation bugs (#1198) |
| 607fe782 | 2026-12-07 | #1186 | languages/es | yes | es: compare mn with '1' as text, so a decimal part like 01 keeps its zero (#1186) |
| 400b2152 | 2026-12-07 | #1180 | languages/es | yes | es: read ∡ as «medida del ángulo» (#1180) |
| 13f9e26a | 2026-12-07 | #1179 | languages/es | yes | es: add tests for χ, ϰ, ϱ, ㏂, ㏘, « », braces, Terse hyperbolic and -avo partitives (#1179) |
| 856f08e2 | 2026-12-07 | #1192 | navigation | yes | Simple mode: zooming into a table row goes into the first cell (#1192) |
| 72fc4782 | 2026-12-07 | #1191 | internal/translation-status | no | ja: mark the spell entries in unicode.yaml and unicode-full.yaml as verified (#1191) |
| e6ac525b | 2026-12-07 | #1190 | internal/translation-status | no | ja: verify the compatibility forms at the end of unicode-full.yaml (#1190) |
| 08509ebd | 2026-12-07 | #1166 | chemistry | yes | chemistry: recognize the state "(ac)" (aqueous in Spanish and Portuguese) (#1166) |
| 000b84be | 2026-12-07 | #1165 | internal/tooling | no | audit-translations: read an empty mapping as an empty set, as MathCAT does (#1165) |
| 5103d1be | 2026-12-07 | #1164 | speech | yes | overview: count table rows and columns from the mtable itself (#1164) |
| 83d50637 | 2026-12-07 | #1185 | internal/translation-status | no | ja: verify the MathType private-use letters in unicode-full.yaml (#1185) |
| 983f5a54 | 2026-12-07 | #1184 | languages/ja | yes | ja: read the Roman numeral characters in U+2160-217F by their value (#1184) |
| ac175f23 | 2026-12-07 | #1183 | languages/ja | yes | ja: speak derivatives, partial derivatives and integrals (catch up with #938) (#1183) |
| 520d573d | 2026-12-04 |  | braille/nemeth | yes | Nemeth and UEB fixes found while checking matrix examples |
| d2d3bb72 | 2026-12-04 |  | braille/ueb | yes | UEB: place grade 1 indicators per GTM 1.7.5(b)/(c) |
| 39195579 | 2026-12-04 | #1156 | languages/hu | yes | Sync latest translation updates synce november 30 state (#1156) |
| 933774c1 | 2026-12-05 | #1155 | languages/ja | yes | Japanese: check the elementary math speech and the navigation words (#1155) |
| 87968f4d | 2026-12-04 | #1160 | languages/es | yes | es: calculus rules from #938 (Leibniz, operator and partial derivatives, W3C intents) (#1160) |
| 6d88096f | 2026-12-04 | #1159 | languages/es | yes | es: read :date and :time written as an mrow, and dates with '.' (#1159) |
| 3f7b91bb | 2026-12-03 |  | internal/version | no | Bump version to 0.7.9-beta.1 |
| b23a04b9 | 2026-12-03 | #1152 | internal/ci | no | CI: publish pre-releases for beta-* and rc-* branches and mirror them downstream (#1152) |
| 6e95d432 | 2026-12-03 | #939 | languages/ru | yes | Expand Russian W3C intent speech support (#939) |
| 42ae5763 | 2026-12-03 | #938 | speech | yes | Preserve tokens and test W3C intent speech (#938) |
| a688ee03 | 2026-12-03 | #1070 | input | yes | Improve pseudo-script handling in canonicalize (#1070) |
| 8bc82ce2 | 2026-12-03 | #992 | languages/es | yes | es: speak the :time and :date intent properties (#992) |
| 7dab694a | 2026-12-03 | #1067 | input | yes | Canonicalize combining arrow accents to the spacing arrows (#1067) |
| 2b018afc | 2026-12-02 | #1071 | chemistry | yes | Chemistry: fix crashes in `has_numerical_prescripts` (#1071) |
| d6d319c1 | 2026-12-02 | #1149 | internal/code | no | Remove duplicate in/out/start/end navigation keys from definitions.yaml files (#1149) |
| 96f2c9ee | 2026-12-02 | #1148 | internal/tooling | no | Recognize !t/!T YAML tags in the editor (#1148) |
| f0b06580 | 2026-12-02 | #1147 | braille/nemeth | yes | Nemeth: fix arrow and ⊁ cells per Nemeth 2022 Rule 22 (#1147) |
| a7998d05 | 2026-12-02 | #1146 | languages/es | yes | es: review the navigation phrases for equation, line and case rows (#1146) |
| 0a33aeb9 | 2026-12-02 | #1133 | internal/tooling | no | audit-translations: accept translation status tags (!t, !T) in definitions.yaml (#1133) |
| 1ee3ae3b | 2026-12-02 | #1079 | internal/code | no | include-zip: only match direct children in find_files_in_dir_that_ends_with_shim (#1079) |
| 390874b3 | 2026-12-02 | #1136 | languages/es | yes | es: elementary math and the new navigation phrases (#1136) |
| cf843da3 | 2026-12-01 | #1143 | internal/ci | no | CI: fail if committed *.rs or *.yaml files are stored with CRLF (#1143) |
| 8e217852 | 2026-12-02 | #1119 | internal/ci | no | Sync translator audit require changes, normalize line endings of CMU unicode files (#1119) |
| d2663e64 | 2026-12-02 | #1086 | languages/es | yes | es: read empty multiscript slots as «vacío» (#1086) |
| 7ae6e3dd | 2026-12-01 | #1141 | internal/tests | no | fix test which used '.' instead of ',' in the MathML (#1141) |
| 1bab996e | 2026-12-01 | #1140 | navigation | yes | Parse each row of a system of equations as one equation so navigation can move through its parts. (#1140) |
| b1c01a49 | 2026-12-01 | #1138 | navigation | yes | Share navigate.yaml across languages; add elementary math to all languages (#1138) |
| 74c5ceda | 2026-11-30 | #1135 | navigation | yes | Elementary math: digit grid, navigation, and speech (#1135) |
| 5797a4f6 | 2026-11-30 | #1134 | internal/code | no | Cargo.toml/AGENTS.md cleanup and Swedish braille cleanup (#1134) |
| eccca6c9 | 2026-11-30 | #1132 | internal/deps | no | build(deps): bump the rust-dependencies group with 5 updates (#1132) |
| e630ae9c | 2026-11-30 | #1127 | internal/deps | no | build(deps): bump anyhow from 1.0.104 to 1.0.105 (#1127) |
| 307873fb | 2026-11-30 | #1126 | internal/deps | no | build(deps): bump env_logger from 0.11.11 to 0.11.12 (#1126) |
| b0849a26 | 2026-11-30 | #1125 | internal/deps | no | build(deps): bump elements_rs from 0.2.8 to 0.2.9 (#1125) |
| c43549a3 | 2026-11-30 | #1131 | internal/deps | no | Add dependency groups for Rust and fuzz dependencies (#1131) |
| ee0402d6 | 2026-12-01 | #1123 | languages/ja | yes | ja: read metre units squared and cubed as 平方 and 立方 (#1123) |
| 9de58244 | 2026-12-01 | #1122 | languages/ja | yes | ja: read ⇒ as ならば (#1122) |
| d8f1de2e | 2026-11-29 | #1116 | internal/translation-status | no | ja: verify the MathType integrals and zeros (U+EF00-EFFF) in unicode-full.yaml (#1116) |
| 38675d1e | 2026-11-29 | #1117 | internal/translation-status | no | ja: verify the private-use symbols in U+F700-F8FF in unicode-full.yaml (#1117) |
| bc032652 | 2026-11-29 | #1118 | internal/translation-status | no | ja: verify the CJK brackets and dashes in U+3000-30FF in unicode-full.yaml (#1118) |
| 8758e6d6 | 2026-11-26 | #1114 | internal/translation-status | no | ja: verify the MathType integral loops and accents (U+EE00-EEFF) in unicode-full.yaml (#1114) |
| 5a6fdeb1 | 2026-11-26 | #1113 | internal/translation-status | no | ja: verify the Cyrillic small letters (U+0430-044F) in unicode-full.yaml (#1113) |
| 68a8fc72 | 2026-11-26 | #1112 | internal/translation-status | no | ja: verify the combining marks and Greek extras (U+0300-03FF) in unicode-full.yaml (#1112) |
| 557b26d6 | 2026-11-25 | #1095 | braille/nemeth | yes | Fix Nemeth braille for styled Greek capitals (#1095) |
| 450e8e57 | 2026-11-26 | #1110 | internal/translation-status | no | ja: verify the rest of the miscellaneous symbols (U+2600-26FF) in unicode-full.yaml (#1110) |
| ac7c55fd | 2026-11-26 | #1108 | internal/translation-status | no | ja: verify the miscellaneous technical symbols (U+2300-23FF) in unicode-full.yaml (#1108) |
| b88814e9 | 2026-11-26 | #1107 | internal/translation-status | no | ja: verify the supplemental punctuation (U+2E00-2E3B) in unicode-full.yaml (#1107) |
| 32fb145b | 2026-11-25 | #1106 | internal/translation-status | no | ja: verify the spacing modifier letters (U+02B0-02FF) in unicode-full.yaml (#1106) |
| 7a0bac83 | 2026-11-24 | #1100 | internal/translation-status | no | ja: verify the rest of the geometric shapes (U+25A0-25FF) in unicode-full.yaml (#1100) |
| 035dab02 | 2026-11-24 | #1101 | internal/translation-status | no | ja: verify the MathType negated relations (U+EA00-EAFF) in unicode-full.yaml (#1101) |
| aad697c7 | 2026-11-23 | #1102 | internal/deps | no | build(deps): bump zip from 9.6.0 to 9.8.1 (#1102) |
| 01fd167a | 2026-11-23 | #1103 | internal/deps | no | build(deps): bump clap from 4.6.7 to 4.6.9 (#1103) |
| d370bfa7 | 2026-11-23 | #1104 | internal/deps | no | build(deps): bump regex from 1.13.1 to 1.13.2 (#1104) |
| 070fa83e | 2026-11-24 | #1105 | internal/translation-status | no | ja: verify the MathType bracket pieces (U+EC00-ECFF) in unicode-full.yaml (#1105) |
| 5c6fc0f7 | 2026-11-22 |  | internal/code | no | remove unused var used in feature 'include-zip' |
| 2cb1587f | 2026-11-23 | #1098 | internal/translation-status | no | ja: verify the miscellaneous symbols and arrows (U+2B00-2BFF) in unicode-full.yaml (#1098) |
| 327b410f | 2026-11-23 | #1097 | internal/translation-status | no | ja: verify the rest of the U+22xx operators in unicode-full.yaml (#1097) |
| 4f932691 | 2026-11-23 | #1096 | internal/translation-status | no | ja: verify the MathType arrows (U+EB00-EBFF) in unicode-full.yaml (#1096) |
| 00f1c7c5 | 2026-11-23 | #1093 | internal/translation-status | no | ja: verify the general punctuation, currency and symbol combining marks (U+2000-20FF) in unicode-full.yaml (#1093) |
| 27e73c69 | 2026-11-23 | #1092 | internal/translation-status | no | ja: verify the dingbats, math symbols-A and arrows-A (U+2700-27FF) in unicode-full.yaml (#1092) |
| c126c4e9 | 2026-11-23 | #1091 | internal/translation-status | no | ja: verify the letterlike symbols, number forms and arrows (U+2100-21FF) in unicode-full.yaml (#1091) |
| a277f7a9 | 2026-11-23 | #1090 | languages/ja | yes | ja: remove the unicode-full.yaml entries that unicode.yaml already defines (#1090) |
| 38e38c0c | 2026-11-23 | #1089 | internal/translation-status | no | ja: verify the miscellaneous math symbols-B (U+2900-29FF) in unicode-full.yaml (#1089) |
| 2d565e3f | 2026-11-22 | #1087 | internal/translation-status | no | ja: verify the MathType relation symbols (U+E900-E9FF) in unicode-full.yaml (#1087) |
| a5c80445 | 2026-11-22 | #1084 | internal/translation-status | no | ja: verify the supplemental math operators (U+2A00-2AFF) in unicode-full.yaml (#1084) |
| d25f65f0 | 2026-11-21 | #1085 | languages/es | yes | es: review Google-translated entries in unicode-full.yaml (#1085) |
| c47d8cd1 | 2026-11-21 | #1080 | internal/tooling | no | Add Issue templates for #947 (#1080) |
| 05e5e986 | 2026-11-21 | #1083 | speech | yes | Mmultiscripts (#1083) |
| 27738278 | 2026-11-21 | #1082 | languages/es | yes | es: add tex, barn, gon, dioptría, quilate and vuelta units (#1082) |
| 26af83e3 | 2026-11-22 | #1078 | internal/translation-status | no | ja: add the circled and parenthesized ideographs and katakana, and verify the enclosed numbers (#1078) |
| 502780d4 | 2026-11-21 | #1081 | languages/es | yes | es: limsup/liminf as límite superior/inferior, and min/max/sup/inf with the condition at the end (again) (#1081) |
| 4694007a | 2026-11-21 | #1077 | languages/es | yes | Revert "Spanish: limsup/liminf as "límite superior/inferior", and min/max/sup…" (#1077) |
| 2cb95314 | 2026-11-21 | #1075 | speech | yes | en: speak ㏂ and ㏘ as a.m. and p.m., not attometers and picometers (#1075) |
| a8015e50 | 2026-11-21 | #1076 | languages/ja | yes | ja: add the telegraph symbols for months, hours and days to unicode-full.yaml (#1076) |
| b9d342d7 | 2026-11-21 | #1007 | languages/es | yes | Spanish: limsup/liminf as "límite superior/inferior", and min/max/sup/inf with the condition at the end (#1007) |
| 1b6e0dcd | 2026-11-21 |  | internal/code | no | fix compile problem with 'no-unsafe' feature |
| 84b212dd | 2026-11-21 | #1040 | languages/sv | yes | Update Swedish_Rules.yaml (#1040) |
| 87e9491e | 2026-11-21 | #1073 | internal/translation-status | no | ja: verify the U+33xx squared units in unicode-full.yaml and add the squared katakana words (#1073) |
| 8234a7d9 | 2026-11-20 |  | input | yes | This is an alternative fix to https://github.com/daisy/MathCAT/pull/1058: Correctly handle roman numerals with (non-breaking) space |
| 284fca01 | 2026-11-21 | #1057 | input | yes | Don't canonicalize ahead in the mixed-fraction check (#1057) |
| 0c366ef3 | 2026-11-21 | #1055 | input | yes | Treat `<mo>...</mo>` as an ellipsis operand (#1055) |
| 6556d92e | 2026-11-20 |  | reliability | yes | Fix crash when intent is on the `math` element. The fix wraps a new math element around it. |
| af3adf02 | 2026-11-20 |  | reliability | yes | Fix crash when intent is on the `math` element. The fix wraps a new math element around it. |
| e461018d | 2026-11-21 | #1072 | speech | yes | Quote the spell values that were bare names, starting with U+23E6 (#1072) |
| 44d08f68 | 2026-11-21 | #1068 | languages/ja | yes | ja: fix the symbol names that Open JTalk misreads, and U+23E6 that stopped the speech (#1068) |
| 1ec46f79 | 2026-11-21 | #1069 | languages/ja | yes | ja: write 角 as かく and 循環節 as 循環せつ, which Open JTalk misread (#1069) |
| e382c55b | 2026-11-20 | #1064 | internal/translation-status | no | ja: verify the U+2070-209F superscripts and subscripts in unicode-full.yaml (#1064) |
| 9c4bc892 | 2026-11-20 | #1063 | languages/ja | yes | ja: read inj lim and proj lim as 帰納極限 and 射影極限, like the limit (#1063) |
| 91b37d7b | 2026-11-20 | #1062 | input | yes | Add the U+2006 forms of lim sup, lim inf, inj lim and proj lim to FunctionNames (#1062) |
| 4c20696f | 2026-11-20 | #1056 | languages/zh | yes | Complete the Simplified Chinese translation (#1056) |
| 13a8b9bb | 2026-11-20 | #1060 | languages/ja | yes | ja: read lim sup and lim inf as じょう極限 and か極限, like the limit (#1060) |
| 6e9817f0 | 2026-11-19 |  | input | yes | Fixes around MathJax 4, primarily arrow chars that it uses. |
| 011e0aab | 2026-11-19 |  | internal/code | no | Just a style fix -- AI has been adding "{" after `if`, `while`, etc. on a new line. Match current style by putting them at the end of the li… |
| 4fd0f27e | 2026-11-19 | #1051 | languages/ja | yes | ja: say 対 for the infix ratio and 毎分回転数 for rpm (#1051) |
| a9962e3b | 2026-11-19 | #1050 | languages/ja | yes | ja: read a decimal exponent with 乗 in ClearSpeak (#1050) |
| 476b19c6 | 2026-11-19 | #1049 | languages/ja | yes | ja: read log_b x as ログ b の x and drop the オブ after a limit (#1049) |
| 86eb30c4 | 2026-11-18 |  | braille/cmu | yes | fix #1053 -- bad char for ~ abnd ∼ |
| 9600991b | 2026-11-17 | #1046 | languages/zh | yes | Update zh-cn from main (#1044) (#1046) |
| 7469f687 | 2026-11-18 | #1045 | languages/ja | yes | ja: with AndSoOn, say まで after the last item of a list (#1045) |
| c274aa13 | 2026-11-17 |  | internal/deps | no | Update Cargo.lock to match Cargo.toml |
| 57f6eb5a | 2026-11-17 |  | braille/latex-asciimath | yes | Bring undelimited table intents into ASCIIMath and LaTeX braille. |
| 7bb60100 | 2026-11-17 | #1043 | languages/ja | yes | ja: add tests for ClearSpeak preferences the en tests cover (#1043) |
| 4def6931 | 2026-11-17 |  | braille/latex-asciimath | yes | fix over agressive use of quotes for single char mtext/mi |
| e32ec8ae | 2026-11-17 |  | internal/code | no | fix clippy warning |
| 6d97e198 | 2026-11-17 |  | braille/latex-asciimath | yes | Add support for generating invisible parens `{: ... :}` Fixes #1032 |
| 4793f55a | 2026-11-16 |  | input | yes | Fix #1023 by recognizing many different kinds of functional heads such as `(sin^2+cos^2)(θ)`. |
| 8935102a | 2026-11-16 | #944 | languages/hu | yes | Update mtable related rule and tests, based with commit 9175f812bff5d1f80894d7a32c3d824ff0336c08 (#944) |
| fb963798 | 2026-11-16 | #1041 | internal/code | no | refactor: simplify enum definitions using auto() for automatic value assignment (#1041) |
| 1cdf2c10 | 2026-11-17 | #1034 | speech | yes | Fix empty ot:/OT: and mid-string OPTIONAL_INDICATOR handling in is_repetitive (#1034) |
| 6af09cc8 | 2026-11-17 | #1039 | internal/translation-status | no | ja: verify the bold, script, fraktur and double-struck letters in unicode-full.yaml (#1039) |
| 2da6f05e | 2026-11-17 | #1038 | internal/translation-status | no | ja: verify the circled letters, ⧫, ⧸ and ⸘ in unicode-full.yaml (#1038) |
| 7bdfd78b | 2026-11-17 | #1037 | internal/translation-status | no | ja: verify the U+26xx star, card suits and music signs in unicode-full.yaml (#1037) |
| df33081b | 2026-11-16 | #1036 | internal/deps | no | build(deps): bump html-escape from 0.3.0 to 0.3.1 (#1036) |
| 1242f0f9 | 2026-11-16 |  | internal/version | no | update version # to 0.7.9-alpha.1 and also zip version (to 9.6) |
| 353b5a42 | 2026-11-16 | #1031 | internal/translation-status | no | ja: verify the U+23xx brackets in unicode-full.yaml; call the corners 隅 (#1031) |
| 16f07c06 | 2026-11-16 | #1030 | languages/ja | yes | ja: verify the U+21xx letterlike symbols and arrows in unicode-full.yaml; say 波形の and 一対の (#1030) |
| 9a01686f | 2026-11-16 | #1029 | languages/ja | yes | ja: speak leaf intents with the IntentMappings word (#1029) |
| 64004a58 | 2026-11-15 |  | speech | yes | added 'SpeakIntentName' to the new 'default-text' rule that deals with 'intent' |
| 90c6586e | 2026-11-14 |  | internal/docs | no | update the main documentation page, including links and languages |
| 51b3c7ae | 2026-11-15 | #1028 | internal/translation-status | no | ja: verify the U+27xx signs in unicode-full.yaml; call the angle brackets 山カッコ (#1028) |
| f85eec70 | 2026-11-15 | #1027 | languages/ja | yes | ja: verify the U+00xx, U+02xx and U+03xx signs in unicode-full.yaml; say ¥ as a currency (#1027) |
| 512c8d5a | 2026-11-14 | #1025 | languages/es | yes | es: spelling and wrong words in unicode-full.yaml (#1025) |
| 1647b1bd | 2026-11-14 | #1024 | languages/es | yes | Spanish: caso 1 in piecewise functions, and fin de la matriz with EndVector (#1024) |
| aaa0bf37 | 2026-11-14 | #1022 | languages/es | yes | es: ordinals need the period (1.º, not 1º) (#1022) |
| 9a9b1008 | 2026-11-14 | #1021 | languages/es | yes | Spanish: f compuesta con g, and the italic h is h (#1021) |
| e66aa97d | 2026-11-15 | #1018 | languages/ja | yes | ja: write 開 in open subset and open superset as かい (#1018) |
| 980fa075 | 2026-11-14 |  | speech | yes | Change ```     <mo intent='perpendicular-to'>⊥</mo> ``` 	to ```     <mo intent='perpendicular'>⊥</mo> ``` which is a defined MathML core con… |
| e69a27e9 | 2026-11-14 | #1020 | languages/ja | yes | ja: verify the U+25xx shapes in unicode-full.yaml and fix words Open JTalk misreads (#1020) |
| cf1b3d07 | 2026-11-14 | #1019 | languages/ja | yes | ja: verify the U+22xx operators in unicode-full.yaml; say 相似 for ∽ and ニアリーイコール for ≒ (#1019) |
| 7e7ef34d | 2026-11-14 | #1009 | languages/es | yes | es: more currencies (dram, baht, naira, peseta…) (#1009) |
| 99c73562 | 2026-11-14 |  | internal/code | no | fix clippy warning |
| 7b389a8b | 2026-11-14 | #1014 | languages/ja | yes | ja: write the kanji that Open JTalk misreads after a space so they read right (#1014) |
| 389e1a58 | 2026-11-13 | #1015 | internal/deps | no | build(deps): bump soupsieve from 2.9 to 4.0 in /PythonScripts (#1015) |
| c703ff7e | 2026-11-14 | #1017 | languages/ja | yes | ja: say nothing for a product of units and say 時 for the hour after a unit (#1017) |
| 3d4096ae | 2026-11-14 | #1013 | languages/ja | yes | ja: no pause between a subscripted base and the の of its power (#1013) |
| adac340b | 2026-11-13 |  | navigation | yes | Fix bug releated to #1008: add invisible chars so that MoveNext during navigation works (will find the appropriate node). |
| 61002072 | 2026-11-13 |  | speech | yes | Fix up currency rules for '1' in es/nb/pt |
| e4e87255 | 2026-11-13 |  | speech | yes | Get order and plural right for `$x` and other currencies |
| 746146c8 | 2026-11-13 |  | navigation | yes | Fix #1008: $3 failes when zooming |
| 2daf97fb | 2026-11-12 |  | internal/code | no | Cleanup of currency rule so that it only does one lookup `"DefinitionValue(*[1], 'Speech', 'CurrencySymbols')` |
| 89bbeb56 | 2026-11-12 |  | speech | yes | Fix second part of #985: ``` <math><mrow><mi>y</mi><mo>=</mo>   <mrow intent="$c($a)">     <mrow arg="c" intent="_composed-with:infix($f,$g)… |
| a745fe80 | 2026-11-12 |  | navigation | yes | Fix first example in #985: ``` <math><mi intent="greatest-common-divisor">gcd</mi></math> ``` The problem is that the `id` was changed for t… |
| 58aaae22 | 2026-11-12 |  | internal/tests | no | the test_up_to_date() randomly fails -- change the delay after a write from 5ms to 50ms. Hopefully this eliminates the problem. |
| 4efd6074 | 2026-11-12 |  | internal/code | no | remove DEBUG() calls -- no real changes |
| 9b2041fe | 2026-11-13 | #1006 | languages/es | yes | es: un grado, un grado Celsius, un minuto (#1006) |
| 418ff44a | 2026-11-13 | #1012 | languages/ja | yes | ja: write 大文字 as おおもじ so Open JTalk does not read it だいもんじ (#1012) |
| 76db7cdf | 2026-11-13 | #1011 | languages/ja | yes | ja: say 行列式 オブ and ノルム オブ instead of の (#1011) |
| 31ee181f | 2026-11-13 | #1010 | languages/ja | yes | ja: say 毎, 毎時 and 毎分 for a slash between units (#1010) |
| 97fbea1a | 2026-11-12 |  | input | yes | Fix #958 -- Greek Σ/Π -> ∑/∏ |
| 2fd34b49 | 2026-11-12 |  | input | yes | Fix #598 -- Greek Σ/Π -> ∑/∏ (same fix as 97fbea1a; #598 is a typo for #958) |
| 8d856a95 | 2026-11-12 | #999 | languages/es | yes | Spanish: speak ordinals written in math (1.º, 2.ª, 3.er) (#999) |
| 01e58ff7 | 2026-11-13 | #1002 | languages/ja | yes | ja: read prefixed units, 分, 日 and 年, and per hour correctly (#1002) |
| 40b4a1dc | 2026-11-13 | #1001 | languages/ja | yes | ja: say sum and product intents with their limits in Japanese order (#1001) |
| 09f2e893 | 2026-11-13 | #1000 | languages/ja | yes | ja: write 角かっこ, 太い白抜き and 右さがり so Open JTalk reads them correctly (#1000) |
| 74a40b5c | 2026-11-12 | #990 | languages/es | yes | Spanish: currency gender after the amount, ruble, hryvnia and "de" with millions (currency and units) (#990) |
| aa74ecb8 | 2026-11-11 |  | languages/hu | yes | Add VariableBeforeUnitPlural so identifier coefficients (x m) use their own plural policy instead of NumberlessUnitPlural; Hungarian keeps s… |
| e6517943 | 2026-11-11 |  | speech | yes | Made reading parens silent when they are around units and "/" is used. For example, 5 J/(kg·K). |
| 1b27bde0 | 2026-11-11 |  | speech | yes | added μ (U+03BC) to the SIPrefixes list |
| 3b591fec | 2026-11-11 |  | speech | yes | change currency lookup from builtin list to use the one from definitions.yaml |
| a4ae93ed | 2026-11-11 | #989 | languages/ja | yes | ja: end intents with 〇〇終了 or 閉じ; read indexed-by as 下付き (#989) |
| b1cfe4eb | 2026-11-11 | #988 | languages/ja | yes | ja: say the relation symbols and intents in an order Japanese can follow (#988) |
| dab50ce9 | 2026-11-11 | #987 | languages/ja | yes | ja: reword the 上 and 下 that Open JTalk misreads; write the harpoon barbs as したかえし and うえかえし (#987) |
| 62b7bd55 | 2026-11-10 |  | internal/code | no | fix str issue for no-unsafe build |
| 33c3ed4f | 2026-11-10 |  | speech | yes | Fix up compound units by adding in two new defs to definitions.yaml to control where the plural goes (if anywhere) -- first, last, none, all. |
| 698bf3f1 | 2026-11-10 | #984 | languages/es | yes | Spanish: unit gender exceptions and 'por' between units (#984) |
| d41a0002 | 2026-11-11 | #982 | languages/ja | yes | ja: read ⅆⅇⅈⅉ as the letter, a mixed number with と, ℃ as 摂氏度 and ± as プラスマイナス (#982) |
| 95a35392 | 2026-11-11 | #981 | languages/ja | yes | ja: drop the は said before relation symbols; read … as テンテンテン and the ratio ∶ as 対 (#981) |
| 4df09950 | 2026-11-11 | #980 | languages/ja | yes | ja: verify the Greek letters and combining marks; say イプシロン, イータ, グザイ and 語末シグマ; say 上の/下の for marks above/below (#980) |
| 082aacb2 | 2026-11-09 |  | speech | yes | Add data-driven unit gender and plural spelling for speech. |
| ed392896 | 2026-11-09 |  | internal/code | no | fix clippy warnings |
| e4094e05 | 2026-11-09 |  | internal/deps | no | bump some dependicies |
| 19e5d037 | 2026-11-09 |  | internal/deps | no | bump some dependicies |
| e0efe51a | 2026-11-09 | #979 | internal/deps | no | Bump zip from 9.1.3 to 9.4.1 (#979) |
| 07b8a966 | 2026-11-09 | #978 | internal/deps | no | Bump unicode-script from 0.5.8 to 0.5.9 (#978) |
| f344ccc6 | 2026-11-09 | #977 | internal/deps | no | Bump log from 0.4.34 to 0.4.35 (#977) |
| 3cea022a | 2026-11-09 | #974 | languages/es | yes | Spanish: read signed numbers in parentheses as "negativo"/"positivo" (Verbose) (#974) |
| f2f67813 | 2026-11-09 | #972 | languages/es | yes | es: read chemistry arrows, bonds and hydrates as in school and ONCE (#972) |
| 97272167 | 2026-11-10 | #970 | languages/ja | yes | ja: verify the ASCII and Latin-1 strings in unicode.yaml; say シャープ, スター and 空欄 (#970) |
| 55481b5d | 2026-11-10 | #969 | languages/ja | yes | ja: verify geometry, overview and calculus strings; say the angle name before 大きさ; read Log as 対数のしゅち (#969) |
| 28b73572 | 2026-11-09 | #976 | internal/docs | no | Added Spanish translator (#976) |
| 21e3bb7d | 2026-11-09 |  | speech | yes | Improve unit and currency inference and speech across canonicalize, intent, and rules. |
| f3d6733b | 2026-11-09 |  | speech | yes | Two changes: |
| dda76dfe | 2026-11-09 |  | internal/docs | no | add some more commands to the existing list |
| 598020b8 | 2026-11-08 | #968 | languages/ja | yes | ja: read the array intent as a table (#968) |
| 40169f0e | 2026-11-08 | #967 | languages/ja | yes | ja: write 乗根 in kana so it is read ジョウコン (#967) |
| c0790023 | 2026-11-08 | #966 | languages/ja | yes | ja: say the chemical arrow words in an order Japanese can use (#966) |
| 8605f2a0 | 2026-11-08 | #965 | languages/ja | yes | ja: write the row and line word in kana so it is read ギョウ (#965) |
| 3c53753e | 2026-11-07 | #963 | languages/es | yes | Spanish additions from the Iberoamerican unified math code (CMU 2024) (#963) |
| e0b7ff95 | 2026-11-07 | #964 | internal/translation-status | no | ja: drop the stray row/column word from matrix sizes and verify matrix strings (#964) |
| 21f6abc3 | 2026-11-07 | #962 | internal/translation-status | no | ja: mark the checked general.yaml strings as verified (#962) |
| 5f77707f | 2026-11-06 |  | internal/ci | no | trigger rebuilds in other MathCAT repos |
| e8301dc2 | 2026-11-06 |  | internal/ci | no | don't rebuild rust code if pushing to PythonScripts |
| 3cfcbb15 | 2026-11-06 | #955 | languages/es | yes | Update Spanish navigation rules to match English (#955) |
| 88aef458 | 2026-11-07 | #954 | internal/translation-status | no | ja: mark the checked default.yaml strings as verified (#954) |
| 520e55d9 | 2026-11-07 | #953 | internal/translation-status | no | ja: fix and verify the last ClearSpeak and SimpleSpeak strings (#953) |
| ec903753 | 2026-11-06 | #945 | languages/es | yes | Update Spanish speech rules to match English (#945) |
| 1bb5654d | 2026-11-06 | #951 | languages/fr | yes | FR: review navigation rules (#951) |
| 1348ca76 | 2026-11-06 | #950 | internal/translation-status | no | ja: mark the checked SimpleSpeak strings as verified (#950) |
| 0de0e9ed | 2026-11-06 | #949 | internal/translation-status | no | ja: mark the checked ClearSpeak strings as verified (#949) |
| 02fd8df7 | 2026-11-06 | #948 | internal/docs | no | Cred to Portuguese and Japanese translators (#948) |
| c6bba2f3 | 2026-11-02 |  | speech | yes | Fix #940.  Actually more general that prevents infering intents when they interfere with explicit intents. Some tests were added including o… |
| 1848a624 | 2026-11-02 |  | speech | yes | Fix #941 -- don't merge sequences of `mi` that have have `arg` or `intent` attrs. |
| f581bc05 | 2026-11-02 |  | internal/code | no | improve a comment |
| 2cf53ad2 | 2026-11-02 |  | navigation | yes | Fix #943 - not saying intent name zooming in/out. It was missing a default case that should have defaulted to 'function' |
| 3198ffa7 | 2026-11-01 |  | input | yes | Fix #769. There were many mismapped Greek chars in the Unicode Math Alphanumerics. |
| 62a1e49f | 2026-11-01 | #906 | internal/code | no | Remove unused XPath functions min, max, ReplaceAll, FontSizeGuess (#906) |
| 7b18d0e9 | 2026-10-31 | #937 | internal/code | no | create helper with_mathml that applies closure given mathml instance (#937) |
| 7a4a3c6f | 2026-10-30 |  | speech | yes | have 'array' intents (implict or explicit) read as 'array with...' instead of 'table with...' |
| 39829a35 | 2026-10-30 |  | internal/code | no | remove init_logger() |
| 9175f812 | 2026-10-31 | #915 | speech | yes | Speak unfenced tables without "comma" between rows (#890) (#915) |
| afa81448 | 2026-10-29 | #934 | internal/tooling | no | add progress bar when running rule-coverage (#934) |
| b4954db3 | 2026-10-29 |  | internal/tests | no | added blank at the end of multiple_lines because of change to how mtables are handled. I'm not sure that the mtable change is correct. Await… |
| bb5e68ef | 2026-10-29 |  | braille/ueb | yes | after fixing rule, MathCAT produces the same output as in the GTM example and is not affected by the 2025 update regarding G1. |
| 72cb4456 | 2026-10-29 |  | braille/ueb | yes | Two fixes: 1. For #849, fixed G1 indicator 2. For #891, fixed up way tables that don't have delimiters on both sides are handled. One change… |
| fcc88ff4 | 2026-10-27 |  | internal/version | no | change alpha to have a number so it can be bumped occassionally and still be an alpha |
| 482126bf | 2026-10-27 |  | internal/deps | no | regenerated |
| 60787932 | 2026-10-27 | #936 | languages/ja | yes | Merge Japanese branch into main (#936) |
| 1cf5571a | 2026-10-27 | #935 | internal/code | no | remove tts feature and speech option frmo mathml2text (#935) |
| 927bccbc | 2026-10-27 |  | braille/ueb | yes | The 2025 UEB update says "Mathematical function abbreviations such as sin, arctan andmin are not considered words." |
| a752502b | 2026-10-27 |  | internal/tests | no | Testing has been flakey at times due to user prefs overriding the some test prefs. Tests now skip the per-user prefs file. Set `MATHCAT_IGNO… |
| 915eb187 | 2026-10-27 | #931 | internal/tooling | no | language/braille filtering for rule-coverage tool (#931) |
| fdd9d8c1 | 2026-10-27 | #930 | internal/docs | no | Moved explainer video higher up after some feedback (#930) |
| d1deb55b | 2026-10-27 | #928 | internal/deps | no | Chore/bump phf in fuzz (#928) |
| c38e5f8f | 2026-10-27 | #927 | internal/tooling | no | "Enhance rule coverage UI with hover effects, focus styling, and zebra-stripe row alternation" (#927) |
| 28cc717c | 2026-10-26 | #922 | input | yes | fix: resolve named HTML entities longer than 10 letters (#922) |
| a9d481aa | 2026-10-25 | #920 | internal/deps | no | Bump libfuzzer-sys from 0.4.12 to 0.4.13 in /fuzz (#920) |
| 8aae65f3 | 2026-10-26 | #909 | internal/code | no | Inline needs_xml_text_escape into escape_string_for_safety (#909) |
| 1d149940 | 2026-10-25 | #921 | internal/deps | no | Bump phf from 0.13.1 to 0.14.0 (#921) |
| f769db60 | 2026-10-25 | #919 | internal/deps | no | Bump html-escape from 0.2.15 to 0.3.0 (#919) |
| 6bf30560 | 2026-10-26 | #917 | internal/deps | no | Update dependencies in `Cargo.lock` to latest verified versions (#917) |
| 98c7ba68 | 2026-10-25 |  | internal/ci | no | ci: refresh Cargo.lock when a pull request edits a manifest |
| a94bd16f | 2026-10-25 |  | internal/deps | no | ci: add dependabot configuration for cargo and fuzz dependencies |
| 17f34fb8 | 2026-10-26 | #911 | internal/code | no | Use lazy-regex for static regexes (#911) |
| bca65401 | 2026-10-25 | #916 | internal/tooling | no | deactivate `deepl` and `googletrans` dependencies (#916) |
| 1309ab4c | 2026-10-25 | #902 | internal/code | no | Merge `choose_command()` and `choose_param()` into generic `choose()` (#902) |
| 5ad977b8 | 2026-10-25 | #908 | internal/code | no | Add TTS::get_string helper to dedupe engine dispatch (#908) |
| 23aaec7b | 2026-10-25 | #912 | internal/code | no | Remove unused EmitError from YAML pretty printer (#912) |
| 88f9cba4 | 2026-10-24 | #914 | languages/ru | yes | Ru -- mainly add comments to rules (#914) |
| 1f622778 | 2026-10-24 | #913 | internal/tests | no | remove broken tests for German (#913) |
| af0386f4 | 2026-10-24 | #903 | internal/code | no | Use `?` instead of a match in `do_navigate_command_string()` (#903) |
| 220eb784 | 2026-10-24 | #910 | internal/code | no | function `is_generalized_salt` only returns false every time (#910) |
| 5966a075 | 2026-10-24 | #907 | internal/code | no | Simplify BaseNode::base_node (#907) |
| deb959ad | 2026-10-24 | #904 | internal/code | no | Simplify the pop loop in `pop_stack()` (#904) |
| 3aee7a48 | 2026-10-24 | #900 | internal/code | no | simplify conditions for  escape_string_for_safety (#900) |
| daed81ee | 2026-10-24 | #901 | internal/code | no | dont check`is_empty` (already done in `is_file_up_to_date`) (#901) |
| 6fb16fdc | 2026-10-24 | #898 | internal/code | no | Remove unused `is_match` function and update pattern matching logic for speech rules (#898) |
| 31fa5c67 | 2026-10-24 | #897 | internal/ci | no | also check python tests on Windows (#897) |
| f122be54 | 2026-10-24 | #893 | internal/tooling | no | Make audit_translations tests pass on Windows (#893) |
| 93fe64fe | 2026-10-24 | #895 | input | yes | Fix mfenced separators in canonicalization (#895) |
| f150745e | 2026-10-23 | #894 | languages/hu | yes | Rules/Languages/hu/unicode-full.yaml: removed unwanted duplicates with a previous other branch to main branch merge restored (#894) |
| b3050fb7 | 2026-10-23 | #873 | reliability | yes | Return an error instead of panicking on a prefix \| before a close fence (#873) |
| 32d8a507 | 2026-10-23 |  | internal/code | no | Minor efficiency improvement to `attrs_are_same()`. |
| c11046cc | 2026-10-23 | #875 | reliability | yes | Fix digit ranges that translate from the wrong digits (#875) |
| bccc5eb8 | 2026-10-23 | #881 | internal/deps | no | Bump urllib3 from 2.6.3 to 2.8.0 in /PythonScripts (#881) |
| 087cc33c | 2026-10-23 | #854 | languages/es | yes | unicode.yaml: add "punto" for `\dot` (#854) |
| 54ecf211 | 2026-10-22 | #798 | languages/ru | yes | Merge in 'ru' branch after several updates (#798) |
| 4428d67b | 2026-10-23 | #867 | internal/code | no | refactor some more iterators in speech.rs (#867) |
| 93317cbd | 2026-10-23 | #835 | internal/code | no | Refactor YAML parsing functions (#835) |
| 0b522449 | 2026-10-23 | #825 | internal/code | no | refactor: simplify `is_simple` and `is_trivially_simple` logic (#825) |
| 417ed0e3 | 2026-10-23 | #826 | internal/code | no | simplify definitions.rs (#826) |
| 4ea9d73b | 2026-10-23 | #837 | speech | yes | canonicalize double exclamation !! to speak as double factorial (#837) |
| 37003149 | 2026-10-22 |  | internal/code | no | This fixes a bug that is very unlikely for someone reading math, but sometimes showed up in running the tests in github. The failures were a… |
| 1692bee4 | 2026-10-22 |  | internal/code | no | fix wrong check for CheckRuleFiles which was backwards. Should help with speed a little when dealing with unicode-full.yaml |
| d5769d6a | 2026-10-22 | #874 | braille/latex-asciimath | yes | Fix ASCIIMath bold digits translating from sans-serif digits (#874) |
| 88f77f74 | 2026-10-23 | #869 | internal/deps | no | **bump crate "dirs" to 7.0.0** (#869) |
| 3780626b | 2026-10-23 | #868 | internal/deps | no | bump crate "anyhow" to 1.0.103 (#868) |
| b156b584 | 2026-10-22 |  | internal/ci | no | Refine when and how much fuzzing happens on pushes. This should greatly shorten the runs when doing a push. The weekly long fuzzes should co… |
| 383660fb | 2026-10-22 | #888 | internal/docs | no | Added explainer video (#888) |
| 2a21eda0 | 2026-10-22 | #887 | internal/deps | no | Bump pytest from 9.0.2 to 9.0.3 in /PythonScripts (#887) |
| 7d56fe63 | 2026-10-22 | #886 | internal/deps | no | Bump pygments from 2.19.2 to 2.20.0 in /PythonScripts (#886) |
| 4d7de928 | 2026-10-22 | #885 | internal/deps | no | Bump requests from 2.32.5 to 2.33.0 in /PythonScripts (#885) |
| f205c74a | 2026-10-22 | #884 | internal/deps | no | Bump idna from 3.11 to 3.15 in /PythonScripts (#884) |
| f3b924c7 | 2026-10-22 | #883 | internal/deps | no | Bump soupsieve from 2.8.3 to 2.9 in /PythonScripts (#883) |
| 391b5588 | 2026-10-22 | #882 | internal/deps | no | Bump hpack from 4.1.0 to 4.2.0 in /PythonScripts (#882) |
| 5dae6e46 | 2026-10-22 | #880 | internal/deps | no | Bump h2 from 4.3.0 to 4.4.1 in /PythonScripts (#880) |
| b053197f | 2026-10-22 | #879 | internal/deps | no | Bump anyio from 4.12.1 to 4.14.2 in /PythonScripts (#879) |
| 764d24d1 | 2026-10-20 |  | internal/already-released | no | The rule for ``` "𝟎-𝟗":    # 0x1d7ce - 0x1d7d7 ``` was wrong, resulting in a infinite loop (that gets caught). |
| a03a171a | 2026-10-20 | #878 | internal/ci | no | Add Windows testing matrix to CI workflow for broader platform coverage (#878) |
| d83dae06 | 2026-10-20 | #876 | braille/latex-asciimath | yes | Remove the tc: marker from LaTeX output (#876) |
| cb2c9472 | 2026-10-20 | #877 | internal/code | no | Store in-memory file keys the same way they are looked up (#877) |
| 95892aba | 2026-10-19 | #830 | internal/code | no | Refactor comma-check logic in `is_leaf_any_name` (#830) |
| 7e2df541 | 2026-10-19 | #828 | internal/code | no | simplify some Vector handling (#828) |
| a0c9761c | 2026-10-19 | #829 | internal/code | no | Simplify `is_leaf_any_name` (#829) |
| 793fcb77 | 2026-10-18 | #816 | internal/code | no | Add lang-* and braille-* features to choose which rules include-zip embeds (#816) |
| 4ad434d9 | 2026-10-18 | #861 | internal/deps | no | deps: upgrade zip to 9.x (#861) |
| 72e41baf | 2026-10-16 | #860 | internal/docs | no | docs: create the CONTRIBUTING.md file for newcomers (#860) |
| 85c89a37 | 2026-10-07 | #852 | internal/ci | no | Improve translator alert workflow by including file links in notifications (#852) |
| 9b176b97 | 2026-10-07 | #840 | speech | yes | Fix intent detection for limits and norms (#840) |
| afe0f254 | 2026-10-07 | #850 | internal/code | no | src/canonicalize.rs: apply clippy fixes with two places (#850) |
| 7aa6b6fb | 2026-10-06 | #842 | languages/hu | yes | Rules/Languages/hu/definitions.yaml: add a new rule, based the english new definitions.yaml rule (the of word related)… (#842) |
| 18f1cf96 | 2026-10-01 | #845 | internal/tooling | no | Create rule coverage functionality (#834) (#845) |
| e1692f01 | 2026-10-01 | #843 | internal/ci | no | Normalize tracked files to match .gitattributes (#843) |
| a3de8679 | 2026-09-30 |  | internal/code | no | fix clippy warnings (about comments) |
| 762d4929 | 2026-09-30 |  | speech | yes | shorten 'ratio' def after debugging |
| 5ad39873 | 2026-09-30 |  | internal/already-released | no | Swap IntentMappings so ":" is argument glue and "\|" is verbosity -- this looks much better. All language `definitions.yaml` are updated. |
| 71f208c6 | 2026-09-29 |  | internal/code | no | added/modified comments for functions that deal with function names and parts |
| 429cf074 | 2026-09-28 |  | speech | yes | define ratio (U+2236) |
| 3bbbd442 | 2026-09-27 | #820 | internal/code | no | replace buggy Display implementation for Pronounce with Debug trait (#820) |
| aab967cf | 2026-09-23 |  | internal/docs | no | Update README with supported and in-progress speech languages list |
| 89d018b0 | 2026-09-26 |  | internal/code | no | Refactor library size comment script to improve readability and error handling |
| 61466456 | 2026-09-26 |  | internal/ci | no | Add GitHub Actions workflows to measure and report library size changes |
| 307109fa | 2026-09-25 | #821 | internal/code | no | replace custom constructor with struct literals for TTSCommandRule (#821) |
| 414a7dfa | 2026-09-25 | #819 | internal/code | no | remove dead functions set_string_value and set_bool_value (#819) |
| ad0e716e | 2026-09-25 | #818 | internal/code | no | clean up unused types in definitions and remove outdated docstring (#818) |
| d22ed4d7 | 2026-09-25 | #815 | internal/code | no | fix redundant call of pref_to_string (#815) |
| 824cdda5 | 2026-09-20 |  | internal/code | no | use elements.rs as chemistry database |
| 2b801136 | 2026-09-24 |  | internal/code | no | simplify destructuring syntax using tuples |
| 7764ea64 | 2026-09-23 |  | internal/code | no | Replace `unwrap()` with `let Some(...) else` constructs for safer option handling |
| c1130286 | 2026-09-24 | #808 | internal/code | no | simplify `read_prefs_file` (#808) |
| e79dda76 | 2026-09-24 | #776 | internal/code | no | Refactor navigation state management: unify position and command stacks into a single history vector (#776) |
| fc7d9397 | 2026-09-24 | #775 | internal/code | no | Refactor: Replace custom path utilities with `Path` API and update zip methods accordingly (#775) |
| 16a830d5 | 2026-09-24 |  | internal/code | no |  uv run ruff format  audit_translations/ |
| e42aec2f | 2026-09-24 |  | internal/code | no | fix ruff |
| 709b7164 | 2026-09-24 |  | internal/tooling | no | Add rule order checks and reporting for shared rule mismatches |
| a8f2e3c1 | 2026-09-23 |  | internal/docs | no | Re-add addon info to user guide |
| 7c7f9b57 | 2026-09-23 |  | internal/tooling | no | Add support for stdin, inline MathML, and default fallback |
| 32d7a9c6 | 2026-09-23 |  | internal/ci | no | Set CRLF line endings for .rs and .yaml files |
| 8ebda89c | 2026-09-22 |  | languages/de | yes | de: fix RPM singular/plural |
| 71f2f8ac | 2026-09-22 |  | languages/de | yes | de: fix "negativ positiv" |
| 6172909b | 2026-09-22 |  | languages/de | yes | de: fix "k-th root" |
| 1af0b432 | 2026-09-09 |  | internal/code | no | Add comment to cron schedule in translator-alert.yml |
| 8ef55c41 | 2026-09-08 |  | internal/ci | no | ci: add scheduled workflow to alert translators of English rule changes |
| e46e7dbc | 2026-09-22 | #780 | internal/code | no | Refactor/simplify prefs rs (#780) |
| 24eaee39 | 2026-09-22 | #783 | languages/pl | yes | fix(pl): przywróć szablony sum i iloczynów po naprawie słowa łączącego (#783) |
| bb775c5a | 2026-09-22 | #789 | internal/code | no | replace lamda with lambda (#789) |
| 11736b5b | 2026-09-22 |  | languages/de | yes | de: fix "transpose" |
| 6f24b27a | 2026-09-22 |  | languages/de | yes | de: add vector norm |
| c6a33fad | 2026-09-22 |  | languages/de | yes | de: fix exponentiation by arbitrary exponents |
| 771dc68e | 2026-09-22 |  | languages/de | yes | de: fix integer exponentiation |
| c17671cb | 2026-09-22 |  | languages/de | yes | de: fix chemical reaction arrow |
| 88404bfa | 2026-09-22 |  | languages/de | yes | de: fix chemical state names |
| 5df8e812 | 2026-09-22 |  | languages/de | yes | German ClearSpeak: subset & superset |
| 25059ddc | 2026-09-22 |  | languages/de | yes | Refine German ClearSpeak fraction translations and update ordinal fraction definitions |
| 692343a4 | 2026-09-22 |  | languages/de | yes | Update German ClearSpeak rules: Add support for principal logarithm (Log) and corresponding tests |
| a4083cef | 2026-09-22 |  | internal/tests | no | add another test for pound/pfund |
| 327d988b | 2026-09-22 |  | internal/tests | no | add another test for euro |
| 21fd1ebf | 2026-09-22 |  | languages/de | yes | Add German localization for currency symbol placement and corresponding tests |
| ee539f28 | 2026-09-22 |  | languages/de | yes | Add German ClearSpeak rule and tests for pause intent |
| f1895d96 | 2026-09-22 |  | languages/de | yes | Refine German interval descriptions and update translation rules |
| 7f3e79dc | 2026-09-22 |  | internal/tests | no | add tests for intervals in German |
| 600180b4 | 2026-09-20 |  | internal/code | no | Fix audit-ignore parsing around comments |
| 5c8117e9 | 2026-09-20 | #766 | languages/de | yes | de, el: use $CommandOffset instead of string-length($Prefix) in navigate.yaml (#766) |
| 49de6d67 | 2026-09-19 | #774 | internal/code | no | Refactor: Simplify match return logic and improve string interpolation readability (#774) |
| a6e65c80 | 2026-09-19 | #760 | internal/code | no | Add in-memory virtual filesystem support to shim_filesystem (#760) |
| 2622ee5b | 2026-09-19 |  | internal/tooling | no | Fix audit-ignore rule scoping |
| a74a6e2d | 2026-09-15 |  | internal/code | no | remove value used in debugging |
| 87f4c590 | 2026-09-15 |  | internal/already-released | no | The word "of" was hard-coded into intents. This moves its value to definitions.yaml. |
| 8ef6ee1b | 2026-09-15 |  | internal/code | no | Fix typo in fallback |
| d5d1933c | 2026-09-13 | #763 | speech | yes | Fix "TEMP NAME of" when a parenthesized matrix is raised to a power (#762) (#763) |
| 07149291 | 2026-09-08 |  | internal/tests | no | Update chemistry.rs |
| d3b7970e | 2026-09-08 | #755 | input | yes | Fix pica unit parsing in spacing width conversion (#755) |
| e1990813 | 2026-09-08 |  | internal/tests | no | add PauseFactor to test initialization so that local changes don't affect the outcome. Also consolodate nav preference testing. |
| bd03fcd0 | 2026-09-08 | #741 | languages/pl | yes | pl: mark the unicode translations as verified (t -> T) (#741) |
| a6b6af15 | 2026-09-07 |  | languages/sv | yes | Minor chemistry fix in Swedish |
| 6a5170a5 | 2026-09-04 |  | internal/deps | no | Update: Add `Cargo.lock` file to track dependencies |
| 9f4721a5 | 2026-09-03 | #745 | languages/pl | yes | pl: speak the unit after "na" in the accusative, not the nominative (#745) |
| df565e27 | 2026-09-03 | #744 | languages/pl | yes | pl: inflect unit names according to the numeral, not with an English "s" (#744) |
| 9ea98c23 | 2026-09-02 | #738 | languages/pl | yes | pl: fix five speech/navigation defects and catch up with recent en changes (#738) |
| aaad7468 | 2026-09-02 | #743 | internal/version | no | Release candidate (#743) |
| 27b12f6e | 2026-08-23 |  | internal/code | no | fix clippy warning |
| 8d6f22e4 | 2024-04-22 |  | languages/zh | yes | Missed a change in definitions.yaml |
| 2bb2a225 | 2024-04-22 |  | languages/zh | yes | Initial seeding for zh-cn (Simplified Chinese) |
| d0f8d7a9 | 2024-04-22 |  | languages/zh | yes | zh-cn changes |
| da5c17c6 | 2024-04-22 |  | languages/zh | yes | Changes for Chinese translation |
| b9f2e900 | 2024-04-22 |  | languages/zh | yes | Initial seeding of zh-cn (Simplified Chinese) |
| c460ed1a | 2024-04-22 |  | languages/zh | yes | Should have been part of main before I created the branch... |
| efae29c8 | 2024-04-22 |  | languages/zh | yes | Initial seeding for zh-cn |
| e39d5cff | 2024-04-22 |  | languages/zh | yes | Tweeks for zh-cn |
| 1ea31dbc | 2023-10-20 |  | languages/zh | yes | Renamed rule files to differnt dir |
| 913b9059 | 2023-10-20 |  | languages/zh | yes | added missing quote |
| 1e135176 | 2023-10-20 |  | internal/code | no | Added warning when MathCAT can't find a rule file in the current dir. |
| e8e2090e | 2023-10-20 |  | languages/zh | yes | Initial seeding for zh-cn (simplified Chinese) |
| f9968cd2 | 2023-10-20 |  | languages/zh | yes | initial seeding of Chinese, untested |
| c1ff6077 | 2023-10-20 |  | languages/zh | yes | Fixes for translations. Especially for Chinese |
| 844d58d6 | 2023-10-20 |  | languages/zh | yes | Some Chinese translation chars |

## NVDA add-on commits

Only the user-facing changes are listed; the rest are translations of the add-on's interface (in the notes as one line), dependency updates and build changes.

| Commit | Date | PR | Category | In notes | Title |
|---|---|---|---|---|---|
| 9a5abeb | 2026-12-18 | #146 | addon | yes | Update the math braille region in place instead of adding a copy (#136) |
| 05d73c5 | 2026-12-18 | #145 | addon | yes | With Language: Auto, find the language afresh for each expression (#142) |
| b669a93 | 2026-11-15 | #116 | addon | yes | Update Russian docs and locale |
| ac8356e and others | 2026-10/11 | | addon | yes | Update translations (many commits) |
| 4a0f50a | 2026-11-04 | | internal/build | no | Include the date and time of the MathCAT version in the release title |
| eef6e94 | 2026-08-31 | #113 | addon | yes | Centre the MathCAT Preferences dialog on screen |
| 7268e5a | 2026-08-27 | #109 | addon | yes | New MathCAT logo with hi-DPI and dark mode support, plus a version label |
