"""构建主应用"""
import uvicorn
from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.config import get_settings,print_config,validate_configs
from app.api.routes import trip
from fastapi.middleware.cors import CORSMiddleware
# 创建全局设置
settings = get_settings()

# 生命周期管理
@asynccontextmanager
async def app_lifespan(app: FastAPI):
    # 启动阶段
    print("="*60)
    print(f"{settings.app_name} v{settings.app_version}")
    print("="*60)

    # 打印配置信息
    print_config()

    # 验证配置是否成功
    try:
        validate_configs()
        print("\n"+"="*60)
        print("配置验证成功")
        print("="*60)
    except Exception as e:
        print("\n"+"="*60)
        print(f"配置验证失败！{str(e)}")
        print("请检查.env文件是否完成所有配置")
        print("="*60)

    # 文档信息
    print("\n"+"="*60)
    print("API文档: http://localhost:8000/docs")
    print("redoc文档: http://localhost:8000/redoc")
    print("="*60+"\n")

    # 等待请求
    yield

    # 应用关闭
    print("\n" + "=" * 60)
    print("应用正在关闭.....")
    print("=" * 60 + "\n")

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="基于LangChain框架的智能旅行规划助手",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=app_lifespan
)
# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # 允许所有来源
    allow_credentials=True, #
    allow_methods=["*"], # 允许所有HTTP请求方法
    allow_headers=["*"], # 允许所有HTTP头
)
# 注册路由
app.include_router(trip.router,prefix="/api")

@app.get("/")
async def root():
    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "status": "running",
        "docs": "/docs",
        "redoc": "/redoc",
    }


if __name__ == "__main__":
    uvicorn.run(
        "app.api.main:app",
        host=settings.host,
        port=settings.port,
        reload=True
    )