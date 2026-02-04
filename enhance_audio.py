#!/usr/bin/env python3
"""
Audio Enhancement Tool
Removes noise, enhances voice clarity, and improves audio quality.
"""

import argparse
import os
import sys
from pathlib import Path

try:
    import numpy as np
    import soundfile as sf
    import noisereduce as nr
    from pydub import AudioSegment
    from pydub.effects import normalize
except ImportError:
    print("Installing required packages...")
    os.system("pip install numpy soundfile noisereduce pydub librosa -q")
    import numpy as np
    import soundfile as sf
    import noisereduce as nr
    from pydub import AudioSegment
    from pydub.effects import normalize


def enhance_audio_local(input_path, output_path=None, aggressive=True):
    """
    Enhance audio using local processing (no API needed).
    
    Args:
        input_path: Path to input audio file
        output_path: Path to save enhanced audio (optional)
        aggressive: Use aggressive noise reduction (default: True)
    """
    print(f"🎵 Loading audio: {input_path}")
    
    # Load audio file
    try:
        # Try loading with soundfile first (supports many formats)
        audio_data, sample_rate = sf.read(input_path)
    except Exception:
        # Fallback to pydub for other formats
        print("   Converting audio format...")
        audio = AudioSegment.from_file(input_path)
        sample_rate = audio.frame_rate
        audio_data = np.array(audio.get_array_of_samples())
        if audio.channels == 2:
            audio_data = audio_data.reshape(-1, 2).mean(axis=1)
        audio_data = audio_data.astype(np.float32) / (2**15)
    
    print(f"   Sample rate: {sample_rate} Hz")
    print(f"   Duration: {len(audio_data) / sample_rate:.2f} seconds")
    
    # Convert to mono if stereo
    if len(audio_data.shape) > 1:
        print("   Converting stereo to mono...")
        audio_data = np.mean(audio_data, axis=1)
    
    print("🔧 Processing audio...")
    
    # Step 1: Noise reduction
    print("   → Removing background noise...")
    reduced_noise = nr.reduce_noise(
        y=audio_data,
        sr=sample_rate,
        stationary=False,
        prop_decrease=0.8 if aggressive else 0.6
    )
    
    # Step 2: Additional noise reduction for voice
    print("   → Applying voice-specific enhancement...")
    enhanced = nr.reduce_noise(
        y=reduced_noise,
        sr=sample_rate,
        stationary=True,
        prop_decrease=0.5
    )
    
    # Step 3: Normalize audio levels
    print("   → Normalizing audio levels...")
    # Normalize to prevent clipping
    max_val = np.max(np.abs(enhanced))
    if max_val > 0:
        enhanced = enhanced / max_val * 0.95  # Leave headroom
    
    # Step 4: High-pass filter to remove low-frequency noise
    print("   → Applying high-pass filter...")
    from scipy import signal
    try:
        # Design high-pass filter (removes frequencies below 80Hz)
        sos = signal.butter(4, 80, 'hp', fs=sample_rate, output='sos')
        enhanced = signal.sosfilt(sos, enhanced)
    except ImportError:
        print("   ⚠️  scipy not available, skipping high-pass filter")
    
    # Generate output filename if not provided
    if output_path is None:
        input_file = Path(input_path)
        output_path = input_file.parent / f"{input_file.stem}_enhanced{input_file.suffix}"
    
    print(f"💾 Saving enhanced audio: {output_path}")
    
    # Save enhanced audio
    sf.write(output_path, enhanced, sample_rate)
    
    print(f"✅ Enhancement complete!")
    print(f"   Input:  {input_path}")
    print(f"   Output: {output_path}")
    
    return output_path


def enhance_audio_api(input_path, output_path=None, api_provider="deepgram"):
    """
    Enhance audio using API (requires API key).
    
    Supported providers:
    - deepgram: Deepgram Audio Intelligence API
    - assemblyai: AssemblyAI API
    
    Args:
        input_path: Path to input audio file
        output_path: Path to save enhanced audio
        api_provider: API provider to use
    """
    print(f"🌐 Using {api_provider} API for enhancement...")
    print("⚠️  API enhancement requires API keys and may incur costs.")
    print("   Consider using local enhancement first (--local flag)")
    
    # This is a placeholder - implement based on your API choice
    # You would need to:
    # 1. Upload audio to API
    # 2. Process with enhancement endpoint
    # 3. Download enhanced audio
    
    return None


def main():
    parser = argparse.ArgumentParser(
        description="🎙️ Audio Enhancement Tool - Remove noise and improve voice clarity",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python enhance_audio.py audio.mp3
  python enhance_audio.py audio.wav -o cleaned.wav
  python enhance_audio.py audio.m4a --aggressive
  python enhance_audio.py audio.mp3 --api deepgram
        """
    )
    
    parser.add_argument(
        "input",
        help="Input audio file path"
    )
    
    parser.add_argument(
        "-o", "--output",
        help="Output file path (default: input_enhanced.ext)"
    )
    
    parser.add_argument(
        "--aggressive",
        action="store_true",
        default=True,
        help="Use aggressive noise reduction (default: True)"
    )
    
    parser.add_argument(
        "--mild",
        action="store_true",
        help="Use mild noise reduction (overrides --aggressive)"
    )
    
    parser.add_argument(
        "--api",
        choices=["deepgram", "assemblyai"],
        help="Use API for enhancement (requires API key)"
    )
    
    parser.add_argument(
        "--local",
        action="store_true",
        help="Force local processing (default)"
    )
    
    args = parser.parse_args()
    
    # Check if input file exists
    if not os.path.exists(args.input):
        print(f"❌ Error: File not found: {args.input}")
        sys.exit(1)
    
    # Determine processing mode
    use_api = args.api is not None and not args.local
    aggressive = not args.mild if args.aggressive else False
    
    if use_api:
        enhance_audio_api(args.input, args.output, args.api)
    else:
        enhance_audio_local(args.input, args.output, aggressive)


if __name__ == "__main__":
    main()
