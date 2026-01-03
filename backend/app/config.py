"""配置管理模块"""
import os
from typing import List

from pydantic_settings import BaseSettings
from dotenv import load_dotenv
# 加载.env中的环境变量
load_dotenv()

class Settings(BaseSettings):
    """应用配置"""

    # 应用基本配置
    app_name: str = "云游——基于LangChain的智能旅行助手"
    app_version: str = "0.0.1"
    debug: bool = False

    # 服务器配置
    host: str = "0.0.0.0"
    port: int = 8000

    # CORS配置
    cors_origins: str = "http://localhost:5173,http://localhost:3000,http://127.0.0.1:5173,http://127.0.0.1:3000"

    # 高德地图API配置
    amap_api_key:str = ""

    #LLM配置
    llm_api_key:str = ""
    llm_base_url:str = ""
    llm_model:str = ""

    # 日志配置
    log:str = "INFO"
    class Config:
        env_file = ".env" # 从.env加载环境变量
        case_sensitive = False # 忽略大小写
        extra = "ignore" # 忽略未设置的环境变量
    def get_cors_origins(self)->List[str]:
        """把CORS_ORIGINS中的字符串分割成列表"""
        return [origin.strip() for origin in self.cors_origins.split(",")]

# 创建全局配置实例
settings = Settings()

def get_settings()->Settings:
    return settings

def validate_configs()->bool:
    """验证配置是否完整"""
    errors = []
    warnings = []

    if not settings.amap_api_key:
        print("高德地图AMAP_API_KEY未配置")
    llm_api_key = os.getenv("LLM_API_KEY")
    if not llm_api_key:
        print("大模型LLM_API_KEY未配置")

    if errors:
        error_msg = "配置错误:\n"+"\n".join(f"  - {error}" for error in errors)
        raise ValueError(error_msg)
    if warnings:
        print("\n配置⚠警告:")
        for warning in warnings:
            print(f"    - {warning}")
    return True

def print_config():
    """打印配置"""
    print(f"应用名称: {settings.app_name}")
    print(f"应用版本: {settings.app_version}")
    print(f"服务器: {settings.host}:{settings.port}")

    print(f"高德地图API{'已配置' if settings.amap_api_key else '未配置'}")

    print(f"大模型LLM_API_KEY{'已配置' if settings.llm_api_key else '未配置'}")
    print(f"LLM_BASE_URL:{settings.llm_base_url}")
    print(f"LLM_MODEL:{settings.llm_model}")
    print(f"日志级别:{settings.log}")
print_config()