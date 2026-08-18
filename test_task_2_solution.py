from decimal import Decimal
from pathlib import Path

import pytest

from task_2_solution import (
    build_stats_report_from_file,
    build_stats_report_from_records,
    collect_stats,
    format_stats,
    main,
    parse_record,
)


EXPECTED_TASK_REPORT = [
    "Андрей: 9, 6; sum: 15",
    "Василий: 11; sum: 11",
    "Роман: 7, 11; sum: 18",
    "X Æ A-12: 45; sum: 45",
    "Иван Петров: 3; sum: 3",
]


@pytest.mark.parametrize(
    ("record", "expected"),
    [
        ("Андрей 9", ("Андрей", Decimal("9"))),
        ("Иван Петров 3", ("Иван Петров", Decimal("3"))),
        ("X Æ A-12 45", ("X Æ A-12", Decimal("45"))),
        ("Анна 7.5", ("Анна", Decimal("7.5"))),
        ("Анна -1.5", ("Анна", Decimal("-1.5"))),
        ("Анна +.5", ("Анна", Decimal("0.5"))),
    ],
    ids=[
        "simple-name",
        "name-with-space",
        "name-with-spaces-and-digits",
        "fractional-hours",
        "negative-hours",
        "explicit-sign-and-leading-dot",
    ],
)
def test_parse_record_extracts_employee_name_and_hours(
    record: str,
    expected: tuple[str, Decimal],
) -> None:
    assert parse_record(record) == expected


def test_collect_stats_groups_hours_for_repeated_employee() -> None:
    records = ["Андрей 9", "Василий 11", "Андрей 6"]

    assert collect_stats(records) == {
        "Андрей": [Decimal("9"), Decimal("6")],
        "Василий": [Decimal("11")],
    }


def test_format_stats_includes_individual_hours_and_total() -> None:
    assert format_stats({"Андрей": [Decimal("9"), Decimal("6")]}) == [
        "Андрей: 9, 6; sum: 15",
    ]


def test_build_stats_report_from_records_returns_formatted_lines() -> None:
    assert build_stats_report_from_records(["Андрей 0.1", "Андрей 0.2"]) == [
        "Андрей: 0.1, 0.2; sum: 0.3",
    ]


def test_build_stats_report_from_file_reads_utf8_records(tmp_path: Path) -> None:
    input_file = tmp_path / "input.txt"
    input_file.write_text("Андрей 9\nАндрей 6\n", encoding="utf-8")

    assert build_stats_report_from_file(input_file) == [
        "Андрей: 9, 6; sum: 15",
    ]


def test_main_outputs_full_task_scenario(capsys: pytest.CaptureFixture[str]) -> None:
    main()

    assert capsys.readouterr().out.splitlines() == EXPECTED_TASK_REPORT


def test_parse_record_rejects_record_without_hours() -> None:
    with pytest.raises(ValueError):
        parse_record("Андрей")


def test_parse_record_rejects_non_numeric_hours() -> None:
    with pytest.raises(ValueError):
        parse_record("Андрей nine")


@pytest.mark.parametrize(
    "hours",
    ["NaN", "Infinity", "-Infinity", "1e3", "1_000", "7,5"],
)
def test_parse_record_rejects_unsupported_number_formats(hours: str) -> None:
    with pytest.raises(ValueError):
        parse_record(f"Андрей {hours}")


def test_parse_record_rejects_empty_record() -> None:
    with pytest.raises(ValueError):
        parse_record("")
