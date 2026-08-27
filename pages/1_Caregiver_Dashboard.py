import streamlit as st
import sqlite3
from datetime import datetime

from database import get_medications


st.set_page_config(
    page_title="CareVoice Caregiver Dashboard",
    page_icon="👨‍⚕️",
    layout="wide"
)


# -------------------------------------------------
# Read recent alerts
# -------------------------------------------------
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


# -------------------------------------------------
# Styling
# -------------------------------------------------
st.markdown(
    """
    <style>

    [data-testid="stAppViewContainer"] {
        background:
            linear-gradient(
                180deg,
                #EAF6FF 0%,
                #F7FBFF 55%,
                #EEF8FF 100%
            );
    }

    [data-testid="stHeader"] {
        background: rgba(0, 0, 0, 0);
    }

    [data-testid="stSidebar"] {
        background-color: #DDF0FF;
        border-right: 1px solid #C7E4F6;
    }

    .block-container {
        max-width: 1180px;
        padding-top: 1.6rem;
        padding-bottom: 2rem;
    }

    .carevoice-header {
        background: rgba(255, 255, 255, 0.96);
        border: 1px solid #CFE8F8;
        border-radius: 24px;
        padding: 28px 32px;
        margin-bottom: 22px;
        box-shadow: 0 8px 28px rgba(42, 104, 142, 0.10);
    }

    .carevoice-title {
        font-size: 42px;
        line-height: 1.25;
        font-weight: 800;
        color: #123A56;
        margin: 0;
        padding: 3px 0;
    }

    .carevoice-subtitle {
        margin-top: 7px;
        font-size: 18px;
        color: #5A7484;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: rgba(255, 255, 255, 0.96);
        border-radius: 18px;
        border-color: #CFE8F8 !important;
        box-shadow: 0 4px 16px rgba(42, 104, 142, 0.07);
    }

    h1, h2, h3 {
        color: #173F59;
        letter-spacing: -0.2px;
    }

    [data-testid="stMetric"] {
        background-color: rgba(255, 255, 255, 0.96);
        border: 1px solid #D3E9F7;
        border-radius: 16px;
        padding: 14px 16px;
        box-shadow: 0 4px 14px rgba(42, 104, 142, 0.06);
    }

    [data-testid="stAlert"] {
        border-radius: 14px;
    }

    hr {
        border-color: #CDE5F4;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# -------------------------------------------------
# Sidebar branding
# -------------------------------------------------
st.sidebar.markdown("## ❤️ CareVoice")
st.sidebar.caption(
    "Caregiver Monitoring"
)
st.sidebar.info(
    "Review medication status, support requests and recent alerts."
)


# -------------------------------------------------
# Header
# -------------------------------------------------
st.markdown(
    """
    <div class="carevoice-header">
        <div class="carevoice-title">
            👨‍⚕️ CareVoice Caregiver Dashboard
        </div>
        <div class="carevoice-subtitle">
            Monitor medication status and recent support requests.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# -------------------------------------------------
# Load data
# -------------------------------------------------
medicines = get_medications()
alerts = get_alerts()


# -------------------------------------------------
# Today's Summary
# -------------------------------------------------
st.subheader("📊 Today's Summary")

taken = sum(
    1 for medicine in medicines
    if medicine[3] == "Taken"
)

pending = sum(
    1 for medicine in medicines
    if medicine[3] == "Pending"
)

emergency_count = sum(
    1 for alert in alerts
    if "Emergency" in alert[0]
)

food_count = sum(
    1 for alert in alerts
    if "Food" in alert[0]
)

water_count = sum(
    1 for alert in alerts
    if "Water" in alert[0]
)

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        "✅ Taken",
        taken
    )

with col2:
    st.metric(
        "⏰ Pending",
        pending
    )

with col3:
    st.metric(
        "🚨 Emergencies",
        emergency_count
    )

with col4:
    st.metric(
        "🍲 Food",
        food_count
    )

with col5:
    st.metric(
        "💧 Water",
        water_count
    )


st.divider()


# -------------------------------------------------
# Main dashboard layout
# -------------------------------------------------
left, right = st.columns(
    [1.15, 1],
    gap="large"
)


# -------------------------------------------------
# Medication Status
# -------------------------------------------------
with left:
    st.subheader(
        "💊 Medication Status"
    )

    if not medicines:
        st.info(
            "No medications found."
        )

    else:
        for medicine in medicines:
            (
                medicine_id,
                name,
                time_text,
                status,
                date_taken
            ) = medicine

            with st.container(
                border=True
            ):
                if status == "Taken":
                    st.markdown(
                        f"### ✅ {name}"
                    )

                    st.success(
                        "Taken"
                    )

                    if date_taken:
                        try:
                            recorded = datetime.strptime(
                                date_taken,
                                "%Y-%m-%d %H:%M:%S"
                            )

                            st.caption(
                                f"Recorded: {recorded.strftime('%d %B %Y at %H:%M')}"
                            )

                        except ValueError:
                            st.caption(
                                f"Recorded: {date_taken}"
                            )

                else:
                    st.markdown(
                        f"### ⏰ {name}"
                    )

                    st.warning(
                        "Pending"
                    )

                st.write(
                    f"🕒 **Scheduled time:** {time_text}"
                )


# -------------------------------------------------
# Recent Alerts
# -------------------------------------------------
with right:
    st.subheader(
        "🚨 Recent Alerts"
    )

    if not alerts:
        st.info(
            "No alerts have been recorded."
        )

    else:
        for alert_type, created_at in alerts:
            with st.container(
                border=True
            ):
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

                try:
                    alert_time = datetime.strptime(
                        created_at,
                        "%Y-%m-%d %H:%M:%S"
                    )

                    st.write(
                        f"**Time:** {alert_time.strftime('%d %B %Y at %H:%M')}"
                    )

                except ValueError:
                    st.write(
                        f"**Time:** {created_at}"
                    )


# -------------------------------------------------
# Footer
# -------------------------------------------------
st.divider()

st.caption(
    "CareVoice — caregiver monitoring for medication adherence and support requests."
)