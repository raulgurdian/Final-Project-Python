// Rebuild Budget_Manager_Final_Presentation.pdf from index.html.
// Each slide is printed exactly as it looks on screen (all steps shown), then the pages are joined.
// Needs: Node.js with Playwright, and Python with pypdf (pip install pypdf).
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const os = require('os');
const path = require('path');

(async () => {
  const here = __dirname;
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'deck-'));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
  await page.emulateMedia({ media: 'screen' });
  await page.goto('file://' + path.join(here, 'index.html'));
  await page.waitForFunction(() => window.Reveal && Reveal.isReady());
  await page.addStyleTag({ content: '.reveal .controls, .reveal .progress { display: none !important; } @page { size: 1280px 720px; margin: 0; } html, body { width: 1280px; height: 720px; overflow: hidden; }' });
  // every slide, including the recorded demo that sits under slide 8 (h = across, v = down)
  const slides = await page.evaluate(() => Reveal.getSlides().map(s => Reveal.getIndices(s)));
  const total = slides.length;
  const parts = [];
  for (let i = 0; i < total; i++) {
    const { h, v } = slides[i];
    await page.evaluate(([h, v]) => Reveal.slide(h, v, 99), [h, v]);
    await page.waitForTimeout(1500); // let the animations finish
    if (await page.evaluate(() => !!document.querySelector('.present.rec-slide'))) {
      // a PDF can't play the recording: show it paused right after the check output
      await page.evaluate(() => window.demoPlayer.seek(16).then(() => window.demoPlayer.pause()));
      await page.waitForTimeout(1500);
    }
    const file = path.join(tmp, String(i).padStart(2, '0') + '.pdf');
    await page.pdf({ path: file, width: '1280px', height: '720px', printBackground: true, pageRanges: '1' });
    parts.push(file);
  }
  await browser.close();
  const out = path.join(here, 'Budget_Manager_Final_Presentation.pdf');
  execFileSync('python3', ['-c', 'import sys; from pypdf import PdfWriter; w = PdfWriter(); [w.append(f) for f in sys.argv[2:]]; w.write(sys.argv[1])', out, ...parts]);
  console.log(`Wrote ${out} (${total} pages)`);
})();
