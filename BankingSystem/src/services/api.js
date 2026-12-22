import axios from 'axios';

// The built app is served by the backend, so it uses its own address.
// npm start runs on port 3000, with the backend on port 8000.
const backendUrl = process.env.REACT_APP_BACKEND_URL || (process.env.NODE_ENV === 'production'
  ? window.location.origin
  : 'http://localhost:8000');

export const API_URL = `${backendUrl}/api/v1`;
export const WS_URL = backendUrl.replace(/^http/, 'ws');

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add a request interceptor to inject the token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

export default api;
