#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math
from dataclasses import dataclass, field


@dataclass
class Route:
    name: str
    distance: float
    difficulty: str

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Название маршрута не должно быть пустым.")

        if not isinstance(self.difficulty, str) or not self.difficulty.strip():
            raise ValueError("Сложность маршрута не должна быть пустой.")

        if (
            isinstance(self.distance, bool)
            or not isinstance(self.distance, (int, float))
            or not math.isfinite(self.distance)
            or self.distance <= 0
        ):
            raise ValueError("Расстояние должно быть положительным числом.")

        self.name = self.name.strip()
        self.difficulty = self.difficulty.strip()
        self.distance = float(self.distance)


@dataclass
class RouteCollection:
    routes: list[Route] = field(default_factory=list)

    def add(self, route: Route) -> None:
        self.routes.append(route)

    def all(self) -> list[Route]:
        return self.routes.copy()

    def longer_than(self, distance: float) -> list[Route]:
        if not math.isfinite(distance) or distance < 0:
            raise ValueError("Расстояние должно быть неотрицательным числом.")

        return [route for route in self.routes if route.distance > distance]


def format_routes(routes: list[Route]) -> str:
    if not routes:
        return "Маршруты не найдены."

    return "\n".join(
        f"Название: {route.name}; расстояние: {route.distance:g}; "
        f"сложность: {route.difficulty}"
        for route in routes
    )