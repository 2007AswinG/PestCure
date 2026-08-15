import axios from 'axios';

const API_BASE_URL =
  process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 60000,
});

// Add authentication token if available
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

export const endpoints = {
  // =========================================================
  // AUTHENTICATION
  // =========================================================

  login: (data) => {
    return api.post('/auth/login', data);
  },

  register: (data) => {
    return api.post('/auth/register', data);
  },

  // =========================================================
  // IMAGES
  // =========================================================

  uploadImage: (file) => {
    const formData = new FormData();

    formData.append('file', file);

    return api.post('/images/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
  },

  getImagePreview: (imageId) => {
    return api.get(`/images/preview/${imageId}`);
  },

  // =========================================================
  // PEST ANALYSIS
  // =========================================================

  /*
   * Complete analysis endpoint.
   *
   * Sends:
   * - insect image
   * - insect count
   * - crop ID
   * - growth stage ID
   *
   * Backend performs:
   * - YOLO detection
   * - pest identification
   * - beneficial/non-beneficial classification
   * - threshold lookup
   * - risk calculation
   * - product lookup
   * - report generation
   */

  analyzePest: (file, count, cropId, growthStageId) => {
    const formData = new FormData();

    formData.append('file', file);
    formData.append('count', String(count));
    formData.append('crop_id', String(cropId));
    formData.append('growth_stage_id', String(growthStageId));

    return api.post('/predictions/analyze', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
  },

  /*
   * Existing report endpoint.
   * Kept here in case you need it later.
   */
  generateReport: (data) => {
    return api.post('/predictions/generate-report', data);
  },

  getReport: (reportId) => {
    return api.get(`/predictions/report/${reportId}`);
  },

  getDetectionHistory: (limit = 10) => {
    return api.get(`/predictions/history?limit=${limit}`);
  },

  // =========================================================
  // REFERENCE DATA
  // =========================================================

  getPests: () => {
    return api.get('/thresholds/pests');
  },

  getCrops: () => {
    return api.get('/thresholds/crops');
  },

  getGrowthStages: () => {
    return api.get('/thresholds/growth-stages');
  },

  getThresholds: (filters = {}) => {
    return api.get('/thresholds/thresholds', {
      params: filters,
    });
  },

  getProducts: (filters = {}) => {
    return api.get('/thresholds/products', {
      params: filters,
    });
  },

  // =========================================================
  // ADMIN
  // =========================================================

  createPest: (data) => {
    return api.post('/thresholds/pests', data);
  },

  createCrop: (data) => {
    return api.post('/thresholds/crops', data);
  },

  createGrowthStage: (data) => {
    return api.post('/thresholds/growth-stages', data);
  },

  createThreshold: (data) => {
    return api.post('/thresholds/thresholds', data);
  },

  createProduct: (data) => {
    return api.post('/thresholds/products', data);
  },
};

export default api;