// 信息模型
export interface Location {
  longitude: number;
  latitude: number;
}

export interface Attraction {
  name: string;
  address: string;
  location: Location;
  visit_time: number;
  description: string;
  category?: string;
  ratting?: number;
  image_url?: string;
  ticket_price: number;
}

export interface Meal {
  type: string;
  name: string;
  address?: string;
  location?: Location;
  description?: string;
  estimated_cost: number;
}

export interface Hotel {
  name: string;
  address: string;
  location?: Location;
  price_range: string;
  ratting: string;
  distance: string;
  type: string;
  estimated_cost: number;
}

export interface Budget {
  total_attractions: number;
  total_meals: number;
  total_hotels: number;
  total_transports: number;
  total_all: number;
}

export interface DayPlan {
  date: string;
  description: string;
  today_index: number;
  transportation: string;
  accommodation: string;
  hotel?: Hotel;
  Attractions: Attraction[];
  Meals: Meal[];
}

export interface Weather {
  date: string;
  day_weather: string;
  night_weather: string;
  day_temp: number;
  night_temp: number;
  wind_direction: string;
  wind_power: string;
}

export interface TripPlan {
  city: string;
  start_date: string;
  end_date: string;
  day_plan: DayPlan[];
  weather: Weather[];
  overall_suggestions: string;
  budget?: Budget;
}

// 请求模型
export interface TripPlanRequest {
  city: string;
  start_date: string;
  end_date: string;
  trip_days: number;
  transportation: string;
  accommodation: string;
  preferences: string[];
  free_text_input?: string;
}

// 响应模型
export interface TripPlanResponse {
  success_status: boolean;
  message: string;
  data?: TripPlan;
}
