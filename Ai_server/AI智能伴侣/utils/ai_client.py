"""
AI 客户端模块
封装 DeepSeek API 调用逻辑
"""
import os

import streamlit as st
from openai import OpenAI

from ..config import API_KEY_ENV, BASE_URL, MODEL_NAME, SYSTEM_PROMPT


def get_client() -> OpenAI:
    """创建并返回 OpenAI 客户端实例"""
    api_key = os.environ.get(API_KEY_ENV)
    if not api_key:
        st.error(f"未设置环境变量 {API_KEY_ENV}，请先配置后再试。")
        st.stop()
    return OpenAI(api_key=api_key, base_url=BASE_URL)


def build_messages(nick_name: str, nick_nature: str, chat_history: list) -> list:
    """
    构建发送给大模型的消息列表
    包含 system prompt 和完整聊天历史
    """
    return [
        {"role": "system", "content": SYSTEM_PROMPT % (nick_name, nick_nature)},
        *chat_history,
    ]


def stream_response(client: OpenAI, messages: list):
    """
    调用大模型并返回流式响应迭代器
    """
    return client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        stream=True,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}},
    )
