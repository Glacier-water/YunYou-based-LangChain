"""LLM 服务模块"""

from langchain_deepseek import ChatDeepSeek
from app.config import settings

# 全局LLM实例
_llm_instance = None
def get_llm()->ChatDeepSeek:
    """获取LLM实例"""
    global _llm_instance
    if _llm_instance is None:
        _llm_instance = ChatDeepSeek(
            model=settings.llm_model,
            api_key=settings.llm_api_key,
            base_url=settings.llm_base_url,
        )
    print("LLM模型服务初始化成功")
    print(f"模型名称: {settings.llm_model}")
    return _llm_instance
# print(get_llm().invoke("你是谁"))