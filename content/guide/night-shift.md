+++
title = "Night shift and morning brief"
description = "What Pawn does overnight, and how to answer the questions it leaves you."
source = "docs/EMERGENCE.md"
commit = "65a2805"
off = "Switch it on with `emergence.enabled` in **Settings → Emergence**, then restart the server."
+++

Each night Pawn rereads what is new and compares it with what it already knows. In the morning you get one note.

{{< shot name="morning-brief" alt="The morning note with questions from the night first, then today's meetings and open items" >}}

## What it looks for

- Decisions whose reasons no longer hold
- Promises that are late, yours and other people's
- Statements that contradict each other
- Topics that keep coming up in different meetings
- Predictions whose date has passed
- Surprising connections between things said weeks apart

It also updates its notes on threads, decisions and people. They are ordinary notes in your vault, and anything you add to them stays.

## Answer the questions

The brief starts with three questions at most. Each has a short code. Answer in any chat:

| You type | What happens |
|---|---|
| `useful p3a1` | Pawn keeps following it |
| `wrong p3a1` | Pawn drops it and learns from it |
| `not now p3a1` | It comes back in three days |

{{< shot name="night-provocations" alt="A question from the night shift about a decision whose assumption looks broken" >}}

## Before a big decision

Open the decision's note and add `council: true` at the top. The next night five critics argue against it, and Pawn writes down how it could fail.

## Good to know

- The shift works within a limit you set: 400 model calls or five hours by default.
- On a local model it keeps your graphics card busy at night. On a paid model it costs money.
- It needs a few weeks of meetings and notes before it finds anything interesting.
