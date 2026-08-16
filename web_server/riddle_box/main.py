"""
汉字谜盒 - 程序入口
基于 FastAPI 的 AI 字谜互动游戏后端服务
启动方式：python main.py
"""
import logging

import uvicorn
from fastapi import FastAPI, Request
from starlette.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from ai_client import chat_with_ai, get_client
from config import HOST, PORT, STATIC_DIR
from schemas import ApiResponse, ChatRequest
from session_manager import (
    create_session,
    delete_session,
    list_sessions,
    load_session,
    save_session,
)

# ============================================================
# 日志配置
# ============================================================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s",
)

# ============================================================
# FastAPI 应用初始化
# ============================================================
app = FastAPI(title="汉字谜盒")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

client = get_client()


# ============================================================
# 页面路由
# ============================================================
@app.get("/")
def root():
    """首页：返回前端页面"""
    logging.info("访问主页")
    return FileResponse(f"{STATIC_DIR}/index.html")


# ============================================================
# API 路由 - 会话管理
# ============================================================
@app.post("/api/session")
def api_create_session() -> ApiResponse:
    """新建会话"""
    session_id = create_session()
    return ApiResponse(code=200, message="创建会话成功", data=session_id)


@app.get("/api/session")
def api_list_sessions() -> ApiResponse:
    """获取历史会话列表"""
    sessions = list_sessions()
    return ApiResponse(code=200, message="请求成功", data=sessions)


@app.get("/api/session/{session_id}")
def api_get_session(session_id: str) -> ApiResponse:
    """查询指定会话的完整信息"""
    session_data = load_session(session_id)
    logging.info(f"查询会话：{session_id}")
    return ApiResponse(code=200, message="获取会话信息成功", data=session_data)


@app.delete("/api/session/{session_id}")
def api_delete_session(session_id: str) -> ApiResponse:
    """删除指定会话"""
    delete_session(session_id)
    return ApiResponse(code=200, message="删除会话成功", data=None)


# ============================================================
# API 路由 - AI 对话
# ============================================================
@app.post("/api/chat")
def api_chat(request: ChatRequest) -> ApiResponse:
    """与 AI 交互：加载历史 → 调用大模型 → 保存并返回"""
    logging.info(f"AI 对话：{request.session_id} - {request.message}")

    # 加载会话历史
    session_data = load_session(request.session_id)

    # 调用 AI
    ai_reply = chat_with_ai(client, session_data["message"], request.message)
    logging.info(f"AI 回复：{ai_reply}")

    # 更新消息列表（去掉 system prompt，只保留对话记录）
    session_data["message"].append({"role": "user", "content": request.message})
    session_data["message"].append({"role": "assistant", "content": ai_reply})

    # 持久化
    save_session(request.session_id, session_data)

    return ApiResponse(code=200, message="请求成功", data=ai_reply)


# ============================================================
# 统一异常处理
# ============================================================
@app.exception_handler(Exception)
def handle_exception(request: Request, exc: Exception):
    logging.error(f"处理异常，请求路径：{request.url}，异常信息：{exc}")
    return JSONResponse(content={"code": 500, "message": "服务器内部错误，请联系管理员~", "data": None})


# ============================================================
# 启动服务
# ============================================================
if __name__ == "__main__":
    uvicorn.run(app, host=HOST, port=PORT, access_log=True)
