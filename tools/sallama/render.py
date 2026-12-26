"""Turn the filmed SVGs into the site's PNGs, and refuse private words.

Usage: python demo/run.py python render.py SVG_DIR OUT_DIR   (from the Pawn checkout, for its Chromium)
"""

from __future__ import annotations

import base64
import html
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(os.environ["PAWN_DEMO_HOME"]) / "pylib"))
os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", os.environ["PAWN_DEMO_HOME"] + "/chromium")
from playwright.sync_api import sync_playwright  # noqa: E402

FONTS = Path(__file__).resolve().parents[2] / "static/fonts"
src, out = Path(sys.argv[1]), Path(sys.argv[2])
face = "".join(
    f"@font-face{{font-family:Term;font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode((FONTS / f'jetbrains-mono-{w}.woff2').read_bytes()).decode()})}}"
    for w in (400, 700))
sys.path.insert(0, os.environ.get("PAWN_REPO", str(Path.home() / "projects/parakeet")) + "/demo")
from leaks import find  # noqa: E402

bad = 0
with sync_playwright() as p:
    page = p.chromium.launch(args=["--no-sandbox"]).new_page(device_scale_factor=1.4)
    for file in sorted(src.glob("*.svg")):
        svg = file.read_text()
        words = find(html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<style.*?</style>", "", svg, flags=re.S))).replace("\xa0", " "))
        if words:
            bad += 1
            print(file.stem, "private words:", words)
            continue
        svg = re.sub(r"@font-face\s*{.*?}", "", svg, flags=re.S)
        svg = re.sub(r"font-family:\s*[^;]+;", "font-family: Term, monospace;", svg)
        w, h = (float(x) for x in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg).groups())
        page.set_viewport_size({"width": int(w), "height": int(h)})
        page.set_content(f"<style>{face} body{{margin:0;background:#070b10}} svg{{display:block;width:{w}px;height:{h}px}}</style>{svg}")
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(250)
        page.screenshot(path=str(out / f"{file.stem}.png"))
        print(file.stem, int(w), int(h))
raise SystemExit(bool(bad))
