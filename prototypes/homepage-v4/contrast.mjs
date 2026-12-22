// Contrast of the dark hero text over the photo + gradient. Hides the text, screenshots, samples the pixels behind each text line.
// Run: node prototypes/homepage-v4/contrast.mjs
import { spawn } from "node:child_process";
import { mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
const HERE = path.dirname(fileURLToPath(import.meta.url));
const chrome = spawn("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", ["--headless=new", "--remote-debugging-port=0", "--hide-scrollbars", `--user-data-dir=${mkdtempSync(path.join(tmpdir(), "c-"))}`, "about:blank"]);
const port = await new Promise(r => chrome.stderr.on("data", d => { const m = /127\.0\.0\.1:(\d+)/.exec(d); if (m) r(m[1]); }));
const page = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === "page");
const ws = new WebSocket(page.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
let id = 0; const wait = new Map();
ws.onmessage = e => { const m = JSON.parse(e.data); wait.get(m.id)?.(m.result); };
const send = (method, params = {}) => new Promise(r => { wait.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
const out = {};
for (const [w, h] of [[320, 640], [390, 844], [768, 1024], [1024, 768], [1440, 900], [1920, 1080]]) {
  await send("Emulation.setDeviceMetricsOverride", { width: w, height: h, deviceScaleFactor: 1, mobile: w < 768 });
  await send("Page.navigate", { url: pathToFileURL(path.join(HERE, "index.html")).href });
  await new Promise(r => setTimeout(r, 900));
  // text lines (not buttons / pill): h1, lede, promise paragraphs
  const rects = (await send("Runtime.evaluate", { returnByValue: true, expression: `(()=>{const o=[];for(const el of document.querySelectorAll('.hh-h1,.hh .lede,.hh-promise')){const r=document.createRange();r.selectNodeContents(el);for(const q of r.getClientRects())o.push([el.className,q.left,q.top+scrollY,q.width,q.height])}document.head.insertAdjacentHTML('beforeend','<style>.hh-wrap *{color:transparent!important}</style>');return o})()` })).result.value;
  const full = await send("Page.captureScreenshot", { captureBeyondViewport: true });
  const res = (await send("Runtime.evaluate", { awaitPromise: true, returnByValue: true, expression: `new Promise(async res=>{const img=new Image();img.src='data:image/png;base64,${full.data}';await img.decode();const c=document.createElement('canvas');c.width=img.width;c.height=img.height;const x=c.getContext('2d');x.drawImage(img,0,0);const L=v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4};const ink=[0x12,0x30,0x2B].map(L);const Li=.2126*ink[0]+.7152*ink[1]+.0722*ink[2];const out={};for(const [k,l,t,wd,ht] of ${JSON.stringify(rects)}){const d=x.getImageData(Math.max(0,Math.floor(l)),Math.max(0,Math.floor(t)),Math.max(1,Math.ceil(wd)),Math.max(1,Math.ceil(ht))).data;const ls=[];for(let i=0;i<d.length;i+=4)ls.push(.2126*L(d[i])+.7152*L(d[i+1])+.0722*L(d[i+2]));ls.sort((a,b)=>a-b);const p=ls[Math.floor(ls.length*.02)];const cr=(p+.05)/(Li+.05);const key=k.split(' ')[0];out[key]=Math.min(out[key]??99,+cr.toFixed(1))}res(out)})` })).result.value;
  out[w + "x" + h] = res;
}
console.log(JSON.stringify(out, null, 1)); chrome.kill(); process.exit(0);
