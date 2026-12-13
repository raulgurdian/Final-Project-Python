# Group Budget Manager: presentation script (5 minutes)

The whole talk, slide by slide: what to say, how long, and when to click.
The same text is in the slide's speaker notes (press **S** in the deck).
Speakers are not assigned yet: split the slides however the group decides.

## Timing

| # | Slide | Time | Clock |
|---|---|---|---|
| 0 | Title | 10 s | 0:00 – 0:10 |
| 1 | The short answer | 30 s | 0:10 – 0:40 |
| 2 | How we compared | 30 s | 0:40 – 1:10 |
| 3 | Choosing the base | 30 s | 1:10 – 1:40 |
| 4 | Software design | 30 s | 1:40 – 2:10 |
| 5 | One idea from every member | 30 s | 2:10 – 2:40 |
| 6 | Key decisions and trade-offs | 20 s | 2:40 – 3:00 |
| 7 | Challenges and lessons learned | 30 s | 3:00 – 3:30 |
| 8 | Demo (video) | 65 s | 3:30 – 4:35 |
| 9 | Takeaway | 15 s | 4:35 – 4:50 |
| | Buffer | 10 s | 4:50 – 5:00 |
| | **Total** | **300 s** | |

About 150 words a minute: each 30-second slide is about 70 words. Practise with a timer.

## Before you start

1. Open `presentation/index.html` in Chrome, Edge or Firefox (no internet needed) and press **F** for full screen.
2. Press **S** to open the speaker view (script, next slide and timer) on the laptop screen.
3. Keys: **→** next, **←** back. Slides 1, 4 and 5 build by themselves; slides 2, 6 and 7 need a click per item (marked **[click]** below).

---

## 0 · Title (10 s, 0:00 – 0:10)

*Say it while the title is up.*

> "Good morning. We are Alifa, Eric, Leo, Nicolas, Pablo and Raul, and this is our Group Budget Manager."

## 1 · The short answer (30 s, 0:10 – 0:40)

*The boxes appear by themselves.*

> "Our answer first: we kept the clearest of the six designs and added the best idea from each member.
>
> We put all six versions in one repository, ran each one's own tests, then ran all six on one shared file with 17 errors.
>
> That told us which version to build on, and what to take from the others."

## 2 · How we compared (30 s, 0:40 – 1:10)

*3 clicks, one per card on the right.*

> "Every version passed its own tests, so tests alone could not tell them apart.
>
> **[click]** So we made one file where each row breaks exactly one rule: a wrong date, a capital E, a decimal comma, a duplicate id. The bars show how many each caught.
>
> **[click]** All six already agreed on the core idea: flag bad data, never fix it silently.
>
> **[click]** But one extra comma in a row stopped three versions completely."

## 3 · Choosing the base (30 s, 1:10 – 1:40)

> "The top scorer was Eric's version, with all 17. But it is almost 1,900 lines and eleven commands: too much to explain in five minutes, and too much for the whole group to defend.
>
> Pablo's caught 16 of 17, is three and a half times smaller, and has five modules with one job each. Its one miss was a one-line fix.
>
> So we chose clarity, and then made it stronger."

## 4 · Software design (30 s, 1:40 – 2:10)

*The diagram builds by itself.*

> "The data flows left to right. storage reads the file and keeps every value as text, so nothing changes by accident.
>
> validation holds every rule, once, and what you type in the menu goes through the same rules as the file.
>
> analysis is pure pandas: a table goes in, a new table comes out. cli is the only part that talks to the user.
>
> So the file is never changed, and every calculation can be tested."

## 5 · One idea from every member (30 s, 2:10 – 2:40)

*The cards appear by themselves.*

> "Pablo's version is the base. From Eric we took the ID rule, which fixed the one error Pablo's missed, and messages that say what to fix.
>
> From Raul, the check command with exit codes. From Nicolas, the numbered menu.
>
> Leo's single function for building transactions and Alifa's installable command were already part of the design.
>
> Result: all 17 errors caught, and 83 tests instead of 69."

## 6 · Key decisions and trade-offs (20 s, 2:40 – 3:00)

*4 clicks, one per row.*

> "Every choice had a cost, and we wrote it down.
>
> **[click]** If an id appears twice, we exclude both copies.
>
> **[click]** 'Expense' with a capital E is rejected, but explained.
>
> **[click]** A share is divided by all expenses, or it would always be 100 percent.
>
> **[click]** And we never add euros and dollars together."

## 7 · Challenges and lessons learned (30 s, 3:00 – 3:30)

*4 clicks, one per card.*

> **[click]** "One extra comma stopped three of our six versions. Lesson: test with messy data, not only clean data.
>
> **[click]** All versions passed their own tests, yet they disagreed: tests only check what you thought of.
>
> **[click]** We argued about fixing 'eur' to 'EUR'. We chose to reject it with a clear message: a clear error beats a silent fix.
>
> **[click]** And with six codebases, we decided with evidence, not by who wrote the most code."

## 8 · Demo (video) (65 s, 3:30 – 4:35)

*The video starts by itself and lasts 60 s; the labels above it light up with each step.*

> **Intro, 5 s:** "Here is the final version running: a recording of the real program."
>
> **0:00 CHECK:** "We give it a file with 17 deliberate mistakes. It lists every broken row with every rule it breaks, and never changes the file. Exit code 3 tells a script there were bad rows."
>
> **0:18 SHARE:** "We filter on food. Food is 17 percent of October's euro spending, not 100 percent, because we divide by all of that month's expenses. Euros and dollars are never added together."
>
> **0:36 MENU:** "The menu uses the same rules. We add 18.50 for food and list it. Now 18,50 with a comma: it is rejected, and the message says why: it could mean 18.50 or 1850."

## 9 · Takeaway (15 s, 4:35 – 4:50)

> "To sum up: clear design first, then everyone's best idea. It catches all 17 errors and passes 83 tests. Thank you, we are happy to take questions."

**During the video:** to pause, click it (don't press Space: that goes to the next slide). Click the bar under it to jump. When it ends, press **→**.

---

## If the professor asks to see it live

Before the talk, in a terminal in the repository folder:

```bash
python -m pip install -r final/requirements.txt
```

```bash
python presentation/demo/run_demo.py
```

Leave it waiting. If asked, switch to it (Alt+Tab / Cmd+Tab) and press **Enter** for each step:
1. check
2. summary
3. menu, where you type `1`, `18.50`, Enter, `food`, Enter, Enter, then `2`, then `0`

## If something goes wrong

- **The video doesn't show:** appendix slide **A4 (Demo backup output)** has the real output as text.
- **No laptop or projector:** use the PDF. The video is a still on page 9, and A4 is page 15.
- **Questions:** appendix slides A1–A4 (full comparison, exit codes, what we didn't merge, demo output).
