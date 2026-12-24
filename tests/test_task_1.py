#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import subprocess
import sys
from pathlib import Path


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    environment = os.environ.copy()
    environment["PYTHONIOENCODING"] = "utf-8"

    return subprocess.run(
        [sys.executable, "-m", "tasks.task_1.main", *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=environment,
        check=False,
    )


def test_add_list_filter_and_copy(tmp_path: Path) -> None:
    working = str(tmp_path / "routes.xml")
    copy = str(tmp_path / "copy.xml")

    added = run_cli(
        "--file",
        working,
        "add",
        "--name",
        "Лес",
        "--distance",
        "12",
        "--difficulty",
        "Средняя",
    )
    assert added.returncode == 0

    listed = run_cli("--file", working, "list")
    assert listed.returncode == 0
    assert "Лес" in listed.stdout

    filtered = run_cli("--file", working, "filter", "--distance", "12")
    assert filtered.returncode == 0
    assert "Лес" not in filtered.stdout

    saved = run_cli("--file", working, "save", "--path", copy)
    assert saved.returncode == 0

    loaded = run_cli("--file", working, "load", "--path", copy)
    assert loaded.returncode == 0


def test_invalid_distance(tmp_path: Path) -> None:
    result = run_cli(
        "--file",
        str(tmp_path / "routes.xml"),
        "add",
        "--name",
        "Лес",
        "--distance",
        "-1",
        "--difficulty",
        "Лёгкая",
    )

    assert result.returncode != 0