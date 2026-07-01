import csv
import datetime

# ── hardcoded price dictionary ────────────────────────────
STOCK_PRICES = {
    "AAPL":  180,
    "TSLA":  250,
    "GOOGL": 175,
    "MSFT":  420,
    "AMZN":  195,
    "NVDA":  875,
    "META":  510,
    "NFLX":  640,
    "AMD":   165,
    "INTC":   30,
}


# ── helpers ───────────────────────────────────────────────
def show_available():
    """Display the list of supported tickers and their prices."""
    print("\nAvailable stocks:")
    print(f"  {'Ticker':<8}  {'Price (USD)':>12}")
    print("  " + "-" * 22)
    for ticker, price in STOCK_PRICES.items():
        print(f"  {ticker:<8}  ${price:>11,.2f}")
    print()


def get_portfolio():
    """Interactively collect stock name + quantity from the user."""
    portfolio = {}   # { ticker: quantity }
    print("Enter stock tickers and quantities (type 'done' when finished, 'list' to see prices).\n")

    while True:
        raw = input("Stock ticker (or 'done'): ").strip().upper()

        if raw == "DONE":
            break
        if raw == "LIST":
            show_available()
            continue
        if raw == "":
            continue
        if raw not in STOCK_PRICES:
            print(f"  '{raw}' is not in the price list. Type 'list' to see available tickers.\n")
            continue

        qty_raw = input(f"  Quantity of {raw}: ").strip()
        try:
            qty = int(qty_raw)
            if qty <= 0:
                raise ValueError
        except ValueError:
            print("  Quantity must be a positive whole number.\n")
            continue

        if raw in portfolio:
            portfolio[raw] += qty
            print(f"  Updated {raw}: now {portfolio[raw]} shares.\n")
        else:
            portfolio[raw] = qty
            print()

    return portfolio


def calculate(portfolio):
    """Return a list of dicts with ticker, price, qty, value."""
    rows = []
    for ticker, qty in portfolio.items():
        price = STOCK_PRICES[ticker]
        value = price * qty
        rows.append({"ticker": ticker, "price": price, "qty": qty, "value": value})
    return rows


def display_results(rows):
    """Pretty-print the portfolio and total to the console."""
    total = sum(r["value"] for r in rows)

    print("\n" + "=" * 50)
    print("  PORTFOLIO SUMMARY")
    print("=" * 50)
    print(f"  {'Ticker':<8} {'Price':>10} {'Qty':>6} {'Value':>12}")
    print("  " + "-" * 40)
    for r in rows:
        print(f"  {r['ticker']:<8} ${r['price']:>9,.2f} {r['qty']:>6,} ${r['value']:>11,.2f}")
    print("  " + "-" * 40)
    print(f"  {'TOTAL':<8} {'':>10} {'':>6} ${total:>11,.2f}")
    print("=" * 50)
    return total


def save_txt(rows, total, filename="portfolio.txt"):
    """Save results to a plain-text file."""
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(filename, "w") as f:
        f.write(f"STOCK PORTFOLIO REPORT\n")
        f.write(f"Generated: {now}\n")
        f.write("=" * 50 + "\n")
        f.write(f"  {'Ticker':<8} {'Price':>10} {'Qty':>6} {'Value':>12}\n")
        f.write("  " + "-" * 40 + "\n")
        for r in rows:
            f.write(f"  {r['ticker']:<8} ${r['price']:>9,.2f} {r['qty']:>6,} ${r['value']:>11,.2f}\n")
        f.write("  " + "-" * 40 + "\n")
        f.write(f"  {'TOTAL':<27} ${total:>11,.2f}\n")
        f.write("=" * 50 + "\n")
    print(f"  Saved to '{filename}'")


def save_csv(rows, total, filename="portfolio.csv"):
    """Save results to a CSV file."""
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Ticker", "Price (USD)", "Quantity", "Value (USD)"])
        for r in rows:
            writer.writerow([r["ticker"], f"{r['price']:.2f}", r["qty"], f"{r['value']:.2f}"])
        writer.writerow([])
        writer.writerow(["Total", "", "", f"{total:.2f}"])
    print(f"  Saved to '{filename}'")


# ── main ──────────────────────────────────────────────────
def main():
    print("=" * 50)
    print("  STOCK PORTFOLIO TRACKER")
    print("=" * 50)
    show_available()

    portfolio = get_portfolio()

    if not portfolio:
        print("No stocks entered. Goodbye.")
        return

    rows = calculate(portfolio)
    total = display_results(rows)

    # ── optional file saving ──────────────────────────────
    print("\nSave results?")
    print("  1  Save as TXT")
    print("  2  Save as CSV")
    print("  3  Save both")
    print("  4  Skip")

    choice = input("\nChoice (1/2/3/4): ").strip()
    print()
    if choice == "1":
        save_txt(rows, total)
    elif choice == "2":
        save_csv(rows, total)
    elif choice == "3":
        save_txt(rows, total)
        save_csv(rows, total)
    else:
        print("  No file saved.")

    print("\nDone!")


if __name__ == "__main__":
    main()
