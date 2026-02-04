#!/bin/bash
# Start the Audio Enhancement Web Server

cd "$(dirname "$0")"

echo "🎵 Audio Enhancement Server"
echo ""

# Check if enhance_audio.py exists
if [ ! -f "enhance_audio.py" ]; then
    echo "❌ Error: enhance_audio.py not found"
    exit 1
fi

# Try simple server first (no dependencies), fallback to Flask if available
if [ -f "simple_server.py" ]; then
    echo "🚀 Starting simple server (no extra dependencies needed)..."
    echo ""
    python3 simple_server.py
elif python3 -c "import flask" 2>/dev/null; then
    echo "🚀 Starting Flask server..."
    echo ""
    python3 app.py
else
    echo "❌ Error: No server available. Please install dependencies:"
    echo "   pip3 install flask werkzeug"
    echo ""
    echo "Or use the command-line tool:"
    echo "   python3 enhance_audio.py your_audio.mp3"
    exit 1
fi
