# task2-iplookup

## How to run

Install `requests` and run the script from any directory:

```bash
pip install -r requirements.txt
python ip_lookup.py
```

It reads `ips.txt`, calls `https://ipinfo.io/{ip}/geo`, and writes `ip_locations.csv` and `ip_lookup.log` in the same folder.

## Design decisions

- I used `Path(__file__).parent` to build all file paths so the script finds `ips.txt` and writes its outputs in `task2-iplookup/` even if I run it from the repo root.
- I kept `lookup_city` focused on the HTTP call and validation, returning `(city, status, reason)` so `main` handles all logging and CSV writing in one place.
- I caught `requests.Timeout`, `requests.RequestException`, and `ValueError` separately and checked for empty or missing `city` values so one bad response does not stop the remaining lookups.
- I opened `ip_locations.csv` with `newline=""` and `encoding="utf-8"` to avoid blank rows on Windows.

## Assumptions

- `ips.txt` is checked in and only read by the script (never modified or created by it).
- Each API request uses a 5 second timeout.
- `ip_lookup.log` is overwritten on each run so the log always reflects a single clean run.
- Reserved or bogon addresses come back with HTTP 200 and no `city` field, so they are written as `Unknown`.

## Effort spent

1–2 hours, including implementation, testing, and error handling.
