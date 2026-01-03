"""基于LangChain的多智能体旅行规划系统"""
import json
import asyncio
from app.config import get_settings
from app.services.llm_service import get_llm
from app.model.schemas import TripPlanRequest, Attraction, Weather, Hotel, TripPlan, DayPlan, Location, Meal
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
from app.agent.prompt import WEATHER_AGENT_PROMPT, HOTEL_AGENT_PROMPT, PLANNER_AGENT_PROMPT,ATTRACTION_AGENT_PROMPT


def build_attraction_query(request: TripPlanRequest) -> str:
    """构建景点查询agent的输入"""
    if request.preferences:
        keyword = request.preferences[0]
    else:
        keyword = "景点"
    query = f"""请使用工具搜索{request.city}的景点."""
    return query

def build_trip_plan_query(request: TripPlanRequest,attraction_info:str,weather_info:str,hotel_info:str) -> str:
    """构建旅行计划 agent的输入"""
    query = f"""请根据以下信息生成{request.city}的{request.trip_days}天的旅行计划：
    **基本信息:**
    - 城市: {request.city}
    - 日期: {request.start_date} 至 {request.end_date}
    - 天数: {request.trip_days}天
    - 交通方式: {request.transportation}
    - 住宿: {request.accommodation}
    - 偏好: {', '.join(request.preferences) if request.preferences else '无'}
    
    **景点信息:**
    {attraction_info}
    
    **天气信息:**
    {weather_info}
    
    **酒店信息:**
    {hotel_info}
    
    **要求:每天安排2-3个景点, 每天必须包含早中晚三餐, 根据酒店信息每天推荐一个具体的酒店, 考虑景点之间的距离和交通方式, 返回完整的JSON格式数据, 景点的经纬度坐标要真实准确** 
    """
    if request.free_text_input:
        query += f"**额外要求**: {request.free_text_input}\n"
    return query

def generate_fallback_plan(request: TripPlanRequest) -> TripPlan:
    """生成一个备用计划，避免直接报错失败"""
    from datetime import datetime, timedelta
    # 解析字符串日期,因为遇到跨月的日期,字符串根本就没办法
    start_date = datetime.strptime(request.start_date, "%Y-%m-%d")
    days = []
    for i in range(request.trip_days):
        current_date = start_date + timedelta(days=i)
        day_plan = DayPlan(
            date=current_date.strftime("%Y-%m-%d"),
            description=f"这是第{i+1}天的行程",
            today_index=i+1,
            transportation=request.transportation,
            accommodation=request.accommodation,
            Attractions=[
                Attraction(
                    name=f"{request.city}的景点",
                    address=request.city,
                    location=Location(
                        latitude=80,
                        longitude=80,
                    ),
                    visit_time=120,
                    ticket_price=100.0,
                    description="好玩"
                )
            ],
            Meals=[
                Meal(
                    type="breakfast",
                    name=f"{request.city}的早餐",
                    address=request.city,
                    estimated_cost=20.0
                ),
                Meal(
                    type="lunch",
                    name=f"{request.city}的午餐",
                    address=request.city,
                    estimated_cost=50.0
                ),
                Meal(
                    type="dinner",
                    name=f"{request.city}的晚餐",
                    address=request.city,
                    estimated_cost=20.0
                )

            ]
        )
        days.append(day_plan)
    return TripPlan(
        city=request.city,
        start_date=start_date.strftime("%Y-%m-%d"),
        end_date=request.end_date,
        day_plan=days,
        weather=[],
        overall_suggestions=f"这是对{request.city}的旅行规划, 玩得愉快"
    )
def parse_response(response:str,request:TripPlanRequest)->TripPlan:
    """
    解析agent的json格式响应,转换为标准的数据模型
    :param response:Agent的响应
    :param request: 用户请求
    :return:
        旅行计划
    """
    try:
        if "```json" in response:
            json_start = response.find("```json") + 7
            json_end = response.find("```", json_start)
            json_str = response[json_start:json_end].strip()
        elif "```" in response:
            json_start = response.find("```") + 3
            json_end = response.find("```", json_start)
            json_str = response[json_start:json_end].strip()
        elif "{" in response and "}" in response:
            json_start = response.find("{")
            # rfind是反向查找
            json_end = response.rfind("}") + 1
            json_str = response[json_start:json_end]
        else:
            raise ValueError("响应中没有发现JSON数据")

        # 解析json
        data = json.loads(json_str)
        trip_plan = TripPlan(**data)
        return trip_plan
    except Exception as e:
        print(f"解析响应失败: {str(e)}")
        print("使用备用方案生成计划")
        return generate_fallback_plan(request)


class MultiAgentTripPlanner:
    """多智能体旅行规划系统"""
    def __init__(self):
        self.llm = get_llm()
        self.amap_tool = None
        self.attraction_agent = None
        self.hotel_agent = None
        self.weather_agent = None
        self.trip_agent = None

    @classmethod
    async def create(cls):
        """异步工厂方法,用于初始化多智能体系统"""
        instance = cls()
        await instance.__ainit__()
        return instance

    async def __ainit__(self):
        """异步的初始化多智能体系统"""
        print("开始初始化多智能体旅行规划系统...")

        try:
            settings = get_settings()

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
            print(f"--MCP工具创建成功--：\n共有{len(self.amap_tool)}个工具")
            for i in range(len(self.amap_tool)):
                print(self.amap_tool[i].name)
            # 创建景点搜索Agent
            print(" - 创建景点搜索Agent...")
            self.attraction_agent = create_agent(
                model=self.llm,
                tools=self.amap_tool,
                system_prompt=ATTRACTION_AGENT_PROMPT,
                name="景点搜索专家"
            )

            # 创建天气搜索Agent
            print(" - 创建天气搜索Agent...")
            self.weather_agent = create_agent(
                model=self.llm,
                name="天气查询专家",
                system_prompt=WEATHER_AGENT_PROMPT,
                tools=self.amap_tool
            )

            # 创建酒店搜索Agent
            print(" - 创建酒店推荐Agent...")
            self.hotel_agent = create_agent(
                model=self.llm,
                name="酒店推荐专家",
                system_prompt=HOTEL_AGENT_PROMPT,
                tools=self.amap_tool
            )

            # 创建行程规划Agent
            print(" - 创建行程规划Agent...")
            self.trip_agent = create_agent(
                model=self.llm,
                name="行程规划专家",
                system_prompt=PLANNER_AGENT_PROMPT,
            )

            print(f"✅ 多智能体系统初始化成功")
        except Exception as e:
            print(f"多智能体系统初始化失败, 失败原因：{str(e)}")
            import traceback
            traceback.print_exc()  # 打印完整的报错信息
            raise

    async def plan_trip(self, request: TripPlanRequest)->TripPlan:
        """
        使用多智能体协作生成旅行计划
        :param
            request: 旅行请求
        :return:
            旅行计划
        """
        try:
            print(f"\n{'=' * 60}")
            print("开始多智能体协作规划旅行...")
            print(f"目的地：{request.city}")
            print(f"日期：{request.start_date} 至到 {request.end_date}")
            print(f"天数：{request.trip_days}天")
            print(f"偏好：{', '.join(request.preferences) if request.preferences else '无'}")
            print(f"{'=' * 60}\n")

            print("第一步：搜索景点")
            attraction_query = build_attraction_query(request)
            attraction_response = await self.attraction_agent.ainvoke(
                {"messages": [{"role": "user", "content": attraction_query}]})
            attraction_result = attraction_response["messages"][-1].content
            print(f"景点搜索结果：{attraction_result}\n")

            print("第二步：查询天气")
            weather_query = f"请查询{request.city}的天气"
            weather_response = await self.weather_agent.ainvoke(
                {"messages": [{"role": "user", "content": weather_query}]}
            )
            weather_result = weather_response["messages"][-1].content
            print(f"天气查询结果：{weather_result}\n")

            print("第三步：搜索酒店")
            hotel_query = f"请搜索{request.city}的{request.accommodation}酒店"
            hotel_response = await self.hotel_agent.ainvoke(
                {"messages": [{"role": "user", "content": hotel_query}]}
            )
            hotel_result = hotel_response["messages"][-1].content
            print(f"酒店搜索结果：{hotel_result}\n")

            print("第四步：生成旅行计划")
            trip_plan_query = build_trip_plan_query(request,attraction_result,weather_result,hotel_result)
            trip_plan_response = await self.trip_agent.ainvoke(
                {"messages": [{"role": "user", "content": trip_plan_query}]}
            )
            trip_plan_result = trip_plan_response["messages"][-1].content
            print(f"生成旅行计划：{trip_plan_result}\n")

            # 解析旅行计划
            trip_plan = parse_response(trip_plan_result, request)
            print("旅行计划生成成功")
            return trip_plan
        except Exception as e:
            print(f"旅行计划生成失败，失败原因：{str(e)}")
            import traceback
            traceback.print_exc()
            raise

# 确保实例只被创建一次
_multi_agent_trip_planner = None

def get_trip_plan_agent()->MultiAgentTripPlanner:
    global _multi_agent_trip_planner
    if _multi_agent_trip_planner is None:
        _multi_agent_trip_planner = MultiAgentTripPlanner()
    return _multi_agent_trip_planner
