import argparse
from calc.sorting import METHODS


def create_parser():
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="Программа для вычислений",
        allow_abbrev=False
    )

    subparsers = parser.add_subparsers(dest="command")

    solve_parser = subparsers.add_parser(
        "solve",
        help="решение уравнения",
        allow_abbrev=False
    )
    solve_parser.add_argument("-a", type=int, help="коэффициент A")
    solve_parser.add_argument("-b", type=int, help="коэффициент B")
    solve_parser.add_argument("-c", type=int, help="коэффициент C")

    #параметры для команды stats
    stats_parser = subparsers.add_parser(
        "stats",
        help="показатели числовой последовательности",
        allow_abbrev=False
    )
    stats_parser.add_argument(
        "--input",
        help="файл с числами"
    )

    #параметры для команды series
    series_parser = subparsers.add_parser(
        "series",
        help="сумма ряда",
        allow_abbrev=False
    )
    series_parser.add_argument(
        "--func",
        choices=["sqplus", "third", "test"],
        required=True,
        help="рассчитываемый ряд"
    )

    #выбор способа суммирования ряда
    series_group = series_parser.add_mutually_exclusive_group(required=True)
    series_group.add_argument(
        "--terms",
        type=int,
        help="колво слагаемых"
    )
    series_group.add_argument(
        "--eps",
        type=float,
        help="требуемая точность"
    )

    #параметры для команды integrate
    integrate_parser = subparsers.add_parser(
        "integrate",
        help="интегрирование",
        allow_abbrev=False
    )
    integrate_parser.add_argument(
        "--func",
        choices=["ratio", "root", "fuf"],
        required=True,
        help="подынтегральная функция"
    )
    integrate_parser.add_argument(
        "--from",
        dest="start",
        type=float,
        required=True,
        help="нижний предел"
    )
    integrate_parser.add_argument(
        "--to",
        dest="end",
        type=float,
        required=True,
        help="верхний предел"
    )
    integrate_parser.add_argument(
        "--steps",
        type=int,
        required=True,
        help="количество шагов"
    )
    
    #параметры для команды fill
    fill_parser = subparsers.add_parser(
        "fill",
        help="генерация массива случайных чисел",
        allow_abbrev=False
    )
    fill_parser.add_argument(
        "-c", "--count",
        type=int,
        required=True,
        help="количество элементов"
    )
    fill_parser.add_argument(
        "--min",
        dest="min_value",
        type=int,
        default=-100,
        help="минимальное значение"
    )
    fill_parser.add_argument(
        "--max",
        dest="max_value",
        type=int,
        default=100,
        help="максимальное значение"
    )
    fill_parser.add_argument(
        "--seed",
        type=int,
        help="начальное значение генератора случайных чисел"
    )
    fill_parser.add_argument(
        "-o", "--output",
        help="файл для сохранения массива"
    )

    #параметры для команды sort
    sort_parser = subparsers.add_parser(
        "sort",
        help="сортировка массива",
        allow_abbrev=False
    )
    sort_parser.add_argument(
        "-m", "--method",
        choices=METHODS.keys(),
        required=True,
        help="алгоритм сортировки"
    )
    sort_parser.add_argument(
        "--order",
        choices=["asc", "desc"],
        default="asc",
        help="порядок сортировки"
    )
    sort_parser.add_argument(
        "-i", "--input",
        help="файл с исходным массивом"
    )
    sort_parser.add_argument(
        "-o", "--output",
        help="файл для сохранения результата"
    )

    
    #параметры для команды search
    search_parser = subparsers.add_parser(
        "search",
        help="поиск элемента в массиве",
        allow_abbrev=False
    )
    search_parser.add_argument(
        "-v", "--value",
        type=int,
        help="искомое значение"
    )
    search_parser.add_argument(
        "-i", "--input",
        help="файл с массивом"
    )



    # параметры для команды select
    select_parser = subparsers.add_parser(
        "select",
        help="поиск порядковой статистики",
        allow_abbrev=False
    )
    select_parser.add_argument(
        "-k", "--rank",
        type=int,
        required=True,
        help="номер порядковой статистики"
    )
    select_parser.add_argument(
        "-i", "--input",
        help="файл с исходным массивом"
    )
    select_parser.add_argument(
        "--seed",
        type=int,
        help="начальное значение генератора случайных чисел"
    )

    # параметры для команды shuffle
    shuffle_parser = subparsers.add_parser(
        "shuffle",
        help="перемешивание массива",
        allow_abbrev=False
    )
    shuffle_parser.add_argument(
        "-i", "--input",
        help="файл с исходным массивом"
    )
    shuffle_parser.add_argument(
    "--seed",
        type=int,
        help="начальное значение генератора случайных чисел"
    )
    shuffle_parser.add_argument(
        "-o", "--output",
        help="файл для сохранения перемешанного массива"
    )



    return parser