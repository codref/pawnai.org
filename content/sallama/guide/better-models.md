+++
title = "Better models"
description = "A daily look at public rankings, limited to models that fit your cards."
source = "README.md"
commit = "84314e0"
+++

New models appear every week. Once a day SALLAMA checks whether one of them would serve you better than what you use.

```bash
sallama watch
```

{{< shot name="sallama-watch" alt="The Watch page with three suggestions, the reason for one, and three models that are too large" >}}

## What it compares

It reads public lists: Arena's human votes, Hugging Face leaderboards, retrieval and speech rankings, and Ollama's library. A suggestion must run on your engine, fit your cards and keep the abilities you use, such as tools, pictures and context length. Scores that a maker published about its own model count as "worth a look" at most.

## What you can do

| Command | Effect |
|---|---|
| `sallama watch run` | check now; takes about half a minute |
| `sallama watch trial 1` | download the first suggestion and ask it and yours the same questions |
| `sallama watch dismiss 2` | hide one until its next version |
| `sallama watch off` | stop the daily check |

Nothing is downloaded or replaced by itself.

{{< note "care" >}}A new embedding model means that everything you indexed must be computed again. The suggestion says so.{{< /note >}}

## Test with your own questions

A trial is more useful with your real questions. This keeps the text of your last 20 chat requests on your computer:

```bash
sallama watch samples 20
```

It is off by default. `sallama watch samples 0` deletes them.

## What leaves your computer

The check downloads public lists. The registry a model came from is asked whether there is a newer version, so it sees that model's name. Your questions are never sent.
