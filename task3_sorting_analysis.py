import random
import timeit
from typing import List, Callable, Dict

# Ф-я реалізує сортування вставками.
# Алгор. проходить по списку і вставляє кожен едемент на правильне місце.
def insertion_sort(data: List[int]) -> List[int]:

    arr = data.copy()

    for i in range(1, len(arr)):
        current_value = arr[i]
        position = i - 1

        # Більші елементи вправо
        while position >= 0 and arr[position] > current_value:
            arr[position + 1] = arr[position]
            position = i - 1

            while position >= 0 and arr[position] > current_value:
                arr[position + 1] = arr[position]
                position -= 1

            # Поточний клкмнт у правильне місце
            arr[position + 1] = current_value

    return arr

# Ф-я сортування злиттям. Рекурсивно ділить список на частини, сортує і збирає в один.
def merge_sort(data: List[int]) -> List[int]:

    if len(data) <= 1:
        return data.copy()
    
    middle = len(data) // 2

    left = merge_sort(data[:middle])
    right = merge_sort(data[middle:])

    return merge(left, right)

# Ф-я зливає два відсортовані списки в один.
def merge(left: List[int], right: List[int]) -> List[int]:

    result = []
    i = 0
    j = 0

    # Порівнюємо елементи з двох спсиків і додаємо менший.
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    # Додаємо залишки
    result.extend(left[i:])
    result.extend(right[j:])

    return result

# Ф-я використовує вбудоване сортування пайтон
def timsort(data: List[int]) -> List[int]:
    return sorted(data)

# Ф-я генерурує випалковий список чисел.
def generate_random_data(size: int) -> List[int]:
    return [random.randint(0, size) for _ in range(size)]

# Ф-я генерурує вісортований список чисел.
def generate_sorted_data(size:int) -> List[int]:
    return list(range(size))

# Ф-я генерурє список вісортований в зворотньому порядку.
def generate_reversed_data(size:int) -> List[int]:
    return list(range(size, 0, -1))

# Ф-я генерурє відсортований список, а потім кілька елементів міняє місцями.
def generate_nearly_sorted_data(size: int) -> List[int]:

    data = list(range(size))

    swaps_count = max(1, size // 20)

    for _ in range(swaps_count):
        i = random.randint(0, size - 1)
        j = random.randint(0, size - 1)
        data[i], data[j] = data[j], data[i]

    return data

# Ф-я вимірює середній час виконання алгоритму (модуль timeit)
def measure_time(
        algorithm: Callable[[List[int]], List[int]],
        data: List[int],
        repeat_count: int = 3
) -> float:
    
    timer = timeit.Timer(lambda: algorithm(data))
    result = timer.repeat(repeat=repeat_count, number=1)

    return sum(result) / len(result)

# Звпуск. Різні алгоритми на різних даних.
def run_experiment() -> List[Dict[str, str]]:
    sizes = [100, 1000, 5000, 10000]

    data_generators = {
        "Випадковий масив": generate_random_data,
        "Відсортований масив": generate_sorted_data,
        "Зворотно відсортований масив": generate_reversed_data,
        "Майже відсортований масив": generate_nearly_sorted_data,
    }

    algorithms = {
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort,
        "Timesort / sorted": timsort,
    }

    results =[]

    for size in sizes:
        for data_type, generator in data_generators.items():
            data = generator(size)

            for algorithm_name, algorithm in algorithms.items():
                # Сортування вставками дуже повільне на великих масивах.
                # тому для 10000 елементів пропустимо
                if algorithm_name == "Insertion Sort" and size > 5000:
                    results.append({
                        "Розмір": str(size),
                        "Тип даних": data_type,
                        "Алгоритм": algorithm_name,
                        "Час, сек": "пропущено"
                    })
                    continue

                execution_time = measure_time(algorithm, data)

                results.append({
                    "Розмір": str(size),
                    "Тип даних": data_type,
                    "Алгоритм": algorithm_name,
                    "Час, сек": f"{execution_time:.6f}"
                })

    return results

# Ф-я виводить результати в консоль.
def print_results(results: List[Dict[str, str]]) -> None:
    print("\nРезультати тестуання:")

    header = f"{'Розмір':<10} {'Тип даних':<32} {'Алгоритм':<20} {'Часб сек':<12}"
    print(header)
    print("-" * len(header))

    for row in results:
        print(
            f"{row['Розмір']:<10}"
            f"{row['Тип даних']:<32}"
            f"{row['Алгоритм']:<20}"
            f"{row['Час, сек']:<12}"
        )

def create_readme(results: List[Dict[str, str]]) -> None:
    # Створює файл readme з табл. результатів і висновками.

    lines =[]

    lines.append("#Порівняння алгоритмів сортування\n")
    lines.append("У цьому дослдіженні порівнюються три алгоритми сортування:\n")
    lines.append("- сортування вставками;\n")
    lines.append("- сортування злиттям;\n")
    lines.append("- Timesort, вбудована функція sorted y Python.\n")

    lines.append("Для вимірювання часу виконання використано модуль timeit.\n\n")

    lines.append("## Теоретична складність\n\n")
    lines.append("| Алгоритм | Найкращий випадок | Середній випадок | Найгірший випадок |\n")
    lines.append("|---|---:|---:|---:|\n")
    lines.append("| Insertion Sort | O(n) | O(n²) | O(n²) |\n")
    lines.append("| Merge Sort | O(n log n) | O(n log n) | O(n log n) |\n")
    lines.append("| Timsort | O(n) | O(n log n) | O(n log n) |\n\n")

    lines.append("## Емпіричні результати\n\n")
    lines.append("| Розмір | Тип даних | Алгоритм | Час, сек |\n")
    lines.append("|---:|---|---|---:|\n")

    for row in results:
        lines.append(
            f"| {row['Розмір']} | {row['Тип даних']} | "
            f"{row['Алгоритм']} | {row['Час, сек']} |\n"
        )

    lines.append("\n## Аналіз результатів\n\n")
    lines.append(
        "Сортування вставками добре працює на малих або майже відсортованих масивах, "
        "але на великих випадкових або зворотно відсортованих масивах його час виконання "
        "швидко зростає. Це відповідає теоретичній складності O(n²).\n\n"
    )

    lines.append(
        "Сортування злиттям працює стабільніше, оскільки має складність O(n log n) "
        "у середньому та найгіршому випадках. Воно значно ефективніше за сортування "
        "вставками на великих наборах даних.\n\n"
    )

    lines.append(
        "Timsort, який використовується у Python функціями `sorted` і `list.sort`, "
        "показує найкращі або одні з найкращих результати. Особливо добре він працює "
        "на вже відсортованих і майже відсортованих даних, тому що використовує природні "
        "впорядковані фрагменти масиву.\n\n"
    )

    lines.append("## Висновки\n\n")
    lines.append(
        "Емпіричні результати підтверджують теоретичні оцінки складності алгоритмів. "
        "Insertion Sort має просту реалізацію, але є неефективним для великих масивів. "
        "Merge Sort є значно швидшим на великих даних завдяки складності O(n log n). "
        "Timsort поєднує переваги сортування злиттям і сортування вставками, тому "
        "є дуже ефективним. Саме тому у більшості випадків використовують вбудовані " \
        "алгоритми сортування Python, а не реалізують власні.\n"
    )

    with open("README.md", "w", encoding="utf-8") as file:
        file.writelines(lines)

# Основна ф-я
def main() -> None:
    results = run_experiment()

    print_results(results)

    create_readme(results)

    print("\nФайл README.md успішно створено.")


if __name__ == "__main__":
    main()