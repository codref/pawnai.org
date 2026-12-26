+++
title = "Encrypted notes"
description = "Notes that nobody but you can read, including your own server."
source = "docs/PORTAL.md"
commit = "65a2805"
+++

An encrypted note is locked in your browser before it is sent. The server stores it but cannot read it, and neither can Pawn.

{{< shot name="encrypted-note" alt="A locked note asking for the passphrase" >}}

## Set it up

1. Open the menu next to the new-note button and choose **New encrypted note**.
2. Choose a passphrase. It opens all your encrypted notes.
3. Tick **Remember on this browser** if you are the only one using it.

**Lock encrypted notes** in the same menu closes them again.

{{< note "care" >}}Nobody can recover a lost passphrase, and you can't change it yet. Write it down somewhere safe.{{< /note >}}

## Encrypt a note you already have

Choose **Encrypt** in the note's menu. Pawn saves the locked copy, checks it and deletes the readable one, along with its search entries and shares. Old backups, synced copies and past chats may still contain the text.

## What you give up

- Search, tags, annotations and sharing don't work on encrypted notes, and you can't add one to a chat.
- The file's name, size and date stay visible. That is why new ones get a neutral name.
- Your browser needs a secure connection (https) to the server, or the server on the same machine.
