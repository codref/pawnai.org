+++
title = "Running it"
headline = "You run the machine"
description = "Pick the models, see what each one is used for, back everything up and connect other programs through a standard API."
card = "Models, costs, schedules, backups and an API you control."
icon = "server"
weight = 150
guide = ["models", "analytics", "backups", "schedules", "api"]
[hero]
name = "analytics"
alt = "Usage over 30 days with a chart per day and a table of models"
caption = "What Pawn used in a month, by model and purpose."
+++

{{< row shot="settings" alt="The settings with a search box" >}}
## Settings you can search

Change models, voices, times and limits in the browser. Each field says where its value comes from, and one press takes it back.
{{< /row >}}

{{< row shot="storage-health" flip="true" alt="A list of health checks and sizes" >}}
## It tells you when it is unwell

One page checks the database, storage, disk space and background work, and says what needs attention.
{{< /row >}}

{{< row shot="backups" alt="The Backups page with recent backups" >}}
## One file to rebuild it all

A backup contains everything, and Pawn checks every part of it. Keep a copy on another machine.
{{< /row >}}

{{< row shot="schedules" flip="true" alt="What runs next and what ran" >}}
## Work that starts itself

Ask for a summary every Friday at four. Pawn proposes the schedule and you approve it.
{{< /row >}}

## Good to know

- It runs on Linux with PostgreSQL and S3-compatible storage. A graphics card makes speech and local models much faster.
- It is made for one person. Everybody with the token sees everything.
- The models can come from [SALLAMA]({{< relref "/sallama" >}}), our own local model server, or from any other server that speaks the OpenAI format.
- Other programs can use it through an [OpenAI-compatible API]({{< relref "/guide/api" >}}), and you can chat through [Matrix]({{< relref "/guide/matrix" >}}).
