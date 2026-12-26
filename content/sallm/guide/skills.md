+++
title = "Skills"
description = "Show the model only what it needs for the task at hand."
source = "docs/skills.md"
commit = "3b4b31f"
+++

A tool is something the agent can do. A skill is a way of working: a few instructions, and the tools that belong to them.

{{< dg "skills" >}}

## Add one

```python
from sallm import Agent, Skill, SkillRegistry
from sallm.tools import builtin_tools

math = Skill(
    name="math",
    description="Use when the user needs arithmetic.",
    prompt="Active skill: math.\nUse the calc tool, then answer with the number.",
    tools=("calc",),
)

agent = Agent(
    model="ollama_chat/gemma4:e4b-it-qat",
    tools=builtin_tools(("calc", "echo")),
    skills=SkillRegistry([math]),
    state_path=".sallm/state.db",
    session_id="skills",
)
print(agent.ask("Compute 2**10 with the calculator.")["stack"])
```

- `description` helps the agent **choose** the skill.
- `prompt` tells it how to **behave** once chosen.
- `tools` limits what it sees. Leave it out to show all tools.
- `max_steps` and `budget_overrides`, such as `{"retrieval_tokens": 1500}`, replace the agent's own limits while the skill is active.

The base skill, `converse`, is always there.

## How it chooses

As soon as you add a skill, a small call to the model decides before each answer: keep the current skill, put one on top, replace it, or go back. If that reply makes no sense, the skill stays as it is and the conversation continues. The smallest models don't switch every time they should.

## Choose for it

When your program knows better, for example because the user pressed a button:

```python
agent.ask("What is 12% of 340?", pin_skill="math")
```

## Advice

- Three clear skills beat ten similar ones.
- Two descriptions that could both fit will confuse a small model.
- Wrong choices? Collect examples and [tune the choice]({{< relref "tuning" >}}).
