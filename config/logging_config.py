
import logging
from pathlib import Path


project_directory = Path(__file__).resolve().parent.parent

log_directory = project_directory / "logs"

log_directory.mkdir(
    parents=True,
    exist_ok=True
)

log_file = log_directory / "app.log"


def configure_logging():

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[
            logging.FileHandler(
                log_file,
                encoding="utf-8"
            ),
            logging.StreamHandler()
        ],
        force=True
    )
