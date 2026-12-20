# MSME AI Cash-Flow Forecaster

**Practical AI tool for Indian MSMEs to forecast short-term cash flow and estimate working capital needs.**

## The Problem

Indian Micro, Small, and Medium Enterprises (MSMEs) often operate with thin margins and irregular cash inflows. Common pain points include:

- Delayed payments from customers (especially via UPI or invoices)
- Unpredictable GST liabilities that hit cash reserves
- Difficulty securing timely working capital or short-term credit
- Manual tracking of bank statements, UPI transactions, and GST returns that fails to give early warning of cash shortages

A single missed payroll or supplier payment can stall operations. Most MSME owners lack simple, affordable tools that turn raw transaction data into actionable 7- to 30-day cash forecasts.

## The Solution

This project provides a lightweight, explainable starter system that:

1. Ingests simplified UPI / bank transaction histories and recent GST summary data
2. Detects recurring patterns (salary credits, supplier payments, tax outflows)
3. Generates a short-term cash-flow forecast (next 14–30 days)
4. Estimates a working-capital buffer recommendation
5. Flags high-risk periods and suggests practical next steps (e.g., follow up on receivables, delay non-critical expenses, or explore invoice discounting)

The current implementation is a pure-Python prototype that runs offline on sample or user-supplied data. It is designed to be extended with real bank/UPI APIs, GSTN data, or lightweight ML models.

## Features (Starter Version)

- Pattern-based inflow/outflow classification
- Simple moving-average and seasonal adjustment for forecasting
- Working-capital requirement calculator
- Risk alerts for negative projected balance
- Clear, commented code that MSME founders or developers can adapt

## Usage

### Prerequisites
- Python 3.9+
- No external dependencies for the starter script (stdlib only)

### Run the demo
```bash
python cashflow_forecaster.py
```

The script uses built-in sample data that mimics a typical small trading MSME. It prints:
- Detected recurring patterns
- 14-day daily cash forecast
- Recommended working-capital buffer
- Risk alerts and suggestions

### Use your own data
Edit the `SAMPLE_TRANSACTIONS` and `GST_SUMMARY` lists in `cashflow_forecaster.py` or extend the script to read from a CSV.

## Roadmap Ideas

- CSV / Excel upload for bank statements
- Integration with popular Indian accounting tools or UPI statement exports
- Simple ML model for improved pattern detection
- GST liability estimator from GSTR-1 / GSTR-3B summaries
- Export of forecast as PDF or WhatsApp-friendly summary

## License

MIT — free for personal, educational, and commercial use by MSMEs and developers.

---

*Built to help Indian MSME founders gain clearer visibility into their cash position and make better short-term decisions.*
