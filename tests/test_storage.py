#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from tasks.common.models import Route, RouteCollection
from tasks.common.storage import XmlStorage


def test_save_and_load(tmp_path: Path) -> None:
    storage = XmlStorage(tmp_path / "routes.xml")
    collection = RouteCollection([Route("Лес", 12.5, "Средняя")])

    storage.save(collection)
    loaded = storage.load()

    assert loaded.all() == collection.all()


def test_missing_working_file(tmp_path: Path) -> None:
    storage = XmlStorage(tmp_path / "missing.xml")

    assert storage.load_or_empty().all() == []

    with pytest.raises(FileNotFoundError):
        storage.load()


def test_invalid_xml(tmp_path: Path) -> None:
    path = tmp_path / "invalid.xml"
    path.write_text("<routes>", encoding="utf-8")

    with pytest.raises(ET.ParseError):
        XmlStorage(path).load()


def test_missing_field(tmp_path: Path) -> None:
    path = tmp_path / "invalid.xml"
    path.write_text(
        "<routes><route><name>Лес</name><distance>10</distance>"
        "</route></routes>",
        encoding="utf-8",
    )

    with pytest.raises(ValueError):
        XmlStorage(path).load()


def test_invalid_distance(tmp_path: Path) -> None:
    path = tmp_path / "invalid.xml"
    path.write_text(
        "<routes><route><name>Лес</name><distance>abc</distance>"
        "<difficulty>Лёгкая</difficulty></route></routes>",
        encoding="utf-8",
    )

    with pytest.raises(ValueError):
        XmlStorage(path).load()