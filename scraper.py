import pandas as pd
import requests
import datetime
from tabulate import tabulate

def fetch_public_data():
    """
    Placeholder function to fetch data from a public source (e.g., ADS-B Exchange, gov filings).
    Replace this with actual scraping/API logic.
    For demonstration, returning mock data showing an anomaly today.
    """
    # Mocking the last 10 days of data
    today = datetime.date.today()
    dates = [today - datetime.timedelta(days=i) for i in range(10, -1, -1)]

    # Baseline activity ~100
    activity_counts = [100, 105, 95, 110, 98, 102, 106, 101, 99, 105]

    # Today's activity is anomalous (>20% over MA)
    # The 7-day MA of the last 7 days (index 3 to 9) is approx 103.
    # 20% increase would be ~123. Let's make today's count 130.
    activity_counts.append(130)

    df = pd.DataFrame({
        'Date': dates,
        'ActivityCount': activity_counts
    })
    return df

def detect_anomaly(df, column='ActivityCount', window=7, threshold=0.20):
    """
    Calculates the rolling moving average and checks for an anomaly on the latest date.
    Anomaly is defined as current value > (1 + threshold) * moving_average.
    """
    # Ensure dataframe is sorted by Date
    df = df.sort_values(by='Date').reset_index(drop=True)

    # Calculate rolling MA
    # We shift by 1 to not include today's value in today's moving average baseline
    df[f'{window}_Day_MA'] = df[column].shift(1).rolling(window=window).mean()

    # Get the latest row
    latest_row = df.iloc[-1]

    current_value = latest_row[column]
    ma_value = latest_row[f'{window}_Day_MA']

    is_anomalous = False
    if pd.notna(ma_value) and current_value > ma_value * (1 + threshold):
        is_anomalous = True

    return is_anomalous, current_value, ma_value, latest_row['Date']

def fetch_market_odds(event_name="Macro Event"):
    """
    Placeholder function to fetch current odds for a given market.
    Returns the implied probability (e.g., 0.15 for 15%).
    Replace with actual API call (e.g., Polymarket, Kalshi).
    """
    # Mock probability: 15%
    return 0.15

def calculate_position_size(probability, bankroll=1000.0, hedge_fraction=0.05):
    """
    Calculates a suggested hedging position size.
    For simplicity, suggests risking a fixed percentage (hedge_fraction)
    of the bankroll, adjusted slightly by the inverse of the probability
    to size up on long shots (or adjust according to your specific strategy).

    Here, simple fixed fractional betting is used as a baseline for hedging.
    """
    base_risk = bankroll * hedge_fraction

    # If the event is very likely, hedging costs more. If unlikely, it's cheaper.
    # A simple approach: allocate the fixed risk amount.
    suggested_size = base_risk

    return suggested_size

def generate_markdown_report(date, current_value, ma_value, is_anomalous, probability, suggested_size):
    """
    Formats the analysis results as a clean Markdown table.
    """
    data = [
        ["Date", date.strftime("%Y-%m-%d") if isinstance(date, datetime.date) else date],
        ["Activity Metric", current_value],
        ["7-Day Moving Avg", f"{ma_value:.2f}"],
        ["Anomalous Activity (>20% inc)", "✅ Yes" if is_anomalous else "❌ No"],
        ["Market Probability", f"{probability * 100:.1f}%"],
        ["Suggested Hedge Size", f"${suggested_size:.2f}"]
    ]

    headers = ["Metric", "Value"]

    table = tabulate(data, headers=headers, tablefmt="pipe")

    report = f"## Automated Anomaly & Hedging Report\n\n{table}\n"
    return report

def main():
    bankroll = 1000.0
    print("Fetching public data source...")
    df = fetch_public_data()

    is_anomalous, current_val, ma_val, date = detect_anomaly(df)

    if is_anomalous:
        print(f"Anomalous activity detected on {date}! Cross-referencing markets...")
        prob = fetch_market_odds()
        pos_size = calculate_position_size(prob, bankroll=bankroll)

        report = generate_markdown_report(date, current_val, ma_val, is_anomalous, prob, pos_size)
        print("\n" + report)
    else:
        print(f"No anomalous activity detected on {date}. Activity is within normal ranges.")

if __name__ == '__main__':
    main()
