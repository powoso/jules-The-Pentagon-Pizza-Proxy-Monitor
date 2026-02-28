# Automated Anomaly & Hedging Monitor 📈

A specialized Python application and beautiful Streamlit dashboard that monitors a public data source (e.g., ADS-B Exchange or a specific government filing page) for anomalous activity.

When anomalous activity is detected (defaulted to a 20% increase over the 7-day moving average), the system cross-references the event with current macro market odds (e.g., Polymarket, Kalshi) and calculates a suggested hedging position size based on a customizable bankroll.

## Features

- **Anomaly Detection**: Calculates the 7-day moving average of a data source and detects anomalous spikes using `pandas`.
- **Hedging Calculator**: Cross-references odds from prediction markets to suggest a position size.
- **Beautiful UI/UX**: An interactive Streamlit dashboard featuring custom metrics and a Plotly interactive chart showing your data trend against the moving average.
- **CLI Support**: The core `scraper.py` can be run in the terminal to output a clean Markdown table of the results.

---

## Installation Guide (macOS / Linux / Windows)

The following steps cover how to install and run the application.

### 1. Prerequisites

You must have Python installed on your system. If you are on **macOS**, the easiest way to install Python is via [Homebrew](https://brew.sh/):

```bash
# macOS only: Install Homebrew if you haven't already
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# macOS only: Install Python 3
brew install python
```

### 2. Clone or Download the Project

Open your terminal and navigate to the project directory:

```bash
git clone <your-repository-url>
cd <repository-directory>
```

### 3. Set Up a Virtual Environment (Recommended)

It is highly recommended to use a virtual environment to manage dependencies.

```bash
# Create a virtual environment named 'venv'
python3 -m venv venv

# Activate the virtual environment
# On macOS and Linux:
source venv/bin/activate

# On Windows (Command Prompt):
# venv\Scripts\activate
```

### 4. Install Dependencies

Once your virtual environment is activated, install the required packages using `pip`:

```bash
pip install -r requirements.txt
```

---

## How to Run the Application

### Option A: The Streamlit Web Dashboard (Beautiful UI)

To launch the interactive web application, run:

```bash
streamlit run app.py
```

This will start a local server, and your default web browser will automatically open a new tab pointing to `http://localhost:8501`.

### Option B: The Terminal / CLI (Markdown Table Output)

If you prefer to run the scraper silently and output the results as a Markdown table, simply run:

```bash
python scraper.py
```

---

## Customizing for Your Data Sources

Currently, `scraper.py` contains placeholder functions that generate mock data to demonstrate the functionality:

1. **`fetch_public_data()`**: Replace the mock logic here with your API call to your specific data source (e.g., requests to ADS-B Exchange). Ensure your function returns a pandas DataFrame with `Date` and `ActivityCount` columns.
2. **`fetch_market_odds()`**: Replace this mock function with an API call to your preferred prediction market to fetch the actual implied probability of your macro event.

## Technologies Used

- **Python 3**
- **Pandas** for data manipulation and rolling averages
- **Plotly** for interactive data visualization
- **Streamlit** for the web application UI
- **Tabulate** for CLI Markdown formatting
