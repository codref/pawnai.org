"""Check the built site: every internal link and file exists, nothing loads from elsewhere."""

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urldefrag, urlparse

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else "public")
OWN = "pawnai.org"


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.links: list[tuple[str, str]] = []
        self.no_alt = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "img" and not a.get("alt"):
            self.no_alt += 1
        if tag in ("a", "link") and a.get("href"):
            self.links.append(("link" if tag == "a" or a.get("rel") == "canonical" else "load", a["href"]))
        if a.get("src"):
            self.links.append(("load", a["src"]))
        for part in (a.get("srcset") or "").split(","):
            if part.strip():
                self.links.append(("load", part.split()[0]))


pages: dict[Path, Page] = {}
for file in ROOT.rglob("*.html"):
    if "demo" in file.relative_to(ROOT).parts[:1]:
        continue
    pages[file] = page = Page()
    page.feed(file.read_text())

bad = []
for file, page in pages.items():
    here = file.relative_to(ROOT)
    if page.no_alt:
        bad.append(f"{here}: {page.no_alt} image(s) without alt text")
    for kind, href in page.links:
        url = urlparse(href)
        if url.scheme in ("mailto", "data"):
            continue
        if url.netloc and url.netloc != OWN:
            if kind == "load":
                bad.append(f"{here}: loads {href}")
            continue
        path, anchor = urldefrag(unquote(url.path) + ("#" + url.fragment if url.fragment else ""))
        target = ROOT / path.lstrip("/") if path.startswith("/") else (file.parent / path if path else file)
        if target.is_dir():
            target = target / "index.html"
        if not target.exists():
            bad.append(f"{here}: broken {href}")
        elif anchor and target in pages and anchor not in pages[target].ids:
            bad.append(f"{here}: no #{anchor} in {path or here}")

print("\n".join(sorted(set(bad))) or f"{len(pages)} pages, all links and files fine")
raise SystemExit(bool(bad))
