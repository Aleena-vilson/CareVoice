import streamlit as st
from streamlit_mic_recorder import mic_recorder
import whisper
import tempfile
import os
from gtts import gTTS
from datetime import datetime
from pathlib import Path

from assistant_logic import get_response
from database import get_medications


st.set_page_config(
    page_title="CareVoice",
    page_icon="❤️",
    layout="wide"
)


# -------------------------------------------------
# Load Whisper model
# -------------------------------------------------
@st.cache_resource
def load_model():
    return whisper.load_model(
        "base",
        download_root="whisper_models"
    )


model = load_model()


# -------------------------------------------------
# Voice output
# -------------------------------------------------
def play_audio(text):
    try:
        tts = gTTS(
            text=text,
            lang="en"
        )

        temp_file = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".mp3"
        )

        temp_path = temp_file.name
        temp_file.close()

        tts.save(temp_path)

        with open(temp_path, "rb") as audio_file:
            audio_bytes = audio_file.read()

        # Reliable browser playback control.
        st.audio(
            audio_bytes,
            format="audio/mp3"
        )

    except Exception as error:
        st.error(
            f"Voice playback error: {error}"
        )


# -------------------------------------------------
# Recent activity
# -------------------------------------------------
def get_recent_activity():
    activities = []

    # Medication activity from SQLite
    try:
        for medicine in get_medications():
            medicine_id, name, time_text, status, date_taken = medicine

            if status == "Taken" and date_taken:
                try:
                    activity_time = datetime.strptime(
                        date_taken,
                        "%Y-%m-%d %H:%M:%S"
                    )
                except ValueError:
                    activity_time = datetime.min

                activities.append(
                    (
                        activity_time,
                        f"✅ Medicine taken: {name}"
                    )
                )
    except Exception:
        pass

    # Caregiver/support alerts from the existing local alert log
    alert_file = "caregiver_alerts.txt"

    if os.path.exists(alert_file):
        try:
            content = Path(
                alert_file
            ).read_text(
                encoding="utf-8"
            )

            for block in content.split(
                "----------------------"
            ):
                alert_type = None
                alert_time = None

                for line in block.splitlines():
                    line = line.strip()

                    if line.startswith("Type:"):
                        alert_type = line.replace(
                            "Type:",
                            "",
                            1
                        ).strip()

                    elif line.startswith("Time:"):
                        alert_time = line.replace(
                            "Time:",
                            "",
                            1
                        ).strip()

                if alert_type and alert_time:
                    try:
                        activity_time = datetime.strptime(
                            alert_time,
                            "%d-%m-%Y %H:%M"
                        )
                    except ValueError:
                        activity_time = datetime.min

                    if "Emergency" in alert_type:
                        icon = "🚨"
                    elif "Food" in alert_type:
                        icon = "🍲"
                    elif "Water" in alert_type:
                        icon = "💧"
                    else:
                        icon = "📩"

                    activities.append(
                        (
                            activity_time,
                            f"{icon} {alert_type}"
                        )
                    )

        except Exception:
            pass

    activities.sort(
        key=lambda item: item[0],
        reverse=True
    )

    return activities[:6]


# -------------------------------------------------
# Styling
# -------------------------------------------------
st.markdown(
    """
    <style>

    /* Main background */
    [data-testid="stAppViewContainer"] {
        background:
            linear-gradient(
                180deg,
                #EAF6FF 0%,
                #F6FBFF 55%,
                #EEF8FF 100%
            );
    }

    /* Transparent Streamlit top bar */
    [data-testid="stHeader"] {
        background: rgba(0, 0, 0, 0);
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #DDF0FF;
        border-right: 1px solid #C7E4F6;
    }

    /* Page width and spacing */
    .block-container {
        max-width: 1180px;
        padding-top: 1.6rem;
        padding-bottom: 2rem;
    }

    /* Main branded header */
    .carevoice-header {
        background: rgba(255, 255, 255, 0.96);
        border: 1px solid #CFE8F8;
        border-radius: 24px;
        padding: 28px 32px;
        margin-bottom: 22px;
        box-shadow: 0 8px 28px rgba(42, 104, 142, 0.10);
    }

    .carevoice-title {
        font-size: 46px;
        line-height: 1.25;
        font-weight: 800;
        color: #123A56;
        margin: 0;
        padding: 3px 0;
    }

    .carevoice-subtitle {
        margin-top: 7px;
        font-size: 19px;
        font-weight: 500;
        color: #5A7484;
    }

    .carevoice-note {
        margin-top: 11px;
        font-size: 15px;
        color: #6E8795;
    }

    /* Native bordered containers */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: rgba(255, 255, 255, 0.95);
        border-radius: 18px;
        border-color: #CFE8F8 !important;
        box-shadow: 0 4px 16px rgba(42, 104, 142, 0.07);
    }

    /* Section headings */
    h1, h2, h3 {
        color: #173F59;
        letter-spacing: -0.2px;
    }

    /* Buttons */
    .stButton > button {
        min-height: 54px;
        border-radius: 14px;
        font-size: 17px;
        font-weight: 700;
        background-color: #FFFFFF;
        color: #123A56;
        border: 1px solid #9FD0EC;
        box-shadow: 0 3px 10px rgba(42, 104, 142, 0.06);
    }

    .stButton > button:hover {
        background-color: #F1FAFF;
        border-color: #5AB2E3;
        color: #0E334B;
    }

    /* Chat messages */
    [data-testid="stChatMessage"] {
        background-color: rgba(255, 255, 255, 0.95);
        border: 1px solid #D6EAF8;
        border-radius: 16px;
        box-shadow: 0 3px 12px rgba(42, 104, 142, 0.05);
    }

    /* Info/status boxes */
    [data-testid="stAlert"] {
        border-radius: 14px;
    }

    /* Audio player spacing */
    [data-testid="stAudio"] {
        margin-top: 8px;
        margin-bottom: 8px;
    }

    /* Dividers */
    hr {
        border-color: #CDE5F4;
    }

    /* Small helper cards */
    .helper-card {
        background-color: rgba(255, 255, 255, 0.92);
        border: 1px solid #D5EAF7;
        border-radius: 16px;
        padding: 16px 18px;
        margin-bottom: 12px;
    }

    .helper-card-title {
        font-weight: 750;
        color: #173F59;
        margin-bottom: 5px;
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
    "AI Voice Assistant for Elderly Care"
)
st.sidebar.info(
    "Use the navigation above to switch between the elderly and caregiver dashboards."
)


# -------------------------------------------------
# Main header
# -------------------------------------------------
st.markdown(
    """
    <div class="carevoice-header">
        <div class="carevoice-title">
            ❤️ CareVoice
        </div>
        <div class="carevoice-subtitle">
            AI Voice Assistant for Elderly Care
        </div>
        <div class="carevoice-note">
            Voice support, medication reminders and caregiver communication in one simple interface.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# -------------------------------------------------
# Main layout
# -------------------------------------------------
left, right = st.columns(
    [1.35, 1],
    gap="large"
)


# -------------------------------------------------
# LEFT SIDE
# -------------------------------------------------
with left:
    with st.container(border=True):
        st.subheader(
            "🎤 Talk to CareVoice"
        )

        st.write(
            "Press the microphone button, speak naturally, then stop recording."
        )

        audio = mic_recorder(
            start_prompt="🎤 Start Speaking",
            stop_prompt="⏹ Stop Recording",
            key="voice"
        )

        if audio:
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".wav"
            ) as temp_audio:
                temp_audio.write(
                    audio["bytes"]
                )
                audio_path = temp_audio.name

            try:
                with st.spinner(
                    "CareVoice is listening..."
                ):
                    result = model.transcribe(
                        audio_path,
                        language="en"
                    )

                user_text = result[
                    "text"
                ].strip()

                if user_text:
                    st.chat_message(
                        "user"
                    ).write(
                        user_text
                    )

                    response = get_response(
                        user_text
                    )

                    st.chat_message(
                        "assistant"
                    ).write(
                        response
                    )

                    play_audio(
                        response
                    )

                else:
                    st.warning(
                        "I could not hear a clear message. Please try again."
                    )

            finally:
                try:
                    os.remove(
                        audio_path
                    )
                except PermissionError:
                    pass

    st.write("")

    st.subheader(
        "🚨 Emergency Support"
    )

    emergency_col, caregiver_col = st.columns(
        2
    )

    with emergency_col:
        if st.button(
            "🚨 I Need Help",
            use_container_width=True
        ):
            response = get_response(
                "I need help"
            )

            st.error(
                response
            )

            play_audio(
                response
            )

    with caregiver_col:
        if st.button(
            "👤 Contact Caregiver",
            use_container_width=True
        ):
            response = get_response(
                "contact caregiver"
            )

            st.info(
                response
            )

            play_audio(
                response
            )

    st.write("")

    st.subheader(
        "🍲 Daily Support"
    )

    food_col, water_col = st.columns(
        2
    )

    with food_col:
        if st.button(
            "🍲 Request Food",
            use_container_width=True
        ):
            response = get_response(
                "I need food"
            )

            st.warning(
                response
            )

            play_audio(
                response
            )

    with water_col:
        if st.button(
            "💧 Request Water",
            use_container_width=True
        ):
            response = get_response(
                "I need water"
            )

            st.info(
                response
            )

            play_audio(
                response
            )


# -------------------------------------------------
# RIGHT SIDE
# -------------------------------------------------
with right:
    st.subheader(
        "💊 Today's Medication"
    )

    medicines = get_medications()

    if not medicines:
        st.info(
            "No medications have been added."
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

            if status == "Taken":
                status_icon = "✅"
            else:
                status_icon = "⏰"

            with st.container(
                border=True
            ):
                st.markdown(
                    f"### {status_icon} {name}"
                )

                st.write(
                    f"🕒 **Scheduled time:** {time_text}"
                )

                if status == "Taken":
                    st.success(
                        "✅ Status: Taken"
                    )

                    if date_taken:
                        st.caption(
                            f"Recorded: {date_taken}"
                        )

                else:
                    st.warning(
                        "⏰ Status: Pending"
                    )

    st.divider()

    st.subheader(
        "📋 Today's Activity"
    )

    recent_activity = get_recent_activity()

    if not recent_activity:
        st.info(
            "No activity recorded yet."
        )

    else:
        with st.container(
            border=True
        ):
            for activity_time, activity_text in recent_activity:
                if activity_time == datetime.min:
                    st.write(
                        activity_text
                    )
                else:
                    st.write(
                        f"**{activity_time.strftime('%H:%M')}** — {activity_text}"
                    )

    st.divider()

    st.subheader(
        "💡 Try saying"
    )

    st.markdown(
        """
        <div class="helper-card">
            <div class="helper-card-title">Examples</div>
            • When is my next medicine?<br>
            • I have taken my medicine.<br>
            • What time is it?<br>
            • I need help.<br>
            • I need food.<br>
            • I need water.<br>
            • Contact my caregiver.
        </div>
        """,
        unsafe_allow_html=True
    )


# -------------------------------------------------
# Footer
# -------------------------------------------------
st.divider()

st.caption(
    "CareVoice prototype — voice-based elderly care, medication support and caregiver communication."
)