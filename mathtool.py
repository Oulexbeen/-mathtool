import sys
import math
from calc import equation
from cli import build_parser

MAX_VALUE = 10000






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
    parser = build_parser()
    args = parser.parse_args(sys.argv[1:])

    if args.command is None:
        parser.print_help()
        sys.exit(0)

    if args.command != "solve":
        print("ОШИБКА: команда пока не реализована", file=sys.stderr)
        sys.exit(1)

    if args.a is None and args.b is None and args.c is None:
        a_str, b_str, c_str = read_from_keyboard()
        a, b, c = convert_to_int(a_str, b_str, c_str)

    elif args.a is None or args.b is None or args.c is None:
        print("ОШИБКА: необходимо указать все три коэффициента", file=sys.stderr)
        sys.exit(1)

    else:
        a, b, c = args.a, args.b, args.c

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