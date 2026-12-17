

import logging
from pathlib import Path

LOG_PATH = Path(__file__).parent / "myapp.log"

def setup_logging():
    logging.basicConfig(
        filename=LOG_PATH,
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        encoding="utf-8"
    )

logger = logging.getLogger(__name__)
