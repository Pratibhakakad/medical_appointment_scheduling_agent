# Appointment Scheduling Agent — Mock Calendly Integration 

## Overview
This FastAPI mock implements Calendly-like endpoints:
- `GET /api/calendly/availability?date=YYYY-MM-DD&appointment_type=TYPE`
- `POST /api/calendly/book`

It demonstrates slot generation, conflict detection, booking creation, and JSON responses suitable for evaluation.

## Requirements
- Python 3.10+
- Install dependencies:
  pip install -r requirements.txt

## Run locally
1. Make sure `data/doctor_schedule.json` exists (a sample is provided).
2. Start server:
   uvicorn backend.main:app --reload
3. Open docs:
   http://127.0.0.1:8000/docs

## API Examples
- Check availability:
  GET /api/calendly/availability?date=2025-11-07&appointment_type=consultation
- Book:
  POST /api/calendly/book
  Body: { appointment_type, date, start_time, patient: {name,email,phone}, reason }

## Notes / Next steps
- The data is persisted to `data/doctor_schedule.json` for simplicity.
- Replace the JSON store with a real DB for concurrency and durability.
- Add authentication and rate-limits for production.
- Extend to support buffers between appointments, timezone conversions, and recurring event types.
