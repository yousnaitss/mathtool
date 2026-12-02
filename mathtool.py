import sys
import time
from calc import integration
from calc import series
from calc import stats
from calc import equation
from cli import create_parser
from calc.arrays import MIN_VALUE, MAX_VALUE, MAX_COUNT
from calc.arrays import fill_array, shuffle
from calc.sorting import METHODS
from calc.arrays import binary_search
from calc.selection import statistic


def measure(name, operation, parameters):
    #Измеряет время выполнения операции и возвращает её результат
    start_time = time.perf_counter()
    result = operation(*parameters)
    elapsed = time.perf_counter() - start_time

    print(
        f"Время операции {name}: {elapsed:.6f} с",
        file=sys.stderr
    )

    return result

def read_array(path=None):
    #чтение из файла или со ввода
    if path:
        with open(path, encoding="utf-8-sig") as file:
            text = file.read()
    else:
        print(
            "введите числа через пробел или запятую. пустая строка завершает ввод:",
            file=sys.stderr
        )
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break

            if not line.strip():
                break

            lines.append(line)

        text = " ".join(lines)

    #запятые и пробелы используются как разделители
    words = text.replace(",", " ").split()

    if not words:
        raise ValueError("массив пуст")

    #преобразование элементов в целые числа
    values = []
    for word in words:
        try:
            value = int(word)
        except ValueError:
            raise ValueError(f"{word} не является целым числом")

        values.append(value)

    #проверка количества элементов
    if len(values) > MAX_COUNT:
        raise ValueError(f"количество элементов превышает {MAX_COUNT}")

    #проверка допустимого диапазона значений
    for value in values:
        if not MIN_VALUE <= value <= MAX_VALUE:
            raise ValueError(
                f"число {value} вне диапазона {MIN_VALUE}..{MAX_VALUE}"
            )

    return values

#выводит массив на экран или записывает его в файл
def write_array(values, path=None):
    #подготовка одной строки с числами через пробел
    text = " ".join(str(value) for value in values) + "\n"

    if path:
        with open(path, "w", encoding="utf-8") as file:
            file.write(text)
        print(
            f"Записано элементов: {len(values)} в файл {path}",
            file=sys.stderr
        )
    else:
        print(text, end="")



def handle_solve(args):
    #получение коэффициентов
    a, b, c = args.a, args.b, args.c

    #ввод коэф при отсутствии параметров
    if a is None and b is None and c is None:
        try:
            a = int(input("Введите A: "))
            b = int(input("Введите B: "))
            c = int(input("Введите C: "))
        except ValueError:
            raise ValueError("введите целые числа")
    #проверка ввода всех коэффициентов
    elif a is None or b is None or c is None:
        raise ValueError(
            "необходимо указать либо все параметры -a, -b, -c, либо ни одного"
        )

    #решение уравнения
    kind, d, roots = equation.solve(a, b, c)
    
    #вывод результата
    if kind == "линейное":
        print("Линейное уравнение")
        print(f"x = {roots[0]:.3f}")

    else:
        print("Квадратное уравнение")
        print(f"D = {d}")

        if len(roots) == 2:
            print(f"x1 = {roots[0]:.3f}")
            print(f"x2 = {roots[1]:.3f}")
        elif len(roots) == 1:
            print(f"x = {roots[0]:.3f}")
        else:
            print("Действительных корней нет")

    return 0

def handle_stats(args):
    #чтение числ последовательности
    if args.input:
        with open(args.input, encoding="utf-8-sig") as handle:
            values = []

            #чтение данных из файла
            for line in handle:
                for word in line.split():
                    try:
                        value = float(word)
                    except ValueError:
                        raise ValueError(f"{word} не является числом")

                    values.append(value)
    else:
        values = []
        #чтение данных из обычного ввода
        while True:
            try:
                line = input()
            except EOFError:
                break

            if not line.strip():
                break

            for word in line.split():
                try:
                    value = float(word)
                except ValueError:
                    raise ValueError(f"{word} не является числом")

                values.append(value)

    stats.validate_numbers(values)
    #вывод статистических данных
    print(f"Количество: {len(values)}")
    print(f"Сумма: {stats.total(values):.3f}")
    print(f"Ср. арифм.: {stats.mean(values):.3f}")
    print(f"Сумма кв.: {stats.sum_squares(values):.3f}")
    print(f"Ср. кв.: {stats.root_mean_square(values):.3f}")
    print(f"Дисперсия: {stats.variance(values):.3f}")
    print(f"СКО: {stats.rms_deviation(values):.3f}")

    standard = stats.standard_deviation(values)

    if standard is None:
        print("Станд. откл.: НЕ СУЩЕСТВУЕТ")
    else:
        print(f"Станд. откл.: {standard:.3f}")

    print(f"Наименьшее: {stats.minimum(values):.3f}")
    print(f"Наибольшее: {stats.maximum(values):.3f}")
    print(f"Положительных: {stats.positive_count(values)}")
    print(f"Отрицательных: {stats.negative_count(values)}")

    return 0

def handle_series(args):
    term, formula = series.FORMULAS[args.func]

    #выбор способа суммирования
    if args.terms is not None:
        result = series.sum_by_terms(term, args.terms)
        terms = args.terms
    else:
        result, terms = series.sum_by_eps(term, args.eps)

    #вывод результата суммирования
    print(formula)
    print(f"Слагаемых: {terms}")
    print(f"Сумма ряда: {result:.4f}")

    return 0

def handle_integrate(args):
    function, formula, low, high, closed = integration.FUNCTIONS[args.func]

    #проверка пределов интегрирования
    integration.validate_limits(
        args.start,
        args.end,
        low,
        high,
        closed
    )

    #вычисление интеграла
    result = integration.integrate(
        function,
        args.start,
        args.end,
        args.steps
    )

    #вывод результата
    print(formula)
    print(f"Значение интеграла: {result:.4f}")

    return 0

#обрабатывает команду генерации массива
def handle_fill(args):
    #создание массива с заданными параметрами
    values = fill_array(
        args.count,
        args.min_value,
        args.max_value,
        args.seed
    )

    #вывод массива или запись в файл
    write_array(values, args.output)

    return 0


#обрабатывает команду сортировки массива
def handle_sort(args):
    #читает исходный массив
    values = read_array(args.input)

    #выбираем алгоритм и порядок сортировки
    sort_function = METHODS[args.method]
    descending = args.order == "desc"

    #замер времени выполнения сортировки
    measure(
        f"sort ({args.method})",
        sort_function,
        (values, descending)
    )

    #записываем результат в файл, если он указан
    if args.output:
        write_array(values, args.output)

    print("Массив отсортирован.")
    return 0



def handle_select(args):
    # читаем исходный массив
    values = read_array(args.input)

    # ищем k-ю порядковую статистику
    result = statistic(values, args.rank, args.seed)

    print(f"Значение порядковой статистики: {result}")

    return 0



def handle_shuffle(args):
    # читаем исходный массив
    values = read_array(args.input)

    # перемешиваем массив
    shuffle(values, args.seed)

    # выводим массив или записываем его в файл
    write_array(values, args.output)

    print("Массив перемешан")

    return 0



def handle_search(args):
    #получаем искомое значение
    if args.value is None:
        try:
            value = int(input("Введите искомое значение: "))
        except ValueError:
            raise ValueError("введите целое число")
    else:
        value = args.value

    #читаем массив и ищем элемент
    values = read_array(args.input)
    index = binary_search(values, value)

    if index is None:
        print(f"Значение {value} не найдено.", file=sys.stderr)
        return 1

    #показываем номер элемента с единицы
    print(f"Значение {value} имеет элемент с индексом {index + 1}.")
    return 0


def main():
    parser = create_parser()
    args = parser.parse_args()

    #если команда не указана то вывод справки
    if args.command is None:
        parser.print_help()
        return 0

    try:
        if args.command == "solve":
            return handle_solve(args)

        if args.command == "stats":
            return handle_stats(args)

        if args.command == "series":
            return handle_series(args)

        if args.command == "integrate":
            return handle_integrate(args)

        if args.command == "fill":
            return handle_fill(args)

        if args.command == "sort":
            return handle_sort(args)
        
        if args.command == "search":
            return handle_search(args)

        if args.command == "select":
            return handle_select(args)

        if args.command == "shuffle":
            return handle_shuffle(args)

        return 1
    #обработка ошибок входных данныъ
    except (ValueError, OSError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())