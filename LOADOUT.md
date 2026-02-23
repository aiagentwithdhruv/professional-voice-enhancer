---
name: voice-enhancement-tool
version: 1.0.0
description: Professional audio enhancement — noise reduction, breathing removal, voice clarity, web UI
author: AiwithDhruv
license: MIT
tier: free
last_verified: 2026-02-23
refresh_cadence: on-change
dependencies: []
platforms: [claude-code]
---

# Voice Enhancement Tool — Agent Loadout

> Professional-grade audio processing tool. Multi-stage noise reduction (70%), breathing removal, bass enhancement, voice clarity optimization. Web UI + CLI. Optional OpenAI Whisper integration.

---

## What's Included

| File | Type | Purpose |
|------|------|---------|
| `README.md` | Context | Features, setup, usage guide |
| `QUICK_START.md` | Runbook | Fast setup |
| `SETUP.md` | Runbook | Full installation |
| `enhance_openai.py` | Code | Best quality (recommended) |
| `enhance_advanced.py` | Code | Advanced with voice boost |
| `simple_server.py` | Code | Web UI (localhost:5000) |

---

## Quick Reference

```bash
# CLI usage
python3 enhance_openai.py your_audio.mp3

# Web UI
python3 simple_server.py  # → http://localhost:5000

# With OpenAI API (optional)
OPENAI_API_KEY="sk-..." python3 enhance_openai.py audio.mp3 --use-openai
```

**Output:** 320k bitrate, 48kHz, broadcast quality
**Requires:** Python 3.7+, ffmpeg (`brew install ffmpeg`)

---

## Self-Update Rules

| Event | Update |
|-------|--------|
| New enhancement script added | Update README |
| Dependencies changed | Update SETUP.md |

---

## Changelog

### v1.0.0 (2026-02-23)
- Initial loadout from existing tool
