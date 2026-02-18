import os
from groq import Groq
from dotenv import load_dotenv

# Load .env file
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY not found. Please add it to your .env file."
    )

client = Groq(api_key=api_key)


def analyze_stock_with_ai(symbol, financials, sentiment):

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
