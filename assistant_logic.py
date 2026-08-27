from datetime import datetime
from medication import medication_response, mark_next_medicine_taken
from notifications import send_alert


def get_response(text):

    text = text.lower().strip()

    # Greeting
    if "hello" in text or "hi" in text:
        return "Hello. How can I help you today?"

    # Time
    elif "time" in text:
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}"

    # Medication has been taken
    # More flexible than matching only one exact sentence
    elif (
        (
            "medicine" in text
            or "medication" in text
            or "tablet" in text
        )
        and (
            "taken" in text
            or "took" in text
            or "already had" in text
        )
    ):
        return mark_next_medicine_taken()

    # Medication information
    elif (
        "medicine" in text
        or "tablet" in text
        or "medication" in text
    ):
        return medication_response()

    # Emergency
    elif (
        "help" in text
        or "emergency" in text
        or "accident" in text
    ):
        return send_alert("Emergency")

    # Food support
    elif (
        "food" in text
        or "hungry" in text
        or "meal" in text
    ):
        return send_alert("Food Support")

    # Water support
    elif "water" in text or "drink" in text:
        return send_alert("Water Request")

    # Caregiver contact
    elif "caregiver" in text or "family" in text:
        return send_alert("Caregiver Contact Request")

    # Thanks
    elif "thank" in text:
        return "You are welcome."

    # Fallback
    else:
        return "Sorry, I did not understand. Please try again."