
import streamlit as st
import requests
import pandas as pd
import plotly.express as px

# ---------------- CONFIGURATION ----------------

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="SENTINEL-X SOC",
    page_icon="🛡️",
    layout="wide"
)

# ---------------- CUSTOM STYLE ----------------

st.markdown("""
<style>
.main {
    background-color: #0b1120;
}
[data-testid="stMetric"] {
    background-color: #172033;
    padding: 18px;
    border-radius: 12px;
}
h1, h2, h3 {
    color: #38bdf8;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.title("🛡️ SENTINEL-X")
st.subheader("Security Operations Center Dashboard")

st.caption(
    "Network Threat Detection and Security Monitoring System"
)

st.divider()

# ---------------- FETCH EVENTS ----------------

@st.cache_data(ttl=5)
def fetch_events():
    response = requests.get(
        f"{API_URL}/events",
        timeout=5
    )
    response.raise_for_status()
    return response.json()


if st.button("🔄 Refresh Dashboard"):
    st.cache_data.clear()

try:
    events = fetch_events()
    df = pd.DataFrame(events)

except requests.exceptions.RequestException:
    st.error(
        "Cannot connect to SENTINEL-X API. "
        "Start the FastAPI server first."
    )
    st.stop()

# ---------------- METRICS ----------------

if df.empty:

    st.info(
        "No security events found. "
        "Save a test event using the FastAPI API."
    )

    total_events = 0
    high_risk = 0
    medium_risk = 0
    low_risk = 0

else:

    total_events = len(df)

    high_risk = (
        df["risk_level"] == "HIGH"
    ).sum()

    medium_risk = (
        df["risk_level"] == "MEDIUM"
    ).sum()

    low_risk = (
        df["risk_level"] == "LOW"
    ).sum()


col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Events", total_events)
col2.metric("🔴 High Risk", int(high_risk))
col3.metric("🟠 Medium Risk", int(medium_risk))
col4.metric("🟢 Low Risk", int(low_risk))

st.divider()

# ---------------- CHARTS ----------------

st.subheader("📊 Threat Analytics")

if not df.empty:

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:

        risk_counts = (
            df["risk_level"]
            .value_counts()
            .reindex(["HIGH", "MEDIUM", "LOW"], fill_value=0)
            .rename_axis("Risk Level")
            .reset_index(name="Count")
        )

        pie_data = risk_counts[risk_counts["Count"] > 0]

        risk_counts.columns = ["Risk Level", "Count"]

        fig = px.pie(
            pie_data,   #use pie data instead of risk_counts
            names="Risk Level",
            values="Count",
            title="Threat Distribution",
            hole=0.5,
            color="Risk Level",
            color_discrete_map={
                "HIGH": "#ef4444",
                "MEDIUM": "#f59e0b",
                "LOW": "#22c55e"
            }
        )

        st.plotly_chart(fig, use_container_width=True)

    with chart_col2:

        fig2 = px.bar(
            risk_counts,
            x="Risk Level",
            y="Count",
            title="Security Event Analysis",
            color="Risk Level",
            color_discrete_map={
                "HIGH": "#ef4444",
                "MEDIUM": "#f59e0b",
                "LOW": "#22c55e"
            }
        )

        st.plotly_chart(fig2, use_container_width=True)

else:
    st.info("Charts will appear after security events are recorded.")

st.divider()

# ---------------- SECURITY EVENTS ----------------

st.subheader("🚨 Security Event History")

if not df.empty:

    display_columns = [
        "id",
        "source_ip",
        "destination_ip",
        "risk_score",
        "risk_level",
        "detected_at"
    ]

    available_columns = [
        col for col in display_columns if col in df.columns
    ]

    st.dataframe(
        df[available_columns],
        use_container_width=True,
        hide_index=True
    )

    st.subheader("🔍 High-Risk Events")

    high_events = df[df["risk_level"] == "HIGH"]

    if not high_events.empty:
        st.dataframe(
            high_events,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.success("No high-risk events recorded.")

else:
    st.warning("No historical security events available.")

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "SENTINEL-X | Network Security Monitoring | "
    "SOC Dashboard v1.0"
)
