+++
title = "SALLAMA"
description = "A local-first model server that shares your graphics cards between chat, embeddings and speech, and speaks both the Ollama and the OpenAI API."
social = "sallama"
+++

{{< row shot="sallama-requests" alt="A live list of requests with client, model, priority, how much of the prompt was reused, and speed" >}}
## The urgent request goes first

You ask a question while an indexing job has fifty requests waiting. With SALLAMA you don't queue behind it. Every request is speech, interactive, helper or batch, and each class goes ahead of the next.
{{< /row >}}

{{< row shot="sallama-reload" flip="true" alt="The request list: a model that had been unloaded answers again with 2896 of 2926 prompt tokens reused" >}}
## Unloaded, not forgotten

When a model has to leave the card, its conversations are parked in main memory. When it returns, so do they. In the top line here, the model had just been unloaded, and 99% of the conversation did not have to be read again.
{{< /row >}}

{{< row shot="sallama-congestion" alt="The Congestion page: a model that did not fit, the smaller one that answered instead, and which client asked" >}}
## When it doesn't fit, there is a plan

A smaller model you named can answer instead. A mixture-of-experts model can move some experts to main memory. A small embedding model can use the processor. If nothing works you get a clear refusal, and the console says why.
{{< /row >}}

{{< row shot="sallama-watch" flip="true" alt="The Watch page: three newer models worth a look, and three that score higher but are too large for these cards" >}}
## It scouts for you

Once a day it checks public rankings for a model that would serve you better *and* fits your cards. It tells you why, shows the command, and changes nothing by itself.
{{< /row >}}

{{< row shot="sallama-history" alt="The request log per model: requests, waiting time, loads, tokens read again and speed" >}}
## It knows where your time went

How long did requests wait? What had to be read twice, and why? The log keeps counts and timings, never your text, and SALLAMA uses it to suggest better settings.
{{< /row >}}
