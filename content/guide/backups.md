+++
title = "Backups"
description = "One file that can rebuild your Pawn."
source = "docs/BACKUP.md"
commit = "65a2805"
off = "Set a time and folder under **Settings → Backup** and switch it on."
+++

A backup contains the database, notes, recordings and Pawn's memory of your chats. Each one is complete.

{{< shot name="backups" alt="The Backups page with the last good backup, its size and a list of earlier ones" >}}

## Make one now

Press **Back up now** on **Settings → Backups**, or run:

```bash
pawn-server backup run
```

Add `--dry-run` to see the size first. Recordings usually take the most space.

## Keep them safe

- Pawn keeps the last seven and deletes older ones. You can change the number.
- Set up a second location so that a copy leaves the machine.
- The configuration file is left out because it contains your tokens. Add it with `--include-secrets`, or keep a copy elsewhere.

## Restore

```bash
pawn-server backup verify FILE
pawn-server backup restore FILE --confirm
```

`verify` checks every part of the file. Pawn won't restore over a database that already has data, or while the server is running.

{{< note "tip" >}}Try a restore on a spare machine once, before you need it.{{< /note >}}
