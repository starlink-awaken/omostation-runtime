"""Tests for scheduler workspace root resolution (no fixed checkout depth)."""

from pathlib import Path

from runtime import scheduler


def test_env_workspace_root_takes_precedence(monkeypatch, tmp_path):
    monkeypatch.setenv("WORKSPACE_ROOT", str(tmp_path / "ws"))
    monkeypatch.delenv("WORKSPACE", raising=False)
    monkeypatch.delenv("OMO_STATE_FILE", raising=False)
    assert scheduler._resolve_workspace_root() == tmp_path / "ws"


def test_omo_state_file_env_derives_workspace(monkeypatch, tmp_path):
    monkeypatch.delenv("WORKSPACE_ROOT", raising=False)
    monkeypatch.delenv("WORKSPACE", raising=False)
    state_file = tmp_path / "ws" / ".omo" / "state" / "system_health.yaml"
    monkeypatch.setenv("OMO_STATE_FILE", str(state_file))
    assert scheduler._resolve_workspace_root() == (tmp_path / "ws").resolve()


def test_walk_up_finds_workspace_at_noncanonical_depth(monkeypatch, tmp_path):
    monkeypatch.delenv("WORKSPACE_ROOT", raising=False)
    monkeypatch.delenv("WORKSPACE", raising=False)
    monkeypatch.delenv("OMO_STATE_FILE", raising=False)
    ws = tmp_path / "nested" / "ws"
    (ws / "projects" / "omo").mkdir(parents=True)
    (ws / ".gitmodules").write_text("")
    fake_file = ws / "a" / "b" / "src" / "runtime" / "scheduler.py"
    fake_file.parent.mkdir(parents=True)
    fake_file.write_text("")
    monkeypatch.setattr(scheduler, "__file__", str(fake_file))
    assert scheduler._resolve_workspace_root() == ws.resolve()


def test_standalone_checkout_never_returns_filesystem_root(monkeypatch, tmp_path):
    monkeypatch.delenv("WORKSPACE_ROOT", raising=False)
    monkeypatch.delenv("WORKSPACE", raising=False)
    monkeypatch.delenv("OMO_STATE_FILE", raising=False)
    fake_home = tmp_path / "home"
    (fake_home / "Workspace").mkdir(parents=True)
    monkeypatch.setattr(Path, "home", classmethod(lambda cls: fake_home))
    fake_file = tmp_path / "deep" / "standalone" / "src" / "runtime" / "scheduler.py"
    fake_file.parent.mkdir(parents=True)
    fake_file.write_text("")
    monkeypatch.setattr(scheduler, "__file__", str(fake_file))
    assert scheduler._resolve_workspace_root() == fake_home / "Workspace"


def test_entropy_gc_skips_missing_omo_dir(monkeypatch, tmp_path, capsys):
    missing_omo = tmp_path / "no-omo"
    monkeypatch.setattr(scheduler, "_workspace_root", missing_omo)
    called = []
    monkeypatch.setattr(scheduler, "archive_resolved_debt_items", lambda *a, **k: called.append(a))
    scheduler.MatrixScheduler().run_entropy_gc()
    assert called == []
