+++
title = "Where the time goes"
description = "Read the history, let SALLAMA suggest settings, and connect your own monitoring."
source = "README.md"
commit = "84314e0"
+++

## The history

```bash
sallama history --since 168h
```

{{< shot name="sallama-history" alt="A table per model with requests, waiting, loads, tokens read again and speed" >}}

- **WAIT S**: seconds that requests waited for a slot or for a load
- **LOADS**: how often the model was loaded
- **AGAIN**: share of text that was read a second time. The lines below the table say why.
- **WRITE S**: time spent writing answers

The log is kept for 90 days on your computer. It contains counts, timings and scrambled fingerprints, but no text. To stop it:

```bash
sallama scheduler request_log_days 0
```

## Let it learn

From this log SALLAMA works out which conversations are worth parking, and whether a model should answer more requests at once. At night it also replays the log with other settings. By default it only suggests. To let it act:

```bash
sallama scheduler self_tune apply
```

It takes a change back when real use gets worse, and it never touches values you set yourself. `sallama tune` runs the nightly check now. It needs at least 200 requests over four days to say anything.

## Common findings

| You see | Try |
|---|---|
| Many loads of a small model | `sallama pin` it |
| Text read again because the model was unloaded | a longer `keep_alive` for that model |
| Two models that keep pushing each other out | a [stand-in]({{< relref "memory" >}}), or a smaller version of one |
| You wait while a job runs | a [priority rule]({{< relref "priorities" >}}) for the job |

## Prometheus and Grafana

`/metrics` has requests, waiting times, reuse, loads, memory per model and more. A ready-made pair with a dashboard is included. In the SALLAMA folder:

```bash
docker compose -f deploy/monitoring/docker-compose.yml up -d
```

Then open `http://127.0.0.1:3000`.
