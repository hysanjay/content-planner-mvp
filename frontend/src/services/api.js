import axios from "axios";

/*
 This creates a reusable axios object
 so we don’t repeat the backend URL everywhere
*/
const api = axios.create({
  baseURL: "http://127.0.0.1:8000",
});

export default api;
