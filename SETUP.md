image.png# 🎵 Audio Enhancement Setup Guide

## Quick Setup

### Step 1: Install Python Dependencies

You need to install the required packages. Try one of these methods:

#### Option A: Using pip (Recommended)
```bash
cd voice
pip3 install numpy soundfile noisereduce pydub librosa scipy
```

#### Option B: If you get permission errors, use --user flag
```bash
cd voice
pip3 install --user numpy soundfile noisereduce pydub librosa scipy
```

#### Option C: Using Python's module installer
```bash
cd voice
python3 -m pip install --user numpy soundfile noisereduce pydub librosa scipy
```

#### Option D: If all else fails, use sudo (macOS)
```bash
cd voice
sudo pip3 install numpy soundfile noisereduce pydub librosa scipy
```

### Step 2: Start the Server

Once dependencies are installed:

```bash
./start_server.sh
```

Or directly:
```bash
python3 simple_server.py
```

### Step 3: Open in Browser

Open: **http://localhost:5000**

## Troubleshooting

### "ModuleNotFoundError" 
- Dependencies aren't installed. Follow Step 1 above.

### "Permission denied" errors
- Try using `--user` flag or `sudo`
- Or install in a virtual environment:
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  pip install -r requirements_audio.txt
  ```

### Server won't start
- Check if port 5000 is already in use
- Try a different port by editing `simple_server.py` and changing `PORT = 5000` to another number

## Alternative: Command Line Only

If the web server doesn't work, you can use the command-line tool directly:

```bash
python3 enhance_audio.py your_audio.mp3
python3 enhance_audio.py input.wav -o output.wav
```

This doesn't require Flask, only the audio processing libraries.
