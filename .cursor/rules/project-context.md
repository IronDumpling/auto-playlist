# 项目上下文与架构

## 项目概述

Auto Playlist 是一个 Chrome Extension (Side Panel) + Python Backend 项目，用于通过 AI 生成个性化的 Spotify 歌单。

## 技术栈

### Frontend (Extension)
- **框架**: Plasmo (React + TypeScript)
- **UI**: TailwindCSS
- **状态管理**: React Hooks / Context
- **API 客户端**: `src/lib/api-client.ts` - 统一封装后端 API 调用

### Backend
- **框架**: FastAPI (Python 3.11+)
- **依赖管理**: Poetry
- **数据库**: Redis (异步连接池)
- **配置管理**: Pydantic Settings (`app/core/config.py`)

## 项目结构

```
extension/
  src/
    components/    # 纯 UI 组件
    hooks/        # 业务逻辑 Hooks
    lib/          # API 客户端和工具函数
    types/        # TypeScript 类型定义

backend/
  app/
    core/         # 核心配置和数据库连接
    models/       # Pydantic Schemas
    routers/      # API 路由
    services/     # 业务逻辑服务层
```

## 关键约定

1. **Extension**: 使用 Hooks 封装业务逻辑，组件保持纯 UI
2. **Backend**: 使用 Pydantic 进行数据验证，服务层处理复杂逻辑
3. **API 通信**: Extension 通过 `api-client.ts` 统一调用后端 API
4. **环境变量**: Backend 使用 `.env`，Extension 使用 `.env.local`
