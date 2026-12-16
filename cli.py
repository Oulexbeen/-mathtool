import argparse
from calc import series, integration, arrays, sorting


def build_parser():
    """Создаёт и возвращает разборщик аргументов командной строки."""
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="Расчёты над уравнениями и числовыми последовательностями",
        allow_abbrev=False
    )

    subparsers = parser.add_subparsers(dest="command")
# Настройка команды solve
    solve_parser = subparsers.add_parser(
        "solve",
        help="Решение уравнения",
        allow_abbrev=False
    )

    solve_parser.add_argument("-a", type=int, help="Коэффициент A")
    solve_parser.add_argument("-b", type=int, help="Коэффициент B")
    solve_parser.add_argument("-c", type=int, help="Коэффициент C")
# Настройка команды stats      
    stats_parser = subparsers.add_parser(
        "stats",
        help="Показатели последовательности",
        allow_abbrev=False
    )

    stats_parser.add_argument("--input", help="Имя входного файла")

# Настройка команды series

    series_parser = subparsers.add_parser(
        "series",
        help="Вычисление суммы ряда",
        allow_abbrev=False
    )

    series_parser.add_argument(
    "--func",
    required=True,
    choices=sorted(series.FORMULAS),
    help="Название ряда"
)

    group = series_parser.add_mutually_exclusive_group(required=True)

    group.add_argument("--terms", type=int, help="Количество слагаемых")
    group.add_argument("--eps", type=float, help="Точность вычисления")

# Настройка команды integrate
    integrate_parser = subparsers.add_parser(
        "integrate",
        help="Численное интегрирование",
        allow_abbrev=False
    )

    integrate_parser.add_argument(
    "--func",
    required=True,
    choices=sorted(integration.FUNCTIONS),
    help="Название функции"
)
    integrate_parser.add_argument("--from", dest="start", type=float, required=True, help="Нижний предел")
    integrate_parser.add_argument("--to", type=float, required=True, help="Верхний предел")
    integrate_parser.add_argument("--steps", type=int, required=True, help="Количество шагов")




    # Команда fill
    fill_parser = subparsers.add_parser(
        "fill",
        help="Генерация массива",
        allow_abbrev=False
    )

    fill_parser.add_argument("-c", "--count", type=int, required=True)
    fill_parser.add_argument("--min", type=int, default=arrays.MIN_VALUE)
    fill_parser.add_argument("--max", type=int, default=arrays.MAX_VALUE)
    fill_parser.add_argument("--seed", type=int)
    fill_parser.add_argument("-o", "--output")

    # Команда sort
    sort_parser = subparsers.add_parser(
        "sort",
        help="Сортировка массива",
        allow_abbrev=False
    )

    sort_parser.add_argument(
        "-m", "--method",
        choices=sorted(sorting.METHODS),
        required=True
    )

    sort_parser.add_argument(
        "--order",
        choices=["asc", "desc"],
        default="asc"
    )

    sort_parser.add_argument("-i", "--input")
    sort_parser.add_argument("-o", "--output")

    # Команда search
    search_parser = subparsers.add_parser(
        "search",
        help="Двоичный поиск",
        allow_abbrev=False
    )

    search_parser.add_argument("-v", "--value", type=int, required=True)
    search_parser.add_argument("-i", "--input")

    

    return parser
