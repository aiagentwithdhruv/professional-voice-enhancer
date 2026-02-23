# 🚀 Quick Start with OpenAI API

## Your API Key is Set!

Your OpenAI API key has been configured. Here's how to use it:

## Option 1: Web Interface (Easiest)

```bash
cd "/Users/apple/Documents/Agentic Ai Hub/Calud_Code/n8n/voice"

# Set your API key
export OPENAI_API_KEY="sk-your-api-key-here"

# Start server
python3 simple_server.py
```

Then open: **http://localhost:5000**

Upload your audio file and it will use professional enhancement with OpenAI!

## Option 2: Command Line

```bash
cd "/Users/apple/Documents/Agentic Ai Hub/Calud_Code/n8n/voice"

# Set API key
export OPENAI_API_KEY="sk-your-api-key-here"

# Enhance your audio
python3 enhance_openai.py your_audio.mp3 --use-openai
```

## Option 3: Save API Key Permanently

To avoid typing the API key every time, add it to your shell profile:

```bash
# Add to ~/.zshrc (for zsh) or ~/.bash_profile (for bash)
echo 'export OPENAI_API_KEY="sk-your-api-key-here"' >> ~/.zshrc

# Reload your shell
source ~/.zshrc
```

## What You Get

✅ **Professional-grade enhancement** - Like Adobe Voice Enhancer  
✅ **Multi-stage noise reduction** - 70% default  
✅ **Broadcast-quality output** - 320k bitrate, 48kHz  
✅ **OpenAI integration** - Uses Whisper API for analysis  
✅ **Bass enhancement** - Professional bass boost  
✅ **Voice clarity** - Optimized EQ curve  

## Security Note

⚠️ **Important**: Your API key is sensitive. Don't share it or commit it to git.

The `.env.example` file shows the format, but never commit your actual `.env` file with the real key.

## Test It Now!

1. Set the API key (see above)
2. Start the server: `python3 simple_server.py`
3. Open: http://localhost:5000
4. Upload your audio file
5. Get professional-quality enhanced audio! 🎉
