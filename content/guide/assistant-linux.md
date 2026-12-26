+++
title = "Assistant for Linux"
description = "Install the assistant on a Linux desktop or laptop and connect it to your server."
repo = "pawnai-assistant"
source = "README.md docs/BROWSE.md pawn-assistant.example.yaml"
commit = "53d02e2"
+++

What it can do is on [its own page]({{< relref "/assistant/linux" >}}). This page gets it running.

## You need

- Linux with PipeWire or PulseAudio, and a microphone.
- `git`, `make`, Node.js and [uv](https://docs.astral.sh/uv/). uv fetches the right Python (3.11) by itself.
- `mpv`, if you want music, articles and radio.
- About 2.5 GB of disk space for the speech models.
- A running Pawn server for conversations, recordings and your library.

## Install

Two projects have to sit next to each other:

```bash
git clone https://github.com/codref/pawnai-assistant
git clone https://github.com/codref/pawn-queue
cd pawnai-assistant
make setup config models
```

The first run compiles a few parts and takes a while.

## Tell it who you are

Open `pawn-assistant.yaml` and change these lines:

```yaml
audio:
  device: null            # find a working microphone by itself
wake:
  model: hey_jarvis       # until you have trained your own
languages:
  allowed: [en, it]
commands:
  pawn:
    server_url: http://your-server:8000
    token: "your API token"
```

Then start it:

```bash
make up
```

The window opens and an icon appears in the tray. Say *hey Jarvis*, wait for the beep, and ask *what time is it?*

## Register it with Pawn

In the portal press {{< keys "g a" >}}, choose **Register**, then **Laptop**, and run the command it shows. Now Pawn can speak on this computer, play your library here and continue conversations from your phone.

## Try these

- *Set a timer for ten minutes.*
- *Note: ask Theo about the spare gateway.*
- *Let's start a conversation.*
- *Play my latest article.*
- *Continue here*, after talking to the phone.

You can type all of them into the window as well.

## Record a meeting

Enter your server's storage under **Settings → Recorder** first; without it, recordings stay on the laptop. Then press **REC**, or say *start recording* and later *stop recording*. During a recording:

- *Take a screenshot* adds a picture of the screen.
- *Add a note* or the note field keeps a remark at that moment.
- Pawn doesn't speak and the wake word is off, so use the window or the hotkey to stop.

## Keys

| Key | Does |
|---|---|
| {{< keys "S" >}} | Settings |
| {{< keys "M" >}} | Modules: switch abilities on and off |
| {{< keys "P" >}} | Pause the wake word |
| {{< keys "D" >}} | Microphone level and other readings |
| {{< keys "Esc" >}} | Stop it talking, or close the top window |

The desktop app adds {{< keys "Super+Alt+R" >}} to record, {{< keys "Super+Alt+P" >}} to show the window and {{< keys "Super+Alt+W" >}} to pause the wake word. On Wayland your desktop may need these set up by hand.

## Lend it your browser

{{< note "off" >}}Pawn can't use your browser until you allow it here.{{< /note >}}

1. Install OpenCode Browse: its command-line tool and its browser extension.
2. Press {{< keys "M" >}} and switch on **Lend my browser to Pawn**.
3. In a chat, ask Pawn to *open example.com in my browser*.

Every click and every text it wants to type shows a question with **Allow**, **Allow on this site** and **Deny**. No answer means no. Sites under `deny_hosts` are never opened.

## When it doesn't hear you

- `pawn-assistant probe` finds a microphone that works. Speak while it runs.
- `pawn-assistant monitor` shows the level. The bar should move when you talk.
- Still silent? Your sound card may be set to output only. Choose a profile with an input, such as *Analog Stereo Duplex*, in the sound settings.
