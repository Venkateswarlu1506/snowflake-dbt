
def is_valid_customer_id(customer_id: str) -> bool:
    """
    Check whether a customer ID is a non-empty string.

    Returns:
        True if the ID contains non-whitespace characters,
        otherwise False.
    """
    if not isinstance(customer_id, str):
        return False

    return bool(customer_id.strip())
