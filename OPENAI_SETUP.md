# 🎵 Professional Audio Enhancement with OpenAI API

## Setup OpenAI API Key

### Option 1: Environment Variable (Recommended)
```bash
export OPENAI_API_KEY="sk-your-api-key-here"
```

### Option 2: In .env file
Create a `.env` file in the `voice` directory:
```bash
OPENAI_API_KEY=sk-your-api-key-here
```

### Option 3: Command Line
```bash
python3 enhance_openai.py audio.mp3 --openai-key sk-your-api-key-here --use-openai
```

## Usage

### With OpenAI API
```bash
# Set API key first
export OPENAI_API_KEY="sk-..."

# Then use the professional enhancement
python3 enhance_openai.py your_audio.mp3 --use-openai
```

### Without OpenAI API (Still Professional Quality)
```bash
python3 enhance_openai.py your_audio.mp3
```

The enhancement works great even without OpenAI API - it uses professional-grade ffmpeg filters.

## Web Interface

The web interface automatically uses the professional enhancement:

```bash
# Set API key
export OPENAI_API_KEY="sk-..."

# Start server
python3 simple_server.py
```

Then open: http://localhost:5000

If you have OPENAI_API_KEY set, it will automatically use OpenAI features.

## What Makes It Professional?

### Advanced Processing:
- ✅ **Multi-stage noise reduction** - Multiple filters for better results
- ✅ **Professional EQ curve** - Optimized for voice frequencies
- ✅ **Broadcast-standard loudness** - Industry-standard normalization
- ✅ **Multi-band compression** - Like professional audio software
- ✅ **Higher quality encoding** - 320k bitrate, 48kHz sample rate
- ✅ **Bass enhancement** - Professional bass boost
- ✅ **Voice clarity** - Multiple frequency boosts for presence

### OpenAI Integration:
- Uses OpenAI Whisper API for audio analysis
- Can help with transcription and understanding audio characteristics
- Note: OpenAI doesn't directly enhance audio, but our processing is professional-grade

## Comparison

| Feature | Basic | Advanced | Professional (OpenAI) |
|---------|-------|----------|---------------------|
| Noise Reduction | Basic | Good | Excellent (Multi-stage) |
| Quality | 192k | 256k | 320k |
| Sample Rate | 44.1kHz | 44.1kHz | 48kHz |
| EQ Processing | Basic | Good | Professional Curve |
| Compression | Simple | Good | Multi-band |
| Loudness | Basic | Good | Broadcast Standard |

## Tips

1. **For best results**: Use the professional version (enhance_openai.py)
2. **OpenAI API**: Optional but can help with analysis
3. **Noise level**: Adjust with `--noise 0.8` for very noisy audio
4. **Quality**: Professional version uses highest quality settings

## Get OpenAI API Key

1. Go to: https://platform.openai.com/api-keys
2. Sign up or log in
3. Create a new API key
4. Copy the key (starts with `sk-`)
5. Set it as environment variable or use `--openai-key`

---

**The professional version provides broadcast-quality enhancement similar to Adobe Voice Enhancer!** 🎉
