+++
title = "Notes and encryption"
headline = "Notes that stay yours"
description = "Write in plain Markdown that saves as you type. Lock a note, and it is encrypted in your browser before the server ever sees it."
card = "Plain Markdown that saves itself, and notes only you can read."
icon = "notes"
weight = 100
guide = ["notes", "encrypted-notes", "annotations"]
[hero]
name = "note-editor"
alt = "A note open for editing with its properties above the text"
caption = "No save button. The mark at the top says when the server has it."
+++

{{< row shot="encrypted-note" alt="A locked note asking for its passphrase" >}}
## Locked before it leaves your browser

Encrypted notes are locked on your side. The server stores something it can't read, and Pawn can't read it either.
{{< /row >}}

{{< row shot="vault" flip="true" alt="The vault with folders and notes" >}}
## Files, not a silo

Notes are plain Markdown files with folders and tags. Open them in Obsidian or any editor, on the same storage.
{{< /row >}}

## Good to know

- Pawn changes notes outside its own folder only if the note says it may.
- A lost passphrase can't be recovered.
- If the connection drops, your text waits in the browser and is sent later.
