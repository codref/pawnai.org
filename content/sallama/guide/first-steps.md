+++
title = "First steps"
description = "Install the server, get a model and ask it something."
source = "README.md"
commit = "84314e0"
+++

## What you need

- Linux and at least one NVIDIA graphics card with its driver
- Python 3.12 or newer and [uv](https://docs.astral.sh/uv/)
- the SALLAMA source folder
- an engine. SALLAMA runs its models with `llama-server`, and copies it from an Ollama installation, so install Ollama first. It doesn't have to be running.

## Install

In the SALLAMA folder:

```bash
uv sync --extra ui
```

```bash
uv run sallama engine install
```

The second command makes SALLAMA's own copy of the engine. Updating or removing Ollama later doesn't affect it.

## Get a model and start

```bash
uv run sallama pull gemma4:e4b-it-qat
```

```bash
uv run sallama serve --port 11435
```

Port 11435 lets you try SALLAMA next to Ollama, which uses 11434. In a second terminal, ask something:

```bash
curl -s localhost:11435/api/chat -d '{"model":"gemma4:e4b-it-qat","stream":false,"messages":[{"role":"user","content":"Say hello in one line"}]}'
```

The first answer takes longer, because the model has to load.

{{< note "tip" >}}The other pages write `sallama` for short. Use `uv run sallama` inside the folder, or put `.venv/bin` on your path.{{< /note >}}

## Take over from Ollama

1. Bring your models along. On a btrfs disk this takes no extra space.

   ```bash
   sudo .venv/bin/sallama import-ollama
   ```

2. Stop Ollama, so its address becomes free.

   ```bash
   sudo systemctl disable --now ollama
   ```

3. Install SALLAMA as a service. The file expects the folder at `~/projects/sallama`; change the path in it if yours is elsewhere.

   ```bash
   mkdir -p ~/.config/systemd/user && cp deploy/sallama.service ~/.config/systemd/user/ && systemctl --user daemon-reload && systemctl --user enable --now sallama
   ```

SALLAMA now answers on port 11434, and your programs need no change.

**To go back**, stop SALLAMA and start Ollama again:

```bash
systemctl --user disable --now sallama && sudo systemctl enable --now ollama
```

## Look inside

```bash
sallama top
```

This opens the [console]({{< relref "console" >}}).
