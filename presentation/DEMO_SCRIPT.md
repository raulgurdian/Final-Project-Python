# Live demo script: 70 seconds (Pablo)

## Before the presentation (set up once, test the day before)

1. Open a terminal in the `final/` folder. Make the font **large** (Cmd/Ctrl and `+` three or four times).
2. Install and point Python at the code:

   ```bash
   python -m pip install -r requirements.txt
   ```

   ```bash
   export PYTHONPATH=src
   ```

   (Windows PowerShell: `$env:PYTHONPATH = "src"`. On some Macs use `python3`.)
3. Delete any old demo file so the menu starts with an empty ledger: `rm -f demo.csv`
4. Type the three commands below once to check they work, then clear the screen (`clear`).
5. Keep the deck open on slide 8 in another window, to switch back for the takeaway.

## During the demo

### 1. Data quality (about 25 s)

```bash
python -m budget_manager --file data/invalid_every_rule.csv check
```

**Point at:** `18 rows read, 1 valid, 17 invalid`, then two or three lines, for example
`kind has the wrong upper/lower case: write 'expense'` and `id must be 'T' followed by at least 3 digits`.

**Say:** "Every broken row, with every rule it breaks. The file itself is never changed."

Optional, if there's time: `echo $?` shows `3`, the exit code that tells a script "the file has invalid rows".

### 2. Correct share with a filter (about 20 s)

```bash
python -m budget_manager --file data/sample_transactions.csv summary --month 2026-10 --category food
```

**Point at:** the `Expense ranking` line `EUR food 174.00 1020.00 17.06`.

**Say:** "Food is 17 percent of October's euro spending, not 100 percent: we divide by *all*
expenses of the month, even when only food is shown. Euros and dollars are never added together."

### 3. The menu and a clear error (about 25 s)

```bash
python -m budget_manager --file demo.csv
```

| Type | Screen shows |
|---|---|
| `1`, then `18.50`, Enter, `food`, Enter, Enter | `Added T001` |
| `2` | `T001  <today>  expense  food  18.50 EUR` |
| `1`, then `18,50`, Enter, `food`, Enter, Enter | `error: amount must use '.' for decimals, got '18,50' (18,50 could mean 18.50 or 1850)` |
| `0` | quits |

**Say:** "The menu uses the same rules as the commands. A decimal comma is rejected, and the
message says why: it could mean 18.50 or 1850."

## If something goes wrong

- **Command not found / module not found:** you are not in `final/`, or `PYTHONPATH` is not
  set. Don't fix it live: switch to the deck, press `Esc`, open slide **A4 (Demo backup
  output)** and talk through the real output there.
- **Running out of time:** skip step 2. Steps 1 and 3 show the most.
- **No laptop or projector issue:** the PDF has the same backup slide (page 15).
