from dataclasses import dataclass


@dataclass
class CompoundInterestCalculator:
    """Calculator for discrete compound interest over a number of periods."""

    principal: float
    rate: float  # e.g. 0.05 for 5%

    def __post_init__(self) -> None:
        """Validate that principal and rate are sensible values."""
        if not isinstance(self.principal, (int, float)):
            raise TypeError(f"principal must be a number, got {type(self.principal).__name__}")
        if not isinstance(self.rate, (int, float)):
            raise TypeError(f"rate must be a number, got {type(self.rate).__name__}")
        if self.principal < 0:
            raise ValueError(f"principal must be non-negative, got {self.principal}")

    def calculate_future_value(self, years: int) -> float:
        """Return the compounded value after a given number of years.

        Uses the formula: future_value = principal * (1 + rate) ** years

        Args:
            years: Non-negative integer number of compounding periods.

        Raises:
            TypeError: If years is not an integer.
            ValueError: If years is negative.

        Returns:
            The future value as a float.
        """
        if not isinstance(years, int):
            raise TypeError(f"years must be an integer, got {type(years).__name__}")
        if years < 0:
            raise ValueError(f"years must be non-negative, got {years}")

        future_value = float(self.principal) * (1 + self.rate) ** years
        return float(future_value)


def most(L):
    if L == []:
        return None
    mx = 0
    val = L[0]
    for x in L:
        c = L.count(x)
        if c > mx:
            mx = c
            val = x
    return val


def not_in_b_case_insnstv(a, b):
    B = []
    for z in b:
        try:
            B.append(z.lower())
        except:
            B.append(str(z).lower())
    out = []
    for ITEM in a:
        try:
            if ITEM.lower() not in B:
                out.append(ITEM)
        except:
            if str(ITEM).lower() not in B:
                out.append(ITEM)
    return out


if __name__ == "__main__":
    print(most([1, 2, 2, 3, 3, 3, 2]))
    print(not_in_b_case_insnstv(
        ['Apple', 'banana', 'Cherry'], ['BANANA', 'pear']))
