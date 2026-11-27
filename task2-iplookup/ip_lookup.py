import csv
import logging
from pathlib import Path

import requests

INPUT_FILE = "ips.txt"
OUTPUT_CSV = "ip_locations.csv"
LOG_FILE = "ip_lookup.log"
TIMEOUT = 5


def read_ips(path):
    """Read non-empty IP lines from path."""
    ips = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            ip = line.strip()
            if ip:
                ips.append(ip)
    return ips


def lookup_city(ip):
    """Fetch the city for one IP, returning (city, status, reason)."""
    url = f"https://ipinfo.io/{ip}/geo"
    try:
        resp = requests.get(url, timeout=TIMEOUT)
    except requests.Timeout:
        return "Unknown", "N/A", "request timed out"
    except requests.RequestException as err:
        return "Unknown", "N/A", f"request error: {err}"

    if resp.status_code != 200:
        return "Unknown", resp.status_code, f"HTTP {resp.status_code}"

    try:
        data = resp.json()
    except ValueError:
        return "Unknown", resp.status_code, "invalid JSON response"

    # reserved/bogon IPs return 200 with no city field
    city = ""
    if isinstance(data, dict):
        city = str(data.get("city") or "").strip()

    if not city:
        return "Unknown", resp.status_code, "city missing or empty"

    return city, resp.status_code, None


def write_csv(path, rows):
    # newline="" stops Windows from inserting blank lines between rows
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ip", "city"])
        writer.writerows(rows)


def main():
    base_dir = Path(__file__).parent
    log_path = base_dir / LOG_FILE

    # overwrite the log so each run gives a clean record
    logging.basicConfig(
        filename=log_path,
        filemode="w",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        encoding="utf-8",
    )

    ips = read_ips(base_dir / INPUT_FILE)
    rows = []

    for ip in ips:
        city, status, reason = lookup_city(ip)
        if reason:
            logging.warning("ip=%s status=%s reason=%s", ip, status, reason)
        else:
            logging.info("ip=%s status=%s city=%s", ip, status, city)
        rows.append([ip, city])

    write_csv(base_dir / OUTPUT_CSV, rows)


if __name__ == "__main__":
    main()
