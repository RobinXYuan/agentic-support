# TeamFlow AI Support Agent

TeamFlow 智能客服助手 MVP —— 基于 LangChain ReAct Agent 的 AI 客服系统，支持知识库检索、订单/工单查询和人工转接。

## 技术栈

| 层 | 技术 |
|---|------|
| 后端 | Python 3.11+ / FastAPI / LangChain ReAct Agent |
| 前端 | React 18 + TypeScript + Tailwind CSS / Vite |
| 流式传输 | SSE (Server-Sent Events) via `agent.astream_events()` |
| 知识库 | JSON 文件 + jieba 分词关键词搜索（无向量数据库） |
| LLM | DeepSeek Chat API |

## 项目结构

```
agentic-support/
├── backend/                # Python FastAPI 后端
│   ├── app/
│   │   ├── main.py         # 入口
│   │   ├── config.py       # 全局配置
│   │   ├── routers/        # API 路由 (chat, admin)
│   │   ├── services/       # Agent 服务 & 知识库服务
│   │   ├── tools/          # LangChain 工具 (搜索/订单/工单/转接)
│   │   ├── models/         # Pydantic 数据模型
│   │   └── mock/           # Mock 数据 (订单/工单)
│   ├── data/               # 运行时数据
│   │   ├── kb/             # 知识库 JSON 文件
│   │   └── config/         # Agent 配置
│   └── requirements.txt
├── frontend/               # React + Vite 前端
│   ├── src/
│   │   ├── pages/          # ChatPage, AdminPage
│   │   ├── components/     # ChatWindow, MessageBubble 等
│   │   ├── hooks/          # useChat SSE hook
│   │   └── services/       # API 调用
│   └── package.json
└── docs/                   # 文档 & 计划
```

## 环境要求

- Python 3.11+
- Node.js 18+
- [DeepSeek API Key](https://platform.deepseek.com/)

## 部署方式

### 1. 克隆项目

```bash
git clone <repo-url>
cd agentic-support
```

### 2. 配置环境变量

```bash
export DEEPSEEK_API_KEY="your-deepseek-api-key"
```

可选环境变量：

| 变量 | 默认值 | 说明 |
|------|--------|------|
| `DEEPSEEK_API_KEY` | — | **必填**，DeepSeek API 密钥 |
| `DEEPSEEK_MODEL` | `deepseek-chat` | 模型名称 |
| `DEEPSEEK_BASE_URL` | `https://api.deepseek.com/v1` | API 地址 |
| `ADMIN_USERNAME` | `admin` | 后台管理用户名 |
| `ADMIN_PASSWORD` | `teamflow2026` | 后台管理密码 |

### 3. 后端部署

```bash
cd backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### 4. 前端部署（开发环境）

```bash
cd frontend
npm install
npm run dev
```

生产环境构建：

```bash
cd frontend
npm run build
# 静态文件输出到 dist/，可部署至 Nginx / CDN
```

## 启动方式

```bash
# 终端 1 — 启动后端 (端口 8000)
cd backend && uvicorn app.main:app --reload --port 8000

# 终端 2 — 启动前端 (端口 5173，自动代理 API 到后端)
cd frontend && npm run dev
```

启动后访问：
- **Chat 页面**: http://localhost:5173/
- **Admin 后台**: http://localhost:5173/admin

前端开发服务器已配置代理，`/api/*` 请求自动转发至后端 `http://localhost:8000`。

## 默认密码

**Admin 后台登录凭据：**

| 项目 | 值 |
|------|-----|
| 用户名 | `admin` |
| 密码 | `teamflow2026` |

> 可通过环境变量 `ADMIN_USERNAME` / `ADMIN_PASSWORD` 自定义。后台使用 HTTP Basic Auth 认证。

## API 端点

| 方法 | 路径 | 说明 | 认证 |
|------|------|------|------|
| `POST` | `/api/chat` | 发送消息，SSE 流式响应 | — |
| `GET` | `/api/admin/config` | 获取 Agent 配置 | Basic Auth |
| `PUT` | `/api/admin/config` | 更新 Agent 配置 | Basic Auth |
| `GET` | `/api/admin/kb` | 获取知识库列表 | Basic Auth |
| `POST` | `/api/admin/kb` | 新增知识库条目 | Basic Auth |
| `PUT` | `/api/admin/kb/{id}` | 更新知识库条目 | Basic Auth |
| `DELETE` | `/api/admin/kb/{id}` | 删除知识库条目 | Basic Auth |

## Agent 功能

- **知识库检索** — 基于 jieba 分词的关键词搜索，返回 FAQ 内容
- **订单查询** — 根据订单号查询 Mock 订单状态
- **工单查询** — 根据工单号查询 Mock 工单进度
- **人工转接** — 检测敏感操作/用户情绪，自动创建工单并转接人工
- **会话记忆** — 会话内上下文保持（重启后丢失）
- **流式输出** — SSE 逐 token 推送，打字机效果

## MVP 设计决策

- **无数据库**：所有数据以 JSON 文件存储于 `backend/data/`
- **无向量数据库**：关键词匹配搜索，不依赖 Embedding
- **无 MCP Server**：Tool Calling 使用 LangChain 内置 `BaseTool`
- **会话级记忆**：LangGraph `InMemorySaver`，不跨会话/重启持久化
- **Mock 数据**：订单、工单均为本地 Mock，无外部 API 集成

## 截图

### 对话界面

![对话界面](docs/images/对话.png)

### Admin — Agent 配置

![Agent配置](docs/images/Admin-Agent配置.png)

### Admin — 知识库配置

![知识库配置](docs/images/Admin-知识库配置.png)
