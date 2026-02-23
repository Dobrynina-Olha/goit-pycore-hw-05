# task_1

def caching_fibonacci():
    cache = {}  # словник для кешування вже обчислених значень

    def fibonacci(n):
        # базові випадки
        if n <= 0:
            return 0
        if n == 1:
            return 1

        # якщо вже в кеші — повертаємо
        if n in cache:
            return cache[n]

        # якщо нема — обчислюємо та кладемо в кеш
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci


# ====== запуск програми (це було відсутнє) ======
fib = caching_fibonacci()   # створюємо функцію з кешем (замикання)

print(fib(10))

