---
name: time-injector-installer
description: "一键安装时间注入插件——朋友对 Hermes 说一句话即可完成。零依赖，纯标准库。"
version: "1.0.0"
trigger:
  - "安装时间注入"
  - "安装时间感知"
  - "安装 time-injector"
  - "安装时间戳注入"
---

# time-injector 一键安装

对着 Hermes 说下面任意一句即可安装：

> 帮我安装时间注入插件

安装命令（朋友直接复制发给 Hermes）：

```
从 WeilaiSun/hermes-time-injector 安装时间注入插件到我的 Hermes
```

---

## 安装原理

安装步骤（Hermes 自动执行）：

1. `git clone https://github.com/WeilaiSun/hermes-time-injector.git` 到临时目录
2. 复制 `plugin.yaml` 和 `__init__.py` 到 `$HERMES_HOME/plugins/time-injector/`
3. 在 `config.yaml` 的 `plugins.enabled` 列表中添加 `time-injector`
4. 清理临时文件

**⚠️ 安装后需重启 Hermes 桌面端。**

---

## 功能说明

- **per-API-call 实时时间注入**：每轮 LLM 调用前，在当前用户消息前注入 `[Current time: 2026-07-24 10:05 CST]`
- **零外部依赖**：纯 Python 标准库，不装任何 pip 包
- **不破坏缓存**：注入到 user message 而非 system prompt，KV cache 不受影响
- **时区自适应**：自动跟随系统本地时区（`datetime.now().astimezone()`）
- **异常安全**：获取时间失败时静默跳过，不干扰 agent loop

## 前置条件

- Hermes Agent 已安装
- 无额外依赖（纯标准库）

## 卸载

删除 `$HERMES_HOME/plugins/time-injector/` 目录，在 config.yaml 的 `plugins.enabled` 列表中移除 `time-injector`，重启 Hermes。
