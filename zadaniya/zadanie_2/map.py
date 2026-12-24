# Задание 2. Вариант 8. Универсальный словарь с преобразователем.
# Создать Map(Generic[K, V]) с внутренним dict[K, V] =
# field(default_factory=dict).
# Добавить метод transform(func: Callable[[V], U]) -> Map[K, U].

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Generic, TypeVar

K = TypeVar("K")
V = TypeVar("V")
U = TypeVar("U")


@dataclass
class Map(Generic[K, V]):
    data: dict[K, V] = field(default_factory=dict)

    def transform(self, func: Callable[[V], U]) -> "Map[K, U]":
        new_data: dict[K, U] = {}
        for key, value in self.data.items():
            new_data[key] = func(value)
        return Map(new_data)
