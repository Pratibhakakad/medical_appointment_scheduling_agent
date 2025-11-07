import React, { useState } from "react";
import SlotSelector from "./SlotSelector";
import BookingForm from "./BookingForm";
import Confirmation from "./Confirmation";
import { getAvailability, bookAppointment } from "../api";

export default function ChatInterface() {
  const [step, setStep] = useState(1);
  const [appointmentType, setAppointmentType] = useState("consultation");
  const [date, setDate] = useState("");
  const [slots, setSlots] = useState([]);
  const [selectedSlot, setSelectedSlot] = useState(null);
  const [confirmation, setConfirmation] = useState(null);

  const handleCheckAvailability = async () => {
    if (!date) return alert("Please select a date");
    const res = await getAvailability(date, appointmentType);
    setSlots(res.data.available_slots);
    setStep(2);
  };

  const handleBook = async (patient, reason) => {
    try {
      const payload = {
        appointment_type: appointmentType,
        date,
        start_time: selectedSlot.start_time,
        patient,
        reason
      };
      const res = await bookAppointment(payload);
      setConfirmation(res.data);
      setStep(4);
    } catch (err) {
      alert(err.response?.data?.detail || "Booking failed");
    }
  };

  return (
    <div>
      {step === 1 && (
        <div className="space-y-3">
          <label className="block">
            <span className="text-gray-700">Appointment Type</span>
            <select
              className="mt-1 block w-full border rounded-md p-2"
              value={appointmentType}
              onChange={(e) => setAppointmentType(e.target.value)}
            >
              <option value="consultation">Consultation (30 min)</option>
              <option value="followup">Follow-up (15 min)</option>
              <option value="physical">Physical Exam (45 min)</option>
              <option value="specialist">Specialist (60 min)</option>
            </select>
          </label>

          <label className="block">
            <span className="text-gray-700">Preferred Date</span>
            <input
              type="date"
              className="mt-1 block w-full border rounded-md p-2"
              value={date}
              onChange={(e) => setDate(e.target.value)}
            />
          </label>

          <button
            onClick={handleCheckAvailability}
            className="bg-blue-600 text-white w-full py-2 rounded-md hover:bg-blue-700"
          >
            Check Availability
          </button>
        </div>
      )}

      {step === 2 && (
        <SlotSelector
          slots={slots}
          onSelect={(slot) => {
            setSelectedSlot(slot);
            setStep(3);
          }}
          onBack={() => setStep(1)}
        />
      )}

      {step === 3 && (
        <BookingForm
          date={date}
          slot={selectedSlot}
          appointmentType={appointmentType}
          onBack={() => setStep(2)}
          onSubmit={handleBook}
        />
      )}

      {step === 4 && <Confirmation confirmation={confirmation} onReset={() => setStep(1)} />}
    </div>
  );
}
