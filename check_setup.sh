#!/bin/bash
# Check if audio enhancement setup is ready

echo "🔍 Checking Audio Enhancement Setup..."
echo ""

# Check ffmpeg
echo -n "ffmpeg: "
if command -v ffmpeg &> /dev/null; then
    VERSION=$(ffmpeg -version 2>&1 | head -n 1)
    echo "✅ Installed - $VERSION"
    FFMPEG_OK=true
else
    echo "❌ Not installed"
    echo "   Install with: brew install ffmpeg"
    FFMPEG_OK=false
fi

# Check Python
echo -n "Python 3: "
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo "✅ $PYTHON_VERSION"
else
    echo "❌ Not found"
    exit 1
fi

# Check pydub
echo -n "pydub: "
if python3 -c "import pydub" 2>/dev/null; then
    echo "✅ Installed"
else
    echo "⚠️  Not installed (optional, for fallback)"
fi

echo ""
echo "=" * 60

if [ "$FFMPEG_OK" = true ]; then
    echo "✅ Setup complete! You can use professional audio enhancement."
    echo ""
    echo "Usage:"
    echo "  python3 enhance_proper.py your_audio.mp3"
    echo "  python3 simple_server.py  # Web interface"
else
    echo "⚠️  Install ffmpeg for professional audio enhancement:"
    echo "   brew install ffmpeg"
    echo ""
    echo "The system will fall back to basic enhancement without ffmpeg."
fi
