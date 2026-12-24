#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Разработать консольное приложение на Python для управления коллекцией
# туристических маршрутов. Использовать датаклассы для маршрута и контейнера.
# Маршрут содержит название, расстояние и сложность. Реализовать добавление,
# вывод, выбор маршрутов длиннее заданного расстояния, загрузку и сохранение
# данных в XML. Интерфейс построить с помощью argparse, используя подкоманды,
# параметры через флаги, обработку ошибок и вывод справки.

import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from tasks.common.models import Route, format_routes
from tasks.common.storage import XmlStorage


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Учёт туристических маршрутов")
    parser.add_argument(
        "--file",
        type=Path,
        default=Path("routes.xml"),
        help="Файл рабочей коллекции",
    )

    commands = parser.add_subparsers(dest="command", required=True)

    add_parser = commands.add_parser("add", help="Добавить маршрут")
    add_parser.add_argument("--name", required=True, help="Название маршрута")
    add_parser.add_argument(
        "--distance",
        type=float,
        required=True,
        help="Расстояние маршрута",
    )
    add_parser.add_argument("--difficulty", required=True, help="Сложность")

    commands.add_parser("list", help="Вывести все маршруты")

    filter_parser = commands.add_parser("filter", help="Выбрать длинные маршруты")
    filter_parser.add_argument(
        "--distance",
        type=float,
        required=True,
        help="Минимальное расстояние",
    )

    load_parser = commands.add_parser("load", help="Загрузить коллекцию")
    load_parser.add_argument("--path", type=Path, required=True, help="Файл XML")

    save_parser = commands.add_parser("save", help="Сохранить копию коллекции")
    save_parser.add_argument("--path", type=Path, required=True, help="Файл XML")

    return parser


def main() -> None:
    parser = create_parser()
    args = parser.parse_args()
    storage = XmlStorage(args.file)

    try:
        if args.command == "load":
            collection = XmlStorage(args.path).load()
            storage.save(collection)
            print("Коллекция загружена.")
            return

        collection = storage.load_or_empty()

        if args.command == "add":
            collection.add(Route(args.name, args.distance, args.difficulty))
            storage.save(collection)
            print("Маршрут добавлен.")
        elif args.command == "list":
            print(format_routes(collection.all()))
        elif args.command == "filter":
            print(format_routes(collection.longer_than(args.distance)))
        elif args.command == "save":
            XmlStorage(args.path).save(collection)
            print("Коллекция сохранена.")
    except (OSError, ValueError, ET.ParseError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        raise SystemExit(1) from error


if __name__ == "__main__":
    main()