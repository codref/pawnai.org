+++
title = "Usage and analytics"
description = "See which models Pawn uses, for what, and what it costs."
source = "docs/PORTAL.md"
commit = "65a2805"
+++

Open **Settings → Usage & analytics** and choose 24 hours, 7, 30 or 90 days.

{{< shot name="analytics" alt="Usage over 30 days: totals, a bar chart per day and a table of models" >}}

- The tiles at the top compare with the period before.
- **Tokens over time** shows how much text each model read and wrote.
- **Where the tokens go** splits it by purpose: your chats, meetings, the night shift and so on.
- **Tool calls** shows what Pawn did and how often it failed.

Click a row to see the single calls behind it.

## Costs

Costs appear when you give a model a price per million tokens in the configuration file. Local models count as zero.

## What is stored

Pawn stores counts, times and names of tools, on your server, for a year. The texts themselves are not in there. You can shorten the time or switch it off in Settings.
