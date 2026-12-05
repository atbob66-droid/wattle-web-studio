#!/usr/bin/env node
// Screenshot every page of a site folder (desktop 1366px + phone 390px) and report problems.
// Usage: node scripts/screenshot.mjs leads/<slug>/preview [outDir]
// Output: leads/<slug>/screenshots/<page>-desktop.jpg and <page>-phone.jpg
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const root = path.resolve(process.argv[2] || '.');
const outDir = path.resolve(process.argv[3] || path.join(root, '..', 'screenshots'));
fs.mkdirSync(outDir, { recursive: true });
const types = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.png': 'image/png',
  '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.gif': 'image/gif',
  '.ico': 'image/x-icon', '.xml': 'application/xml', '.txt': 'text/plain', '.json': 'application/json', '.woff2': 'font/woff2' };
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  if (p.endsWith('/')) p += 'index.html';
  const f = path.join(root, p);
  if (!f.startsWith(root) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end('404'); }
  res.writeHead(200, { 'content-type': types[path.extname(f).toLowerCase()] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(res);
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${server.address().port}`;

const pages = [];
(function walk(d) { for (const e of fs.readdirSync(d, { withFileTypes: true })) {
  const full = path.join(d, e.name);
  if (e.isDirectory()) walk(full); else if (e.name.endsWith('.html')) pages.push(path.relative(root, full).split(path.sep).join('/'));
} })(root);
pages.sort();

let browser;
try { browser = await chromium.launch(); }
catch { browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--headless', '--no-sandbox'] }); }
const views = [ { name: 'desktop', viewport: { width: 1366, height: 900 }, isMobile: false },
                { name: 'phone', viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 } ];
const problems = [];
for (const v of views) {
  const ctx = await browser.newContext({ viewport: v.viewport, isMobile: v.isMobile, hasTouch: !!v.hasTouch, deviceScaleFactor: v.deviceScaleFactor || 1 });
  for (const pg of pages) {
    const page = await ctx.newPage();
    const errs = [];
    page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    page.on('pageerror', e => errs.push(String(e)));
    page.on('requestfailed', r => { if (r.url().startsWith(base)) errs.push('failed: ' + r.url().replace(base, '')); });
    await page.goto(`${base}/${pg}`, { waitUntil: 'networkidle', timeout: 45000 }).catch(e => errs.push('load: ' + e.message));
    // trigger lazy images
    await page.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); } window.scrollTo(0, 0); });
    // make sure every image is actually loaded before the full-page shot
    await page.evaluate(async () => {
      document.querySelectorAll('img[loading="lazy"]').forEach(i => { i.loading = 'eager'; });
      await Promise.all([...document.images].map(i => i.complete ? null : new Promise(r => { i.onload = i.onerror = r; setTimeout(r, 8000); })));
      await Promise.all([...document.images].map(i => i.decode ? i.decode().catch(() => null) : null));
    });
    await page.waitForTimeout(400);
    const info = await page.evaluate(() => ({
      overflow: document.documentElement.scrollWidth - window.innerWidth,
      broken: [...document.images].filter(i => i.complete && i.naturalWidth === 0).map(i => i.getAttribute('src')),
      tinyText: [...document.querySelectorAll('p,li,a,span,td')].filter(e => e.offsetParent && parseFloat(getComputedStyle(e).fontSize) < 12 && e.textContent.trim().length > 3).length,
      h1: document.querySelectorAll('h1').length,
    }));
    const name = pg.replace(/\.html$/, '').replace(/\//g, '_');
    await page.screenshot({ path: path.join(outDir, `${name}-${v.name}.jpg`), fullPage: true, type: 'jpeg', quality: 70 });
    if (info.overflow > 2) problems.push(`${pg} [${v.name}]: page is ${info.overflow}px wider than the screen (horizontal scroll)`);
    if (info.broken.length) problems.push(`${pg} [${v.name}]: broken images ${info.broken.join(', ')}`);
    if (v.name === 'phone' && info.tinyText > 3) problems.push(`${pg} [phone]: ${info.tinyText} text elements smaller than 12px`);
    for (const e of errs) problems.push(`${pg} [${v.name}]: ${e}`);
    await page.close();
  }
  await ctx.close();
}
await browser.close();
server.close();
console.log(`Screenshots of ${pages.length} pages saved to ${outDir}`);
if (problems.length) { console.log('PROBLEMS:'); for (const p of [...new Set(problems)]) console.log('  - ' + p); process.exitCode = 1; }
else console.log('No layout problems detected. Now LOOK at the screenshots.');
