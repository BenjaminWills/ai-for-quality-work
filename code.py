from collections import Counter
from typing import Any, Iterable, List, Optional, TypeVar

T = TypeVar("T")


def most_frequent(items: Iterable[T]) -> Optional[T]:
    """Return the most frequent element from ``items`` or ``None`` if empty.

    Uses ``collections.Counter`` for an O(n) implementation.
    """
    items_list = list(items)
    if not items_list:
        return None
    return Counter(items_list).most_common(1)[0][0]


def exclude_case_insensitive(a: Iterable[Any], b: Iterable[Any]) -> List[Any]:
    """Return elements from ``a`` not present in ``b`` (case-insensitive).

    Comparison is performed on the lowercase string representation of each
    element.
    """
    b_lower = {str(x).lower() for x in b}
    return [item for item in a if str(item).lower() not in b_lower]


def future_value(start: float, rate: float, years: int) -> float:
    """Compute future value after annual compounding.

    ``rate`` is a decimal (e.g. 0.05 for 5%). ``years`` is converted to an
    integer; a ``ValueError`` is raised for invalid values.
    """
    try:
        years_int = int(years)
    except (TypeError, ValueError) as exc:
        raise ValueError(
            "years must be an integer or convertible to int") from exc

    return float(start) * (1 + rate) ** years_int


# Compatibility aliases for existing callers
most = most_frequent
not_in_b_case_insensitive = exclude_case_insensitive
fin = future_value


if __name__ == "__main__":
    print(most_frequent([1, 2, 2, 3, 3, 3, 2]))
    print(exclude_case_insensitive(
        ["Apple", "banana", "Cherry"], ["BANANA", "pear"]))
    print(future_value(1000, 0.05, 3))
