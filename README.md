# Multi-Speaker Audio Translation & TTS

Automatic speech recognition, speaker diarization, translation, and text-to-speech synthesis pipeline using WhisperX and VOICEVOX.

## Features

- 🎤 **Speech Recognition**: Transcribe audio using WhisperX with high accuracy
- 👥 **Speaker Diarization**: Identify and separate multiple speakers
- 🌐 **Translation**: Translate English speech to Japanese using OpenAI API or local LLM
- 🔊 **Text-to-Speech**: Generate natural Japanese speech with VOICEVOX
- 🎵 **Audio Synthesis**: Combine all speaker segments into a single output file

## Architecture

```
Input Audio (MP3) 
    ↓
WhisperX (Speech Recognition + Diarization)
    ↓
Translation (OpenAI API / Local LLM)
    ↓
VOICEVOX (Japanese TTS)
    ↓
Final Audio Output (MP3)
```

## Prerequisites

- Docker & Docker Compose
- Hugging Face account with access token
- OpenAI API key (or local LLM setup)

## Quick Start

### 1. Clone Repository

```bash
git clone <your-repo-url>
cd <repo-directory>
```

### 2. Set Up Environment Variables

Create a `.env` file in the project root:

```bash
# Hugging Face token (required for speaker diarization models)
HUGGINGFACE_TOKEN=your_hf_token_here

# OpenAI API key (if not using local LLM)
OPENAI_API_KEY=your_openai_key_here
```

**Getting Hugging Face Token:**
1. Visit https://huggingface.co/settings/tokens
2. Create a new token with read permissions
3. Accept terms for these models:
   - https://huggingface.co/pyannote/speaker-diarization-3.1
   - https://huggingface.co/pyannote/segmentation-3.0

### 3. Prepare Input Audio

Place your input audio file as `input.mp3` in the project root.

### 4. Build and Start Services

```bash
# Build containers (first time or after changes)
docker compose build --no-cache

# Start services
docker compose up -d
```

This will start:
- `multispeaker_app`: Main application container
- `voicevox`: Japanese TTS engine

### 5. Run the Pipeline

**Using OpenAI API:**
```bash
docker compose exec app python3 main.py
```

**Using Local LLM:**
```bash
docker compose exec app python3 main.py --local
```

### 6. Get Results

The final translated audio will be saved as `final_japanese.mp3`.

## Configuration

Edit `config.json` to customize:

### Speaker Mapping

Map detected speakers to VOICEVOX voice characters:

```json
{
  "speaker_mapping": {
    "SPEAKER_00": {
      "name": "Speaker A",
      "voicevox_speaker_id": 13,
      "description": "Aoyama Ryusei (Normal)"
    },
    "SPEAKER_01": {
      "name": "Speaker B",
      "voicevox_speaker_id": 20,
      "description": "Mochiko (Normal)"
    }
  }
}
```

Available VOICEVOX speakers: https://voicevox.hiroshiba.jp/

### Local LLM Configuration

```json
{
  "local_llm": {
    "base_url": "http://x.x.x.x:1234/v1",
    "api_key": "lm-studio",
    "model": "qwen2.5-coder-7b-instruct"
  }
}
```

Supports any OpenAI-compatible API (LM Studio, Ollama, etc.)

### WhisperX Settings

```json
{
  "whisperx": {
    "model": "base",
    "device": "cpu",
    "compute_type": "int8",
    "language": "en"
  }
}
```

Models: `tiny`, `base`, `small`, `medium`, `large-v2`, `large-v3`

## Project Structure

```
.
├── main.py              # Main pipeline orchestration
├── diarize.py           # WhisperX speech recognition & diarization
├── translate.py         # Translation logic (OpenAI/Local LLM)
├── tts.py               # VOICEVOX text-to-speech
├── utils.py             # Utility functions
├── config.json          # Configuration file
├── requirements.txt     # Python dependencies
├── docker-compose.yml   # Docker services definition
├── docker/
│   └── app/
│       └── Dockerfile   # Application container
├── input.mp3           # Your input audio (add this)
├── work/               # Temporary files (auto-created)
└── final_japanese.mp3  # Output audio (generated)
```

## Dependencies

Key Python packages:
- `whisperx==3.2.0` - Speech recognition with speaker diarization
- `faster-whisper==1.0.0` - Optimized Whisper inference
- `numpy<2` - Numerical computing (version constrained for compatibility)
- `av>=11.0.0` - Audio/video processing
- `openai` - API client for translation
- `requests` - HTTP client for VOICEVOX API

See `requirements.txt` for complete list.

## Troubleshooting

### NumPy Version Conflicts

If you encounter NumPy 2.x compatibility errors, the Dockerfile enforces `numpy<2` which should resolve this.

### VOICEVOX Connection Failed

Ensure VOICEVOX container is running:
```bash
docker compose ps
docker compose logs voicevox
```

### Hugging Face Authentication Error

Make sure you've:
1. Set `HUGGINGFACE_TOKEN` in `.env`
2. Accepted terms for pyannote models (see Quick Start step 2)

### Out of Memory

For large audio files or limited RAM:
- Reduce WhisperX batch_size in `diarize.py`
- Use smaller model: `tiny` or `base` instead of `medium`

## Performance Tips

- **GPU Acceleration**: Modify `diarize.py` to use CUDA if available
- **Model Size**: Use smaller WhisperX models (`base` or `small`) for faster processing
- **Batch Size**: Adjust `batch_size` parameter based on available memory

## License

[Specify your license]

## Credits

- [WhisperX](https://github.com/m-bain/whisperX) - Speech recognition & diarization
- [VOICEVOX](https://voicevox.hiroshiba.jp/) - Japanese text-to-speech engine
- [pyannote-audio](https://github.com/pyannote/pyannote-audio) - Speaker diarization models

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

If you encounter issues, please:
1. Check the Troubleshooting section
2. Review Docker logs: `docker compose logs`
3. Open an issue on GitHub with detailed error messages
