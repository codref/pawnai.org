+++
title = "SALLM"
description = "An open-source agent library made for small local models: short prompts, a memory with sources, tools as plain commands, and a receipt for every turn."
social = "sallm"
+++

{{< drow dg="dialects" >}}
## It understands the accent

Small models were each taught their own way to call a tool, and they mix them up. SALLM reads them all, runs the command, and writes a clean version into the history. That way the model learns from a correct example, not from its own mistake.
{{< /drow >}}

{{< drow dg="cache" flip="true" >}}
## Nothing is read twice without need

A model server can skip text it has just read, but only if the prompt starts the same way. So SALLM puts everything that changes at the end. Old turns are dropped in blocks, not one by one, which keeps the start the same for longer.
{{< /drow >}}

{{< drow dg="skills" >}}
## One thing at a time

A large toolbox confuses a small model. With skills it only sees the tools of the current task. A quick side question goes on top of the stack, and afterwards the agent returns to what it was doing.
{{< /drow >}}

## Memory that can say where it got that

After each answer the agent notes new facts, and every fact must name the message it came from. A fact without a valid source is thrown away. Tell it that the meeting has moved, and the new day replaces the old one. You can list what it knows, correct a line or make it forget. Your original words are kept, and the search index can be rebuilt from them.

## A receipt, every time

What was in the prompt? Which facts were looked up? How many old messages were left out? Each turn answers these questions with numbers. When an answer is wrong, you can see whether the model was wrong or simply never saw the fact.

## You keep the last word

Let your program look at every command before it runs: allow it, refuse it with a reason, or run a safer one instead. Watch the answer as it is written, set a time limit, or stop the agent in the middle of a sentence. If only a small part fails, such as the memory search, you still get the answer and a note about what went wrong.

## Brakes included

Small models can get stuck. A call that failed twice is refused the third time, with the reason. A soft limit tells the model to wrap up, and at the hard limit it must explain in plain words what is done and what isn't. If thinking uses up the whole answer, SALLM asks once more without it.

## Proof before promises

`sallm eval` plays whole conversations through the agent and checks the answers: is an old fact still known, was a correction understood, did it make something up? Run it before and after you change a model or a setting, and compare.

## Taught by a bigger model

Write down a few test questions. A larger model rewrites the instructions until your small model passes, and the result is one file you can read. After that, the large model isn't needed any more.

{{< dg "tune" >}}
