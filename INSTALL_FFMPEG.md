# 🎵 Install ffmpeg for Professional Audio Enhancement

## Why ffmpeg?

The proper audio enhancement tool uses **ffmpeg** - a professional-grade audio/video processing tool that actually:
- ✅ Reduces background noise
- ✅ Removes breathing sounds
- ✅ Enhances voice clarity
- ✅ Maintains audio quality (doesn't just compress)

## Installation on macOS

### Option 1: Using Homebrew (Recommended)

```bash
# Install Homebrew if you don't have it
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install ffmpeg
brew install ffmpeg
```

### Option 2: Using MacPorts

```bash
sudo port install ffmpeg
```

### Option 3: Download Binary

Download from: https://evermeet.cx/ffmpeg/

## Verify Installation

After installing, verify it works:

```bash
ffmpeg -version
```

You should see version information.

## Usage

Once ffmpeg is installed, the enhancement tool will automatically use it:

```bash
python3 enhance_proper.py your_audio.mp3
```

Or use the web interface - it will automatically use the proper enhancement!

## What ffmpeg Does

The enhancement process includes:

1. **High-pass filter** - Removes low-frequency noise (rumble, wind)
2. **Low-pass filter** - Removes high-frequency noise (hiss, static)
3. **Noise reduction** - Advanced FFT-based noise reduction
4. **Breathing removal** - Reduces frequencies where breathing is prominent
5. **Normalization** - Balances audio levels without clipping
6. **Compression** - Evens out volume for consistent sound
7. **Clarity boost** - Slight high-frequency boost for voice clarity

This is **real audio enhancement**, not just file compression!
