"""
汉字谜盒 - 数据模型模块
定义 API 请求和响应的 Pydantic 模型
"""
from typing import Any
from pydantic import BaseModel


class ApiResponse(BaseModel):
    """统一 API 响应格式"""
    code: int
    message: str
    data: Any


class ChatRequest(BaseModel):
    """聊天请求体"""
    session_id: str
    message: str
