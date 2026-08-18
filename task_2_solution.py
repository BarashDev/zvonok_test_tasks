import re
from collections import defaultdict
from collections.abc import Iterable
from decimal import Decimal
from pathlib import Path
from typing import Union


EmployeeStats = dict[str, list[Decimal]]
FilePath = Union[str, Path]

DEFAULT_INPUT_FILE = Path(__file__).with_name("task_2_input.txt")

# Допускает целые и дробные числа с необязательным знаком: 8, -1.5, +.5, 2.
# Не допускает экспоненты, NaN, бесконечности, подчёркивания и запятую.
HOURS_PATTERN = re.compile(r"^[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)$")


def parse_record(record: str) -> tuple[str, Decimal]:
    """Разобрать запись в формате «имя сотрудника и количество часов»."""
    record = record.strip()

    if not record:
        raise ValueError("Запись не должна быть пустой")

    try:
        name, raw_hours = record.rsplit(maxsplit=1)
    except ValueError as exc:
        raise ValueError(f"Некорректный формат записи: {record!r}") from exc

    if HOURS_PATTERN.fullmatch(raw_hours) is None:
        raise ValueError(
            f"Количество часов должно быть корректным числом: {raw_hours!r}"
        )

    return name, Decimal(raw_hours)


def collect_stats(records: Iterable[str]) -> EmployeeStats:
    """Сгруппировать отработанные часы по сотрудникам."""
    stats: defaultdict[str, list[Decimal]] = defaultdict(list)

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
        formatted_hours = ", ".join(str(hour) for hour in hours)
        total_hours = sum(hours)

        result.append(f"{name}: {formatted_hours}; sum: {total_hours}")

    return result


def build_stats_report_from_records(records: Iterable[str]) -> list[str]:
    """Сформировать отчёт по переданной коллекции записей."""
    return format_stats(collect_stats(records))


def build_stats_report_from_file(file_path: FilePath) -> list[str]:
    """Прочитать записи из UTF-8-файла и сформировать отчёт."""
    with open(file_path, encoding="utf-8") as records:
        return build_stats_report_from_records(records)


def main(file_path: FilePath = DEFAULT_INPUT_FILE) -> None:
    """Вывести отчёт для записей из указанного файла."""
    for line in build_stats_report_from_file(file_path):
        print(line)


if __name__ == "__main__":
    main()
