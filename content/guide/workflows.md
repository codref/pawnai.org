+++
title = "Browser workflows"
description = "Record a routine on a web page once, then let Pawn repeat it."
source = "docs/SKILLS.md"
commit = "65a2805"
+++

A workflow repeats one job on one website, such as filling in a form or posting an update. You show Pawn the job, and it writes the steps down.

{{< diagram-flow "Show it once" "Mark the areas" "Dry run" "Approve" "Pawn repeats it" >}}

## Record one

1. Open **Settings → Skills** and press **Watch me** next to **Workflows**.
2. Choose the browser: Pawn's own, or yours if you lent it.
3. Do the job once, then press **Done**.
4. Click the areas Pawn asks for: the box to type in, the button that sends, the place where the answer appears.
5. Press **Dry run**. It opens the page and checks the areas without sending anything.
6. Press **Save & approve**. **Make it a skill** gives it a slash word.

## Sending waits for you

When a workflow would send something, a card shows exactly what, with **Send** and **Don't send**. You can switch a workflow to send without asking. An unanswered request lapses after a day.

## Its limits

- It can touch only the areas you marked, on the sites you listed.
- Any change to the steps needs a new approval.
- If the page asks for a login, it stops. Use the [Browser tab]({{< relref "browser-tab" >}}) to sign in.
