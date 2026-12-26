+++
title = "Test it"
description = "Score whole conversations before and after you change something."
source = "docs/evaluate.md"
commit = "3b4b31f"
+++

One good answer proves little. `sallm eval` plays 14 small conversations through the real agent and checks the replies: memory, corrections, unknown answers, tools, skills, Italian and code.

```bash
sallm eval --model ollama_chat/gemma4:e4b-it-qat --repeat 3 --out before.json
```

Change the model, a budget or an instruction, and compare:

```bash
sallm eval --model ollama_chat/gemma4:e4b-it-qat --repeat 3 --out after.json --compare before.json
```

Each conversation runs in a temporary folder. Your own sessions aren't touched.

## Read the result

| Line | Tells you |
|---|---|
| answers fully right | how often every check passed |
| said 'not known' although told | it had heard the fact and denied it |
| invented an answer | it was never told, and made something up |
| source was in the prompt | if not, the memory search missed it; if yes, the model misread it |

Models don't answer the same way twice. Use `--repeat 3` or more, and ignore small differences. Answers are checked by looking for words, so read the failed ones yourself.

## Does it last?

```bash
sallm eval --model ollama_chat/gemma4:e4b-it-qat --long 150
```

This plays one conversation of 150 turns, full of door codes that look alike and sometimes change. In a healthy setup, the size of the prompt and the time per turn stay about the same to the end.

## Your own questions

Put one file per conversation in a folder:

```json
{
  "id": "moved-meeting",
  "turns": [
    {"user": "The review is on Monday."},
    {"user": "The review moved to Thursday."},
    {"user": "When is the review?", "expect": {"contains": ["Thursday"]}},
    {"user": "Who runs it?", "expect": {"unknown": true}}
  ]
}
```

```bash
sallm eval --model ollama_chat/gemma4:e4b-it-qat --scenarios my-scenarios/
```

This tests the whole agent. To improve its instructions, see [Tune a small model]({{< relref "tuning" >}}).
