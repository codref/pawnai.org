"""Film the SALLAMA console and commands from the demo server (demo.py serve must run).

Usage (with SALLAMA's Python): film.py OUT_DIR    then render.py turns the SVGs into PNGs.
"""

from __future__ import annotations

import asyncio
import io
import subprocess
import sys
import threading
from pathlib import Path

import demo
import httpx
from rich.console import Console
from rich.terminal_theme import TerminalTheme
from rich.text import Text
from sallama.tui import SallamaTop

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
HERE = Path(__file__).parent
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))  # noqa: E731
THEME = TerminalTheme(rgb("#070b10"), rgb("#e7f4fb"), [rgb(c) for c in (
    "#050403", "#ff3b5c", "#3dffb0", "#ffd23f", "#5ce1ff", "#ff4d9a", "#3dfff0", "#e7f4fb")])


def cli(*args: str) -> str:
    r = subprocess.run([sys.executable, str(HERE / "demo.py"), "cli", *args], capture_output=True, text=True, timeout=120)
    return (r.stdout + r.stderr).rstrip().replace(str(demo.HOME), "~/.local/share/sallama")


def command(name: str, *lines: tuple[str, ...], width: int = 118, keep: int = 60) -> None:
    """One terminal picture: each command as typed, and what it printed."""
    console = Console(record=True, width=width, file=io.StringIO(), force_terminal=True, color_system="truecolor")
    for i, args in enumerate(lines):
        if i:
            console.print()
        console.print(Text.assemble(("$ ", "bold #ff4d9a"), ("sallama " + " ".join(args), "bold #5ce1ff")))
        out = cli(*args)
        print(f"── {name}: {' '.join(args)}\n{out}\n")
        console.print(Text("\n".join(out.splitlines()[:keep]), style="#e7f4fb"))
    (OUT / f"{name}.svg").write_text(console.export_svg(title="sallama", theme=THEME))


async def console() -> None:
    app = SallamaTop(demo.settings())
    async with app.run_test(size=(150, 22)) as pilot:

        async def shot(name: str, key: str, wait: float = 3.5, rows: int = 22) -> None:
            await pilot.resize_terminal(150, rows)
            await pilot.press(key)
            await pilot.pause(wait)
            (OUT / f"{name}.svg").write_text(app.export_screenshot(title="sallama top"))

        http = httpx.AsyncClient(base_url=f"http://127.0.0.1:{demo.PORT}", timeout=120)

        async def ask(client: str, model: str, messages: list[dict], tokens: int = 40) -> dict:
            r = await http.post("/api/chat", headers={"X-Sallama-Client": client}, json={
                "model": model, "stream": False, "think": False, "options": {"num_predict": tokens}, "messages": messages})
            print(client, model, r.status_code, {k: v for k, v in r.headers.items() if k.startswith("x-sallama")})
            return r.json()["message"]

        await asyncio.to_thread(demo.traffic, 2)  # loads everything
        work = threading.Thread(target=demo.traffic, args=(6,))
        work.start()
        for i in range(12):  # keep the take with the most models at work
            await pilot.pause(1)
            svg = app.export_screenshot(title="sallama top")
            busy = svg.count("busy") + svg.count("run")
            if not i or busy > best:
                best = busy
                (OUT / "sallama-overview.svg").write_text(svg)
        await shot("sallama-requests", "3", 3, 28)
        while work.is_alive():
            await pilot.pause(1)
        for q in ("Which house needs shade?", "And which needs water?"):  # too big for the room left: a stand-in answers
            await ask("greenhouse-chat", "bonsai-2:27b", [{"role": "user", "content": q}])
        talk = [{"role": "system", "content": demo.MAIL + demo.NOTES[:9000]}, {"role": "user", "content": "Subject: open day"}]
        talk.append(await ask("mail-helper", "qwen3.5:0.8b", talk, 12))
        await asyncio.to_thread(cli, "unload", "qwen3.5:0.8b")
        await shot("sallama-warm", "1")
        await shot("sallama-models", "2", 5.5, 21)
        await ask("mail-helper", "qwen3.5:0.8b", [*talk, {"role": "user", "content": "Subject: broken valve"}], 12)
        await shot("sallama-reload", "3", 3, 14)
        await shot("sallama-config", "4", 3.5, 30)
        await shot("sallama-congestion", "6", 4, 30)
        await shot("sallama-watch", "7", 5.5, 28)


if __name__ == "__main__":
    if "--cli" not in sys.argv:
        asyncio.run(console())
    command("sallama-ps", ("ps",), ("list",))
    command("sallama-history", ("history",))
    command("sallama-show", ("show", "gemma4:e2b-it-qat"))
    command("sallama-scheduler", ("scheduler",), width=130)
    command("sallama-congestion-cli", ("congestion",), width=140)
