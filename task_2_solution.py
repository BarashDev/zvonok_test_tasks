from collections import defaultdict
from collections.abc import Iterable


EmployeeStats = dict[str, list[int]]


def parse_record(record: str) -> tuple[str, int]:
    """Разобрать запись в формате «имя сотрудника и количество часов»."""
    record = record.strip()

    if not record:
        raise ValueError("Запись не должна быть пустой")

    try:
        name, raw_hours = record.rsplit(maxsplit=1)
    except ValueError as exc:
        raise ValueError(f"Некорректный формат записи: {record!r}") from exc

    try:
        hours = int(raw_hours)
    except ValueError as exc:
        raise ValueError(
            f"Количество часов должно быть целым числом: {raw_hours!r}"
        ) from exc

    return name, hours


def collect_stats(records: Iterable[str]) -> EmployeeStats:
    """Сгруппировать отработанные часы по сотрудникам."""
    stats: defaultdict[str, list[int]] = defaultdict(list)

    for record in records:
        if not record.strip():
            continue

        name, hours = parse_record(record)
        stats[name].append(hours)

    return dict(stats)


def format_stats(stats: EmployeeStats) -> list[str]:
    """Подготовить строки со статистикой сотрудников для вывода."""
    result = []

    for name, hours in stats.items():
        hours_list = ", ".join(map(str, hours))
        result.append(f"{name}: {hours_list}; sum: {sum(hours)}")

    return result


def employee_stats_from_records(records: Iterable[str]) -> list[str]:
    """Сформировать статистику по переданной коллекции записей."""
    return format_stats(collect_stats(records))


def employee_stats_from_file(file_path: str) -> list[str]:
    """Прочитать записи из UTF-8-файла и сформировать статистику."""
    with open(file_path, encoding="utf-8") as records:
        return employee_stats_from_records(records)
