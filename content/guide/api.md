+++
title = "API"
description = "Connect other programs that speak the OpenAI format."
source = "docs/OPENAI_API.md"
commit = "65a2805"
+++

Any program that lets you set an OpenAI address can use Pawn instead.

```python
from openai import OpenAI

pawn = OpenAI(base_url="http://localhost:8000/v1", api_key="YOUR_TOKEN")
answer = pawn.chat.completions.create(
    model="pawn-agent",
    messages=[{"role": "user", "content": "What did we decide about the enclosure?"}],
    user="my-script",
)
print(answer.choices[0].message.content)
```

The `user` field names the conversation. Use the same one again and Pawn remembers what came before.

## What there is

| Address | Does |
|---|---|
| `/v1/chat/completions` | Chat, with all of Pawn's tools |
| `/v1/audio/transcriptions` | Speech to text |
| `/v1/audio/speech` | Text to speech |
| `/health` | Says whether the server is up |

`/docs` on your server lists everything, unless it is switched off.

## Open it to a network

- Set a token. Without one, everybody who can reach the server can use it.
- Use https, either in Pawn or through a proxy in front of it.
- Set `api.enable_docs: false`.

Pawn blocks addresses that keep trying wrong tokens. `pawn-server blacklist list` shows them.
