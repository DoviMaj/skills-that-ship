// What a page's CSS animations cost in Electron, shown and minimised. Opens one window for about 40 seconds.
//
//   npx electron animation-cost.js <page.html or http://localhost:...> [--throttle]
//
// Four measurements: shown and minimised, each with the animations running and paused. The gap between running and paused
// is what the animations cost. A minimised page that still costs CPU is not being throttled.
// --throttle  Electron's default (backgroundThrottling on). Without it throttling is off, the case worth checking.
// It uses an empty profile, so a page behind a login shows its login screen.
const { app, BrowserWindow } = require('electron');
const { mkdtempSync } = require('node:fs');
const { tmpdir } = require('node:os');
const path = require('node:path');

const SETTLE_MS = 2000;
const MEASURE_MS = 7000;
const PAUSE_CSS = '*, *::before, *::after { animation-play-state: paused !important; }';
const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

const inputs = process.argv.slice(process.argv.findIndex((value) => path.basename(value) === path.basename(__filename)) + 1);
const target = inputs.find((value) => !value.startsWith('-'));
if (!target) {
  console.error('Give a page: animation-cost.js <file.html or URL> [--throttle]');
  app.exit(1);
}
app.setPath('userData', mkdtempSync(path.join(tmpdir(), 'animation-cost-')));

const cpuSeconds = () => {
  const totals = { GPU: 0, Tab: 0 };
  for (const metric of app.getAppMetrics()) if (metric.type in totals) totals[metric.type] += metric.cpu.cumulativeCPUUsage;
  return totals;
};

async function measure(label) {
  await wait(SETTLE_MS);
  const before = cpuSeconds();
  const startedAt = Date.now();
  await wait(MEASURE_MS);
  const after = cpuSeconds();
  const seconds = (Date.now() - startedAt) / 1000;
  const percent = (type) => `${(((after[type] - before[type]) / seconds) * 100).toFixed(1)}%`.padStart(7);
  console.log(`${label.padEnd(28)} page ${percent('Tab')}   graphics ${percent('GPU')}`);
}

async function run() {
  const window = new BrowserWindow({
    width: 1440, height: 920, show: false,
    webPreferences: { backgroundThrottling: inputs.includes('--throttle') },
  });
  await (/^https?:/.test(target) ? window.loadURL(target) : window.loadFile(path.resolve(target)));
  window.showInactive();
  const endless = await window.webContents.executeJavaScript(`document.getAnimations()
    .filter((animation) => animation.playState === 'running' && animation.effect?.getComputedTiming().iterations === Infinity)
    .map((animation) => animation.animationName ?? 'script animation')`);
  console.log(`Endless animations running: ${endless.length}${endless.length ? ` (${[...new Set(endless)].join(', ')})` : ''}`);
  console.log('CPU in % of one core:');
  await measure('shown, running');
  let pause = await window.webContents.insertCSS(PAUSE_CSS);
  await measure('shown, paused');
  await window.webContents.removeInsertedCSS(pause);
  window.minimize(); // hide() can leave the first window counting as visible; minimising it doesn't
  await wait(SETTLE_MS);
  console.log(`Minimised: the page says it is ${await window.webContents.executeJavaScript('document.visibilityState')}`);
  await measure('minimised, running');
  pause = await window.webContents.insertCSS(PAUSE_CSS);
  await measure('minimised, paused');
}

if (target) app.whenReady().then(run).then(() => app.exit(0), (error) => { console.error(error.message); app.exit(1); });
