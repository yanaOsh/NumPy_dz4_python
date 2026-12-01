import numpy as np

#часть 1: генерация данных и сезонность
np.random.seed(42)

#генерация базового массива остатков товаров (50 товаров, 12 месяцев)
stock = np.random.randint(30, 81, size=(50, 12))
print("Массив stock:")
print(stock)

#массив сезонных множителей
#первые 3 месяца (зима) – множитель 1.5, следующие 3 (весна) – 0.8, лето – 1.2, осень – 1.0
seasonality = np.array([1.5, 1.5, 1.5, 0.8, 0.8, 0.8, 1.2, 1.2, 1.2, 1.0, 1.0, 1.0])

#сезон к массиву stock с округл до целых
stock = np.round(stock * seasonality).astype(int)
print("Массив stock после применения сезонности:")
print(stock)


#часть 2: поиск дефицита
#булев массив true если остаток меньше 40
is_low = stock < 40
print("Булев массив is_low:")
print(is_low)

#подсчет месяцев дефицита для каждого товара (сумма по строкам)
low_stock_months = np.sum(is_low, axis=1)
print("Массив low_stock_months (месяцы дефицита):")
print(low_stock_months)

#индексы товаров с дефицитом 3 месяца и более
deficit_indices = np.where(low_stock_months >= 3)[0]
print("Индексы товаров с дефицитом 3+ месяца:")
print(deficit_indices)


#часть 3: векторизованное пополнение
#если остаток < 40 добавляем 50 иначе оставляем
updated_stock = np.where(stock < 40, stock + 50, stock)
print("Массив updated_stock после пополнения:")
print(updated_stock)


#часть 4: квартальная агрегация и стабильность
#изменение формы массива: 50 товаров, 4 квартала, 3 месяца в квартале
quarterly_stock = updated_stock.reshape(50, 4, 3)

#расчет ср остатка по кварталам
quarterly_avg = np.round(np.mean(quarterly_stock, axis=2), 2)
print("Массив quarterly_avg (средние остатки по кварталам):")
print(quarterly_avg)

#индекс товара с макс ср остатком в 4 квартале
max_q4_index = np.argmax(quarterly_avg[:, 3])

#оценка стабильности базового спроса через стандартное отклонение
std_values = np.std(stock, axis=1)

#индексы 3 самых стабильных товаров мин отклонение
stable_indices = np.argsort(std_values)[:3]

#индексы 3 самых нестабильных товаров максотклонение
unstable_indices = np.argsort(std_values)[-3:][::-1]

#вывод рез
print("\nРезультаты анализа логистических данных:")
print("=" * 50)
print(f"1.   Форма массива остатков после сезонности: {stock.shape}")
print(f"2.1. Количество товаров в дефиците 3+ месяца: {len(deficit_indices)}")
print(f"2.2. Индексы товаров с длительным дефицитом: {deficit_indices}")
print(f"3.   Форма массива updated_stock после пополнения: {updated_stock.shape}")
print(f"4.1. Форма массива средних поквартальных остатков: {quarterly_avg.shape}")
print(f"4.2. Индекс товара с макс. остатком в 4 квартале: {max_q4_index}")
print(f"4.3. Значение макс. остатка: {quarterly_avg[max_q4_index, 3]}")
print(f"4.4. 3 самых стабильных товара (индексы): {stable_indices}")
print(f"4.5. 3 самых нестабильных товара (индексы): {unstable_indices}")

#сохр рез-ов в текстовый файл
with open('logistics_analysis.txt', 'w', encoding='utf-8') as file:
    file.write("Отчет по анализу логистических данных\n\n")

    file.write("Часть 1: генерация данных и сезонность\n")
    file.write("-" * 50 + "\n")
    file.write("Установлен seed=42 для воспроизводимости результатов\n")
    file.write("Сгенерирован массив остатков 50 товаров за 12 месяцев (значения от 30 до 80)\n")
    file.write("Применены сезонные множители: зима - 1.5, весна - 0.8, лето - 1.2, осень - 1.0\n")
    file.write("Результат округлен до целых чисел.\n")
    file.write(f"Массив stock после сезонности:\n{stock}\n\n")

    file.write("Часть 2: поиск дефицита\n")
    file.write("-" * 50 + "\n")
    file.write("Создан булев массив is_low, где true означает остаток ниже 40 единиц\n")
    file.write("Подсчитано количество месяцев дефицита для каждого товара\n")
    file.write(f"Массив low_stock_months:\n{low_stock_months}\n")
    file.write(f"Найдено {len(deficit_indices)} товаров с дефицитом 3 месяца и более\n")
    file.write(f"Индексы этих товаров: {deficit_indices}\n\n")

    file.write("Часть 3: векторизованное пополнение\n")
    file.write("-" * 50 + "\n")
    file.write("Применено правило автоматического заказа: если остаток < 40, добавляется 50 единиц\n")
    file.write("Использована функция np.where для векторизованной обработки всего массива\n")
    file.write(f"Массив updated_stock:\n{updated_stock}\n\n")

    file.write("Часть 4: квартальная агрегация и стабильность\n")
    file.write("-" * 50 + "\n")
    file.write("Массив обновленных остатков преобразован в форму (50, 4, 3)\n")
    file.write("Рассчитан средний остаток по каждому кварталу с округлением до 2 знаков\n")
    file.write(f"Массив quarterly_avg:\n{quarterly_avg}\n")
    file.write(f"Товар с максимальным средним остатком в 4 квартале имеет индекс: {max_q4_index}\n")
    file.write(f"Значение среднего остатка: {quarterly_avg[max_q4_index, 3]} единиц.\n\n")

    file.write("Анализ стабильности спроса\n")
    file.write("-" * 50 + "\n")
    file.write("Рассчитано стандартное отклонение по 12 месяцам для каждого товара\n")
    file.write("Стандартное отклонение показывает разброс значений: чем оно меньше, тем стабильнее спрос\n")
    file.write(f"Массив стандартных отклонений:\n{std_values}\n")
    file.write(f"3 самых стабильных товара (индексы): {stable_indices}\n")
    file.write(f"Их стандартные отклонения: {std_values[stable_indices]}\n")
    file.write(f"3 самых нестабильных товара (индексы): {unstable_indices}\n")
    file.write(f"Их стандартные отклонения: {std_values[unstable_indices]}\n")

print("\nРезультаты сохранены в файл logistics_analysis.txt")