
import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="SuryaWatch",
    page_icon="☀️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #f2f7f5;
}
.main-title {
    background: linear-gradient(120deg, #075e46, #15966c);
    color: white;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
}
.metric-box {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #dce9e2;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-title">
<h1>☀️ SuryaWatch</h1>
<h3>Smart Solar Plant Monitoring System</h3>
<p>PM-KUSUM | Rajasthan</p>
</div>
""", unsafe_allow_html=True)

st.write("")

st.success("Solar Monitoring Dashboard | Demo Mode")

st.subheader("Solar Plant Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Power Output", "5.2 kW")

with col2:
    st.metric("Daily Energy", "25 kWh")

with col3:
    st.metric("Plant Status", "Warning")

st.divider()

st.subheader("⚡ Solar Plant Performance")

expected = 6.0
actual = 5.2
difference = expected - actual

col1, col2, col3 = st.columns(3)

col1.metric("Expected Power", "6.0 kW")
col2.metric("Actual Power", "5.2 kW")
col3.metric("Power Difference", f"{difference:.1f} kW")

st.progress(actual / expected)

st.warning("Low Power Detected: Actual power is below expected power.")

st.divider()

st.subheader("🔍 Plant Fault Detection")

if st.button("Check Plant Health", use_container_width=True):
    st.warning("Detected Issues: Low Power and Possible Dust")
    st.write("Recommended Actions:")
    st.write("1. Check sunlight availability.")
    st.write("2. Inspect and clean solar panels.")
    st.write("3. Contact a solar technician if needed.")

st.divider()

st.subheader("🔔 Farmer Alert")

if st.button("Send Farmer Alert", use_container_width=True):
    st.warning("Demo Alert Sent")
    st.write("Solar power is low. Please check your solar plant.")

st.subheader("🏢 DISCOM Alert")

if st.button("Send DISCOM Alert", use_container_width=True):
    st.success("Demo DISCOM notification generated.")
    st.write("Inspection Required: Low Power Detected.")

st.divider()

st.subheader("📋 Alert History")

if "alerts" not in st.session_state:
    st.session_state.alerts = []

if st.button("Record Current Demo Alert"):
    st.session_state.alerts.append(
        f"{datetime.now().strftime('%d-%m-%Y %H:%M')} - Low Power Alert"
    )

if st.session_state.alerts:
    for alert in reversed(st.session_state.alerts):
        st.write("🔔", alert)
else:
    st.info("No new alerts recorded in this session.")

st.divider()

st.subheader("📥 Download Solar Report")

report = f"""SURYAWATCH SOLAR REPORT
Date: {datetime.now().strftime('%d-%m-%Y')}

Power Output: 5.2 kW
Expected Power: 6.0 kW
Daily Energy: 25 kWh
Plant Status: WARNING (Demo)

Detected Issue: Low Power
Possible Cause: Dust / Low Sunlight

Recommended Actions:
1. Check sunlight availability.
2. Inspect solar panels.
3. Contact solar technician if needed.

Note: This is demonstration data.
"""

st.download_button(
    label="Download Solar Report",
    data=report,
    file_name="SuryaWatch_Report.txt",
    mime="text/plain",
    use_container_width=True
)

st.caption("SuryaWatch | Smart Solar Farming | Demonstration Version")

st.markdown("---")

st.header("System Controls")

if st.button("🔄 Refresh Data System", use_container_width=True):
    st.session_state["last_refresh"] = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
    st.success("Demo Solar Data Refreshed Successfully!")

if "last_refresh" in st.session_state:
    st.caption("Last Refresh: " + st.session_state["last_refresh"])

st.markdown("---")

st.header("☀️ Demo Solar Plant Data")

st.info("This is simulated demo data, not live inverter data.")

st.table([
    {"Parameter": "Plant Power", "Value": "5.2 kW"},
    {"Parameter": "Daily Energy", "Value": "25 kWh"},
    {"Parameter": "Plant Status", "Value": "Demo Online"},
    {"Parameter": "Plant Health", "Value": "Normal"},
    {"Parameter": "Detected Fault", "Value": "No Active Fault"},
])
