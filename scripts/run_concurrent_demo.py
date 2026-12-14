
import asyncio
import logging

from retail_data_platform.logging_config import configure_logging
from retail_data_platform.run_context import (
    generate_run_id,
    generate_correlation_id,
    get_run_id,
    get_correlation_id,
    reset_run_id,
    reset_correlation_id,
    set_run_id,
    set_correlation_id,
)


logger = logging.getLogger(__name__)


async def run_pipeline(pipeline_name: str) -> None:
    """Simulate one pipeline within a shared business workflow."""

    run_token = set_run_id(generate_run_id())

    try:
        logger.info("%s started", pipeline_name)

        await asyncio.sleep(1)

        logger.info(
            "%s processing data",
            pipeline_name,
        )

        logger.info(
            "Execution context | run_id=%s | correlation_id=%s",
            get_run_id(),
            get_correlation_id(),
        )

        await asyncio.sleep(1)

        logger.info("%s completed", pipeline_name)

    finally:
        reset_run_id(run_token)


async def main() -> None:
    configure_logging()

    correlation_token = set_correlation_id(
        generate_correlation_id()
    )

    try:
        await asyncio.gather(
            run_pipeline("CUSTOMER_PIPELINE"),
            run_pipeline("ORDER_PIPELINE"),
        )
    finally:
        reset_correlation_id(correlation_token)


if __name__ == "__main__":
    asyncio.run(main())
