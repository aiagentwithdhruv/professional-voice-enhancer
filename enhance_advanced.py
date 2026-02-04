#!/usr/bin/env python3
"""
Advanced Audio Enhancement - Actually Enhances Voice Quality
Preserves volume, enhances clarity, reduces noise intelligently
"""

import subprocess
import sys
import os
from pathlib import Path

def check_ffmpeg():
    """Check if ffmpeg is installed"""
    try:
        for ffmpeg_path in ['ffmpeg', '/opt/homebrew/bin/ffmpeg', '/usr/local/bin/ffmpeg']:
            try:
                result = subprocess.run([ffmpeg_path, '-version'], 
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

def enhance_audio_advanced(input_path, output_path=None, noise_reduction=0.6, voice_boost=True):
    """
    Advanced audio enhancement that actually improves voice quality
    
    Args:
        input_path: Input audio file
        output_path: Output file (optional)
        noise_reduction: Noise reduction strength (0.0-1.0, default 0.4)
        voice_boost: Enhance voice frequencies (default True)
    """
    ffmpeg_available, ffmpeg_path = check_ffmpeg()
    if not ffmpeg_available:
        print("\n❌ ffmpeg is not installed!")
        print("   Install with: brew install ffmpeg\n")
        return None
    
    ffmpeg_cmd = ffmpeg_path or 'ffmpeg'
    
    print(f"🎵 Loading audio: {input_path}")
    
    # Generate output filename
    if output_path is None:
        input_file = Path(input_path)
        output_path = input_file.parent / f"{input_file.stem}_enhanced{input_file.suffix}"
    else:
        output_path = Path(output_path)
    
    print(f"🔧 Advanced audio processing...")
    print(f"   → Aggressive noise reduction: {noise_reduction*100:.0f}%")
    print(f"   → Voice enhancement: {voice_boost}")
    print(f"   → Volume preservation: Yes")
    print(f"   → Bass enhancement: Yes")
    
    # Build advanced ffmpeg filter chain
    filters = []
    
    # 1. Convert to mono first (cleaner processing, then we'll enhance)
    filters.append("pan=mono|c0=0.5*c0+0.5*c1")
    
    # 2. Gentle high-pass filter - Only remove very low rumble (below 60Hz), preserve bass
    # Lower cutoff to preserve bass frequencies
    filters.append("highpass=f=60")
    
    # 3. Boost bass frequencies for better presence (80-200Hz range)
    filters.append("equalizer=f=100:width_type=h:width=150:g=4")
    filters.append("equalizer=f=150:width_type=h:width=100:g=3")
    filters.append("equalizer=f=200:width_type=h:width=100:g=2")
    
    # 4. Low-pass filter - Remove very high frequencies (hiss, electrical noise)
    filters.append("lowpass=f=15000")
    
    # 5. Advanced noise reduction using spectral gating - More aggressive
    # This reduces noise without suppressing the voice or bass
    nr_strength = int(noise_reduction * 100)
    # Increase noise floor reduction for better noise removal
    filters.append(f"afftdn=nr={nr_strength}:nf=-25:tn=1")
    
    # 6. Additional noise gate - Remove quiet background noise
    filters.append("agate=threshold=0.003:ratio=2:attack=1:release=50")
    
    # 7. Smart breathing removal - Only target breathing frequencies, preserve voice
    # Use narrower cuts at specific breathing frequencies, avoid voice range
    print("   → Smart breathing removal: Active (preserves voice quality)")
    # Target breathing at 300-500Hz with narrow cuts (breathing is narrower than voice)
    filters.append("equalizer=f=350:width_type=h:width=100:g=-10")
    filters.append("equalizer=f=450:width_type=h:width=100:g=-10")
    # Very gentle reduction at other breathing frequencies
    filters.append("equalizer=f=250:width_type=h:width=80:g=-6")
    filters.append("equalizer=f=550:width_type=h:width=80:g=-6")
    
    # Smart gate - Only remove quiet sounds between words (breathing), not during speech
    # This preserves voice but removes breathing pauses
    filters.append("agate=threshold=0.002:ratio=3:attack=10:release=300")
    
    # 8. Voice enhancement - Boost frequencies where voice clarity is important
    if voice_boost:
        # Boost 1-3kHz range (voice clarity) - more aggressive
        filters.append("equalizer=f=2000:width_type=h:width=2000:g=5")
        # Slight boost at 5kHz (presence)
        filters.append("equalizer=f=5000:width_type=h:width=1500:g=2")
        # Reduce harsh frequencies around 4kHz (reduce sibilance)
        filters.append("equalizer=f=4000:width_type=h:width=500:g=-3")
    
    # 9. De-esser - Reduce harsh 's' sounds
    filters.append("deesser=i=0.5:m=0.6:f=1")
    
    # 10. Dynamic range compression - Even out volume WITHOUT suppressing
    # This makes quiet parts louder and loud parts quieter, but preserves overall level
    filters.append("acompressor=threshold=0.05:ratio=4:attack=5:release=50:makeup=2")
    
    # 11. Normalize to target loudness (preserves volume, prevents clipping)
    # This is better than simple normalization - it preserves perceived loudness
    filters.append("loudnorm=I=-16:TP=-1.5:LRA=11")
    
    # 12. Final volume adjustment - Slight boost to compensate for processing
    filters.append("volume=1.1")
    
    # Join all filters
    filter_complex = ",".join(filters)
    
    # Build ffmpeg command with high quality settings
    cmd = [
        ffmpeg_cmd,
        '-i', str(input_path),
        '-af', filter_complex,
        '-ar', '44100',      # Standard sample rate
        '-ac', '1',          # Mono (cleaner, but we process it properly)
        '-b:a', '256k',      # Higher bitrate for better quality
        '-q:a', '2',         # High quality encoding
        '-y',                # Overwrite output file
        str(output_path)
    ]
    
    try:
        print("   → Processing with advanced filters...")
        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        if result.returncode != 0:
            print(f"❌ Error: ffmpeg failed")
            print(f"   {result.stderr[-500:]}")  # Last 500 chars of error
            return None
        
        if not output_path.exists():
            print(f"❌ Error: Output file was not created")
            return None
        
        # Get file sizes and duration info
        input_size = os.path.getsize(input_path) / (1024 * 1024)
        output_size = os.path.getsize(output_path) / (1024 * 1024)
        
        # Get duration from ffmpeg output
        duration_info = ""
        try:
            duration_line = [line for line in result.stderr.split('\n') if 'Duration:' in line]
            if duration_line:
                duration_info = f" ({duration_line[0].split('Duration:')[1].split(',')[0].strip()})"
        except:
            pass
        
        print(f"\n✅ Enhancement complete!")
        print(f"   Input:  {input_path} ({input_size:.2f} MB){duration_info}")
        print(f"   Output: {output_path} ({output_size:.2f} MB)")
        print(f"   ✨ Voice enhanced, noise reduced, volume preserved!")
        
        return str(output_path)
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return None

def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Advanced Audio Enhancement - Enhances voice, reduces noise, preserves volume",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 enhance_advanced.py audio.mp3
  python3 enhance_advanced.py audio.wav -o cleaned.wav
  python3 enhance_advanced.py audio.mp3 --noise 0.6  # More aggressive noise reduction
  python3 enhance_advanced.py audio.mp3 --no-voice-boost  # Don't boost voice frequencies
        """
    )
    
    parser.add_argument("input", help="Input audio file")
    parser.add_argument("-o", "--output", help="Output file (optional)")
    parser.add_argument("--noise", type=float, default=0.6, 
                       help="Noise reduction strength (0.0-1.0, default: 0.6)")
    parser.add_argument("--no-voice-boost", action="store_true",
                       help="Don't enhance voice frequencies")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input):
        print(f"❌ Error: File not found: {args.input}")
        sys.exit(1)
    
    result = enhance_audio_advanced(
        args.input, 
        args.output,
        noise_reduction=args.noise,
        voice_boost=not args.no_voice_boost
    )
    
    if not result:
        sys.exit(1)

if __name__ == "__main__":
    main()
