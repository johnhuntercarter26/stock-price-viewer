import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt

st.title("Stock Price Viewer")

ticker = st.text_input("Enter a stock symbol", "AAPL")

period = st.selectbox(
    "Pick a time period",
    ["1mo", "3mo", "6mo", "1y", "5y", "max"]
)

if ticker:
    stock = yf.Ticker(ticker)
    data = stock.history(period=period)

    if data.empty:
        st.warning("No data found for that symbol. Check the spelling and try again.")
    else:
        fig, ax = plt.subplots()
        ax.plot(data["Close"])
        ax.set_title(f"{ticker} - {period}")
        ax.set_xlabel("Date")
        ax.set_ylabel("Price (USD)")
        ax.tick_params(axis="x", rotation=45)
        fig.tight_layout()
        st.pyplot(fig)
else:
    st.info("Type a stock symbol above to see its chart.")