import axios from 'axios';
import type { TripPlanRequest, TripPlanResponse } from '../types';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const tripApi = {
  generatePlan: async (request: TripPlanRequest): Promise<TripPlanResponse> => {
    const response = await api.post<TripPlanResponse>('/trip/plan', request);
    return response.data;
  },
};
