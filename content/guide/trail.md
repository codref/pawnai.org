+++
title = "Trail"
description = "Find a page again when you only remember what it was about."
source = "docs/BROWSER_COMPANION.md"
commit = "65a2805"
+++

Trail is your browsing history, kept on your own server and searchable by meaning. It needs the [browser companion]({{< relref "companion" >}}).

{{< shot name="trail" alt="The Trail: visited pages by day with the time spent on each" >}}

## Find a page

Open it with {{< keys "g h" >}} and type what you remember. Or ask in a chat: *What was that page about battery ageing I read last week?*

## What it records

- The address, title, time and how long you had the page in front of you
- The readable text of pages you looked at for more than 20 seconds

It never records private windows, Pawn itself, or sites on the never-record list. Banks, mail, sign-in pages and password managers are on that list from the start. You can add your own.

## Pause and forget

- **Recording** in the side panel pauses this browser.
- **Forget…** removes the last hour or one site. Each day has **Forget day**.
- **Settings → Browser history** switches it off completely, sets how long pages are kept and holds the never-record list.

{{< note "care" >}}Trail starts recording as soon as the companion is connected. Switch it off first if you don't want it.{{< /note >}}
