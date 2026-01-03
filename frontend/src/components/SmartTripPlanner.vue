<template>
  <div class="trip-assistant">
    <header class="header">
      <h1>🌍 云游——基于Langchain的智能旅行规划助手</h1>
    </header>
    
    <main class="main-content">
      <div class="content-container">
        <div class="trip-card">
          <!-- 目的地与日期模块 -->
          <section class="module">
            <h2 class="module-title">📍 目的地与日期</h2>
            <div class="form-grid">
              <div class="form-item">
                <label class="form-label">
                  <span class="required">*</span> 目的地城市
                </label>
                <div class="input-with-icon">
                  <span class="input-icon">🏙️</span>
                  <input 
                    type="text" 
                    class="form-input" 
                    placeholder="例如:北京"
                    v-model="form.city"
                    required
                  >
                </div>
              </div>
              
              <div class="form-row">
                <div class="form-item">
                  <label class="form-label">
                    <span class="required">*</span> 开始日期
                  </label>
                  <div class="input-with-icon">
                    <span class="input-icon">📅</span>
                    <input 
                      type="date" 
                      class="form-input" 
                      v-model="form.startDate"
                      @change="calculateTripDays"
                      required
                    >
                  </div>
                </div>
                
                <div class="form-item">
                  <label class="form-label">
                    <span class="required">*</span> 结束日期
                  </label>
                  <div class="input-with-icon">
                    <span class="input-icon">📅</span>
                    <input 
                      type="date" 
                      class="form-input" 
                      v-model="form.endDate"
                      @change="calculateTripDays"
                      required
                    >
                  </div>
                </div>
                
                <div class="form-item">
                  <label class="form-label">
                    <span class="required">*</span> 旅行天数
                  </label>
                  <div class="trip-days-btn">
                    <span class="btn-icon-small">📆</span>
                    {{ form.tripDays }}天
                  </div>
                </div>
              </div>
            </div>
          </section>
          
          <!-- 偏好设置模块 -->
          <section class="module">
            <h2 class="module-title">🎯 偏好设置</h2>
            <div class="form-grid">
              <div class="form-row">
                <div class="form-item">
                  <label class="form-label">
                    <span class="required">*</span> 交通方式
                  </label>
                  <div class="input-with-icon">
                    <span class="input-icon">🚗</span>
                    <select class="form-input" v-model="form.transportation" required>
                      <option value="公共交通">🚌 公共交通</option>
                      <option value="自驾">🚗 自驾</option>
                      <option value="打车">🚕 打车</option>
                    </select>
                  </div>
                </div>
                
                <div class="form-item">
                  <label class="form-label">
                    <span class="required">*</span> 住宿偏好
                  </label>
                  <div class="input-with-icon">
                    <span class="input-icon">🏨</span>
                    <select class="form-input" v-model="form.accommodation" required>
                      <option value="经济型酒店">💰 经济型酒店</option>
                      <option value="舒适型酒店">🛏️ 舒适型酒店</option>
                      <option value="高档酒店">⭐ 高档酒店</option>
                    </select>
                  </div>
                </div>
              </div>
              
              <div class="form-item">
                <label class="form-label">
                  <span class="required">*</span> 旅行偏好
                </label>
                <div class="preferences-grid">
                  <label class="preference-item" v-for="pref in preferences" :key="pref.value">
                    <input 
                      type="checkbox" 
                      :value="pref.value" 
                      v-model="form.selectedPreferences"
                    >
                    <span>{{ pref.icon }} {{ pref.label }}</span>
                  </label>
                </div>
              </div>
            </div>
          </section>
          
          <!-- 额外要求模块 -->
          <section class="module">
            <h2 class="module-title">📝 额外要求</h2>
            <div class="form-grid">
              <div class="form-item">
                <div class="input-with-icon textarea-wrapper">
                  <span class="input-icon">💬</span>
                  <textarea 
                    class="form-textarea" 
                    placeholder="请输入您的额外要求例如想去看升旗、需要无障碍设施、对海鲜过敏等。"
                    rows="4"
                    v-model="form.additionalRequirements"
                  ></textarea>
                </div>
              </div>
            </div>
          </section>
          
          <!-- 错误信息 -->
          <div v-if="error" class="error-message">
            {{ error }}
          </div>

          <!-- 底部按钮 -->
          <div class="submit-section">
            <button class="submit-btn" type="button" @click="startPlanning" :disabled="loading">
              <span class="btn-icon">✈️</span>
              <span>{{ loading ? '生成中...' : '开始规划我的旅行' }}</span>
            </button>
          </div>

          <!-- 旅行规划结果 -->
          <section v-if="showResults && tripPlan" class="result-section">
            <h2 class="result-title">📋 旅行规划结果</h2>
            
            <!-- 整体建议 -->
            <div class="result-card">
              <h3 class="result-subtitle">💡 整体建议</h3>
              <div class="suggestions-content">
                {{ tripPlan.overall_suggestions }}
              </div>
            </div>
            
            <!-- 行程概览 -->
            <div class="result-card">
              <h3 class="result-subtitle">📅 行程概览</h3>
              <div class="overview-grid">
                <div class="overview-item">
                  <span class="overview-label">目的地：</span>
                  <span class="overview-value">{{ tripPlan.city }}</span>
                </div>
                <div class="overview-item">
                  <span class="overview-label">日期：</span>
                  <span class="overview-value">{{ tripPlan.start_date }} 至 {{ tripPlan.end_date }}</span>
                </div>
                <div class="overview-item">
                  <span class="overview-label">天数：</span>
                  <span class="overview-value">{{ tripPlan.day_plan.length }} 天</span>
                </div>
              </div>
            </div>
            
            <!-- 天气信息 -->
            <div v-if="tripPlan.weather && tripPlan.weather.length > 0" class="result-card">
              <h3 class="result-subtitle">🌤️ 天气信息</h3>
              <div class="weather-grid">
                <div v-for="(weather, index) in tripPlan.weather" :key="index" class="weather-item">
                  <div class="weather-date">{{ weather.date }}</div>
                  <div class="weather-info">
                    <span class="weather-condition">{{ weather.day_weather }} / {{ weather.night_weather }}</span>
                    <span class="weather-temp">{{ weather.day_temp }}°C / {{ weather.night_temp }}°C</span>
                    <span class="weather-wind">{{ weather.wind_direction }} {{ weather.wind_power }}</span>
                  </div>
                </div>
              </div>
            </div>
            
            <!-- 每日行程 -->
            <div v-for="(day, index) in tripPlan.day_plan" :key="index" class="day-plan-card">
              <h3 class="day-title">
                <span class="day-icon">🌞</span>
                第 {{ day.today_index }} 天：{{ day.date }}
              </h3>
              
              <div class="day-info">
                <div class="day-info-item">
                  <span class="info-label">📝 描述：</span>
                  <span class="info-value">{{ day.description }}</span>
                </div>
                <div class="day-info-item">
                  <span class="info-label">🚗 交通：</span>
                  <span class="info-value">{{ day.transportation }}</span>
                </div>
                <div class="day-info-item">
                  <span class="info-label">🏨 住宿：</span>
                  <span class="info-value">{{ day.accommodation }}</span>
                </div>
              </div>
              
              <!-- 酒店信息 -->
              <div v-if="day.hotel" class="hotel-section">
                <h4 class="section-subtitle">🏨 酒店</h4>
                <div class="hotel-info">
                  <div class="hotel-name">{{ day.hotel.name }}</div>
                  <div class="hotel-details">{{ day.hotel.address }} | {{ day.hotel.type }} | 评分：{{ day.hotel.ratting }}</div>
                </div>
              </div>
              
              <!-- 景点信息 -->
              <div class="attractions-section">
                <h4 class="section-subtitle">🏛️ 景点</h4>
                <div class="attractions-list">
                  <div v-for="(attraction, attrIndex) in day.Attractions" :key="attrIndex" class="attraction-item">
                    <div class="attraction-header">
                      <span class="attraction-name">{{ attrIndex + 1 }}. {{ attraction.name }}</span>
                      <span class="attraction-price">🎫 ¥{{ attraction.ticket_price }}</span>
                    </div>
                    <div class="attraction-details">
                      <div class="detail-item">
                        <span class="detail-label">📍 地址：</span>
                        <span class="detail-value">{{ attraction.address }}</span>
                      </div>
                      <div class="detail-item">
                      <span class="detail-label">⏱️ 游玩时间：</span>
                      <span class="detail-value">{{ (attraction.visit_time / 60).toFixed(1) }} 小时</span>
                    </div>
                      <div v-if="attraction.description" class="detail-item">
                        <span class="detail-label">📝 描述：</span>
                        <span class="detail-value">{{ attraction.description }}</span>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
              
              <!-- 餐饮信息 -->
              <div class="meals-section">
                <h4 class="section-subtitle">🍜 餐饮</h4>
                <div class="meals-list">
                  <div v-for="(meal, mealIndex) in day.Meals" :key="mealIndex" class="meal-item">
                    <div class="meal-header">
                      <span class="meal-type">{{ meal.type }}：</span>
                      <span class="meal-name">{{ meal.name }}</span>
                      <span class="meal-price">💰 ¥{{ meal.estimated_cost }}</span>
                    </div>
                    <div v-if="meal.address" class="meal-details">
                      <span class="detail-label">📍 地址：</span>
                      <span class="detail-value">{{ meal.address }}</span>
                    </div>
                    <div v-if="meal.description" class="meal-details">
                      <span class="detail-label">📝 描述：</span>
                      <span class="detail-value">{{ meal.description }}</span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
            
            <!-- 预算信息 -->
            <div v-if="tripPlan.budget" class="budget-card">
              <h3 class="result-subtitle">💰 预算详情</h3>
              <div class="budget-grid">
                <div class="budget-item">
                  <span class="budget-label">景点门票：</span>
                  <span class="budget-value">¥{{ tripPlan.budget.total_attractions }}</span>
                </div>
                <div class="budget-item">
                  <span class="budget-label">餐饮费用：</span>
                  <span class="budget-value">¥{{ tripPlan.budget.total_meals }}</span>
                </div>
                <div class="budget-item">
                  <span class="budget-label">住宿费用：</span>
                  <span class="budget-value">¥{{ tripPlan.budget.total_hotels }}</span>
                </div>
                <div class="budget-item">
                  <span class="budget-label">交通费用：</span>
                  <span class="budget-value">¥{{ tripPlan.budget.total_transports }}</span>
                </div>
                <div class="budget-item total">
                  <span class="budget-label">总费用：</span>
                  <span class="budget-value total"><strong>¥{{ tripPlan.budget.total_all }}</strong></span>
                </div>
              </div>
            </div>
          </section>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';
import { tripApi } from '../services/api';
import type { TripPlanRequest, TripPlanResponse, TripPlan } from '../types';

// 表单数据
const form = ref({
  city: '',
  startDate: '',
  endDate: '',
  tripDays: 0,
  transportation: '公共交通',
  accommodation: '经济型酒店',
  selectedPreferences: ['历史文化', '自然风光', '美食', '购物'],
  additionalRequirements: ''
});

// 响应状态管理
const loading = ref(false);
const error = ref('');
const tripPlan = ref<TripPlan | null>(null);
const showResults = ref(false);

// 旅行偏好选项
const preferences = [
  { label: '历史文化', value: '历史文化', icon: '🏛️' },
  { label: '自然风光', value: '自然风光', icon: '🏞️' },
  { label: '美食', value: '美食', icon: '🍜' },
  { label: '购物', value: '购物', icon: '🛍️' },
  { label: '艺术', value: '艺术', icon: '🎨' },
  { label: '休闲', value: '休闲', icon: '🏖️' }
];

// 计算旅行天数
const calculateTripDays = () => {
  if (form.value.startDate && form.value.endDate) {
    const start = new Date(form.value.startDate);
    const end = new Date(form.value.endDate);
    const diffTime = Math.abs(end.getTime() - start.getTime());
    const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24)) + 1;
    form.value.tripDays = diffDays;
  }
};

// 开始规划旅行
const startPlanning = async () => {
  // 表单验证
  if (!form.value.city || !form.value.startDate || !form.value.endDate || form.value.tripDays <= 0) {
    error.value = '请填写完整的目的地、日期信息';
    return;
  }

  // 重置状态
  loading.value = true;
  error.value = '';
  
  try {
    // 构建请求数据
    const requestData: TripPlanRequest = {
      city: form.value.city,
      start_date: form.value.startDate,
      end_date: form.value.endDate,
      trip_days: form.value.tripDays,
      transportation: form.value.transportation,
      accommodation: form.value.accommodation,
      preferences: form.value.selectedPreferences,
      free_text_input: form.value.additionalRequirements
    };

    // 调用API
    const response: TripPlanResponse = await tripApi.generatePlan(requestData);
    
    if (response.success_status && response.data) {
      // 保存旅行规划结果
      tripPlan.value = response.data;
      showResults.value = true;
      // 滚动到结果区域
      setTimeout(() => {
        document.querySelector('.result-section')?.scrollIntoView({ behavior: 'smooth' });
      }, 100);
    } else {
      error.value = response.message || '生成旅行规划失败';
    }
  } catch (err) {
    console.error('API调用失败:', err);
    error.value = '网络错误，请稍后重试';
  } finally {
    loading.value = false;
  }
};

// 初始化当前日期
onMounted(() => {
  const today = new Date().toISOString().split('T')[0] as string;
  form.value.startDate = today;
  // 默认结束日期为3天后
  const endDate = new Date();
  endDate.setDate(endDate.getDate() + 3);
  form.value.endDate = endDate.toISOString().split('T')[0] as string;
  calculateTripDays();
});
</script>

<style scoped>
/* 全局样式 */
* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
  font-size: 16px;
  line-height: 1.5;
  color: #333;
  overflow-x: hidden;
  margin: 0;
  padding: 0;
}

/* 主容器 */
.trip-assistant {
  min-height: 100vh;
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  display: flex;
  flex-direction: column;
  width: 100vw;
  margin: 0;
  padding: 0;
}

/* 头部 */
.header {
  text-align: center;
  padding: 2rem 0;
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  width: 100vw;
  margin: 0;
}

.header h1 {
  color: white;
  font-size: 2.25rem;
  font-weight: 700;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
  margin: 0 auto;
  max-width: 1920px;
}

/* 主内容区 */
.main-content {
  flex: 1;
  display: flex;
  justify-content: flex-start;
  align-items: flex-start;
  padding: 0;
  overflow-y: auto;
  width: 100vw;
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  margin: 0;
}

/* 内容容器 */
.content-container {
  width: 100%;
  max-width: 1400px;
  margin: 0 auto;
  padding: 2rem;
}

/* 卡片样式 */
.trip-card {
  background: white;
  border-radius: 24px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.2);
  width: 100%;
  max-width: 100%;
  padding: 2.5rem;
  min-height: calc(100vh - 280px);
  overflow-y: auto;
  margin: 0;
  box-sizing: border-box;
}

/* 模块样式 */
.module {
  margin-bottom: 2.5rem;
  padding-bottom: 2rem;
  border-bottom: 2px solid #e5e7eb;
}

.module:last-of-type {
  border-bottom: none;
  margin-bottom: 0;
  padding-bottom: 0;
}

.module-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 2rem;
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

/* 表单网格 */
.form-grid {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.form-row {
  display: flex;
  gap: 2rem;
  align-items: end;
  flex-wrap: nowrap;
  width: 100%;
}

/* 确保目的地与日期模块的所有项在同一行 */
.module:nth-child(1) .form-row {
  flex-wrap: nowrap;
}

/* 表单项 */
.form-item {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  flex: 1;
  min-width: 180px;
}

/* 目的地城市项特殊处理 */
.form-row .form-item:first-child {
  flex: 2;
  min-width: 250px;
}

/* 日期选择器项 */
.form-row .form-item:nth-child(2),
.form-row .form-item:nth-child(3) {
  flex: 1;
  min-width: 180px;
}

/* 旅行天数项 */
.form-row .form-item:nth-child(4) {
  flex: 0 0 auto;
  min-width: 120px;
}

/* 交通方式和住宿偏好项 */
.module:nth-child(2) .form-row .form-item {
  flex: 1;
  min-width: 300px;
}

/* 旅行偏好项 */
.module:nth-child(2) .form-item:last-child {
  flex: 1 1 100%;
  min-width: auto;
}

/* 额外要求项 */
.module:nth-child(3) .form-item {
  flex: 1 1 100%;
  min-width: auto;
}

/* 表单标签 */
.form-label {
  font-size: 0.9rem;
  font-weight: 600;
  color: #4b5563;
  display: flex;
  align-items: center;
}

.required {
  color: #ef4444;
  margin-right: 0.25rem;
}

/* 带图标的输入框容器 */
.input-with-icon {
  position: relative;
  display: flex;
  align-items: center;
}

/* 输入框图标 */
.input-icon {
  position: absolute;
  left: 1rem;
  font-size: 1.125rem;
  color: #6b7280;
  z-index: 10;
}

/* 多行文本框图标容器 */
.textarea-wrapper {
  align-items: flex-start;
}

.textarea-wrapper .input-icon {
  top: 1rem;
}

/* 表单输入框 */
.form-input {
  padding: 0.875rem 1rem 0.875rem 3rem;
  border: 2px solid #e5e7eb;
  border-radius: 16px;
  font-size: 0.95rem;
  transition: all 0.2s ease;
  width: 100%;
  background: white;
}

.form-input:focus {
  outline: none;
  border-color: #10b981;
  box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.15);
}

/* 多行文本框 */
.form-textarea {
  padding: 0.875rem 1rem 0.875rem 3rem;
  border: 2px solid #e5e7eb;
  border-radius: 16px;
  font-size: 0.95rem;
  resize: vertical;
  min-height: 120px;
  font-family: inherit;
  transition: all 0.2s ease;
  width: 100%;
  background: white;
}

.form-textarea:focus {
  outline: none;
  border-color: #10b981;
  box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.15);
}

/* 旅行天数按钮 */
.trip-days-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  padding: 0.875rem 1rem;
  background-color: #f0fdf4;
  border: 2px solid #d1fae5;
  border-radius: 16px;
  font-size: 0.95rem;
  font-weight: 600;
  color: #065f46;
  text-align: center;
  cursor: not-allowed;
}

.btn-icon-small {
  font-size: 1rem;
}

/* 偏好设置网格 */
.preferences-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
  gap: 1.5rem;
}

.preference-item {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  font-size: 0.95rem;
  color: #4b5563;
  cursor: pointer;
  padding: 0.875rem;
  border-radius: 12px;
  transition: all 0.2s ease;
  border: 2px solid transparent;
}

.preference-item:hover {
  background-color: #f0fdf4;
  border-color: #d1fae5;
}

.preference-item input[type="checkbox"] {
  width: 20px;
  height: 20px;
  accent-color: #10b981;
  cursor: pointer;
  border-radius: 6px;
}

/* 提交区域 */
.submit-section {
  margin-top: 2.5rem;
  text-align: center;
  display: flex;
  justify-content: center;
  align-items: center;
}

/* 提交按钮 */
.submit-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.75rem;
  padding: 1.125rem 2.5rem;
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  color: white;
  border: none;
  border-radius: 16px;
  font-size: 1.125rem;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.2s ease;
  box-shadow: 0 6px 16px rgba(16, 185, 129, 0.4);
  width: auto;
  max-width: 500px;
}

.submit-btn:hover:not(:disabled) {
  transform: translateY(-3px);
  box-shadow: 0 8px 24px rgba(16, 185, 129, 0.5);
}

.submit-btn:active:not(:disabled) {
  transform: translateY(-1px);
}

.submit-btn:disabled {
  opacity: 0.7;
  cursor: not-allowed;
  transform: none;
  box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3);
}

.btn-icon {
  font-size: 1.5rem;
}

/* 结果展示样式 */
.result-section {
  margin-top: 3rem;
  padding-top: 2rem;
  border-top: 3px solid #d1fae5;
}

.result-title {
  font-size: 1.8rem;
  font-weight: 700;
  color: #065f46;
  margin-bottom: 2rem;
  text-align: center;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.75rem;
}

.result-subtitle {
  font-size: 1.3rem;
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 1.5rem;
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.result-card {
  background-color: #f0fdf4;
  border: 2px solid #d1fae5;
  border-radius: 16px;
  padding: 2rem;
  margin-bottom: 2rem;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
  transition: all 0.2s ease;
}

.result-card:hover {
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.08);
  transform: translateY(-2px);
}

/* 整体建议 */
.suggestions-content {
  font-size: 1.05rem;
  line-height: 1.8;
  color: #4b5563;
  background-color: white;
  padding: 1.5rem;
  border-radius: 12px;
  border-left: 4px solid #10b981;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
}

/* 行程概览 */
.overview-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
}

/* 天气信息 */
.weather-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1.5rem;
}

.weather-item {
  background-color: white;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
  transition: all 0.2s ease;
}

.weather-item:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
  transform: translateY(-2px);
}

.weather-date {
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 0.75rem;
  font-size: 1rem;
}

.weather-info {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  font-size: 0.95rem;
  color: #6b7280;
}

.weather-condition {
  display: block;
  font-weight: 500;
  color: #374151;
}

.weather-temp {
  display: block;
  color: #ef4444;
  font-weight: 600;
}

.weather-wind {
  display: block;
  color: #3b82f6;
}

.overview-item {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  background-color: white;
  padding: 1.25rem;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
}

.overview-label {
  font-weight: 600;
  color: #374151;
  min-width: 80px;
}

.overview-value {
  color: #6b7280;
  font-size: 1rem;
}

/* 每日行程 */
.day-plan-card {
  background-color: white;
  border: 2px solid #e5e7eb;
  border-radius: 16px;
  padding: 2rem;
  margin-bottom: 2rem;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
  transition: all 0.2s ease;
}

.day-plan-card:hover {
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.08);
  transform: translateY(-2px);
  border-color: #d1fae5;
}

.day-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: #065f46;
  margin-bottom: 1.5rem;
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding-bottom: 1rem;
  border-bottom: 2px solid #e5e7eb;
}

.day-info {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
  margin-bottom: 2rem;
  padding-bottom: 1.5rem;
  border-bottom: 1px solid #e5e7eb;
}

.day-info-item {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.info-label {
  font-weight: 600;
  color: #374151;
  min-width: 80px;
}

.info-value {
  color: #6b7280;
  font-size: 1rem;
}

/* 区域标题 */
.section-subtitle {
  font-size: 1.15rem;
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 1.25rem;
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

/* 酒店信息 */
.hotel-section {
  margin-bottom: 2rem;
  padding-bottom: 1.5rem;
  border-bottom: 1px solid #e5e7eb;
}

.hotel-info {
  background-color: #f9fafb;
  padding: 1.5rem;
  border-radius: 12px;
  border-left: 4px solid #3b82f6;
}

.hotel-name {
  font-size: 1.1rem;
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 0.5rem;
}

.hotel-details {
  font-size: 0.95rem;
  color: #6b7280;
  line-height: 1.6;
}

/* 景点信息 */
.attractions-section {
  margin-bottom: 2rem;
  padding-bottom: 1.5rem;
  border-bottom: 1px solid #e5e7eb;
}

.attractions-list {
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
}

.attraction-item {
  background-color: #f9fafb;
  border: 1px solid #e5e7eb;
  border-radius: 12px;
  padding: 1.5rem;
  transition: all 0.2s ease;
}

.attraction-item:hover {
  border-color: #10b981;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
}

.attraction-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
}

.attraction-name {
  font-size: 1.1rem;
  font-weight: 600;
  color: #1f2937;
}

.attraction-price {
  font-weight: 600;
  color: #ef4444;
  background-color: white;
  padding: 0.5rem 1rem;
  border-radius: 8px;
  border: 1px solid #fee2e2;
}

.attraction-details {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

/* 餐饮信息 */
.meals-section {
  margin-bottom: 2rem;
}

.meals-list {
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
}

.meal-item {
  background-color: #f9fafb;
  border: 1px solid #e5e7eb;
  border-radius: 12px;
  padding: 1.5rem;
  transition: all 0.2s ease;
}

.meal-item:hover {
  border-color: #10b981;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
}

.meal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0.75rem;
  flex-wrap: wrap;
  gap: 0.75rem;
}

.meal-type {
  font-weight: 600;
  color: #374151;
}

.meal-name {
  font-weight: 500;
  color: #1f2937;
}

.meal-price {
  font-weight: 600;
  color: #ef4444;
  background-color: white;
  padding: 0.5rem 1rem;
  border-radius: 8px;
  border: 1px solid #fee2e2;
}

.meal-details {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  font-size: 0.95rem;
  color: #6b7280;
}

/* 预算信息 */
.budget-card {
  background-color: #fef3c7;
  border: 2px solid #fde68a;
  border-radius: 16px;
  padding: 2rem;
  margin-bottom: 2rem;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
  transition: all 0.2s ease;
}

.budget-card:hover {
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.08);
  transform: translateY(-2px);
}

.budget-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1.5rem;
}

.budget-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background-color: white;
  padding: 1.25rem;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
  transition: all 0.2s ease;
}

.budget-item:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
}

.budget-item.total {
  background-color: #10b981;
  color: white;
  grid-column: 1 / -1;
  font-size: 1.1rem;
  font-weight: 700;
}

.budget-label {
  font-weight: 600;
  color: #374151;
}

.budget-item.total .budget-label {
  color: white;
}

.budget-value {
  font-weight: 600;
  color: #ef4444;
}

.budget-item.total .budget-value {
  color: white;
  font-size: 1.25rem;
}

/* 错误信息 */
.error-message {
  background-color: #fee2e2;
  color: #dc2626;
  padding: 1rem 1.5rem;
  border-radius: 12px;
  border-left: 4px solid #dc2626;
  margin: 1.5rem 0;
  font-size: 0.95rem;
  display: flex;
  align-items: center;
  gap: 0.75rem;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
}

.error-message::before {
  content: '⚠️';
  font-size: 1.1rem;
}

/* 详情项通用样式 */
.detail-item {
  display: flex;
  align-items: flex-start;
  gap: 0.75rem;
  font-size: 0.95rem;
  color: #6b7280;
  line-height: 1.6;
}

.detail-label {
  font-weight: 600;
  color: #374151;
  min-width: 100px;
  flex-shrink: 0;
}

.detail-value {
  flex: 1;
}

/* 滚动条样式 */
.trip-card::-webkit-scrollbar {
  width: 8px;
}

.trip-card::-webkit-scrollbar-track {
  background: #f1f1f1;
  border-radius: 10px;
}

.trip-card::-webkit-scrollbar-thumb {
  background: #888;
  border-radius: 10px;
}

.trip-card::-webkit-scrollbar-thumb:hover {
  background: #555;
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .form-row {
    flex-wrap: wrap;
    gap: 1.5rem;
  }
  
  .trip-card {
    padding: 2rem;
  }
  
  /* 结果展示响应式 */
  .overview-grid,
  .budget-grid {
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  }
  
  .day-info {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 768px) {
  .trip-card {
    padding: 1.5rem;
  }
  
  .header h1 {
    font-size: 1.75rem;
  }
  
  .form-row {
    flex-wrap: wrap;
  }
  
  .form-item {
    min-width: 100%;
  }
  
  .preferences-grid {
    grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
  }
  
  .module-title {
    font-size: 1.25rem;
  }
  
  /* 结果展示响应式 */
  .result-title {
    font-size: 1.5rem;
  }
  
  .result-subtitle {
    font-size: 1.15rem;
  }
  
  .result-card,
  .day-plan-card {
    padding: 1.5rem;
  }
  
  .overview-grid,
  .budget-grid {
    grid-template-columns: 1fr;
  }
  
  .day-title {
    font-size: 1.25rem;
  }
  
  .attraction-header,
  .meal-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.5rem;
  }
  
  .attraction-price,
  .meal-price {
    align-self: flex-start;
  }
  
  .detail-item {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.25rem;
  }
  
  .detail-label {
    min-width: auto;
  }
}

@media (max-width: 480px) {
  .trip-card {
    padding: 1.25rem;
  }
  
  .header {
    padding: 1.5rem 1rem;
  }
  
  .header h1 {
    font-size: 1.5rem;
  }
  
  .content-container {
    padding: 1rem;
  }
  
  /* 结果展示响应式 */
  .result-title {
    font-size: 1.3rem;
  }
  
  .result-subtitle {
    font-size: 1rem;
  }
  
  .result-card,
  .day-plan-card {
    padding: 1.25rem;
  }
  
  .suggestions-content {
    padding: 1.25rem;
    font-size: 0.95rem;
  }
  
  .overview-item,
  .budget-item {
    padding: 1rem;
  }
  
  .section-subtitle {
    font-size: 1rem;
  }
  
  .attraction-item,
  .meal-item {
    padding: 1.25rem;
  }
}
</style>