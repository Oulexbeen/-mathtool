import math

MAX_TERMS = 10000
MAX_EPS = 0.0001
MAX_ITERATIONS = 100000


# Таблица доступных рядов
DIGITS = math.ceil(-math.log10(MAX_EPS))


def sign(n):
    """Возвращает знак слагаемого по его номеру."""
    if n % 2 == 0:
        return -1

    return 1


def term_third(n):
    """Вычисляет слагаемое ряда third."""
    return sign(n) / (3 * n)


def term_sqplus(n):
    """Вычисляет слагаемое ряда sqplus."""
    return sign(n) / (n ** 2 + 1)


FORMULAS = {
    "third": (
        term_third,
        "S = 1/3 - 1/6 + 1/9 - 1/12 + ..."
    ),
    "sqplus": (
        term_sqplus,
        "S = 1/(1^2+1) - 1/(2^2+1) + 1/(3^2+1) - ..."
    ),
}


def sum_by_terms(term, count):
    """Вычисляет сумму заданного количества слагаемых."""
    if not 1 <= count <= MAX_TERMS:
        raise ValueError("количество слагаемых вне диапазона")

    result = 0

    for n in range(1, count + 1):
        result += term(n)

    return result


def sum_by_eps(term, eps):
    """Возвращает сумму ряда и число слагаемых при заданной точности."""
    if not (math.isfinite(eps) and 0 < eps <= MAX_EPS):
        raise ValueError("точность вне диапазона")

    result = 0
    n = 0

    while True:
        n += 1
        value = term(n)
        result += value

        if abs(value) < eps:
            return result, n

        if n >= MAX_ITERATIONS:
            raise ValueError("точность не достигнута")
