#!/bin/bash
# Install dependencies for Audio Enhancement Tool

echo "📦 Installing Audio Enhancement Dependencies..."
echo ""

# Try different installation methods
echo "Method 1: Standard pip install..."
if pip3 install numpy soundfile noisereduce pydub librosa scipy 2>/dev/null; then
    echo "✅ Installation successful!"
    exit 0
fi

echo ""
echo "Method 2: Using --user flag..."
if pip3 install --user numpy soundfile noisereduce pydub librosa scipy 2>/dev/null; then
    echo "✅ Installation successful!"
    exit 0
fi

echo ""
echo "Method 3: Using python3 -m pip..."
if python3 -m pip install --user numpy soundfile noisereduce pydub librosa scipy 2>/dev/null; then
    echo "✅ Installation successful!"
    exit 0
fi

echo ""
echo "❌ Automatic installation failed. Please install manually:"
echo ""
echo "Try one of these commands:"
echo "  pip3 install numpy soundfile noisereduce pydub librosa scipy"
echo "  pip3 install --user numpy soundfile noisereduce pydub librosa scipy"
echo "  python3 -m pip install --user numpy soundfile noisereduce pydub librosa scipy"
echo "  sudo pip3 install numpy soundfile noisereduce pydub librosa scipy"
echo ""
echo "Or use a virtual environment:"
echo "  python3 -m venv venv"
echo "  source venv/bin/activate"
echo "  pip install -r requirements_audio.txt"
echo ""
