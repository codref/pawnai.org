+++
title = "Pawn Assistant for Linux"
linkTitle = "Linux"
headline = "The one that sits at your desk"
description = "It waits in the tray, listens for one phrase, records your meetings and works in your browser when you allow it."
icon = "voice"
weight = 1
guide = "assistant-linux"
source = "https://github.com/codref/pawnai-assistant"
[hero]
name = "assistant-hud"
alt = "The assistant's window on Linux: a glowing orb in the centre, status along the top and a log of what was said, and a ten-minute timer running"
caption = "Two spoken commands. The purple lines show what it understood, and how fast."
+++

{{< clip name="assistant-orb" alt="The orb wakes, thinks and answers a question" caption="One question, from waking up to the answer." >}}

{{< row shot="assistant-conversation" alt="The orb speaking, with the question about today and the answer written beside it" >}}
## Say it, or type it

Set a timer, ask what is left to do, or talk something through. In a conversation the mic can stay open between answers, so you don't have to call it again each time.

Got something longer to say? *Let me tell you something* makes it listen without interrupting, until you're done.
{{< /row >}}

{{< row shot="assistant-recording" flip="true" alt="A running recording with its waveform, elapsed time and buttons for notes and screenshots" >}}
## A meeting in one sentence

*Start recording.* It takes the microphone, or the microphone and the other side of the call together. Add a note or a screenshot while people talk. It stays quiet meanwhile, so its voice never ends up in your meeting.

When you stop, your server writes the [transcript with names]({{< relref "/features/meetings" >}}).
{{< /row >}}

{{< row shot="assistant-browser" alt="A question on the screen: Pawn wants to fill in the search box on Wikipedia, with buttons to allow or deny it" >}}
## Lend it your browser

Some things live behind your login. Switch on **Lend my browser to Pawn**, and it can look them up in tabs of its own.

It asks before every click and every word it types. It can't touch your other tabs, never fills in a password, and you can ban sites such as your bank.
{{< /row >}}

{{< row shot="assistant-media" flip="true" alt="The player window with a retold article, its position and the volume" >}}
## Something in the background

*Play my latest article*, *play my music*, or name a radio station. The sound drops while you talk and comes back afterwards. Stop halfway, and it remembers the place.
{{< /row >}}

{{< row shot="assistant-pill" alt="A small bar with the orb, its state and a record button" >}}
## Small when you need the screen

Close the window and it stays in the tray. Shrink it to a small bar that floats above your work, or use the hotkeys to record and to pause the wake word.
{{< /row >}}

## Your own name for it

It comes with ready-made wake phrases such as *hey Jarvis*. To call it *hey Pawn*, or anything else, record yourself for a few minutes and let it train. Later it learns from the times it woke up by mistake.

## When the server is away

Speech and simple commands normally use the models on your server, which keeps the laptop light. If the server can't be reached, smaller models on the laptop take over.

## Good to know

- Made for Linux with PipeWire or PulseAudio. A normal laptop without a graphics card is enough.
- It understands Italian and English best.
- Interrupting it by voice needs echo cancellation, which you switch on in the settings.
- Lending the browser needs one more extension and is off by default.
