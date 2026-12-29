"""Application settings and credential loading."""

import os

from dotenv import load_dotenv

load_dotenv()

INPUT_AUDIO_PATH = os.getenv("INPUT_AUDIO_PATH", "input.pcm")
REGION = os.getenv("REGION", "cn-beijing")
WORKSPACE_ID = os.getenv("WORKSPACE_ID", "WorkspaceId")
GENERATE_DUMMY_INPUT = os.getenv("GENERATE_DUMMY_INPUT", "true").lower() in {
    "1", "true", "yes", "on"
}
SESSION_MODEL = "qwen-audio-4.0-realtime-preview"
REGIONS = ("cn-beijing", "ap-southeast-1")
REPLY_TIMEOUT_SECONDS = 12


def get_api_key():
    api_key = os.getenv("DASHSCOPE_API_KEY")
    if api_key:
        return api_key

    try:
        from google.colab import userdata
    except ImportError:
        raise RuntimeError(
            "Set DASHSCOPE_API_KEY in your environment or .env file."
        ) from None

    api_key = userdata.get("api_key_gemini")
    if not api_key:
        raise RuntimeError(
            "Set DASHSCOPE_API_KEY or add the api_key_gemini secret in Colab."
        )
    return api_key
