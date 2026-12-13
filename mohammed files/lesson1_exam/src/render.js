const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + process.argv[2]); await p.waitForFunction(() => window.DONE === true);
  console.log('pages', await p.evaluate(() => window.PAGES), 'overflow', await p.evaluate(() => window.OVERFLOW));
  await p.pdf({ path: process.argv[3], width: '210mm', height: '297mm', printBackground: true, margin: {top:0,bottom:0,left:0,right:0} });
  await b.close();
})();
