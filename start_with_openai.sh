#!/bin/bash
# Start Audio Enhancement Server with OpenAI API

cd "$(dirname "$0")"

# Load API key from .env if it exists
if [ -f .env ]; then
    export $(cat .env | grep -v '^#' | xargs)
fi

# Check if API key is set
if [ -z "$OPENAI_API_KEY" ]; then
    echo "⚠️  Warning: OPENAI_API_KEY not set"
    echo "   Set it with: export OPENAI_API_KEY='sk-...'"
    echo "   Or create a .env file with: OPENAI_API_KEY=sk-..."
    echo ""
    echo "   The server will still work, but without OpenAI features."
    echo ""
fi

echo "🎵 Starting Professional Audio Enhancement Server..."
echo ""

# Check if enhance_openai.py exists
if [ ! -f "enhance_openai.py" ]; then
    echo "❌ Error: enhance_openai.py not found"
    exit 1
fi

# Start the server
python3 simple_server.py
