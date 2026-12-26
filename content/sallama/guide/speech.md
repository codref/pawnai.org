+++
title = "Speech"
description = "Transcribe recordings, tell speakers apart and give text a voice."
source = "README.md"
commit = "84314e0"
+++

{{< note "limit" >}}Speech models need a separate Python environment with the speech libraries. SALLAMA uses the one that comes with Pawn, or the one you name in `speech.python`. Without it, everything except speech works.{{< /note >}}

## Get the models

```bash
sallama pull stt/parakeet-tdt-0.6b-v3 tts/kokoro diarize/nemotron-3 voiceprint/titanet-large
```

| Model | Does |
|---|---|
| `stt/parakeet-tdt-0.6b-v3` | speech to text |
| `stt/whisper-large-v3`, `stt/whisper-medium` | speech to text |
| `stt/faster-whisper-small` (also `tiny`, `base`, `medium`) | short voice commands |
| `tts/kokoro` | text to speech |
| `tts/xtts-v2` | text to speech with cloned voices |
| `diarize/nemotron-3`, `diarize/sortformer-4spk`, `diarize/pyannote-community-1` | who spoke when |
| `voiceprint/titanet-large` | recognise a voice |

## Recording to text

```bash
curl -s localhost:11434/v1/audio/transcriptions -F file=@talk.mp3 -F model=whisper-1 -F response_format=text
```

Other formats are `json`, `verbose_json`, `srt` and `vtt`; the last two are subtitles. Recordings of ten minutes or more are cut at silences, and the pieces run on every card with room.

## Who spoke when

```bash
curl -s localhost:11434/v1/audio/diarize -F file=@talk.mp3
```

## Text to voice

```bash
curl -s localhost:11434/v1/audio/speech -H 'content-type: application/json' -d '{"model":"tts-1","input":"Hello there","voice":"af_heart"}' -o hello.mp3
```

## Your own voice

XTTS can copy a voice from a recording. Its licence allows non-commercial use only, so you accept it in the [settings file]({{< relref "settings" >}}) first:

```yaml
speech:
  accept_licenses: [tts/xtts-v2]
```

```bash
curl -s localhost:11434/v1/audio/voices -F name=nora -F files=@nora.wav
```

Then ask for `"model": "tts/xtts-v2"` and `"voice": "nora"`.

{{< note "care" >}}Only clone a voice with its owner's consent.{{< /note >}}

## Card or processor?

SALLAMA decides from the length of the audio and the free memory, and falls back to the processor. To choose yourself, add `-H 'X-Sallama-Device: cpu'`. The answer carries the same header and says where it ran.
