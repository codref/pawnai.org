+++
title = "Voice assistants"
description = "Talk to Pawn from a Linux desktop or an Android phone."
source = "docs/ASSISTANTS.md"
commit = "65a2805"
+++

Two small programs give Pawn ears: one for Linux and one for Android. Both wait for a wake word and answer aloud. Every conversation also appears as a chat in the **Voice** folder.

{{< shot name="assistants" alt="The Assistants tab with a laptop and a phone, their status and recent commands" >}}

## Connect one

1. Press {{< keys "g a" >}} and choose **Register**.
2. Pick laptop or phone.
3. Copy the token into the assistant. It is shown once.

## What you can say

- *Set a timer for ten minutes.*
- *Note: ask Theo about the spare gateway.*
- *Play my latest article.*
- *What's on this afternoon?* This one needs full access, see below.

You can move a conversation: start on the laptop and say *continue here* to the phone.

## Who may ask what

By default a spoken conversation can only chat, take notes and play audio. For full access to your notes and meetings, the laptop asks your phone, and you approve there with your fingerprint or face. The access ends after 30 minutes at most.

## Your own wake word

The assistants can share short recordings of the moments they woke up, rightly or wrongly. The Linux program trains a better wake word from them. Sharing clips is off until you allow it.

## Install them

The assistants are separate programs and are not part of the server: [set up Linux]({{< relref "assistant-linux" >}}), [set up Android]({{< relref "assistant-android" >}}).
