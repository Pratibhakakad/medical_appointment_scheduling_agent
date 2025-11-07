import React from "react";
import ChatInterface from "./components/ChatInterface";

export default function App() {
  return (
    <div className="min-h-screen bg-gray-100 flex justify-center items-center p-6">
      <div className="bg-white rounded-2xl shadow-lg w-full max-w-md p-4">
        <h1 className="text-2xl font-semibold mb-3 text-center text-blue-700">
          🩺 Appointment Scheduler
        </h1>
        <ChatInterface />
      </div>
    </div>
  );
}
