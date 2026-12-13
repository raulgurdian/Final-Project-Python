# Presentation: 5 minutes

| File | What it is |
|---|---|
| `index.html` | The deck. Open it in Chrome, Edge or Firefox. It works **offline**: reveal.js and the fonts are in `lib/`. |
| `Group_Budget_Manager_Presentation.pdf` | The same 15 slides as a PDF (the demo video as a still page), for Blackboard |
| `Group_Budget_Manager_Presentation.pptx` | The same deck for PowerPoint: editable text, speaker notes, and the demo as an embedded video (click it to play) |
| `Presentation_Script.pdf` | The whole talk as a PDF, to share with the group or print |
| `PRESENTATION_SCRIPT.md` | The same script as text (edit this one): what to say on each slide, timing, clicks, and the live run if someone asks |
| `demo/` | The demo video: `demo.mp4` (plays anywhere) and `demo.cast` (played by the HTML deck), the script that records it, and the one-key live runner (`run_demo.py`) |
| `export_pdf.js` | Rebuilds the PDF after you edit the slides |

## Time plan (5 minutes)

| # | Slide | Time |
|---|---|---|
| 0 | Title | 10 s |
| 1 | The short answer: our approach | 30 s |
| 2 | How we compared: the 17-error file | 30 s |
| 3 | Choosing the base: Eric vs Pablo | 30 s |
| 4 | Software design: five modules | 30 s |
| 5 | One idea from every member | 30 s |
| 6 | Key decisions and trade-offs | 20 s |
| 7 | Challenges and lessons learned | 30 s |
| 8 | Demo: 60 s video of the real program, explained live | 65 s |
| 9 | Takeaway, thank you | 15 s |
| | Buffer | 10 s |
| | **Total** | **300 s** |

Speakers are not assigned yet. The full script, slide by slide, is in `PRESENTATION_SCRIPT.md`.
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
| `→` / `Space` / clicker | next step (slides 2, 6 and 7 reveal one item per click) |
| `←` | back |
| `S` | **speaker view**: your script, the next slide and a timer in a separate window |
| `F` | full screen |
| `Esc` / `O` | overview of all slides |
| `B` | black screen (pause) |
| click the video | pause / play the demo on slide 8 (`Space` would go to the next slide) |

Every slide has its script in the speaker notes (press `S`), the same text as `PRESENTATION_SCRIPT.md`.

## Rebuilding the PDF

After editing `index.html` or `theme.css` (needs Node.js, Playwright and Python's `pypdf`):

```bash
node export_pdf.js
```
