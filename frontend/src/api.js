import axios from "axios";

const API = axios.create({
  baseURL: "/api/calendly"
});

export const getAvailability = async (date, type) =>
  API.get(`/availability?date=${date}&appointment_type=${type}`);

export const bookAppointment = async (payload) =>
  API.post("/book", payload);
