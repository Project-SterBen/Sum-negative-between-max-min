def sum_negative_between_max_min(arr):
    # 1. Пустой список
    if not arr:
        return 0

    # 2. Находим максимальное и минимальное значения
    max_val = max(arr)
    min_val = min(arr)

    # 3. Индексы этих значений (первое вхождение)
    i_max = arr.index(max_val)
    i_min = arr.index(min_val)

    # 4. Границы промежутка
    left = min(i_max, i_min)
    right = max(i_max, i_min)

    # 5. Суммируем отрицательные элементы между left и right
    total = 0
    for i in range(left + 1, right):   # от left+1 до right-1
        if arr[i] < 0:
            total += arr[i]

    return total


if __name__ == "__main__":
    # Ввод данных от пользователя
    user_input = input("Введите элементы массива через пробел: ")
    try:
        array = list(map(int, user_input.split()))
    except ValueError:
        print("Ошибка: нужно вводить целые числа.")
        exit()

    result = sum_negative_between_max_min(array)
    print(f"Исходный массив: {array}")
    print(f"Сумма отрицательных между max и min: {result}")
    input("Нажмите Enter для выхода...")
