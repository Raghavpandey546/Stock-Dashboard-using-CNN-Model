

import matplotlib.pyplot as plt
import pandas as pd

def plot_price(data: pd.DataFrame, ticker: str):
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(data['Date'], data['Close'], label='Close Price', color='blue')
    ax.set_title(f'{ticker.upper()} Closing Price', fontsize=14)
    ax.set_xlabel('Date')
    ax.set_ylabel('Price (USD)')
    ax.grid(True)
    ax.legend()
    return fig

def plot_with_moving_averages(data: pd.DataFrame, ticker: str, short_window=20, long_window=50):
    data = data.copy()
    data['MA_short'] = data['Close'].rolling(window=short_window).mean()
    data['MA_long'] = data['Close'].rolling(window=long_window).mean()

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(data['Date'], data['Close'], label='Close Price', color='blue')
    ax.plot(data['Date'], data['MA_short'], label=f'{short_window}-Day MA', color='green')
    ax.plot(data['Date'], data['MA_long'], label=f'{long_window}-Day MA', color='red')
    ax.set_title(f'{ticker.upper()} Price with Moving Averages', fontsize=14)
    ax.set_xlabel('Date')
    ax.set_ylabel('Price (USD)')
    ax.grid(True)
    ax.legend()
    return fig
