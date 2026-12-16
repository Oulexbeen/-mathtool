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
        raise ValueError("коэффициент не является целым числом")

    return a, b, c



def handle_solve(args):
    if args.a is None and args.b is None and args.c is None:
        a_str, b_str, c_str = read_from_keyboard()
        a, b, c = convert_to_int(a_str, b_str, c_str)

    elif args.a is None or args.b is None or args.c is None:
        raise ValueError("необходимо указать все три коэффициента")

    else:
        a, b, c = args.a, args.b, args.c

    equation.check_coefficients(a, b, c)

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

    return 0

def main(argv):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    try:
        if args.command == "solve":
            return handle_solve(args)

        raise ValueError("команда пока не реализована")

    except (ValueError, OSError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))