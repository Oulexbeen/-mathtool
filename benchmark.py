"""Сравнение времени четырёх сортировок через команды mathtool."""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "benchmark_data"
SIZES = (1000, 3000, 10000)
METHODS = ("bubble", "selection", "insertion", "counting")
REPEATS = 3


def run_command(*args):
    """Запускает mathtool и возвращает stdout, stderr и код возврата."""
    result = subprocess.run(
        [sys.executable, "mathtool.py", *args],
        cwd=ROOT, capture_output=True, text=True, encoding="utf-8"
    )
    if result.returncode != 0:
        raise RuntimeError(f"Ошибка {' '.join(args)}:\n{result.stderr}")
    return result


def benchmark():
    """Выполняет замеры, проверяет файлы и печатает таблицу."""
    DATA.mkdir(exist_ok=True)
    rows = []

    for size in SIZES:
        source = DATA / f"array_{size}.txt"
        run_command("fill", "-c", str(size), "--seed", "1",
                    "-o", str(source.relative_to(ROOT)))

        original = [int(x) for x in source.read_text(encoding="utf-8").split()]
        if len(original) != size or any(not -100 <= x <= 100 for x in original):
            raise RuntimeError(f"Неверный исходный массив: {source.name}")
        # sorted используется только в проверке, не в алгоритмах mathtool.
        expected = " ".join(str(x) for x in sorted(original)) + "\n"

        for method in METHODS:
            output = DATA / f"sorted_{size}_{method}.txt"
            times = []
            for attempt in range(REPEATS):
                print(f"{size}, {method}: замер {attempt + 1}/{REPEATS}", file=sys.stderr)
                result = run_command(
                    "sort", "-m", method, "--order", "asc",
                    "-i", str(source.relative_to(ROOT)),
                    "-o", str(output.relative_to(ROOT))
                )
                if output.read_bytes() != expected.encode("utf-8"):
                    raise RuntimeError(f"Неверная сортировка: {size}, {method}")
                match = re.search(
                    rf"^Время операции sort \({method}\): (\d+\.\d{{6}}) с$",
                    result.stderr, re.MULTILINE
                )
                if match is None:
                    raise RuntimeError(f"Не найдена строка времени: {result.stderr}")
                times.append(float(match.group(1)))
            rows.append((size, method, times, sum(times) / REPEATS))

    print("\nСравнение времени сортировок (секунды)")
    print("Размер | Метод | Замер 1 | Замер 2 | Замер 3 | Среднее")
    for size, method, times, average in rows:
        print(f"{size} | {method} | " + " | ".join(f"{t:.6f}" for t in times) + f" | {average:.6f}")
    print("\nВсе 36 выходных массивов совпали с эталоном и друг с другом при одинаковом размере.")
    print("Вывод:")
    for size in SIZES:
        best = min((row for row in rows if row[0] == size), key=lambda row: row[3])
        print(f"При {size} элементах быстрее всего: {best[1]} ({best[3]:.6f} с).")
    for method in METHODS:
        averages = [row[3] for row in rows if row[1] == method]
        print(f"{method}: при росте размера от {SIZES[0]} до {SIZES[-1]} среднее время изменилось с {averages[0]:.6f} до {averages[-1]:.6f} с.")


if __name__ == "__main__":
    benchmark()
