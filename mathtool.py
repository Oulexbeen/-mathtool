import sys
import math
from calc import equation, stats, series, integration, arrays, sorting
from cli import build_parser
import time
MAX_VALUE = 10000






def read_from_keyboard():
    """Получает коэффициенты уравнения с клавиатуры."""
    a_str = input("Введите A: ")
    b_str = input("Введите B: ")
    c_str = input("Введите C: ")
    return a_str, b_str, c_str


def convert_to_int(a_str, b_str, c_str):
    """Преобразует коэффициенты в целые числа."""
    try:
        a = int(a_str)
        b = int(b_str)
        c = int(c_str)
    except ValueError:
        raise ValueError("коэффициент не является целым числом")

    return a, b, c

def read_numbers(source):
    """Читает вещественные числа из заданного потока."""
    values = []

    for line in source:
        for word in line.split():
            try:
                value = float(word)
            except ValueError:
                raise ValueError(f"{word} не является числом")

            values.append(value)

    return values



def handle_solve(args):
    """Обрабатывает команду решения уравнения."""
    if args.a is None and args.b is None and args.c is None:
        a_str, b_str, c_str = read_from_keyboard()
        a, b, c = convert_to_int(a_str, b_str, c_str)

    elif args.a is None or args.b is None or args.c is None:
        raise ValueError("укажите все три коэффициента либо ни одного")

    else:
        a, b, c = args.a, args.b, args.c

    equation.check_coefficients({"A": a, "B": b, "C": c})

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

# Таблица статистических показателей и форматов вывода
REPORT = [
    ("Количество", stats.count, "d"),
    ("Сумма", stats.total, ".3f"),
    ("Ср. арифм.", stats.mean, ".3f"),
    ("Сумма кв.", stats.sum_squares, ".3f"),
    ("Ср. кв.", stats.rms, ".3f"),
    ("Дисперсия", stats.variance, ".3f"),
    ("СКО", stats.rms_deviation, ".3f"),
    ("Станд. откл.", stats.std_deviation, ".3f"),
    ("Наименьшее", stats.minimum, ".3f"),
    ("Наибольшее", stats.maximum, ".3f"),
    ("Положительных", stats.count_positive, "d"),
    ("Отрицательных", stats.count_negative, "d"),
]



def handle_stats(args):
    """Обрабатывает команду вычисления статистики."""

    # Получение исходных данных
    if args.input is not None:
        try:
            with open(args.input, encoding="utf-8-sig") as handle:
                values = read_numbers(handle)
        except OSError:
            raise OSError("файл не открывается")
    else:
        values = read_numbers(sys.stdin)

    # Проверка последовательности
    stats.check_values(values)

    # Вычисление и вывод показателей
    for label, function, form in REPORT:
        value = function(values)

        if value is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{label}: {value:{form}}")

    return 0




def handle_series(args):
    """Обрабатывает команду суммирования ряда."""
    term, formula = series.FORMULAS[args.func]

    if args.terms is not None:
        count = args.terms
        result = series.sum_by_terms(term, count)
    else:
        result, count = series.sum_by_eps(term, args.eps)

    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {result:.{series.DIGITS}f}")

    return 0



def handle_integrate(args):
    """Обрабатывает команду численного интегрирования."""
    function, formula, low, high, inclusive = (
        integration.FUNCTIONS[args.func]
    )

    a = args.start
    b = args.to
    steps = args.steps

    integration.check_parameters(
        a, b, steps, low, high, inclusive
    )

    result = integration.integrate(function, a, b, steps)

    print(formula)
    print(f"Значение интеграла: {result:.{integration.DIGITS}f}")

    return 0

# Чтение и запись массивов

def read_array(path=None):
    """Читает массив целых чисел из файла или с клавиатуры."""

    if path is not None:
        with open(path, encoding="utf-8-sig") as file:
            text = file.read()
    else:
        print(
            "Введите целые числа. Для завершения введите пустую строку.",
            file=sys.stderr
        )

        lines = []

        while True:
            try:
                line = input()
            except EOFError:
                break

            if not line.strip():
                break

            lines.append(line)

        text = " ".join(lines)

    values = []

    for word in text.replace(",", " ").split():
        try:
            values.append(int(word))
        except ValueError:
            raise ValueError(f"{word} не является целым числом")

    arrays.check_values(values)

    return values


def write_array(values, path=None):
    """Выводит массив на экран или записывает его в файл."""

    text = " ".join(str(value) for value in values)

    if path is not None:
        with open(path, "w", encoding="utf-8") as file:
            file.write(text + "\n")

        print(f"Записано элементов: {len(values)} в файл {path}")
    else:
        print(text)




def handle_fill(args):
    """Обрабатывает команду генерации массива."""

    arrays.check_generation(
        args.count, args.min, args.max
    )

    values = arrays.generate(
        args.count, args.min, args.max, args.seed
    )

    write_array(values, args.output)

    return 0


def measure(name, operation, parameters):
    """Измеряет время выполнения расчётной операции."""

    start = time.perf_counter()

    result = operation(*parameters)

    elapsed = time.perf_counter() - start

    print(
        f"Время операции {name}: {elapsed:.6f} с",
        file=sys.stderr
    )

    return result





def handle_sort(args):
    """Обрабатывает команду сортировки массива."""

    values = read_array(args.input)

    method = sorting.METHODS[args.method]
    descending = args.order == "desc"

    measure(
        f"sort ({args.method})",
        method,
        [values, descending]
    )

    write_array(values, args.output)

    print("Массив отсортирован.")

    return 0




def handle_search(args):
    """Обрабатывает команду двоичного поиска."""

    arrays.check_search(args.value)

    values = read_array(args.input)

    arrays.check_sorted(values)

    index = arrays.binary_search(values, args.value)

    if index is None:
        print(
            f"Значение {args.value} не найдено.",
            file=sys.stderr
        )
        return 1

    print(
        f"Значение {args.value} имеет элемент "
        f"с индексом {index + 1}."
    )

    return 0



# Таблица обработчиков команд
HANDLERS = {
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
    "fill": handle_fill,
    "sort": handle_sort,
    "search": handle_search,
}


def main(argv):
    """Разбирает параметры и вызывает обработчик команды."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    try:
        return HANDLERS[args.command](args)

    except (ValueError, OSError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))


