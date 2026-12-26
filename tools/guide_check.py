"""List guide pages whose source document changed after the page was last checked.

Each page's front matter has ``source`` (a file in the Pawn, SALLAMA or sallm-agent repo) and ``commit``
(the commit the page was checked against).
"""

import subprocess
import sys
import tomllib
from pathlib import Path

stale = 0
books = [("content/guide", sys.argv[1]), ("content/sallama/guide", sys.argv[2]), ("content/sallm/guide", sys.argv[3])]
for page, pawn in [(p, repo) for folder, repo in books for p in sorted(Path(folder).glob("*.md"))]:
    if page.name == "_index.md":
        continue
    meta = tomllib.loads(page.read_text().split("+++")[1])
    source, commit = meta.get("source"), meta.get("commit")
    if meta.get("repo"):  # a page about another program: its checkout sits next to Pawn's
        pawn = str(Path(pawn).parent / meta["repo"])
    if not source or not commit:
        print(f"{page.name}: no source or commit")
        stale += 1
        continue
    log = subprocess.run(["git", "-C", pawn, "log", "--oneline", f"{commit}..HEAD", "--", *source.split()], capture_output=True, text=True)
    if log.returncode:
        print(f"{page.name}: {log.stderr.strip()}")
        stale += 1
    elif log.stdout:
        print(f"{page.name}: {source} changed\n  " + log.stdout.strip().replace("\n", "\n  "))
        stale += 1
print(f"{stale} page(s) to look at" if stale else "guide is up to date")
raise SystemExit(bool(stale))
