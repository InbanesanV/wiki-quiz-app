import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000",
});

export const generateQuiz = (url) =>
  API.post("/api/generate-quiz", { url });

export const fetchHistory = () =>
  API.get("/api/quizzes");

export const fetchQuizById = (id) =>
  API.get(`/api/quizzes/${id}`);
