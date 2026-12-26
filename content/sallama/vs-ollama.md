+++
title = "SALLAMA and Ollama"
headline = "One runs a model. The other runs the room."
description = "Ollama made local models easy, and for most people it is the right choice. SALLAMA starts where several programs want the same graphics card at the same time."
checked = "25 December 2026"
social = "sallama"
+++

SALLAMA speaks Ollama's language on purpose. It uses the same API, the same model library and the same engine underneath, llama.cpp. What differs is everything around the engine: who goes first, what stays loaded and what happens when memory runs out.

{{< versus >}}
| | Ollama | SALLAMA |
|---|---|---|
| Who goes first | Waiting requests are processed in order | Four priorities: speech, interactive, helper, batch. Set by program, model or request |
| Requests at once per model | 1 by default, adjustable | 2 by default for chat, adjustable. It can advise more when requests queue |
| Keeping a model loaded | 5 minutes by default, or as long as you set, including always | 30 minutes by default, and pins that are never pushed out |
| When memory is short | Requests wait until idle models are unloaded | A stand-in model, experts moved to main memory, the processor, or a clear refusal. You choose the order |
| Conversation memory after unloading | Documented for its MLX engine on Apple computers | Parked and restored for chat models that run on llama.cpp |
| Context length | Set in advance; the default depends on your graphics memory | Grows during the conversation, up to 128k by default |
| Speech to text | Chat models that accept audio | Dedicated models such as Parakeet and Whisper; long recordings are split between cards |
| Text to speech | Yes, with its `phonon` model | Kokoro, and XTTS with cloned voices |
| Who spoke when | Not documented | Speaker detection and voiceprints |
| Drafting ahead for speed | Mentioned in release notes for Apple computers | On for every model that ships with a draft model |
| Watching it work | A list of loaded models | A live console, a request history, and metrics for Prometheus with a ready Grafana dashboard |
| Explaining a failure | Server logs | What was needed, what was free, what stood in the way, and advice |
{{< /versus >}}

{{< shot name="sallama-congestion" alt="The Congestion page lists a model that found no room and the stand-in that answered" caption="A model that did not fit, and the smaller one that answered in its place. The program that asked got its answer." >}}

## Where Ollama is ahead

- It runs on **macOS, Windows and Linux**. SALLAMA needs Linux and an NVIDIA card.
- It installs in minutes, has a desktop app and is **used and tested by a huge number of people**. SALLAMA is young and tuned on one workstation.
- You can **build and publish** your own models with it. SALLAMA only runs them.
- It offers larger models **in its own cloud**. SALLAMA has no cloud at all.

{{< note "tip" >}}One program, one model, one person? Use Ollama. SALLAMA won't feel different, and you will have less to look after.{{< /note >}}

## Is it faster?

Often not, and we would rather say so. Both use the same engine, so a single answer from the same model takes about as long. In our benchmark conversation, a carefully tuned Ollama reused 86.6% of the prompt and SALLAMA 86.8%; reading prompts took 1.16 against 0.95 seconds.

The time is won between the answers: fewer reloads, less text read twice and no waiting behind a background job. In the logs of our own machine, Ollama with its default settings read 24% of prompts again from the first word, and loaded models 85 times in two days.

## Moving over

SALLAMA can take over the models you already have, and it answers on the same address. Your programs won't notice. [First steps]({{< relref "/sallama/guide/first-steps" >}}) shows how, and how to go back.

## Sources

- Ollama: [FAQ](https://docs.ollama.com/faq), [context length](https://docs.ollama.com/context-length), [OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility), [audio](https://docs.ollama.com/capabilities/audio), [speech](https://docs.ollama.com/capabilities/speech), [release notes](https://github.com/ollama/ollama/releases) up to version 0.40.26
- "Not documented" means we did not find it in those pages. It may still exist.
- SALLAMA: our own measurements, December 2026, two 16 GB cards, gemma4 models.
