# Decision log: final group version

Part A records how the group built the final version. Part B keeps the design decisions
from Pablo's submission, which is the base. Each decision lists the alternative and the cost.

## A. Group decisions (made when comparing the six submissions)

| # | Decision | Alternative | Why | Cost |
|---|---|---|---|---|
| G1 | Build on Pablo's version | Eric's (most complete), or a mix of all six | Pablo's is about 530 lines, 3.5 times smaller than Eric's, and caught 16 of 17 broken rows against Eric's 17. Its design fits on one slide and its decisions were already written down | No edit, delete or `Decimal` money, which Eric's had |
| G2 | Reject wrong case and extra spaces (`Expense`, `eur`, ` food`) | Accept them quietly, as Leo's and Nicolas's did | Matches the group's shared rule: never silently fix data | Typing is less forgiving, so the messages say exactly what to change |
| G3 | IDs must look like `T001` (from Eric) | Any text without spaces (Pablo's original) | `X15` passed as a valid id, so a typo could hide a duplicate | Files with other id styles must be renamed |
| G4 | Explain near-misses in the message (from Eric) | Only "must be one of ..." | The user sees *what* to fix: case, spaces, or a decimal comma that could mean 18.50 or 1850 | A few more lines in `validation.py` |
| G5 | A `check` command with its own exit code (from Raul) | Only warnings printed during `summary` | A script, or a person, can tell "this file has bad rows" (3) apart from "this file cannot be used" (1) | One more command to learn; exit code 2 stays reserved for argparse's usage errors |
| G6 | A numbered menu (from Nicolas) that runs the same code as the commands | No menu, or a menu with its own logic | Easier for a first-time user and for the live demo; reusing the commands means no second set of rules | About 50 lines in `cli.py` |
| G7 | Run on Python 3.10+ and pandas 2.0+ | Keep Python 3.14 / pandas 3.1 | The program uses nothing newer, and it must run on every member's laptop | None found: the tests pass on both |
| G8 | Not merged: edit/delete (Eric), import (Alifa), a separate part 1 / part 2 layout (Leo) | Merge everything | Each would add size without changing the core story, and undo already covers the most common correction | Those features exist only in the individual versions |

## B. Design decisions from Pablo's version

These come from Pablo's submission. His original file, which also says who made each
decision, is kept unchanged in [`../members/pablo/DECISIONS.md`](../members/pablo/DECISIONS.md).

| # | Decision | Alternative | Why | Cost |
|---|---|---|---|---|
| 1 | Leave out every row that shares an id | Keep the first, or keep all with a warning | Nothing says which row is right. All six group members chose this independently | Real money can be missing until the file is fixed |
| 2 | Reuse the same checks for typed input and every row of a file | Rewrite the rules as pandas masks | One set of rules for typed input and files | Slower on very large files |
| 3 | Read everything as text, then validate | Let pandas guess the types | pandas would turn 007 into 7 and the text NA into a missing value | Types are converted in a second step |
| 4 | Read the header as a row, with spare columns | Default `read_csv` | An unquoted 12,50 shifts every column, and in three of the six versions (Alifa, Nicolas, Raul) it stopped the whole analysis | Less obvious code; at most 20 columns |
| 5 | Group by currency in every calculation | Convert to EUR | Conversion needs a rate for each date, which the data does not have | No single total |
| 6 | Group by year-month (`to_period("M")`) | Month number | January 2025 and January 2026 must not be added | None here |
| 7 | With a category filter, divide by all expenses of the period | Divide by the filtered rows | The second option always gives 100% (it did in Eric's version) | The denominator differs from the filtered overview, so it is printed |
| 8 | Extend `summary` and `list` | Add a separate `analyze` command | Two commands could show different totals for one file | Release 1 `summary` output changed |
| 9 | Store a missing share as NaN and show N/A | Show 0% | 0% would mean there were expenses, but none in that category | One row without a category for that currency |
| 10 | Refuse an export that would replace the transaction file | Rename the report | The user should know where the file went | The user must choose another folder |
