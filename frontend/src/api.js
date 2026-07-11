import axios from "axios";

const API_BASE = import.meta.env.VITE_API_URL || "http://localhost:8000";

const client = axios.create({ baseURL: API_BASE });

export const api = {
  listHabits: () => client.get("/api/habits").then((r) => r.data),
  createHabit: (payload) => client.post("/api/habits", payload).then((r) => r.data),
  updateHabit: (id, payload) => client.patch(`/api/habits/${id}`, payload).then((r) => r.data),
  deleteHabit: (id) => client.delete(`/api/habits/${id}`),
  logHabit: (id, payload) => client.post(`/api/habits/${id}/logs`, payload).then((r) => r.data),
  unlogHabit: (id, dateStr) => client.delete(`/api/habits/${id}/logs/${dateStr}`),
};
