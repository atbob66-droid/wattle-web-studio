#!/usr/bin/env node
// Screenshot a live URL (desktop + phone) for checking a lead's current site.
// Usage: node scripts/screenshot-url.mjs <url> <outPrefix>
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const [url, out = '/tmp/shot'] = process.argv.slice(2);
import fs from 'node:fs'; import path from 'node:path';
fs.mkdirSync(path.dirname(path.resolve(out)), { recursive: true });
let browser;
try { browser = await chromium.launch(); }
catch { browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--headless', '--no-sandbox'] }); }
for (const [name, vp, mobile] of [['desktop', { width: 1366, height: 900 }, false], ['phone', { width: 390, height: 844 }, true]]) {
  const ctx = await browser.newContext({ viewport: vp, isMobile: mobile });
  const page = await ctx.newPage();
  await page.goto(url, { waitUntil: 'load', timeout: 45000 }).catch(e => console.log('load problem:', e.message));
  await page.waitForTimeout(1500);
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth).catch(() => 0);
  await page.screenshot({ path: `${out}-${name}.jpg`, type: 'jpeg', quality: 60 });
  console.log(`${name}: ${out}-${name}.jpg${overflow > 2 ? ` (horizontal overflow ${overflow}px: not mobile friendly)` : ''}`);
  await ctx.close();
}
await browser.close();
