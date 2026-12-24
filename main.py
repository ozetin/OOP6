from zadaniya.zadanie_1 import Device, Shop
from zadaniya.zadanie_2 import Map


def zadanie_1() -> None:
    print("Задание 1")
    shop = Shop()
    shop.add(Device("Galaxy A55", "Samsung", 35000))
    shop.add(Device("iPhone 15", "Apple", 65000))
    shop.add(Device("Galaxy S24", "Samsung", 70000))

    manufacturer = "Samsung"
    print(f"Устройства производителя {manufacturer}:")
    for device in shop.filter_manufacturer(manufacturer):
        print(f"{device.model}, {device.manufacturer}, {device.price} руб.")


def zadanie_2() -> None:
    print("\nЗадание 2")
    slovar: Map[str, int] = Map({"один": 1, "два": 2, "три": 3})
    new_slovar = slovar.transform(str)

    print("Исходный словарь:", slovar.data)
    print("Преобразованный словарь:", new_slovar.data)


if __name__ == "__main__":
    zadanie_1()
    zadanie_2()
