import streamlit as st
import sqlite3

from database import get_medications


st.set_page_config(
    page_title="CareVoice Caregiver Dashboard",
    page_icon="👨‍⚕️",
    layout="wide"
)


# -----------------------------
# Helper: get alerts
# -----------------------------
def get_alerts():

    conn = sqlite3.connect("carevoice.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT alert_type, created_at
        FROM alerts
        ORDER BY id DESC
        LIMIT 20
    """)

    alerts = cursor.fetchall()

    conn.close()

    return alerts


# -----------------------------
# Header
# -----------------------------
st.title("👨‍⚕️ CareVoice Caregiver Dashboard")

st.write(
    "Monitor medication status and recent support requests."
)

st.divider()


# -----------------------------
# Medication Status
# -----------------------------
st.header("💊 Medication Status")

medicines = get_medications()

if not medicines:

    st.info("No medications found.")

else:

    for medicine in medicines:

        medicine_id, name, time_text, status, date_taken = medicine

        with st.container(border=True):

            if status == "Taken":

                st.subheader(f"✅ {name}")
                st.success("Taken")

                if date_taken:
                    st.write(
                        f"**Taken at:** {date_taken}"
                    )

            else:

                st.subheader(f"⏰ {name}")
                st.warning("Pending")

            st.write(
                f"**Scheduled time:** {time_text}"
            )


st.divider()


# -----------------------------
# Recent Alerts
# -----------------------------
st.header("🚨 Recent Alerts")

alerts = get_alerts()

if not alerts:

    st.info("No alerts have been recorded.")

else:

    for alert_type, created_at in alerts:

        with st.container(border=True):

            if "Emergency" in alert_type:
                st.error(
                    f"🚨 {alert_type}"
                )

            elif "Food" in alert_type:
                st.warning(
                    f"🍲 {alert_type}"
                )

            elif "Water" in alert_type:
                st.info(
                    f"💧 {alert_type}"
                )

            else:
                st.info(
                    f"👤 {alert_type}"
                )

            st.write(
                f"**Time:** {created_at}"
            )


st.divider()


# -----------------------------
# Summary
# -----------------------------
st.header("📊 Today's Summary")

taken = 0
pending = 0

for medicine in medicines:

    if medicine[3] == "Taken":
        taken += 1
    else:
        pending += 1


col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Medicines Taken",
        taken
    )

with col2:
    st.metric(
        "Medicines Pending",
        pending
    )

with col3:
    st.metric(
        "Recent Alerts",
        len(alerts)
    )


st.divider()

st.caption(
    "CareVoice caregiver monitoring dashboard."
)