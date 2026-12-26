+++
title = "Who goes first"
description = "Give each program a class, so that you never wait for a background job."
source = "README.md"
commit = "84314e0"
+++

SALLAMA sorts every request into one of four classes. The higher class goes first when requests wait for a model or for memory.

| Class | Meant for |
|---|---|
| `speech` | live audio, which cannot wait |
| `interactive` | you, looking at the screen |
| `helper` | small tasks that support a chat |
| `batch` | indexing, night jobs, anything that has time |

Requests without a rule are `interactive`. A request that is already running is not interrupted.

## Make a rule

```bash
sallama priority add --client night-indexer batch
```

```bash
sallama priority add --user-agent 'litellm*' interactive
```

You can match the program's name (`--client`), its address (`--addr`), its user agent or the model. A `*` stands for anything. The first rule that matches wins, and rules about the program come before rules about the model.

To give one model a class, whoever asks:

```bash
sallama priority set --model qwen3-embedding:0.6b batch
```

`sallama priority` lists the rules, and `sallama priority rm 2` removes the second one.

{{< shot name="sallama-config" alt="The Config page with scheduler settings and three priority rules" caption="The same rules in the console. On this page a adds one and x removes one." >}}

## One request only

A program can set the class itself with the `X-Sallama-Priority` header. The header wins over all rules.

## Check that it works

Open **Requests** in the [console]({{< relref "console" >}}). **PRIO** shows each request's class and **WAIT** how long it waited.
