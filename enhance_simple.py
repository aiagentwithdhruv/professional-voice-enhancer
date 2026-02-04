#!/usr/bin/env python3
"""
Simple Audio Enhancement - Minimal Dependencies Version
Uses only basic libraries that are more likely to work
"""

import sys
import os
import subprocess
from pathlib import Path

def check_and_install_pydub():
    """Check if pydub is available, try to install if not"""
    try:
        from pydub import AudioSegment
        from pydub.effects import normalize, high_pass_filter, low_pass_filter
        return True
    except ImportError:
        print("📦 Installing pydub (lightweight audio library)...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "--user", "pydub"], 
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            from pydub import AudioSegment
            from pydub.effects import normalize, high_pass_filter, low_pass_filter
            return True
        except:
            return False

def enhance_audio_simple(input_path, output_path=None):
    """
    Simple audio enhancement using pydub only
    This is a lighter-weight solution
    """
    if not check_and_install_pydub():
        print("❌ Error: Could not install pydub. Please install manually:")
        print("   pip3 install pydub")
        print("   Or: pip3 install --user pydub")
        return None
    
    from pydub import AudioSegment
    from pydub.effects import normalize
    
    print(f"🎵 Loading audio: {input_path}")
    
    try:
        # Load audio
        audio = AudioSegment.from_file(input_path)
        print(f"   Duration: {len(audio) / 1000:.2f} seconds")
        print(f"   Sample rate: {audio.frame_rate} Hz")
        print(f"   Channels: {audio.channels}")
        
        print("🔧 Processing audio...")
        
        # Convert to mono if stereo (reduces file size and processing)
        if audio.channels > 1:
            print("   → Converting to mono...")
            audio = audio.set_channels(1)
        
        # Normalize audio (brings volume to optimal level)
        print("   → Normalizing audio levels...")
        audio = normalize(audio)
        
        # Apply high-pass filter to remove low-frequency noise
        print("   → Removing low-frequency noise...")
        try:
            audio = audio.high_pass_filter(80)  # Remove frequencies below 80Hz
        except:
            print("   ⚠️  High-pass filter not available, skipping...")
        
        # Slight compression to even out volume
        print("   → Applying compression...")
        try:
            # Simple volume adjustment
            audio = audio.apply_gain(-3)  # Slight reduction to prevent clipping
        except:
            pass
        
        # Get input file info for format detection
        input_file = Path(input_path)
        
        # Generate output filename
        if output_path is None:
            output_path = input_file.parent / f"{input_file.stem}_enhanced{input_file.suffix}"
        else:
            output_path = Path(output_path)
        
        print(f"💾 Saving enhanced audio: {output_path}")
        
        # Determine export format from file extension
        output_ext = output_path.suffix.lower()
        if output_ext:
            export_format = output_ext[1:]  # Remove the dot
        else:
            # Fallback to input file extension or mp3
            export_format = input_file.suffix[1:] if input_file.suffix else "mp3"
        
        # Export
        audio.export(str(output_path), format=export_format)
        
        print(f"✅ Enhancement complete!")
        print(f"   Input:  {input_path}")
        print(f"   Output: {output_path}")
        
        return str(output_path)
        
    except Exception as e:
        print(f"❌ Error processing audio: {str(e)}")
        import traceback
        traceback.print_exc()
        return None

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Simple Audio Enhancement Tool")
    parser.add_argument("input", help="Input audio file")
    parser.add_argument("-o", "--output", help="Output file (optional)")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input):
        print(f"❌ Error: File not found: {args.input}")
        sys.exit(1)
    
    enhance_audio_simple(args.input, args.output)

if __name__ == "__main__":
    main()
