#!/usr/bin/env python3
"""
MSME AI Cash-Flow Forecaster
Starter prototype for Indian MSMEs.

Analyzes simplified UPI/bank transactions + GST summary
to produce a 14-day cash forecast and working-capital estimate.

No external dependencies — pure Python stdlib.
"""

from datetime import datetime, timedelta
from collections import defaultdict
from statistics import mean

# ---------------------------------------------------------------------------
# Sample data — replace with real CSV/JSON for production use
# ---------------------------------------------------------------------------

# Each transaction: (date, amount, description, type_hint)
# Positive = inflow, Negative = outflow
SAMPLE_TRANSACTIONS = [
    ("2026-12-01", 85000, "UPI from Retail Customer A", "inflow"),
    ("2026-12-02", -42000, "Supplier payment - Raw material", "outflow"),
    ("2026-12-03", 12000, "UPI from Customer B", "inflow"),
    ("2026-12-05", -8500, "GST payment (Nov liability)", "tax"),
    ("2026-12-06", 65000, "UPI bulk from Marketplace", "inflow"),
    ("2026-12-08", -18000, "Salary payment", "outflow"),
    ("2026-12-10", 28000, "UPI from Customer C", "inflow"),
    ("2026-12-12", -3500, "Electricity & utilities", "outflow"),
    ("2026-12-15", 41000, "UPI from Customer A", "inflow"),
    ("2026-12-16", -9000, "GST advance / interest", "tax"),
    ("2026-12-18", 19000, "UPI from Customer D", "inflow"),
    ("2026-12-19", -15000, "Supplier payment", "outflow"),
]

# Recent GST summary (simplified)
GST_SUMMARY = {
    "last_month_liability": 12500,
    "average_monthly_liability": 11000,
    "next_due_date": "2027-01-20",
}

# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

def parse_date(date_str: str) -> datetime:
    return datetime.strptime(date_str, "%Y-%m-%d")

def classify_patterns(transactions):
    """Group transactions by rough category and compute averages."""
    categories = defaultdict(list)
    for date_str, amount, desc, hint in transactions:
        key = hint
        categories[key].append(amount)
    
    stats = {}
    for cat, amounts in categories.items():
        stats[cat] = {
            "count": len(amounts),
            "total": sum(amounts),
            "average": mean(amounts) if amounts else 0,
        }
    return stats

def generate_forecast(transactions, days=14, starting_balance=45000):
    """Simple pattern-based forecast."""
    stats = classify_patterns(transactions)
    
    # Rough daily averages (very simplified)
    daily_inflow = stats.get("inflow", {}).get("average", 0) * 0.4   # conservative
    daily_outflow = abs(stats.get("outflow", {}).get("average", 0)) * 0.35
    daily_tax = abs(stats.get("tax", {}).get("average", 0)) * 0.1
    
    forecast = []
    balance = starting_balance
    today = datetime(2026, 12, 20)  # reference date
    
    for i in range(days):
        day = today + timedelta(days=i)
        # Apply a light weekly pattern (more activity mid-week)
        weekday_factor = 1.15 if day.weekday() < 5 else 0.7
        
        inflow = daily_inflow * weekday_factor
        outflow = daily_outflow * weekday_factor
        tax = daily_tax if day.day in (5, 20) else 0  # approximate GST dates
        
        net = inflow - outflow - tax
        balance += net
        
        forecast.append({
            "date": day.strftime("%Y-%m-%d"),
            "inflow": round(inflow),
            "outflow": round(outflow),
            "tax": round(tax),
            "net": round(net),
            "balance": round(balance),
        })
    return forecast, stats

def working_capital_estimate(forecast, gst_summary):
    """Estimate recommended buffer."""
    balances = [f["balance"] for f in forecast]
    min_balance = min(balances)
    avg_balance = mean(balances)
    
    # Buffer = enough to cover the lowest projected point + one month GST
    recommended_buffer = max(0, -min_balance) + gst_summary["average_monthly_liability"]
    
    return {
        "min_projected_balance": round(min_balance),
        "avg_projected_balance": round(avg_balance),
        "recommended_buffer": round(recommended_buffer),
        "gst_cushion": gst_summary["average_monthly_liability"],
    }

def risk_alerts(forecast, wc):
    """Generate simple alerts."""
    alerts = []
    for f in forecast:
        if f["balance"] < 10000:
            alerts.append(f"⚠️  Low balance on {f['date']}: ₹{f['balance']:,}")
    if wc["recommended_buffer"] > 30000:
        alerts.append("📊  Consider arranging short-term working capital or accelerating receivables.")
    if not alerts:
        alerts.append("✅  Cash position looks manageable for the next 14 days.")
    return alerts

# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("=" * 60)
    print("MSME AI Cash-Flow Forecaster  |  20 Dec 2026")
    print("=" * 60)
    print()
    
    forecast, stats = generate_forecast(SAMPLE_TRANSACTIONS, days=14, starting_balance=45000)
    wc = working_capital_estimate(forecast, GST_SUMMARY)
    alerts = risk_alerts(forecast, wc)
    
    print("Detected Patterns (from sample data)")
    print("-" * 40)
    for cat, s in stats.items():
        print(f"  {cat.capitalize():<10}  count={s['count']:>2}  avg=₹{s['average']:>8,.0f}")
    print()
    
    print("14-Day Cash Forecast (starting balance ₹45,000)")
    print("-" * 60)
    print(f"{'Date':<12} {'Inflow':>10} {'Outflow':>10} {'Tax':>8} {'Balance':>12}")
    for f in forecast:
        print(f"{f['date']:<12} {f['inflow']:>10,} {f['outflow']:>10,} {f['tax']:>8,} {f['balance']:>12,}")
    print()
    
    print("Working Capital Estimate")
    print("-" * 40)
    print(f"  Minimum projected balance : ₹{wc['min_projected_balance']:,}")
    print(f"  Average projected balance : ₹{wc['avg_projected_balance']:,}")
    print(f"  Recommended buffer        : ₹{wc['recommended_buffer']:,}")
    print(f"  (includes GST cushion of  : ₹{wc['gst_cushion']:,})")
    print()
    
    print("Risk Alerts & Suggestions")
    print("-" * 40)
    for alert in alerts:
        print(f"  {alert}")
    print()
    print("Next steps: Replace SAMPLE_TRANSACTIONS with your real UPI/bank data.")
    print("            Consider invoice follow-ups or short-term credit if buffer is high.")
    print("=" * 60)

if __name__ == "__main__":
    main()
