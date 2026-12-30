# tip-calculator

Splits a restaurant bill between a number of people, adding a tip percentage.

Negative amounts (bill, tip percent, or people count) are rejected with a clear `ValueError`.

## Requirements

- Python 3 with `pip` (tests use `pytest`)

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Run the tests

From this project folder:

```bash
.venv/bin/python -m pytest tests
```

## Usage

```python
import tip_calculator

result = tip_calculator.split_bill(bill=50.00, people=2, tip_percent=20)
print(result)
# SplitResult(bill=50.0, tip_percent=20.0, tip_amount=10.0, total=60.0, per_person=30.0)
```

`split_bill(bill, people, tip_percent)` returns a `SplitResult` with:

- `tip_amount` – tip added to the bill, rounded to cents
- `total` – bill plus tip, rounded to cents
- `per_person` – total split evenly between `people`, rounded to cents
