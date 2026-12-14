
import json
import logging
import os
from datetime import datetime, timezone
from logging.handlers import RotatingFileHandler
from pathlib import Path

from retail_data_platform.run_context import (
    get_correlation_id,
    get_run_id,
)


class LoggingContextFilter(logging.Filter):
    """Add execution context to every log record."""

    def filter(self, record: logging.LogRecord) -> bool:
        record.run_id = get_run_id()
        record.correlation_id = get_correlation_id()
        return True

# Backward-compatible name for existing tests and code.
RunIdFilter = LoggingContextFilter

class JsonFormatter(logging.Formatter):
    """Convert log records into structured JSON."""

    def format(self, record: logging.LogRecord) -> str:
        log_entry = {
            "timestamp": datetime.fromtimestamp(
                record.created,
                tz=timezone.utc,
            ).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "run_id": getattr(record, "run_id", "NO-RUN-ID"),
            "correlation_id": getattr(
                record,
                "correlation_id",
                "NO-CORRELATION-ID",
            ),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
        }

        if record.exc_info:
            log_entry["exception"] = self.formatException(
                record.exc_info
            )

        if record.stack_info:
            log_entry["stack_info"] = self.formatStack(
                record.stack_info
            )

        return json.dumps(log_entry, ensure_ascii=False)


def get_log_level(environment: str) -> int:
    """Return the logging level for the given environment."""

    log_levels = {
        "dev": logging.DEBUG,
        "uat": logging.INFO,
        "prod": logging.WARNING,
    }

    normalized_environment = environment.lower()

    if normalized_environment not in log_levels:
        raise ValueError(
            f"Unsupported APP_ENV: {normalized_environment}"
        )

    return log_levels[normalized_environment]


def configure_logging() -> None:
    """Configure application-wide console and file logging."""

    environment = os.getenv("APP_ENV", "dev")
    log_level = get_log_level(environment)

    log_directory = Path("logs")
    log_directory.mkdir(parents=True, exist_ok=True)

    file_handler = RotatingFileHandler(
        log_directory / "retail_data_platform.log",
        maxBytes=1_000_000,
        backupCount=3,
        encoding="utf-8",
    )

    console_handler = logging.StreamHandler()

    formatter = JsonFormatter()
    context_filter = LoggingContextFilter()

    for handler in (console_handler, file_handler):
        handler.setFormatter(formatter)
        handler.addFilter(context_filter)

    logging.basicConfig(
        level=log_level,
        handlers=[console_handler, file_handler],
        force=True,
    )
