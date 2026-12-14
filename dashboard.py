
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="SitePulse Dashboard",
    page_icon="🌐",
    layout="wide"
)

# Dashboard heading
st.title("🌐 Website Uptime and Performance Monitor")
st.write("Monitor website availability and response time.")

# Refresh button
if st.button("🔄 Refresh Data"):
    st.rerun()

# Read CSV data
csv_file = Path(__file__).with_name("website_data.csv")

try:
    df = pd.read_csv(csv_file)

except Exception as error:
    st.error(f"Unable to read CSV file: {error}")
    st.stop()

if not df.empty:

    df["checked_at"] = pd.to_datetime(df["checked_at"])
    df["response_time"] = pd.to_numeric(
        df["response_time"], errors="coerce"
    )

    # Website Health Alerts
    st.subheader("🚨 Website Health Alerts")

    latest_data = (
        df.sort_values("checked_at")
        .groupby("website")
        .tail(1)
    )

    for _, row in latest_data.iterrows():

        if row["status"] == "DOWN":
            st.error(f"🔴 {row['website']} is DOWN!")

        elif row["status"] == "HTTP ERROR":
            st.warning(f"🟠 {row['website']} has an HTTP Error!")

        elif pd.notna(row["response_time"]) and row["response_time"] > 2000:
            st.warning(f"🐢 {row['website']} is SLOW!")

        else:
            st.success(f"🟢 {row['website']} is UP!")

    # Website filter
    st.subheader("🔍 Filter Website")

    selected_website = st.selectbox(
        "Select Website",
        ["All Websites"] + sorted(df["website"].unique().tolist())
    )

    if selected_website != "All Websites":
        df = df[df["website"] == selected_website]

    # Summary calculations
    total_checks = len(df)

    up_count = (df["status"] == "UP").sum()
    down_count = (df["status"] == "DOWN").sum()
    error_count = (df["status"] == "HTTP ERROR").sum()

    uptime = round((up_count / total_checks) * 100, 2)

    avg_response = df["response_time"].dropna().mean()

    # Summary metrics
    st.subheader("📊 Overall Performance")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Checks", total_checks)
    col2.metric("Websites UP", up_count)
    col3.metric("Websites DOWN", down_count)
    col4.metric("Uptime", f"{uptime}%")

    col5, col6 = st.columns(2)

    col5.metric(
        "Average Response Time",
        f"{avg_response:.2f} ms"
        if pd.notna(avg_response) else "N/A"
    )

    col6.metric("HTTP Errors", error_count)

    # Monitoring records
    st.subheader("📋 Website Monitoring Records")
    st.dataframe(df, use_container_width=True)

    # Pie chart
    st.subheader("🌐 Website Availability")

    status_counts = df["status"].value_counts().reset_index()
    status_counts.columns = ["Status", "Count"]

    fig1 = px.pie(
        status_counts,
        names="Status",
        values="Count",
        title="Website Status Distribution",
        hole=0.4
    )

    st.plotly_chart(fig1, use_container_width=True)

    # Bar graph
    st.subheader("⚡ Website Response Time")

    response_data = df.dropna(subset=["response_time"])

    if not response_data.empty:

        fig2 = px.bar(
            response_data,
            x="website",
            y="response_time",
            color="status",
            title="Response Time by Website",
            labels={
                "website": "Website",
                "response_time": "Response Time (ms)"
            }
        )

        st.plotly_chart(fig2, use_container_width=True)

    else:
        st.info("No response-time data available.")

    # Website uptime analysis
    st.subheader("📈 Website-wise Uptime")

    uptime_data = (
        df.assign(is_up=(df["status"] == "UP").astype(int))
        .groupby("website")
        .agg(
            total_checks=("is_up", "count"),
            successful_checks=("is_up", "sum")
        )
        .reset_index()
    )

    uptime_data["Uptime Percentage"] = (
        uptime_data["successful_checks"]
        / uptime_data["total_checks"] * 100
    ).round(2)

    st.dataframe(uptime_data, use_container_width=True)

    # Latest monitoring record
    st.caption(
        f"Latest monitoring record: {df['checked_at'].max()}"
    )

else:
    st.warning("No monitoring records found.")
