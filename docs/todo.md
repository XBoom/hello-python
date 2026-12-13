# 待深入问题

学习 / 读代码 / 改框架时遇到「暂时跳过、之后要深入」的问题，先记到这里，不要散落在聊天或临时笔记里。

## 怎么用

1. **先记再查**：卡住但不阻塞当前主线时，追加一条，继续往前做。
2. **一条一事**：标题写清「对象 + 疑问」，附上下文与来源路径。
3. **状态**：`- [ ]` 待深入 · `- [x]` 已搞清（可在条下补一句结论或链到 `learn/` / `blog/`）。
4. **只增不改别人的条目意图**：可补上下文 / 改勾选，不要删历史；作废的条目标 `- [~]` 并写原因。

条目模板：

```markdown
- [ ] 简短疑问（对象）
  - 上下文：在哪看到的、为什么当时没深挖
  - 来源：`path/to/file` 或章节名
  - 期望产出：搞清原理 / 写进 learn / 改代码约定（可选）
```

---

## 开放

- [ ] `from __future__ import annotations` 是干什么的（来自 `lessons/01_core_habits.py`）
  - 上下文：类型标注延迟求值 / 前向引用；本项目 Python 3.12，很多场景已不强制，但库代码里仍常见
  - 来源：Python 学习课 01
  - 期望产出：搞清原理，必要时补 `learn/01-python/` 或 `blog/`

- [ ] 是否要扩展日志：写文件 / 按大小轮转 / JSON 结构化（相对当前十二要素只打 stdout）
  - 上下文：现有只支持 `LOG_LEVEL` + `StreamHandler(stdout)`；本地想看文件或限大小时需另设计
  - 来源：`app/core/logging.py`、`docs/logging.md`
  - 期望产出：选型（继续 stdout-only vs `RotatingFileHandler`）并改配置项

- [ ] `str | None` 与 `Optional[str]`（常口语称 Option）的区别
  - 上下文：读类型标注时两种写法并存，想弄清语义是否等价、本仓库该用哪一种
  - 来源：`learn/01-python/`、代码里的类型注解
  - 期望产出：搞清等价关系 / PEP 604 vs `typing.Optional`，必要时写进 `learn/01-python/`

- [ ] 类型注释是什么、泛型是什么
  - 上下文：读 `learn/01-python` 与仓库注解时，对「类型注释」和「泛型」（如 `list[str]`、`TypeVar`、`BaseRepository[T]`）还缺系统概念
  - 来源：`learn/01-python/`、`app/repositories/base.py`、PEP 484 / 585
  - 期望产出：搞清定义与本仓库用法，必要时补 `learn/01-python/`

- [ ] OpenAPI 是什么
  - 上下文：FastAPI 自动生成 `/openapi.json`、`/docs`（Swagger UI），想弄清规范本身与本项目怎么用
  - 来源：`app/main.py`、`learn/03-fastapi/`、`docs/api.md`
  - 期望产出：搞清 OpenAPI 与 Swagger 关系，必要时补 `learn/` 或 `docs/api.md`

- [ ] Uvicorn 是什么
  - 上下文：启动命令用 uvicorn 跑 FastAPI，想弄清它与 ASGI / FastAPI 的关系
  - 来源：`Makefile`、`learn/02-asgi-uvicorn/`、`docker-compose.yml`
  - 期望产出：搞清 Uvicorn 角色与常用参数，对照 `learn/02-asgi-uvicorn/`

- [ ] Python 中的异步、线程、协程分别是什么
  - 上下文：本仓库 FastAPI / SQLAlchemy 大量 `async`/`await`，想分清异步、线程、协程三者概念与适用场景
  - 来源：`learn/01-python/`、`learn/02-asgi-uvicorn/`、`app/` 异步调用链
  - 期望产出：搞清三者关系（含 GIL / event loop），必要时补 `learn/`

---

## 已搞清

- [x] `main.py` 是否缺环境变量读取？
  - 结论：不缺。现按 `APP_ENV` 读 `.env.$APP_ENV` → `.env` → 进程环境变量；`main.py` 只消费 `settings`。

- [x] 异常处理 / 路由是否应抽出？
  - 结论：已抽到 `exception_handlers.register_*`、`middleware.register_*`、`api.router.register_*`；`create_app` 只组装。
