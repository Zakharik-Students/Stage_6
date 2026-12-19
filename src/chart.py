import pandas as pd
import plotly.graph_objects as go


def show_all(data):  # -> show all ticker
    for ticker in data.ticker.unique():
        tick_data = data.loc[data["ticker"] == ticker]
        show_candlestick(tick_data)


def show_ticker_list(data, tickers):  # -> show tickers by user's list
    for ticker in tickers:
        tick_data = data.loc[data["ticker"] == ticker]
        show_candlestick(tick_data)


def show_candlestick(tick_data):  # -> open windows in browser
    fig = go.Figure(data=[go.Candlestick(x=tick_data["date"],
        open=tick_data["open"],
        high=tick_data["high"],
        low=tick_data["low"],
        close=tick_data["close"])])
    fig.show()


from loader import load_data
from cleaner import clear_data

data = load_data()
data = clear_data(data)

show_ticker_list(data, ["AAPL", "MSFT"])

