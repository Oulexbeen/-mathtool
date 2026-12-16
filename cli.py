import argparse
from calc import series, integration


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

    return parser
