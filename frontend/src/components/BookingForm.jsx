import React, { useState } from "react";

export default function BookingForm({ date, slot, appointmentType, onBack, onSubmit }) {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [phone, setPhone] = useState("");
  const [reason, setReason] = useState("");

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit({ name, email, phone }, reason);
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-3">
      <h2 className="font-semibold text-lg mb-2">Confirm Appointment</h2>
      <p className="text-gray-600 text-sm mb-3">
        {appointmentType} on {date} at {slot.start_time}
      </p>

      <input
        type="text"
        placeholder="Full Name"
        required
        className="w-full border rounded-md p-2"
        value={name}
        onChange={(e) => setName(e.target.value)}
      />
      <input
        type="email"
        placeholder="Email"
        required
        className="w-full border rounded-md p-2"
        value={email}
        onChange={(e) => setEmail(e.target.value)}
      />
      <input
        type="tel"
        placeholder="Phone"
        required
        className="w-full border rounded-md p-2"
        value={phone}
        onChange={(e) => setPhone(e.target.value)}
      />
      <textarea
        placeholder="Reason for visit (optional)"
        className="w-full border rounded-md p-2"
        value={reason}
        onChange={(e) => setReason(e.target.value)}
      />

      <div className="flex justify-between">
        <button type="button" onClick={onBack} className="text-blue-600 hover:underline">
          ← Back
        </button>
        <button
          type="submit"
          className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700"
        >
          Confirm Booking
        </button>
      </div>
    </form>
  );
}
