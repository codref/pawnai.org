+++
title = "Stay in control"
description = "Watch a turn as it happens, approve what the agent does, and stop it."
source = "docs/agent-instructions.md"
commit = "3b4b31f"
+++

## Show the answer as it is written

Pass a function. It hears about each stage, each tool and each piece of the answer:

```python
from sallm import Agent
from sallm.tools import builtin_tools

def show(event):
    if event["type"] == "text":
        print(event["text"], end="", flush=True)
    elif event["type"] == "discard":
        print("\n(not the answer yet)")
    elif event["type"] == "tool_start":
        print("$", " ".join(event["command"]))

with Agent(
    model="ollama_chat/gemma4:e4b-it-qat",
    tools=builtin_tools(("calc",)),
    state_path=".sallm/state.db",
    session_id="live",
) as agent:
    agent.ask("What is 17 times 19? Use the calculator.", on_event=show)
```

`discard` means that the text so far wasn't the answer, for example because a tool call followed. Remove it from the screen. The last event, `answer`, has the final text.

## Approve each tool

`before_tool` sees every command before it runs:

```python
from sallm import Agent
from sallm.tools import builtin_tools

def check(call):
    if call.name == "calc":
        return True
    return input(f"Run {' '.join(call.command)}? [y/N] ") == "y"

agent = Agent(
    model="ollama_chat/gemma4:e4b-it-qat",
    tools=builtin_tools(("calc", "echo")),
    state_path=".sallm/state.db",
    session_id="approve",
    before_tool=check,
)
```

| Return | Then |
|---|---|
| `True` | it runs |
| `False`, or a reason as text | it doesn't, and the model is told why |
| a list, such as `["calc", "--expression", "2+2"]` | this runs instead |

If your function fails, the command does not run. In the terminal, `sallm chat --approve` asks you each time.

{{< note "care" >}}Searching a command for forbidden words is easy to get around. Allow a short list, or ask a person.{{< /note >}}

## Set a time limit, or stop

```python
from sallm import TurnTimeout

try:
    print(agent.ask("Tell me about tides.", timeout=120)["answer"])
except TurnTimeout:
    print("That took too long.")
```

`agent.cancel()` stops a turn from another thread, and `ask()` then raises `TurnCancelled`. Running tools are ended too. The conversation stays usable either way. `Agent(turn_timeout=120)` sets the limit for every turn.

## With asyncio

```python
import asyncio
from sallm import Agent, AsyncAgent

async def main():
    inner = Agent(
        model="ollama_chat/gemma4:e4b-it-qat",
        tools={},
        state_path=".sallm/state.db",
        session_id="async",
    )
    async with AsyncAgent(inner) as agent:
        async for event in agent.stream("Name three herbs."):
            if event["type"] == "answer":
                print(event["text"])

asyncio.run(main())
```

If something behind an answer failed, such as the memory search, you still get the answer. `result["warnings"]` says what went wrong, so write it to your log.
