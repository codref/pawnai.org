+++
title = "Chatting with Pawn"
description = "Ask, attach, branch off and find your way back in long chats."
source = "docs/PORTAL.md"
commit = "65a2805"
+++

Press **New chat**, type and press {{< keys "Enter" >}}. While Pawn works you see what it is doing: reading a meeting, searching notes, opening a page.

{{< shot name="chat-answer" alt="A chat where Pawn answers from two meetings and links to the notes it used" >}}

{{< clip name="chat" alt="Asking a question in a new chat and getting an answer with links to its sources" caption="A recorded answer. The time Pawn spent thinking is cut." >}}

## Give it something to work with

- Drag a note from the vault onto the message box, or a file from your computer.
- Paste a picture, if your model can see images.
- Select text anywhere, right-click and choose **Ask about this**. That starts a side chat about the selection.

You don't need to attach meetings or notes that Pawn already has. Name them, and it looks them up.

## Follow the sources

Notes that Pawn read or wrote appear as links in the answer. The **Resources** strip above the chat lists the files it wrote. The small line under each answer names the model and the time.

## Branch off

- **Fork from here** copies the chat up to that message into a new one. Use it to try another direction.
- **Side chats** keep a tangent out of the main chat.

## Commands

Type `/` to see them all.

| Command | Does |
|---|---|
| `/idea` | Saves an idea |
| `/event` | Adds something to your day, for example `/event Coffee with Ines 2026-03-12T09:00` |
| `/research` | Reads the web in the background and writes a [brief]({{< relref "research" >}}) |
| `/goal` and `/park` | Add or pause a [goal]({{< relref "goals-and-ideas" >}}) |
| `/inbox` | Lists open items |
| `/model` | Shows or changes the background model |
| `/archive 30d` | Hides messages older than 30 days; `/unarchive` brings them back |
| `/me` | Shows what Pawn [knows about you]({{< relref "about-me" >}}) |
| `/remember` | Saves something about you, for example `/remember I don't eat fish` |
| `/reset` | Clears what Pawn remembers of this chat |

Your own [skills]({{< relref "skills" >}}) appear in the same list.

## Names and tags

Pawn names and tags a chat after the first answer. Change either one, and it leaves both alone from then on.

{{< note "limit" >}}On a very long task Pawn stops after a set number of steps. It tells you what is done and what is left. Answer *continue* to go on.{{< /note >}}
