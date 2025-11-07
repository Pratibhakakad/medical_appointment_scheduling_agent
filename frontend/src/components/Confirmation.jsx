import React from "react";

export default function Confirmation({ confirmation, onReset }) {
  if (!confirmation) return null;
  const { details } = confirmation;
  return (
    <div className="text-center space-y-3">
      <h2 className="text-green-600 font-semibold text-xl">✅ Appointment Confirmed</h2>
      <p>
        {details.appointment_type} on <b>{details.date}</b> at{" "}
        <b>{details.start_time}</b>
      </p>
      <p>Confirmation Code: <b>{confirmation.confirmation_code}</b></p>
      <p>
        We’ve sent a confirmation email to <b>{details.patient.email}</b>
      </p>
      <button
        onClick={onReset}
        className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700"
      >
        New Booking
      </button>
    </div>
  );
}
