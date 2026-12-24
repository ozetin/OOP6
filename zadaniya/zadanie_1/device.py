# Задание 1. Вариант 8. Магазин электроники.
# Создать датакласс Device с полями: модель, производитель, цена.
# Отфильтровать и вывести устройства определённого производителя.
# Для хранения устройств создать датакласс-контейнер с default_factory=list.

from dataclasses import dataclass, field


@dataclass
class Device:
    model: str
    manufacturer: str
    price: float


@dataclass
class Shop:
    devices: list[Device] = field(default_factory=list)

    def add(self, device: Device) -> None:
        self.devices.append(device)

    def filter_manufacturer(self, manufacturer: str) -> list[Device]:
        return [
            device for device in self.devices if device.manufacturer == manufacturer
        ]
