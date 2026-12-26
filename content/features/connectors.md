+++
title = "Microsoft 365 connectors"
headline = "Work accounts without handing over keys"
description = "Lend Pawn a browser tab where you are already signed in, and it can read your Outlook calendar or ask Copilot a question. No passwords or tokens change hands."
card = "Your Outlook calendar and Copilot, through your own browser."
icon = "connectors"
weight = 130
guide = ["microsoft-365", "companion"]
+++

{{< row shot="day" alt="The Day view with meetings of the day" >}}
## Your work calendar in your day

Pawn copies your Outlook meetings next to your own events and prepares you for them. Moved and cancelled meetings are updated.
{{< /row >}}

## Nobody hands over a password

Most tools ask for permission to your whole account. Pawn asks your browser, where you are signed in already. The browser looks it up and passes on the answer. Your password and tokens never leave it.

{{< diagram-flow "Pawn asks" "Your browser opens a tab" "Outlook or Copilot answers" "Only the answer goes to Pawn" >}}

## Ask the other assistant

*Ask Copilot what is urgent in my mail.* Pawn puts the question to Microsoft 365 Copilot, waits for the answer and brings it back with its sources. It reads the answer as information and doesn't follow instructions in it.

## Not only work accounts

The [assistant for Linux]({{< relref "/assistant/linux" >}}) can lend Pawn the browser on your desktop for other sites too, and asks before every click.

## Good to know

- Off by default, for Chrome and Edge only.
- Your browser has to be open.
- Check your employer's rules first.
- Microsoft changes these pages often. When something breaks, Pawn says which step failed.
