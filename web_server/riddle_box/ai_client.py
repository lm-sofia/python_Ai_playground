"""
汉字谜盒 - AI 客户端模块
封装 DeepSeek API 调用逻辑
"""
import os

from openai import OpenAI

from config import API_KEY_ENV, BASE_URL, MODEL_NAME, SYSTEM_PROMPT, TEMPERATURE


def get_client() -> OpenAI:
    """创建并返回 OpenAI 客户端实例"""
    api_key = os.environ.get(API_KEY_ENV)
    if not api_key:
        raise EnvironmentError(f"未设置环境变量 {API_KEY_ENV}，请先配置后再启动服务。")
    return OpenAI(api_key=api_key, base_url=BASE_URL)


def chat_with_ai(client: OpenAI, history_messages: list, user_message: str) -> str:
    """
    发送消息给 AI 并返回回复内容
    :param client: OpenAI 客户端
    :param history_messages: 历史消息列表（不含 system prompt）
    :param user_message: 当前用户输入
    :return: AI 回复内容
    """
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.extend(history_messages)
    messages.append({"role": "user", "content": user_message})

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        stream=False,
        temperature=TEMPERATURE,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}},
    )
    return response.choices[0].message.content
