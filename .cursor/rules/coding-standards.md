# 编码规范

## TypeScript (Extension)

- 使用 TypeScript 严格模式
- 所有 API 接口定义在 `src/types/index.ts`
- 使用函数式组件和 Hooks
- 组件文件使用 PascalCase，工具函数使用 camelCase

## Python (Backend)

- Python 3.11+ 特性（类型注解使用 `|` 而非 `Union`）
- 使用 Pydantic 进行数据验证
- 异步函数使用 `async/await`
- 代码格式化：Black (line-length=100)
- 类型检查：mypy
- 代码检查：ruff

## API 设计

- RESTful 风格
- 使用 Pydantic Schemas 定义请求/响应
- 错误处理：返回标准错误格式
- 版本控制：`/api/v1/` 前缀

## 错误处理

- Extension: 使用 try-catch 和错误边界
- Backend: 使用 FastAPI 的 HTTPException
- 所有错误应提供用户友好的消息
