+++
title = "Pulses"
description = "Have Pawn watch a page and tell you when it matters."
source = "docs/BROWSE.md"
commit = "65a2805"
off = "They need Pawn's own browser: run `pawn-server browser setup` and set `browse.server.enabled`."
+++

A pulse visits a page on a schedule, compares it with last time and alerts you when your condition is met.

{{< shot name="pulses" alt="A pulse with its list of entries, new ones marked, and a small chart per run" >}}

## Start one

Ask in a chat:

> Tell me when a story about soil sensors on Hacker News passes 200 points.

Pawn finds the data, writes the steps, tries them and shows you a card. Nothing runs on a schedule until you press **Approve**.

## When it alerts

| Condition | You hear about |
|---|---|
| New | Entries that weren't there before |
| Changed | New entries and changed ones |
| Rule | Entries that match a rule, such as a price under 200 |
| Judgement | Entries a language model says fit your description |

Alerts go to the inbox and the chat where you made the pulse. **Keep** and **Drop** teach a judgement pulse what you meant.

## Change it

Say it in the pulse's chat: *only above 400 points*, *check every two hours*, *pause it*. Each change shows a card with **Undo**.

{{< keys "g u" >}} lists all pulses with everything they collected, their history and who receives them. A pulse can also report to other chats or to a board.

## If the page changes

Pawn repairs a broken reading by itself, within the same site, and tells you. After three failures in a row it pauses the pulse. If the site wants a login, you get an inbox item with a **Log in** button.

{{< note >}}Checking a page costs no language model use, except for judgement pulses and repairs.{{< /note >}}
