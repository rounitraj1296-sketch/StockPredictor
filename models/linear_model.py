import numpy as np
from sklearn.linear_model import LinearRegression


def linear_regression_predict(data, days=5):
    data = data.copy()
    data["Index"] = np.arange(len(data))

    X = data[["Index"]]
    y = data["Close"]

    model = LinearRegression()
    model.fit(X, y)

    future_index = np.arange(len(data), len(data) + days).reshape(-1, 1)
    predictions = model.predict(future_index)

    return predictions, model