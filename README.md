# Qwen Audio Live API Sample

Organized Python sample for sending 16 kHz, mono, signed 16-bit PCM audio to
the Qwen Audio live websocket API and saving the 24 kHz mono response to
`reply.wav`.

## Project structure

```text
.
├── src/
│   └── qwen_audio_live/
│       ├── audio.py       # PCM input creation and validation
│       ├── cli.py         # Program entry point
│       ├── client.py      # Websocket connection and session setup
│       ├── config.py      # Settings and API key loading
│       └── protocol.py    # Realtime events and audio streaming
├── .env.example           # Safe configuration template
├── pyproject.toml         # Package metadata and command entry point
└── requirements.txt       # Runtime dependencies
```

## Setup

Use Python 3.9 or newer. From the project directory, create and activate a
virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install -e .
```

Copy `.env.example` to `.env`, then set `DASHSCOPE_API_KEY` and `WORKSPACE_ID`
in `.env`. Do not commit `.env`; it is excluded by `.gitignore`. In Colab, the
existing `api_key_gemini` secret is also supported as a fallback.

## Run

```powershell
qwen-audio-live
```

Alternatively, run `python -m qwen_audio_live` or the original
`python qwen_audio_3_1_live_api_code_sample.py` compatibility script.

By default, the sample generates a 3-second silent `input.pcm` each time it
starts, as the original code did. To use a real recording, convert it to the
expected PCM format:

```powershell
ffmpeg -i input.wav -ar 16000 -ac 1 -f s16le input.pcm
```

Then set `GENERATE_DUMMY_INPUT=false` in `.env` and set `INPUT_AUDIO_PATH` to
the PCM file path.

The resulting audio response is written to `reply.wav`.
