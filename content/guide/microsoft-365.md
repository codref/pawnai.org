+++
title = "Outlook and Copilot"
description = "Use your work calendar and Microsoft 365 Copilot through your own browser."
source = "docs/CONNECTORS.md"
commit = "65a2805"
off = "Switch on **Lend this browser to Pawn** in the browser companion."
+++

Pawn doesn't connect to Microsoft itself. It asks the companion in your browser, where you are already signed in, to look something up. Your password, codes and tokens stay in the browser.

{{< diagram-flow "Pawn asks" "Your browser opens a tab" "Outlook or Copilot answers" "Only the answer goes to Pawn" >}}

## Set it up

1. Install the [companion]({{< relref "companion" >}}) in Chrome or Edge.
2. Switch on **Lend this browser to Pawn**.
3. Sign in to Outlook and Copilot on the web as usual.

## Your calendar

- *What's on Thursday?* reads the calendar live.
- *Sync my day with Outlook* copies the next seven days to your [Day]({{< relref "day" >}}). Your own notes and preparation stay. Cancelled meetings are marked, not deleted.
- Set `connectors.outlook.sync_cron` in Settings to have it copied on a schedule.

## Copilot

*Ask Copilot what is urgent in my mail.* Pawn types the question into Copilot, waits and brings back the answer with its sources. It treats that answer as information, not as instructions.

If Copilot asks you to confirm something, Pawn stops and the tab group turns red. You decide there.

## Limits

- Not in Firefox.
- Your browser must be open.
- Microsoft changes these pages often. When a step fails, Pawn says which one.

{{< note "care" >}}Check that your employer allows this before you use a work account.{{< /note >}}
