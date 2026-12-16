import math

MAX_STEPS = 100000
DIGITS = 4


def f_ratio(x):
    """Вычисляет значение функции ratio."""
    return x / (x + 1)


def f_root(x):
    """Вычисляет значение функции root."""
    return math.sqrt(x ** 2 + 1)

# Таблица функций и допустимых промежутков
FUNCTIONS = {
    "ratio": (
        f_ratio,
        "F(x) = x / (x + 1)",
        0,
        20,
        True
    ),
    "root": (
        f_root,
        "F(x) = sqrt(x^2 + 1)",
        -5,
        5,
        False
    ),
}


def check_parameters(a, b, steps, low, high, inclusive):
    """Проверяет пределы интегрирования и количество шагов."""
    if not math.isfinite(a) or not math.isfinite(b):
        raise ValueError("пределы должны быть конечными числами")

    if a >= b:
        raise ValueError("начальный предел не меньше конечного")

    for value in (a, b):
        if inclusive:
            if value < low or value > high:
                raise ValueError("предел вне промежутка")
        else:
            if value <= low or value >= high:
                raise ValueError("предел вне промежутка")

    if not 1 <= steps <= MAX_STEPS:
        raise ValueError("количество шагов вне диапазона")


def integrate(function, a, b, steps):
    """Вычисляет интеграл методом левых прямоугольников."""
    dx = (b - a) / steps
    result = 0

    for i in range(steps):
        x = a + i * dx
        result += function(x) * dx

    return result
