
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Для коллекции туристических маршрутов реализовать интерфейс командной
# строки с использованием пакета click. Маршрут содержит название,
# расстояние и сложность. Приложение должно поддерживать добавление и вывод
# маршрутов, выбор маршрутов длиннее заданного расстояния, загрузку и
# сохранение XML. Использовать общие датаклассы и хранилище.

import xml.etree.ElementTree as ET
from pathlib import Path

import click

from tasks.common.models import Route, format_routes
from tasks.common.storage import XmlStorage


@click.group()
@click.option(
    "--file",
    "file_path",
    type=click.Path(path_type=Path),
    default=Path("routes.xml"),
    show_default=True,
    help="Файл рабочей коллекции.",
)
@click.pass_context
def cli(ctx: click.Context, file_path: Path) -> None:
    """Учёт туристических маршрутов."""
    ctx.obj = XmlStorage(file_path)


@cli.command()
@click.option("--name", required=True, help="Название маршрута.")
@click.option("--distance", type=float, required=True, help="Расстояние маршрута.")
@click.option("--difficulty", required=True, help="Сложность.")
@click.pass_obj
def add(storage: XmlStorage, name: str, distance: float, difficulty: str) -> None:
    """Добавить маршрут."""
    try:
        collection = storage.load_or_empty()
        collection.add(Route(name, distance, difficulty))
        storage.save(collection)
    except (OSError, ValueError, ET.ParseError) as error:
        raise click.ClickException(str(error)) from error

    click.echo("Маршрут добавлен.")


@cli.command(name="list")
@click.pass_obj
def list_routes(storage: XmlStorage) -> None:
    """Вывести все маршруты."""
    try:
        collection = storage.load_or_empty()
        click.echo(format_routes(collection.all()))
    except (OSError, ValueError, ET.ParseError) as error:
        raise click.ClickException(str(error)) from error


@cli.command(name="filter")
@click.option("--distance", type=float, required=True, help="Минимальное расстояние.")
@click.pass_obj
def filter_routes(storage: XmlStorage, distance: float) -> None:
    """Выбрать маршруты длиннее заданного расстояния."""
    try:
        collection = storage.load_or_empty()
        click.echo(format_routes(collection.longer_than(distance)))
    except (OSError, ValueError, ET.ParseError) as error:
        raise click.ClickException(str(error)) from error


@cli.command()
@click.option("--path", type=click.Path(path_type=Path), required=True, help="Файл XML.")
@click.pass_obj
def load(storage: XmlStorage, path: Path) -> None:
    """Загрузить коллекцию в рабочий файл."""
    try:
        collection = XmlStorage(path).load()
        storage.save(collection)
    except (OSError, ValueError, ET.ParseError) as error:
        raise click.ClickException(str(error)) from error

    click.echo("Коллекция загружена.")


@cli.command()
@click.option("--path", type=click.Path(path_type=Path), required=True, help="Файл XML.")
@click.pass_obj
def save(storage: XmlStorage, path: Path) -> None:
    """Сохранить копию коллекции."""
    try:
        collection = storage.load_or_empty()
        XmlStorage(path).save(collection)
    except (OSError, ValueError, ET.ParseError) as error:
        raise click.ClickException(str(error)) from error

    click.echo("Коллекция сохранена.")


if __name__ == "__main__":
    cli()