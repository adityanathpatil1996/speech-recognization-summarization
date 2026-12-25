# Speech Recognition and Summarization System

A Python-based application that converts audio recordings into text using OpenAI Whisper and generates concise summaries using Google's FLAN-T5 Small model.

The application runs both models locally using PyTorch, without requiring external AI APIs or API keys.

## Features

- **Speech Recognition:** Converts audio recordings into text using Whisper Base.
- **Language Detection:** Identifies the language spoken in the recording.
- **Text Summarization:** Generates concise summaries using FLAN-T5 Small.
- **Local Model Inference:** Runs pretrained models locally without external API requests.
- **Exception Handling:** Handles missing audio files, empty transcriptions, invalid input, and unexpected application errors.
- **Logging:** Records application events and errors in a log file.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| OpenAI Whisper Base | Speech recognition |
| Hugging Face Transformers | Loading and running FLAN-T5 |
| FLAN-T5 Small | Text summarization |
| PyTorch | Neural network inference |
| SentencePiece | Text tokenization |
| NumPy | Numerical operations |
| FFmpeg | Audio decoding and processing |
| uv | Python dependency management |

## Project Architecture

```text
speech-recognization-summarization/
│
├── audio/
│   └── whisper_sample.wav
│
├── config/
│   └── logging_config.py
│
├── logs/
│   └── app.log
│
├── summarization/
│   └── summarizer.py
│
├── transcription/
│   └── speech_recognizer.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Application Workflow

1. The application receives an audio file.
2. Whisper Base processes the audio and generates a transcription.
3. Whisper identifies the spoken language.
4. The transcription is passed to FLAN-T5 Small.
5. FLAN-T5 generates a concise summary.
6. The application displays the transcription, detected language, and generated summary.
7. Application events and errors are recorded in the log file.

## Models

### Whisper Base

- Developed by OpenAI.
- Used for automatic speech recognition.
- Approximately 74 million parameters.
- Model weights are downloaded automatically on the first run and cached locally.

### FLAN-T5 Small

- Developed by Google.
- Based on the T5 encoder-decoder Transformer architecture.
- Approximately 80 million parameters.
- Used for text summarization.
- Model files are loaded locally from the Hugging Face cache.
- Requires the pretrained model files to be available locally.

## Installation

### Prerequisites

- Python 3.12
- Ubuntu/Linux or WSL
- FFmpeg
- uv package manager

### 1. Clone the repository

```bash
git clone https://github.com/adityanathpatil1996/speech-recognization-summarization.git
cd speech-recognization-summarization
```

### 2. Install FFmpeg

```bash
sudo apt update
sudo apt install ffmpeg
```

### 3. Create a virtual environment

```bash
uv venv --python 3.12
source .venv/bin/activate
```

### 4. Install PyTorch CPU version

```bash
uv pip install --python .venv/bin/python torch==2.16.0 \
    --index-url https://download.pytorch.org/whl/cpu
```

### 5. Install remaining dependencies

```bash
uv pip install --python .venv/bin/python -r requirements.txt
```

## Usage

Place your audio file inside the `audio/` directory.

Update the audio file path in `main.py` if necessary:

```python
audio_path = "audio/whisper_sample.wav"
```

Run the application:

```bash
python main.py
```

On the first run, Whisper Base downloads its model weights automatically. FLAN-T5 Small must already be available in the local Hugging Face cache.

## Example Output

```text
========== SPEECH TRANSCRIPTION ==========

Good morning! Today, our team met to discuss
the development of a new weather application...

========== DETECTED LANGUAGE ==========

en

========== GENERATED SUMMARY ==========

The team has completed the first development
phase of the weather application.
```

*Note: Actual output depends on the audio recording and model-generated results.*

## Logging

Application logs are stored in:

```text
logs/app.log
```

The logging system records:

- Model loading events.
- Transcription start and completion.
- Summarization start and completion.
- Application errors.
- Unexpected exceptions with traceback information.

Logs are also displayed in the terminal.

## Hardware Considerations

The application uses CPU-based inference by default.

Both models require memory for loading and processing. Performance depends on the available system resources and audio duration.

The selected Whisper Base and FLAN-T5 Small models provide a relatively lightweight starting point compared with larger model variants.

## Limitations

- Summarization quality depends on the input transcription and the pretrained model.
- Generated summaries may occasionally omit or misrepresent information.
- Long transcripts exceeding the tokenizer's input limit are truncated.
- CPU inference can take longer than GPU inference.
- The application currently processes one audio file per execution.

## License

This project uses pretrained models and open-source libraries. Refer to their respective licenses and usage terms:

- [OpenAI Whisper](https://github.com/openai/whisper)
- [Hugging Face Transformers](https://github.com/huggingface/transformers)
- [Google FLAN-T5](https://huggingface.co/google/flan-t5-small)
- [PyTorch](https://pytorch.org/)