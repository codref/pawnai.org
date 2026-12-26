+++
title = "Watch it work"
description = "Traces, live numbers and a token ledger."
source = "docs/tracing-tempo.md"
commit = "3b4b31f"
+++

## A trace in a file

```bash
sallm chat --state-path .sallm/state.db --session demo --trace trace.jsonl
```

Every model call, tool call and decision becomes one line. `--trace-debug` adds the texts, shortened.

## Dashboards

The source folder contains a ready-made set with Tempo, Prometheus and Grafana:

```bash
docker compose up -d
```

```bash
sallm chat --state-path .sallm/state.db --session demo --otlp http://localhost:4318 --metrics-port 9464 --metrics-host 172.17.0.1
```

`172.17.0.1` is Docker's own network on Linux. Without `--metrics-host` only your own computer can read the numbers, and Prometheus in its container can't. `0.0.0.0` works everywhere, but then your whole network can read token counts and session names.

Open `http://localhost:3000` and choose the **sallm session** dashboard. It shows what each prompt was made of, the active skill, tool times, and how well the memory search works.

{{< note "care" >}}This dashboard has no login. Keep it on your own machine.{{< /note >}}

## Count tokens in your program

A function of yours can hear about every model call:

```python
from sallm import Agent

def ledger(event):
    print(event["model"], event["usage"], event["ok"])

agent = Agent(
    model="ollama_chat/gemma4:e4b-it-qat",
    tools={},
    state_path=".sallm/state.db",
    session_id="ledger",
    on_usage=ledger,
)
```

An error in your function never stops the agent. To count every agent in your program at once, use `sallm.llm.set_usage_hook(ledger)`.
