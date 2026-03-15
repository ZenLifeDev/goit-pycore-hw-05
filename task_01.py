from typing import Callable


def caching_fibonacci() -> Callable:
    """
    Створити функцію fibonacci з кешем для збереження вже обчислених значень.

    Returns:
        Callable: Внутрішня функція fibonacci(n), яка обчислює n-е число Фібоначчі.
    """
    # Порожній словник для збереження вже обчислених результатів
    cache = {}

    def fibonacci(n: int) -> int:
        """
        Обчислити n-е число Фібоначчі з використанням кешу.

        Args:
            n (int): Порядковий номер числа у послідовності Фібоначчі.

        Returns:
            int: n-е число Фібоначчі.
        """
        # Базові випадки: F(0) = 0, F(1) = 1
        if n <= 0:
            return 0
        if n == 1:
            return 1

        # Якщо результат вже є у кеші — повертаємо одразу
        if n in cache:
            return cache[n]

        # Обчислити рекурсивно та зберегти в кеш
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    # Повернути внутрішню функцію — замикання зберігає cache
    return fibonacci


if __name__ == "__main__":
    # Отримати функцію fibonacci з кешем
    fib = caching_fibonacci()

    # Перевірити результати
    print(fib(10))  # Виведе 55
    print(fib(15))  # Виведе 610
