# task1-revenue

## How to run

Install the dependency and run the script from any directory:

```bash
pip install -r requirements.txt
python revenue.py
```

It prints the total revenue (`1181.170`) to stdout and saves `revenue_plot.png` next to `revenue.py`.

## Design decisions

- I kept `DATA`, `REV_TYPES`, and `OUTPUT_FILE` as module-level constants and split the logic into small functions (`get_rev_name`, `calculate_total`, `build_plot_data`, `plot_revenue`, `main`) so each piece is easy to read and test on its own.
- I used `REV_TYPES.get(revId, {}).get("name", "Unknown")` in `get_rev_name` so missing IDs never raise `KeyError`.
- I used `math.fsum` to reduce floating-point summation drift and formatted numbers with `:.3f` / `FormatStrFormatter("%.3f")` only when displaying them.
- I used `Path(__file__).resolve().parent` for the output path and set matplotlib's `Agg` backend so the script saves the PNG next to itself even on a headless machine or when run from another directory.

## Assumptions

- `cash` and `todayCash` are excluded because their keys don't begin with `'Rev'`.
- `Rev00045` is not in `revTypes`, so it is included in both the total and the bar chart labelled as `'Unknown'`.
- The total is rounded only for display (`1181.170`), while summation uses the raw input values.

## Effort spent

About 45 minutes writing the script, checking the float formatting, and verifying the saved chart output.
