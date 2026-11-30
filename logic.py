AUTHOR = "Чернега Катерина Володимирівна"


def arithmetic_progression_sum(n: int) -> int:
    """Обчислює суму перших n членів арифметичної прогресії 2, 4, 6..."""
    if n < 0:
        raise ValueError("Кількість членів прогресії n не може бути від'ємною")
    return sum(2 * i for i in range(1, n + 1))