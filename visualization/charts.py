import streamlit as st
import plotly.graph_objects as go


# ==========================================
# Groww-Style Line Chart (No Candles)
# ==========================================
def plot_candlestick(data):

    fig = go.Figure()

    # Price line
    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["Close"],
            mode="lines",
            line=dict(color="#00C087", width=2),
            name="Price"
        )
    )

    # Add dotted reference line (like Groww)
    last_price = data["Close"].iloc[-1]

    fig.add_hline(
        y=last_price,
        line_dash="dash",
        line_color="gray",
        opacity=0.4
    )

    fig.update_layout(
        template="plotly_dark",
        margin=dict(l=10, r=10, t=10, b=10),
        height=400,
        showlegend=False,
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.05)")
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        key="price_line_chart"
    )


# ==========================================
# Risk Gauge (unchanged)
# ==========================================
def risk_gauge(volatility):

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=volatility,
        title={'text': "Volatility %"},
        gauge={
            'axis': {'range': [0, 10]},
            'bar': {'color': "orange"},
            'steps': [
                {'range': [0, 3], 'color': "green"},
                {'range': [3, 6], 'color': "yellow"},
                {'range': [6, 10], 'color': "red"},
            ],
        }
    ))

    fig.update_layout(template="plotly_dark")

    st.plotly_chart(
        fig,
        use_container_width=True,
        key="risk_gauge_chart"
    )
