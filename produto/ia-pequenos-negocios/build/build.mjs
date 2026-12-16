// Gera o PDF do ebook: node build/build.mjs  (AUTOR="Seu Nome" opcional)
import { execFileSync } from 'node:child_process';
import { readdirSync, writeFileSync, mkdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const autor = process.env.AUTOR || 'Davi Passos';
const manus = join(root, 'manuscrito');
const files = readdirSync(manus).filter(f => f.endsWith('.md')).sort().map(f => join(manus, f));
const body = execFileSync('pandoc', ['-f', 'markdown+hard_line_breaks', '-t', 'html5', ...files], { encoding: 'utf8' })
  .replaceAll('AUTOR_PLACEHOLDER', autor)
  .replaceAll('LINK_DESAFIO_PLACEHOLDER', process.env.LINK_DESAFIO || 'na área de membros, junto com este PDF');

const html = `<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>IA para Pequenos Negócios em 10 Passos</title>
<link rel="stylesheet" href="estilo.css"></head><body>${body}
<script>
  document.querySelectorAll('colgroup').forEach(c => c.remove());
  // Sumário com numeração dos passos
  const p = [...document.querySelectorAll('p')].find(e => e.textContent.trim() === 'TOC_PLACEHOLDER');
  const ul = document.createElement('ul'); ul.className = 'toc'; let n = 0;
  document.querySelectorAll('h1:not(.unlisted)').forEach(h => {
    const num = h.classList.contains('unnumbered') ? '' : String(++n);
    ul.insertAdjacentHTML('beforeend', '<li><span class="n">' + num + '</span><span class="t">' + h.textContent + '</span></li>');
  });
  p.replaceWith(ul);
</script></body></html>`;
const out = join(root, 'build');
writeFileSync(join(out, 'ebook.html'), html);
mkdirSync(join(root, 'dist'), { recursive: true });

const browser = await chromium.launch();
const page = await browser.newPage();
await page.goto('file://' + join(out, 'ebook.html'));
await page.evaluate(() => document.fonts.ready);

await page.evaluate(() => document.body.className = 'only-cover');
await page.pdf({ path: join(out, 'capa.pdf'), width: '148mm', height: '210mm', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });

await page.evaluate(() => document.body.className = 'no-cover');
await page.pdf({
  path: join(out, 'miolo.pdf'), width: '148mm', height: '210mm', printBackground: true,
  margin: { top: '17mm', right: '17mm', bottom: '19mm', left: '17mm' },
  displayHeaderFooter: true, headerTemplate: '<span></span>',
  footerTemplate: '<div style="width:100%;font-family:Inter,Arial,sans-serif;font-size:6.5px;letter-spacing:.06em;color:#8b877d;padding:0 17mm;display:flex;justify-content:space-between"><span>IA PARA PEQUENOS NEGÓCIOS EM 10 PASSOS</span><span class="pageNumber"></span></div>',
});
await browser.close();
execFileSync('pdfunite', [join(out, 'capa.pdf'), join(out, 'miolo.pdf'), join(root, 'dist', 'IA-para-Pequenos-Negocios.pdf')]);
console.log('ok:', join(root, 'dist', 'IA-para-Pequenos-Negocios.pdf'));
