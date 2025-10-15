import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))

import pytest
from brand_rating import average_by_brand

def test_average_by_brand_single_brand_multiple_rows():
    # Дано: один бренд, три товара
    data = [
        ("apple", 4.0),
        ("apple", 5.0),
        ("apple", 4.5),
    ]

    result = average_by_brand(iter(data))
    # Среднее: (4.0 + 5.0 + 4.5) / 3 = 4.5
    assert set(result.keys()) == {"apple"}
    assert result["apple"] == pytest.approx(4.5, rel=1e-9, abs=1e-12)

def test_average_by_brand_multiple_brands():
    # Дано: несколько брендов, разное количество записей
    data = [
        ("apple", 4.0),
        ("apple", 5.0),
        ("samsung", 4.8),
        ("xiaomi", 4.6),
        ("xiaomi", 4.4),
    ]
    # Ожидаемые средние:
    # apple: (4.0 + 5.0) / 2 = 4.5
    # samsung: 4.8
    # xiaomi: (4.6 + 4.4) / 2 = 4.5
    result = average_by_brand((x for x in data))  # проверим, что работает и с генератором

    assert result.keys() == {"apple", "samsung", "xiaomi"}
    assert result["apple"]   == pytest.approx(4.5)
    assert result["samsung"] == pytest.approx(4.8)
    assert result["xiaomi"]  == pytest.approx(4.5)
