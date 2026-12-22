import os
from groq import Groq
from dotenv import load_dotenv

# Load .env file
load_dotenv()


def analyze_stock_with_ai(symbol, financials, sentiment):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        try:
            import streamlit as st

            api_key = st.secrets.get("GROQ_API_KEY")
        except FileNotFoundError:
            api_key = None

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is not configured. Add it to Streamlit Cloud secrets "
            "or set it as an environment variable."
        )

    client = Groq(api_key=api_key)

    prompt = f"""
You are a professional stock analyst.

Stock: {symbol}

Financial Data:
{financials}

News Sentiment:
{sentiment}

Provide:
1. Short-term outlook
2. Long-term outlook
3. Risk level
4. Investment suggestion (Buy/Hold/Sell)
5. Clear reasoning
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4,
    )

    return response.choices[0].message.content
