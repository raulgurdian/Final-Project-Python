"""The command line: read the arguments, call the other modules, print. No rules here."""

import argparse
import sys
from datetime import date
from pathlib import Path

import pandas as pd

from budget_manager import analysis, services, storage
from budget_manager.models import CATEGORIES, CURRENCIES, KINDS
from budget_manager.validation import check_month

DEFAULT_FILE = Path("data/transactions.csv")
DEFAULT_OUT_DIR = Path("reports")

# Exit codes (idea from Raul's version: a script can tell "bad rows" from "unusable file").
OK = 0
FAILED = 1  # the command could not be done: missing file, invalid value, nothing to undo...
# 2 is used by argparse itself for wrong usage, such as an unknown command or a bad --month.
INVALID_ROWS = 3  # 'check' read the file and found invalid rows


def month_argument(text: str) -> str:
    try:
        return check_month(text)
    except ValueError as error:
        raise argparse.ArgumentTypeError(str(error)) from None


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="budget", description="Personal budget manager. Run with no command for a menu."
    )
    parser.add_argument("--file", type=Path, default=DEFAULT_FILE, help="the CSV file to use")
    commands = parser.add_subparsers(dest="command")

    add = commands.add_parser("add", help="record one transaction")
    add.add_argument("amount", help="a number greater than 0, for example 18.50")
    add.add_argument("--kind", default="expense", help=f"one of: {', '.join(KINDS)}")
    add.add_argument("--category", required=True, help=f"one of: {', '.join(CATEGORIES)}")
    add.add_argument("--date", default=date.today().isoformat(), help="YYYY-MM-DD (default: today)")
    add.add_argument("--currency", default="EUR", help=f"one of: {', '.join(CURRENCIES)}")

    commands.add_parser("undo", help="remove the last transaction from the file")
    commands.add_parser("check", help="only report the invalid rows (exit code 3 if any)")

    show = commands.add_parser("list", help="show transactions")
    show.add_argument("--kind", choices=KINDS)
    summary = commands.add_parser("summary", help="overview, monthly summary and category ranking")
    for command in (show, summary):
        command.add_argument("--month", type=month_argument, help="only this month, as YYYY-MM")
        command.add_argument("--category", choices=CATEGORIES)

    export = commands.add_parser("export", help="save the monthly summary and ranking as CSV")
    export.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR, help="default: reports")
    return parser


def load(path: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load the file and print one warning per invalid row."""
    valid, invalid = storage.load(path)
    for number, reason in invalid["reason"].items():
        print(f"warning: {path}: Row {number}: {reason} (row skipped)", file=sys.stderr)
    return valid, invalid


def change_file(args: argparse.Namespace) -> None:
    """add and undo: the commands that write to the transaction file."""
    transactions = []
    if args.command == "undo" or args.file.exists():  # the first add creates the file
        valid, invalid = load(args.file)
        if len(invalid):
            # Saving would rewrite the file without the skipped rows and lose them.
            raise ValueError(
                f"{args.file} has {len(invalid)} invalid rows; fix them first (nothing saved)"
            )
        transactions = services.from_table(valid)

    if args.command == "add":
        transactions = services.add(
            transactions, args.amount, args.kind, args.category, args.date, args.currency
        )
        message = f"Added {transactions[-1].id}"
    else:
        transactions, removed = services.undo_last(transactions)
        message = f"Removed {removed.id}"
    storage.save(args.file, transactions)
    print(message)


def check_file(path: Path) -> int:
    """Data quality only: every invalid row and every rule it breaks. Changes nothing."""
    valid, invalid = storage.load(path)
    print(f"{path}: {len(valid) + len(invalid)} rows read, {len(valid)} valid, {len(invalid)} invalid")
    for number, row in invalid.iterrows():
        print(f"  Row {number} ({row['id'] or 'no id'}): {row['reason']}")
    if invalid.empty:
        print("OK: every row is valid.")
        return OK
    print("The file was not changed. Fix these rows and run check again.")
    return INVALID_ROWS


def analyse_file(args: argparse.Namespace) -> None:
    """list, summary and export: the commands that only read the transaction file."""
    valid, invalid = load(args.file)
    if valid.empty:
        raise ValueError(f"{args.file} has no valid transactions to analyse")
    table = analysis.prepare(valid)

    if args.command == "export":
        reports = {
            "monthly_summary": analysis.monthly_summary(table),
            "category_ranking": analysis.category_ranking(table),
        }
        for path in storage.write_reports(args.file, args.out_dir, reports):
            print(f"Wrote {path}")
        return

    if args.command == "summary":
        print(f"{len(valid)} valid transactions, {len(invalid)} invalid rows left out")
        print_summary(table, args.month, args.category)
    else:
        print_transactions(analysis.filter_rows(table, args.month, args.category, args.kind))


def print_transactions(table: pd.DataFrame) -> None:
    if table.empty:
        print("No transactions match the filter.")
    for t in table.itertuples():
        print(
            f"{t.id}  {t.date:%Y-%m-%d}  {t.kind:<7}  {t.category:<13} {t.amount:>9.2f} {t.currency}"
        )


def print_summary(table: pd.DataFrame, month: str | None, category: str | None) -> None:
    in_month = analysis.filter_rows(table, month)
    selected = analysis.filter_rows(in_month, category=category)
    if selected.empty:
        print("No transactions match the filter.")
        return

    # Rank before filtering by category, so the whole is still every expense of the period.
    # Filtering first would always give 100%.
    ranking = analysis.category_ranking(in_month)
    if category:
        ranking = ranking[ranking["category"].eq(category) | ranking["total_expenses"].eq(0)]

    print_table("Overview", analysis.overview(selected))
    print_table("Monthly summary", analysis.monthly_summary(selected))
    print_table("Expense ranking", ranking)
    print(
        "share_pct = 100 * spent / total_expenses, where total_expenses is every expense\n"
        f"in the same currency ({month or 'all months'}, all categories)."
    )


def print_table(title: str, table: pd.DataFrame) -> None:
    print(f"\n{title}")
    if table.empty:
        print("(no expenses)")
    else:
        print(table.to_string(index=False, float_format="{:.2f}".format, na_rep="N/A"))


def run(args: argparse.Namespace) -> int:
    """Run one command and return its exit code."""
    try:
        if args.command == "check":
            return check_file(args.file)
        if args.command in ("add", "undo"):
            change_file(args)
        else:
            analyse_file(args)
    except (ValueError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return FAILED
    return OK


MENU = """
1  Add a transaction      4  Check the file for invalid rows
2  List transactions      5  Undo the last transaction
3  Summary and ranking    6  Export the reports as CSV
0  Quit"""


def menu(file: Path) -> int:
    """Numbered menu (idea from Nicolas's version). Each choice runs the same code as the
    matching command, so the menu has no rules of its own."""
    print(f"Budget manager - file: {file}")
    while True:
        print(MENU)
        try:
            choice = input("Choose 0-6: ").strip()
            if choice == "0":
                return OK
            if choice == "1":
                args = argparse.Namespace(
                    command="add",
                    amount=input("Amount (e.g. 18.50): ").strip(),
                    kind=input(f"Kind ({'/'.join(KINDS)}) [expense]: ").strip() or "expense",
                    category=input(f"Category ({', '.join(CATEGORIES)}): ").strip(),
                    date=input("Date YYYY-MM-DD [today]: ").strip() or date.today().isoformat(),
                    currency=input(f"Currency ({', '.join(CURRENCIES)}) [EUR]: ").strip() or "EUR",
                )
            elif choice in ("2", "3"):
                command = "list" if choice == "2" else "summary"
                args = argparse.Namespace(command=command, month=None, category=None, kind=None)
            elif choice in ("4", "5"):
                args = argparse.Namespace(command="check" if choice == "4" else "undo")
            elif choice == "6":
                args = argparse.Namespace(command="export", out_dir=DEFAULT_OUT_DIR)
            else:
                print("Please type a number from 0 to 6.")
                continue
        except EOFError:  # input ended (Ctrl+D or the end of a script)
            print()
            return OK
        args.file = file
        run(args)  # errors are printed by run; the menu keeps going


def main() -> None:
    args = make_parser().parse_args()
    if args.command is None:
        sys.exit(menu(args.file))
    sys.exit(run(args))


if __name__ == "__main__":
    main()
