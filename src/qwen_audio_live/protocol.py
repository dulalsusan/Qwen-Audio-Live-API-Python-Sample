"""Realtime websocket event handling and audio streaming."""

import base64
import json
import time
import uuid
import wave

from qwen_audio_live.config import REPLY_TIMEOUT_SECONDS


def send_event(ws, event_type, **payload):
    ws.send(json.dumps({
        "type": event_type,
        "event_id": uuid.uuid4().hex,
        **payload,
    }))


def wait_for_session_ready(ws, deadline):
    while True:
        event = json.loads(ws.recv(timeout=max(0, deadline - time.monotonic())))
        if event["type"] == "session.updated":
            return
        if event["type"] in ("error", "session.closed"):
            raise RuntimeError(event)


def stream_audio_reply(ws, audio):
    audio += bytes(32000 * 3)
    with wave.open("reply.wav", "wb") as reply:
        reply.setparams((1, 2, 24000, 0, "NONE", "not compressed"))
        start = time.monotonic()
        offset = 0
        deadline = start + len(audio) / 32000 + REPLY_TIMEOUT_SECONDS
        while time.monotonic() < deadline:
            if offset < len(audio) and time.monotonic() >= start + offset / 32000:
                frame = audio[offset:offset + 640]
                send_event(
                    ws,
                    "session.input_audio.append",
                    audio=base64.b64encode(frame).decode("ascii"),
                )
                offset += len(frame)
            try:
                event = json.loads(
                    ws.recv(timeout=0.02 if offset < len(audio) else 0.25)
                )
            except TimeoutError:
                continue
            event_type = event["type"]
            if event_type == "session.output_audio.delta":
                reply.writeframesraw(base64.b64decode(event["delta"]))
            elif event_type == "session.output_transcript.delta":
                print(event["delta"], end="", flush=True)
            elif event_type == "session.closed":
                break
            elif event_type == "error":
                raise RuntimeError(event["error"])
        else:
            send_event(ws, "session.close")
            close_deadline = time.monotonic() + 2
            while time.monotonic() < close_deadline:
                try:
                    event = json.loads(
                        ws.recv(timeout=max(0, close_deadline - time.monotonic()))
                    )
                except TimeoutError:
                    break
                if event["type"] == "session.closed":
                    break
        if not reply.getnframes():
            raise RuntimeError("No audio response received.")
