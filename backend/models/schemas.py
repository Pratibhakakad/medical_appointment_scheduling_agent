from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field, EmailStr

class Slot(BaseModel):
    start_time: str  # "09:00"
    end_time: str    # "09:30"
    available: bool

class AvailabilityResponse(BaseModel):
    date: str
    appointment_type: str
    available_slots: List[Slot]

class Patient(BaseModel):
    name: str
    email: EmailStr
    phone: str

class BookingRequest(BaseModel):
    appointment_type: str
    date: str  # "YYYY-MM-DD"
    start_time: str  # "HH:MM"
    patient: Patient
    reason: Optional[str] = None

class BookingResponse(BaseModel):
    booking_id: str
    status: str
    confirmation_code: str
    details: Dict[str, Any]
