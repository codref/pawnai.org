+++
title = "Pawn's browser"
description = "Watch the browser on your server and sign it in to sites."
source = "docs/BROWSE.md"
commit = "65a2805"
off = "It needs `pawn-server browser setup` and `browse.server.enabled`."
+++

Pawn's browser runs on the server, without a screen. The Browser tab ({{< keys "g b" >}}) shows it live and passes on your mouse and keyboard.

{{< shot name="browser-tab" alt="The Browser tab showing a web page open in the server's browser" >}}

## Sign in to a site

1. Open the Browser tab, or press **Log in** on the inbox item that asked for it.
2. Go to the site and sign in as usual.

From then on, research, pulses and workflows can use that login. Pawn never sees your password. The browser keeps the login on your server.

{{< note "care" >}}Sign in only to accounts Pawn may use. A separate account with few rights is a good idea.{{< /note >}}

The live view stops after five minutes without input. One person can use it at a time.
