"""Fill untranslated add-on strings with NVDA's own translations.

NVDA (2026.1 and later) has MathCAT built in, and many of the add-on's
interface strings are word-for-word the same as NVDA's. NVDA's translations
are made by its translators and kept in nvaccess/nvda under
source/locale/<lang>/LC_MESSAGES/nvda.po. This script copies a translation
from there into the add-on's addon/locale/<lang>/LC_MESSAGES/nvda.po when:

* the add-on has no translation for the string yet (existing translations are
  never changed; a fuzzy one, which NVDA doesn't use, counts as none),
* NVDA has the same msgid, translated and not fuzzy. NVDA marks its MathCAT
  strings with the context "math" (pgettext), so that translation is used
  first; otherwise NVDA's translation without a context. Strings NVDA has
  only under some other context (e.g. "addonStore") are not used, and
* the translation uses the same {placeholders} / %-formats as the English.

Each copied entry gets a translator comment saying where it came from, so
reviewers can find them. Languages that have no add-on .po file yet get a new
one with every string from the .pot (untranslated ones left empty).

Usage (from the repository root; needs polib and gettext's msgcat on PATH):

    pip install polib scons markdown
    scons pot
    python scripts/fill_translations_from_nvda.py [--ref master] [--langs de fr ...]
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request

import polib

# NVDA locale names for MathCAT's speech languages; existing add-on locales are added at run time.
MATHCAT_LANGS = [
	"de",
	"el",
	"es",
	"fa",
	"fi",
	"fr",
	"hu",
	"id",
	"ja",
	"nb_NO",
	"pl",
	"pt_BR",
	"pt_PT",
	"ru",
	"sv",
	"vi",
	"zh_CN",
	"zh_TW",
]
NVDA_PO_URL = "https://raw.githubusercontent.com/nvaccess/nvda/{ref}/source/locale/{lang}/LC_MESSAGES/nvda.po"
SOURCE_COMMENT = "Translation copied from NVDA's own translations (nvaccess/nvda, source/locale/{lang})."
FORMAT_RE = re.compile(r"\{[^{}]*\}|%(?:\([^)]*\))?[-#0 +]*\d*(?:\.\d+)?[sdifr%]")


def formats(text: str) -> list[str]:
	return sorted(FORMAT_RE.findall(text))


def nvda_catalog(ref: str, lang: str) -> polib.POFile | None:
	url = NVDA_PO_URL.format(ref=ref, lang=lang)
	try:
		with urllib.request.urlopen(url, timeout=60) as response:
			text = response.read().decode("utf-8")
	except urllib.error.HTTPError as e:
		if e.code == 404:
			return None
		raise
	return polib.pofile(text)


NVDA_MATH_CONTEXT = "math"


def nvda_lookup(catalog: polib.POFile) -> dict:
	table = {}
	for entry in catalog:
		if entry.obsolete or entry.fuzzy or not entry.translated():
			continue
		table[(entry.msgctxt, entry.msgid, entry.msgid_plural or None)] = entry
	return table


def find_source(lookup: dict, entry: polib.POEntry) -> polib.POEntry | None:
	"""NVDA's translation for an add-on entry: same context if it has one, else NVDA's 'math' one, else none."""
	plural = entry.msgid_plural or None
	if entry.msgctxt:
		return lookup.get((entry.msgctxt, entry.msgid, plural))
	return lookup.get((NVDA_MATH_CONTEXT, entry.msgid, plural)) or lookup.get((None, entry.msgid, plural))


def copy_translation(target: polib.POEntry, source: polib.POEntry, lang: str) -> bool:
	"""Copy source's translation into target if the formats match. Returns True if copied."""
	if target.msgid_plural:
		plurals = {int(k): v for k, v in source.msgstr_plural.items()}
		if not plurals or any(formats(v) != formats(target.msgid_plural) for v in plurals.values()):
			return False
		target.msgstr_plural = plurals
	else:
		if formats(source.msgstr) != formats(target.msgid):
			return False
		target.msgstr = source.msgstr
	note = SOURCE_COMMENT.format(lang=lang)
	target.tcomment = f"{target.tcomment}\n{note}" if target.tcomment else note
	if "fuzzy" in target.flags:
		target.flags.remove("fuzzy")
	return True


def new_po(pot: polib.POFile, nvda: polib.POFile, lang: str) -> polib.POFile:
	po = polib.POFile()
	po.metadata = dict(pot.metadata)
	po.metadata["Language"] = lang
	po.metadata["Content-Type"] = "text/plain; charset=UTF-8"
	if "Plural-Forms" in nvda.metadata:
		po.metadata["Plural-Forms"] = nvda.metadata["Plural-Forms"]
	po.header = (
		f"MathCAT NVDA add-on: {lang} translation.\n"
		"Strings marked as copied were taken from NVDA's own translations by scripts/fill_translations_from_nvda.py."
	)
	po.metadata["PO-Revision-Date"] = pot.metadata.get("POT-Creation-Date", "")
	po.metadata["Last-Translator"] = "NVDA translators (via scripts/fill_translations_from_nvda.py)"
	po.metadata["Language-Team"] = f"{lang} <nvda-translations@groups.io>"
	for entry in pot:
		po.append(
			polib.POEntry(
				msgid=entry.msgid,
				msgid_plural=entry.msgid_plural,
				msgctxt=entry.msgctxt,
				msgstr="",
				msgstr_plural={0: ""} if entry.msgid_plural else {},
				comment=entry.comment,
				flags=[f for f in entry.flags if f != "fuzzy"],
			)
		)
	return po


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
	parser.add_argument(
		"--ref", default="master", help="nvaccess/nvda branch, tag or commit (default: master)"
	)
	parser.add_argument("--pot", default="MathCAT.pot", help="the add-on's .pot (run 'scons pot' first)")
	parser.add_argument(
		"--langs",
		nargs="*",
		help="NVDA locale names (default: MathCAT's languages plus existing add-on locales)",
	)
	args = parser.parse_args()

	if not os.path.exists(args.pot):
		print(f"{args.pot} not found: run 'scons pot' first", file=sys.stderr)
		return 1
	pot = polib.pofile(args.pot)
	langs = args.langs or sorted(set(MATHCAT_LANGS) | set(os.listdir("addon/locale")))
	msgcat = shutil.which("msgcat")

	for lang in langs:
		nvda = nvda_catalog(args.ref, lang)
		if nvda is None:
			print(f"{lang}: NVDA has no translation; skipped")
			continue
		lookup = nvda_lookup(nvda)
		path = os.path.join("addon", "locale", lang, "LC_MESSAGES", "nvda.po")
		exists = os.path.exists(path)
		po = polib.pofile(path) if exists else new_po(pot, nvda, lang)
		po_index = {(e.msgctxt, e.msgid): e for e in po if not e.obsolete}

		copied = 0
		for pot_entry in pot:
			source = find_source(lookup, pot_entry)
			if source is None:
				continue
			target = po_index.get((pot_entry.msgctxt, pot_entry.msgid))
			if target is None:
				target = polib.POEntry(
					msgid=pot_entry.msgid,
					msgid_plural=pot_entry.msgid_plural,
					msgctxt=pot_entry.msgctxt,
					comment=pot_entry.comment,
				)
				if copy_translation(target, source, lang):
					po.append(target)
					copied += 1
			elif not target.translated() and copy_translation(target, source, lang):
				copied += 1

		if copied == 0:
			print(f"{lang}: nothing to copy")
			continue
		os.makedirs(os.path.dirname(path), exist_ok=True)
		po.wrapwidth = 100_000  # don't let polib wrap comments; msgcat rewraps the strings below
		po.save(path)
		if msgcat:  # wrap strings the way gettext does, to keep diffs of existing files small
			subprocess.run([msgcat, "--output-file", path, path], check=True)
		print(f"{lang}: copied {copied} translation(s) from NVDA{'' if exists else ' (new file)'}")
	return 0


if __name__ == "__main__":
	sys.exit(main())
