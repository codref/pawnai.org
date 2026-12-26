+++
title = "Tune a small model"
description = "Let a larger model write better instructions, and test them with your own questions."
source = "docs/optimize-prompts.md"
commit = "3b4b31f"
+++

{{< dg "tune" >}}

You need test questions, a small model and, better, a larger one as teacher. This happens once, before you use the agent. Normal chats never tune anything.

## 1. Write test questions

One per line, in a file such as `cases.jsonl`:

```json
{"id": "calc", "task": "converse", "input": {"user": "What is 17 times 19? Use the calc tool."}, "expected": {"tool": "calc", "observation_contains": ["323"]}, "mandatory": true}
{"id": "greet", "task": "converse", "input": {"user": "Hi there!"}, "expected": {"no_tool": true}, "mandatory": true}
```

Ten clear questions are a good start. A `mandatory` one has to pass, whatever the average says.

## 2. See where you stand

```bash
sallm optimize --dataset cases.jsonl --task converse --model ollama_chat/gemma4:e4b-it-qat --evaluate-only
```

## 3. Let the teacher improve it

```bash
sallm optimize --dataset cases.jsonl --task converse --model ollama_chat/gemma4:e4b-it-qat --teacher ollama_chat/gemma4:26b --out tuned.json
```

Use the largest teacher that fits next to your model. In our own trial with these two questions, `gemma4:e2b` failed the first one. After a single rewrite by `qwen3.5:4b` it passed both.

The score favours correct answers, then short and fast ones. Tools really run, so a guessed "323" without the calculator doesn't pass.

## 4. Use it

```python
from sallm import Agent, CompiledProfile
from sallm.tools import builtin_tools

agent = Agent(
    model="ollama_chat/gemma4:e4b-it-qat",
    compiled_profile=CompiledProfile.load("tuned.json"),
    tools=builtin_tools(("calc",)),
    state_path=".sallm/state.db",
    session_id="tuned",
)
```

`tuned.json` is a plain file with instructions and budgets. Read it before you use it, and keep it with your code.

## What can be tuned

| `--task` | Improves |
|---|---|
| `converse` | answers and use of tools |
| `controller` | choice of [skill]({{< relref "skills" >}}) and search question |
| `extractor` | facts noted after an answer |
| `ingest` | what `remember` keeps |

`--search-budgets` also tries other token limits and temperatures.

{{< note "tip" >}}Keep a few questions out of the file and try them by hand afterwards. A model can become good at your test and nothing else.{{< /note >}}
