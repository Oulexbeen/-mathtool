from calc.arrays import MIN_VALUE, MAX_VALUE


def out_of_order(a, b, descending=False):
    """Проверяет, нарушен ли порядок двух элементов."""
    if descending:
        return a < b

    return a > b


def bubble(values, descending=False):
    """Сортирует массив методом пузырька."""
    n = len(values)

    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):
            if out_of_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break


def selection(values, descending=False):
    """Сортирует массив методом выбора."""
    n = len(values)

    for i in range(n - 1):
        best = i

        for j in range(i + 1, n):
            if out_of_order(values[best], values[j], descending):
                best = j

        values[i], values[best] = values[best], values[i]


def insertion(values, descending=False):
    """Сортирует массив методом вставок."""
    n = len(values)

    for i in range(1, n):
        current = values[i]
        j = i

        while j > 0 and out_of_order(
            values[j - 1], current, descending
        ):
            values[j] = values[j - 1]
            j -= 1

        values[j] = current


def counting(values, descending=False):
    """Сортирует массив методом подсчёта."""

    # Создаём счётчики для всех допустимых значений
    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)

    # Подсчитываем количество каждого числа
    for value in values:
        counts[value - MIN_VALUE] += 1

    # Определяем направление обхода счётчиков
    indices = range(len(counts))

    if descending:
        indices = reversed(indices)

    # Восстанавливаем массив
    k = 0

    for i in indices:
        for j in range(counts[i]):
            values[k] = i + MIN_VALUE
            k += 1


# Таблица доступных сортировок
METHODS = {
    "bubble": bubble,
    "selection": selection,
    "insertion": insertion,
    "counting": counting,
}
