+++
title = "Memory"
description = "What the agent remembers, how it finds it again, and how to teach it something."
source = "docs/how-the-agent-works.md"
commit = "3b4b31f"
+++

{{< dg "turn" >}}

## Three kinds

| | Kept in | Purpose |
|---|---|---|
| Every message | SQLite | the truth; never rewritten |
| Facts | SQLite | short notes the agent makes, each with its source |
| Search index | LanceDB | finds both by meaning; can be rebuilt |

Everything is in the folder of your `state_path`. Copy that folder to make a backup, and keep it out of git.

## Teach it something

`remember` reads a text and stores what it means. The text itself doesn't take up room in the conversation.

```python
from sallm import Agent

agent = Agent(
    model="ollama_chat/gemma4:e4b-it-qat",
    tools={},
    state_path=".sallm/state.db",
    session_id="ops",
)

info = agent.remember(
    "docker login\nssh deploy@203.0.113.10\n",
    source="shell history",
)
print(info["fact_texts"])
print(agent.ask("Which server did I log in to with ssh?")["answer"])
```

This works well for logs, command history and notes. Up to 64,000 characters are read per call, in parts of 8,000. `info["skipped_chars"]` says how much was left over. A small model can miss a detail; `index_raw=True` makes the original text searchable too.

## When something changes

Say "the port is 9090, not 8080", and the new fact replaces the old one. The old one stays in the file but is no longer looked up. This takes one or two short extra model calls. `Agent(replace_corrected=False)` turns it off.

## Look, correct, forget

```python
from sallm import Agent

with Agent(
    model="ollama_chat/gemma4:e4b-it-qat",
    tools={},
    state_path=".sallm/state.db",
    session_id="facts",
) as agent:
    agent.ask("My badge number is 5519.")
    for fact in agent.memories():
        print(fact.id, fact.text)
    for fact in agent.memories():
        agent.correct_memory(fact.id, "The badge number is 5520.")
    print(agent.ask("What is my badge number?")["answer"])
```

| | Does |
|---|---|
| `memories()` | lists the facts |
| `correct_memory(id, text)` | replaces one |
| `forget_memory(id)` | removes it; `erase_messages=True` also blanks the messages it came from |
| `export_memory()` | returns everything as plain data |
| `sessions()`, `delete_session(id)` | lists and deletes conversations |

In `sallm chat` the same is `/facts`, `/correct` and `/forget`. In the terminal, `sallm sessions --state-path .sallm/state.db` lists the conversations.

`agent.clear()` deletes everything in the current session.

{{< note "care" >}}Forgetting is not a secure wipe. The files on disk, and any traces you recorded, can still contain the old text.{{< /note >}}

## Share it between conversations

Normally a session knows only its own facts. Give several the same name, and they share them:

```python
agent = Agent(
    model="ollama_chat/gemma4:e4b-it-qat",
    tools={},
    state_path=".sallm/state.db",
    session_id="friday",
    shared_memory="nora",
)
```

Use one name per person. Whatever is told under a name can be repeated to anybody who uses it.

## Better search

```python
from sallm import Agent, RetrievalConfig

agent = Agent(
    model="ollama_chat/gemma4:e4b-it-qat",
    tools={},
    state_path=".sallm/state.db",
    session_id="search",
    retrieval=RetrievalConfig(search_mode="hybrid", use_rewrite=True),
)
```

| Setting | Try it when |
|---|---|
| `search_mode="hybrid"` | names, codes and rare words are missed; it adds a word search |
| `use_rewrite=True` | questions like "and the other one?" find nothing |
| `use_hyde=True` | questions and notes use different words; costs one more model call |
| `memory_gate=False` | you want short questions stored too; normally they only get in the way |

## Faster answers

Collecting facts takes a moment after each answer. With `extract_mode="queue"` the answer comes first:

```python
agent = Agent(
    model="ollama_chat/gemma4:e4b-it-qat",
    tools={},
    state_path=".sallm/state.db",
    session_id="fast",
    extract_mode="queue",
)
print(agent.ask("The spare key is under the blue pot.")["answer"])
```

The facts are then collected at the start of the next turn, or when you call `agent.drain_extracts()`. Your own words are searchable at once, in both modes.

{{< note "limit" >}}Finding the right fact makes a correct answer likely, not certain.{{< /note >}}
