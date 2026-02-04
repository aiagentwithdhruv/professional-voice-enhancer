#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [ -f "$SCRIPT_DIR/.env" ]; then
  # shellcheck disable=SC1090
  source "$SCRIPT_DIR/.env"
fi

if [ -z "${OPENAI_API_KEY:-}" ]; then
  echo "OPENAI_API_KEY is not set. Edit .env and paste your key." >&2
  exit 1
fi

VOICE="${OPENAI_TTS_VOICE:-nova}"
MODEL="${OPENAI_TTS_MODEL:-gpt-4o-mini-tts}"
TEXT="${*:-}"

if [ -z "$TEXT" ]; then
  echo "Usage: ./speak.sh \"Hello Dhruv, I'm Angelina.\"" >&2
  exit 1
fi

OUT_FILE="$SCRIPT_DIR/angelina-tts.mp3"

curl -sS https://api.openai.com/v1/audio/speech \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"model\":\"$MODEL\",\"voice\":\"$VOICE\",\"input\":\"$TEXT\",\"format\":\"mp3\"}" \
  --output "$OUT_FILE"

# Play audio on macOS
if command -v afplay >/dev/null 2>&1; then
  afplay "$OUT_FILE"
else
  echo "Saved: $OUT_FILE"
fi
