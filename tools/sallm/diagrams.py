"""Draw the diagrams of the /sallm/ pages: python3 tools/sallm/diagrams.py (writes layouts/partials/dg/)."""
import json
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
def T(x, y, s, c="s", a=""): return f'<text class="{c}" x="{x}" y="{y}"{a}>{e(s)}</text>'
def B(x, y, w, h, title="", *subs, c="b"):
    out = f'<rect class="{c}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
    if title: out += T(x + 16, y + 27, title, "t")
    return out + "".join(T(x + 16, y + 50 + 19 * i, s) for i, s in enumerate(subs))
def L(d, c="l", arrow=True): return f'<path class="{c}" d="{d}"' + (f' marker-end="url(#{{ID}}-{c})"' if arrow else "") + "/>"
def save(name, w, h, title, desc, *parts):
    mk = "".join(f'<marker id="{{ID}}-{c}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" markerUnits="userSpaceOnUse" orient="auto"><path class="a{c}" d="M0 0L8 4L0 8z"/></marker>' for c in "lo")
    body = f'<svg class="diagram dg{" dg--small" if w < 800 else ""}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="{{ID}}-t {{ID}}-d" font-size="15" fill="none">\n<title id="{{ID}}-t">{e(title)}</title><desc id="{{ID}}-d">{e(desc)}</desc><defs>{mk}</defs>\n' + "\n".join(parts) + "\n</svg>"
    (ROOT / "layouts/partials/dg" / f"{name}.html").write_text(f'<div class="diagram-wrap">{body.replace("{ID}", "dg-" + name)}</div>\n')

# one turn
steps = [("1 Save", "your words,", "unchanged", ""), ("2 Aim", "goal, skill,", "what to look up", "with several skills"), ("3 Look up", "facts that fit", "the question", "embedding"),
         ("4 Pack", "a prompt within", "the budget", ""), ("5 Act", "answer, or use", "tools and repeat", "model call"), ("6 Keep", "new facts, with", "their source", "small model call")]
p = []
for i, (t, a, b, tag) in enumerate(steps):
    x = 20 + i * 180
    p.append(B(x, 50, 158, 90, t, a, b, c="n" if i in (3, 4) else "b"))
    if tag: p.append(T(x + 2, 38, tag, "k"))
    if i: p.append(L(f"M{x-22} 95H{x-2}"))
p += [B(20, 250, 338, 76, "Notebook (SQLite)", "every message, goal and fact"), B(380, 250, 338, 76, "Index (LanceDB)", "for searching; can be rebuilt"), B(740, 250, 338, 76, "Receipt", "what was sent, what was left out", c="h"),
      L("M99 140V248", "o"), L("M480 250V142", "o"), L("M639 140V195H909V248", "o"), L("M999 140V215H690V248", "o"), L("M690 215H300V248", "o")]
save("turn", 1100, 345, "One turn, step by step", "The agent saves your words, sets a goal, looks up facts, packs a prompt within its budget, acts, and keeps new facts. Messages go to a SQLite notebook, a LanceDB index makes them searchable, and a receipt records what was sent.", *p)

# tool-call dialects
rows = ["```run … ```", "<function=calc><parameter=…", '{"name":"calc","arguments":…', "```run … </function>", "<tool_call>calc --expr…", "<|tool_call>call:calc{…"]
p = [T(20, 26, "WHAT MODELS WRITE", "k"), T(402, 26, "WHAT RUNS, AND IS REMEMBERED", "k")]
for i, r in enumerate(rows):
    y = 42 + i * 54
    p += [f'<rect class="b" x="20" y="{y}" width="260" height="40"/>', T(34, y + 25, r, "c"), L(f"M280 {y+20}H320V197H398", arrow=i == 0)]
p += ['<rect class="n" x="402" y="145" width="232" height="104"/>', T(420, 175, "```run", "c"), T(420, 201, 'calc --expression "2**8"', "c"), T(420, 227, "```", "c")]
save("dialects", 654, 374, "Six ways to call a tool, one result", "Models write tool calls in different styles: a clean run block, XML, JSON, a block with the wrong ending, a bare command in tags, or Gemma's own form. All become the same clean run block.", *p)

# cache layout
def strip(y, label, seg):
    out = [T(20, y - 12, label, "k")]; x = 20
    for w, c, s in seg:
        out += [f'<rect class="{c}" x="{x}" y="{y}" width="{w-3}" height="52"/>', T(x + 9, y + 32, s, "c")]; x += w
    return "".join(out)
p = [strip(44, "TURN 7", [(132, "r", "instructions"), (248, "r", "conversation 1–6"), (130, "h", "facts, goal"), (124, "h", "question 7")]),
     strip(158, "TURN 8", [(132, "r", "instructions"), (248, "r", "conversation 1–6"), (78, "h", "turn 7"), (88, "h", "facts"), (88, "h", "quest. 8")]),
     L("M20 226V238H397V226", "l", False), T(20, 262, "same as before: the server can reuse it"), L("M400 226V238H651V226", "o", False), T(402, 262, "new: has to be read")]
save("cache", 660, 280, "A prompt that starts the same every turn", "Instructions and older conversation come first and stay the same, so the model server can reuse them. Facts, goal and the new question come last and are the only part read anew.", *p)

# skills
p = []
for i, (say, act, top, tools) in enumerate([("“Hi there”", "keep", None, "calc, weather, notes"), ("“What is 2**10?”", "push math", "math", "calc"), ("“Thanks, enough”", "pop", None, "calc, weather, notes")]):
    x = 20 + i * 212
    p += [T(x, 28, say, "t"), T(x, 50, act, "k"), f'<rect class="b" x="{x}" y="138" width="190" height="52"/>', T(x + 16, 170, "converse", "c")]
    if top: p += [f'<rect class="n" x="{x}" y="78" width="190" height="52"/>', T(x + 16, 110, top, "c")]
    p += [T(x, 222, "tools it can see", "s"), T(x, 246, tools, "c")]
    if i: p.append(L(f"M{x-20} 164H{x-3}"))
save("skills", 654, 266, "Skills are a stack", "A greeting keeps the base skill with all tools. A sum puts the math skill on top, which only sees the calculator. When the task ends the skill is taken off again.", *p)

# tuning
p = [B(20, 40, 200, 90, "Test questions", "yours, in a file", "some mandatory"), B(290, 40, 220, 90, "Small model", "answers all of them,", "with real tools"), B(580, 40, 200, 90, "Score", "right, short, fast", c="n"), B(860, 40, 220, 90, "Profile", "a JSON file", "that chat loads", c="h"),
     B(430, 200, 260, 76, "Teacher model", "rewrites from the failures"), L("M220 85H288"), L("M510 85H578"), L("M780 85H858"), T(786, 74, "all pass", "k"), L("M680 130V165H640V198", "o"), T(694, 170, "some fail", "k"), L("M430 238H400V132", "o")]
save("tune", 1100, 295, "Tuning a small model with a larger one", "Your test questions are answered by the small model and scored. If mandatory ones fail, a stronger teacher model rewrites the instructions and the test runs again. The winner is saved as a profile.", *p)

# family
p = [B(20, 30, 250, 76, "Pawn", "meetings, inbox, library"), B(20, 134, 250, 76, "Your program", "a few lines of Python"), B(420, 64, 260, 114, "sallm-agent", "prompt, memory, skills,", "tools, limits", c="n"), B(830, 64, 250, 114, "SALLAMA", "loads the models, shares", "the graphics cards"),
     L("M270 68H345V100H418"), L("M270 172H345V142H418"), L("M680 104H828"), T(690, 94, "conversation id", "k"), L("M830 146H682", "o"), T(690, 168, "context size", "k")]
save("family", 1100, 240, "Three layers, one machine", "Pawn or your own program uses sallm-agent, which prepares every prompt. sallm-agent tells SALLAMA which conversation a request belongs to, and SALLAMA tells it how large the context is.", *p)

# measured chart
d = json.loads((ROOT / "data/sallm_long.json").read_text()); W, H, x0, x1, y0, y1 = 1100, 430, 64, 900, 356, 40
X = lambda i: round(x0 + (x1 - x0) * i / (len(d) - 1), 1); Y = lambda v: round(y0 - (y0 - y1) * v / 6000, 1)
p = [f'<path class="g" d="M{x0} {Y(v)}H{x1}"/>' + T(x0 - 10, Y(v) + 4, f"{v:,}", "s", ' text-anchor="end"') for v in range(0, 6001, 2000)]
for a, b, s in ((0, 4, "5 facts"), (5, 24, "20 other subjects"), (25, 29, "5 questions")):
    p += [f'<path class="ax" d="M{X(a)} 372H{X(b)}"/>', T((X(a) + X(b)) / 2, 394, s, "s", ' text-anchor="middle"')]
p.append(T((x0 + x1) / 2, 420, "turns", "s", ' text-anchor="middle"'))
for k, c in (("full", "c1"), ("sent", "c2")):
    p += [f'<path class="{c}" d="M' + "L".join(f"{X(i)} {Y(r[k])}" for i, r in enumerate(d)) + '"/>', f'<circle class="{c}d" cx="{X(29)}" cy="{Y(d[-1][k])}" r="5"/>']
p += [T(918, Y(d[-1]["full"]) - 2, "Whole conversation", "t"), T(918, Y(d[-1]["full"]) + 18, f'{d[-1]["full"]:,} tokens'), T(918, Y(d[-1]["sent"]) - 2, "Sent to the model", "t"), T(918, Y(d[-1]["sent"]) + 18, f'{d[-1]["sent"]:,} tokens')]
w = (x1 - x0) / (len(d) - 1)
p += [f'<g class="hit"><rect x="{X(i)-w/2:.1f}" y="{y1}" width="{w:.1f}" height="{y0-y1}"/><path d="M{X(i)} {y1}V{y0}"/><circle class="c1d" cx="{X(i)}" cy="{Y(r["full"])}" r="4"/><circle class="c2d" cx="{X(i)}" cy="{Y(r["sent"])}" r="4"/><title>Turn {i+1}: conversation {r["full"]:,}, sent {r["sent"]:,}</title></g>' for i, r in enumerate(d)]
save("growth", W, H, "The conversation grows, the prompt does not", f'Over 30 turns the conversation grew to {d[-1]["full"]:,} estimated tokens. The prompt sent to the model never passed {max(r["sent"] for r in d):,}.', *p)
f = ROOT / "layouts/partials/dg/growth.html"
f.write_text(f.read_text() + '<details class="datatable"><summary>Show the numbers</summary><div class="versus" tabindex="0" role="region" aria-label="Measured tokens per turn"><table><thead><tr><th>Turn</th><th>Whole conversation</th><th>Sent to the model</th></tr></thead><tbody>' + "".join(f'<tr><td>{i+1}</td><td>{r["full"]:,}</td><td>{r["sent"]:,}</td></tr>' for i, r in enumerate(d)) + "</tbody></table></div></details>\n")
