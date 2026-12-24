#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math

import pytest

from tasks.common.models import Route, RouteCollection, format_routes


def test_route() -> None:
    route = Route(" Лес ", 12.5, " Средняя ")

    assert route.name == "Лес"
    assert route.distance == 12.5
    assert route.difficulty == "Средняя"


@pytest.mark.parametrize("name", ["", "   "])
def test_invalid_name(name: str) -> None:
    with pytest.raises(ValueError):
        Route(name, 10, "Лёгкая")


@pytest.mark.parametrize("distance", [0, -1, math.inf, math.nan])
def test_invalid_distance(distance: float) -> None:
    with pytest.raises(ValueError):
        Route("Лес", distance, "Лёгкая")


def test_invalid_difficulty() -> None:
    with pytest.raises(ValueError):
        Route("Лес", 10, "")


def test_collection_filter() -> None:
    collection = RouteCollection()
    collection.add(Route("Первый", 10, "Лёгкая"))
    collection.add(Route("Второй", 15, "Средняя"))

    assert [route.name for route in collection.longer_than(10)] == ["Второй"]
    assert len(collection.all()) == 2


def test_invalid_filter_distance() -> None:
    with pytest.raises(ValueError):
        RouteCollection().longer_than(-1)


def test_format_empty() -> None:
    assert format_routes([]) == "Маршруты не найдены."