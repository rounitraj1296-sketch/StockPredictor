import streamlit as st
import pandas as pd
import time
from datetime import datetime
import pytz
import yfinance as yf

from data.stock_fetcher import (
    resolve_symbol_from_name,
    get_financial_ratios,
    get_news_sentiment,
    fetch_multiple_stocks
)

from visualization.charts import plot_candlestick, risk_gauge
from llm.groq_analyzer import analyze_stock_with_ai


# ==========================================
# REAL-TIME MARKET STATUS CHECK (India NSE)
# ==========================================
def is_market_open():
    india = pytz.timezone("Asia/Kolkata")
    now = datetime.now(india)

    if now.weekday() >= 5:
        return False

    market_open = now.replace(hour=9, minute=15, second=0, microsecond=0)
    market_close = now.replace(hour=15, minute=30, second=0, microsecond=0)

    time_check = market_open <= now <= market_close

    try:
        ticker = yf.Ticker("^NSEI")
        data = ticker.history(period="1d", interval="1m")
        live_check = not data.empty
    except:
        live_check = False

    return time_check and live_check


# ==========================================
# REAL-TIME INDEX FETCH (1-minute data)
# ==========================================
def get_index_live(symbol):
    try:
        ticker = yf.Ticker(symbol)
        data = ticker.history(period="1d", interval="1m")

        if not data.empty and len(data) >= 2:
            latest = data["Close"].iloc[-1]
            prev = data["Close"].iloc[-2]
            change = latest - prev
            percent = (change / prev) * 100
            return round(latest, 2), round(change, 2), round(percent, 2)
    except:
        pass

    return None, None, None


# ==========================================
# MAIN APP
# ==========================================
def run_app():

    st.title("📈 AI Stock Predictor and Analyzer")

    india = pytz.timezone("Asia/Kolkata")
    current_time = datetime.now(india)

    if is_market_open():
        st.success(f"🟢 Market is OPEN | IST: {current_time.strftime('%H:%M:%S')}")
    else:
        st.error(f"🔴 Market is CLOSED | IST: {current_time.strftime('%H:%M:%S')}")

    live_mode = st.toggle("🔴 Enable Live Mode")

    st.divider()

    # ==========================
    # Real-Time Market Overview
    # ==========================
    st.subheader("📊 Market Overview")

    col1, col2, col3 = st.columns(3)

    nifty_price, nifty_change, nifty_percent = get_index_live("^NSEI")
    sensex_price, sensex_change, sensex_percent = get_index_live("^BSESN")
    banknifty_price, banknifty_change, banknifty_percent = get_index_live("^NSEBANK")

    with col1:
        if nifty_price is not None:
            st.metric("NIFTY 50", nifty_price, f"{nifty_change} ({nifty_percent}%)")
        else:
            st.metric("NIFTY 50", "N/A")

    with col2:
        if sensex_price is not None:
            st.metric("SENSEX", sensex_price, f"{sensex_change} ({sensex_percent}%)")
        else:
            st.metric("SENSEX", "N/A")

    with col3:
        if banknifty_price is not None:
            st.metric("BANK NIFTY", banknifty_price, f"{banknifty_change} ({banknifty_percent}%)")
        else:
            st.metric("BANK NIFTY", "N/A")

    st.divider()

    # ==========================
    # Multi Stock Comparison
    # ==========================
    st.subheader("📊 Multi-Stock Comparison")

    compare_input = st.text_input("Enter stock names separated by comma")

    if st.button("Compare Stocks"):

        if compare_input:
            stocks = compare_input.split(",")
            resolved = []

            for stock in stocks:
                symbol = resolve_symbol_from_name(stock.strip())
                if symbol:
                    resolved.append(symbol)

            if resolved:
                data_multi = yf.download(
                    resolved,
                    period="1y",
                    progress=False
                )["Close"]

                st.line_chart(data_multi)
            else:
                st.warning("No valid stocks found.")

    st.divider()

    # ==========================
    # Single Stock Search
    # ==========================
    st.subheader("🔍 Search Stock")

    query = st.text_input("Search Company Name")

    if st.button("Search Stock"):

        symbol = resolve_symbol_from_name(query)

        if not symbol:
            st.warning("No matching stocks found.")
            return

        st.session_state.selected_symbol = symbol

    if "selected_symbol" not in st.session_state:
        return

    symbol = st.session_state.selected_symbol

    ticker = yf.Ticker(symbol)
    info = ticker.info

    col_logo, col_price = st.columns([1, 4])

    with col_logo:
        logo = info.get("logo_url")
        if logo:
            st.image(logo, width=70)

    with col_price:
        name = info.get("shortName", symbol)
        current_price = info.get("currentPrice")
        prev_close = info.get("previousClose")

        st.markdown(f"### {name}")

        if current_price:
            st.markdown(f"## ₹ {current_price}")

        if current_price and prev_close:
            change = current_price - prev_close
            percent = (change / prev_close) * 100

            if change > 0:
                st.success(f"+{round(change,2)} ({round(percent,2)}%) 1D")
            elif change < 0:
                st.error(f"{round(change,2)} ({round(percent,2)}%) 1D")
            else:
                st.info("0.00 (0.00%) 1D")

    exchange = "NSE" if ".NS" in symbol else "BSE" if ".BO" in symbol else ""
    if exchange:
        st.caption(f"Exchange: {exchange}")

    st.divider()

    timeframe = st.radio(
        "Select Timeframe",
        ["1D", "1W", "1M", "3M", "6M", "1Y", "5Y", "ALL"],
        horizontal=True
    )

    period_map = {
        "1D": "1d",
        "1W": "5d",
        "1M": "1mo",
        "3M": "3mo",
        "6M": "6mo",
        "1Y": "1y",
        "5Y": "5y",
        "ALL": "max"
    }

    if st.button("Analyze") or (live_mode and is_market_open()):

        data = ticker.history(period=period_map[timeframe])

        if data.empty:
            st.error("No data found.")
            return

        st.session_state.stock_data = data

    if "stock_data" not in st.session_state:
        return

    data = st.session_state.stock_data

    st.subheader("📊 Price Chart")
    plot_candlestick(data)

    st.subheader("📊 Financial Ratios")

    ratios = get_financial_ratios(symbol)

    col1, col2, col3 = st.columns(3)
    col1.metric("PE Ratio", ratios.get("PE Ratio"))
    col2.metric("EPS", ratios.get("EPS"))
    col3.metric("Market Cap", ratios.get("Market Cap"))

    st.write("Sector:", ratios.get("Sector"))

    st.subheader("📰 Latest News Sentiment")

    sentiment = get_news_sentiment(symbol)

    if sentiment["label"] == "Positive":
        st.success(f"Overall Sentiment: Positive 😊 (Score: {sentiment['score']})")
    elif sentiment["label"] == "Negative":
        st.error(f"Overall Sentiment: Negative 😟 (Score: {sentiment['score']})")
    elif sentiment["label"] == "Neutral":
        st.info(f"Overall Sentiment: Neutral 😐 (Score: {sentiment['score']})")
    else:
        st.warning("No recent news available.")

    if sentiment["headlines"]:
        st.markdown("### 📰 Recent Headlines:")
        for h in sentiment["headlines"]:
            st.write("•", h)

    st.subheader("⚠️ Risk Gauge")

    volatility = data["Close"].pct_change().std() * 100
    risk_gauge(volatility)

    # ==========================
    # ENHANCED AI INVESTMENT SUGGESTION
    # ==========================
    st.subheader("🤖 AI Investment Suggestion")

    latest = data["Close"].iloc[-1]
    ma20 = data["Close"].rolling(20).mean().iloc[-1]
    ma50 = data["Close"].rolling(50).mean().iloc[-1]
    sentiment_label = sentiment["label"]

    trend_short = "above" if latest > ma20 else "below"
    trend_medium = "above" if latest > ma50 else "below"

    if latest > ma20 and sentiment_label == "Positive":

        st.success("📈 BUY Recommendation")

        st.markdown(f"""
• Stock is trading **above 20-day MA** (short-term bullish signal).  
• Price is **{trend_medium} 50-day MA** (medium-term trend).  
• News sentiment is **Positive**, supporting upward movement.  
• Volatility: **{round(volatility,2)}%** (moderate risk).

📌 Momentum and sentiment are aligned. This suggests potential continuation of the current upward trend.
""")

    elif latest < ma20 and sentiment_label == "Negative":

        st.error("📉 SELL Recommendation")

        st.markdown(f"""
• Stock is trading **below 20-day MA** (short-term weakness).  
• Price is **{trend_medium} 50-day MA** (medium-term trend).  
• News sentiment is **Negative**, increasing downside pressure.  
• Volatility: **{round(volatility,2)}%** (elevated risk).

📌 Technical and sentiment indicators both suggest bearish conditions.
""")

    else:

        st.warning("⚖️ HOLD Recommendation")

        st.markdown(f"""
• Stock is **{trend_short} 20-day MA**.  
• Medium-term trend is **{trend_medium} 50-day MA**.  
• Sentiment is **{sentiment_label}**.  
• Volatility: **{round(volatility,2)}%**.

📌 Signals are mixed. Waiting for confirmation breakout or breakdown is advisable.
""")

    st.subheader("💬 Ask AI About This Stock")

    user_question = st.text_input("Ask your question")

    if st.button("Ask AI") and user_question:
        try:
            ai_response = analyze_stock_with_ai(symbol, ratios, sentiment)
        except RuntimeError as error:
            st.error(str(error))
        else:
            st.markdown(ai_response)

    st.subheader("💼 Portfolio Tracker")

    if "portfolio" not in st.session_state:
        st.session_state.portfolio = {}

    investment = st.number_input("Investment Amount", min_value=1000)

    col_add, col_clear = st.columns(2)

    if col_add.button("Add to Portfolio"):
        st.session_state.portfolio[symbol] = investment

    if col_clear.button("Clear Portfolio"):
        st.session_state.portfolio = {}

    if st.session_state.portfolio:
        portfolio_df = pd.DataFrame(
            list(st.session_state.portfolio.items()),
            columns=["Stock", "Investment"]
        )
        st.dataframe(portfolio_df)

    if live_mode and is_market_open():
        time.sleep(30)
        st.rerun()

