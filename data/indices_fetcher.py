import yfinance as yf


def get_index_data(symbol):
    try:
        data = yf.download(symbol, period="2d", interval="1m", progress=False)

        if data.empty:
            return None

        latest_price = data["Close"].iloc[-1]
        prev_close = data["Close"].iloc[0]

        change = latest_price - prev_close
        percent = (change / prev_close) * 100

        return {
            "price": round(latest_price, 2),
            "change": round(change, 2),
            "percent": round(percent, 2)
        }

    except:
        return None
