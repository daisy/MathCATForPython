"""List MathCAT commits that are not yet in a release-notes change list.

Usage: python release-notes/new_changes.py path/to/MathCAT [changes-file] [base] [branch]

Prints a Markdown table row for each commit in base..branch (merges left out) whose hash
is not in the change list, with the category left as "?", ready to be filled in and
added to the table. The defaults are the 0.7.9 list, the 0.7.7 release commit and
origin/beta-0.7.9. Fetch the MathCAT checkout first.
"""

import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
	if len(sys.argv) < 2:
		sys.exit(__doc__)
	# titles have non-ASCII text, which the Windows console's default encoding can't write
	sys.stdout.reconfigure(encoding="utf-8")
	mathcat = sys.argv[1]
	changes = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / "0.7.9" / "changes-since-0.7.7.md"
	base = sys.argv[3] if len(sys.argv) > 3 else "46275412"  # the 0.7.7 release (not the v0.7.7 tag)
	branch = sys.argv[4] if len(sys.argv) > 4 else "origin/beta-0.7.9"

	known = set(re.findall(r"^\| ([0-9a-f]{7,40}) \|", changes.read_text(encoding="utf-8"), re.MULTILINE))
	log = subprocess.run(
		[
			"git",
			"-C",
			mathcat,
			"log",
			"--no-merges",
			"--format=%H%x09%ad%x09%s",
			"--date=short",
			f"{base}..{branch}",
		],
		capture_output=True,
		text=True,
		encoding="utf-8",
		check=True,
	).stdout
	new = 0
	for line in log.splitlines():
		full, date, subject = line.split("\t", 2)
		if any(full.startswith(k) for k in known):
			continue
		pr = re.search(r"\(#(\d+)\)\s*$", subject)
		title = subject.replace("|", "\\|")
		print(f"| {full[:8]} | {date} | {'#' + pr[1] if pr else ''} | ? | ? | {title} |")
		new += 1
	print(f"{new} new commit(s)", file=sys.stderr)


if __name__ == "__main__":
	main()
