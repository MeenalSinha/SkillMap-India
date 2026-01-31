import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// User APIs
export const userAPI = {
  create: (userData) => api.post('/users/', userData),
  get: (userId) => api.get(`/users/${userId}`),
  update: (userId, userData) => api.put(`/users/${userId}`, userData),
};

// Skills APIs
export const skillsAPI = {
  getAll: (params) => api.get('/skills/', { params }),
  getById: (skillId) => api.get(`/skills/${skillId}`),
};

// Regional Demand APIs
export const regionalDemandAPI = {
  get: (state, district) => api.get('/regional-demand/', {
    params: { state, district }
  }),
};

// Recommendations APIs
export const recommendationsAPI = {
  generate: (userId, topN = 3) => api.post(`/recommendations/${userId}`, null, {
    params: { top_n: topN }
  }),
  get: (userId) => api.get(`/recommendations/${userId}`),
};

// Learning Resources APIs
export const learningResourcesAPI = {
  getBySkill: (skillId) => api.get(`/learning-resources/${skillId}`),
};

// Chat APIs
export const chatAPI = {
  send: (chatData) => api.post('/chat/', chatData),
};

// Analytics APIs
export const analyticsAPI = {
  getOverview: () => api.get('/analytics/overview'),
};

export default api;
