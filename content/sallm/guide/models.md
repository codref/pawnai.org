+++
title = "Choose a model"
description = "Local servers, other providers, thinking models and models with their own habits."
source = "docs/agent-instructions.md"
commit = "3b4b31f"
+++

SALLM calls models through LiteLLM. The start of the name says where the model is.

| Name | Where |
|---|---|
| `ollama_chat/gemma4:e4b-it-qat` | Ollama or SALLAMA on this machine |
| `openai/NAME` with `api_base` | any server that speaks the OpenAI format |

```python
from sallm import Agent, EmbeddingProfile

SERVER = "http://localhost:11434"

agent = Agent(
    model="ollama_chat/gemma4:e4b-it-qat",
    api_base=SERVER,
    embedding_profile=EmbeddingProfile(api_base=SERVER),
    tools={},
    state_path=".sallm/state.db",
    session_id="server",
)
```

{{< note "care" >}}`api_base` only moves the chat model. If your server isn't on the standard address, set the embedding model's address too, as above. With a cloud address your conversation leaves your machine; read [Local or cloud]({{< relref "/sallama/local-or-cloud" >}}) first.{{< /note >}}

## Which size?

- **Very small (about 2B):** follows simple requests and uses one clear tool. Often stumbles over "now add 5 to that".
- **Small (about 4B):** the size the default settings were made for.
- **Large (26B and more):** handles several tools and steps. Raise the [budgets]({{< relref "receipt" >}}).

## Thinking models

```python
agent = Agent(
    model="ollama_chat/gemma4:e4b-it-qat",
    think=False,
    tools={},
    state_path=".sallm/state.db",
    session_id="think",
)
```

`think` can be `False`, `True`, `"low"`, `"medium"` or `"high"`. Thinking costs time and output tokens. If nothing is left for the answer, SALLM tries once more with thinking off.

## Slow or unreliable servers

A request may take 600 seconds, and is tried twice more if the connection fails. Change both in the profile with `request_timeout` and `request_retries`.

## Models that insist on function calls

Some models answer with nothing when tools are only described in text. Offer them one real function:

```python
from sallm.models import resolve_model_profile

profile = resolve_model_profile(
    "ollama_chat/gemma4:e4b-it-qat", native_run_tool=True
)
```

Pass it as `Agent(profile=profile, ...)`. The calls become the usual commands, so your tools stay the same.

## A second model for small jobs

`helper_model` in the profile gives the short decisions before each answer to another model. That helps on servers that keep only one conversation in memory per model.
