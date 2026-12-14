
import pytest

from retail_data_platform.file_handler import read_customer_file


def test_missing_customer_file():
    with pytest.raises(FileNotFoundError):
        read_customer_file("missing_customers.csv")
