+++
title = "Connect your programs"
description = "Use SALLAMA from Pawn, from anything made for Ollama, and from anything made for OpenAI."
source = "README.md"
commit = "84314e0"
+++

## Which address

| Your program expects | Enter |
|---|---|
| Ollama | `http://localhost:11434` |
| OpenAI | `http://localhost:11434/v1`, with any text as the key |
| Speech from OpenAI | the same; `whisper-1` and `tts-1` choose your installed speech models |

Use the model names that `sallama list` shows.

## Pawn

Add SALLAMA as a provider in Pawn's configuration. [Choosing models]({{< relref "/guide/models" >}}) explains the rest.

```yaml
agent:
  default: sallama@gemma4:26b
  providers:
    sallama:
      base_url: http://localhost:11434/v1
      api_key: none
      models:
        - profile: large.yaml
          model: gemma4:26b
          vision: true
```

## Say who is calling

If your program can send extra headers, give it a name. The name appears in the console, and you can attach a [priority]({{< relref "priorities" >}}) to it.

| Header | Meaning |
|---|---|
| `X-Sallama-Client` | the program's name |
| `X-Sallama-Priority` | `speech`, `interactive`, `helper` or `batch` for this request |
| `X-Sallama-Device` | where speech runs: `auto`, `cpu`, `gpu`, `CUDA0` or `CUDA1` |

The answer may carry `X-Sallama-Served-By`. It names the model that really answered when a [stand-in]({{< relref "memory" >}}) took over.

```bash
curl -s localhost:11434/api/chat -H 'X-Sallama-Client: my-script' -H 'X-Sallama-Priority: batch' -d '{"model":"gemma4:e4b-it-qat","stream":false,"messages":[{"role":"user","content":"hi"}]}'
```

## What it answers

- **Ollama:** chat, generate, embed, pull, show, list, running models and delete
- **OpenAI:** chat completions, completions, embeddings and models
- **Speech:** transcriptions, speech, speaker detection, voiceprints and cloned voices
- **Monitoring:** `/metrics`

Building, copying and publishing models (`/api/create`, `/api/copy`, `/api/push`) are not available.

{{< note "care" >}}SALLAMA has no password. By default only programs on the same computer can reach it. If others need it, put something with a login in front, and never open the port to the internet.{{< /note >}}
