"""A separate SALLAMA for the screenshots: own folder, port, control socket and cache area.

Usage (with SALLAMA's Python): demo.py setup | serve | traffic | cli ARGS...

Models are read-only links into the real store. The clients and what they ask are
invented; every number on the screenshots is what the server measured.
"""

from __future__ import annotations

import json
import os
import sys
import threading
import time
from pathlib import Path

HOME = Path.home() / ".local/share/sallama-demo"
CONFIG = HOME / "config.yaml"
PORT = 11499
for name in [n for n in os.environ if n.startswith(("SALLAMA_", "SALLM_SERVER_"))]:
    del os.environ[name]
MODELS = ["qwen3-embedding:0.6b", "qwen3.5:0.8b", "qwen3.5:4b", "gemma4:e2b-it-qat", "gemma4:26b", "bonsai-2:9b",
          "bonsai-2:27b", "qwen4:35b-a3b", "tts/kokoro", "stt/parakeet-tdt-0.6b-v3"]
YAML = f"""\
home: {HOME}
host: 127.0.0.1
port: {PORT}
admin_socket: {HOME}/admin.sock
keep_alive: 1800
models:
  "qwen3-embedding:0.6b": {{device: CUDA1, ctx_size: 4096, pin: true, priority: batch}}
  "qwen3.5:0.8b": {{device: CUDA1, ctx_size: 8192}}
  "gemma4:e2b-it-qat": {{device: CUDA1, ctx_size: 16384}}
  "bonsai-2:27b": {{device: CUDA1, substitutes: ["gemma4:e2b-it-qat"]}}
  "tts/kokoro": {{device: cpu}}
priority_rules:
  - {{client: "greenhouse-chat", priority: interactive}}
  - {{client: "mail-helper", priority: helper}}
  - {{client: "night-indexer", priority: batch}}
scheduler:
  park_dir: /dev/shm/sallama-demo
  page_cache_gb: 0
  park_ram_gb: 2
  load_wait: 10s
"""


def settings():
    from sallama.config import load_settings

    s = load_settings(CONFIG)
    own = [s.home, s.admin_socket, s.config_path]
    if s.port != PORT or str(s.scheduler.park_dir) != "/dev/shm/sallama-demo" or not all(Path(p).is_relative_to(HOME) for p in own):
        raise SystemExit(f"refusing: not the demo ({s.port}, {own})")
    return s


def setup() -> None:
    from sallama.config import Settings
    from sallama.store import Store

    live = Settings()
    HOME.mkdir(parents=True, exist_ok=True)
    CONFIG.write_text(YAML)
    if not (HOME / "engine").exists():
        (HOME / "engine").symlink_to(live.home / "engine")
    source, target = Store(live.models_dir), Store(HOME / "models")
    for name in MODELS:
        model = source.get(name)
        manifest = target.manifest_path(model.name)
        manifest.parent.mkdir(parents=True, exist_ok=True)
        manifest.write_bytes(source.manifest_path(model.name).read_bytes())
        for layer in [model.config, *model.layers]:
            link = target.blob_path(layer.digest)
            link.parent.mkdir(parents=True, exist_ok=True)
            if not link.exists():
                link.symlink_to(source.blob_path(layer.digest))
    settings()
    print("ready:", HOME)


MAIL = "Sort mails into: reply, read, ignore. The company grows vegetables. "
NOTES = " ".join(
    f"House {h}, day {d}: {17 + (h * d) % 9} degrees, humidity {55 + (h + d) % 30} percent, valve {'open' if d % 3 else 'closed'}, "
    f"battery {90 - d} percent." for d in range(1, 26) for h in range(1, 5)
)
QUESTIONS = ["Which house was the warmest?", "Which valve closes most often?", "When will the batteries need a change?",
             "Write one sentence for the owner.", "What should we check first tomorrow?"]


def traffic(rounds: int = 4) -> None:
    import httpx

    http = httpx.Client(base_url=f"http://127.0.0.1:{PORT}", timeout=180)

    def chat(client: str, model: str, system: str, questions: list[str], tokens: int = 90) -> None:
        messages = [{"role": "system", "content": system}]
        for q in questions:
            messages.append({"role": "user", "content": q})
            r = http.post("/api/chat", headers={"X-Sallama-Client": client}, json={
                "model": model, "messages": messages, "stream": False, "think": False, "options": {"num_predict": tokens}})
            if r.status_code != 200:
                print(client, model, r.status_code, r.text[:200])
                return
            by = r.headers.get("x-sallama-served-by")
            if by:
                print(client, "asked", model, "served by", by)
            messages.append({"role": "assistant", "content": r.json()["message"]["content"]})

    def embed() -> None:
        for i in range(rounds * 6):
            http.post("/api/embed", headers={"X-Sallama-Client": "night-indexer"},
                      json={"model": "qwen3-embedding:0.6b", "input": [NOTES[k * 180:k * 180 + 900] for k in range(i % 5, i % 5 + 8)]})
            time.sleep(0.6)

    def talk() -> None:
        for text in ["Good morning. House two is too warm.", "The launch review starts in ten minutes."] * 2:
            r = http.post("/v1/audio/speech", headers={"X-Sallama-Client": "voice-assistant"},
                          json={"model": "tts/kokoro", "input": text, "voice": "af_heart"})
            print("speech", r.status_code, r.headers.get("x-sallama-device"))
            time.sleep(2)

    jobs = [
        lambda: [chat("greenhouse-chat", "gemma4:e2b-it-qat", "You read greenhouse logs. " + NOTES, QUESTIONS) for _ in range(rounds // 2 or 1)],
        lambda: [chat("mail-helper", "qwen3.5:0.8b", MAIL + NOTES[:4200], ["Subject: quote for forty hubs", "Subject: newsletter"], 12) for _ in range(rounds)],
        lambda: chat("greenhouse-chat", "gemma4:e2b-it-qat", "You plan the week for a gardener. " + NOTES[:5000], QUESTIONS[2:]),
        embed, talk,
    ]
    threads = [threading.Thread(target=j) for j in jobs]
    [t.start() for t in threads]
    [t.join() for t in threads]


if __name__ == "__main__":
    what, *rest = sys.argv[1:]
    if what == "setup":
        setup()
    elif what == "traffic":
        settings()
        traffic(int(rest[0]) if rest else 4)
    elif what in ("serve", "cli"):
        settings()
        from sallama.cli import main

        raise SystemExit(main(["--config", str(CONFIG), *(["serve"] if what == "serve" else rest)]))
    else:
        raise SystemExit(__doc__)
