// Druckt das HTML eines Entwurfs als PDF (tools/entwurf-pdf.sh, L#87). Aufruf: node entwurf-pdf.js <html> <pdf> <kopfzeile>
const { chromium } = require('playwright');
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
(async () => {
  const [html, pdf, kopf] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + html, { waitUntil: 'load' });
  await p.pdf({ path: pdf, format: 'A4', printBackground: true, displayHeaderFooter: true,
    headerTemplate: '<div style="font-size:7pt;width:100%;text-align:center;color:#888">' + esc(kopf) + '</div>',
    footerTemplate: '<div style="font-size:8pt;width:100%;text-align:center;color:#555"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
    margin: { top: '20mm', bottom: '18mm', left: '18mm', right: '18mm' } });
  await b.close();
})();
