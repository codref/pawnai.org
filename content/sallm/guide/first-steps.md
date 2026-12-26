+++
title = "First steps"
description = "Install the library, give it a model and have a conversation that survives a restart."
source = "README.md"
commit = "3b4b31f"
+++

## What you need

- Python 3.12 or newer
- a model server on your machine: [SALLAMA]({{< relref "/sallama/guide/first-steps" >}}) or Ollama
- a chat model and an embedding model. The second one makes memory searchable.

With Ollama:

```bash
ollama pull gemma4:e4b-it-qat && ollama pull qwen3-embedding:0.6b
```

With SALLAMA:

```bash
sallama pull gemma4:e4b-it-qat && sallama pull qwen3-embedding:0.6b
```

## Install

```bash
pip install sallm-agent
```

The package is called `sallm-agent`; in Python you import `sallm`.

Then let it check your setup. It looks at the server, the models and the context size, and prints the command that fixes a problem:

```bash
sallm doctor
```

{{< note "care" >}}No such command? Then your version is older than this guide. Update with `pip install -U sallm-agent`. An update converts your memory file, and older versions can't open it afterwards, so copy the file first.{{< /note >}}

## Your first agent

```python
from sallm import Agent
from sallm.tools import builtin_tools

agent = Agent(
    model="ollama_chat/gemma4:e4b-it-qat",
    tools=builtin_tools(("calc",)),
    state_path=".sallm/state.db",
    session_id="demo",
)

agent.ask("Remember: the greenhouse door code is FERN-4182.")

result = agent.ask("What is 17 times 19? Use the calculator.")
print(result["answer"])
```

Run it again with the same `state_path` and `session_id`, and ask for the door code. The agent still knows it.

{{< note "care" >}}Always set `state_path`. Without it the agent has no memory and no skills, and it sends the whole conversation every time.{{< /note >}}

## What you get back

| Key | Meaning |
|---|---|
| `answer` | the text for your user |
| `steps` | what happened on the way, tool calls included |
| `receipt` | what was [sent to the model]({{< relref "receipt" >}}) |
| `goal`, `stack` | what the agent thinks you want, and its [skills]({{< relref "skills" >}}). Without skills of your own, the goal stays empty |
| `warnings` | what failed without stopping the turn; empty when all went well |
| `metrics` | tokens and time |
| `stopped` | only there when a limit ended the turn |

## Try it without code

```bash
sallm chat --state-path .sallm/state.db --session demo --tools calc
```

Useful commands inside: `/context` shows the last receipt, `/facts` what it has learned, `/stack` the skills, and `/quit` leaves. Ctrl-C stops an answer. With `--approve` it asks you before each tool.
