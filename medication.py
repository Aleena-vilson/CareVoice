from datetime import datetime, timedelta
from database import (
    create_tables,
    add_default_medications,
    get_medications,
    mark_medicine_taken
)

create_tables()
add_default_medications()


def get_next_medicine():
    now = datetime.now()
    medicines = get_medications()

    upcoming = []

    for medicine in medicines:
        medicine_id, name, time_text, status, date_taken = medicine

        if status == "Taken":
            continue

        medicine_time = datetime.strptime(
            time_text,
            "%H:%M"
        ).replace(
            year=now.year,
            month=now.month,
            day=now.day
        )

        if medicine_time >= now:
            upcoming.append(
                (medicine_time, medicine)
            )

    # If today's remaining medicines have passed,
    # use tomorrow's first pending medicine.
    if not upcoming:
        for medicine in medicines:
            medicine_id, name, time_text, status, date_taken = medicine

            if status == "Taken":
                continue

            medicine_time = datetime.strptime(
                time_text,
                "%H:%M"
            ).replace(
                year=now.year,
                month=now.month,
                day=now.day
            ) + timedelta(days=1)

            upcoming.append(
                (medicine_time, medicine)
            )

    if not upcoming:
        return None, None

    upcoming.sort(key=lambda item: item[0])

    return upcoming[0]


def medication_response():
    medicine_time, medicine = get_next_medicine()

    if medicine is None:
        return "You have no pending medicine reminders."

    medicine_id, name, time_text, status, date_taken = medicine

    remaining = medicine_time - datetime.now()

    total_minutes = max(
        0,
        int(remaining.total_seconds() // 60)
    )

    hours = total_minutes // 60
    minutes = total_minutes % 60

    return (
        f"Your next medicine is {name} at {time_text}. "
        f"You have {hours} hours and {minutes} minutes remaining."
    )


def mark_next_medicine_taken():
    medicine_time, medicine = get_next_medicine()

    if medicine is None:
        return "There are no pending medicines to mark as taken."

    medicine_id, name, time_text, status, date_taken = medicine

    mark_medicine_taken(medicine_id)

    return f"{name} has been marked as taken."