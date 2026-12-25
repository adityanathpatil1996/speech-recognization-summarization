
import logging
from pathlib import Path

import whisper


logger = logging.getLogger(__name__)

model = None


def transcribe_audio(audio_path):

    global model

    audio_path = Path(audio_path)

    if not audio_path.is_file():

        raise FileNotFoundError(
            f"Audio file not found: {audio_path}"
        )

    if model is None:

        logger.info("Loading Whisper Base model.")

        model = whisper.load_model("base")

        logger.info("Whisper Base model loaded successfully.")

    logger.info("Starting audio transcription.")

    result = model.transcribe(
        str(audio_path),
        fp16=False
    )

    transcribed_text = result.get("text", "").strip()

    if not transcribed_text:

        raise ValueError(
            "No speech was detected in the audio file."
        )

    logger.info("Audio transcription completed successfully.")

    return result
