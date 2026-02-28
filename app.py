import streamlit as st
import pandas as pd
import datetime
import plotly.graph_objects as go
from scraper import fetch_public_data, detect_anomaly, fetch_market_odds, calculate_position_size

# Set page config for beautiful layout
st.set_page_config(
    page_title="Anomaly & Hedging Monitor",
    page_icon="📈",
    layout="wide"
)

def main():
    st.title("📈 Automated Anomaly & Hedging Monitor")
    st.markdown("Monitor public data sources for anomalous activity and automatically calculate hedging positions based on macro market odds.")

    # Sidebar for configuration
    st.sidebar.header("Configuration")
    bankroll = st.sidebar.number_input("Bankroll ($)", min_value=100.0, value=1000.0, step=100.0)
    anomaly_threshold = st.sidebar.slider("Anomaly Threshold (%)", min_value=5, max_value=50, value=20, step=5)

    st.markdown("---")

    with st.spinner("Fetching public data source..."):
        # Fetch data
        df = fetch_public_data()

    if not df.empty:
        # We pass threshold/100 because the function expects a fraction
        is_anomalous, current_val, ma_val, latest_date = detect_anomaly(df, threshold=anomaly_threshold/100.0)

        # We'll calculate the MA for the whole dataframe for plotting
        df['7_Day_MA'] = df['ActivityCount'].shift(1).rolling(window=7).mean()

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(label="Latest Date", value=latest_date.strftime("%Y-%m-%d") if isinstance(latest_date, datetime.date) else latest_date)
        with col2:
            st.metric(label="Activity Metric", value=f"{current_val}", delta=f"{current_val - ma_val:.2f} vs MA" if pd.notna(ma_val) else None)
        with col3:
            st.metric(label="7-Day Moving Avg", value=f"{ma_val:.2f}" if pd.notna(ma_val) else "N/A")

        st.subheader("Activity Trend")

        # Plotly chart
        fig = go.Figure()

        # Add Activity Trace
        fig.add_trace(go.Scatter(
            x=df['Date'],
            y=df['ActivityCount'],
            mode='lines+markers',
            name='Activity Count',
            line=dict(color='royalblue', width=2),
            marker=dict(size=8)
        ))

        # Add 7-Day MA Trace
        fig.add_trace(go.Scatter(
            x=df['Date'],
            y=df['7_Day_MA'],
            mode='lines',
            name='7-Day MA',
            line=dict(color='firebrick', width=2, dash='dash')
        ))

        # If the latest point is anomalous, highlight it
        if is_anomalous:
            fig.add_trace(go.Scatter(
                x=[latest_date],
                y=[current_val],
                mode='markers',
                name='Anomaly Detected',
                marker=dict(color='red', size=14, symbol='x')
            ))

        fig.update_layout(
            title="Public Data Source Activity vs. 7-Day Moving Average",
            xaxis_title="Date",
            yaxis_title="Activity Metric",
            template="plotly_white",
            hovermode="x unified"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("---")

        if is_anomalous:
            st.error(f"🚨 **Anomalous activity detected!** Activity is >{anomaly_threshold}% above the 7-day moving average.")

            st.subheader("Hedging Strategy")
            with st.spinner("Cross-referencing prediction markets..."):
                prob = fetch_market_odds()

                # Use our position sizing function from scraper
                # Here we pass hedge_fraction implicitly through the scraper's default (0.05)
                # but we use the dynamic bankroll
                pos_size = calculate_position_size(prob, bankroll=bankroll)

            h_col1, h_col2 = st.columns(2)
            with h_col1:
                st.metric(label="Market Probability", value=f"{prob * 100:.1f}%")
            with h_col2:
                st.metric(label="Suggested Hedge Size", value=f"${pos_size:.2f}")

            st.markdown("### Actionable Summary")
            st.info(f"Given the anomalous activity and a market probability of **{prob * 100:.1f}%**, it is suggested to hedge with a position size of **${pos_size:.2f}** based on your **${bankroll:,.2f}** bankroll.")
        else:
            st.success("✅ No anomalous activity detected. Activity is within normal ranges.")

if __name__ == "__main__":
    main()
