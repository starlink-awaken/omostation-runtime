# Runtime 引导与使用手册

> L1 运行时：Matrix / Scheduler / KEI 沙箱，以及服务编排与健康观测。

## 这是什么

Runtime 负责把服务定义跑起来：服务编排、调度矩阵、内核扩展接口（KEI）沙箱、
TaskObject 分发与健康看板。

> 该仓的**独立 `runtime` CLI 已弃用**，日常操作请用 `cockpit`；本仓保留的是
> 运行时能力本身（库与守护进程），供上层入口调用。

## 安装

```bash
uv sync
```

## 快速开始

```bash
# 健康扫描
uv run runtime health

# 系统概览
uv run runtime status

# 服务注册表
uv run runtime matrix

# 服务管理
uv run runtime service list

# 综合看板
uv run runtime dashboard
```

## 命令参考

| 子命令 | 用途 |
|---|---|
| `health` | 健康扫描 |
| `status` | 系统概览 |
| `matrix` | 服务注册表查询 |
| `service` | 服务管理 |
| `protocol` | L0 协议注册表 |
| `dashboard` | 聚合健康看板 |
| `kei` | Kernel Extension Interface（沙箱）管理 |
| `taskobject` | TaskObject v1 信封分发 |
| `mcp` | L3 CLIAdapter（MCP over stdio） |

## 示例

- [`../examples/runtime_status_demo.sh`](../examples/runtime_status_demo.sh)

## 延伸阅读

- [README.md](../README.md) · [docs/ARCHITECTURE.md](ARCHITECTURE.md)
