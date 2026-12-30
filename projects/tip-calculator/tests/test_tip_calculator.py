import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import pytest
import tip_calculator


def test_splits_evenly_without_tip():
    result = tip_calculator.split_bill(bill=100.0, people=4, tip_percent=0)
    assert result.tip_amount == 0
    assert result.total == 100.0
    assert result.per_person == 25.0


def test_splits_with_tip():
    result = tip_calculator.split_bill(bill=50.00, people=2, tip_percent=20)
    assert result.tip_amount == 10.0
    assert result.total == 60.0
    assert result.per_person == 30.0


def test_rounds_to_cents():
    result = tip_calculator.split_bill(bill=10.00, people=3, tip_percent=0)
    assert result.per_person == pytest.approx(3.33)


def test_zero_bill_is_allowed():
    result = tip_calculator.split_bill(bill=0, people=2, tip_percent=15)
    assert result.total == 0
    assert result.per_person == 0


@pytest.mark.parametrize(
    "bill,people,percent",
    [(-0.01, 2, 10), (-100, 1, 0), (50.0, 2, -20), (50.0, 2, -0.5)],
)
def test_negative_amounts_are_rejected(bill, people, percent):
    with pytest.raises(ValueError, match="must not be negative"):
        tip_calculator.split_bill(bill=bill, people=people, tip_percent=percent)


@pytest.mark.parametrize(
    "bill,people,percent",
    [(50.0, 0, 10), (50.0, -3, 10)],
)
def test_invalid_people_are_rejected(bill, people, percent):
    with pytest.raises(ValueError):
        tip_calculator.split_bill(bill=bill, people=people, tip_percent=percent)


@pytest.mark.parametrize("bill", ["50.00", None, True, [50]])
def test_non_numeric_bill_is_rejected(bill):
    with pytest.raises(ValueError, match="must be a number"):
        tip_calculator.split_bill(bill=bill, people=2, tip_percent=10)


def test_non_numeric_people_is_rejected():
    with pytest.raises(ValueError, match="people must be an integer"):
        tip_calculator.split_bill(bill=50.0, people=2.5, tip_percent=10)
