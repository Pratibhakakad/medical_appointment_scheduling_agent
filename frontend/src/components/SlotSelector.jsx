import React from "react";

export default function SlotSelector({ slots, onSelect, onBack }) {
  const available = slots.filter((s) => s.available);
  return (
    <div>
      <h2 className="text-lg font-semibold mb-2">Available Slots</h2>
      {available.length === 0 && (
        <p className="text-gray-500 mb-4">
          No available slots for this date. Try another date.
        </p>
      )}
      <div className="grid grid-cols-2 gap-2">
        {available.map((s, i) => (
          <button
            key={i}
            className="border rounded-md p-2 hover:bg-blue-100"
            onClick={() => onSelect(s)}
          >
            {s.start_time} – {s.end_time}
          </button>
        ))}
      </div>
      <button
        onClick={onBack}
        className="mt-3 text-sm text-blue-600 hover:underline"
      >
        ← Back
      </button>
    </div>
  );
}
