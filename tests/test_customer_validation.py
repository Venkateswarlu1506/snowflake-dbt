
import pytest

from retail_data_platform.customer_validation import (
    is_valid_customer_id,
)


def test_valid_customer_id():
    assert is_valid_customer_id("CUST001") is True


def test_empty_customer_id():
    assert is_valid_customer_id("") is False


def test_whitespace_customer_id():
    assert is_valid_customer_id("   ") is False


def test_none_customer_id():
    assert is_valid_customer_id(None) is False


@pytest.mark.parametrize(
    "customer_id",
    [123, 0, 12.5, [], {}, True],
)
def test_non_string_customer_id(customer_id):
    assert is_valid_customer_id(customer_id) is False
