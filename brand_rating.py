import argparse
import csv
from collections import defaultdict
from operator import itemgetter
from tabulate import tabulate


def parse_args():
    parser = argparse.ArgumentParser(prog='brand-rating', description='Формирование отчётов по CSV с товарами')
    parser.add_argument('--files', nargs='+', required=True, help='Пути к CSV-файлам (один или несколько)')
    parser.add_argument('--report', required=True, choices=['average-rating'], help='Название отчёта')
    return parser.parse_args()


def read_csv_files(file_paths):
    """
    Читает несколько CSV-файлов и построчно отдаёт пары (brand, rating).
    """
    for path in file_paths:
        with open(path, newline='', encoding='utf-8') as f:
            for row in csv.DictReader(f):
                yield row['brand'].strip(), float(row['rating'])


def average_by_brand(data):
    """
    Принимает поток пар и возвращает словарь.
    Не хранит все строки целиком: считает суммы и количества на лету.
    """
    sums = defaultdict(float)
    counts = defaultdict(int)
    for brand, rating in data:
        sums[brand] += rating
        counts[brand] += 1
    return {brand: (sums[brand] / counts[brand]) for brand in sums} 


def sort_brand_averages(avg_map, descending=True):
    """
    Принимает словарь и возвращает список пар,
    отсортированный по среднему рейтингу. При равенстве — по названию бренда.
    По умолчанию сортировка по убыванию.
    """
    items = list(avg_map.items())
    # Стабильная сортировка: сначала по названию бренда (для tie-break),
    items.sort(key=itemgetter(0))
    # затем по среднему рейтингу, в нужном направлении
    items.sort(key=itemgetter(1), reverse=descending)
    return items


def format_table(sorted_items, floatfmt=".2f"):
    """
    Принимает отсортированный список пар (brand, average) и
    возвращает готовую строку-таблицу для печати в консоль.
    """
    headers = ["brand", "average_rating"]
    rows = [(brand, avg) for brand, avg in sorted_items]
    return tabulate(rows, headers=headers, tablefmt="github", floatfmt=floatfmt)


def main():
    """
    Точка входа программы
    """
    args = parse_args()

    # Базовая валидация: файлы должны существовать
    for path in args.files:
        try:
            open(path).close()
        except FileNotFoundError:
            raise SystemExit(f"Файл не найден: {path}")

    data = read_csv_files(args.files)
    avg_map = average_by_brand(data)
    sorted_items = sort_brand_averages(avg_map)
    table = format_table(sorted_items)
    print(table)


if __name__ == "__main__":
    main()