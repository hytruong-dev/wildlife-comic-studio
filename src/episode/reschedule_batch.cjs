// Batch reschedule already-uploaded future videos on YouTube Studio in one browser session.
// Usage: node src/episode/reschedule_batch.cjs <plan.json>
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const CH = require('./channel_config.cjs').loadChannel();
const planPath = path.resolve(process.argv[2]);
const jobs = JSON.parse(fs.readFileSync(planPath, 'utf8'));

const studioDate = (iso) => {
  const [y, m, d] = iso.split('-').map(Number);
  return { d, s: CH.studio_locale_date.replace('{d}', d).replace('{m}', m).replace('{y}', y) };
};

async function fixSchedule(page, id, isoDate, hhmm, tag) {
  const { d: D, s: STUDIO_DATE } = studioDate(isoDate);
  await page.goto(`https://studio.youtube.com/video/${id}/edit`, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(6000);
  await page.keyboard.press('Escape').catch(() => {});
  await page.waitForTimeout(400);
  await page.locator('ytcp-video-metadata-visibility #select-button, ytcp-video-metadata-visibility').first().click({ force: true });
  await page.waitForTimeout(2000);
  const visDp = page.locator('#datepicker-trigger').filter({ visible: true });
  if (!(await visDp.count())) {
    try { await page.locator('#second-container-expand-button').filter({ visible: true }).last().click({ timeout: 4000 }); } catch {}
    await page.waitForTimeout(1500);
  }
  await visDp.last().click();
  await page.waitForTimeout(1000);
  const dateIn = page.locator('ytcp-date-picker input, tp-yt-paper-dialog ytcp-date-picker tp-yt-paper-input input').filter({ visible: true }).last();
  await dateIn.click(); await page.keyboard.press('Control+A'); await dateIn.pressSequentially(STUDIO_DATE, { delay: 30 });
  await page.keyboard.press('Enter'); await page.waitForTimeout(1200);
  const timeIn = page.locator('#time-of-day-container input, ytcp-datetime-picker #time-of-day-trigger input').filter({ visible: true }).last();
  await timeIn.click(); await page.keyboard.press('Control+A'); await timeIn.pressSequentially(hhmm, { delay: 40 });
  await page.keyboard.press('Enter'); await page.waitForTimeout(1200);
  const dt = (await visDp.last().innerText()).trim();
  const tv = (await timeIn.inputValue()).trim();
  if (!dt.startsWith(`${D} `) || tv !== hhmm) {
    throw new Error(`${tag} ${id}: schedule mismatch (${dt} ${tv}); expected ${STUDIO_DATE} ${hhmm}`);
  }
  await page.locator('#save-button, ytcp-button:has-text("Xong")').filter({ visible: true }).first().click();
  await page.waitForTimeout(2000);
  const save = page.locator('ytcp-button#save, #save').filter({ visible: true }).first();
  if (await save.count() && (await save.getAttribute('aria-disabled')) !== 'true') {
    await save.click({ timeout: 15000 }).catch(async () => { await page.keyboard.press('Escape'); await save.click({ timeout: 10000 }); });
    await page.waitForTimeout(4000);
  } else {
    await page.keyboard.press('Escape').catch(() => {});
  }
  console.log(`  [OK] ${tag} ${id} -> ${dt} ${tv}`);
  return `${dt} ${tv}`;
}

(async () => {
  const ctx = await chromium.launchPersistentContext(CH.chrome_profile, {
    headless: false, channel: 'chrome', viewport: { width: 1500, height: 900 },
    args: ['--disable-blink-features=AutomationControlled'],
  });
  const page = ctx.pages()[0] || await ctx.newPage();
  try {
    for (const j of jobs) {
      const resPath = path.resolve(j.project, 'upload_result.json');
      const res = JSON.parse(fs.readFileSync(resPath, 'utf8'));
      if (res.date === j.date && res.shorts_date === j.shorts_date && res.time === j.time) {
        console.log(`[SKIP] ${j.key} already at ${j.date} / ${j.shorts_date}`);
        continue;
      }
      console.log(`\n=== ${j.key} (${j.project}) -> long ${j.date} ${j.time} | shorts ${j.shorts_date} ${j.shorts_time}`);
      if (j.long_id) {
        res.long_schedule = await fixSchedule(page, j.long_id, j.date, j.time, 'long');
        res.date = j.date;
        res.time = j.time;
      }
      if (j.shorts_id) {
        res.shorts_schedule = await fixSchedule(page, j.shorts_id, j.shorts_date, j.shorts_time, 'shorts');
        res.shorts_date = j.shorts_date;
        res.shorts_time = j.shorts_time;
      }
      fs.writeFileSync(resPath, JSON.stringify(res, null, 2), 'utf8');
    }
    console.log('\nALL RESCHEDULED SUCCESSFULLY');
  } catch (e) {
    console.error('RESCHEDULE ERROR:', e.message);
    process.exitCode = 1;
  } finally {
    await ctx.close();
  }
})();

