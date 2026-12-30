"""Split a bill between people, adding a tip percentage."""
from dataclasses import dataclass


def _check_amount(value, name):
    """Return value as a float, rejecting non-numbers and negatives."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number, got {value!r}")
    if value < 0:
        raise ValueError(f"{name} must not be negative, got {value}")
    return float(value)


@dataclass(frozen=True)
class SplitResult:
    """Outcome of splitting a bill between people."""

    bill: float
    tip_percent: float
    tip_amount: float
    total: float
    per_person: float


def split_bill(bill, people, tip_percent):
    """Split a bill between `people`, adding a `tip_percent` percent tip.

    Returns a SplitResult whose amounts are rounded to cents.
    Raises ValueError for negative or invalid amounts, or a people
    count that is not a positive integer.
    """
    amount = _check_amount(bill, "bill")
    percent = _check_amount(tip_percent, "tip_percent")
    if not isinstance(people, int) or isinstance(people, bool):
        raise ValueError(f"people must be an integer, got {people!r}")
    if people < 1:
        raise ValueError(f"people must be at least 1, got {people}")
    tip_amount = round(amount * percent / 100, 2)
    total = round(amount + tip_amount, 2)
    return SplitResult(
        bill=amount,
        tip_percent=percent,
        tip_amount=tip_amount,
        total=total,
        per_person=round(total / people, 2),
    )
