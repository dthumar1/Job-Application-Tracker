import axios from 'axios';
import { JobApplication, JobApplicationCreate, JobApplicationUpdate, DashboardStats } from '../types';

const API_BASE_URL = '/api/v1';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const jobApplicationApi = {
  getAllApplications: async (params?: {
    skip?: number;
    limit?: number;
    query?: string;
    company?: string;
    status?: string;
    location?: string;
    sort_by?: string;
    sort_order?: string;
  }): Promise<JobApplication[]> => {
    const response = await api.get('/applications', { params });
    return response.data;
  },

  getApplicationById: async (id: number): Promise<JobApplication> => {
    const response = await api.get(`/applications/${id}`);
    return response.data;
  },

  createApplication: async (application: JobApplicationCreate): Promise<JobApplication> => {
    const response = await api.post('/applications', application);
    return response.data;
  },

  updateApplication: async (id: number, application: JobApplicationUpdate): Promise<JobApplication> => {
    const response = await api.put(`/applications/${id}`, application);
    return response.data;
  },

  deleteApplication: async (id: number): Promise<void> => {
    await api.delete(`/applications/${id}`);
  },

  getDashboardStats: async (): Promise<DashboardStats> => {
    const response = await api.get('/dashboard/stats');
    return response.data;
  },
};
