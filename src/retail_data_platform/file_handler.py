
from pathlib import Path


def read_customer_file(file_path: str) -> str:
    """Read a customer data file and return its contents."""

    try:
        return Path(file_path).read_text(encoding="utf-8")

    except FileNotFoundError:
        print(f"ERROR: Customer file not found: {file_path}")
        raise

    except PermissionError:
        print(f"ERROR: Permission denied: {file_path}")
        raise



import logging
from pathlib import Path

logger = logging.getLogger(__name__)


def read_customer_file(file_path: str) -> str:
    """Read a customer data file and return its contents."""

    logger.info("Starting customer file read: %s", file_path)

    try:
        content = Path(file_path).read_text(encoding="utf-8")

        logger.info("Successfully read customer file: %s", file_path)

        return content

    except FileNotFoundError:
        logger.exception("Customer file not found: %s", file_path)
        raise

    except PermissionError:
        logger.exception("Permission denied reading file: %s", file_path)
        raise
