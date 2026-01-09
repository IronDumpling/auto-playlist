# 开发工作流

## 开发环境

- **本地开发**: 使用 Docker Compose 启动 Redis 和 Backend
- **Extension 开发**: `npm run dev` 启动 Plasmo 开发服务器
- **Backend 开发**: `poetry run uvicorn app.main:app --reload`

## 关键业务逻辑

### Spotify OAuth 流程
- 使用 Authorization Code Flow
- Token 存储在 Redis，支持自动刷新
- Session 持久化，用户无需重复登录

### 歌单生成流程
1. 获取用户 Top Tracks 和 Saved Tracks (50-100 首)
2. 获取 Audio Features (BPM, energy, valence, instrumentalness)
3. LLM 分析用户 Prompt 和候选歌曲
4. 生成符合时长要求（±2分钟误差）的歌单
5. 验证歌曲 ID，创建 Spotify 歌单

### 数据缓存策略
- 用户曲库数据缓存 24 小时
- Audio Features 缓存避免重复调用
- Token 缓存支持自动刷新

## 测试

- Backend: 使用 pytest，测试文件在 `tests/` 目录
- Extension: 手动测试为主（MVP 阶段）

## 部署

- Backend: Vercel 或 Railway (Serverless)
- Extension: Chrome Web Store
- Redis: Upstash (生产环境)
