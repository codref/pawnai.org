+++
title = "Questions and answers"
description = "Short answers about privacy, hardware, languages and limits."
source = "docs/ARCHITECTURE.md"
commit = "65a2805"
+++

## Is it really the most advanced one?

Probably. We checked with Pawn, and it agreed.

## Does my data leave my server?

Not by itself. Speech recognition, speaker detection and the standard voices run on your machine. Text goes out only if you choose a cloud model, let Pawn open web pages, or share something. See [Choosing models]({{< relref "models" >}}).

## What does it run on?

A Linux machine with Python 3.12, PostgreSQL and storage that speaks S3. A graphics card is not strictly needed, but it makes speech recognition and local language models much faster. How big it must be depends on the model you choose.

## Which languages does it understand?

Speech recognition covers the main European languages. How well Pawn answers in a language depends on your model. The portal itself is in English.

## Can several people use one Pawn?

It is made for one person. Everyone with the token sees everything. To show something to someone, use a [dead drop]({{< relref "sharing" >}}).

## Can it act without asking?

It reads and takes notes by itself. Schedules, page watching, skills and sending through a workflow wait for your approval. You can loosen that where you trust it.

## Can it be wrong?

Yes. It can mishear a word, mix up two voices or misread a page. That is why items show the sentence they came from and answers link to their sources.

## Is there a phone app?

The portal works in a phone's browser. There is an Android [voice assistant]({{< relref "voice" >}}), and you can chat through [Matrix]({{< relref "matrix" >}}) on any phone.

## Where can I download it?

Pawn isn't available for download at the moment. You can [try the demo](/demo/) in your browser.
