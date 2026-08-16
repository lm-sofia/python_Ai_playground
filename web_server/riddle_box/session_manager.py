"""
汉字谜盒 - 会话管理模块
负责会话的创建、查询、删除及持久化存储
"""
import json
import os
from datetime import datetime
from config import SESSIONS_DIR


def ensure_sessions_dir():
    """确保会话存储目录存在"""
    if not os.path.exists(SESSIONS_DIR):
        os.makedirs(SESSIONS_DIR)


def get_file_path(session_id: str) -> str:
    """获取会话文件的完整路径"""
    return os.path.join(SESSIONS_DIR, f"{session_id}.json")


def generate_session_id() -> str:
    """基于当前时间戳生成会话 ID"""
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")


def create_session() -> str:
    """创建新会话，返回会话 ID"""
    ensure_sessions_dir()
    session_id = generate_session_id()
    session_data = {
        "current_session": session_id,
        "message": [],
    }
    with open(get_file_path(session_id), "w", encoding="utf-8") as f:
        json.dump(session_data, f, ensure_ascii=False, indent=2)
    return session_id


def load_session(session_id: str) -> dict:
    """加载指定会话的完整数据"""
    with open(get_file_path(session_id), "r", encoding="utf-8") as f:
        return json.load(f)


def save_session(session_id: str, session_data: dict):
    """保存会话数据到文件"""
    with open(get_file_path(session_id), "w", encoding="utf-8") as f:
        json.dump(session_data, f, ensure_ascii=False, indent=2)


def list_sessions() -> list[dict]:
    """获取所有会话列表，按时间倒序排列"""
    ensure_sessions_dir()
    session_files = os.listdir(SESSIONS_DIR)
    session_ids = [f.split(".")[0] for f in session_files if f.endswith(".json")]
    session_ids.sort(reverse=True)
    return [{"id": sid, "name": sid} for sid in session_ids]


def delete_session(session_id: str):
    """删除指定会话文件"""
    file_path = get_file_path(session_id)
    if os.path.exists(file_path):
        os.remove(file_path)
