
import random


def partition(values, left, right, rng):
    # выбираем случайный опорный элемент
    pivot_index = rng.randint(left, right)

    # перемещаем опорный элемент в конец части массива
    values[pivot_index], values[right] = values[right], values[pivot_index]
    pivot = values[right]

    # разделяем элементы на две группы
    i = left

    for j in range(left, right):
        if values[j] <= pivot:
            values[i], values[j] = values[j], values[i]
            i += 1

    # ставим опорный элемент на окончательную позицию
    values[i], values[right] = values[right], values[i]

    return i


def statistic(values, k, seed=None):
    # проверяем корректность номера порядковой статистики
    if (
        not isinstance(k, int)
        or isinstance(k, bool)
        or not 1 <= k <= len(values)
    ):
        raise ValueError(
            "номер порядковой статистики должен быть "
            "целым числом от 1 до длины массива"
        )

    # создаём генератор один раз на весь поиск
    rng = random.Random(seed)

    # переводим нумерацию с единицы на индексы Python
    target = k - 1

    left = 0
    right = len(values) - 1

    # итеративный Quickselect
    while left <= right:
        pivot_index = partition(values, left, right, rng)

        if pivot_index == target:
            return values[pivot_index]

        if target < pivot_index:
            right = pivot_index - 1
        else:
            left = pivot_index + 1

    return values[left]
