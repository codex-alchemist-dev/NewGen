const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1400, height: 1000 } });
  await p.goto('http://localhost:8765/Intel/Eventide/SKU/X9-599HKX/', { waitUntil: 'networkidle' });
  await p.waitForTimeout(1500);
  const wrap = await p.$('.ev-diemap-svg-wrap');
  await wrap.screenshot({ path: '/tmp/die/diemap_x9.png' });
  const svg = await p.$eval('.ev-diemap-svg-wrap', e => e.innerHTML);
  require('fs').writeFileSync('/tmp/die/diemap_x9.svg', svg);
  await b.close();
})();
