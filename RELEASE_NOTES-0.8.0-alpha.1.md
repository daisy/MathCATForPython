# MathCAT 0.8.0-alpha.1 -- development build of `main`

> **These notes were written with AI help from the MathCAT pull requests**, and are updated automatically after each one.
> They can have mistakes. The [commits in daisy/MathCAT](https://github.com/daisy/MathCAT/commits/main) are the source of truth.

This development build uses MathCAT's `main` branch (MathCAT version `0.8.0-alpha.1`).

<!-- MATHCAT-NOTES: automaticRelease.yaml replaces this line with https://github.com/daisy/MathCAT/blob/release-notes/main.md -->

## NVDA addon (MathCATForPython)

* No changes to the add-on's own features since 0.7.9. The changes above come from MathCAT.
* The machine translations of the add-on's settings and help that were added to 0.7.9 are not in this build yet.

## Internals

* More than 1,000 examples from the 2022 Nemeth code book were added as tests for each of Temml, MathJax and KaTeX.
* The rule coverage report suggests English tests for translated rules that have no test.
* A guide for starting a new language with AI help.
* Many internal clean-ups, dependency updates and CI improvements.

## Docs

* The README was rewritten, and a security policy (`SECURITY.md`) was added.
* The guide for callers describes how to highlight the navigation node.
* A list of the braille codes and guides used to check MathCAT's braille.
