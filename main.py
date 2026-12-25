
import logging

from config.logging_config import configure_logging


configure_logging()

logger = logging.getLogger(__name__)


def main():

    try:

        from transcription.speech_recognizer import transcribe_audio
        from summarization.summarizer import summarize_text

        logger.info("Speech recognition and summarization pipeline started.")

        audio_path = "audio/whisper_sample.wav"

        transcription_result = transcribe_audio(audio_path)

        transcribed_text = transcription_result["text"]

        summary = summarize_text(transcribed_text)

        print("\n========== SPEECH TRANSCRIPTION ==========")
        print(transcribed_text)

        print("\n========== DETECTED LANGUAGE ==========")
        print(transcription_result["language"])

        print("\n========== GENERATED SUMMARY ==========")
        print(summary)

        logger.info("Pipeline completed successfully.")

        return 0

    except (FileNotFoundError, ValueError) as error:

        logger.error("Application error: %s", error)

        return 1

    except Exception:

        logger.exception("An unexpected error occurred.")

        return 1


if __name__ == "__main__":
    raise SystemExit(main())
