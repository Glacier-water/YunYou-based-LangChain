"""旅行规划API路由"""

# 提供API接口，POST /trip/plan生成旅行计划
from fastapi import APIRouter,HTTPException
from app.agent.trip_planner_agent import MultiAgentTripPlanner
from app.model.schemas import TripPlanResponse,TripPlanRequest

# 创建模块化的路由集合
router = APIRouter(prefix="/trip", tags=["旅行计划"])

@router.post("/plan", response_model=TripPlanResponse,summary="生成计划",description="根据用户的输入请求，返回详细的旅行计划")
async def get_trip_plan(request: TripPlanRequest):
    try:
        print("="*60)
        print("收到旅行计划请求")
        print(f"目的城市: {request.city}")
        print(f"日期: {request.start_date} - {request.end_date}")
        print(f"旅行天数: {request.trip_days}")
        print("="*60)

        print("创建多智能体旅行规划助手实例")
        agent = await MultiAgentTripPlanner.create()
        print("开始生成旅行计划")
        trip_plan = await agent.plan_trip(request)
        # 不加await,异步方法返回的是一个协程对象,而不是期望的TripPlan类型
        print("旅行计划返回成功")
        return TripPlanResponse(
            success_status=True,
            message="计划生成成功",
            data=trip_plan
        )
    except Exception as e:
        print(f"生成计划失败：{str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"生成计划失败：{str(e)}")