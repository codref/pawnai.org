"""Run every Python example of the SALLM guide as written, against the isolated SALLAMA demo.

    python try_guide.py CONTENT_DIR WORK_DIR      (with a Python that has sallm-agent)
The model and the address are the only things replaced; the live server is never called.
"""
import contextlib, io, os, re, sys, time, traceback
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess

DEMO, MODEL = "http://localhost:11499", "gemma4:e2b-it-qat"
def swap(t): return t.replace("http://localhost:11434", DEMO).replace("gemma4:e4b-it-qat", MODEL)
PRE = f'''
import sallm.agent as A, sallm.models as M, dataclasses
A.DEFAULT_API_BASE = "{DEMO}"
old = M.EmbeddingProfile
def emb(p=None): return dataclasses.replace(p or old(), api_base="{DEMO}")
real = A.resolve_embedding_profile; A.resolve_embedding_profile = lambda *a, **k: emb(real(*a, **k))
mreal = M.resolve_model_profile
M.resolve_model_profile = A.resolve_model_profile = lambda *a, **k: dataclasses.replace(mreal(*a, **k), api_base="{DEMO}")
init = A.Agent.__init__
def wrapped(self, *a, **k):
    if k.get("embedding_profile"): k["embedding_profile"] = emb(k["embedding_profile"])
    init(self, *a, **k); assert "11434" not in self.api_base + self.embedding_profile.api_base + self.profile.api_base
A.Agent.__init__ = wrapped
'''
def run(page):
    blocks = re.findall(r"```python\n(.*?)```", page.read_text(), re.S)
    d = Path(sys.argv[2]) / page.stem; d.mkdir(parents=True, exist_ok=True); out = []
    if page.stem == "tools": (d / "weather.py").write_text(blocks.pop(0))
    if page.stem == "tuning": (d / "tuned.json").write_text('{"target_model":"x","instructions":{"converse":"Be brief."}}')
    r = subprocess.run([sys.executable, "-c", PRE + "\n".join(swap(b) for b in blocks) + '\nif "agent" in dir(): print("LAST:", agent.ask("Say hello in five words.")["answer"])'], cwd=d, capture_output=True, text=True, timeout=900)
    return page.stem, len(blocks), r.returncode, r.stdout.strip()[-700:], r.stderr.strip()[-500:] if r.returncode else ""
with ThreadPoolExecutor(3) as ex:
    bad = 0
    for name, n, rc, out, err in ex.map(run, sorted(Path(sys.argv[1]).glob("[a-z]*.md"))):
        bad += bool(rc); print(f"== {name}: {n} examples, {'ok' if not rc else 'FAILED'}\n{out}\n{err}")
sys.exit(bad)
