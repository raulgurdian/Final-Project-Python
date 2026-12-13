# Comparison of the six submissions

Every member's original code is in `members/<name>/`. All six versions run, and every
version's own tests pass.

## How we compared them

1. **Ran each version's own tests.**
2. **Ran every version on the same file**: [`final/data/invalid_every_rule.csv`](../final/data/invalid_every_rule.csv)
   (from Eric's submission). It has 1 valid row and 17 rows that each break one rule: a wrong
   date format, an impossible date, wrong case, an unknown value, a negative or zero
   amount, a decimal comma, 3 decimals, a duplicate id, a missing id, a badly shaped id, an
   extra column, a missing value and a leading space.
3. **Read the code and design notes**, looking at structure, readability, and how the
   reasoning was justified.

## Results

| | Alifa | Eric | Leo | Nicolas | Pablo | Raul |
|---|---|---|---|---|---|---|
| Lines of code (`src/`) | ~500 | ~1,875 | ~510 (part 2) | ~630 | ~530 | ~600 |
| Own tests | 16 (scripts) | 92 | 35 | 22 | 69 | 32 |
| Broken rows caught | 10 / 16* | **17 / 17** | 14 / 17 | 12 / 16* | 16 / 17 | 15 / 16* |
| Row with an extra column | stops the whole analysis | reported | reported | **crashes** (traceback) | reported | rejects the whole file |
| Wrong case / spaces (`Expense`, `eur`, ` food`) | accepted | rejected | accepted | accepted | rejected | rejected |
| Main miss | accepts currency `XYZ`; `X15` id; 3 decimals | share always 100% with a category filter | quietly accepts case/spaces | 3 decimals | `X15` id | 3 decimals (`18.555`) |
| Money | float (shows `69.555`) | `Decimal` / cents | `Decimal` | float, rounded | float, rounded | float, rounded |
| Commands | add, list, summary, import, backup, analyze, filter, export | add, edit, delete, list, summary, validate, backup, categories, analyse, filter, export, menu | add, list, summary, analyze, backup, undo | add, list, report, undo, menu, analyse, filter, export | add, undo, list, summary, export | menu + check, analyze, export |

\* These versions could not read the full file because of the extra-column row, so they
were scored on the other 16 rows.

Accepting wrong case and spaces was a deliberate choice in Leo's and Nicolas's versions (it
is in their design notes), not an oversight.

## Scores (1 = weak, 5 = strong)

| Criterion | Alifa | Eric | Leo | Nicolas | Pablo | Raul |
|---|---|---|---|---|---|---|
| Correctness | 2 | 5 | 4 | 3 | 4 | 4 |
| Structure (one job per module) | 4 | 5 | 4 | 4 | 5 | 4 |
| Error handling | 2 | 5 | 4 | 2 | 5 | 4 |
| Readability / easy to explain | 4 | 3 | 4 | 4 | 5 | 4 |
| Tests | 2 | 5 | 4 | 3 | 5 | 4 |
| Features | 4 | 5 | 3 | 4 | 3 | 3 |
| Justification of decisions | 4 | 5 | 4 | 4 | 5 | 4 |
| **Total (/35)** | **22** | **33** | **27** | **24** | **32** | **27** |

## Strongest element of each version

- **Alifa:** the widest Release 1 command set (`import`, `backup`) and a proper
  `pyproject.toml`, so it installs as a command.
- **Eric:** the most correct and complete version: 17/17, exact money, edit/delete, and
  tests that check each module only does its own job. Clear messages that say *why* a
  value is wrong.
- **Leo:** one function (`make_transaction`) builds every transaction, from typed input
  and from files, so both releases apply the same rules. A recorded test evidence log.
- **Nicolas:** a numbered interactive menu, and `add`/`undo` refuse to save when the file has
  bad rows (his fix from the Practice 1 feedback).
- **Pablo:** the clearest design (five modules, one job each), reading every value as text
  so pandas cannot change it, the correct share denominator under a category filter, and
  a decision log with the alternative and cost of each choice.
- **Raul:** a separate `check` command with exit codes that tell "bad rows" apart from
  "unusable file", and every broken rule listed per row.

## What all six agreed on, independently

- **Flag bad data, never fix it.**
- **A duplicate id excludes every copy**, because nothing says which one is real.
- **Never add different currencies together.**
- **Validation lives in one module** and is reused by every entry point.

## Alternatives considered

| Design decision | Options seen in the group | What we chose | Why |
|---|---|---|---|
| Base version | Eric's (most complete), Pablo's (clearest), mix of all | **Pablo's** | Nearly as correct (16/17), 3.5× smaller, easiest to explain and defend |
| Wrong case / spaces | Accept quietly (Leo, Nicolas) vs reject (Eric, Pablo, Raul) | **Reject, but explain** | Never silently fix data; Eric's messages say what to change |
| Id format | Any text (Pablo, Alifa) vs `T` + digits (Eric, Raul, Nicolas, Leo) | **`T` + at least 3 digits** | `X15` slipped through Pablo's version |
| Reading the CSV | Default `read_csv` (Alifa, Nicolas, Raul) vs read as text with spare columns (Pablo, Eric) | **Text + spare columns** | The default stopped or crashed on one extra comma |
| Data-quality only | Warnings in the summary vs a separate `check` | **Add `check`** (Raul) | Clear exit code for scripts and a clean demo |
| Interface | Commands only vs commands + menu | **Both** (menu from Nicolas) | The menu reuses the commands, so there are no extra rules |
| Money | float vs `Decimal` | **float, rounded** (kept from Pablo) | Correct to the cent for a personal budget; listed as a known limitation |

## Final decision

> We built on **Pablo's** version because it was nearly as correct as the most complete
> version (Eric's) while being 3.5 times smaller and much easier to explain. We then
> strengthened it with the best idea from each other member: Eric's id check and clearer
> messages, Raul's `check` command and exit codes, and Nicolas's menu. Leo's shared
> transaction function and Alifa's packaging were already part of Pablo's design. The
> final version catches **17 / 17** broken rows and has **83 tests**.

Details: [`final/README.md`](../final/README.md) and [`final/DECISIONS.md`](../final/DECISIONS.md).
