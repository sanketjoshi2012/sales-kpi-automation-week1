import csv
from collections import defaultdict
from pathlib import Path


def load_deals(path):
    """Read deals from CSV and normalize numeric fields."""
    # Create an empty list to store each CSV row as a dictionary.
    deals = []

    # Open the CSV file safely (auto-closes after this block).
    with open(path, "r", encoding="utf-8") as f:
        # DictReader converts each row into a dict:
        # {"deal_id": "...", "region": "...", ...}
        reader = csv.DictReader(f)

        # Loop through each row in the file.
        for row in reader:
            # Convert deal_value from string to float so math works later.
            row["deal_value"] = float(row["deal_value"])

            # Add cleaned row to our list.
            deals.append(row)

    # Return all rows to the caller.
    return deals


def summarize_kpis(deals):
    """Print a simple KPI summary used in analyst interviews."""
    # Count top-line metrics for interview-style KPI reporting.
    total_deals = len(deals)
    won_count = 0
    won_revenue = 0
    revenue_by_region = defaultdict(float)

    # Accumulate only won-deal metrics.
    for deal in deals:
        if deal["status"] == "won":
            won_count += 1
            won_revenue += deal["deal_value"]
            revenue_by_region[deal["region"]] += deal["deal_value"]

    # Guard divisions to avoid ZeroDivisionError on empty datasets.
    win_rate = (won_count / total_deals * 100) if total_deals else 0
    avg_won_deal = (won_revenue / won_count) if won_count else 0

    # Console output keeps this script beginner-friendly and testable.
    print("Sales KPI Report")
    print("-" * 30)
    print(f"Total Deals: {total_deals}")
    print(f"Won Deals: {won_count}")
    print(f"Win Rate: {win_rate:.1f}%")
    print(f"Won revenue: EUR {won_revenue:,.0f}")
    print(f"Average won deal: EUR {avg_won_deal:,.0f}")
    print("\nWon revenue by Region:")
    for region, revenue in sorted(revenue_by_region.items()):
        print(f"{region}: EUR {revenue:,.0f}")


if __name__ == "__main__":
    # Build file path relative to this script so it works from any terminal cwd.
    base_dir = Path(__file__).parent
    data_file = base_dir / "data" / "deals.csv"
    deals = load_deals(data_file)
    summarize_kpis(deals)