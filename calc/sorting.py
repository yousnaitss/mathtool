
from calc.arrays import MIN_VALUE, MAX_VALUE

METHODS = {}


def not_in_order(a, b, descending=False):
    #проверяет, нужно ли поменять соседние элементы местами
    if descending:
        return a < b
    return a > b


def bubble_sort(values, descending=False):
    #сортирует массив пузырьковым методом
    n = len(values)

    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):
            if not_in_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break


METHODS["bubble"] = bubble_sort


def selection_sort(values, descending=False):
    #сортирует массив выбором элемента
    n = len(values)

    for i in range(n - 1):
        best_index = i

        for j in range(i + 1, n):
            if not_in_order(
                values[best_index],
                values[j],
                descending
            ):
                best_index = j

        if best_index != i:
            values[i], values[best_index] = values[best_index], values[i]


METHODS["selection"] = selection_sort


def insertion_sort(values, descending=False):
    #сортирует массив вставками
    for i in range(1, len(values)):
        current = values[i]
        j = i - 1

        while j >= 0 and not_in_order(
            values[j],
            current,
            descending
        ):
            values[j + 1] = values[j]
            j -= 1

        values[j + 1] = current


METHODS["insertion"] = insertion_sort

def counting_sort(values, descending=False):
    #сортирует массив подсчётом количества значений
    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)

    #подсчитываем количество каждого значения
    for value in values:
        counts[value - MIN_VALUE] += 1

    #записываем значения в исходный список
    index = 0

    if descending:
        value_range = range(MAX_VALUE, MIN_VALUE - 1, -1)
    else:
        value_range = range(MIN_VALUE, MAX_VALUE + 1)

    for value in value_range:
        count = counts[value - MIN_VALUE]

        for _ in range(count):
            values[index] = value
            index += 1


METHODS["counting"] = counting_sort


# быстрая сортировка Хоара
def quick_sort(values, descending=False):
    
    def partition_sort(left, right):
        while left < right:
            pivot = values[(left + right) // 2]

            i = left
            j = right

            while i <= j:
                while not_in_order(pivot, values[i], descending):
                    i += 1

                while not_in_order(values[j], pivot, descending):
                    j -= 1

                if i <= j:
                    values[i], values[j] = values[j], values[i]
                    i += 1
                    j -= 1

            # рекурсивно сортируем меньшую часть
            if j - left < right - i:
                if left < j:
                    partition_sort(left, j)
                left = i
            else:
                if i < right:
                    partition_sort(i, right)
                right = j

    if len(values) > 1:
        partition_sort(0, len(values) - 1)


METHODS["quick"] = quick_sort


 # сортировка слиянием
def merge_sort(values, descending=False):
   
    def sort_part(left, right):
        if left >= right:
            return

        middle = (left + right) // 2

        sort_part(left, middle)
        sort_part(middle + 1, right)

        # объединяем две отсортированные части
        result = []
        i = left
        j = middle + 1

        while i <= middle and j <= right:
            if not_in_order(values[j], values[i], descending):
                result.append(values[j])
                j += 1
            else:
                result.append(values[i])
                i += 1

        # добавляем оставшиеся элементы
        result.extend(values[i:middle + 1])
        result.extend(values[j:right + 1])

        # записываем результат обратно в исходный список
        values[left:right + 1] = result

    if len(values) > 1:
        sort_part(0, len(values) - 1)


METHODS["merge"] = merge_sort


# пирамидальная сортировка
def heap_sort(values, descending=False):
    
    n = len(values)

    def sift_down(i, size):
        while True:
            selected = i
            left = 2 * i + 1
            right = 2 * i + 2

            if left < size and not_in_order(
                values[selected], values[left], descending
            ):
                selected = left

            if right < size and not_in_order(
                values[selected], values[right], descending
            ):
                selected = right

            if selected == i:
                return

            values[i], values[selected] = values[selected], values[i]
            i = selected

    # строим кучу
    for i in range(n // 2 - 1, -1, -1):
        sift_down(i, n)

    # извлекаем элементы из кучи
    for end in range(n - 1, 0, -1):
        values[0], values[end] = values[end], values[0]
        sift_down(0, end)


METHODS["heap"] = heap_sort

