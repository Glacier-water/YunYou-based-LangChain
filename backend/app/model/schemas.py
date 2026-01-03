"""数据模型定义"""
from typing import Optional, List

from pydantic import BaseModel, Field, field_validator


# 信息模型
class Location(BaseModel):
    """位置信息(经纬度)"""
    longitude: float = Field(...,description="经度",ge=-180,le=180)
    latitude: float = Field(...,description="纬度",ge=-90,le=90)

class Attraction(BaseModel):
    """景点信息"""
    name: str = Field(...,description="景点名称")
    address:str = Field(...,description="景点地址")
    location:Location = Field(...,description="经纬度坐标")
    visit_time:int = Field(...,gt=0,description="建议游玩时间(分钟)")
    description:str = Field(...,description="景点描述")
    category:Optional[str] = Field(default="景点",description="景点类别")
    ratting:Optional[float] = Field(default=None,ge=0,le=5,description="景点评分")
    image_url:Optional[str] = Field(default=None,description="景点图片URL")
    # 原项目用的int
    ticket_price:float = Field(default=0,description="门票价格(元)")

class Meal(BaseModel):
    """餐饮信息"""
    type:str = Field(...,description="餐饮类型：breakfast/lunch/dinner/snack")
    name:str = Field(...,description="餐饮名称")
    address:Optional[str] = Field(default=None,description="地址")
    location:Optional[Location] = Field(default=None,description="经纬度坐标")
    description:Optional[str] = Field(default=None,description="描述")
    estimated_cost:float = Field(default=0,description="预估费用(元)")

class Hotel(BaseModel):
    """酒店信息"""
    name:str = Field(...,description="酒店名称")
    address:str = Field(default="",description="酒店位置")
    location:Optional[Location] = Field(default=None,description="酒店位置")
    price_range:str = Field(default="",description="价格范围")
    ratting:str = Field(default="",description="评分")
    distance:str = Field(default="",description="距景点距离")
    type:str = Field(default="",description="酒店类型")
    estimated_cost:float = Field(default=0,description="预估费用(元/晚)")

class Budget(BaseModel):
    """预算信息"""
    total_attractions:float = Field(default=0,description="景点门票总费用")
    total_meals:float = Field(default=0,description="餐饮总费用")
    total_hotels:float = Field(default=0,description="酒店总费用")
    total_transports:float = Field(default=0,description="交通总费用")
    total_all:float = Field(default=0,description="总费用")

class DayPlan(BaseModel):
    """单日行程规划"""
    date:str = Field(...,description="日期")
    description:str = Field(...,description="当日行程描述")
    today_index:int = Field(...,description="第几天(从0开始算起)")
    transportation:str = Field(...,description="交通方式")
    accommodation:str = Field(...,description="住宿安排")
    hotel:Optional[Hotel] = Field(default=None,description="酒店信息")
    Attractions:List[Attraction] = Field(default_factory=list,description="景点列表")
    Meals:List[Meal] = Field(default_factory=list,description="餐饮列表")

class Weather(BaseModel):
    """天气信息"""
    date:str = Field(...,description="日期")
    day_weather:str = Field(...,description="白天天气")
    night_weather:str = Field(...,description="晚上天气")
    day_temp:float = Field(...,description="白天温度(摄氏度)")
    night_temp:float = Field(...,description="夜间温度(摄氏度)")
    wind_direction:str = Field(...,description="风向")
    wind_power:str = Field(...,description="风力")

    @field_validator('day_temp','night_temp',mode="before")
    def temp_validator(cls,v):
        """把温度的字符串转换为数字"""
        if isinstance(v,str):
            v = v.replace("°C",'').replace("℃",'').replace("°",'').strip()
            try:
                v = float(v)
                return v
            except ValueError:
                return 0
        return v

class TripPlan(BaseModel):
    """旅行计划信息"""
    city:str = Field(...,description="目的地城市")
    start_date:str = Field(...,description="开始日期")
    end_date:str = Field(...,description="结束日期")
    day_plan:List[DayPlan] = Field(default_factory=list,description="每日行程")
    weather:List[Weather] = Field(default_factory=list,description="天气信息")
    overall_suggestions:str = Field(...,description="总体建议")
    budget:Optional[Budget] = Field(default=None,description="预算信息")

class POIInfo(BaseModel):
    """POI信息"""
    id:str = Field(...,description="POI ID")
    name:str = Field(...,description="名称")
    type:str = Field(...,description="类型")
    address: str = Field(...,description="地址")
    location:Location = Field(...,description="经纬度坐标")
    telephone:Optional[str] = Field(default=None,description="电话")

class RouteInfo(BaseModel):
    """路线信息"""
    distance:float = Field(...,description="距离(米)")
    duration:int = Field(...,description="时长(秒)")
    type:str = Field(...,description="路线类型")
    description:str =Field(...,description="路线描述")


# 响应模型
class WeatherResponse(BaseModel):
    """天气查询响应"""
    success_status:bool = Field(...,description="是否成功")
    message:str = Field(...,description="消息")
    data:List[Weather]=Field(default_factory=list,description="天气信息")

class TripPlanResponse(BaseModel):
    """旅行计划返回响应"""
    success_status:bool = Field(...,description="是否成功")
    message:str = Field(...,description="消息")
    data:Optional[TripPlan] = Field(default=None,description="旅行计划信息")

class POIResponse(BaseModel):
    """POI搜索响应"""
    success_status:bool = Field(...,description="是否成功")
    message:str = Field(...,description="消息")
    data:List[POIInfo] = Field(default_factory=list,description="POI数据列表")

class RouteResponse(BaseModel):
    """路线响应"""
    success_status:bool = Field(...,description="是否成功")
    message:str = Field(...,description="消息")
    data:Optional[RouteInfo] = Field(default=None,description="路线信息")

# 错误响应
class ErrorResponse(BaseModel):
    """错误响应"""
    success_status:bool = Field(default=False,description="是否成功")
    message:str = Field(...,description="消息")
    error_code:Optional[str]=Field(default=None,description="错误代码")


# 请求模型
class TripPlanRequest(BaseModel):
    """旅行计划请求"""
    city:str = Field(...,description="目的地城市",examples=["西安"])
    start_date:str = Field(...,description="开始日期",examples=["2025-12-30"])
    end_date:str = Field(...,description="结束日期",examples=["2026-01-01"])
    trip_days:int = Field(...,description="旅行天数",ge=1,le=30,examples=[3])
    transportation:str = Field(...,description="交通方式",examples=["公共交通"])
    accommodation:str = Field(...,description="住宿偏好",examples=["经济型酒店"])
    preferences:list[str] = Field(default=[],description="旅行偏好标签",examples=["历史文化","美食"])
    free_text_input:Optional[str] = Field(default="",description="其他要求",examples=["希望多安排一些博物馆"])

    class Config:
        json_schema_extra = {
            "examples": [
                {
                "city":"西安",
                "start_date":"2025-12-30",
                "end_date":"2026-01-01",
                "trip_days":3,
                "transportation":"公共交通",
                "accommodation":"经济型酒店",
                "preferences":["历史文化","美食"],
                "free_text_input":"希望多安排一些博物馆"
            }]
        }

class POIRequest(BaseModel):
    """POI搜索请求"""
    city:str = Field(...,description="城市",examples=["西安"])
    keywords:str = Field(...,description="搜索关键词",examples=["陕西历史博物馆"])
    city_limit:bool = Field(default=True,description="是否限制在城市范围内")

class RouteRequest(BaseModel):
    """路线计划请求"""
    origin_address:str = Field(...,description="起点地址",examples=["陕西省西安市雁塔区小寨东路 91 号"])
    destination_address:str = Field(...,description="目的地地址",examples=["陕西省西咸新区秦汉新城兰池三路东段"])
    origin_city:Optional[str] = Field(default=None,description="起点城市",examples=["西安"])
    destination_city:Optional[str] = Field(default=None,description="目的地城市",examples=["临潼"])
    route_type:str = Field(default="walking",description="路线类型: walking/driving/transit")
