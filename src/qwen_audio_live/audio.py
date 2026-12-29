"""PCM input preparation and validation."""

from pathlib import Path

import numpy as np

from qwen_audio_live.config import INPUT_AUDIO_PATH


def generate_dummy_input():
    """Create the example's 3-second, 16 kHz, mono PCM input."""
    sample_rate = 16000
    duration = 3
    silence_data = np.zeros(sample_rate * duration, dtype=np.int16)
    Path("input.pcm").write_bytes(silence_data.tobytes())
    print("Generated dummy file 'input.pcm' (16kHz, 16-bit, Mono, 3 seconds)")


def load_input_audio():
    audio_path = Path(INPUT_AUDIO_PATH)
    if not audio_path.exists():
        raise FileNotFoundError(
            f"Audio file '{INPUT_AUDIO_PATH}' not found. "
            "Place it in the project directory or update INPUT_AUDIO_PATH."
        )

    audio = audio_path.read_bytes()
    if not audio or len(audio) % 2:
        raise ValueError("Provide a non-empty 16-bit PCM file.")
    return audio
