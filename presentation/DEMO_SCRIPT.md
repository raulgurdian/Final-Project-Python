# Demo script: 70 seconds (Pablo)

Slide 8 plays a **60-second video of the real program** (recorded from the final version, with
its real output). It starts by itself when the slide opens. Pablo explains it while it plays.
The three labels above the video light up with each step, so you always know where you are.

## Before the presentation

1. Open `presentation/index.html` in Chrome, Edge or Firefox and press `F` for full screen.
   No internet is needed.
2. Practise once with the video: 60 s of video, about 10 s of talking before and after.
3. **Optional (for questions):** in a terminal in the repository folder, start the live runner and
   leave it waiting. If the professor asks to see it running, switch to it (Alt+Tab / Cmd+Tab).

   ```bash
   python -m pip install -r final/requirements.txt
   ```

   ```bash
   python presentation/demo/run_demo.py
   ```

## What to say while it plays

| Time | Label lit | On screen | Say |
|---|---|---|---|
| 0:00 | **1 Check** | `18 rows read, 1 valid, 17 invalid`, then every broken row | "We give it a file with 17 deliberate mistakes. It lists every broken row, with every rule it breaks, and never changes the file. The exit code is 3, so a script knows there were bad rows." |
| 0:18 | **2 Share** | `EUR food 174.00 1020.00 17.06` | "We filter on food. Food is 17 percent of October's euro spending, not 100 percent, because we divide by all of that month's expenses. Euros and dollars are never added together." |
| 0:36 | **3 Menu** | `Added T001`, then `error: amount must use '.' for decimals, got '18,50' (18,50 could mean 18.50 or 1850)` | "The menu uses the same rules. We add 18.50 for food and list it. Now 18,50 with a comma: it's rejected, and the message says why." |
| 1:00 | | the video ends | press **→** for the takeaway |

- **Pause:** click the video. Don't press Space, which goes to the next slide.
- **Jump:** click the bar under the video.
- **Going back to slide 8** resumes the video where it stopped.

## If the professor asks to see it live

Switch to the terminal where `run_demo.py` is waiting. Press **Enter** for each step:
1. check
2. summary
3. menu, where you type `1`, `18.50`, Enter, `food`, Enter, Enter, then `2`, then `0`

Or type any command, for example:

```bash
python -m budget_manager --help
```

(The runner sets everything up. Without it, run commands from the `final/` folder with
`PYTHONPATH=src`.)

## If something goes wrong

- **The video doesn't show:** go to appendix slide **A4 (Demo backup output)**, which has the real output as text.
- **No laptop or projector:** the PDF shows the video as a still (page 9) and has A4 (page 15).

## Files

| File | What it is |
|---|---|
| `demo/demo.cast`, `demo/demo-cast.js` | the video (an asciinema terminal recording) played on slide 8 |
| `demo/record_demo.py` | re-records it from the real program after a code change (Linux/macOS, `pip install pexpect`) |
| `demo/run_demo.py` | the one-key live runner (Windows, macOS, Linux) |
