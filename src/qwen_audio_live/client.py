"""Connection setup and live session orchestration."""

import time

from websockets.sync.client import connect

from qwen_audio_live.config import (
    REGION,
    REGIONS,
    SESSION_MODEL,
    WORKSPACE_ID,
    get_api_key,
)
from qwen_audio_live.protocol import send_event, stream_audio_reply, wait_for_session_ready


def build_url():
    if REGION not in REGIONS:
        raise ValueError(f"Invalid region. Choose from: {REGIONS}")

    return (
        f"wss://{WORKSPACE_ID}.{REGION}.maas.aliyuncs.com/api-ws/v1/live"
        "?model=qwen-audio-3.1-live"
    )


def run_live_session(audio):
    url = build_url()
    headers = {"Authorization": f"Bearer {get_api_key()}"}

    print(f"Connecting to workspace {WORKSPACE_ID} in {REGION}...")
    with connect(url, additional_headers=headers, close_timeout=2) as ws:
        session = {
            "model": SESSION_MODEL,
            "modalities": ["text", "audio"],
            "turn_detection": {"type": "duplex"},
            "delegation": {"type": "client"},
        }
        send_event(ws, "session.update", session=session)
        wait_for_session_ready(ws, time.monotonic() + 20)
        stream_audio_reply(ws, audio)
