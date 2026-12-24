#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import xml.etree.ElementTree as ET
from pathlib import Path

from tasks.common.models import Route, RouteCollection


class XmlStorage:
    def __init__(self, path: Path) -> None:
        self.path = path

    def load(self) -> RouteCollection:
        tree = ET.parse(self.path)
        root = tree.getroot()

        if root.tag != "routes":
            raise ValueError("Корневой элемент XML должен называться routes.")

        collection = RouteCollection()

        for element in root:
            if element.tag != "route":
                raise ValueError("Неизвестный элемент в списке маршрутов.")

            children = list(element)
            tags = [child.tag for child in children]

            if sorted(tags) != ["difficulty", "distance", "name"]:
                raise ValueError("У маршрута должны быть name, distance и difficulty.")

            if any(len(child) or child.attrib for child in children):
                raise ValueError("Поля маршрута должны содержать только текст.")

            name = element.findtext("name")
            distance = element.findtext("distance")
            difficulty = element.findtext("difficulty")

            if name is None or distance is None or difficulty is None:
                raise ValueError("Поля маршрута не должны быть пустыми.")

            collection.add(Route(name, float(distance), difficulty))

        return collection

    def load_or_empty(self) -> RouteCollection:
        try:
            return self.load()
        except FileNotFoundError:
            return RouteCollection()

    def save(self, collection: RouteCollection) -> None:
        root = ET.Element("routes")

        for route in collection.all():
            element = ET.SubElement(root, "route")
            ET.SubElement(element, "name").text = route.name
            ET.SubElement(element, "distance").text = str(route.distance)
            ET.SubElement(element, "difficulty").text = route.difficulty

        tree = ET.ElementTree(root)
        ET.indent(tree, space="  ")
        tree.write(self.path, encoding="utf-8", xml_declaration=True)