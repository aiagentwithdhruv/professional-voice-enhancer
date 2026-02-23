# 🚀 Start Here - Quick Setup

## Step 1: Set Your OpenAI API Key

Run this command in your terminal:

```bash
export OPENAI_API_KEY="sk-your-api-key-here"
```

## Step 2: Start the Server

```bash
cd "/Users/apple/Documents/Agentic Ai Hub/Calud_Code/n8n/voice"
python3 simple_server.py
```

## Step 3: Open in Browser

Open: **http://localhost:5000**

## Step 4: Upload Your Audio

Drag and drop your audio file, then click "Enhance Audio"

---

## Save API Key Permanently (Optional)

To avoid typing the API key every time, add it to your shell profile:

```bash
# Check if .zshrc exists
ls -la ~/.zshrc

# If it exists, add the API key
echo 'export OPENAI_API_KEY="sk-your-api-key-here"' >> ~/.zshrc

# Reload your shell
source ~/.zshrc
```

If you get "permission denied", try:
```bash
touch ~/.zshrc
chmod 644 ~/.zshrc
# Then try the echo command again
```

---

## Troubleshooting

**"IndentationError"** - ✅ Fixed! The server file is now corrected.

**"command not found: #"** - Don't copy the `#` comments, just the commands.

**Server won't start** - Make sure you're in the voice directory:
```bash
cd "/Users/apple/Documents/Agentic Ai Hub/Calud_Code/n8n/voice"
```

---

## Ready to Go!

The indentation error is fixed. Just run:

```bash
export OPENAI_API_KEY="sk-your-api-key-here"
python3 simple_server.py
```

Then open http://localhost:5000 🎉
