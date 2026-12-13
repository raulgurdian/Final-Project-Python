# Personal Budget Manager: final group version

A command-line budget manager. It records income and expenses in a CSV file, checks
every row, and uses pandas to summarise the valid rows per currency, month and category.

This is the final version of Practical Assignment 2. It is built on **Pablo's** submission
and improved with the strongest ideas from the other five (see
[Where each part comes from](#where-each-part-comes-from) and
[`../comparison/comparison.md`](../comparison/comparison.md)).

## Setup

Needs Python 3.10 or newer. Open a terminal in this `final/` folder:

```bash
python -m pip install -r requirements.txt
```

Then tell Python where the code is (once per terminal):

```bash
export PYTHONPATH=src          # macOS / Linux
```

```powershell
$env:PYTHONPATH = "src"        # Windows PowerShell
```

(With [uv](https://docs.astral.sh/uv/) instead: `uv sync`, then use `uv run budget` wherever
this file says `python -m budget_manager`.)

## Quick start

| Task | Command |
|---|---|
| Open the menu | `python -m budget_manager` |
| Summary of a file | `python -m budget_manager --file data/sample_transactions.csv summary` |
| Filter by month and/or category | `python -m budget_manager --file data/sample_transactions.csv summary --month 2026-10 --category food` |
| List transactions | `python -m budget_manager --file data/sample_transactions.csv list --month 2026-10` |
| Only check data quality | `python -m budget_manager --file data/invalid_every_rule.csv check` |
| Export the reports as CSV | `python -m budget_manager --file data/sample_transactions.csv export --out-dir reports` |
| Add a transaction | `python -m budget_manager add 18.50 --category food --date 2026-09-04` |
| Undo the last transaction | `python -m budget_manager undo` |

`--file` goes **before** the command. Without it, the file is `data/transactions.csv`.

### The menu

Running the program with no command opens a numbered menu. Every choice runs the same code
as the matching command, so the menu and the commands always give the same result.

```text
1  Add a transaction      4  Check the file for invalid rows
2  List transactions      5  Undo the last transaction
3  Summary and ranking    6  Export the reports as CSV
0  Quit
```

## Example

```text
$ python -m budget_manager --file data/sample_transactions.csv summary --month 2026-10 --category food
25 valid transactions, 0 invalid rows left out

Overview
currency  transactions  income  expenses  balance
     EUR             3    0.00    174.00  -174.00
     USD             1    0.00     32.00   -32.00

Monthly summary
currency   month  transactions  income  expenses  balance
     EUR 2026-10             3    0.00    174.00  -174.00
     USD 2026-10             1    0.00     32.00   -32.00

Expense ranking
currency category  spent  total_expenses  share_pct
     EUR     food 174.00         1020.00      17.06
     USD     food  32.00           80.00      40.00
share_pct = 100 * spent / total_expenses, where total_expenses is every expense
in the same currency (2026-10, all categories).
```

The share's denominator is every expense in that currency and period, even when one
category is selected; otherwise a category filter would always show 100%. Currencies are
never added together. If a currency has no expenses, the share is N/A.

## Validation rules

| Column | Rule |
|---|---|
| id | `T` followed by at least 3 digits (T001), unique in the file |
| date | a real day written as YYYY-MM-DD |
| kind | `expense` or `income` |
| category | food, transport, entertainment, housing, salary, other |
| amount | plain digits, greater than 0, at most 2 decimals, `.` as the decimal point |
| currency | EUR, USD, GBP |

- **Nothing is silently fixed.** `Expense`, `eur` or ` food` are rejected, but the message
  says exactly what is wrong (wrong upper/lower case, extra spaces).
- **Invalid rows** are reported with their row number and *every* rule they break, left out
  of the analysis, and never changed in the file.
- **Duplicate id:** every row with that id is left out, because nothing says which is right.
- **add and undo** refuse to write to a file with invalid rows, because saving would lose them.
- **export** refuses to write a report over the transaction file.

`data/invalid_every_rule.csv` breaks each rule once. Try it with `check`.

### Exit codes

| Code | Meaning |
|---|---|
| 0 | success |
| 1 | the command could not be done (missing file, invalid value, nothing to undo, ...) |
| 2 | wrong usage, such as an unknown command or a bad `--month` |
| 3 | `check` found invalid rows |

## Project structure

| Module | Its one job |
|---|---|
| `models.py` | what a transaction is, and the allowed values |
| `validation.py` | every rule, in one place, for typed input and for files |
| `storage.py` | reading and writing CSV files |
| `services.py` | add and undo |
| `analysis.py` | pandas calculations: DataFrame in, DataFrame out |
| `cli.py` | commands and menu: read input, call the others, print |

Design reasoning: [DESIGN.md](DESIGN.md). Every decision with its alternative and cost:
[DECISIONS.md](DECISIONS.md).

## Where each part comes from

| Part | From |
|---|---|
| Base: module structure, validation, pandas analysis, share denominator, export protection, `undo` | Pablo |
| ID format check (`T001`) and the clearer "wrong case / spaces / decimal comma" messages | Eric |
| `check` command and separate exit codes for "invalid rows" vs "file unusable" | Raul |
| Numbered menu | Nicolas |
| One function (`make_transaction`) builds every transaction, for typed input and files | Leo (same idea already in Pablo's) |
| Installable `budget` command through `pyproject.toml` | Alifa (same idea already in Pablo's) |
| Shared rule everyone chose independently: flag bad data, never fix it; exclude every copy of a duplicate id | Whole group |

## Tests

```bash
python -m pytest -v
```

83 tests: Pablo's original 69, plus 14 for the merged features (ID format, clearer
messages, `check` and exit codes, the menu).

## Interpretation of the sample data

- Housing is the largest expense: 1950.00 of 2650.00 EUR, or 73.58% of EUR expenses.
- October has the highest EUR spending, 1020.00, against 820.00 in September (+200.00,
  +24.39%). A single 140.00 payment in "other" is the largest part of that increase.
- Limitation: the data is invented and covers three months, so it shows how the program
  works but says nothing about real habits or yearly patterns.

## Known limitations

- Currencies are never converted, so there is no combined total.
- Months without transactions do not appear in the monthly summary.
- Amounts are floats, rounded to 2 decimals after adding; a real money app would use
  `Decimal` (as Eric's version did). Rounded shares can add up to 99.99 or 100.01.
- Categories and currencies are fixed lists in `models.py`.
- Undo removes only the last transaction. There is no edit or delete by id.
