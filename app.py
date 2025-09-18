import streamlit as st
import pandas as pd
from data_fetcher import get_stock_data
from stock_statistics import calculate_basic_stats
from visualizer import plot_price, plot_with_moving_averages
from trend_analysis import detect_trend
from CNN_predictor import predict_with_cnn
import matplotlib.pyplot as plt
import time
import yfinance as yf
import feedparser

st.set_page_config(page_title="📈 Stock Market Analyzer", layout="wide")

st.title("📈 Stock Market Analysis Dashboard")

st.sidebar.header("Stock Market News")
news_clicked = st.sidebar.button("Show News")

st.sidebar.markdown("---")
st.sidebar.header("User Inputs")
ticker = st.sidebar.text_input("Stock Ticker", value="AAPL")
start_date = st.sidebar.date_input("Start Date", value=pd.to_datetime("2023-01-01"))
end_date = st.sidebar.date_input("End Date", value=pd.to_datetime("today"))
analyze_clicked = st.sidebar.button("Analyze")

st.sidebar.markdown("---")
st.sidebar.header("Compare Two Stocks")
ticker1 = st.sidebar.text_input("First Stock Ticker", value="AAPL", key="compare1")
ticker2 = st.sidebar.text_input("Second Stock Ticker", value="MSFT", key="compare2")
compare_start = st.sidebar.date_input("Compare Start Date", value=pd.to_datetime("2023-01-01"))
compare_end = st.sidebar.date_input("Compare End Date", value=pd.to_datetime("today"))
compare_clicked = st.sidebar.button("Compare")

if analyze_clicked:
    with st.spinner("Fetching data..."):
        df = get_stock_data(ticker, start_date.strftime("%Y-%m-%d"), end_date.strftime("%Y-%m-%d"))

    if df.empty:
        st.error("No data found. Please check the ticker and date range.")
    else:
        st.success("Data successfully loaded!")

        tab1, tab2, tab3, tab4 = st.tabs([
            "📈 Price Chart",
            "🧪 Moving Averages Chart",
            "📋 Statistics",
            "📉 Trend Prediction"
        ])

        with tab1:
            st.subheader("Closing Price Chart")
            st.pyplot(plot_price(df, ticker))

        with tab2:
            st.subheader("Price with Moving Averages")
            st.pyplot(plot_with_moving_averages(df, ticker))

        with tab3:
            st.subheader("📋 Basic Statistics Summary")
            stats = calculate_basic_stats(df)

            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric(label="🔼 Max Price", value=f"${stats['Max Price']:.2f}")
                st.metric(label="📅 Start Date", value=stats['Start Date'])
            with col2:
                st.metric(label="🔽 Min Price", value=f"${stats['Min Price']:.2f}")
                st.metric(label="📅 End Date", value=stats['End Date'])
            with col3:
                st.metric(label="⚖️ Average Price", value=f"${stats['Average Price']:.2f}")
                st.metric(label="📊 Total Days", value=stats['Total Days'])

        with tab4:
            st.subheader("Trend Detection")
            trend = detect_trend(df)
            st.info(trend)

            try:
                predicted_price, _ = predict_with_cnn(ticker, start_date.strftime("%Y-%m-%d"), end_date.strftime("%Y-%m-%d"))
                last_close = df['Close'].iloc[-1]
                diff = predicted_price - float(last_close)
                direction = "📈 Uptrend Expected" if diff > 0 else "📉 Downtrend Expected"
                st.write(f"🔮 Predicted Next Closing Price: **${predicted_price:.2f}**")
                st.success(direction)
            except Exception as e:
                st.error(f"Error in CNN Prediction: {str(e)}")

if compare_clicked:
    st.header("⚖️ Compare Two Stocks")
    df1 = get_stock_data(ticker1, compare_start.strftime("%Y-%m-%d"), compare_end.strftime("%Y-%m-%d"))
    df2 = get_stock_data(ticker2, compare_start.strftime("%Y-%m-%d"), compare_end.strftime("%Y-%m-%d"))

    if not df1.empty and not df2.empty:
        tab_comp = st.tabs(["📊 Comparison"])
        with tab_comp[0]:
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

            ax1.plot(df1.index, df1['Close'], label=ticker1, color='blue')
            ax1.set_title(f"{ticker1} Closing Prices")
            ax1.set_xlabel("Date")
            ax1.set_ylabel("Price")
            ax1.grid(True)

            ax2.plot(df2.index, df2['Close'], label=ticker2, color='green')
            ax2.set_title(f"{ticker2} Closing Prices")
            ax2.set_xlabel("Date")
            ax2.set_ylabel("Price")
            ax2.grid(True)

            st.pyplot(fig)

            st.subheader("📊 Summary Statistics")
            col1, col2 = st.columns(2)

            with col1:
                st.markdown(f"**{ticker1} Stats:**")
                stats1 = df1['Close'].describe()
                stats1_df = pd.DataFrame({
                    "Statistic": ["Mean", "Max", "Min", "Std Dev"],
                    ticker1: [
                        stats1.loc["mean"],
                        stats1.loc["max"],
                        stats1.loc["min"],
                        stats1.loc["std"]
                    ]
                })
                st.dataframe(stats1_df)

            with col2:
                st.markdown(f"**{ticker2} Stats:**")
                stats2 = df2['Close'].describe()
                stats2_df = pd.DataFrame({
                    "Statistic": ["Mean", "Max", "Min", "Std Dev"],
                    ticker2: [
                        stats2.loc["mean"],
                        stats2.loc["max"],
                        stats2.loc["min"],
                        stats2.loc["std"]
                    ]
                })
                st.dataframe(stats2_df)
    else:
        st.error("Could not fetch data for one or both tickers. Please check the inputs.")

if news_clicked:
    st.header("📰 Top 5 Stock Market News Today")
    rss_url = "https://finance.yahoo.com/rss/topstories"
    feed = feedparser.parse(rss_url)
    articles = feed.entries[:5]

    for i, article in enumerate(articles, 1):
        st.subheader(f"{i}. {article.title}")
        st.write(article.published)
        st.write(f"[Read More]({article.link})")
        st.write("---")
