from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from ..models.schemas import AvailabilityResponse, Slot, BookingRequest, BookingResponse
from ..tools.availability_tool import generate_slots_for_date
from ..tools.booking_tool import can_book_slot, create_booking

router = APIRouter(prefix="/api/calendly", tags=["calendly"])

@router.get("/availability", response_model=AvailabilityResponse)
def get_availability(date: str = Query(..., description="YYYY-MM-DD"),
                     appointment_type: str = Query("consultation", description="consultation|followup|physical|specialist")):
    """
    Return available slots for a date and appointment type.
    """
    # generate candidate slots then return as response
    try:
        slots = generate_slots_for_date(date, appointment_type)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    slot_objs = [Slot(start_time=s["start_time"], end_time=s["end_time"], available=s["available"]) for s in slots]

    return AvailabilityResponse(date=date, appointment_type=appointment_type, available_slots=slot_objs)

@router.post("/book", response_model=BookingResponse)
def book_appointment(req: BookingRequest):
    """
    Attempt to create a booking. Performs validation and conflict checks.
    """
    # validate can book
    ok, reason = can_book_slot(req.date, req.start_time, req.appointment_type)
    if not ok:
        raise HTTPException(status_code=409, detail=reason)

    # create booking
    booking = create_booking(req.dict())
    details = {
        "date": booking["date"],
        "start_time": booking["start_time"],
        "end_time": booking["end_time"],
        "appointment_type": booking["appointment_type"],
        "patient": booking["patient"],
        "reason": booking["reason"]
    }

    return BookingResponse(
        booking_id=booking["booking_id"],
        status="confirmed",
        confirmation_code=booking["confirmation_code"],
        details=details
    )
