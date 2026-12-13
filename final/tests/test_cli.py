"""The commands as a user runs them: exit code, messages and exported files."""

import shutil
import sys
from pathlib import Path

import pandas as pd
import pytest

from budget_manager import cli

DATA = Path(__file__).parent.parent / "data"
SAMPLE = DATA / "sample_transactions.csv"
HEADER = "id,date,kind,category,amount,currency\n"


@pytest.fixture
def run(monkeypatch, capsys):
    """Run a command and return (exit code, output, error output)."""

    def run_command(*args) -> tuple[int, str, str]:
        monkeypatch.setattr(sys, "argv", ["budget", *map(str, args)])
        code = 0
        try:
            cli.main()
        except SystemExit as error:
            code = error.code
        captured = capsys.readouterr()
        return code, captured.out, captured.err

    return run_command


def lines(output: str) -> list[list[str]]:
    return [line.split() for line in output.splitlines()]


def test_summary_shows_overview_months_and_ranking(run):
    code, out, _ = run("--file", SAMPLE, "summary")
    assert code == 0
    assert ["EUR", "22", "4580.00", "2650.00", "1930.00"] in lines(out)
    assert ["EUR", "2026-10", "9", "1580.00", "1020.00", "560.00"] in lines(out)
    assert ["EUR", "housing", "1950.00", "2650.00", "73.58"] in lines(out)
    assert ["GBP", "N/A", "0.00", "0.00", "N/A"] in lines(out)


def test_category_filter_keeps_all_expenses_as_the_denominator(run):
    _, out, _ = run("--file", SAMPLE, "summary", "--month", "2026-10", "--category", "food")
    assert ["EUR", "3", "0.00", "174.00", "-174.00"] in lines(out)
    assert ["EUR", "food", "174.00", "1020.00", "17.06"] in lines(out)  # not 100%


def test_list_filters_by_month_and_category(run):
    _, out, _ = run("--file", SAMPLE, "list", "--month", "2026-09", "--category", "food")
    assert [line[0] for line in lines(out)] == ["T003", "T006", "T008"]


@pytest.mark.parametrize("command", ["list", "summary"])
def test_filter_without_matches_says_so(run, command):
    code, out, _ = run("--file", SAMPLE, command, "--month", "2020-01")
    assert code == 0
    assert out.endswith("No transactions match the filter.\n")


@pytest.mark.parametrize("month", ["2026-13", "2026-9", "september"])
def test_bad_month_is_rejected(run, month):
    code, _, err = run("--file", SAMPLE, "summary", "--month", month)
    assert code == 2
    assert "month must be YYYY-MM" in err


def test_invalid_rows_are_reported_and_left_out(run):
    code, out, err = run("--file", DATA / "sample_invalid.csv", "summary")
    assert code == 0
    assert "2 valid transactions, 9 invalid rows left out" in out
    assert ["EUR", "2", "1500.00", "5.00", "1495.00"] in lines(out)
    assert err.count("(row skipped)") == 9
    assert "Row 3: duplicate id 'T002' (rows 3, 4)" in err


@pytest.mark.parametrize("command", ["list", "summary", "export", "undo"])
def test_missing_file_is_an_error(run, tmp_path, command):
    code, _, err = run("--file", tmp_path / "nope.csv", command)
    assert code == 1
    assert "file not found" in err


@pytest.mark.parametrize("command", ["list", "summary", "export"])
def test_file_without_transactions_is_an_error(run, tmp_path, command):
    path = tmp_path / "t.csv"
    path.write_text(HEADER, encoding="utf-8")
    code, _, err = run("--file", path, command)
    assert code == 1
    assert "has no valid transactions" in err


def test_add_creates_the_file_and_accepts_a_currency(run, tmp_path):
    path = tmp_path / "new" / "t.csv"
    code, _, _ = run(
        "--file", path, "add", "9.50", "--category", "food", "--date", "2026-09-01",
        "--currency", "USD",
    )  # fmt: skip
    assert code == 0
    assert path.read_text(encoding="utf-8") == HEADER + "T001,2026-09-01,expense,food,9.50,USD\n"


def test_export_can_be_read_back(run, tmp_path):
    before = SAMPLE.read_bytes()
    code, _, _ = run("--file", SAMPLE, "export", "--out-dir", tmp_path / "reports")
    assert code == 0
    assert SAMPLE.read_bytes() == before

    monthly = pd.read_csv(tmp_path / "reports" / "monthly_summary.csv")
    assert list(monthly.columns) == [
        "currency", "month", "transactions", "income", "expenses", "balance",
    ]  # fmt: skip
    assert monthly.iloc[0].tolist() == ["EUR", "2026-09", 8, 1500.0, 820.0, 680.0]
    assert len(monthly) == 5

    # keep_default_na=False reads the text N/A as it is written in the file
    ranking = pd.read_csv(
        tmp_path / "reports" / "category_ranking.csv", dtype=str, keep_default_na=False
    )
    assert ranking.iloc[0].tolist() == ["EUR", "housing", "1950.00", "2650.00", "73.58"]
    assert ["GBP", "N/A", "0.00", "0.00", "N/A"] in ranking.to_numpy().tolist()


@pytest.mark.parametrize("name", ["monthly_summary.csv", "category_ranking.csv"])
def test_export_never_overwrites_the_transaction_file(run, tmp_path, name):
    path = tmp_path / name
    shutil.copy(SAMPLE, path)
    code, _, err = run("--file", path, "export", "--out-dir", tmp_path)
    assert code == 1
    assert "would overwrite the transaction file" in err
    assert path.read_bytes() == SAMPLE.read_bytes()
    assert list(tmp_path.iterdir()) == [path]  # nothing written at all


def test_check_lists_every_invalid_row_and_exits_with_3(run):
    code, out, _ = run("--file", DATA / "sample_invalid.csv", "check")
    assert code == 3
    assert "11 rows read, 2 valid, 9 invalid" in out
    assert "Row 3 (T002): duplicate id 'T002' (rows 3, 4)" in out


def test_check_of_a_clean_file_exits_with_0(run):
    code, out, _ = run("--file", SAMPLE, "check")
    assert code == 0
    assert "OK: every row is valid." in out


def test_check_of_a_missing_file_exits_with_1(run, tmp_path):
    code, _, err = run("--file", tmp_path / "nope.csv", "check")
    assert code == 1
    assert "file not found" in err


def test_menu_adds_lists_and_quits(monkeypatch, capsys, tmp_path):
    path = tmp_path / "t.csv"
    answers = iter(["1", "18.50", "", "food", "2026-09-04", "", "2", "9", "0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    monkeypatch.setattr(sys, "argv", ["budget", "--file", str(path)])
    with pytest.raises(SystemExit) as exit_info:
        cli.main()
    out = capsys.readouterr().out
    assert exit_info.value.code == 0
    assert "Added T001" in out
    assert "T001  2026-09-04  expense  food" in out
    assert "Please type a number from 0 to 6." in out
    assert path.read_text(encoding="utf-8").splitlines()[1] == "T001,2026-09-04,expense,food,18.50,EUR"


def test_menu_shows_errors_and_keeps_going(monkeypatch, capsys, tmp_path):
    path = tmp_path / "t.csv"
    answers = iter(["1", "18,50", "", "food", "", "", "0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    monkeypatch.setattr(sys, "argv", ["budget", "--file", str(path)])
    with pytest.raises(SystemExit) as exit_info:
        cli.main()
    assert exit_info.value.code == 0
    assert "amount must use '.' for decimals" in capsys.readouterr().err
    assert not path.exists()  # nothing was saved
