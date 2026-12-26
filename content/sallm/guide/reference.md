+++
title = "Reference and limits"
description = "The settings you will use most, the commands, and what the library cannot do."
source = "docs/agent-instructions.md"
commit = "3b4b31f"
+++

## Agent settings

| Setting | Default | Meaning |
|---|---|---|
| `model` | a small Gemma 4 | the chat model |
| `api_base` | `http://localhost:11434` | the model server |
| `api_key`, `extra_headers` | none | for servers that ask for them |
| `state_path` | none | the memory file; always set it |
| `session_id` | `default` | which conversation |
| `tools`, `skills` | none | what it can do, and when |
| `system` | none | extra instructions of your own |
| `max_steps`, `soft_max_steps` | 5, none | tool steps per turn |
| `retrieval` | search by meaning | [memory search]({{< relref "memory" >}}) |
| `extract_mode` | `waterfall` | `queue` answers first and notes facts later |
| `think` | the model decides | [thinking]({{< relref "models" >}}) |
| `profile`, `compiled_profile` | Gemma 4 values | [budgets]({{< relref "receipt" >}}) and [tuned instructions]({{< relref "tuning" >}}) |
| `vector_store` | LanceDB | your own search index |
| `before_tool`, `on_event`, `turn_timeout` | none | [approve, watch and limit]({{< relref "control" >}}) a turn |
| `shared_memory` | none | a name under which sessions [share facts]({{< relref "memory" >}}) |
| `tool_output_chars` | about the prompt budget | longest tool result; `0` for no limit |
| `on_usage` | none | [counts]({{< relref "watching" >}}) every model call |

## Methods

| Method | Does |
|---|---|
| `ask(text)` | one turn |
| `remember(text, source=…)` | store what a text means |
| `remember_many([…])` | the same for several texts |
| `memories()`, `correct_memory()`, `forget_memory()` | [manage facts]({{< relref "memory" >}}) |
| `cancel()` | stop the running turn, from another thread |
| `clear()` | delete the session |
| `close()` | finish; or use `with Agent(...) as agent:` |

## Commands

| Command | Does |
|---|---|
| `sallm chat` | talk to an agent in the terminal |
| `sallm doctor` | check the setup and say how to fix it |
| `sallm sessions` | list, export or delete conversations |
| `sallm eval` | [score whole conversations]({{< relref "testing" >}}) |
| `sallm optimize` | [tune instructions]({{< relref "tuning" >}}) |

## With SALLAMA

On a server in your own network, SALLM sends the conversation's id, so SALLAMA can keep that conversation ready. It also asks how large the context is. Addresses on the internet get neither, unless you set `send_session_id` or `fit_window` yourself.

## Pictures

If the model can see, write `@photo.png` in your question. The agent describes the picture once and can find it again later.

## Limits

- One turn at a time per agent. A second `ask()` meanwhile is an error.
- Text answers only; no checked formats.
- No sandbox for tools. See [Safety]({{< relref "tools" >}}).
- Extra model calls per turn: one for facts, one for the choice of skill if you have several, and one or two more when a fact changes.
- The built-in instructions are in English. The agent answers in other languages, but small models do so less reliably.
- It is version 0.2 and still changes. Fix the version in your project.

## If something is wrong

| Problem | Try |
|---|---|
| Anything about the setup | `sallm doctor` |
| Connection refused | is the server running, and is it on port 11434? |
| Memory never finds anything | is the embedding model installed, and its [address]({{< relref "models" >}}) right? A failed search doesn't stop the turn, so look at `result["warnings"]` |
| Empty answers with tools | `native_run_tool` in [Choose a model]({{< relref "models" >}}) |
| It calls tools for a greeting | fewer tools per [skill]({{< relref "skills" >}}) |
| It stops too early | a higher `max_steps` |

Code and issues are on [GitHub](https://github.com/codref/sallm-agent).
