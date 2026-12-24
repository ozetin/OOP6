from zadaniya.zadanie_1 import Device, Shop


def test_sozdanie_device() -> None:
    device = Device("Galaxy A55", "Samsung", 35000)
    assert device.model == "Galaxy A55"
    assert device.manufacturer == "Samsung"
    assert device.price == 35000


def test_dobavlenie() -> None:
    shop = Shop()
    device = Device("iPhone 15", "Apple", 65000)
    shop.add(device)
    assert shop.devices == [device]


def test_filtr() -> None:
    first = Device("Galaxy A55", "Samsung", 35000)
    second = Device("iPhone 15", "Apple", 65000)
    third = Device("Galaxy S24", "Samsung", 70000)
    shop = Shop([first, second, third])
    assert shop.filter_manufacturer("Samsung") == [first, third]
    assert shop.devices == [first, second, third]


def test_net_proizvoditelya() -> None:
    shop = Shop([Device("iPhone 15", "Apple", 65000)])
    assert shop.filter_manufacturer("Samsung") == []


def test_pustoy_magazin() -> None:
    assert Shop().filter_manufacturer("Samsung") == []


def test_raznye_spiski() -> None:
    first = Shop()
    second = Shop()
    first.add(Device("iPhone 15", "Apple", 65000))
    assert second.devices == []
