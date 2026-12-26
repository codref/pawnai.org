+++
title = "Assistant for Android"
description = "Connect the Android assistant to your server, and decide what it may do."
repo = "pawnai-assistant-android"
source = "README.md"
commit = "b33286f"
+++

What it can do is on [its own page]({{< relref "/assistant/android" >}}). This page covers installing and setting it up.

## You need

- Android 13 or newer, best with 8 GB of memory.
- A Pawn server that the phone can reach, at home or through a VPN.
- A computer with the Android SDK to build the app.

{{< note "limit" >}}There is no ready-made download yet. The [source code](https://github.com/codref/pawnai-assistant-android) is public, but the recorder uses a small library that isn't published, so for now you can read the code but not build all of it.{{< /note >}}

## Build and install

With everything in place and the phone connected by USB:

```bash
make
```

This builds the app, installs it and opens it. Allow the microphone when it asks.

## Connect it

1. In the app, open **Settings → Pawn server** and enter the address and the API token.
2. Open **Settings → Phone bridge** and tap **Register phone**. The phone gets a key of its own, which you can revoke in the portal.
3. For messages, timers and approvals that reach the phone on their own, install the free ntfy app and tap **Connect push**.

## Start talking

- **Tap the orb** and speak. Hold it to end the conversation, or tap twice to hear the last answer again.
- **Assistant gesture:** make Pawn the phone's assistant, then long-press the power button.
- **Quick settings:** add the Pawn tile. It works from the lock screen too.
- **Hands-free:** switch it on and say *hey Pawn*. It costs some battery.
- **Headset:** press its button to talk or interrupt. Hold it to stop.

Swipe left and right for the chat and the player.

## Try these

- *Set a pasta timer for ten minutes.*
- *Note: call Anna about the quote.*
- *Let's talk.*
- *I parked here*, and later *where did I park?*
- *Play my latest article*, then *skip forward 30 seconds*.
- *What are you sharing?*

## Record

Enter your server's storage under **Settings → Recording** first. Then tap **REC**, or say *start recording as weekly sync*. *Add a note: …* keeps a remark, *stop recording* ends it. Your recordings are listed under **Takes**.

## Unlock and approve

Say *unlock full access* to let Pawn use your notes and meetings for a few minutes. It asks for your fingerprint, face or screen lock.

To answer the laptop's requests too, switch on **Share with pawn-server** and **Approve other assistants** under **Settings → Phone bridge**, and connect ntfy as above. Then say *unlock with the phone* to the laptop, and confirm here within a minute.

## What it may share

{{< note "off" >}}Calls, messages, notifications, location and battery. Each has its own switch under **Settings → Phone bridge**.{{< /note >}}

Switching one off deletes what the server had stored from it. **Forget server data** removes the phone and everything it sent.
