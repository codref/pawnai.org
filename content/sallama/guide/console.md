+++
title = "The console"
description = "See what every model is doing, and change it, in one terminal window."
source = "README.md"
commit = "84314e0"
+++

```bash
sallama top
```

{{< shot name="sallama-overview" alt="The Overview: two graphics cards, main memory and four loaded models" caption="Overview. Press a number to change the page." >}}

It needs the extra from `uv sync --extra ui`, and it must run on the same computer as the server.

## Pages

| Key | Page | Shows |
|---|---|---|
| {{< keys "1" >}} | **Overview** | cards, memory, loaded models, parked conversations |
| {{< keys "2" >}} | **Models** | everything you have: hot, warm or cold |
| {{< keys "3" >}} | **Requests** | every request as it happens |
| {{< keys "4" >}} | **Config** | scheduler settings and priority rules |
| {{< keys "5" >}} | **Logs** | the server's log and each engine's |
| {{< keys "6" >}} | **Congestion** | what did not fit, and why |
| {{< keys "7" >}} | **Watch** | better models |

## Read the Overview

- **REUSE**: how much of the prompts was already in memory. High is good; long conversations should be above 80%.
- **QUEUE** and **WAIT**: requests waiting, and for how long.
- **UNLOADS IN**: time left without a request. A pinned model says *never*.
- **WARM**, at the bottom: models that left the card but can come back quickly.

## Work with models

{{< shot name="sallama-models" alt="The Models page with kind, size, temperature, priority, device and context of each model" >}}

Choose a model with the arrow keys, then press:

- {{< keys "l" >}} load, {{< keys "u" >}} unload, {{< keys "r" >}} reload
- {{< keys "P" >}} pin or unpin
- {{< keys "e" >}} edit its settings
- {{< keys "p" >}} pull a new one, {{< keys "d" >}} delete

**Hot** is on a card or in use, **warm** was unloaded recently, **cold** is only on disk.

{{< keys "q" >}} closes the console. The server keeps running.
