# time-injector

为 Hermes Agent 注入分钟级精确时间戳——让 AI 感知真实世界的时间。

## 一句话安装

对着 Hermes 说：

> 从 WeilaiSun/hermes-time-injector 安装时间注入插件

## 功能

- **per-API-call 实时时间注入**：每轮 LLM 调用前，在当前用户消息前注入 `[Current time: 2026-07-24 10:05 CST]`
- **零外部依赖**：纯 Python 标准库，无需 pip install
- **不破坏缓存**：注入到 user message 而非 system prompt，KV cache 不受影响
- **时区自适应**：自动跟随系统本地时区

## 原理

利用 Hermes 的 `pre_llm_call` plugin hook（plugins.py L1900-1910），该 hook 原生支持返回 `{"context": "..."}` 注入到当前轮的用户消息中，100% ephemeral（不持久化到 session DB）。

## 卸载

删除 `$HERMES_HOME/plugins/time-injector/` 目录，在 config.yaml 的 `plugins.enabled` 列表中移除 `time-injector`。

## License

MIT
