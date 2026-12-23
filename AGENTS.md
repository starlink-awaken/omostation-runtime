---
type: ssot
owner: governance-team
last_updated: 2026-09-03
last-reviewed: 2026-12-23

lifecycle: entry
status: active
---

# AGENTS.md — runtime

> Scope: project-local developer guide for `runtime`.
> Workspace rules live in [`https://github.com/starlink-awaken/omostation/blob/main/AGENTS.md`](https://github.com/starlink-awaken/omostation/blob/main/AGENTS.md); project metadata lives in [`https://github.com/starlink-awaken/omostation/blob/main/docs/project-registry.yaml`](https://github.com/starlink-awaken/omostation/blob/main/docs/project-registry.yaml).

## Role

- Layer: L1
- Stack: Python / uv / pytest
- Responsibility: 服务生命周期、调度、健康监控与 KEI 沙箱

Do not copy volatile facts such as test counts, tool counts, service counts, ports, or current health into this file.

## Before Editing

1. Read this file and [`CLAUDE.md`](CLAUDE.md) when it exists.
2. Check `git status --short` inside this project and at the workspace root.
3. Read the specific source or tests you are about to change.
4. Prefer project-local commands and targeted tests.

## Commands

    ```bash
    uv sync
uv run pytest "tests/" -q
make fmt
make sync-state
    ```

## Key Files

- `src/runtime/matrix.py`
- `src/runtime/scheduler.py`
- `src/runtime/kei.py`
- `src/runtime/cron_service/`
- `src/runtime/mcp_server.py`

## Gotchas

- Dependabot 语言依赖分组仅含 minor/patch（`update-types`），跨大版本单独开 PR；`groups` 配 `patterns: ["*"]` 会绕过 `ignore` 的 semver-major 限制。

- `运行状态和健康事实写入 OMO/SSOT，不在 README 维护快照。`
- 端口和 daemon 暴露面以协议注册表为准。
- `uv.lock` 已入库跟踪（勿重新加入 `.gitignore`）；本地 `uv lock` 更新后直接提交锁文件。

## Verification

- Documentation-only changes: run `uv run --with "pyyaml" python "https://github.com/starlink-awaken/omostation/blob/main/bin/ssot/doc-ssot-lint.py" --json` from this project or from the workspace root.
- Code changes: run the narrowest relevant project test first, then broaden if shared contracts changed.
- Cross-layer behavior: verify the caller and the callee, not just the touched module.

## SSOT Pointers

- Workspace architecture: [`https://github.com/starlink-awaken/omostation/blob/main/ARCHITECTURE.md`](https://github.com/starlink-awaken/omostation/blob/main/ARCHITECTURE.md)
- Layer index: [`https://github.com/starlink-awaken/omostation/blob/main/LAYER-INDEX.md`](https://github.com/starlink-awaken/omostation/blob/main/LAYER-INDEX.md)
- Project metadata: [`https://github.com/starlink-awaken/omostation/blob/main/docs/project-registry.yaml`](https://github.com/starlink-awaken/omostation/blob/main/docs/project-registry.yaml)
- Runtime state: [`https://github.com/starlink-awaken/omostation/blob/main/.omo/state/system.yaml`](https://github.com/starlink-awaken/omostation/blob/main/.omo/state/system.yaml)（运行态文件，未入库；按需用 `bin/gac/materialize-system-state.py` 物化）
