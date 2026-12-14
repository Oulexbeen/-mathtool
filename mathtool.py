import sys
import math
from calc import equation
from cli import build_parser

MAX_VALUE = 10000

HELP_TEXT = """mathtool - решение уравнений вида A*x^2 + B*x + C = 0

Использование для macOS:
  python3 mathtool.py                       вывод справки
  python3 mathtool.py --help                 вывод справки
  python3 mathtool.py solve                  ввод коэффициентов с клавиатуры
  python3 mathtool.py solve -a 1 -b -3 -c 2  решение с заданными коэффициентами

Коэффициенты A, B, C - целые числа, по модулю не превышающие 10000.

Использование для windows:
  python mathtool.py                       вывод справки
  python mathtool.py --help                 вывод справки
  python mathtool.py solve                  ввод коэффициентов с клавиатуры
  python mathtool.py solve -a 1 -b -3 -c 2  решение с заданными коэффициентами

Коэффициенты A, B, C - целые числа, по модулю не превышающие 10000."""

def parse_arguments():
    args = sys.argv[1:]

    if len(args) == 0 or args[0] == "--help":
        print(HELP_TEXT)
        sys.exit(0)

    if args[0] != "solve":
        print("ОШИБКА: неизвестная команда", file=sys.stderr)
        sys.exit(1)

    if len(args) == 1:
        return None

    if len(args) == 7 and args[1] == "-a" and args[3] == "-b" and args[5] == "-c":
        return args[2], args[4], args[6]

    print("ОШИБКА: неверный набор параметров", file=sys.stderr)
    sys.exit(1)


def read_from_keyboard():
    a_str = input("Введите A: ")
    b_str = input("Введите B: ")
    c_str = input("Введите C: ")
    return a_str, b_str, c_str


def convert_to_int(a_str, b_str, c_str):
    try:
        a = int(a_str)
        b = int(b_str)
        c = int(c_str)
    except ValueError:
        print("ОШИБКА: коэффициент не является целым числом", file=sys.stderr)
        sys.exit(1)
    return a, b, c


def main():
    parsed = parse_arguments()

    if parsed is None:
        a_str, b_str, c_str = read_from_keyboard()
    else:
        a_str, b_str, c_str = parsed

    a, b, c = convert_to_int(a_str, b_str, c_str)

    try:
        equation.check_coefficients(a, b, c)
    except ValueError as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        sys.exit(1)

    kind, d, roots = equation.solve(a, b, c)

    print(f"Уравнение {kind}")

    if d is not None:
        print(f"D = {d}")

    if len(roots) == 2:
        print(f"x1 = {roots[0]:.3f}")
        print(f"x2 = {roots[1]:.3f}")
    elif len(roots) == 1:
        print(f"x = {roots[0]:.3f}")
    else:
        print("Действительных корней нет")

    sys.exit(0)


if __name__ == "__main__":
    main()