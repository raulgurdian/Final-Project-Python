# Design rationale: final group version

**Cleaning decision: duplicate ids.** When several rows share an id, all of them are left
out of the analysis and reported with their row numbers. Keeping the first would let the
order of the file decide, and keeping them all could count one payment twice. The cost is
that a real expense is missing from the totals until the file is corrected, so the warning
names every row involved.

**Architectural choice: one set of rules, with pandas around it.** `validation.py` checks a
typed transaction (`add`) and every row of a file with the same functions, so the two paths
cannot disagree. pandas reads the file, finds duplicates and does all the calculations. The
cost is that rows are checked one by one, which is slower than column operations but
irrelevant for a personal budget.

| Module | Job |
|---|---|
| `models.py` | what a transaction is, and the allowed values |
| `validation.py` | decide which rows are valid, and why not |
| `storage.py` | read and write CSV files |
| `analysis.py` | calculate with DataFrames |
| `services.py` | add and undo |
| `cli.py` | read arguments or menu choices, call the others, print |

**What the final version changed, and why it still fits this design.** Every improvement
taken from the other submissions went into the module that already owned that job:
the stricter id check and the clearer messages (Eric) are in `validation.py`, so typed
input and files get them at the same time; the `check` command, the exit codes (Raul) and
the menu (Nicolas) are in `cli.py`, and the menu only builds the same arguments as the
commands, so it cannot disagree with them. No rule was written twice.

The other decisions and their trade-offs, including how the group chose this base, are in
[DECISIONS.md](DECISIONS.md).
