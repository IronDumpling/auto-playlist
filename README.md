# Auto Playlist

AI-powered Spotify playlist generator - Chrome Extension with Python Backend

## 快速开始

### 前置要求

- Node.js 18+ (用于 Extension)
- Python 3.11+ (用于 Backend)
- Poetry (Python 依赖管理)
- Docker & Docker Compose (可选，用于本地 Redis)

### 1. 环境配置

#### Backend 环境变量

复制环境变量模板：
```bash
cd backend
cp env.example .env
```

编辑 `.env` 文件，填入以下信息：
- `SPOTIFY_CLIENT_ID`: Spotify Developer 应用 Client ID
- `SPOTIFY_CLIENT_SECRET`: Spotify Developer 应用 Client Secret
- `OPENAI_API_KEY` 或 `ANTHROPIC_API_KEY`: AI API 密钥
- `REDIS_URL`: Redis 连接 URL（本地开发使用 `redis://localhost:6379/0`）

#### Extension 环境变量（可选）

在 `extension/` 目录创建 `.env.local`：
```env
PLASMO_PUBLIC_API_URL=http://localhost:8000
```

### 2. 安装依赖

#### Backend
```bash
cd backend
poetry install
```

#### Extension
```bash
cd extension
npm install
# 或
yarn install
```

### 3. 启动服务

#### 方式一：使用 Docker Compose（推荐）

在项目根目录运行：
```bash
docker-compose up
```

这将启动：
- Redis (端口 6379)
- Backend API (端口 8000)

#### 方式二：手动启动

##### 启动 Redis
```bash
# 如果使用 Docker
docker run -d -p 6379:6379 redis:7-alpine

# 或使用本地 Redis
redis-server
```

##### 启动 Backend
```bash
cd backend
poetry run uvicorn app.main:app --reload
```

Backend 将在 `http://localhost:8000` 启动

##### 启动 Extension 开发服务器
```bash
cd extension
npm run dev
```

### 4. 加载 Extension 到 Chrome

1. 打开 Chrome，访问 `chrome://extensions/`
2. 启用"开发者模式"
3. 点击"加载已解压的扩展程序"
4. 选择 `extension/build/chrome-mv3-dev` 目录

### 5. 验证安装

#### Backend
访问以下 URL 验证：
- API 文档: http://localhost:8000/docs
- 健康检查: http://localhost:8000/health

#### Extension
点击 Chrome 工具栏中的扩展图标，应该能看到 Side Panel 打开。

## 开发命令

### Backend
```bash
# 运行开发服务器
poetry run uvicorn app.main:app --reload

# 运行测试
poetry run pytest

# 代码格式化
poetry run black .
poetry run ruff check .

# 类型检查
poetry run mypy app
```

### Extension
```bash
# 开发模式
npm run dev

# 构建生产版本
npm run build

# 打包扩展
npm run package
```

## 故障排查

### Backend 无法连接 Redis
- 确保 Redis 服务正在运行
- 检查 `REDIS_URL` 环境变量是否正确
- 如果使用 Docker，确保容器已启动：`docker ps`

### Extension 无法连接 Backend
- 确保 Backend 正在运行
- 检查 `PLASMO_PUBLIC_API_URL` 环境变量
- 检查 Chrome 扩展的权限设置

### 端口冲突
- Backend 默认使用 8000 端口
- Redis 默认使用 6379 端口
- 如果端口被占用，修改 `docker-compose.yml` 或环境变量

## 开发状态

### Phase 1: 基础架构搭建 ✅

已完成项目基础结构搭建：

#### Chrome Extension (Plasmo)
- ✅ 项目初始化（Plasmo + React + TypeScript）
- ✅ Side Panel 配置
- ✅ Tailwind CSS 配置
- ✅ 项目结构（components/, hooks/, lib/, types/）
- ✅ API Client 封装
- ✅ TypeScript 类型定义

#### Python Backend (FastAPI)
- ✅ Poetry 项目初始化
- ✅ FastAPI 应用框架
- ✅ 核心配置模块（Pydantic Settings）
- ✅ Redis 连接池（异步）
- ✅ 项目结构（core/, models/, routers/, services/, tests/）

#### 开发环境
- ✅ Docker Compose 配置（Redis + Backend）
- ✅ Dockerfile
- ✅ 环境变量模板
- ✅ .gitignore 配置

### 下一步：Phase 2 - 认证系统

参考开发计划文档了解详细实现步骤。

## 项目结构

```
auto_playlist/
├── .gitignore
├── docker-compose.yml          # 本地启动 Redis 和 Backend
├── README.md
│
├── extension/                  # Chrome Extension (Plasmo)
│   ├── assets/                 # 图标文件
│   ├── src/
│   │   ├── components/         # 纯 UI 组件 (Button, ChatBubble)
│   │   ├── hooks/              # 业务逻辑 Hooks (useChatStream, useSpotify)
│   │   ├── lib/
│   │   │   ├── api-client.ts   # Axios/Fetch 封装 (指向 Python Backend)
│   │   │   └── utils.ts
│   │   ├── types/              # TS 接口定义
│   │   ├── sidepanel.tsx
│   │   └── popup.tsx
│   ├── package.json
│   └── plasmo.config.ts
│
└── backend/                    # Python Backend (FastAPI)
    ├── app/
    │   ├── core/
    │   │   ├── config.py       # 环境变量加载类
    │   │   └── database.py     # Redis 连接池
    │   ├── models/             # Pydantic Schemas (API 请求/响应结构)
    │   ├── routers/            # API 路由
    │   ├── services/           # 复杂业务逻辑 (LLM, Spotify SDK)
    │   └── main.py
    ├── tests/                  # Pytest 测试
    ├── Dockerfile
    └── pyproject.toml          # 依赖管理 (Poetry)
```

## 相关文档

- 项目需求文档 (PRD): 见 `.cursor/rule` 文件
- Extension 开发文档: `extension/README.md`
- Backend 开发文档: `backend/README.md`
