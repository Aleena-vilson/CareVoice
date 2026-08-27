import os
import smtplib
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

from database import save_alert


# -----------------------------
# Load email settings
# -----------------------------
load_dotenv()

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD")
CAREGIVER_EMAIL = os.getenv("CAREGIVER_EMAIL")


# -----------------------------
# Send caregiver alert
# -----------------------------
def send_alert(alert_type):

    current_time = datetime.now().strftime("%d-%m-%Y %H:%M")

    # 1. SAVE ALERT TO SQLITE DATABASE
    try:
        save_alert(alert_type)
        print("Alert saved to database:", alert_type)

    except Exception as error:
        print("Database alert error:", error)


    # 2. SAVE TEXT FILE BACKUP
    alert_message = f"""
CareVoice Alert

Type: {alert_type}
Time: {current_time}

Please check on the elderly user.
"""

    try:

        with open(
            "caregiver_alerts.txt",
            "a",
            encoding="utf-8"
        ) as file:

            file.write(alert_message)
            file.write("\n----------------------\n")

    except Exception as error:
        print("Alert file error:", error)


    # 3. SEND EMAIL
    try:

        email = MIMEMultipart()

        email["From"] = SENDER_EMAIL
        email["To"] = CAREGIVER_EMAIL
        email["Subject"] = f"CareVoice Alert - {alert_type}"

        body = f"""
CareVoice Caregiver Notification

Alert Type: {alert_type}

Time: {current_time}

A support request has been detected through CareVoice.

Please check on the elderly user.
"""

        email.attach(
            MIMEText(
                body,
                "plain"
            )
        )

        server = smtplib.SMTP(
            "smtp.gmail.com",
            587
        )

        server.starttls()

        server.login(
            SENDER_EMAIL,
            SENDER_PASSWORD
        )

        server.sendmail(
            SENDER_EMAIL,
            CAREGIVER_EMAIL,
            email.as_string()
        )

        server.quit()

        print("Caregiver email sent successfully.")

        return "I have notified your caregiver."


    except Exception as error:

        print("Email error:", error)

        return (
            "I recorded your request, "
            "but I could not send the caregiver email."
        )