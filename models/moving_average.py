def moving_average_predict(data, window=20):
    return data["Close"].rolling(window=window).mean()