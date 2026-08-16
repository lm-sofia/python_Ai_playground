"""
AI 智能伴侣 - 主程序入口
基于 DeepSeek 大语言模型的角色扮演聊天应用
"""
import sys
import os

# 将项目根目录加入 sys.path，确保 config / utils 可被正确导入
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import streamlit as st

from config import (
    DEFAULT_NICK_NAME,
    DEFAULT_NICK_NATURE,
    LOGO_PATH,
    PAGE_ICON,
    PAGE_TITLE,
)
from utils.session_manager import (
    delete_session,
    generate_session_name,
    load_session_item,
    load_session_list,
    save_session,
)
from utils.ai_client import build_messages, get_client, stream_response

# ============================================================
# 页面配置
# ============================================================
st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={},
)

# ============================================================
# 页面标题与 Logo
# ============================================================
st.title(PAGE_TITLE)
st.logo(LOGO_PATH, size="large")

# ============================================================
# Session State 初始化
# ============================================================
if "message" not in st.session_state:
    st.session_state.message = []

if "nick_name" not in st.session_state:
    st.session_state.nick_name = DEFAULT_NICK_NAME

if "nick_nature" not in st.session_state:
    st.session_state.nick_nature = DEFAULT_NICK_NATURE

if "current_session" not in st.session_state:
    st.session_state.current_session = generate_session_name()

# ============================================================
# 展示当前会话 ID
# ============================================================
st.text(f"当前会话ID：{st.session_state.current_session}")

# ============================================================
# 渲染历史聊天记录
# ============================================================
for message in st.session_state.message:
    st.chat_message(message["role"]).write(message["content"])

# ============================================================
# 侧边栏：AI 控制面板
# ============================================================
with st.sidebar:
    st.subheader("AI控制面板")

    # 新建会话按钮
    if st.button("新建会话", width="stretch", icon="📝"):
        save_session()
        if st.session_state.message:
            st.session_state.message = []
            st.session_state.current_session = generate_session_name()
            save_session()
            st.rerun()

    # 历史会话列表
    st.text("历史会话")
    for session in load_session_list():
        col1, col2 = st.columns([4, 1])
        with col1:
            is_current = session == st.session_state.current_session
            btn_type = "primary" if is_current else "secondary"
            if st.button(
                session,
                width="stretch",
                icon="📄",
                key=f"load_{session}",
                type=btn_type,
            ):
                load_session_item(session)
                st.rerun()
        with col2:
            if st.button("", width="stretch", icon="❌", key=f"del_{session}"):
                delete_session(session)
                st.rerun()

    st.divider()

    # AI 伴侣设置
    st.subheader("AI智能伴侣")
    name = st.text_input(
        "名字：",
        value=st.session_state.nick_name,
        placeholder="请输入昵称",
    )
    if name:
        st.session_state.nick_name = name

    nature = st.text_area(
        "性格描述：",
        value=st.session_state.nick_nature,
        placeholder="请输入伴侣性格描述",
    )
    if nature:
        st.session_state.nick_nature = nature

# ============================================================
# 聊天输入与 AI 响应
# ============================================================
client = get_client()
prompt = st.chat_input("请输入你的问题：")

if prompt:
    # 展示用户消息并追加到历史记录
    st.chat_message("user").write(prompt)
    st.session_state.message.append({"role": "user", "content": prompt})

    # 构建消息列表并调用大模型
    messages = build_messages(
        st.session_state.nick_name,
        st.session_state.nick_nature,
        st.session_state.message,
    )
    response = stream_response(client, messages)

    # 流式展示 AI 回复
    response_placeholder = st.empty()
    full_message = ""
    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            full_message += chunk.choices[0].delta.content
            response_placeholder.chat_message("assistant").write(full_message)

    # 保存 AI 回复到历史记录并持久化
    st.session_state.message.append({"role": "assistant", "content": full_message})
    save_session()
