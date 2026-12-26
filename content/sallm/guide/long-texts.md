+++
title = "Long texts"
description = "What happens to a 30-page transcript, and how to get good answers from it."
source = "docs/oversized-briefings.md"
commit = "3b4b31f"
+++

Paste a very long text, ask about it, and the agent may say that it isn't there. The text is stored completely, but it is larger than the room for recent messages. In the turn where you paste it, the model sees the beginning and the end. After that, it only sees the passages that the search finds.

## What to do

1. **Split it.** Send one or two pages at a time, or use [`remember`]({{< relref "memory" >}}), which reads up to 64,000 characters in parts.
2. **Search better.** Turn on `search_mode="hybrid"`; names and numbers profit most.
3. **Make room.** Raise `retrieval_tokens`, and `top_k` for more passages:

```python
from sallm import Agent
from sallm.models import resolve_embedding_profile, resolve_model_profile

agent = Agent(
    model="ollama_chat/gemma4:e4b-it-qat",
    profile=resolve_model_profile(
        "ollama_chat/gemma4:e4b-it-qat",
        prompt_budget=8000,
        retrieval_tokens=3000,
    ),
    embedding_profile=resolve_embedding_profile(top_k=8),
    tools={},
    state_path=".sallm/state.db",
    session_id="report",
)
```

## Ask the right way

- "What did Mara say about the pump?" works. The search has something to look for.
- "What is the main message?" doesn't. No single passage contains it. Summarise part by part, then ask about the summaries.

## When it keeps saying "I don't know"

A few such answers in a row fill the recent messages, and the model starts to imitate them. Start a new session with a new `session_id`, and split the text this time.
