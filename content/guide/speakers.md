+++
title = "Speakers"
description = "The people Pawn can recognise by voice: add samples, merge duplicates and remove them again."
source = "docs/SPEAKERS.md"
commit = "65a2805"
+++

The Speakers tab holds one entry per person, with the voice samples you approved. Open it from the header's ⋮ menu or press {{< keys "g p" >}}.

{{< shot name="speakers-gallery" alt="The Speakers tab with Priya selected: name, aliases, notes, one voice sample and three meetings" >}}

## How recognition works

Pawn splits a recording by voice, then compares each voice with your approved samples. It uses a name only when one person matches clearly better than everyone else. Otherwise the voice stays unnamed, and you decide.

Nothing is learned in the background. A sample is stored only when you press **Enroll** in a [meeting]({{< relref "sessions" >}}#name-a-voice), or when you answer a question about an unknown voice.

## When a voice keeps coming back

If the same unnamed voice turns up in several meetings, Pawn asks once in your [inbox]({{< relref "inbox" >}}): *This voice is in 6 sessions, closest to Tom (0.66). Who is it?*

- Right-click the item and choose **Listen** to hear the voice first.
- **Name it** names the voice in all those meetings and in later ones.
- **Don't ask again** leaves it unnamed.

## Look after the list

- **Play a sample** to check that it is the right person, and remove it with ✕ if it is not.
- **Add an alias** if people use a nickname.
- **Merge into…** joins two entries for the same person. The samples and meetings move to the one you keep.
- **Deactivate** hides someone who has left. Their old meetings keep the name.

{{< note "tip" >}}A few seconds of clear speech make a better sample than a minute with others talking over it. Two or three samples from different rooms help more than one long one.{{< /note >}}

{{< note "limit" >}}Very similar voices can still be mixed up. Correct the name in the meeting, and add another sample for the person Pawn missed.{{< /note >}}
