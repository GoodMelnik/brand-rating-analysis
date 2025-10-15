# Brand Rating Analysis

Небольшой CLI-скрипт на Python: читает один/несколько CSV и выводит отчёт средний рейтинг по брендам. Используются стандартные библиотеки (`argparse`, `csv`) и вывод таблицы через `tabulate`.

**Запуск**
python brand_rating.py --files data/products1.csv data/products2.csv --report average-rating


**Тесты**
pytest -q            # базовые тесты
pytest --cov .       # покрытие (pytest-cov)

