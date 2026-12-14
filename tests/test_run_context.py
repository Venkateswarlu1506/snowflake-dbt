
import asyncio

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


def test_generate_run_id():
    first_id = generate_run_id()
    second_id = generate_run_id()

    assert first_id != second_id
    assert len(first_id) == 36


def test_set_and_get_run_id():
    token = set_run_id("TEST-RUN-001")

    try:
        assert get_run_id() == "TEST-RUN-001"
    finally:
        reset_run_id(token)


def test_reset_run_id():
    original_id = get_run_id()

    token = set_run_id("TEST-RUN-002")
    assert get_run_id() == "TEST-RUN-002"

    reset_run_id(token)

    assert get_run_id() == original_id


def test_run_id_is_isolated_between_async_tasks():

    async def run_with_id(run_id: str) -> str:
        token = set_run_id(run_id)

        try:
            await asyncio.sleep(0)
            return get_run_id()
        finally:
            reset_run_id(token)

    async def run_both():
        return await asyncio.gather(
            run_with_id("CUSTOMER-RUN"),
            run_with_id("ORDER-RUN"),
        )

    results = asyncio.run(run_both())

    assert results == ["CUSTOMER-RUN", "ORDER-RUN"]


def test_generate_correlation_id():
    first_id = generate_correlation_id()
    second_id = generate_correlation_id()

    assert first_id != second_id
    assert len(first_id) == 36


def test_set_and_get_correlation_id():
    token = set_correlation_id("CORR-TEST-001")

    try:
        assert get_correlation_id() == "CORR-TEST-001"
    finally:
        reset_correlation_id(token)


def test_reset_correlation_id():
    original_id = get_correlation_id()

    token = set_correlation_id("CORR-TEST-002")
    assert get_correlation_id() == "CORR-TEST-002"

    reset_correlation_id(token)

    assert get_correlation_id() == original_id


def test_correlation_id_is_isolated_between_async_tasks():

    async def run_with_id(correlation_id: str) -> str:
        token = set_correlation_id(correlation_id)

        try:
            await asyncio.sleep(0)
            return get_correlation_id()
        finally:
            reset_correlation_id(token)

    async def run_both():
        return await asyncio.gather(
            run_with_id("CUSTOMER-CORR"),
            run_with_id("ORDER-CORR"),
        )

    results = asyncio.run(run_both())

    assert results == ["CUSTOMER-CORR", "ORDER-CORR"]
