// Screenshots + checks for the hero reference. Drives local Chrome over DevTools (Node 22+).
// Run: node prototypes/homepage-v1/shots.mjs
import { spawn } from "node:child_process";
import { writeFileSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
const HERE = path.dirname(fileURLToPath(import.meta.url));
const OUT = path.join(HERE, "../../handoff/pages/homepage-v1/screens");
const chrome = spawn(process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
  ["--headless=new", "--remote-debugging-port=0", "--hide-scrollbars", `--user-data-dir=${mkdtempSync(path.join(tmpdir(), "c-"))}`, "about:blank"]);
const port = await new Promise(r => chrome.stderr.on("data", d => { const m = /127\.0\.0\.1:(\d+)/.exec(d); if (m) r(m[1]); }));
const page = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === "page");
const ws = new WebSocket(page.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
let id = 0; const wait = new Map();
ws.onmessage = e => { const m = JSON.parse(e.data); wait.get(m.id)?.(m.result); };
const send = (method, params = {}) => new Promise(r => { wait.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
const report = {};
for (const [w, h] of [[320, 640], [375, 667], [390, 844], [768, 1024], [900, 800], [1024, 768], [1440, 900]]) {
  await send("Emulation.setDeviceMetricsOverride", { width: w, height: h, deviceScaleFactor: 1, mobile: w < 768 });
  await send("Page.navigate", { url: pathToFileURL(path.join(HERE, "index.html")).href });
  await new Promise(r => setTimeout(r, 900));
  const expr = `(()=>{const b=s=>Math.round(document.querySelector(s).getBoundingClientRect().bottom);return{scrollW:document.documentElement.scrollWidth,pageH:document.documentElement.scrollHeight,h1Bottom:b('.hh-h1'),whatsappBottom:b('.hh-btns .solid'),callBottom:b('.hh-btns .line'),small:[...document.querySelectorAll('a')].filter(a=>a.offsetParent&&a.getBoundingClientRect().height<44).length,broken:[...document.images].filter(i=>!i.naturalWidth).length,h1:document.querySelectorAll('h1').length,fonts:[...document.fonts].filter(f=>f.status==='loaded').length}})()`;
  const r = (await send("Runtime.evaluate", { expression: expr, returnByValue: true })).result.value;
  report[`${w}x${h}`] = r;
  const shot = await send("Page.captureScreenshot", { captureBeyondViewport: true, clip: { x: 0, y: 0, width: w, height: r.pageH, scale: 1 } });
  writeFileSync(path.join(OUT, `hero-${w}.png`), Buffer.from(shot.data, "base64"));
}
writeFileSync(path.join(OUT, "checks.json"), JSON.stringify(report, null, 1));
console.log(JSON.stringify(report)); chrome.kill(); process.exit(0);
