+++
title = "Choosing models"
description = "Local or cloud, one for you and one for the background."
source = "AGENTS.md"
commit = "65a2805"
+++

Pawn does not contain a language model. It uses the ones you connect, through any service that speaks the OpenAI format. That can be a program on the same machine, such as our own [SALLAMA]({{< relref "/sallama" >}}) or Ollama, or a cloud provider.

## The two choices

- **Your chat's model** is in the picker under the message box. It applies to your next message.
- **The background model** does the work you don't watch: meetings, the night shift, names for chats. Change it in **Settings**, or type `/model` and a name. `/model reset` goes back to the default.

## What stays local

Speech recognition, speaker detection and the standard voices run on your hardware. With a local language model, your text does too.

{{< note "care" >}}[Local or cloud]({{< relref "/sallama/local-or-cloud" >}}) compares the two in detail. If you choose a cloud model, the text of your question and whatever Pawn reads to answer it go to that provider. This also applies to meetings if the background model is a cloud one.{{< /note >}}

## Add a model

Models are listed in Pawn's configuration file, under `agent.providers`:

```yaml
agent:
  default: local@my-model
  providers:
    local:
      base_url: http://localhost:11434/v1
      api_key: none
      models:
        - profile: my-model.yaml
```

Mark a model with `vision: true` if it can read pictures. Give it `price_input` and `price_output` if you want costs in [Usage & analytics]({{< relref "analytics" >}}).
