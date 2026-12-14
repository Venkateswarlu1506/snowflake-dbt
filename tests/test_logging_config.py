
import json
import logging

import pytest

from retail_data_platform.logging_config import (
    JsonFormatter,
    RunIdFilter,
    get_log_level,
)
from retail_data_platform.run_context import (
    get_run_id,
    reset_run_id,
    set_run_id,
)


def test_dev_log_level():
    assert get_log_level("dev") == logging.DEBUG


def test_uat_log_level():
    assert get_log_level("uat") == logging.INFO


def test_prod_log_level():
    assert get_log_level("prod") == logging.WARNING


def test_environment_name_is_case_insensitive():
    assert get_log_level("DEV") == logging.DEBUG


def test_invalid_environment_raises_error():
    with pytest.raises(ValueError, match="Unsupported APP_ENV"):
        get_log_level("invalid")


def test_run_id_filter_adds_current_run_id():
    token = set_run_id("TEST-RUN-100")

    try:
        log_record = logging.LogRecord(
            name="test_logger",
            level=logging.INFO,
            pathname=__file__,
            lineno=10,
            msg="Test message",
            args=(),
            exc_info=None,
        )

        result = RunIdFilter().filter(log_record)

        assert result is True
        assert log_record.run_id == "TEST-RUN-100"

    finally:
        reset_run_id(token)


def test_run_id_filter_uses_default_run_id():
    assert get_run_id() == "NO-RUN-ID"

    log_record = logging.LogRecord(
        name="test_logger",
        level=logging.INFO,
        pathname=__file__,
        lineno=10,
        msg="Test message",
        args=(),
        exc_info=None,
    )

    RunIdFilter().filter(log_record)

    assert log_record.run_id == "NO-RUN-ID"


def test_json_formatter_produces_valid_json():
    log_record = logging.LogRecord(
        name="test_logger",
        level=logging.INFO,
        pathname=__file__,
        lineno=25,
        msg="Loaded %s records",
        args=(500,),
        exc_info=None,
    )

    log_record.run_id = "TEST-RUN-200"

    formatted_log = JsonFormatter().format(log_record)
    parsed_log = json.loads(formatted_log)

    assert parsed_log["level"] == "INFO"
    assert parsed_log["logger"] == "test_logger"
    assert parsed_log["message"] == "Loaded 500 records"
    assert parsed_log["run_id"] == "TEST-RUN-200"
    assert parsed_log["line"] == 25


def test_json_formatter_includes_utc_timestamp():
    log_record = logging.LogRecord(
        name="test_logger",
        level=logging.INFO,
        pathname=__file__,
        lineno=30,
        msg="Timestamp test",
        args=(),
        exc_info=None,
    )

    parsed_log = json.loads(JsonFormatter().format(log_record))

    assert parsed_log["timestamp"].endswith("+00:00")


def test_json_formatter_includes_exception():
    try:
        raise ValueError("Example processing error")
    except ValueError:
        import sys
        exception_info = sys.exc_info()

    log_record = logging.LogRecord(
        name="test_logger",
        level=logging.ERROR,
        pathname=__file__,
        lineno=40,
        msg="Processing failed",
        args=(),
        exc_info=exception_info,
    )

    parsed_log = json.loads(JsonFormatter().format(log_record))

    assert "exception" in parsed_log
    assert "ValueError" in parsed_log["exception"]
    assert "Example processing error" in parsed_log["exception"]
