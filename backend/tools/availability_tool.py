import json
from datetime import datetime, timedelta, time
from typing import List, Dict, Any
import os

BASE_DIR = os.path.join(os.path.dirname(__file__), '..', '..')
DATA_FILE = os.path.join(BASE_DIR, 'data', 'doctor_schedule.json')


APPOINTMENT_DURATIONS = {
    "consultation": 30,
    "followup": 15,
    "physical": 45,
    "specialist": 60
}

def _load_schedule() -> Dict[str, Any]:
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def _time_from_str(s: str) -> time:
    return datetime.strptime(s, "%H:%M").time()

def _str_from_time(t: time) -> str:
    return t.strftime("%H:%M")

def generate_slots_for_date(date_str: str, appointment_type: str) -> List[Dict[str, Any]]:
    """
    Return list of slots with availability flag for a date and appointment type.
    """
    schedule = _load_schedule()
    wh = schedule.get("working_hours", {})
    interval = schedule.get("slot_interval_minutes", 15)

    # parse requested date to get weekday
    dt = datetime.strptime(date_str, "%Y-%m-%d").date()
    weekday = dt.strftime("%A").lower()  # monday, tuesday, ...
    hours = wh.get(weekday)
    if not hours:
        return []  # closed that day

    start_work = _time_from_str(hours[0])
    end_work = _time_from_str(hours[1])

    duration = APPOINTMENT_DURATIONS.get(appointment_type.lower())
    if not duration:
        # default to 30 if unknown
        duration = 30

    # build all candidate slots (start at minute granularity of interval)
    slots = []
    current_dt = datetime.combine(dt, start_work)
    end_dt = datetime.combine(dt, end_work)

    while True:
        slot_end_dt = current_dt + timedelta(minutes=duration)
        if slot_end_dt > end_dt:
            break
        slots.append({
            "start": current_dt.time().strftime("%H:%M"),
            "end": slot_end_dt.time().strftime("%H:%M")
        })
        current_dt += timedelta(minutes=interval)

    # check existing bookings to mark availability
    existing = schedule.get("existing_bookings", [])
    unavailable_ranges = []
    for b in existing:
        if b.get("date") == date_str:
            s = datetime.strptime(b["start_time"], "%H:%M").time()
            e = datetime.strptime(b["end_time"], "%H:%M").time()
            unavailable_ranges.append((s, e))

    def is_overlapping(s1, e1, s2, e2):
        # times are datetime.time
        return not (e1 <= s2 or e2 <= s1)

    result = []
    for s in slots:
        s_time = datetime.strptime(s["start"], "%H:%M").time()
        e_time = datetime.strptime(s["end"], "%H:%M").time()
        available = True
        for (us, ue) in unavailable_ranges:
            if is_overlapping(s_time, e_time, us, ue):
                available = False
                break
        result.append({
            "start_time": s["start"],
            "end_time": s["end"],
            "available": available
        })

    return result
