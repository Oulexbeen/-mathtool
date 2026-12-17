
import random

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000


def check_values(values):
    """Проверяет количество и диапазон элементов массива."""

    if not 1 <= len(values) <= MAX_COUNT:
        raise ValueError(
            f"количество элементов вне диапазона 1..{MAX_COUNT}"
        )

    for value in values:
        if not MIN_VALUE <= value <= MAX_VALUE:
            raise ValueError(
                f"элемент вне диапазона {MIN_VALUE}..{MAX_VALUE}"
            )


def check_generation(count, low, high):
    """Проверяет параметры генерации массива."""

    if not 1 <= count <= MAX_COUNT:
        raise ValueError(
            f"количество элементов вне диапазона 1..{MAX_COUNT}"
        )

    if not MIN_VALUE <= low <= high <= MAX_VALUE:
        raise ValueError("недопустимые границы генерации")


def generate(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Возвращает список случайных целых чисел."""

    random.seed(seed)
    values = []

    for i in range(count):
        values.append(random.randint(low, high))

    return values

def check_search(value):
    """Проверяет допустимость искомого числа."""
    if abs(value) > MAX_SEARCH:
        raise ValueError("искомое значение вне допустимого диапазона")


def check_sorted(values):
    """Проверяет упорядоченность массива по возрастанию."""
    for i in range(len(values) - 1):
        if values[i] > values[i + 1]:
            raise ValueError("массив не упорядочен по возрастанию")


def binary_search(values, target):
    """Возвращает индекс найденного элемента или None."""
    left = 0
    right = len(values) - 1

    while left <= right:
        middle = (left + right) // 2

        if values[middle] == target:
            return middle

        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return None
