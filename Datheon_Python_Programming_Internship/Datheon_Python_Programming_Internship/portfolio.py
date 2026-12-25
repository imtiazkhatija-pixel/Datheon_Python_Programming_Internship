"""Simple investment portfolio tracker. Uses entered prices, not live market data."""
import csv
from pathlib import Path

OUTPUT_FILE = Path(__file__).with_name("portfolio_summary.csv")
SAMPLE_FILE = Path(__file__).with_name("data") / "sample_prices.csv"

def load_sample_prices():
    prices = {}
    if SAMPLE_FILE.exists():
        with SAMPLE_FILE.open("r", newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                prices[row["ticker"].upper()] = float(row["current_price"])
    return prices

def get_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt).strip())
            if value <= 0:
                print("Please enter a number greater than zero.")
                continue
            return value
        except ValueError:
            print("Invalid number. Try again.")

def collect_holding(sample_prices):
    ticker = input("\nStock ticker (e.g. AAPL): ").strip().upper()
    while not ticker or not ticker.replace(".", "").isalpha():
        print("Enter a valid ticker symbol.")
        ticker = input("Stock ticker: ").strip().upper()

    buy_price = get_positive_number("Buy price per share ($): ")
    quantity = get_positive_number("Number of shares: ")

    suggested = sample_prices.get(ticker)
    if suggested is not None:
        print(f"Demo price available for {ticker}: ${suggested:.2f}")
        use_sample = input("Use this demo price? (y/n): ").strip().lower()
    else:
        use_sample = "n"

    if use_sample == "y":
        current_price = suggested
    else:
        current_price = get_positive_number("Current price per share ($): ")

    invested = buy_price * quantity
    market_value = current_price * quantity
    gain_loss = market_value - invested
    percent = (gain_loss / invested) * 100
    return {
        "ticker": ticker,
        "buy_price": buy_price,
        "quantity": quantity,
        "current_price": current_price,
        "invested": invested,
        "market_value": market_value,
        "gain_loss": gain_loss,
        "gain_loss_percent": percent,
    }

def save_summary(holdings):
    fields = ["ticker", "buy_price", "quantity", "current_price",
              "invested", "market_value", "gain_loss", "gain_loss_percent"]
    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for item in holdings:
            writer.writerow(item)

def main():
    sample_prices = load_sample_prices()
    holdings = []
    print("\n" + "=" * 64)
    print("                 INVESTMENT PORTFOLIO TRACKER")
    print("=" * 64)
    print("Enter your own prices, or use the clearly marked demo prices.")
    print("This learning project does not provide financial advice or live quotes.")

    while True:
        holdings.append(collect_holding(sample_prices))
        more = input("\nAdd another holding? (y/n): ").strip().lower()
        if more != "y":
            break

    total_invested = sum(item["invested"] for item in holdings)
    total_value = sum(item["market_value"] for item in holdings)
    total_gain = total_value - total_invested
    total_percent = (total_gain / total_invested * 100) if total_invested else 0

    print("\n" + "-" * 88)
    print(f"{'TICKER':<10}{'SHARES':>10}{'BUY/SH':>12}{'NOW/SH':>12}{'VALUE':>14}{'GAIN/LOSS':>16}")
    print("-" * 88)
    for item in holdings:
        print(f"{item['ticker']:<10}{item['quantity']:>10.2f}"
              f"{item['buy_price']:>12.2f}{item['current_price']:>12.2f}"
              f"{item['market_value']:>14.2f}{item['gain_loss']:>16.2f}")
        print(f"  Return: {item['gain_loss_percent']:+.2f}%")
    print("-" * 88)
    print(f"Total invested: ${total_invested:,.2f}")
    print(f"Current value:  ${total_value:,.2f}")
    print(f"Total gain/loss:${total_gain:,.2f} ({total_percent:+.2f}%)")
    save_summary(holdings)
    print(f"\nCSV report saved to: {OUTPUT_FILE.name}")
    print("Note: results depend on the prices entered or selected from demo data.")

if __name__ == "__main__":
    main()
