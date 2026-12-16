import math

MAX_COUNT = 20
MAX_ABS = 10000


def check_values(values):
    """Проверяет количество и допустимость чисел."""
    if len(values) == 0:
        raise ValueError("последовательность пуста")

    if len(values) > MAX_COUNT:
        raise ValueError("слишком много чисел")

    for value in values:
        if not math.isfinite(value):
            raise ValueError("число должно быть конечным")

        if abs(value) > MAX_ABS:
            raise ValueError("число вне допустимого диапазона")

def count(values):
    """Возвращает количество чисел."""
    return len(values)

def total(values):
    """Возвращает сумму чисел."""
    result = 0

    for value in values:
        result += value

    return result

def mean(values):
    """Возвращает среднее арифметическое."""
    return total(values) / len(values)

def sum_squares(values):
    """Возвращает сумму квадратов чисел."""
    result = 0

    for value in values:
        result += value ** 2

    return result

def rms(values):
    """Возвращает среднее квадратическое."""
    return math.sqrt(sum_squares(values) / len(values))


def sum_squared_deviations(values):
    """Возвращает сумму квадратов отклонений от среднего."""
    average = mean(values)
    result = 0

    for value in values:
        result += (value - average) ** 2

    return result

def variance(values):
    """Возвращает дисперсию последовательности."""
    return sum_squared_deviations(values) / len(values)


def rms_deviation(values):
    """Возвращает среднее квадратическое отклонение."""
    return math.sqrt(variance(values))

def std_deviation(values):
    """Возвращает стандартное отклонение или None."""
    if len(values) < 2:
        return None

    return math.sqrt(
        sum_squared_deviations(values) / (len(values) - 1)
    )

def minimum(values):
    """Возвращает наименьшее число."""
    result = values[0]

    for value in values:
        if value < result:
            result = value

    return result

def maximum(values):
    """Возвращает наибольшее число."""
    result = values[0]

    for value in values:
        if value > result:
            result = value

    return result

def count_positive(values):
    """Возвращает количество положительных чисел."""
    result = 0

    for value in values:
        if value > 0:
            result += 1

    return result

def count_negative(values):
    """Возвращает количество отрицательных чисел."""
    result = 0

    for value in values:
        if value < 0:
            result += 1

    return result