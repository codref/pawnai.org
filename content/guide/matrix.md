+++
title = "Matrix"
description = "Chat with Pawn from any Matrix app, and get alerts there."
source = "docs/MATRIX_BOT.md"
commit = "65a2805"
off = "Set up a bot account and switch on `matrix_bot.enabled` in the configuration file."
+++

Matrix is an open chat network with apps for every phone and computer. Pawn joins as a bot with the same abilities as in the portal.

{{< diagram-flow "You write in a Matrix app" "Your homeserver delivers it" "Pawn works on your server" "The answer replaces “Working…”" >}}

## Use it

- **In a direct chat**, just write.
- **In a group room**, start with `!pawn`.
- `/reset` starts over. `/stats` shows the state of the conversation.
- Send a picture if your background model can see images.

While Pawn works, its message shows what it is doing. The same message then becomes the answer.

## Alerts and triage

Give Pawn a room for notifications, and it tells you there when something can't wait. You can answer right away, for example `check a1b2c3d4` or `useful p3a1`.

## Set it up

```yaml
matrix_bot:
  enabled: true
  homeserver_url: https://matrix.example.com
  user_id: "@pawn:example.com"
  user_token: "…"
  inviters: ["@you:example.com"]
```

Encrypted rooms work. Keep the same device name and storage folder, or your apps will ask you to verify the bot again.
