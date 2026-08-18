from pathlib import Path

import pytest

from task_2_solution import (
    collect_stats,
    employee_stats_from_file,
    employee_stats_from_records,
    format_stats,
    parse_record,
)


@pytest.mark.parametrize(
    ("record", "expected"),
    [
        ("Андрей 9", ("Андрей", 9)),
        ("Иван Петров 3", ("Иван Петров", 3)),
        ("X Æ A-12 45", ("X Æ A-12", 45)),
    ],
    ids=["simple-name", "name-with-space", "name-with-spaces-and-digits"],
)
def test_parse_record_extracts_employee_name_and_hours(
    record: str,
    expected: tuple[str, int],
) -> None:
    assert parse_record(record) == expected


def test_collect_stats_groups_hours_for_repeated_employee() -> None:
    records = ["Андрей 9", "Василий 11", "Андрей 6"]

    assert collect_stats(records) == {
        "Андрей": [9, 6],
        "Василий": [11],
    }


def test_format_stats_includes_individual_hours_and_total() -> None:
    assert format_stats({"Андрей": [9, 6]}) == [
        "Андрей: 9, 6; sum: 15",
    ]


def test_employee_stats_from_records_returns_formatted_statistics() -> None:
    assert employee_stats_from_records(["Андрей 9", "Андрей 6"]) == [
        "Андрей: 9, 6; sum: 15",
    ]


def test_employee_stats_from_file_reads_utf8_records(tmp_path: Path) -> None:
    input_file = tmp_path / "input.txt"
    input_file.write_text("Андрей 9\nАндрей 6\n", encoding="utf-8")

    assert employee_stats_from_file(str(input_file)) == [
        "Андрей: 9, 6; sum: 15",
    ]


def test_parse_record_rejects_record_without_hours() -> None:
    with pytest.raises(ValueError):
        parse_record("Андрей")


def test_parse_record_rejects_non_integer_hours() -> None:
    with pytest.raises(ValueError):
        parse_record("Андрей nine")


def test_parse_record_rejects_empty_record() -> None:
    with pytest.raises(ValueError):
        parse_record("")
