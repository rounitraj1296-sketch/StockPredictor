def backtest_strategy(data):
    data = data.copy()

    data["MA"] = data["Close"].rolling(20).mean()
    data["Signal"] = 0

    data.loc[data["Close"] > data["MA"], "Signal"] = 1
    data["Returns"] = data["Close"].pct_change()
    data["Strategy"] = data["Returns"] * data["Signal"].shift(1)

    strategy_return = data["Strategy"].sum() * 100
    buy_hold_return = data["Returns"].sum() * 100

    return round(strategy_return, 2), round(buy_hold_return, 2)
