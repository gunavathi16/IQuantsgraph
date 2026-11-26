from pathlib import Path
import math

import matplotlib

# Use a non-interactive backend so saving works without a display.
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter

DATA = {
    'cash': 942.498,
    'todayCash': 9053.299,
    'Rev00016': 348.8300000005,
    'Rev00013': 31.99993,
    'Rev00015': 92.36,
    'Rev00017': 287.34,
    'Rev00020': 296.1,
    'Rev00018': 47.54,
    'Rev00045': 77.00,
}

REV_TYPES = {
    'Rev00016': {'name': 'Petty cash', 'connectedTo': 'Physical'},
    'Rev00013': {'name': 'Debit card', 'connectedTo': 'HDFC'},
    'Rev00015': {'name': 'PhonePe', 'connectedTo': 'ICICI'},
    'Rev00017': {'name': 'Google pay', 'connectedTo': 'SBI'},
    'Rev00020': {'name': 'UPI', 'connectedTo': 'ICICI'},
    'Rev00018': {'name': 'Credit card', 'connectedTo': 'SBI'},
}

OUTPUT_FILE = "revenue_plot.png"


def get_rev_name(revId: str) -> str:
    """Return the display name for a revenue ID, or 'Unknown' if missing."""
    return REV_TYPES.get(revId, {}).get("name", "Unknown")


def calculate_total(records):
    """Sum all entries whose keys start with 'Rev' without rounding."""
    # 'cash' and 'todayCash' are separate cash summaries, not 'Rev' entries.
    rev_values = [
        value for key, value in records.items() if key.startswith("Rev")
    ]
    return math.fsum(rev_values)


def build_plot_data(records):
    """Collect resolved names and values for 'Rev' entries."""
    names = []
    values = []
    for key, value in records.items():
        if key.startswith("Rev"):
            names.append(get_rev_name(key))
            values.append(value)
    return names, values


def plot_revenue(names, values, output_path):
    """Render and save the revenue bar chart to output_path."""
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(names, values, color="#4C72B1")

    ax.set_title("Revenue by Type")
    ax.set_xlabel("Revenue Type")
    ax.set_ylabel("Amount")
    ax.yaxis.set_major_formatter(FormatStrFormatter("%.3f"))
    if values:
        ax.set_ylim(0, max(values) * 1.12)

    for bar in bars:
        height = bar.get_height()
        ax.annotate(
            f"{height:.3f}",
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9,
        )

    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


def main():
    total = calculate_total(DATA)
    print(f"Total revenue: {total:.3f}")

    names, values = build_plot_data(DATA)
    output_path = Path(__file__).resolve().parent / OUTPUT_FILE
    plot_revenue(names, values, output_path)


if __name__ == "__main__":
    main()
