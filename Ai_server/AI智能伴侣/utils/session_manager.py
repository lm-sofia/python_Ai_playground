"""
会话管理模块
负责会话的增删改查及持久化存储
"""
import json
import os
from datetime import datetime

import streamlit as st

from ..config import SESSION_DIR


def ensure_session_dir():
    """确保会话存储目录存在"""
    if not os.path.exists(SESSION_DIR):
        os.makedirs(SESSION_DIR)


def generate_session_name() -> str:
    """生成基于当前时间戳的会话名称"""
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")


def save_session():
    """将当前会话状态持久化到 JSON 文件"""
    current_session = st.session_state.get("current_session")
    if not current_session:
        return

    session_data = {
        "nick_name": st.session_state.nick_name,
        "nick_nature": st.session_state.nick_nature,
        "message": st.session_state.message,
        "current_session": current_session,
    }

    ensure_session_dir()
    file_path = os.path.join(SESSION_DIR, f"{current_session}.json")
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(session_data, f, ensure_ascii=False, indent=2)


def load_session_list() -> list[str]:
    """加载所有会话名称列表，按时间倒序排列"""
    if not os.path.exists(SESSION_DIR):
        return []

    session_files = [f[:-5] for f in os.listdir(SESSION_DIR) if f.endswith(".json")]
    session_files.sort(reverse=True)
    return session_files


def load_session_item(session: str):
    """加载指定会话的数据到 session_state"""
    file_path = os.path.join(SESSION_DIR, f"{session}.json")
    try:
        if os.path.exists(file_path):
            with open(file_path, "r", encoding="utf-8") as f:
                session_data = json.load(f)
            st.session_state.nick_name = session_data["nick_name"]
            st.session_state.nick_nature = session_data["nick_nature"]
            st.session_state.message = session_data["message"]
            st.session_state.current_session = session
    except Exception:
        st.error("文件加载错误！")


def delete_session(session: str):
    """删除指定会话文件，若删除的是当前会话则重置状态"""
    file_path = os.path.join(SESSION_DIR, f"{session}.json")
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            # 如果删除的是当前会话，重置消息列表并生成新会话名
            if session == st.session_state.current_session:
                st.session_state.message = []
                st.session_state.current_session = generate_session_name()
    except Exception:
        st.error("删除会话失败！")
