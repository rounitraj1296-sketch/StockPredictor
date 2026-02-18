import yfinance as yf
from rapidfuzz import process, fuzz
from textblob import TextBlob
import feedparser


COMMON_ALIASES = {
    "TATA MOTORS": "TATAMOTORS.NS",
    "RELIANCE": "RELIANCE.NS",
    "INFOSYS": "INFY.NS",
    "HDFC BANK": "HDFCBANK.NS",
    "SBI": "SBIN.NS",
    "ITC": "ITC.NS",
}

ALL_COMPANIES = list(COMMON_ALIASES.keys())


def fuzzy_match_company(query):
    match, score, _ = process.extractOne(
        query.upper(),
        ALL_COMPANIES,
        scorer=fuzz.WRatio
    )
    if score > 60:
        return COMMON_ALIASES[match]
    return None


def resolve_symbol_from_name(query):

    cleaned = query.strip().upper()

    if cleaned in COMMON_ALIASES:
        return COMMON_ALIASES[cleaned]

    fuzzy_symbol = fuzzy_match_company(cleaned)
    if fuzzy_symbol:
        return fuzzy_symbol

    cleaned_no_space = cleaned.replace(" ", "")

    candidates = [
        f"{cleaned_no_space}.NS",
        f"{cleaned_no_space}.BO"
    ]

    for symbol in candidates:
        try:
            data = yf.Ticker(symbol).history(period="5d")
            if not data.empty:
                return symbol
        except:
            continue

    return None


def fetch_stock_data(symbol, start, end):
    return yf.download(symbol, start=start, end=end, progress=False)


def fetch_multiple_stocks(symbols, start, end):
    return yf.download(symbols, start=start, end=end)["Close"]


def get_financial_ratios(symbol):
    ticker = yf.Ticker(symbol)
    info = ticker.info

    return {
        "PE Ratio": info.get("trailingPE"),
        "EPS": info.get("trailingEps"),
        "Market Cap": info.get("marketCap"),
        "Sector": info.get("sector")
    }


# ==========================
# 🔥 NEW IMPROVED NEWS SENTIMENT
# ==========================
def get_news_sentiment(symbol):

    search_symbol = symbol.replace(".NS", "").replace(".BO", "")
    url = f"https://finance.yahoo.com/rss/headline?s={search_symbol}"

    feed = feedparser.parse(url)

    headlines = []
    sentiments = []

    for entry in feed.entries[:5]:
        title = entry.title
        headlines.append(title)

        polarity = TextBlob(title).sentiment.polarity
        sentiments.append(polarity)

    if not headlines:
        return {
            "score": 0,
            "label": "No Recent News",
            "headlines": []
        }

    avg_score = sum(sentiments) / len(sentiments)

    if avg_score > 0.1:
        label = "Positive"
    elif avg_score < -0.1:
        label = "Negative"
    else:
        label = "Neutral"

    return {
        "score": round(avg_score, 2),
        "label": label,
        "headlines": headlines
    }


def get_options_chain(symbol):
    ticker = yf.Ticker(symbol)
    expiries = ticker.options

    if not expiries:
        return None, None

    expiry = expiries[0]
    opt = ticker.option_chain(expiry)

    return opt.calls, opt.puts
