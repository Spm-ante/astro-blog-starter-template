import { createRequire } from 'module'; const { chromium } = createRequire('/opt/')('playwright'); const b = await chromium.launch(); const D='/tmp/claude-0/s/708776666246/scratchpad/plan2/';
const p = await (await b.newContext({ viewport: { width: 1120, height: 600 }, deviceScaleFactor: 2 })).newPage();
for (const n of ['0','1','2','3','4']) { await p.goto('file://'+D+n+'.html'); await p.screenshot({ path: D+n+'.png', fullPage: true }); } await b.close();
