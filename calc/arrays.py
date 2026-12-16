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
