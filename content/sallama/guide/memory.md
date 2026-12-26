+++
title = "When memory gets tight"
description = "How models share your cards, and what happens when one does not fit."
source = "README.md"
commit = "84314e0"
+++

## Who has to leave

Before loading a model, SALLAMA works out how much memory it needs. After the first load it uses the measured size. If there isn't enough room, it unloads the model that is least worth keeping: rarely used, quick to reload and large.

Pinned and busy models stay. So does a model that has just been loaded, for at least a minute.

## Conversations come back

When a chat model is unloaded, its conversations are parked in main memory for 30 minutes. When it returns, they continue without being read again.

{{< shot name="sallama-warm" alt="The Overview with two warm models at the bottom, each with a parked conversation" caption="Two models left the card. Their conversations are parked, and their files are still in memory." >}}

## Contexts that grow

A chat model starts with a context of 32k tokens, shared by two conversations. When one needs more, the context doubles, up to 128k or the model's own limit. The conversation is kept.

```bash
sallama scheduler ctx_max 64k
```

## Large models beside others

A mixture-of-experts model, such as `gemma4:26b`, can keep some of its experts in main memory. It writes more slowly, but nothing else has to leave. It moves back when there is room. Other models are never split this way, because they would become far too slow.

```bash
sallama scheduler offload off
```

## When it still doesn't fit

SALLAMA tries these steps in order:

1. **Stand-in:** a model that is already loaded answers. This happens only if you allowed it.
2. **Processor:** small embedding models run without a card.
3. **Refuse:** the program gets error 503 and is told when to try again.

To allow a stand-in:

```bash
sallama set bonsai-2:27b substitutes gemma4:26b
```

`auto` instead of a name lets SALLAMA pick a loaded model of the same family that is not larger. It never swaps a medical model with another one. The answer names the model that really wrote it in the `X-Sallama-Served-By` header, and a program can refuse stand-ins with `X-Sallama-No-Substitute`.

## Find out why

```bash
sallama congestion
```

{{< shot name="sallama-congestion" alt="The Congestion page with counts per model and recent events" caption="Page 6 of the console shows the same." >}}

You see what each model needed, what was in the way and what SALLAMA advises. If a model keeps failing, it is refused at once for a minute, so that it doesn't block the others. Press {{< keys "b" >}} to try it again now.
