# Live demo script: 70 seconds (Pablo)

The demo is **live, but nothing long is typed**: a small runner shows each command, runs the
real program, and waits for **Enter**. Only the menu answers (`1`, `18.50`, `food`…) are typed.
If anything fails, the slide under slide 8 (press **↓**) plays a recording of the same run.

## Before the presentation (the day before, and again 10 minutes before)

1. Open a terminal in the **repository folder** (`Final-Project-Python/`). Make the font **large**
   (Ctrl/Cmd and `+` three or four times) and the window full screen.
2. Install once:

   ```bash
   python -m pip install -r final/requirements.txt
   ```

   (On some Macs use `python3` in all commands.)
3. Start the runner and **leave it waiting** on its title screen:

   ```bash
   python presentation/demo/run_demo.py
   ```

4. Open the deck (`presentation/index.html`) in the browser, full screen (`F`).
5. Practise the switch once: **Alt+Tab** (Windows) / **Cmd+Tab** (Mac) to the terminal and back.

## During the demo

On slide 8, say: "Let's see it running." **Alt/Cmd+Tab** to the terminal.

| Press | Screen shows | Say (about 20 s each) |
|---|---|---|
| **Enter** | Step 1: `18 rows read, 1 valid, 17 invalid`, every broken row with its reason, `(exit code 3)` | "Every broken row, with every rule it breaks. The file is never changed, and exit code 3 tells a script there were bad rows." |
| **Enter** | Step 2: `EUR food 174.00 1020.00 17.06` in the Expense ranking | "Food is 17 percent of October's euro spending, not 100 percent, because we divide by *all* that month's expenses. Euros and dollars are never added together." |
| **Enter** | Step 3: the menu | Type the answers in the table below. |

Menu answers in step 3 (each line ends with Enter):

| Type | Screen shows |
|---|---|
| `1`, `18.50`, Enter, `food`, Enter, Enter | `Added T001` |
| `2` | `T001  <today>  expense  food  18.50 EUR` |
| `1`, `18,50`, Enter, `food`, Enter, Enter | `error: amount must use '.' for decimals, got '18,50' (18,50 could mean 18.50 or 1850)` |
| `0` | `Done. Press Enter, then switch back to the slides` |

Say: "The menu uses the same rules. A decimal comma is rejected, and the message says why."
Press **Enter**, then **Alt/Cmd+Tab** back to the deck and go **→** to the takeaway.

## If something goes wrong

- **Anything fails or freezes:** don't debug live. Switch to the deck and press **↓** on slide 8.
  The recording of this exact run starts by itself; talk over it the same way
  (Space pauses it, and the bar lets you jump). Then press **→** for the takeaway.
- **Running out of time:** at step 3, type only `1`, `18,50`, Enter, `food`, Enter, Enter to show the error, then `0`.
- **No laptop or projector:** the PDF has the recording as a still page (page 10).

## Files

| File | What it is |
|---|---|
| `demo/run_demo.py` | the one-key runner (Windows, macOS, Linux) |
| `demo/demo.cast`, `demo/demo-cast.js` | the recording played in the slide |
| `demo/record_demo.py` | re-records it after a code change (Linux/macOS, needs `pip install pexpect`) |
