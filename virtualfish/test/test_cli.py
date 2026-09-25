import logging
import subprocess

import pytest

from virtualfish.loader import cli


def test_check_fish_version_forces_c_locale(monkeypatch):
    """fish --version is localized; force LANG=C so the English regex matches (#256)."""
    seen = {}

    def fake_check_output(cmd, env=None, **kwargs):
        seen["cmd"] = cmd
        seen["env"] = env
        return b"fish, version 3.7.1\n"

    monkeypatch.setattr(subprocess, "check_output", fake_check_output)
    cli.check_fish_version()
    assert seen["cmd"] == ["fish", "--version"]
    assert seen["env"] is not None
    assert seen["env"]["LANG"] == "C"


def test_check_fish_version_ignores_unparseable_output(monkeypatch):
    """Unparseable fish --version must not raise AttributeError (#256)."""

    def fake_check_output(cmd, env=None, **kwargs):
        return b"fish, wersja 3.7.1\n"

    monkeypatch.setattr(subprocess, "check_output", fake_check_output)
    cli.check_fish_version()  # must not raise


def test_check_fish_version_warns_on_old_fish(monkeypatch, caplog):
    def fake_check_output(cmd, env=None, **kwargs):
        return b"fish, version 3.0.0\n"

    monkeypatch.setattr(subprocess, "check_output", fake_check_output)
    with caplog.at_level(logging.WARNING):
        cli.check_fish_version()
    assert any("requires Fish" in r.message for r in caplog.records)
