+++
title = "Notes"
description = "Write in plain Markdown that saves itself."
source = "docs/PORTAL.md"
commit = "65a2805"
+++

Press {{< keys "g e" >}}, or {{< keys "Ctrl Alt N" >}} while you are typing somewhere else. A new note opens, and the file is created when you start writing.

{{< shot name="note-editor" alt="A note open for editing with its properties above the text and a synced mark" >}}

## Saving

There is no save button. Text is kept in your browser as you type and sent to the server a moment later. The mark at the top says where you stand:

- **synced**: the server has it
- **syncing**: on its way
- **local only**: the server can't be reached; Pawn keeps trying
- **conflict**: the file changed somewhere else; you choose which version to keep, or keep both

**Revert** returns to the text from when you started editing.

## Name, folder and tags

- Click the name in the header to rename the note.
- **Save to** above the vault shows where new notes go. Click a folder to change it.
- Tags are saved in the note itself.

## Which notes can Pawn change?

Pawn writes freely in its own folder. It changes a note anywhere else only if that note says `pawn: editable` at the top. The same rule applies to editing from the portal; other notes show **read-only**.

## Use them elsewhere

Notes are plain Markdown files. If you use Obsidian with a sync plugin on the same storage, both show the same notes.
