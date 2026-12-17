// Clicks through the web preview and saves screenshots of every Etap 1 screen.
// Usage: start `uv run python scripts/web_preview.py --port 8550` with an empty
// DZIEN_DB_PATH, then run `node scripts/screenshots.mjs <output-dir>`.
import { createRequire } from 'node:module';
import { mkdirSync } from 'node:fs';
import path from 'node:path';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const BASE = process.env.PREVIEW_URL ?? 'http://127.0.0.1:8550';
const OUT = process.argv[2] ?? 'screenshots';
const pad = (n) => String(n).padStart(2, '0');
const now = new Date();
const TODAY = `${now.getFullYear()}-${pad(now.getMonth() + 1)}-${pad(now.getDate())}`;
mkdirSync(OUT, { recursive: true });

const browser = await chromium.launch();
const context = await browser.newContext({
  viewport: { width: 390, height: 844 },
  deviceScaleFactor: 2,
  locale: 'pl-PL',
});
const page = await context.newPage();
const errors = [];
page.on('pageerror', (e) => errors.push(e.message));

async function open(route) {
  await page.goto(BASE + route);
  await page.waitForSelector('flt-semantics-placeholder', { state: 'attached', timeout: 30000 });
  await page.waitForTimeout(2500);
  await page.evaluate(() => document.querySelector('flt-semantics-placeholder')?.click());
  await page.waitForTimeout(800);
}
const settle = (ms = 900) => page.waitForTimeout(ms);
const shot = async (name) => {
  await settle(600);
  await page.screenshot({ path: path.join(OUT, `${name}.png`) });
  console.log('saved', name);
};
const tap = async (name, options = {}) => {
  const role = options.role ?? 'button';
  await page.getByRole(role, { name, exact: options.exact ?? false }).first().click();
  await settle(options.wait ?? 900);
};
const fill = async (labelStart, text) => {
  const input = page.locator(`input[aria-label^="${labelStart}"]`).first();
  await input.click();
  await page.keyboard.type(text, { delay: 20 });
  await settle(300);
};

// 1. Today, empty
await open('/');
await shot('01-dzis-ciemny-mono');

// 2. New task: validation, then two tasks
await open(`/add-task/${TODAY}`);
await tap('Dodaj do planu');
await shot('02-zadanie-walidacja');
await fill('Nazwa', 'Zakupy na tydzień');
await fill('Godzina', '18:30');
await tap('Dodaj do planu', { wait: 1500 });
await open(`/add-task/${TODAY}`);
await fill('Nazwa', 'Przygotuj lunch na jutro');
await tap('Dodaj do planu', { wait: 1500 });

// 3. Today with the day plan; tick the first task
await open('/');
await page.mouse.move(195, 500);
await page.mouse.wheel(0, 2000);
await settle();
await tap('Oznacz jako zrobione', { role: 'checkbox', wait: 1200 });
await shot('03-dzis-plan-dnia');

// 4. Calendar (month, week) and a day opened from it
await open('/calendar');
await shot('04-kalendarz-miesiac');
await tap('Tydzień');
await shot('05-kalendarz-tydzien');
await open(`/calendar/${TODAY}`);
await shot('06-dzien-z-kalendarza');

// 5. Training and food tabs
await open('/workouts');
await shot('07-trening');
await open('/nutrition');
await shot('08-jedzenie');

// 6. Onboarding (goal) and profile
await open('/onboarding');
await tap('Siła');
await shot('09-onboarding-cel');
await open('/profile');
await shot('10-profil');

// 7. Style variants on Today
await tap('Kolorowy', { wait: 1200 });
await open('/');
await shot('11-dzis-ciemny-kolorowy');
await open('/profile');
await tap('Jasny', { wait: 800 });
await tap('Monochrom', { wait: 1200 });
await open('/');
await shot('12-dzis-jasny-mono');
await open('/profile');
await tap('English', { wait: 1200 });
await open('/');
await shot('13-today-english');
await open('/profile');
await tap('Polski', { wait: 800 });
await tap('Ciemny', { wait: 800 });

if (errors.length) console.log('page errors:', errors.join('\n'));
await browser.close();
