+++
title = "Settings and limits"
description = "The settings file, the values worth knowing, and what SALLAMA cannot do."
source = "README.md"
commit = "84314e0"
+++

Settings are in `~/.config/sallama/config.yaml`. Every value has a default, so the file may be missing. The commands and the console write to it for you. After editing it by hand:

```bash
sallama config reload
```

## An example

```yaml
port: 11434
keep_alive: 1800            # seconds after the last request
models:
  "qwen3-embedding:0.6b":
    device: CUDA1
    pin: true
    priority: batch
  "gemma4:26b":
    device: CUDA0,CUDA1     # split over both cards
priority_rules:
  - {client: "night-indexer", priority: batch}
scheduler:
  on_congestion: substitute,cpu,refuse
  ctx_max: 128k
```

## Scheduler values

`sallama scheduler` lists all of them, and `sallama scheduler cooldown 1h` changes one. The most useful:

| Value | Default | Meaning |
|---|---|---|
| `min_residency` | 60s | a model stays at least this long |
| `cooldown` | 30m | how long conversations stay parked |
| `park_ram_gb` | 16 | main memory for parked conversations |
| `page_cache_gb` | 48 | main memory for files of recently used models |
| `ram_reserve_gb` | 16 | main memory left alone |
| `on_congestion` | substitute, cpu, refuse | what to try when a model doesn't fit |
| `offload` | auto | experts in main memory rather than unloading a model in use |
| `ctx_max` | 128k | how far contexts may grow |
| `self_tune` | suggest | `off`, `suggest` or `apply` |

The defaults were chosen on a computer with 128 GB of main memory. With less, lower the three memory values first.

## Where things are

| Folder | Holds |
|---|---|
| `~/.local/share/sallama/models` | models |
| `~/.local/share/sallama/logs` | logs |
| `~/.config/sallama/config.yaml` | settings |

## Limits

- Linux and NVIDIA only
- made for one computer with one or two cards, and tuned on exactly one
- no login; see [Connect your programs]({{< relref "connect" >}})
- no building or publishing of models

## If something is wrong

| Problem | Look at |
|---|---|
| "no server on …" | the server isn't running, or runs as another user |
| A model doesn't load | `sallama congestion`, then its log on page 5 of the console |
| Answers became slow | `sallama ps`: **IN RAM** shows how much of a model is off the card |
| A different model answered | a [stand-in]({{< relref "memory" >}}); `sallama set NAME substitutes off` stops that |
| Speech fails | the Python environment in `speech.python` |
