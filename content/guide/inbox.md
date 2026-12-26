+++
title = "Inbox"
description = "Decide quickly what to do with what comes out of your meetings."
source = "docs/COWORKER.md"
commit = "65a2805"
+++

After a meeting Pawn collects decisions, promises, open questions and blockers. The inbox shows the ones that need you. Open it with {{< keys "g i" >}}.

{{< shot name="inbox-board" alt="The inbox board with columns for incoming items, today, this week and people to watch" >}}

## The board

| Column | Holds |
|---|---|
| **Approvals** | Things Pawn wants to do and may not do alone |
| **Incoming** | One card per meeting with the items that need you |
| **Today** and **This week** | What you decided to check |
| **Watch** | What others promised that affects you |
| **Done today** | What you finished |

Drag a card to a column, or use the keys. Dragging a whole meeting moves all its items at once.

| Key | Meaning |
|---|---|
| {{< keys "1" >}} | Look at it today |
| {{< keys "2" >}} | Later this week |
| {{< keys "3" >}} | Watch it; it comes back |
| {{< keys "4" >}} | Done |
| {{< keys "5" >}} | Keep it for reference |
| {{< keys "m" >}} | Not important |
| {{< keys "z" >}} | Undo |

The list view has its own keys: {{< keys "j" >}} and {{< keys "k" >}} move, {{< keys "c" >}} puts an item on today's checks, {{< keys "e" >}} keeps it.

{{< clip name="inbox-triage" alt="Moving down the inbox list and deciding on items with single keys" caption="Filmed in the browser demo." >}}

## Where the rest goes

Items about other people that don't touch you go to the **ledger**, where you can still find them. When a day brings too much, the weaker items are kept below the fold.

**Doing nothing is fine.** An open question leaves after three days, a promise after a week. **Expired** lists them, and **Reopen** brings one back. If the topic comes up again, the new item says so.

## Turn an item into a task

**Task** opens a short chat about the item. Pawn asks what is missing, such as who and by when, then records it as a promise or decision it will follow up.

## It learns from you

What you keep and what you mark as not important teaches Pawn what to show you. It starts using that after about 30 decisions.
