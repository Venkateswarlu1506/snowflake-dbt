import logging

from retail_data_platform.logging_config import configure_logging
from retail_data_platform.file_handler import read_customer_file
from retail_data_platform.run_context import (
    generate_run_id,
    reset_run_id,
    set_run_id,
)


def main() -> None:
    configure_logging()

    token = set_run_id(generate_run_id())

    try:
        logger = logging.getLogger(__name__)

        logger.info("Retail data platform started")

        try:
            read_customer_file("data/sample/customers.csv")
        except (FileNotFoundError, PermissionError):
            logger.error("Customer file processing failed")

    finally:
        reset_run_id(token)


if __name__ == "__main__":
    main()