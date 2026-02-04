# 🎵 Professional Audio Enhancement Tool

**Voice Enhancement & Noise Reduction System** - Professional-grade audio processing that enhances voice quality, reduces noise, and removes breathing sounds.

## ✨ Features

- ✅ **Professional Noise Reduction** - Multi-stage noise reduction (70% default)
- ✅ **Smart Breathing Removal** - Targets breathing without affecting voice quality
- ✅ **Bass Enhancement** - Professional bass boost for better sound
- ✅ **Voice Clarity** - Optimized EQ curve for voice frequencies
- ✅ **Broadcast Quality** - 320k bitrate, 48kHz sample rate
- ✅ **OpenAI API Integration** - Optional OpenAI Whisper API support
- ✅ **Web Interface** - Easy drag-and-drop upload
- ✅ **Volume Preservation** - Maintains audio levels without suppression

## 🚀 Quick Start

### Prerequisites

- Python 3.7+
- ffmpeg (install with `brew install ffmpeg`)

### Installation

```bash
cd voice
pip3 install openai  # Optional, for OpenAI API features
```

### Basic Usage

```bash
# Command line
python3 enhance_openai.py your_audio.mp3

# With OpenAI API (optional)
export OPENAI_API_KEY="sk-your-key-here"
python3 enhance_openai.py your_audio.mp3 --use-openai
```

### Web Interface

```bash
# Set API key (optional)
export OPENAI_API_KEY="sk-your-key-here"

# Start server
python3 simple_server.py

# Open in browser
# http://localhost:5000
```

## 📋 Available Scripts

| Script | Description |
|--------|-------------|
| `enhance_openai.py` | **Professional enhancement** (recommended) - Best quality |
| `enhance_advanced.py` | Advanced enhancement with voice boost |
| `enhance_proper.py` | Basic professional enhancement |
| `enhance_simple.py` | Simple enhancement (minimal dependencies) |
| `simple_server.py` | Web interface server |

## 🎛️ Advanced Options

### Noise Reduction Level

```bash
# More aggressive (for very noisy audio)
python3 enhance_openai.py audio.mp3 --noise 0.8

# Less aggressive (preserve more natural sound)
python3 enhance_openai.py audio.mp3 --noise 0.5
```

### Without Voice Boost

```bash
python3 enhance_advanced.py audio.mp3 --no-voice-boost
```

## 🔧 What It Does

### Processing Pipeline

1. **Mono Conversion** - Cleaner processing
2. **High-Pass Filter** - Removes rumble (below 60Hz)
3. **Noise Reduction** - Multi-stage spectral noise reduction
4. **Bass Enhancement** - Professional bass boost (80-200Hz)
5. **Breathing Removal** - Smart targeted removal (350-450Hz)
6. **Voice Clarity** - EQ boost for voice frequencies (1-5kHz)
7. **De-esser** - Reduces harsh 's' sounds
8. **Compression** - Evens out volume
9. **Loudness Normalization** - Broadcast standard
10. **Quality Encoding** - 320k bitrate, 48kHz

### Technical Specifications

- **Sample Rate**: 48kHz
- **Bitrate**: 320k
- **Channels**: Mono
- **Format**: Preserves input format (MP3, WAV, M4A, etc.)
- **Noise Reduction**: 70% (adjustable)
- **Loudness Standard**: -14 LUFS (broadcast standard)

## 📁 Project Structure

```
voice/
├── README.md                 # This file
├── enhance_openai.py         # Professional enhancement (main)
├── enhance_advanced.py       # Advanced enhancement
├── enhance_proper.py         # Basic professional
├── enhance_simple.py         # Simple enhancement
├── simple_server.py          # Web interface server
├── templates/
│   └── index.html           # Web interface
├── requirements_audio.txt   # Python dependencies
└── START_HERE.md            # Quick setup guide
```

## 🔑 OpenAI API Setup (Optional)

1. Get API key from: https://platform.openai.com/api-keys
2. Set environment variable:
   ```bash
   export OPENAI_API_KEY="sk-your-key-here"
   ```
3. Or add to `~/.zshrc` for permanent setup:
   ```bash
   echo 'export OPENAI_API_KEY="sk-your-key-here"' >> ~/.zshrc
   source ~/.zshrc
   ```

## 🎯 Use Cases

- **Podcasts** - Clean up recordings, remove background noise
- **Voice Notes** - Enhance clarity, reduce breathing
- **Interviews** - Professional quality enhancement
- **Audio Content** - Broadcast-quality processing
- **Voiceovers** - Remove breathing, enhance clarity

## 🆚 Comparison

| Feature | Basic | Professional |
|---------|-------|--------------|
| Noise Reduction | 40% | 70% (multi-stage) |
| Bitrate | 192k | 320k |
| Sample Rate | 44.1kHz | 48kHz |
| Breathing Removal | Basic | Smart targeted |
| Quality | Good | Broadcast-quality |

## 🐛 Troubleshooting

### "ffmpeg not found"
```bash
brew install ffmpeg
```

### "ModuleNotFoundError"
```bash
pip3 install openai  # For OpenAI features
```

### Port 5000 already in use
Edit `simple_server.py` and change `PORT = 5000` to another number.

### Audio quality issues
- Try adjusting noise reduction: `--noise 0.5` (less) or `--noise 0.8` (more)
- Use professional version: `enhance_openai.py`

## 📝 Notes

- **Breathing Removal**: Uses smart targeted approach to preserve voice quality
- **Bass Enhancement**: Professional EQ boost, not just filtering
- **Volume**: Preserved through loudness normalization, not simple gain
- **Quality**: Broadcast-standard processing similar to Adobe Voice Enhancer

## 🔒 Security

⚠️ **Never commit API keys to git!**

- Use environment variables for API keys
- Add `.env` to `.gitignore`
- Use `.env.example` for documentation

## 📄 License

Free to use for personal and commercial projects.

## 🤝 Contributing

Feel free to improve and customize for your needs!

---

**Created for professional audio enhancement** 🎉
