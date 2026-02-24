"""Utility functions for data analysis and financial calculations."""

from collections import Counter


def find_most_common_item(items: list[int]) -> int:
    """
    Return the most frequently occurring integer in the list.

    Args:
        items: A list of integers to analyze

    Returns:
        The most frequent integer

    Raises:
        ValueError: If the list is empty
    """
    if not items:
        raise ValueError("Cannot find most frequent element in an empty list")

    most_common_element = Counter(items).most_common(1)[0][0]
    return most_common_element


def find_items_not_in_list_case_insensitive(
    items_to_check: list[str], excluded_items: list[str]
) -> list[str]:
    """
    Return items from items_to_check not found in excluded_items (case-insensitive).

    Args:
        items_to_check: List of items to filter
        excluded_items: List of items to exclude

    Returns:
        List of items from items_to_check not in excluded_items (case-insensitive)

    Raises:
        TypeError: If inputs are not lists
    """
    if not isinstance(items_to_check, list) or not isinstance(excluded_items, list):
        raise TypeError("Both arguments must be lists")

    # Normalize excluded items to lowercase for comparison
    normalized_excluded = {str(item).lower() for item in excluded_items}

    # Filter items not in excluded list (case-insensitive)
    return [
        item for item in items_to_check
        if str(item).lower() not in normalized_excluded
    ]


def calculate_compound_interest(
    principal: float, annual_rate: float, years: int
) -> float:
    """
    Calculate compound interest using the formula A = P(1 + r)^t.

    Args:
        principal: Initial amount (must be positive)
        annual_rate: Annual interest rate as decimal (e.g., 0.05 for 5%)
        years: Number of years (must be non-negative)

    Returns:
        Final amount after compound interest

    Raises:
        ValueError: If principal is negative, rate is negative, or years is negative
    """
    if principal < 0:
        raise ValueError("Principal must be non-negative")
    if annual_rate < 0:
        raise ValueError("Annual rate must be non-negative")
    if years < 0:
        raise ValueError("Years must be non-negative")

    return principal * ((1 + annual_rate) ** years)


if __name__ == "__main__":
    print(find_most_common_item([1, 2, 2, 3, 3, 3, 2]))
    print(find_items_not_in_list_case_insensitive(
        ['Apple', 'banana', 'Cherry'], ['BANANA', 'pear']))
    print(calculate_compound_interest(1000, 0.05, 3))
