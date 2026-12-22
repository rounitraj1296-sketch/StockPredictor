# 📈 AI Stock Trading Dashboard

An AI-powered Stock Analysis and Trading Dashboard built using **Streamlit**, integrating real-time stock data, technical indicators, sentiment analysis, and AI-driven investment suggestions.

This project provides a complete end-to-end stock analysis system including:

- 📊 Real-time Market Overview
- 📈 Interactive Stock Charts
- 🤖 AI Investment Suggestions
- 📰 News Sentiment Analysis
- 📉 Risk Gauge (Volatility Analysis)
- 📊 Multi-Stock Comparison
- 💼 Portfolio Tracker
- ⏱ Live Market Status Detection

---

## 🚀 Features

### 1️⃣ Real-Time Market Overview
Displays live values of:
- NIFTY 50
- SENSEX
- BANK NIFTY

Uses `yfinance` 1-minute interval data (when market is open) and daily fallback when closed.

---

### 2️⃣ Market Status Detection
Detects if the Indian Stock Market (NSE) is:
- 🟢 OPEN
- 🔴 CLOSED

Based on:
- IST Time (Asia/Kolkata timezone)
- Weekday check
- Real-time ticker validation

---

### 3️⃣ Stock Search & Analysis
Users can:
- Search company name
- View live price
- See 1D price change
- Choose timeframes (1D → ALL)
- Analyze stock trends

---

### 4️⃣ Technical Analysis
Includes:
- 20-day Moving Average
- 50-day Moving Average
- Volatility Calculation
- Risk Gauge Visualization

---

### 5️⃣ AI Investment Suggestion Engine
Generates:
- BUY / SELL / HOLD recommendation
- Short-term trend analysis
- Medium-term trend analysis
- Sentiment integration
- Volatility-based risk commentary

Combines:
- Technical indicators
- Financial ratios
- Market sentiment
- Statistical volatility

---

### 6️⃣ News Sentiment Analysis
Analyzes latest headlines and classifies sentiment as:
- Positive
- Negative
- Neutral

Provides overall sentiment score and headlines list.

---

### 7️⃣ Multi-Stock Comparison
Compare multiple stocks on:
- 1 Year price performance
- Normalized closing price comparison
- Interactive line chart

---

### 8️⃣ Portfolio Tracker
Allows:
- Add stock with investment amount
- View portfolio table
- Clear portfolio

Uses Streamlit session state for persistence.

---

## 🏗 System Architecture

User Interface (Streamlit)
↓
Controller Layer (main_controller.py)
↓
Data Layer
├── yfinance (Stock Data)
├── News Sentiment
└── Financial Ratios
↓
Visualization Layer
├── Candlestick / Line Charts
└── Risk Gauge
↓
AI Engine (LLM Integration)
↓
Recommendation Output

---

## 🛠 Tech Stack

### 🔹 Frontend
- **Streamlit** – Interactive web dashboard
- Custom dark UI styling

### 🔹 Backend
- Python

### 🔹 Data Source
- **yfinance** – Real-time and historical stock data
- NSE/BSE tickers

### 🔹 Data Processing
- Pandas – Data manipulation
- NumPy – Numerical operations
- pytz – Timezone handling

### 🔹 Visualization
- Plotly – Candlestick charts
- Matplotlib – Risk gauge visualization
- Streamlit built-in charts

### 🔹 AI Layer
- Groq LLM API (AI analysis engine)
- Custom prompt-based financial reasoning

---

## 📂 Project Structure

stock_predictor/
│
├── app.py
├── requirements.txt
│
├── controllers/
│ └── main_controller.py
│
├── data/
│ ├── stock_fetcher.py
│
├── visualization/
│ ├── charts.py
│
├── llm/
│ └── groq_analyzer.py
│
└── assets/


---

## ⚙ Installation

### Clone and run locally

```bash
git clone https://github.com/rounitraj1296-sketch/StockPredictor.git
cd StockPredictor
pip install -r requirements.txt
streamlit run app.py
```

## ☁️ Deploy on Streamlit Community Cloud

1. Create a new app from this repository and select `app.py` as the entrypoint.
2. Streamlit Cloud installs the packages listed in `requirements.txt` during deployment.
3. To enable AI analysis, add this to the app's **Settings → Secrets**:

```toml
GROQ_API_KEY = "your-groq-api-key"
```

The dashboard starts without this secret; only the AI analysis feature requires it.

## 📊 Example Capabilities

✔ Real-time market tracking
✔ AI-generated investment reasoning
✔ Volatility-based risk measurement
✔ Sentiment-aware stock evaluation
✔ Multi-stock comparative analytics

🧠 AI Recommendation Logic

Deision criteria:
If Price > 20MA and Sentiment = Positive → BUY
If Price < 20MA and Sentiment = Negative → SELL
Otherwise → HOLD
Enhanced with:
50MA trend validation
Volatility classification
Market condition awareness

🔮 Future Improvements
Real broker API integration
Backtesting engine
LSTM-based prediction model
MongoDB portfolio storage
Cloud deployment (AWS / GCP)
User authentication system


👨‍💻 Author
Name: rounit raj
Ph :9934479768
Email: rounitraj1296@gmail.com

Name: SAHIL KUMAR SINGH 
Ph: 91100 69281
Email: ss3509893@gmail.com

Name :Saransh swaraj 
Ph :99390 89994
Rounit Raj
Computer Science Engineer|cloud|Java|
