import pandas as pd



def calculate_basic_stats(data):
    # Ensure correct types and no NaNs
    max_price = float(data['Close'].max())
    min_price = float(data['Close'].min())
    avg_price = float(data['Close'].mean())
    start_date = data['Date'].iloc[0]
    end_date = data['Date'].iloc[-1]
    total_days = int(len(data))

    return {
        "Max Price": max_price,
        "Min Price": min_price,
        "Average Price": avg_price,
        "Start Date": start_date.strftime('%Y-%m-%d'),
        "End Date": end_date.strftime('%Y-%m-%d'),
        "Total Days": total_days
    }



def print_stats(stats: dict):
    """
    Print the stats in a readable format.
    """
    print("\n📊 Basic Stock Statistics:")
    for key, value in stats.items():
        print(f"{key}: {value}")
