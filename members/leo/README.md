# Leo - Practical Assignment 2 (Budget Manager)

Both original submissions are included unchanged.

- [Part 1](part1/) - Personal budget manager with CSV storage.
- [Part 2](part2/) - Extended version with pandas-based financial analysis.

## How to run

The following PowerShell commands assume uv is installed and you are starting from the group repository root.

### Part 1

    Push-Location members/leo/part1
    uv run --no-project budget.py --file data/sample_transactions.csv summary
    Pop-Location

### Part 2

    Push-Location members/leo/part2
    uv run --no-project --python 3.12 --with-requirements requirements.txt python budget.py --file data/sample_transactions.csv analyze
    Pop-Location

## Features I am most proud of

- Using Decimal throughout the financial model in Part 2 to maintain monetary precision.
- Handling multiple currencies separately to avoid misleading financial totals.
- Detecting invalid records and duplicate transaction IDs without modifying the original CSV.
- Generating monthly financial summaries and expense rankings using pandas.
- Supporting verified backups and 24 automated tests in Part 2.

## Known limitations

- Fixed transaction categories and supported currencies (EUR, USD and GBP).
- No exchange-rate conversion.
- Single-user CSV storage without concurrent access management.
- Command-line interface only.

Further documentation, design decisions and testing instructions are available in each project's README.
