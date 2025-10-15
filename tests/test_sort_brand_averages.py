from brand_rating import sort_brand_averages

def test_sort_descending_with_tie_break():
    # Дано: у apple и xiaomi одинаковый средний рейтинг = 4.5
    avg_map = {
        "samsung": 4.8,
        "apple": 4.5,
        "xiaomi": 4.5,
        "nokia": 4.0,
    }

    result = sort_brand_averages(avg_map)  # descending=True по умолчанию

    # Ожидаем: сначала по рейтингу убыв., при равенстве — по названию бренда
    # 4.8 > 4.5 == 4.5 > 4.0; между apple и xiaomi — алфавит: apple раньше xiaomi
    assert result == [
        ("samsung", 4.8),
        ("apple", 4.5),
        ("xiaomi", 4.5),
        ("nokia", 4.0),
    ]


def test_sort_ascending():
    avg_map = {
        "samsung": 4.8,
        "apple": 4.5,
        "xiaomi": 4.6,
    }

    result = sort_brand_averages(avg_map, descending=False)

    # Возрастание: 4.5 < 4.6 < 4.8
    assert result == [
        ("apple", 4.5),
        ("xiaomi", 4.6),
        ("samsung", 4.8),
    ]
