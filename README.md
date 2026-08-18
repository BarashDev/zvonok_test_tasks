# Тестовые задания

Решения двух тестовых заданий по PostgreSQL и Python.

## Структура

```text
.
├── .gitignore
├── README.md
├── pyproject.toml
├── task_1_solution.sql
├── task_2_solution.py
└── test_task_2_solution.py
```

## Задание 1. PostgreSQL

Необходимо выбрать статьи, у которых нет комментариев.

В файле `task_1_solution.sql` приведены два решения:

1. `NOT EXISTS` — основной вариант, напрямую проверяющий отсутствие связанных комментариев.
2. `LEFT JOIN` — альтернативный вариант с проверкой `c.id IS NULL`.

Для данных из условия оба запроса возвращают статьи с `id = 2` и `id = 3`.

## Задание 2. Python

Программа группирует записи о рабочих часах по имени сотрудника, сохраняет отдельные значения и вычисляет сумму часов. Имя может содержать пробелы и цифры, поэтому строка разделяется справа только один раз с помощью `rsplit(maxsplit=1)`.

Решение находится в файле `task_2_solution.py`. Для разных источников данных предусмотрены две отдельные функции:

- `employee_stats_from_records()` — принимает коллекцию строк;
- `employee_stats_from_file()` — читает строки из UTF-8-файла.

Пример входных данных:

```text
Андрей 9
Василий 11
Роман 7
X Æ A-12 45
Иван Петров 3
Андрей 6
Роман 11
```

Пример результата:

```text
Андрей: 9, 6; sum: 15
Василий: 11; sum: 11
Роман: 7, 11; sum: 18
X Æ A-12: 45; sum: 45
Иван Петров: 3; sum: 3
```

### Использование

Требуется Python 3.9 или новее.

Передача готовой коллекции записей:

```python
from task_2_solution import employee_stats_from_records

records = [
    "Андрей 9",
    "Василий 11",
    "Андрей 6",
]

result = employee_stats_from_records(records)
print(*result, sep="\n")
```

Чтение записей из файла:

```python
from task_2_solution import employee_stats_from_file

result = employee_stats_from_file("input.txt")
print(*result, sep="\n")
```

### Тесты

Тестовые зависимости описаны в `pyproject.toml`. Для их установки выполните:

```bash
python -m pip install -e ".[test]"
```

Запуск тестов:

```bash
python -m pytest
```
