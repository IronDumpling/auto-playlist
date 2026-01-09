# 项目名称：Auto Playlist - MVP 需求文档 (PRD)

| 文档版本 | V0.1 |
| --- | --- |
| **产品形态** | Chrome Extension (Side Panel) + Python Backend |
| **核心平台** | Spotify Only (MVP阶段) |
| **目标用户** | 对推荐算法不满意、有特定场景听歌需求、希望深度挖掘自己曲库的 Spotify 重度用户。 |

---

## 1. Product Overview

**Auto Playlist** 是一个驻留在 Chrome 浏览器侧边栏的 AI 智能体。它通过连接用户的 Spotify 账户，深度读取用户的听歌历史与红心歌曲，结合用户输入的自然语言指令（场景、心情、时长），生成一份具有**起承转合（Flow）**、**精准时长控制**的歌单，并一键回写至用户账户。

### 核心价值主张 (Value Proposition)

1. **精准控制**：不仅仅是"推荐歌曲"，而是精确到"45分钟专注工作，BPM 由低到高"。
2. **库存激活**：挖掘用户"喜欢过但很久没听"的歌曲，解决算法总是推荐重复歌曲的问题。
3. **伴随体验**：在浏览器侧边栏即用即走，无需切换 App。

---

## 2. User Flow

1. **激活**：用户点击 Chrome 插件图标，侧边栏 (Side Panel) 打开。
2. **授权**：点击 "Connect with Spotify"，弹出 OAuth 窗口，授权成功后返回。
3. **交互**：用户输入指令（例："我要写代码，40分钟，不要有人声，节奏轻快"）。
4. **生成**：
* UI 显示"思考中...正在分析你的曲库..."。
* Agent 呈现生成的歌单列表（包含歌名、歌手、BPM、能量值）。


5. **确认与修改**：用户可以删除列表中的某首歌，或要求"换一首"。
6. **执行**：用户点击 "Save to Spotify"。
7. **反馈**：提示保存成功，提供跳转链接或直接在插件内嵌入 Mini Player 播放。

---

## 3. Functional Requirements

### 3.1 Auth

* **[P0] Spotify OAuth 2.0 登录：**
* 支持 `Authorization Code Flow`。
* 需要申请的 Scope：
* `user-read-private` / `user-read-email` (基础信息)
* `user-library-read` (读取红心歌曲)
* `user-top-read` (读取常听歌曲)
* `playlist-modify-public` / `playlist-modify-private` (创建/写入歌单)

* **[P0] Token 管理：** 后端需安全处理 Access Token 和 Refresh Token，确保 Session 持久化（用户不用每次打开都登录）。

### 3.2 RAG Context

* **[P0] 基础特征提取：**
* 获取用户 `Top Tracks` (Short/Medium/Long term)。
* 随机获取用户 `Saved Tracks` (最近的 + 随机历史库存，共约 50-100 首)。


* **[P1] 音频特征分析 (Audio Features)：**
* 针对提取出的歌曲，调用 `Get Tracks' Audio Features` 接口。
* 关键字段：`tempo` (BPM), `energy`, `valence` (情绪), `instrumentalness` (纯音乐程度)。

### 3.3 AI Logic Brain

* **[P0] 意图识别与编排：**
* LLM 接收：用户 Prompt + 歌曲候选池 (JSON格式)。
* LLM 输出：精选后的歌曲 ID 列表 (JSON格式)。
* *逻辑要求：* 必须优先从候选池选择，若不足可推荐新歌；必须严格遵守总时长限制（误差范围 ±2分钟）。



### 3.4 Chrome Side Panel User Interface

* **[P0] 聊天式输入框：** 类似 ChatGPT 的界面。
* **[P0] 歌单预览卡片 (Playlist Card)：**
* 显示歌单名称（AI 自动生成，如 "Deep Focus Coding"）。
* 列表展示：封面图、歌名、歌手、单曲时长。
* 统计信息：总时长、平均 BPM。


* **[P0] 操作按钮：**
* `Regenerate` (不满意，重写)。
* `Create Playlist` (确认写入)。

### 3.5 Input and Output

* **[P0] 创建歌单：** 在 Spotify 账户中新建歌单。
* **[P0] 填充歌曲：** 批量将 Track URIs 填入歌单。
* **[P1] 嵌入播放器：** 利用 Spotify IFrame Widget 在侧边栏直接展示生成的歌单。

---

## 4. Technical Stack

### 4.1 Frontend: Chrome Extension

* **Framework：** **Plasmo** (React + TypeScript)。
* **UI Toolkit：** Shadcn/ui 或 TailwindCSS (快速构建现代化界面)。
* **状态管理：** React Context 或 Zustand。

### 4.2 Backend: Serverless API

* **Framework：** **FastAPI (Python)**。
* **Deployment：** Vercel (推荐，免费且支持 Python Serverless) 或 AWS Lambda。
* **Database：** **Redis** (Upstash) 用于缓存 Token 和临时的 User Context，速度快。

### 4.3 AI Model

* **Model：** OpenAI **GPT-4o** (成本低，速度快，处理 JSON 能力强) 或 Claude 3.5 Haiku。

---

## 5. Analytics

* **生成成功率：** 用户点击 "Create" / 总生成次数。
* **耗时监控：** 从发送指令到展示列表需要多少秒。
* **Token 消耗：** 每次请求花费的 Token 量（用于成本计算）。

---

## 6. Future Features

* Apple Music 集成 (等待 V2.0)。
* 跨平台迁移 (等待 V2.0)。
* 多人协作歌单。
* 歌词分析功能。

---

## 7. Risks

| 风险点 | 描述 | 对策 |
| --- | --- | --- |
| **API Rate Limit** | 用户请求过多导致 Spotify 接口报错 | 后端增加队列机制和重试机制；前端增加 Loading 动画。 |
| **LLM 幻觉** | 推荐了不存在的歌曲 ID | 增加一步校验逻辑：如果 LLM 推荐了非库内歌曲，需调用 Search API 验证 URI 是否有效。 |
| **成本控制** | LLM 调用成本过高 | 限制单次处理的候选歌曲数量（例如最多分析 50 首歌）；使用 Mini 模型。 |
