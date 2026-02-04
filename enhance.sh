#!/bin/bash
# Quick audio enhancement script

# Check if file is provided
if [ -z "$1" ]; then
    echo "🎙️  Audio Enhancement Tool"
    echo ""
    echo "Usage: ./enhance.sh <audio_file> [output_file]"
    echo ""
    echo "Examples:"
    echo "  ./enhance.sh audio.mp3"
    echo "  ./enhance.sh audio.wav cleaned.wav"
    echo ""
    exit 1
fi

INPUT_FILE="$1"
OUTPUT_FILE="$2"

# Check if Python script exists
if [ ! -f "enhance_audio.py" ]; then
    echo "❌ Error: enhance_audio.py not found"
    exit 1
fi

# Install dependencies if needed
if ! python3 -c "import noisereduce" 2>/dev/null; then
    echo "📦 Installing dependencies..."
    pip3 install -r requirements_audio.txt -q
fi

# Run enhancement
if [ -z "$OUTPUT_FILE" ]; then
    python3 enhance_audio.py "$INPUT_FILE"
else
    python3 enhance_audio.py "$INPUT_FILE" -o "$OUTPUT_FILE"
fi
