from zadaniya.zadanie_2 import Map


def test_transform_stroka() -> None:
    slovar: Map[str, int] = Map({"один": 1, "два": 2})
    result = slovar.transform(str)
    assert isinstance(result, Map)
    assert result.data == {"один": "1", "два": "2"}
    assert slovar.data == {"один": 1, "два": 2}


def test_transform_chislo() -> None:
    slovar: Map[int, str] = Map({1: "abc", 2: "hello"})
    result = slovar.transform(len)
    assert result.data == {1: 3, 2: 5}


def test_pustoy_slovar() -> None:
    slovar: Map[str, int] = Map()
    assert slovar.transform(str).data == {}


def test_raznye_slovari() -> None:
    first: Map[str, int] = Map()
    second: Map[str, int] = Map()
    first.data["один"] = 1
    assert second.data == {}


def test_novyy_obiekt() -> None:
    slovar: Map[str, int] = Map({"один": 1})
    result = slovar.transform(lambda value: value + 1)
    assert result is not slovar
    assert result.data is not slovar.data
    assert result.data == {"один": 2}
