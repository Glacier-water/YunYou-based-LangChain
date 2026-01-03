# 云游——基于Langchain的智能旅行助手 🌍

基于langchain框架构建的智能旅行规划助手,集成高德地图MCP服务,提供个性化的旅行计划生成。

## ✨ 功能特点

- 🤖 **AI驱动的旅行规划**: 基于LangChain框架的create_agent,智能生成详细的多日旅程
- 🗺️ **高德地图集成**: 通过MCP协议接入高德地图服务,支持景点搜索、天气查询
- 🧠 **智能工具调用**: Agent自动调用高德地图MCP工具,获取实际景点、酒店和天气信息
- 🎨 **Vibe-coding前端**: 使用AI IDE Trae 实现前端页面,Vue3 + TypeScript + Vite,响应式设计,流畅的用户体验
- 📱 **完整功能**: 包含住宿、交通、餐饮和景点游览时间推荐

## 🏗️ 技术栈

### 后端
- **框架**: LangChain
- **API**: FastAPI
- **MCP工具**: amap-mcp-server (高德地图)
- **LLM**: 支持Deepseek

### 前端
- **框架**: Vue 3 + TypeScript
- **构建工具**: Vite
- **HTTP客户端**: Axios

## 🚀 快速开始

### 前提条件

- Python 3.10+
- Node.js 16+
- 高德地图API密钥 (Web服务API)
- LLM API密钥 (DeepSeek等)

### 后端安装

1. 进入后端目录
```bash
cd backend
```

2. 创建虚拟环境
```bash
conda create -n YunYou 
conda activate YunYou
```

3. 安装依赖
```bash
pip install -r requirements.txt
```

4. 配置环境变量
```bash
# 编辑.env文件,填入你的API密钥
```

5. 启动后端服务
```bash
uvicorn app.api.main:app --reload --host 0.0.0.0 --port 8000
```

### 前端安装

1. 进入前端目录
```bash
cd frontend
```

2. 安装依赖
```bash
npm install
```

3. 启动开发服务器

```bash
npm run dev
```

5. 打开浏览器访问 `http://localhost:5173`

## 📝 使用指南

1. 在首页填写旅行信息:
   - 目的地城市
   - 旅行日期和天数
   - 交通方式偏好
   - 住宿偏好
   - 旅行风格标签
2. 点击"生成计划"按钮
3. 系统将:
   - 调用LangChain Agent生成初步计划
   - Agent自动调用高德地图MCP工具搜索景点
   - Agent获取天气信息和路线规划
   - 整合所有信息生成完整行程
4. 查看结果:
   - 每日详细行程
   - 景点信息
   - 天气预报
   - 餐饮推荐

## 🔧 核心实现

### LangChain Agent集成

```python
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
    	# 创建MCP工具
            print("--MCP工具正在被创建--")
            client = MultiServerMCPClient(
                {
                    "amap-amap-sse": {
                        "url": f"https://mcp.amap.com/sse?key={settings.amap_api_key}",
                        "transport": "sse"
                    }
                }
            )
            self.amap_tool = await client.get_tools()
    	# 创建景点搜索Agent
            print(" - 创建景点搜索Agent...")
            self.attraction_agent = create_agent(
                model=self.llm,
                tools=self.amap_tool,
                system_prompt=ATTRACTION_AGENT_PROMPT,
                name="景点搜索专家"
            )
```

### MCP工具调用

Agent可以自动调用以下高德地图MCP工具:
- `maps_text_search`: 搜索景点POI
- `maps_weather`: 查询天气

## 📄 API文档

启动后端服务后,访问 `http://localhost:8000/docs` 查看完整的API文档。

主要端点:
- `POST /api/trip/plan` - 生成旅行计划

## 🙏 致谢

- [HelloAgents](https://github.com/datawhalechina/Hello-Agents) - 智能体教程
- [LangChain](https://www.langchain.com/) - LangChain智能体框架
- [TRAE - The Real AI Engineer | TRAE - The Real AI Engineer](https://www.trae.cn/) - AI IDE
- [高德地图开放平台](https://lbs.amap.com/) - 地图服务
- [amap-mcp-server](https://github.com/sugarforever/amap-mcp-server) - 高德地图MCP服务器

---

**云游——LangChain智能旅行助手** - 让旅行计划变得简单而智能 🌈

