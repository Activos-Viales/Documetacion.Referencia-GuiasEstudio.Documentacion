// Medición de los criterios del Knowledge (§5.2 y §6) sobre el contenido v1 con el puente simulado, a 360 × 800.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require(process.env.PLAYWRIGHT_CORE);
const TIPOS = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css',
    '.json': 'application/json', '.wasm': 'application/wasm', '.dat': 'application/octet-stream', '.png': 'image/png' };
function servir(raiz, puerto) {
    const s = http.createServer((q, r) => {
        const ruta = decodeURIComponent(new URL(q.url, 'http://x').pathname);
        let a;
        if (ruta === '/_framework/hybridwebview.js') a = process.env.SIM;
        else if (ruta.startsWith('/sim/definiciones/')) a = path.join(process.env.DEFINICIONES, ruta.slice('/sim/definiciones/'.length));
        else a = path.join(raiz, ruta);
        if (!fs.existsSync(a) || fs.statSync(a).isDirectory()) a = path.join(raiz, 'index.html');
        r.writeHead(200, { 'Content-Type': TIPOS[path.extname(a)] || 'application/octet-stream', 'Cache-Control': 'no-store' });
        fs.createReadStream(a).pipe(r);
    });
    return new Promise(l => s.listen(puerto, '127.0.0.1', () => l(s)));
}
// Sonda: el menú ⋮ abierto, ¿se ve? (ancho de la serie 412 y teléfono 360)
const navegador = await chromium.launch({ args: ['--no-sandbox'] });
const servidor = await servir(process.env.V1, 5102);
try {
  for (const ancho of [412, 360]) {
    const ctx = await navegador.newContext({ viewport: { width: ancho, height: 800 }, deviceScaleFactor: 1, locale: 'es-AR' });
    const p = await ctx.newPage();
    await p.goto('http://127.0.0.1:5102/formulario?reiniciar=1&definicion=1', { waitUntil: 'load' });
    await p.waitForSelector('[data-testid=menu-mas]', { timeout: 60000 });
    await p.click('[data-testid=menu-mas]'); await p.waitForTimeout(300);
    const m = await p.evaluate(() => {
      const d = document.querySelector('details.fc-menu'), panel = document.querySelector('.fc-menu__panel'), h = document.querySelector('header.fc-cabecera');
      const op = document.querySelector('[data-testid=menu-diagnostico]'); const r = op.getBoundingClientRect(), hr = h.getBoundingClientRect();
      const enPunto = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
      return { abierto: d.open, overflowCabecera: getComputedStyle(h).overflow, altoCabecera: Math.round(hr.height),
               diagnostico: [Math.round(r.top), Math.round(r.bottom)], visibleDentroDeLaCabecera: r.bottom <= hr.bottom,
               enElPunto: enPunto ? enPunto.tagName.toLowerCase() + '.' + enPunto.className + ' testid=' + (enPunto.closest('[data-testid]')?.dataset.testid ?? '') : null };
    });
    console.log(`ancho ${ancho}: ${JSON.stringify(m)}`);
    await ctx.close();
  }
} finally { await navegador.close(); servidor.close(); }
