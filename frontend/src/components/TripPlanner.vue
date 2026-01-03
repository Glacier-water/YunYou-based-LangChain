<template>
  <div class="trip-planner">
    <h1>智能旅行规划助手</h1>
    
    <!-- 表单区域 -->
    <div class="plan-form">
      <h2>生成旅行计划</h2>
      <form @submit.prevent="generatePlan">
        <div class="form-row">
          <div class="form-group">
            <label for="city">目的地城市</label>
            <input 
              type="text" 
              id="city" 
              v-model="form.city" 
              required 
              placeholder="例如：西安"
            >
          </div>
          <div class="form-group">
            <label for="trip_days">旅行天数</label>
            <input 
              type="number" 
              id="trip_days" 
              v-model.number="form.trip_days" 
              required 
              min="1" 
              max="30"
            >
          </div>
        </div>
        
        <div class="form-row">
          <div class="form-group">
            <label for="start_date">开始日期</label>
            <input 
              type="date" 
              id="start_date" 
              v-model="form.start_date" 
              required
            >
          </div>
          <div class="form-group">
            <label for="end_date">结束日期</label>
            <input 
              type="date" 
              id="end_date" 
              v-model="form.end_date" 
              required
            >
          </div>
        </div>
        
        <div class="form-row">
          <div class="form-group">
            <label for="transportation">交通方式</label>
            <select id="transportation" v-model="form.transportation" required>
              <option value="公共交通">公共交通</option>
              <option value="自驾">自驾</option>
              <option value="打车">打车</option>
              <option value="步行">步行</option>
            </select>
          </div>
          <div class="form-group">
            <label for="accommodation">住宿偏好</label>
            <select id="accommodation" v-model="form.accommodation" required>
              <option value="经济型酒店">经济型酒店</option>
              <option value="豪华酒店">豪华酒店</option>
              <option value="民宿">民宿</option>
              <option value="青年旅舍">青年旅舍</option>
            </select>
          </div>
        </div>
        
        <div class="form-group">
          <label>旅行偏好</label>
          <div class="preferences">
            <label v-for="pref in availablePreferences" :key="pref" class="preference-item">
              <input 
                type="checkbox" 
                :value="pref" 
                v-model="form.preferences"
              >
              <span>{{ pref }}</span>
            </label>
          </div>
        </div>
        
        <div class="form-group">
          <label for="free_text_input">其他要求</label>
          <textarea 
            id="free_text_input" 
            v-model="form.free_text_input" 
            rows="3" 
            placeholder="例如：希望多安排一些博物馆"
          ></textarea>
        </div>
        
        <button type="submit" :disabled="loading">
          {{ loading ? '生成中...' : '生成旅行计划' }}
        </button>
      </form>
    </div>
    
    <!-- 结果展示区域 -->
    <div v-if="tripPlan" class="plan-result">
      <h2>{{ tripPlan.city }}旅行计划 ({{ tripPlan.start_date }} 至 {{ tripPlan.end_date }})</h2>
      
      <!-- 总体建议 -->
      <div class="overall-suggestions">
        <h3>总体建议</h3>
        <p>{{ tripPlan.overall_suggestions }}</p>
      </div>
      
      <!-- 预算信息 -->
      <div v-if="tripPlan.budget" class="budget-info">
        <h3>预算信息</h3>
        <div class="budget-grid">
          <div class="budget-item">
            <span>景点门票:</span>
            <span>¥{{ tripPlan.budget.total_attractions.toFixed(2) }}</span>
          </div>
          <div class="budget-item">
            <span>餐饮费用:</span>
            <span>¥{{ tripPlan.budget.total_meals.toFixed(2) }}</span>
          </div>
          <div class="budget-item">
            <span>酒店费用:</span>
            <span>¥{{ tripPlan.budget.total_hotels.toFixed(2) }}</span>
          </div>
          <div class="budget-item">
            <span>交通费用:</span>
            <span>¥{{ tripPlan.budget.total_transports.toFixed(2) }}</span>
          </div>
          <div class="budget-item total">
            <span>总费用:</span>
            <span>¥{{ tripPlan.budget.total_all.toFixed(2) }}</span>
          </div>
        </div>
      </div>
      
      <!-- 每日行程 -->
      <div class="daily-plans">
        <h3>每日行程</h3>
        <div v-for="day in tripPlan.day_plan" :key="day.today_index" class="day-plan">
          <h4>第{{ day.today_index + 1 }}天 ({{ day.date }})</h4>
          <div class="day-content">
            <p class="day-description">{{ day.description }}</p>
            <p class="day-transport"><strong>交通:</strong> {{ day.transportation }}</p>
            <p class="day-accommodation"><strong>住宿:</strong> {{ day.accommodation }}</p>
            
            <!-- 酒店信息 -->
            <div v-if="day.hotel" class="hotel-info">
              <h5>🏨 酒店</h5>
              <p><strong>{{ day.hotel.name }}</strong></p>
              <p>{{ day.hotel.address }}</p>
              <p>价格: {{ day.hotel.price_range }} | 评分: {{ day.hotel.ratting }} | 类型: {{ day.hotel.type }}</p>
              <p>预估费用: ¥{{ day.hotel.estimated_cost.toFixed(2) }}/晚</p>
            </div>
            
            <!-- 景点信息 -->
            <div v-if="day.Attractions.length > 0" class="attractions">
              <h5>📍 景点</h5>
              <div v-for="(attraction, index) in day.Attractions" :key="index" class="attraction-item">
                <h6>{{ index + 1 }}. {{ attraction.name }}</h6>
                <p>{{ attraction.description }}</p>
                <p><strong>地址:</strong> {{ attraction.address }}</p>
                <p><strong>建议游玩时间:</strong> {{ attraction.visit_time }}分钟</p>
                <p><strong>门票价格:</strong> ¥{{ attraction.ticket_price.toFixed(2) }}</p>
                <p v-if="attraction.ratting"><strong>评分:</strong> {{ attraction.ratting }}/5</p>
              </div>
            </div>
            
            <!-- 餐饮信息 -->
            <div v-if="day.Meals.length > 0" class="meals">
              <h5>🍽️ 餐饮</h5>
              <div v-for="(meal, index) in day.Meals" :key="index" class="meal-item">
                <h6>{{ getMealTypeText(meal.type) }}: {{ meal.name }}</h6>
                <p v-if="meal.address"><strong>地址:</strong> {{ meal.address }}</p>
                <p v-if="meal.description">{{ meal.description }}</p>
                <p><strong>预估费用:</strong> ¥{{ meal.estimated_cost.toFixed(2) }}</p>
              </div>
            </div>
          </div>
        </div>
      </div>
      
      <!-- 天气信息 -->
      <div v-if="tripPlan.weather.length > 0" class="weather-info">
        <h3>天气信息</h3>
        <div class="weather-grid">
          <div v-for="weather in tripPlan.weather" :key="weather.date" class="weather-item">
            <div class="weather-date">{{ weather.date }}</div>
            <div class="weather-details">
              <div>{{ weather.day_weather }} / {{ weather.night_weather }}</div>
              <div>{{ weather.day_temp }}°C / {{ weather.night_temp }}°C</div>
              <div>{{ weather.wind_direction }} {{ weather.wind_power }}</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { tripApi } from '../services/api';
import type { TripPlanRequest, TripPlan } from '../types';

// 表单数据
const form = ref<TripPlanRequest>({
  city: '',
  start_date: '',
  end_date: '',
  trip_days: 3,
  transportation: '公共交通',
  accommodation: '经济型酒店',
  preferences: [],
  free_text_input: ''
});

// 状态管理
const loading = ref(false);
const tripPlan = ref<TripPlan | null>(null);

// 可用的偏好选项
const availablePreferences = [
  '历史文化', '美食', '自然风光', '购物', '娱乐',
  '亲子', '摄影', '徒步', '博物馆', '当地体验'
];

// 生成旅行计划
const generatePlan = async () => {
  loading.value = true;
  try {
    const response = await tripApi.generatePlan(form.value);
    if (response.success_status && response.data) {
      tripPlan.value = response.data;
    }
  } catch (error) {
    console.error('生成旅行计划失败:', error);
    alert('生成旅行计划失败，请稍后重试');
  } finally {
    loading.value = false;
  }
};

// 获取餐饮类型中文
const getMealTypeText = (type: string): string => {
  const typeMap: Record<string, string> = {
    'breakfast': '早餐',
    'lunch': '午餐',
    'dinner': '晚餐',
    'snack': '小吃'
  };
  return typeMap[type] || type;
};
</script>

<style scoped>
/* 全局样式变量 */
:root {
  --primary-color: #6366f1;
  --primary-dark: #4f46e5;
  --secondary-color: #ec4899;
  --success-color: #10b981;
  --warning-color: #f59e0b;
  --info-color: #3b82f6;
  --light-bg: #f8fafc;
  --card-bg: #ffffff;
  --text-primary: #1e293b;
  --text-secondary: #64748b;
  --border-color: #e2e8f0;
  --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
  --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
  --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
  --shadow-xl: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
  --border-radius: 12px;
  --border-radius-sm: 8px;
  --transition: all 0.3s ease;
}

.trip-planner {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  min-height: 100vh;
  padding: 40px 20px;
}

/* 标题样式 */
h1 {
  text-align: center;
  color: white;
  margin-bottom: 40px;
  font-size: 2.5rem;
  font-weight: 700;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

/* 表单区域 */
.plan-form {
  background-color: var(--card-bg);
  padding: 30px;
  border-radius: var(--border-radius);
  margin-bottom: 30px;
  box-shadow: var(--shadow-xl);
  transition: var(--transition);
  animation: fadeInUp 0.6s ease-out;
}

.plan-form:hover {
  box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
}

.plan-form h2 {
  margin-top: 0;
  color: var(--text-primary);
  font-size: 1.75rem;
  font-weight: 600;
  margin-bottom: 25px;
  display: flex;
  align-items: center;
  gap: 10px;
}

/* 表单行 */
.form-row {
  display: flex;
  gap: 25px;
  margin-bottom: 20px;
  flex-wrap: wrap;
}

/* 表单组 */
.form-group {
  flex: 1;
  min-width: 250px;
}

.form-group label {
  display: block;
  margin-bottom: 8px;
  font-weight: 600;
  color: var(--text-primary);
  font-size: 0.875rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

/* 输入框样式 */
.form-group input,
.form-group select,
.form-group textarea {
  width: 100%;
  padding: 12px 16px;
  border: 2px solid var(--border-color);
  border-radius: var(--border-radius-sm);
  font-size: 1rem;
  transition: var(--transition);
  background-color: white;
  color: var(--text-primary);
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  outline: none;
  border-color: var(--primary-color);
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1);
}

.form-group textarea {
  resize: vertical;
  min-height: 100px;
}

/* 日期选择器特殊样式 */
.form-group input[type="date"] {
  cursor: pointer;
}

/* 多选框样式 */
.preferences {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  margin-top: 12px;
}

.preference-item {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
}

.preference-item input[type="checkbox"] {
  width: 20px;
  height: 20px;
  accent-color: var(--primary-color);
  cursor: pointer;
}

.preference-item span {
  font-size: 0.95rem;
  color: var(--text-secondary);
  transition: var(--transition);
}

.preference-item:hover span {
  color: var(--primary-color);
}

/* 按钮样式 */
button {
  background: linear-gradient(135deg, var(--primary-color), var(--primary-dark));
  color: white;
  border: none;
  padding: 14px 32px;
  font-size: 1rem;
  font-weight: 600;
  border-radius: var(--border-radius-sm);
  cursor: pointer;
  margin-top: 20px;
  transition: var(--transition);
  box-shadow: var(--shadow-md);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  position: relative;
  overflow: hidden;
}

button::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
  transition: left 0.5s;
}

button:hover::before {
  left: 100%;
}

button:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-lg);
}

button:active {
  transform: translateY(0);
}

button:disabled {
  background: var(--border-color);
  cursor: not-allowed;
  transform: none;
  box-shadow: var(--shadow-sm);
}

/* 结果展示区域 */
.plan-result {
  background-color: var(--light-bg);
  padding: 0;
  border-radius: var(--border-radius);
  box-shadow: var(--shadow-xl);
  overflow: hidden;
  animation: fadeInUp 0.6s ease-out 0.2s both;
}

/* 结果标题 */
.plan-result h2 {
  margin: 0;
  padding: 25px 30px;
  background: linear-gradient(135deg, var(--primary-color), var(--primary-dark));
  color: white;
  font-size: 1.75rem;
  font-weight: 600;
}

/* 卡片样式 */
.overall-suggestions,
.budget-info,
.weather-info {
  margin: 20px 30px;
  padding: 25px;
  background-color: var(--card-bg);
  border-radius: var(--border-radius);
  box-shadow: var(--shadow-md);
  transition: var(--transition);
}

.overall-suggestions:hover,
.budget-info:hover,
.weather-info:hover {
  box-shadow: var(--shadow-lg);
}

/* 标题样式 */
h3 {
  color: var(--text-primary);
  font-size: 1.375rem;
  font-weight: 600;
  margin-bottom: 20px;
  display: flex;
  align-items: center;
  gap: 10px;
}

/* 预算网格 */
.budget-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 15px;
  margin-top: 20px;
}

.budget-item {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  padding: 20px;
  background-color: var(--light-bg);
  border-radius: var(--border-radius-sm);
  transition: var(--transition);
  text-align: center;
}

.budget-item:hover {
  background-color: #f1f5f9;
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
}

.budget-item span:first-child {
  font-size: 0.875rem;
  color: var(--text-secondary);
  margin-bottom: 8px;
  font-weight: 500;
}

.budget-item span:last-child {
  font-size: 1.5rem;
  font-weight: 700;
  color: var(--primary-color);
}

.budget-item.total {
  grid-column: 1 / -1;
  background: linear-gradient(135deg, var(--primary-color), var(--primary-dark));
  color: white;
}

.budget-item.total:hover {
  background: linear-gradient(135deg, var(--primary-dark), #4338ca);
}

.budget-item.total span {
  color: white;
}

/* 每日行程 */
.daily-plans {
  margin: 20px 30px 30px;
}

.day-plan {
  margin-bottom: 30px;
  padding: 0;
  background-color: var(--card-bg);
  border-radius: var(--border-radius);
  box-shadow: var(--shadow-md);
  overflow: hidden;
  transition: var(--transition);
  animation: fadeInUp 0.6s ease-out;
}

.day-plan:hover {
  box-shadow: var(--shadow-lg);
  transform: translateY(-4px);
}

.day-plan h4 {
  margin: 0;
  padding: 20px 30px;
  background: linear-gradient(135deg, var(--success-color), #059669);
  color: white;
  font-size: 1.25rem;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 10px;
}

.day-content {
  padding: 25px 30px;
}

.day-description,
.day-transport,
.day-accommodation {
  margin: 12px 0;
  font-size: 1rem;
  color: var(--text-secondary);
  line-height: 1.6;
}

.day-description {
  font-size: 1.05rem;
  color: var(--text-primary);
  font-weight: 500;
}

/* 子卡片样式 */
.hotel-info,
.attractions,
.meals {
  margin-top: 25px;
  padding: 20px;
  background-color: var(--light-bg);
  border-radius: var(--border-radius-sm);
  box-shadow: var(--shadow-sm);
  transition: var(--transition);
}

.hotel-info:hover,
.attractions:hover,
.meals:hover {
  box-shadow: var(--shadow-md);
}

.hotel-info h5,
.attractions h5,
.meals h5 {
  margin-top: 0;
  margin-bottom: 15px;
  color: var(--text-primary);
  font-size: 1.125rem;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 8px;
}

/* 景点和餐饮项 */
.attraction-item,
.meal-item {
  margin-bottom: 20px;
  padding: 20px;
  background-color: var(--card-bg);
  border-radius: var(--border-radius-sm);
  box-shadow: var(--shadow-sm);
  transition: var(--transition);
  border-left: 4px solid var(--info-color);
}

.attraction-item:hover,
.meal-item:hover {
  transform: translateX(5px);
  box-shadow: var(--shadow-md);
}

.attraction-item h6,
.meal-item h6 {
  margin-top: 0;
  margin-bottom: 12px;
  color: var(--text-primary);
  font-size: 1.125rem;
  font-weight: 600;
}

.attraction-item p,
.meal-item p {
  margin: 8px 0;
  color: var(--text-secondary);
  font-size: 0.95rem;
  line-height: 1.6;
}

.attraction-item p strong,
.meal-item p strong {
  color: var(--text-primary);
}

/* 天气网格 */
.weather-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
  gap: 15px;
  margin-top: 20px;
}

.weather-item {
  padding: 20px;
  background-color: var(--card-bg);
  border-radius: var(--border-radius-sm);
  text-align: center;
  box-shadow: var(--shadow-sm);
  transition: var(--transition);
  border: 1px solid var(--border-color);
}

.weather-item:hover {
  transform: translateY(-3px);
  box-shadow: var(--shadow-md);
  border-color: var(--primary-color);
}

.weather-date {
  font-weight: 700;
  margin-bottom: 15px;
  color: var(--primary-color);
  font-size: 0.95rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.weather-details div {
  margin: 8px 0;
  color: var(--text-secondary);
  font-size: 0.9rem;
  line-height: 1.5;
}

.weather-details div:first-child {
  font-weight: 600;
  color: var(--text-primary);
  font-size: 1rem;
}

/* 动画效果 */
@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* 响应式设计 */
@media (max-width: 768px) {
  .trip-planner {
    padding: 20px 15px;
  }
  
  h1 {
    font-size: 2rem;
    margin-bottom: 30px;
  }
  
  .plan-form,
  .plan-result {
    padding: 20px;
  }
  
  .form-row {
    flex-direction: column;
    gap: 15px;
  }
  
  .form-group {
    min-width: 100%;
  }
  
  .preferences {
    gap: 10px;
  }
  
  .budget-grid {
    grid-template-columns: 1fr;
  }
  
  .weather-grid {
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  }
  
  .day-plan h4 {
    font-size: 1.125rem;
  }
  
  .day-content {
    padding: 20px;
  }
}

/* 加载状态动画 */
.loading {
  display: inline-block;
  width: 20px;
  height: 20px;
  border: 3px solid rgba(255, 255, 255, 0.3);
  border-radius: 50%;
  border-top-color: white;
  animation: spin 1s ease-in-out infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}
</style>
