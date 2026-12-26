+++
title = "Dead drops"
description = "Share one thing as a read-only link with a password and an end date."
source = "docs/SHARING.md"
commit = "65a2805"
off = "Switch it on with `sharing.enabled` and set your public address in **Settings → Sharing**."
+++

You can share a chat, a note or file, a saved article or a meeting transcript.

## Create a link

1. Right-click the thing and choose **Share…**.
2. Check the preview. It shows exactly what the other person will get.
3. Choose when it expires, whether it follows later changes, and whether it closes after a number of opens.
4. Press **Create link**. Copy the link and the password now; they are shown once.

{{< shot name="share-dialog" alt="The share dialog with expiry, password and a preview of the content" >}}

Send the link and the password in different ways, for example one by mail and one by phone.

{{< shot name="drop-public" alt="What the other person sees: a plain page with the shared chat" caption="What the other person sees after entering the password." >}}

## What is left out

- **Chats**: the notes and tools Pawn used, archived messages, side chats
- **Notes**: properties, comments and linked notes
- **Articles**: your own notes, tags and goals
- **Meetings**: the recording, items and annotations; you can hide names too

## Close it again

{{< keys "g x" >}} lists every link with who opened it and when. **Revoke** closes one, and **Burn all** closes all of them. Deleting or moving the original closes its links as well.

{{< shot name="dead-drops" alt="The list of dead drops with opens, expiry and revoke buttons" >}}

{{< note "limit" >}}Whoever has the link and the password can copy what they see. Pawn itself never creates a link.{{< /note >}}
