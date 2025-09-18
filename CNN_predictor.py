import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv1D, MaxPooling1D, Flatten, Dense
from data_fetcher import get_stock_data
import matplotlib.pyplot as plt


def prepare_data(df, window_size=30):
    data = df[['Close']].values
    scaler = MinMaxScaler()
    scaled_data = scaler.fit_transform(data)

    X, y = [], []
    for i in range(window_size, len(scaled_data)):
        X.append(scaled_data[i-window_size:i])
        y.append(scaled_data[i])

    X, y = np.array(X), np.array(y)
    return X, y, scaler


def build_cnn_model(input_shape):
    model = Sequential()
    model.add(Conv1D(filters=64, kernel_size=3, activation='relu', input_shape=input_shape))
    model.add(MaxPooling1D(pool_size=2))
    model.add(Flatten())
    model.add(Dense(50, activation='relu'))
    model.add(Dense(1))
    model.compile(optimizer='adam', loss='mean_squared_error')
    return model


def predict_with_cnn(ticker, start_date, end_date):
    df = get_stock_data(ticker, start_date, end_date)
    df = df.dropna()

    window_size = 30
    X, y, scaler = prepare_data(df, window_size)

    model = build_cnn_model((X.shape[1], 1))
    model.fit(X, y, epochs=10, batch_size=16, verbose=0)

    last_30_days = df[['Close']].values[-window_size:]
    last_30_scaled = scaler.transform(last_30_days)
    last_30_scaled = np.expand_dims(last_30_scaled, axis=0)

    prediction = model.predict(last_30_scaled)
    predicted_price = scaler.inverse_transform(prediction)[0][0]

    return predicted_price, df
