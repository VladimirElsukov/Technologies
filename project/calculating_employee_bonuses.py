from tabulate import tabulate  # Импортируем библиотеку tabulate для красивого вывода
# Установите в терминале  pip install tabulate
def select_top_employees(data, names, top_n=3):
    """
    Выбор лучших сотрудников на основе их достижений.
    data - матрица достижений сотрудников (каждый ряд - один сотрудник, колонки - показатели).
    names - список имен сотрудников.
    top_n - количество лучших сотрудников для вывода.
    """
    winners = []
    employees_count = len(data)

    # Просматриваем сотрудников и определяем лучших
    for i in range(employees_count):
        emp_data = data[i]
        main_metric = max(emp_data)  # главная мера успеха (лучший результат)
        total_score = sum(emp_data)  # общий вклад сотрудника

        # Проверяем кандидатов и улучшаем список победителей
        while len(winners) < top_n or any(
                (main_metric > max(data[w])) or
                (main_metric == max(data[w]) and total_score > sum(data[w]))
                for w in winners
        ):
            if len(winners) >= top_n:
                # Если лимит достигнут, заменяем слабейшего кандидата
                worst_candidate = min(winners, key=lambda k: (max(data[k]), sum(data[k])))
                winners.remove(worst_candidate)

            # Добавляем нового сотрудника
            winners.append(i)
            break

    return winners


# Ввод данных пользователей
names = input("Введите имена сотрудников через запятую: ").strip().split(',')

# Типовые показатели
print("Типичные показатели:\n1. Кол-во отчетов\n2. Среднее время выполнения отчета (дней)\n3. Баллы качества (от 1 до 5)")

# Заполнение данных по каждому сотруднику
data = []
for i in range(len(names)):
    line = list(map(float, input(f"Введите показатели для '{names[i].strip()}': ").split(',')))
    data.append(line)

# Выбор лучших сотрудников
winners_indices = select_top_employees(data, names)

# Создаем красивую таблицу с местом и показателями
positions = ['Первое место:', 'Второе место:', 'Третье место:'][:len(winners_indices)]
result_table = []
for place, index in zip(positions, winners_indices):
    metrics_str = ', '.join(map(lambda x: str(round(x, 2)), data[index]))
    result_row = [place, names[index], metrics_str]
    result_table.append(result_row)

# Красивый вывод таблицы
headers = ["Место", "Имя сотрудника", "Показатели"]
print(tabulate(result_table, headers=headers, tablefmt="pretty"))