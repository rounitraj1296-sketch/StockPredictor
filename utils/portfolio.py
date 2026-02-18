def simulate_portfolio(initial_investment, predicted_prices):
    future_price = predicted_prices[-1]
    shares = initial_investment / predicted_prices[0]
    future_value = shares * future_price
    profit = future_value - initial_investment

    return round(future_value, 2), round(profit, 2)