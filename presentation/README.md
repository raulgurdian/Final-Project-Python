# Presentation: 6 minutes

| File | What it is |
|---|---|
| `index.html` | The deck. Open it in Chrome, Edge or Firefox. It works **offline**: reveal.js and the fonts are in `lib/`. |
| `Budget_Manager_Final_Presentation.pdf` | The same 15 slides as a PDF (the demo video as a still page), for Blackboard |
| `DEMO_SCRIPT.md` | The demo: what to say while the video plays, and the live run if someone asks |
| `demo/` | The demo video played on slide 8 (`demo.cast`), the script that records it, and the one-key live runner (`run_demo.py`) |
| `export_pdf.js` | Rebuilds the PDF after you edit the slides |

## Time plan (360 seconds)

| # | Slide | Time | Speaker |
|---|---|---|---|
| 0 | Title | (walking up) | Raul |
| 1 | The short answer: our approach | 25 s | Raul |
| 2 | How we compared: the 17-error file | 50 s | Eric |
| 3 | Choosing the base: Eric vs Pablo | 35 s | Raul |
| 4 | Software design: five modules | 50 s | Leo |
| 5 | One idea from every member | 30 s | Nicolas |
| 6 | Key decisions and trade-offs | 25 s | Nicolas |
| 7 | Challenges and lessons learned | 55 s | Alifa |
| 8 | Demo: 60 s video of the real program, explained live | 70 s | Pablo |
| 9 | Takeaway, thank you | 15 s | Pablo |
| | Buffer | 5 s | |
| | **Total** | **360 s** | |

Per person: Raul 60 s · Eric 50 s · Leo 50 s · Nicolas 55 s · Alifa 55 s · Pablo 85 s (includes the demo).
Change the speakers freely: the name in the bottom-left corner of each slide comes from
`data-speaker="..."` on that slide's `<section>`.

Slides A1–A4 after the takeaway are **backup for questions** and are not presented.

## How the brief maps to the slides

| The brief asks for | Slides |
|---|---|
| Software design and justification | 4 (design), 6 (decisions with their costs) |
| Compare the alternatives, explain why we selected or improved one version | 2 (comparison), 3 (why Pablo's), 5 (what we merged), A1, A3 |
| Challenges and lessons learned | 7 |
| Brief demonstration | 8 (video of the real program), live run on request with `demo/run_demo.py` |

## Presenting

| Key | Does |
|---|---|
| `→` / `Space` / clicker | next step (bullets appear one by one) |
| `←` | back |
| `S` | **speaker view**: your script, the next slide and a timer in a separate window |
| `F` | full screen |
| `Esc` / `O` | overview of all slides |
| `B` | black screen (pause) |
| click the video | pause / play the demo on slide 8 (`Space` would go to the next slide) |

Every slide has its full script in the speaker notes (press `S`). Each speaker's
notes end with the hand-over to the next person.

## Rebuilding the PDF

After editing `index.html` or `theme.css` (needs Node.js, Playwright and Python's `pypdf`):

```bash
node export_pdf.js
```
