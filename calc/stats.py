import math

MAX_COUNT = 20
MAX_ABS = 10000


def check_values(values):
    if len(values) == 0:
        raise ValueError("список чисел пуст")

    if len(values) > MAX_COUNT:
        raise ValueError("слишком много чисел")

    for value in values:
        if not math.isfinite(value):
            raise ValueError("число должно быть конечным")

        if abs(value) > MAX_ABS:
            raise ValueError("число вне допустимого диапазона")