+++
title = "SALLM and other agent libraries"
headline = "A specialist among generalists"
description = "The well-known agent libraries work with almost any model, local ones included. SALLM starts from the other end: what does a small model need to do the job well?"
checked = "25 December 2026"
social = "sallm"
icon = "heart"
+++

All of these libraries can talk to a model on your own machine. The difference is what they do for it by default. A large cloud model copes with a long prompt, twenty tools and a strict format. A small one often doesn't, and then somebody has to keep the prompt short, choose the tools and repair the calls.

{{< versus >}}
| | Pydantic AI | LangChain and LangGraph | smolagents | OpenAI Agents SDK | SALLM |
|---|---|---|---|---|---|
| Made for | Typed, validated Python agents | Agents as graphs, with many integrations | Agents that act by writing Python | Several agents working together, OpenAI models first | One long conversation with a small local model |
| Local models | Yes, with their own Ollama class | Yes, through integrations | Yes: Transformers, Ollama and others | Yes, through compatible servers or beta adapters | The default |
| A tool is | A Python function with checked arguments | A Python function | A Python function, called from code or JSON | A Python function | Any command-line program |
| Broken tool calls | Checked and sent back; an add-on repairs broken JSON | Add-ons for errors and retries | The error goes back to the model | Not compared | Six styles read and rewritten cleanly |
| Long conversations | Add-ons that trim, clear or summarise | An add-on that summarises | Steps stay in memory; your code can edit them | Saved sessions, limited by number of items or compacted by OpenAI | A fixed budget every turn; older facts are looked up |
| Long-term memory | An add-on: a notebook the model writes and searches | A store that your tools read and write | Not found in the pages we read | Saved conversation history | Built in: facts with sources, searched by meaning, replaced when you correct them |
{{< /versus >}}

"Add-on" means that it is part of the project, but you switch it on yourself. That is a reasonable design: with a large model you may not need it.

## When another library is the better choice

- **You need answers in an exact format.** Pydantic AI checks every result against your types. With a local Ollama server it can even make the model stick to the format while it writes. SALLM returns text.
- **Your process has many steps, or people must approve some.** LangGraph saves the state at every step and can wait days for a person. SALLM can ask before each tool call, but only while your program is running.
- **The work is mostly calculating and combining data.** With smolagents the model writes code, which suits that well. Run it in a sandbox, as its documentation says.
- **You use OpenAI's models.** Their SDK hands work from agent to agent and has voice support.
- **You need ready-made connections.** All four have far more of them, and far more users.

## What SALLM doesn't do

- No typed results and no built-in MCP support.
- No sandbox. Tools run as programs with your rights. You decide which ones exist, and your program can check every call.
- More model calls per turn. The agent collects facts after it answers, and with several skills it first chooses one. This is the price of a short prompt.

## When SALLM is the better choice

- The model has to run **on your own machine**, and it is a small one.
- One conversation goes on for **hours or weeks** and must survive a restart.
- You want to **see what the model saw** when an answer goes wrong.
- Your tools already exist as **commands**.

{{< note "tip" >}}Not sure? Take ten questions from your own work and try two libraries with the same model. That tells you more than any table, ours included.{{< /note >}}

## Sources

- Pydantic AI 2.84: [Ollama](https://pydantic.dev/docs/ai/models/ollama/), [compaction](https://pydantic.dev/docs/ai/harness/compaction/), [memory](https://pydantic.dev/docs/ai/harness/memory/), [repairing arguments](https://pydantic.dev/docs/ai/harness/repair-tool-arguments/)
- LangChain 1.7 and LangGraph 1.3: [persistence](https://docs.langchain.com/oss/python/langgraph/persistence), [long-term memory](https://docs.langchain.com/oss/python/langchain/long-term-memory), [middleware](https://docs.langchain.com/oss/python/langchain/middleware/built-in)
- smolagents 1.26: [overview](https://huggingface.co/docs/smolagents/index), [memory](https://huggingface.co/docs/smolagents/tutorials/memory), [source and safety notes](https://github.com/huggingface/smolagents)
- OpenAI Agents SDK 0.30: [overview](https://openai.github.io/openai-agents-python/), [sessions](https://openai.github.io/openai-agents-python/sessions/), [models](https://openai.github.io/openai-agents-python/models/)
- SALLM: its source code and changelog
