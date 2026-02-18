import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
from sklearn.preprocessing import MinMaxScaler


def lstm_predict(data, days=5):

    # Need minimum 60 data points
    if len(data) < 70:
        # Not enough data → fallback to simple forecast
        last_price = data["Close"].iloc[-1]
        return np.array([last_price for _ in range(days)])

    close_prices = data["Close"].values.reshape(-1, 1)

    scaler = MinMaxScaler()
    scaled = scaler.fit_transform(close_prices)

    X, y = [], []
    for i in range(60, len(scaled)):
        X.append(scaled[i-60:i])
        y.append(scaled[i])

    X, y = np.array(X), np.array(y)

    model = Sequential([
        LSTM(50, return_sequences=False, input_shape=(60, 1)),
        Dense(1)
    ])

    model.compile(optimizer="adam", loss="mse")
    model.fit(X, y, epochs=3, batch_size=16, verbose=0)

    last_60 = scaled[-60:]
    predictions = []

    for _ in range(days):
        pred = model.predict(last_60.reshape(1, 60, 1), verbose=0)
        predictions.append(pred[0][0])
        last_60 = np.append(last_60[1:], pred)

    predictions = scaler.inverse_transform(
        np.array(predictions).reshape(-1, 1)
    )

    return predictions.flatten()
