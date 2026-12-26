+++
title = "Thunderbird"
description = "Collect emails and pictures into a note."
source = "docs/THUNDERBIRD_CAPTURE.md"
commit = "65a2805"
+++

An add-on for Thunderbird 128 or later opens a small window beside your mail.

{{< diagram-flow "Pick messages" "Order them in the tray" "Choose a note" "Save" >}}

1. Open the window with the Pawn button.
2. Press **Add displayed message** or **Add selected messages**. You can also right-click a selection or a picture attachment.
3. Put the pieces in order and remove what you don't need.
4. Press **Save**.

Each email arrives with subject, sender, date and text. Quoted replies are trimmed.

{{< note "limit" >}}Very long emails are cut at 20,000 characters. Pictures over 4 MB and other attachments are left out. There is no chat in the add-on.{{< /note >}}
