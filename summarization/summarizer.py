
import logging

import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM


logger = logging.getLogger(__name__)

model_name = "google/flan-t5-small"

tokenizer = None
model = None


def load_summarization_model():

    global tokenizer
    global model

    if tokenizer is None or model is None:

        logger.info("Loading FLAN-T5 Small model.")

        tokenizer = AutoTokenizer.from_pretrained(
            model_name,
            local_files_only=True
        )

        model = AutoModelForSeq2SeqLM.from_pretrained(
            model_name,
            local_files_only=True,
            use_safetensors=True
        )

        model.eval()

        logger.info("FLAN-T5 Small model loaded successfully.")


def summarize_text(text):

    if not isinstance(text, str) or not text.strip():

        raise ValueError(
            "Cannot summarize empty or invalid text."
        )

    load_summarization_model()

    logger.info("Starting text summarization.")

    prompt = f"Summarize the following text: {text}"

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    with torch.inference_mode():

        summary_tokens = model.generate(
            **inputs,
            max_new_tokens=150
        )

    summary = tokenizer.decode(
        summary_tokens[0],
        skip_special_tokens=True
    )

    if not summary.strip():

        raise ValueError(
            "The summarization model generated an empty summary."
        )

    logger.info("Text summarization completed successfully.")

    return summary
