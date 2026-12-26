+++
title = "Schedules"
description = "Have Pawn do something every morning, every hour or once at a set time."
source = "docs/AGENT_SCHEDULER.md"
commit = "65a2805"
+++

Ask in a chat:

> Every Friday at four, summarise this week's meetings and list what I still owe people.

Pawn proposes the schedule, and it appears in your inbox under **Approvals**. It runs only after you approve it.

{{< shot name="schedules" alt="Scheduler activity with the next runs of the morning brief, night shift and a weekly summary" >}}

## Look after them

**Settings → Scheduler activity** shows what ran, what comes next and what failed. To pause or remove a schedule, use the command line on the server:

```bash
pawn-server schedules list
pawn-server schedules pause ID
pawn-server schedules cancel ID
```

## What runs anyway

The morning brief, the weekly review, the night shift and backups have their own times in Settings.

{{< note "limit" >}}The server has to be running at that time. Times use the time zone in your settings.{{< /note >}}
