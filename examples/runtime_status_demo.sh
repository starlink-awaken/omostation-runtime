#!/usr/bin/env bash
# Runtime 状态面演示。
# 运行：cd omostation-runtime && uv run bash examples/runtime_status_demo.sh
set -euo pipefail

echo "== 1. 系统概览 =="
uv run runtime status || true

echo
echo "== 2. 服务注册表 =="
uv run runtime matrix || true

echo
echo "== 3. 健康扫描 =="
uv run runtime health || true
