+++
title = "Research"
description = "Send Pawn to read the web and get a brief with its sources."
source = "docs/BROWSE.md"
commit = "65a2805"
off = "It needs Pawn's own browser: run `pawn-server browser setup` and set `browse.server.enabled`."
+++

Type a question or a link after `/research`:

```text
/research Which soil moisture sensors work below 3 volts?
```

Pawn works in the background, so you can carry on. It opens up to 12 pages in its own browser and writes a brief: a summary, key points with numbered sources, open questions and the list of pages.

{{< shot name="research-brief" alt="A research brief with key points, numbered sources and the list of pages opened" >}}

The brief is a note under **Reads**. The section **Pages opened** comes from the browser's own log, so you can check that each source was really read.

## Read a page together

In a normal chat you can simply say *open this page and tell me what changed*. Pawn opens pages read-only unless the job needs clicks. It is told never to buy, book, send or delete anything you didn't ask for.

{{< note "care" >}}A brief is written by a language model. Check the sources before you rely on it.{{< /note >}}
