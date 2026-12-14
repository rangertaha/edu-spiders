"""Tests for the command-line entry points (offline)."""

import subprocess
import sys
from importlib.metadata import version
from pathlib import Path

import pytest

import edu_spiders
from edu_spiders.__main__ import main

PROJECT_ROOT = Path(__file__).resolve().parents[1]

EXPECTED_SPIDERS = {
    "bhcc.mass.edu",
    "bu.edu",
    "emerson.edu",
    "extension.harvard.edu",
    "suffolk.edu",
    "umb.edu",
}


def test_version_matches_metadata():
    assert edu_spiders.__version__ == version("edu-spiders")


def test_scrapy_list_discovers_all_spiders():
    proc = subprocess.run(
        [sys.executable, "-m", "scrapy", "list"],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        timeout=120,
    )

    assert proc.returncode == 0, proc.stderr
    assert set(proc.stdout.split()) == EXPECTED_SPIDERS


def test_edu_spiders_command_works_outside_project(tmp_path):
    # No scrapy.cfg in tmp_path, so the settings must come from the entry point.
    proc = subprocess.run(
        [sys.executable, "-m", "edu_spiders", "list"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=120,
    )

    assert proc.returncode == 0, proc.stderr
    assert set(proc.stdout.split()) == EXPECTED_SPIDERS


def test_main_runs_scrapy_list(monkeypatch, capsys):
    monkeypatch.delenv("SCRAPY_SETTINGS_MODULE", raising=False)

    with pytest.raises(SystemExit) as exc:
        main(["list"])

    assert exc.value.code == 0
    assert set(capsys.readouterr().out.split()) == EXPECTED_SPIDERS
