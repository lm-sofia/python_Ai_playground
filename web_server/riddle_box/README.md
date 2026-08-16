# 汉字谜盒

基于 DeepSeek 大语言模型的 AI 字谜互动网页游戏。用户通过浏览器与 AI 进行猜字谜挑战，AI 自动出题、判题、提示，支持多会话管理。

## 项目简介

汉字谜盒是一款前后端完整的 Web 应用，后端使用 FastAPI 提供 RESTful API 服务，前端使用原生 HTML/CSS/JavaScript 构建交互界面。核心玩法是 AI 随机出字谜，用户输入答案后 AI 判断对错并给出提示，支持多轮对话和多会话管理。

主要功能：
- **AI 出题与判题**：DeepSeek 大模型驱动，随机出题、智能判题、渐进提示
- **多会话管理**：支持新建、切换、删除多个游戏会话，记录持久化
- **RESTful API**：标准的 REST 风格接口，前后端分离架构
- **统一异常处理**：全局异常捕获，返回规范化错误响应
- **日志记录**：关键操作均有日志输出，便于排查问题

## 技术栈

### 后端

| 技术 | 用途 |
|------|------|
| Python 3.12 | 开发语言 |
| [FastAPI](https://fastapi.tiangolo.com/) | Web 框架，提供 RESTful API |
| [Uvicorn](https://www.uvicorn.org/) | ASGI 服务器，运行 FastAPI 应用 |
| [OpenAI SDK](https://platform.openai.com/docs/libraries) | DeepSeek API 客户端 |
| [Pydantic](https://docs.pydantic.dev/) | 请求/响应数据校验与序列化 |
| JSON | 会话数据持久化存储 |
| logging | 统一日志输出 |

### 前端

| 技术 | 用途 |
|------|------|
| HTML5 | 页面结构 |
| CSS3 | 样式与动画（暗色主题、渐变、加载动画） |
| JavaScript (ES6+) | 交互逻辑（Fetch API 调用后端接口） |

## 项目结构

```
文字迷盒/
├── main.py              # 程序入口（FastAPI 路由定义、服务启动）
├── config.py            # 配置中心（路径、AI 参数、System Prompt）
├── schemas.py           # 数据模型（ApiResponse、ChatRequest）
├── session_manager.py   # 会话管理（创建、加载、保存、列表、删除）
├── ai_client.py         # AI 客户端（DeepSeek API 封装）
├── requirements.txt     # 后端依赖清单
├── README.md            # 项目文档
├── static/              # 前端静态文件
│   ├── index.html       # 页面结构（三栏布局：会话列表 + 聊天区 + 游戏简介）
│   ├── app.js           # 前端交互逻辑（会话管理、消息收发、DOM 渲染）
│   └── style.css        # 页面样式（暗色主题、渐变、动画）
└── sessions/            # 会话数据存储目录（运行时自动生成）
    └── *.json
```

### 模块职责说明

| 模块 | 职责 | 核心函数/类 |
|------|------|-------------|
| `main.py` | 程序入口，定义路由和启动逻辑 | `root()`、`api_create_session()`、`api_chat()` 等路由函数 |
| `config.py` | 集中管理路径、AI 配置、Prompt 模板 | 常量定义 |
| `schemas.py` | API 请求/响应的 Pydantic 模型 | `ApiResponse`、`ChatRequest` |
| `session_manager.py` | 会话的增删改查及 JSON 持久化 | `create_session()`、`load_session()`、`save_session()`、`list_sessions()`、`delete_session()` |
| `ai_client.py` | DeepSeek API 客户端封装 | `get_client()`、`chat_with_ai()` |

## API 接口说明

项目遵循 RESTful 风格，通过 URL 定位资源，通过 HTTP 方法区分操作：

| 方法 | 路径 | 说明 |
|------|------|------|
| `GET` | `/` | 首页，返回前端页面 |
| `POST` | `/api/session` | 新建会话，返回会话 ID |
| `GET` | `/api/session` | 获取所有历史会话列表 |
| `GET` | `/api/session/{session_id}` | 查询指定会话的完整数据 |
| `DELETE` | `/api/session/{session_id}` | 删除指定会话 |
| `POST` | `/api/chat` | 发送消息给 AI，返回 AI 回复 |

### 统一响应格式

```json
{
    "code": 200,
    "message": "请求成功",
    "data": "..."
}
```

## 快速开始

### 1. 环境要求

- Python 3.10+
- DeepSeek API Key
- Node.js（非必需，仅前端无需构建）

### 2. 安装依赖

```bash
cd web_server/riddle_box
pip install -r requirements.txt
```

### 3. 配置 API Key

设置环境变量：

```bash
# Windows PowerShell
$env:DEEPSEEK_API_KEY = "your_deepseek_api_key"
```

### 4. 启动服务

```bash
python main.py
```

浏览器打开 `http://127.0.0.1:8000` 即可开始游戏。

## 配置说明

所有可配置项集中在 `config.py` 中：

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| `MODEL_NAME` | AI 模型名称 | `deepseek-v4-pro` |
| `TEMPERATURE` | 生成温度（越高越智能） | `1.5` |
| `HOST` | 服务监听地址 | `0.0.0.0` |
| `PORT` | 服务端口 | `8000` |
| `SYSTEM_PROMPT` | AI 角色设定与规则（完整 Prompt） | 见 config.py |

## 前端界面说明

页面采用三栏布局：

- **左侧栏**：会话列表，支持新建游戏、切换会话、删除会话
- **中间区**：聊天交互区，展示 AI 与用户的对话，支持加载动画
- **右侧栏**：游戏简介，介绍核心玩法、特色功能和适合人群
