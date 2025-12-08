# core/logging.py
import logging
import sys
from pathlib import Path

LOG_LEVEL = "INFO"
LOG_FORMAT = (
    '{"time":"%(asctime)s", "level":"%(levelname)s", '
    '"module":"%(module)s", "message":"%(message)s"}'
)

def setup_logging(log_level: str = LOG_LEVEL):
    """Configure application-wide logging."""
    logging.basicConfig(
        level=log_level,
        format=LOG_FORMAT,
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler(Path("logs/app.log")),
        ],
    )

logger = logging.getLogger("app")

