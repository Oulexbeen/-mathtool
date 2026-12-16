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

def total(values):
    result = 0

    for value in values:
        result += value

    return result

def mean(values):
    return total(values) / len(values)

def sum_squares(values):
    result = 0

    for value in values:
        result += value ** 2

    return result

def rms(values):
    return math.sqrt(sum_squares(values) / len(values))


def sum_squared_deviations(values):
    average = mean(values)
    result = 0

    for value in values:
        result += (value - average) ** 2

    return result

def variance(values):
    return sum_squared_deviations(values) / len(values)


def rms_deviation(values):
    return math.sqrt(variance(values))

def std_deviation(values):
    if len(values) < 2:
        return None

    return math.sqrt(
        sum_squared_deviations(values) / (len(values) - 1)
    )

def minimum(values):
    result = values[0]

    for value in values:
        if value < result:
            result = value

    return result

def maximum(values):
    result = values[0]

    for value in values:
        if value > result:
            result = value

    return result

def count_positive(values):
    result = 0

    for value in values:
        if value > 0:
            result += 1

    return result

def count_negative(values):
    result = 0

    for value in values:
        if value < 0:
            result += 1

    return result