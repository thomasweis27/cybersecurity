"""
Finds abnormal trading behavior in a stock price log (stocks.log).
It calculates the size of each price change and lists every change above a
threshold, which makes the one stock with repeated unusual moves stand out.
"""

import pandas as pd

# Load the log file into a DataFrame
def load_log(file_path):
    # Read the log file and parse it into a DataFrame
    data = pd.read_csv(file_path, delim_whitespace=True, header=0)
    return data

# Define what constitutes abnormal behavior
def identify_abnormal_behavior(df, threshold=2.0):
    # Calculate the absolute change in price
    df['AbsChange'] = df['Change'].abs()

    # Find tickers with changes greater than the threshold
    abnormal_tickers = df[df['AbsChange'] > threshold]

    return abnormal_tickers[['Time', 'Ticker', 'Price', 'Change', 'AbsChange']]

# Main function
def main():
    file_path = 'stocks.log'

    # Load the stock data
    stock_data = load_log(file_path)

    # Identify abnormal behavior
    abnormal_stocks = identify_abnormal_behavior(stock_data)

    if not abnormal_stocks.empty:
        print("Abnormal behavior detected for the following tickers:")
        print(abnormal_stocks)
    else:
        print("No abnormal behavior detected.")

if __name__ == "__main__":
    main()
