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

// Guion de §5.2, literal, más C-2, C-3, C-20, C-21, C-23 y C-24.
function medir() {
    const op = [...document.querySelectorAll('a,button,input,select,textarea,[role=button],[tabindex]')]
      .filter(e => e.tabIndex >= 0 && !(e.tagName === 'A' && getComputedStyle(e).display === 'inline' && e.closest('p,li,dd,td')));
    const chicos = op.filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.width < 48 || r.height < 48); });
    const recortes = [...document.querySelectorAll('*')].filter(e => {
      const cs = getComputedStyle(e);
      return (e.scrollWidth > e.clientWidth + 1 && cs.overflowX !== 'visible')
          || (e.scrollHeight > e.clientHeight + 1 && cs.overflowY !== 'visible' && cs.overflowY !== 'auto' && cs.overflowY !== 'scroll');
    });
    const hOverflow = document.documentElement.scrollWidth > document.documentElement.clientWidth;
    const sonda = Object.assign(document.createElement('span'), { textContent: 'Ag' });
    document.body.append(sonda); const altoRenglon = sonda.getBoundingClientRect().height; sonda.remove();
    const vv = window.visualViewport, f = document.activeElement?.getBoundingClientRect();
    const campoVisible = !f || !vv || (f.top >= vv.offsetTop && f.bottom <= vv.offsetTop + vv.height);
    const nombre = e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.dataset?.testid ? '[' + e.dataset.testid + ']' : '') + (typeof e.className === 'string' && e.className ? '.' + e.className.trim().split(/\s+/).join('.') : '');
    const caja = e => { const r = e.getBoundingClientRect(); return `${Math.round(r.width)}x${Math.round(r.height)}`; };
    // C-2: lo fijo (position fixed o sticky, sin contar lo anidado) sobre innerHeight.
    const fijos = [...document.querySelectorAll('body *')].filter(e => ['fixed', 'sticky'].includes(getComputedStyle(e).position) && e.getBoundingClientRect().height > 0)
      .filter((e, _, t) => !t.some(o => o !== e && o.contains(e)));
    // Si lo que se desplaza es main.fc-principal (y no la página), la cabecera y la navegación quedan fijas igual.
    const principal = document.querySelector('main.fc-principal');
    const desplazaMain = principal && ['auto', 'scroll'].includes(getComputedStyle(principal).overflowY);
    if (desplazaMain) for (const s of ['header.fc-cabecera', 'nav.fc-nav']) { const e = document.querySelector(s); if (e && !fijos.includes(e) && e.getBoundingClientRect().height > 0) fijos.push(e); }
    const altoFijo = fijos.reduce((s, e) => s + e.getBoundingClientRect().height, 0);
    // C-3: la navegación principal.
    const nav = document.querySelector('nav.fc-nav');
    const rn = nav?.getBoundingClientRect();
    // Luminancia relativa (WCAG 2.x).
    const rgba = c => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const v = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number); return [v[0], v[1], v[2], v[3] ?? 1]; };
    const lum = ([r, g, b]) => { const t = x => { x /= 255; return x <= 0.04045 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }; return 0.2126 * t(r) + 0.7152 * t(g) + 0.0722 * t(b); };
    const razon = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
    const mezclar = (fg, bg) => [0, 1, 2].map(i => fg[i] * fg[3] + bg[i] * (1 - fg[3]));
    const fondo = e => { const capas = []; for (let n = e; n; n = n.parentElement) { const c = rgba(getComputedStyle(n).backgroundColor); if (c && c[3] > 0) { capas.push(c); if (c[3] >= 1) break; } }
        let bg = [255, 255, 255]; for (const c of capas.reverse()) bg = mezclar(c, bg); return bg; };
    const visible = e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.opacity !== '0'; };
    // C-20: cada elemento con texto propio.
    const textos = [...document.querySelectorAll('body *')].filter(e => visible(e) && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()));
    const c20 = textos.map(e => { const cs = getComputedStyle(e); const fg = rgba(cs.color); const bg = fondo(e); const px = parseFloat(cs.fontSize); const grande = px >= 24 || (px >= 18.66 && +cs.fontWeight >= 700);
        const r = razon(mezclar(fg, bg), bg); return { el: nombre(e), texto: e.textContent.trim().slice(0, 40), razon: +r.toFixed(2), minimo: grande ? 3 : 4.5 }; });
    const c20f = c20.filter(x => x.razon < x.minimo);
    // C-21: borde de los campos contra el fondo del padre; indicador de la pestaña activa contra la barra.
    const campos = [...document.querySelectorAll('input:not([type=hidden]),select,textarea')].filter(visible).map(e => { const cs = getComputedStyle(e);
        const borde = rgba(cs.borderTopColor); const bg = fondo(e.parentElement); return { el: nombre(e), borde: cs.borderTopColor, ancho: cs.borderTopWidth, razon: +razon(mezclar(borde, bg), bg).toFixed(2) }; });
    const activo = nav?.querySelector('.fc-nav__enlace.active'), inactivo = nav?.querySelector('.fc-nav__enlace:not(.active)');
    let indicador = null, c23 = null;
    if (activo && inactivo) {
        const ia = activo.querySelector('.fc-nav__icono'), ii = inactivo.querySelector('.fc-nav__icono');
        const ca = getComputedStyle(ia), ci = getComputedStyle(ii);
        const bgNav = fondo(nav);
        const cand = [['fondo', ca.backgroundColor], ['borde', ca.borderTopColor + ' ' + ca.borderTopWidth]].map(([k, v]) => ({ k, v, c: rgba(v) })).filter(x => x.c && x.c[3] > 0 && (x.k !== 'borde' || parseFloat(ca.borderTopWidth) > 0));
        indicador = cand.map(x => ({ parte: x.k, color: x.v, razon: +razon(mezclar(x.c, bgNav), bgNav).toFixed(2) }));
        const props = ['borderTopWidth', 'borderTopStyle', 'borderRadius', 'outlineStyle', 'boxShadow', 'width', 'height', 'fontWeight', 'textDecorationLine'];
        const formas = props.filter(p => ca[p] !== ci[p]).map(p => `${p}: ${ci[p]} → ${ca[p]}`);
        const fondoDistinto = ca.backgroundColor !== ci.backgroundColor;
        c23 = { ariaCurrent: activo.getAttribute('aria-current'), formas, fondoActivo: ca.backgroundColor, fondoInactivo: ci.backgroundColor, fondoDistinto,
            textoActivo: getComputedStyle(activo).fontWeight, textoInactivo: getComputedStyle(inactivo).fontWeight };
    }
    // C-24: lo que el indicador de la barra tiene de región viva.
    const linea = document.querySelector('[data-testid=linea-de-estado]');
    const vivas = linea ? [linea, ...linea.querySelectorAll('*')].concat((() => { const a = []; for (let n = linea.parentElement; n; n = n.parentElement) a.push(n); return a; })())
        .filter(e => e.getAttribute('aria-live') || ['status', 'alert', 'log'].includes(e.getAttribute('role'))).map(nombre) : null;
    return {
        guion: { chicos: chicos.length, recortes: recortes.length, hOverflow, altoRenglon, campoVisible },
        chicosDetalle: chicos.map(e => nombre(e) + ' ' + caja(e)), recortesDetalle: recortes.map(e => nombre(e) + ` sW${e.scrollWidth}/cW${e.clientWidth} sH${e.scrollHeight}/cH${e.clientHeight}`),
        foco: document.activeElement ? nombre(document.activeElement) : null, visualViewport: vv ? { top: vv.offsetTop, alto: vv.height } : null, campoFoco: f ? { top: f.top, bottom: f.bottom } : null,
        c2: { desplazaMain, fijos: fijos.map(e => nombre(e) + ' ' + caja(e)), altoFijo, innerHeight, porcentaje: +(100 * altoFijo / innerHeight).toFixed(1) },
        c3: nav ? { destinos: nav.querySelectorAll('a').length, top: rn.top, bottom: rn.bottom, innerHeight, abajo: Math.abs(rn.bottom - innerHeight) <= 1 } : null,
        c20: { elementos: c20.length, minima: c20.length ? Math.min(...c20.map(x => x.razon)) : null, bajoElMinimo: c20f },
        c21: { campos, minimaCampos: campos.length ? Math.min(...campos.map(x => x.razon)) : null, indicadorActivo: indicador },
        c23, c24: { regionesStatus: [...document.querySelectorAll('[role=status]')].map(e => nombre(e) + ' «' + e.textContent.trim().slice(0, 50) + '»'), vivasEnLaBarra: vivas }
    };
}

const SALIDA = process.env.MEDIDAS;
const navegador = await chromium.launch({ args: ['--no-sandbox'] });
const servidor = await servir(process.env.V1, 5101);
const resultado = { fecha: new Date().toISOString(), contenido: 'v1 1.0.0, puente SIMULADO 2.3.0, Chromium headless', vista: '360x800', escenarios: [] };
const ESCENARIOS = [
    { id: 'inicio', consulta: '', ir: async p => {} },
    { id: 'formulario-paso1', consulta: '', ir: async p => { await p.click('a[href=formulario]'); await p.waitForSelector('[data-testid=paso-1]'); } },
    { id: 'formulario-paso2', consulta: '', ir: async p => { await p.click('a[href=formulario]'); await p.waitForSelector('[data-testid=paso-1]'); await llenar(p); } },
    { id: 'formulario-paso1-sin-servidor', consulta: '&estado=redSinServidor', ir: async p => { await p.click('a[href=formulario]'); await p.waitForSelector('[data-testid=paso-1]'); } },
    { id: 'formulario-paso2-sin-servidor', consulta: '&estado=redSinServidor', ir: async p => { await p.click('a[href=formulario]'); await p.waitForSelector('[data-testid=paso-1]'); await llenar(p); } },
    { id: 'actas', consulta: '', ir: async p => { await p.click('a[href=actas]'); await p.waitForSelector('text=Nueva acta'); } }
];
async function llenar(p) {
    await p.fill('#pregunta-nombre', 'Ana Pérez'); await p.fill('#pregunta-edad', '34'); await p.fill('#pregunta-medida', '12.5');
    await p.click('[data-testid=boton-siguiente]'); await p.waitForSelector('[data-testid=paso-2]');
}
async function abrir(alto, consulta, letra) {
    const ctx = await navegador.newContext({ viewport: { width: 360, height: alto }, deviceScaleFactor: 1, locale: 'es-AR' });
    const p = await ctx.newPage();
    // C-24: cada role=status la primera vez que aparece, con su texto en ese momento.
    await p.addInitScript(() => { window.__status = []; const vistos = new WeakSet();
        const mirar = () => document.querySelectorAll('[role=status]').forEach(e => { if (!vistos.has(e)) { vistos.add(e); window.__status.push({ testid: e.dataset.testid || e.className, texto: e.textContent.trim().slice(0, 60), t: Math.round(performance.now()) }); } });
        new MutationObserver(mirar).observe(document, { childList: true, subtree: true }); });
    await p.goto('http://127.0.0.1:5101/?reiniciar=1&definicion=1' + consulta, { waitUntil: 'load' });
    await p.waitForSelector('[data-testid=linea-de-estado], [data-testid=estado-puente]', { timeout: 60000 });
    if (letra === 200) await p.evaluate(() => { document.documentElement.style.fontSize = '200%'; }); // CSSOM: la CSP de la página no deja una hoja en línea
    return p;
}
try {
    for (const e of ESCENARIOS) for (const letra of [100, 200]) {
        const p = await abrir(800, e.consulta, letra);
        await e.ir(p); await p.waitForTimeout(300);
        const m = await p.evaluate(medir);
        m.statusAlAparecer = await p.evaluate(() => window.__status);
        const archivo = `${e.id}-${letra}.png`;
        await p.screenshot({ path: path.join(SALIDA, archivo) });
        resultado.escenarios.push({ id: e.id, letra, captura: archivo, ...m });
        console.log(`${e.id} ${letra}%: ${JSON.stringify(m.guion)} C-2 ${m.c2.porcentaje}% C-3 ${JSON.stringify(m.c3 && { d: m.c3.destinos, abajo: m.c3.abajo })} C-20 min ${m.c20.minima} (${m.c20.bajoElMinimo.length} bajo) C-21 campos ${m.c21.minimaCampos} ind ${JSON.stringify(m.c21.indicadorActivo)}`);
        await p.context().close();
    }
    // C-16: el teclado, simulado como el recorrido (43): vista más baja (800 − 336 de teclado) y el foco en un campo.
    for (const [campo, letra] of [['#pregunta-nombre', 100], ['#pregunta-medida', 100], ['#pregunta-medida', 200]]) {
        const p = await abrir(464, '', letra);
        await p.click('a[href=formulario]'); await p.waitForSelector('[data-testid=paso-1]');
        await p.focus(campo); await p.waitForTimeout(300);
        const m = await p.evaluate(medir);
        const archivo = `teclado-${campo.slice(10)}-${letra}.png`;
        await p.screenshot({ path: path.join(SALIDA, archivo) });
        resultado.escenarios.push({ id: 'teclado-simulado-' + campo.slice(1), letra, captura: archivo, ...m });
        console.log(`teclado ${campo} ${letra}%: campoVisible ${m.guion.campoVisible} foco ${m.foco} ${JSON.stringify(m.campoFoco)} vv ${JSON.stringify(m.visualViewport)}`);
        await p.context().close();
    }
} finally {
    fs.writeFileSync(path.join(SALIDA, 'medidas.json'), JSON.stringify(resultado, null, 1));
    await navegador.close(); servidor.close();
}
