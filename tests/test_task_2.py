#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from pathlib import Path

from click.testing import CliRunner

from tasks.task_2.main import cli


def test_add_list_filter_and_copy(tmp_path: Path) -> None:
    runner = CliRunner()
    working = str(tmp_path / "routes.xml")
    copy = str(tmp_path / "copy.xml")

    added = runner.invoke(
        cli,
        [
            "--file",
            working,
            "add",
            "--name",
            "Горы",
            "--distance",
            "20",
            "--difficulty",
            "Сложная",
        ],
    )
    assert added.exit_code == 0

    listed = runner.invoke(cli, ["--file", working, "list"])
    assert listed.exit_code == 0
    assert "Горы" in listed.output

    filtered = runner.invoke(
        cli, ["--file", working, "filter", "--distance", "20"]
    )
    assert filtered.exit_code == 0
    assert "Горы" not in filtered.output

    saved = runner.invoke(cli, ["--file", working, "save", "--path", copy])
    assert saved.exit_code == 0

    loaded = runner.invoke(cli, ["--file", working, "load", "--path", copy])
    assert loaded.exit_code == 0


def test_invalid_distance(tmp_path: Path) -> None:
    runner = CliRunner()
    result = runner.invoke(
        cli,
        [
            "--file",
            str(tmp_path / "routes.xml"),
            "add",
            "--name",
            "Горы",
            "--distance",
            "-1",
            "--difficulty",
            "Сложная",
        ],
    )

    assert result.exit_code != 0