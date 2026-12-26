+++
title = "Models"
description = "Download, inspect, tune and keep the models you use."
source = "README.md"
commit = "84314e0"
+++

{{< shot name="sallama-ps" alt="Two commands: ps lists loaded models with their memory, list shows all downloaded models" caption="What is loaded now, and everything you have." >}}

## Get and remove

```bash
sallama pull gemma4:26b
```

```bash
sallama pull hf.co/unsloth/gemma-4-31B-it-GGUF:IQ4_XS
```

The first name comes from Ollama's library, the second from Hugging Face. [Speech models]({{< relref "speech" >}}) are pulled the same way. `sallama rm NAME` deletes a model.

## What is it, exactly?

```bash
sallama show gemma4:e2b-it-qat
```

{{< shot name="sallama-show" alt="Details of a model: size, context, abilities, device and settings" >}}

**Served context** is what a conversation can use now. **Trained context** is the most the model was made for.

## Load, unload, keep

| Command | Effect |
|---|---|
| `sallama load NAME` | load it now |
| `sallama unload NAME` | free the card; its conversations are parked |
| `sallama pin NAME` | always loaded, never pushed out |
| `sallama unpin NAME` | back to normal |

Without a pin, a model leaves after 30 minutes without a request.

{{< note "tip" >}}Pin the small model that everything depends on, usually the one for embeddings. A pinned big model leaves less room for all others.{{< /note >}}

## Change a setting

```bash
sallama set gemma4:e4b-it-qat ctx_size 16k
```

```bash
sallama reload gemma4:e4b-it-qat
```

| Setting | Meaning |
|---|---|
| `device` | `CUDA0`, `CUDA1`, both as `CUDA0,CUDA1`, or `cpu` |
| `ctx_size` | context to start with |
| `ctx_max` | how far the context may grow |
| `parallel` | requests at once |
| `keep_alive` | how long it stays without requests, such as `30m`; `-1` is always |
| `priority` | class of its requests |
| `draft` | `off` stops the small model that guesses ahead |
| `substitutes` | models that may answer in its place |

The value `default` removes your change.

## Models that need another engine

Some models don't run on `llama-server`. They come as modules with their own licence, which you accept in the [settings file]({{< relref "settings" >}}) first. The first one is Neutrino-2, for text on NVIDIA cards.

```yaml
modules:
  accept_licenses: [neutrino]
```

```bash
sallama module install neutrino && sallama pull neutrino-2
```
