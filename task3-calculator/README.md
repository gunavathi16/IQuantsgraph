# task3-calculator

## How to run

Run the script with Python 3 (no external packages needed):

```bash
python calculator.py
```

Enter your details when prompted. A sample interaction is saved in `sample_run.txt`.

## Design decisions

- I split the script into `get_inputs`, `calculate_commute`, and `show_summary` so input validation, math, and output formatting stay separate and easy to follow.
- I used `decimal.Decimal` instead of `float` for money so amounts calculate cleanly without binary rounding drift, and explicitly checked `is_finite()` to reject `nan` and `inf`.
- I used a shared `read_amount` helper for the four money prompts so zero-allowed and strictly-positive checks follow one path without repeating code.
- I avoided currency symbols in the output so it works reliably on Windows console encodings.

## Assumptions

- Days are treated as calendar days as the brief says, so weekends are not skipped.
- Travel is charged once per day (one-way), not as a round trip.
- Card and wallet balances may be 0, while meal and travel costs and days must be greater than 0.
- Money is calculated using the exact input values and shown rounded to two decimal places.
- Invalid input re-prompts the same question instead of exiting.

## Effort spent

Approximately 1–2 hours, including implementation, testing, input validation, and documentation.
