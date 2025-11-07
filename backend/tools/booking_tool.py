import json
import os
from datetime import datetime, timedelta
import random
import string

BASE_DIR = os.path.join(os.path.dirname(__file__), '..', '..')
DATA_FILE = os.path.join(BASE_DIR, 'data', 'doctor_schedule.json')
from .availability_tool import APPOINTMENT_DURATIONS

def _load_schedule():
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def _save_schedule(schedule):
    with open(DATA_FILE, 'w') as f:
        json.dump(schedule, f, indent=2)

def _generate_booking_id() -> str:
    return f"APPT-{datetime.utcnow().year}-{random.randint(1000,9999)}"

def _generate_confirmation_code(length=6) -> str:
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))

def _time_from_str(s: str):
    return datetime.strptime(s, "%H:%M").time()

def _overlaps(start1, end1, start2, end2):
    return not (end1 <= start2 or end2 <= start1)

def can_book_slot(date: str, start_time: str, appointment_type: str) -> (bool, str):
    """
    Check conflicts. Return (True, "") if can book otherwise (False, reason).
    """
    schedule = _load_schedule()
    duration = APPOINTMENT_DURATIONS.get(appointment_type.lower(), 30)
    start_dt = datetime.strptime(f"{date} {start_time}", "%Y-%m-%d %H:%M")
    end_dt = start_dt + timedelta(minutes=duration)

    # check inside working hours
    wh = schedule.get("working_hours", {})
    weekday = start_dt.strftime("%A").lower()
    hours = wh.get(weekday)
    if not hours:
        return False, "Clinic closed on requested day."

    start_work = datetime.strptime(f"{date} {hours[0]}", "%Y-%m-%d %H:%M")
    end_work = datetime.strptime(f"{date} {hours[1]}", "%Y-%m-%d %H:%M")

    if start_dt < start_work or end_dt > end_work:
        return False, "Requested time outside working hours."

    # check existing bookings
    for b in schedule.get("existing_bookings", []):
        if b.get("date") != date:
            continue
        bs = datetime.strptime(f"{date} {b['start_time']}", "%Y-%m-%d %H:%M")
        be = datetime.strptime(f"{date} {b['end_time']}", "%Y-%m-%d %H:%M")
        if _overlaps(start_dt, end_dt, bs, be):
            return False, "Time conflicts with an existing booking."

    return True, ""

def create_booking(body: dict):
    schedule = _load_schedule()
    appointment_type = body["appointment_type"].lower()
    date = body["date"]
    start_time = body["start_time"]
    duration = APPOINTMENT_DURATIONS.get(appointment_type, 30)
    start_dt = datetime.strptime(f"{date} {start_time}", "%Y-%m-%d %H:%M")
    end_dt = start_dt + timedelta(minutes=duration)

    booking = {
        "booking_id": _generate_booking_id(),
        "date": date,
        "start_time": start_dt.strftime("%H:%M"),
        "end_time": end_dt.strftime("%H:%M"),
        "appointment_type": appointment_type,
        "patient": body["patient"],
        "reason": body.get("reason", ""),
        "confirmation_code": _generate_confirmation_code()
    }

    # append and save
    schedule.setdefault("existing_bookings", []).append(booking)
    _save_schedule(schedule)
    return booking
