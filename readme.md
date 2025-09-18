# 📈 Stock Market Analysis Dashboard

This project is a **Streamlit-based web application** that provides stock market analysis, visualization, trend detection, and price prediction using a **Convolutional Neural Network (CNN)**. It allows users to fetch real-time stock data, analyze statistics, compare multiple stocks, and get AI-powered predictions.

---

## 🚀 Features

- **Stock Price Visualization**: View closing prices over time.
- **Moving Averages**: Analyze short-term and long-term trends.
- **Statistical Summary**: Get key metrics like max, min, average price, and trading days.
- **Trend Detection**: Identify whether the market is bullish, bearish, or neutral.
- **CNN-Based Price Prediction**: Predict the next closing price of a stock.
- **Compare Two Stocks**: Side-by-side comparison with charts and statistics.
- **Stock Market News**: Get the latest top 5 financial news headlines.

---

## 🛠️ Tech Stack

- **Frontend/UI**: [Streamlit](https://streamlit.io/)
- **Data Handling**: Pandas, NumPy
- **Visualization**: Matplotlib
- **Machine Learning**: TensorFlow/Keras (CNN model)
- **Data Source**: Yahoo Finance (via `yfinance`)
- **News Feed**: RSS via `feedparser`

---

## 📂 Project Structure

```
📦 Stock-Market-Analyzer
├── app.py                 # Main Streamlit app
├── data_fetcher.py        # Fetch stock data from Yahoo Finance
├── stock_statistics.py    # Compute summary statistics
├── visualizer.py          # Plot charts and moving averages
├── trend_analysis.py      # Detect stock trends
├── CNN_predictor.py       # CNN model for price prediction
├── requirements.txt       # Dependencies
└── README.md              # Project documentation
```

---

## ⚙️ Installation & Usage

1. **Clone the repository**

   ```bash
   git clone https://github.com/your-username/stock-market-analyzer.git
   cd stock-market-analyzer
   ```

2. **Create a virtual environment (optional but recommended)**

   ```bash
   python -m venv .venv
   source .venv/bin/activate   # On Linux/Mac
   .venv\Scripts\activate      # On Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**

   ```bash
   streamlit run app.py
   ```

5. Open your browser at `http://localhost:8501/` to explore the dashboard.

---

## 🎯 Objectives

- Provide **intuitive visualization tools** for stock market analysis.
- Enable **comparison of multiple stocks** on a single dashboard.
- Integrate **AI-based predictive modeling** using CNN.
- Deliver **real-time financial insights** including news and trends.

---

## 📊 Example Outputs

- 📈 Interactive price charts
- 🧪 Moving averages overlays
- 📋 Statistical summaries
- 📉 Trend detection results
- 🔮 CNN-predicted stock price

---

##

