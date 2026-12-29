"""Command-line entry point."""

from qwen_audio_live.audio import generate_dummy_input, load_input_audio
from qwen_audio_live.client import run_live_session
from qwen_audio_live.config import GENERATE_DUMMY_INPUT


def main():
    if GENERATE_DUMMY_INPUT:
        generate_dummy_input()
    audio = load_input_audio()
    run_live_session(audio)
    print("\nFinished processing. Response saved to 'reply.wav'.")


if __name__ == "__main__":
    main()
