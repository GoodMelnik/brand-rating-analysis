import textwrap
from brand_rating import read_csv_files

def test_read_csv_files_single_file(tmp_path):
    # 1) Готовим временный CSV
    csv_content = textwrap.dedent("""\
        name,brand,price,rating
        iphone 15 pro,  apple  ,999,4.9
        galaxy s23 ultra, samsung ,1199,4.8
    """)
    csv_path = tmp_path / "phones.csv"
    csv_path.write_text(csv_content, encoding="utf-8")

    # 2) Вызываем функцию
    pairs = list(read_csv_files([str(csv_path)]))

    # 3) Проверяем результат
    # - brand обрезан по краям
    # - rating приведён к float
    # - порядок сохранён
    assert pairs == [
        ("apple", 4.9),
        ("samsung", 4.8),
    ]
