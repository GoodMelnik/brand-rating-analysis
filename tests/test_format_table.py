from brand_rating import format_table

def test_format_table_basic_markdown_and_values():
    """
    Проверяем:
    - есть заголовки 'brand' и 'average_rating'
    - присутствуют строки для брендов
    - числа округлены до 2 знаков по умолчанию
    """
    items = [("xiaomi", 4.6), ("apple", 4.5)]
    table = format_table(items)

    # Заголовки GitHub-таблицы
    assert "| brand" in table
    assert "average_rating |" in table

    # Строки с брендами и округлением до .2f
    assert "| xiaomi" in table
    assert "4.60" in table  # 4.6 -> 4.60
    assert "| apple" in table
    assert "4.50" in table  # 4.5 -> 4.50

def test_format_table_custom_float_format():
    """
    Проверяем, что параметр floatfmt влияет на формат чисел.
    """
    items = [("onlybrand", 4.6)]
    table = format_table(items, floatfmt=".3f")

    # Округление до 3 знаков: 4.600
    assert "4.600" in table
