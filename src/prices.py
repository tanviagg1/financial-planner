import yfinance as yf


def fetch_prices(tickers: list[str]) -> dict[str, float]:
    prices = {}
    failed = []

    data = yf.download(tickers, period="1d", auto_adjust=True, progress=False)

    for ticker in tickers:
        try:
            if len(tickers) == 1:
                price = float(data["Close"].iloc[-1])
            else:
                price = float(data["Close"][ticker].iloc[-1])
            prices[ticker] = price
        except Exception:
            failed.append(ticker)

    if failed:
        print(f"Warning: Could not fetch prices for: {', '.join(failed)}")
        for t in failed:
            prices[t] = None

    return prices
