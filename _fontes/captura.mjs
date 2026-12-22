// Captura telas reais de ferramentas pelo Chrome DevTools Protocol (Edge headless ou app Electron).
// Uso: node captura.mjs <roteiro.json>
// O roteiro tem {exe, args[], port, steps[]}; cada passo: {nav}, {wait}, {eval}, {click:[x,y]}, {key:{...}}, {type}, {shot}, {probe}.
import { spawn, spawnSync } from 'node:child_process';
import { readFileSync, writeFileSync } from 'node:fs';

const roteiro = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const proc = spawn(roteiro.exe, roteiro.args, { stdio: 'ignore', detached: false });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function alvo() {
  for (let i = 0; i < 60; i++) {
    try {
      const lista = await (await fetch(`http://127.0.0.1:${roteiro.port}/json/list`)).json();
      const p = lista.find((t) => t.type === 'page' && (!roteiro.match || t.url.includes(roteiro.match)));
      if (p) return p.webSocketDebuggerUrl;
    } catch {}
    await sleep(1000);
  }
  throw new Error('alvo não encontrado');
}

let id = 0;
const pend = new Map();
const ws = new WebSocket(await alvo());
await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id && pend.has(d.id)) { pend.get(d.id)(d); pend.delete(d.id); } };
const cdp = (method, params = {}) => new Promise((r) => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });

await cdp('Page.enable');
await cdp('Runtime.enable');
if (roteiro.viewport) await cdp('Emulation.setDeviceMetricsOverride', { ...roteiro.viewport, deviceScaleFactor: roteiro.scale || 1, mobile: false });

for (const s of roteiro.steps) {
  if (s.nav) { await cdp('Page.navigate', { url: s.nav }); }
  if (s.wait) await sleep(s.wait);
  if (s.eval) { const r = await cdp('Runtime.evaluate', { expression: s.eval, returnByValue: true, awaitPromise: true }); console.log('eval:', JSON.stringify(r.result?.result?.value ?? r.result?.exceptionDetails?.text ?? null).slice(0, 3000)); }
  if (s.clickEval) {
    const r = await cdp('Runtime.evaluate', { expression: s.clickEval, returnByValue: true });
    s.click = r.result?.result?.value;
    console.log('clickEval:', JSON.stringify(s.click));
  }
  if (s.click) {
    const [x, y] = s.click;
    for (const type of ['mouseMoved', 'mousePressed', 'mouseReleased']) await cdp('Input.dispatchMouseEvent', { type, x, y, button: 'left', clickCount: 1 });
    await sleep(400);
  }
  if (s.key) { await cdp('Input.dispatchKeyEvent', { type: 'keyDown', ...s.key }); await cdp('Input.dispatchKeyEvent', { type: 'keyUp', ...s.key }); await sleep(300); }
  if (s.type) { await cdp('Input.insertText', { text: s.type }); await sleep(300); }
  if (s.shot) {
    const r = await cdp('Page.captureScreenshot', { format: 'png', ...(s.clip ? { clip: { ...s.clip, scale: 1 } } : {}) });
    writeFileSync(s.shot, Buffer.from(r.result.data, 'base64'));
    console.log('shot:', s.shot);
  }
}
ws.close();
spawnSync('taskkill', ['/PID', String(proc.pid), '/T', '/F']);
process.exit(0);
