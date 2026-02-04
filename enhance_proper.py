#!/usr/bin/env python3
"""
Proper Audio Enhancement Tool
Actually reduces noise, removes breathing, and enhances voice quality
Uses ffmpeg for professional-grade audio processing
"""

import subprocess
import sys
import os
from pathlib import Path
import tempfile

def check_ffmpeg():
    """Check if ffmpeg is installed"""
    try:
        # Try common locations
        for ffmpeg_path in ['ffmpeg', '/opt/homebrew/bin/ffmpeg', '/usr/local/bin/ffmpeg']:
            try:
                subprocess.run([ffmpeg_path, '-version'], 
                              stdout=subprocess.DEVNULL, 
                              stderr=subprocess.DEVNULL, 
                              check=True,
                              timeout=5)
                return True, ffmpeg_path
            except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
                continue
        return False, None
    except Exception:
        return False, None

def install_ffmpeg_instructions():
    """Print instructions to install ffmpeg"""
    print("\n" + "="*60)
    print("❌ ffmpeg is not installed!")
    print("="*60)
    print("\n📦 To install ffmpeg on macOS:")
    print("   brew install ffmpeg")
    print("\n   Or download from: https://ffmpeg.org/download.html")
    print("="*60 + "\n")

def enhance_audio_ffmpeg(input_path, output_path=None, noise_reduction=0.3, remove_breathing=True):
    """
    Proper audio enhancement using ffmpeg filters
    
    Args:
        input_path: Input audio file
        output_path: Output file (optional)
        noise_reduction: Noise reduction strength (0.0-1.0, default 0.3)
        remove_breathing: Remove breathing sounds (default True)
    """
    ffmpeg_available, ffmpeg_path = check_ffmpeg()
    if not ffmpeg_available:
        install_ffmpeg_instructions()
        return None
    
    # Use the found ffmpeg path
    ffmpeg_cmd = ffmpeg_path or 'ffmpeg'
    
    print(f"🎵 Loading audio: {input_path}")
    
    # Generate output filename
    if output_path is None:
        input_file = Path(input_path)
        output_path = input_file.parent / f"{input_file.stem}_enhanced{input_file.suffix}"
    else:
        output_path = Path(output_path)
    
    print(f"🔧 Processing audio with professional filters...")
    print(f"   → Noise reduction: {noise_reduction*100:.0f}%")
    print(f"   → Remove breathing: {remove_breathing}")
    
    # Build ffmpeg filter chain
    filters = []
    
    # 1. High-pass filter to remove low-frequency noise (rumble, wind)
    filters.append("highpass=f=80")
    
    # 2. Low-pass filter to remove high-frequency noise (hiss, static)
    filters.append("lowpass=f=12000")
    
    # 3. Noise reduction using afftdn filter
    filters.append(f"afftdn=nr={noise_reduction*100:.0f}:nf=-25")
    
    # 4. Remove breathing sounds (reduce frequencies around 200-500Hz where breathing is prominent)
    if remove_breathing:
        filters.append("equalizer=f=300:width_type=h:width=200:g=-15")
        filters.append("equalizer=f=400:width_type=h:width=200:g=-10")
    
    # 5. Normalize audio (prevent clipping, balance levels)
    filters.append("loudnorm=I=-16:TP=-1.5:LRA=11")
    
    # 6. Compress dynamic range (even out volume)
    filters.append("acompressor=threshold=0.089:ratio=9:attack=200:release=1000")
    
    # 7. Slight high-frequency boost for clarity
    filters.append("equalizer=f=3000:width_type=h:width=1000:g=3")
    
    # Join all filters
    filter_complex = ",".join(filters)
    
    # Build ffmpeg command
    cmd = [
        ffmpeg_cmd,
        '-i', str(input_path),
        '-af', filter_complex,
        '-ar', '44100',  # Standard sample rate
        '-ac', '1',      # Mono (cleaner, smaller file)
        '-b:a', '192k',  # Good quality bitrate
        '-y',            # Overwrite output file
        str(output_path)
    ]
    
    try:
        print("   → Running ffmpeg processing...")
        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        if result.returncode != 0:
            print(f"❌ Error: ffmpeg failed")
            print(f"   {result.stderr}")
            return None
        
        if not output_path.exists():
            print(f"❌ Error: Output file was not created")
            return None
        
        # Get file sizes
        input_size = os.path.getsize(input_path) / (1024 * 1024)
        output_size = os.path.getsize(output_path) / (1024 * 1024)
        
        print(f"\n✅ Enhancement complete!")
        print(f"   Input:  {input_path} ({input_size:.2f} MB)")
        print(f"   Output: {output_path} ({output_size:.2f} MB)")
        print(f"   Quality: Enhanced with noise reduction and breathing removal")
        
        return str(output_path)
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return None

def enhance_with_openai_api(input_path, output_path=None, api_key=None):
    """
    Alternative: Use OpenAI Whisper API for transcription + enhancement
    Note: OpenAI doesn't have direct audio enhancement, but we can use it
    for transcription and then enhance the original audio
    """
    print("⚠️  OpenAI API doesn't have direct audio enhancement.")
    print("   Using ffmpeg method instead (better for noise reduction)...")
    return enhance_audio_ffmpeg(input_path, output_path)

def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Professional Audio Enhancement - Reduces noise, removes breathing",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 enhance_proper.py audio.mp3
  python3 enhance_proper.py audio.wav -o cleaned.wav
  python3 enhance_proper.py audio.mp3 --noise 0.5  # More aggressive noise reduction
        """
    )
    
    parser.add_argument("input", help="Input audio file")
    parser.add_argument("-o", "--output", help="Output file (optional)")
    parser.add_argument("--noise", type=float, default=0.3, 
                       help="Noise reduction strength (0.0-1.0, default: 0.3)")
    parser.add_argument("--no-breathing-removal", action="store_true",
                       help="Don't remove breathing sounds")
    parser.add_argument("--openai-key", help="OpenAI API key (not currently used)")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input):
        print(f"❌ Error: File not found: {args.input}")
        sys.exit(1)
    
    result = enhance_audio_ffmpeg(
        args.input, 
        args.output,
        noise_reduction=args.noise,
        remove_breathing=not args.no_breathing_removal
    )
    
    if not result:
        sys.exit(1)

if __name__ == "__main__":
    main()
