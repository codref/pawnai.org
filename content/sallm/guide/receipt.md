+++
title = "Read the receipt"
description = "Find out what the model saw, and why it answered the way it did."
source = "docs/how-the-agent-works.md"
commit = "3b4b31f"
+++

Every turn returns a receipt. In `sallm chat`, type `/context` to see it.

```python
from sallm import Agent

agent = Agent(
    model="ollama_chat/gemma4:e4b-it-qat",
    tools={},
    state_path=".sallm/state.db",
    session_id="receipt",
)
receipt = agent.ask("Bed seven grows Black Krim tomatoes.")["receipt"]
for part in receipt["sections"]:
    print(part["name"], part["tokens"])
print(receipt["total_tokens"], "of", receipt["budget"])
print("left out:", receipt["omitted_messages"])
print("counted by the server:", receipt["prompt_tokens"])
```

## The parts

| Part | What it is |
|---|---|
| `system` | instructions, the active skill and its tools |
| `history` | the latest messages, word for word |
| `retrieval` | facts and passages that were looked up |
| `turn_notes` | the current goal, if there is one |

{{< dg "cache" >}}

The order in the prompt is chosen so that a server can reuse what it has already read: first what never changes, last what always does.

## The budget

| Setting | Default | Meaning |
|---|---|---|
| `prompt_budget` | 4096 | the whole prompt |
| `recent_history_tokens` | 1800 | latest messages |
| `retrieval_tokens` | 800 | looked-up facts |
| `max_output_tokens` | 1024 | the answer |

These defaults suit a 4B model. For a larger one:

```python
from sallm.models import resolve_model_profile

profile = resolve_model_profile(
    "ollama_chat/gemma4:e4b-it-qat",
    prompt_budget=16000,
    recent_history_tokens=9000,
    retrieval_tokens=2000,
)
agent = Agent(
    model="ollama_chat/gemma4:e4b-it-qat",
    profile=profile,
    tools={},
    state_path=".sallm/state.db",
    session_id="bigger",
)
```

Stay below the context your server really offers. SALLAMA reports that size, and SALLM then shrinks its budget to fit. With other servers, compare the numbers yourself.

## A wrong answer: whose fault?

| The receipt says | Then |
|---|---|
| the fact is not in `retrieved`, and messages were left out | the search missed it. Improve [memory search]({{< relref "memory" >}}) |
| the fact is listed in `skipped_memory` | it was found but left out: too different from the question, a repeat, or already in the conversation |
| the fact is there | the model misread it. Try a clearer instruction or a larger model |
| `history` is full of "I don't know" | the model copies itself. Start a new session, or see [long texts]({{< relref "long-texts" >}}) |

{{< note "tip" >}}`total_tokens` is an estimate, `prompt_tokens` is what the server counted. SALLM starts at four characters per token and then corrects itself with the server's numbers, because code, numbers and other languages need more.{{< /note >}}
