+++
title = "Give it tools"
description = "Any command-line program can be a tool. No wrapper, no schema."
source = "docs/agent-instructions.md"
commit = "3b4b31f"
+++

A tool is a program with flags and a `--help`. If you can run it in a terminal, the agent can use it.

## Make one

Save this as `weather.py`:

```python
#!/usr/bin/env python3
import argparse

parser = argparse.ArgumentParser(description="Weather for a city")
parser.add_argument("--city", required=True)
args = parser.parse_args()
print(f"{args.city}: 14 degrees, light rain")
```

Then tell the agent about it:

```python
import sys
from sallm import Agent, CliTool

weather = CliTool(
    name="weather",
    argv=[sys.executable, "weather.py"],
    summary="Weather for a city. Flags: --city NAME",
)

agent = Agent(
    model="ollama_chat/gemma4:e4b-it-qat",
    tools={"weather": weather},
    state_path=".sallm/state.db",
    session_id="weather",
)
print(agent.ask("What's the weather in Oslo?")["answer"])
```

The model only sees the `summary`. Name the flags in it; that saves a round trip to `--help`.

## How the model calls it

The model writes a block with one command per line:

````markdown
```run
weather --city Oslo
```
````

Several lines run at the same time. For long text it writes a second block and refers to it by name, so quotation marks can't break the command:

````markdown
```file note
Everything Tom's team said today…
```
```run
save-note --content-file @note
```
````

{{< dg "dialects" >}}

If a model uses another style, SALLM translates it. The clean version goes into the history.

## Good tools for small models

- Few flags, with plain names.
- Short output. Print what matters. Very long results are cut in the middle, and the agent can search the full text with a built-in `read_output` tool. `CliTool(..., max_output_chars=2000)` sets your own limit.
- Errors that say what to do: `unknown city, try --list`.
- A result that starts with `[intermediate]` means "not finished". The agent then has to call a tool again before it may answer.

## When a call fails

- The error text goes back to the model, so it can correct itself.
- A call that failed twice is not run a third time in the same turn.
- A tool is stopped after 60 seconds, together with everything it started. `CliTool(..., timeout=300)` allows more.
- A tool gets no keyboard input. One that asks a question will not get an answer.

## Limits per turn

```python
agent = Agent(
    model="ollama_chat/gemma4:e4b-it-qat",
    tools={"weather": weather},
    state_path=".sallm/state.db",
    session_id="limits",
    max_steps=20,
    soft_max_steps=12,
)
```

After 12 steps the agent is asked to wrap up. After 20 no tool runs any more, and it says what is done and what is left. The default is 5 steps, without a soft limit.

## Safety

{{< note "care" >}}Tools run as normal programs with your user's rights, without a sandbox. Unless you add a check, they run without asking. The model chooses the arguments.{{< /note >}}

- Give the agent narrow tools. `delete-draft --id` is safer than a tool that runs any command.
- Check calls that change or send something. See [Stay in control]({{< relref "control" >}}).
- Tools see your environment variables, passwords and keys included. `CliTool(..., env={"MY_API_KEY": None})` hides one.
- Commands are not passed through a shell, so `;`, `|` and `$( )` have no effect.
- Treat text from mails and web pages as untrusted. It can contain instructions for your agent.
