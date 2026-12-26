+++
title = "Browser companion"
description = "Notes, questions and saving on any web page, in Chrome, Edge and Firefox."
source = "docs/BROWSER_COMPANION.md"
commit = "65a2805"
+++

Pawn Companion is a browser extension. Select text on a page and a small bar appears.

{{< shot name="companion-bar" alt="Selected text on a web page with the Pawn bar: note, task, ask, library and clip" >}}

| Key | Does |
|---|---|
| {{< keys "N" >}} | Highlight and write a note |
| {{< keys "T" >}} | Add a check to your day, with a link back to the page |
| {{< keys "A" >}} | Ask Pawn about it in a new chat |
| {{< keys "L" >}} | Save the page to the Library |
| {{< keys "C" >}} | Clip part of the page as a picture |

Your highlights are there again the next time you open the page.

## The side panel

The toolbar button opens a panel with this page's notes, your recent notes and your [Trail]({{< relref "trail" >}}).

{{< shot name="companion-rail" alt="The companion's side panel with notes on the current page" >}}

## Install

1. In the portal, open **Settings → Browser extension** and download the version for your browser.
2. Unzip it. In Chrome or Edge, open the extensions page, switch on **Developer mode** and choose **Load unpacked**.
3. Open the side panel and enter your server's address and token.

The same settings page tells you when a newer version is ready.

{{< note "limit" >}}Firefox removes the extension when it closes, because it is loaded as a temporary add-on.{{< /note >}}
