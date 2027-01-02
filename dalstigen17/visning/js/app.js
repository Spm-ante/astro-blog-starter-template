import * as THREE from 'three';
import { Scen } from './scen.js';
import { Efter } from './efter.js';
import { Gang } from './gang.js';
import { KAPITEL, EXP, RUM, MATT, FARGER } from './kapitel.js';
import { panel } from './paneler.js';
import { DAGAR, sol, uppNed, klocka, riktning } from './sol.js';

const $ = id => document.getElementById(id), klamp = (x, a, b) => Math.min(b, Math.max(a, x)), mjuk = t => t * t * (3 - 2 * t);
const lugn = matchMedia('(prefers-reduced-motion: reduce)'), liten = matchMedia('(pointer: coarse)').matches || Math.min(innerWidth, innerHeight) < 600;
const duk = $('duk'), still = $('still'), fragor = new URLSearchParams(location.search);
const L = { nu: 0, dag: 'jun', tid: 17.5, lampor: true, lage: 'vy', klar: false, foto: false, plan: null, matt: false, farg: Object.fromEntries(FARGER.map(f => [f.id, 0])) };
// kameran i modellens koordinater (x, y, höjd); yaw 0 = +y, medurs
const K = { x: 0, y: 0, z: 0, yaw: 0, pitch: 0, f: 24, s: 0 }, D = { yaw: 0, pitch: 40, dist: 34, cx: 4.6, cy: -3.2, cz: .8 };
let r, S, E, G, cam, exp = null, fard = null, gavag = null, still0 = 0, fot = { l: 0, h: 0, x: 0, y: 0 }, tidMal = null, bildNr = 0;
const tangent = new Set(), spak = { x: 0, y: 0 };

// ---------- kamera ----------
const vyK = v => { const dx = v.m[0] - v.p[0], dy = v.m[1] - v.p[1]; return { x: v.p[0], y: v.p[1], z: v.p[2], yaw: Math.atan2(dx, dy), pitch: v.m.length > 2 ? Math.atan2(v.m[2] - v.p[2], Math.hypot(dx, dy)) : 0, f: v.f, s: v.s || 0 }; };
const inne = (x, y) => (x > -.1 && x < 9 && y > -.1 && y < 5.6) || (x > 3.7 && x < 8.7 && y > -5.5 && y <= 0) || (x > .8 && x < 9.4 && y > -12.3 && y < -5.5);
function stallKamera(jx = 0, jy = 0) {
  const w = duk.clientWidth, h = duk.clientHeight, A = w / h; let p, d, th, s = 0;
  if (L.lage === 'docka') {
    const a = D.yaw * Math.PI / 180, e = D.pitch * Math.PI / 180, q = D.dist * Math.max(1, 1.25 / A); p = [D.cx + q * Math.cos(e) * Math.cos(a), D.cy + q * Math.cos(e) * Math.sin(a), D.cz + q * Math.sin(e)]; th = Math.tan(17 * Math.PI / 180); cam.up.set(0, 1, 0); if (D.pitch > 80) cam.up.set(-Math.cos(a), 0, Math.sin(a));
    cam.position.set(p[0], p[2], -p[1]); cam.lookAt(D.cx, D.cz, -D.cy); cam.near = 2;
  } else {
    th = A >= 1.5 ? 18 / K.f / A : 12 / K.f; s = K.s * 36 / (K.f * th); cam.up.set(0, 1, 0); cam.position.set(K.x, K.z, -K.y); d = [Math.sin(K.yaw) * Math.cos(K.pitch), Math.sin(K.pitch), -Math.cos(K.yaw) * Math.cos(K.pitch)]; cam.lookAt(K.x + d[0], K.z + d[1], -K.y + d[2]); cam.near = .05;
  }
  cam.far = 420; cam.fov = Math.atan(th) * 360 / Math.PI; cam.aspect = A; cam.updateProjectionMatrix(); const e = cam.projectionMatrix.elements;
  // panelen täcker en del av bilden: flytta mitten av planvyn åt sidan
  if (L.lage === 'docka' && innerWidth > 760) e[8] -= Math.min(.42, ($('kort').offsetWidth + 24) / w);
  e[9] += s; e[8] += jx * 2 / E.w; e[9] += jy * 2 / E.h; cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert(); cam.updateMatrixWorld(true);
}
// ---------- ljus och exponering ----------
const zonVid = () => { if (L.lage === 'docka') return 'docka'; for (const [n, z] of Object.entries(S.man.zones)) { if (n === 'ute') continue; const [a, b, c] = z.box; if (K.x > a[0] && K.x < a[1] && K.y > b[0] && K.y < b[1] && K.z > c[0] && K.z < c[1]) return n === 'old' ? 'gamla' : n; } return 'ute'; };
const refE = {};
function malExp(z) {
  if (z === 'docka') { const e = S.zE('ute') + .32 * S.sol.intensity * Math.sin(Math.max(.02, S.el * Math.PI / 180)); return klamp(1.3 / Math.max(e, 1e-4), .4, 60); }
  const n = z === 'gamla' ? 'old' : z; let E0 = refE[z]; return 50 * 2 ** EXP[z][2] * (E0 / Math.max(S.zE(n), 1e-5)) ** (z === 'ute' ? .78 : .8);
}
function sattTid(snabb) {
  const s = sol(L.dag, L.tid); S.lampor = L.lampor ? 1 + 2.2 * klamp((6 - s.el) / 6, 0, 1) : 0; const p = S.plan; if (p) S.visaPlan(null); S.tid(s.az, s.el); if (p) { skuggor(); S.visaPlan(p); }
  if (!snabb) S.probeStart({ gamla: 'gamla', kok: 'gamla', forhall: 'gamla', loft: 'gamla', vinter: 'vinter', ute: 'ute', docka: 'ute', vardag: 'nere', hall: 'nere', tvatt: 'nere' }[zonVid()] ?? 'uppe'); E.nollstall(); etiketter(); visaKlocka();
}
// i planvyn är taket borta, men solen ska ändå falla som om det satt kvar
const mini = new THREE.WebGLRenderTarget(1, 1); function skuggor() { const c = cam.clone(); r.setRenderTarget(mini); r.render(S.scene, c); r.setRenderTarget(null); }
function visaKlocka() {
  $('klockan').textContent = 'kl. ' + klocka(L.tid); $('tid').value = L.tid; const { upp, ned } = uppNed(L.dag), s = sol(L.dag, L.tid); $('solinfo').textContent = s.el > -.8 ? `Solen ${Math.max(0, Math.round(s.el))}° över horisonten` : L.tid < 12 ? `Solen går upp kl. ${klocka(upp)}` : `Solen gick ned kl. ${klocka(ned)}`;
  for (const b of $('dagar').children) b.setAttribute('aria-pressed', b.dataset.d === L.dag); $('lampor').checked = L.lampor; panel.tid?.(L);
}
// ---------- förflyttning ----------
const vinkel = (a, b) => a + Math.atan2(Math.sin(b - a), Math.cos(b - a));
function gaTill(v) {
  const m = vyK(v), l0 = K.z > 2.7 ? 1 : 0, l1 = m.z > 2.7 ? 1 : 0; if (lugn.matches || L.lage === 'docka' || !E.senast) return false;
  const nara = Math.hypot(K.x - m.x, K.y - m.y); if (nara > 26 || K.z > 5.2 || m.z > 5.2) return false; const w = G.vag(l0, K.x, K.y, l1, m.x, m.y); if (!w || w.L > 34) return false;
  w.p[w.p.length - 1][0] = m.x; w.p[w.p.length - 1][1] = m.y; fard = { w, a: { ...K }, m, t: 0, T: klamp(w.L / 2.6, 1.5, 7.5) }; return true;
}
function vagPunkt(w, s) { let a = 0, b = w.p.length - 1; while (b - a > 1) { const c = a + b >> 1; w.p[c][4] <= s ? a = c : b = c; } const p = w.p[a], q = w.p[b], t = klamp((s - p[4]) / Math.max(1e-6, q[4] - p[4]), 0, 1); return [0, 1, 2].map(i => p[i] + (q[i] - p[i]) * t); }
function stegFard(dt) {
  const F = fard; F.t = Math.min(1, F.t + dt / F.T); const e = mjuk(F.t), s = e * F.w.L, p = vagPunkt(F.w, s), q = vagPunkt(F.w, Math.min(F.w.L, s + 1.3)), kort = F.w.L < 2.2;
  K.x = p[0]; K.y = p[1]; const u = mjuk(klamp(F.t / .22, 0, 1)), v = mjuk(klamp((F.t - .62) / .38, 0, 1)); K.z = (F.a.z * (1 - u) + (p[2] + 1.55) * u) * (1 - v) + F.m.z * v;
  let yaw = Math.hypot(q[0] - p[0], q[1] - p[1]) > .25 && !kort ? Math.atan2(q[0] - p[0], q[1] - p[1]) : F.sen ?? F.a.yaw; F.sen = yaw; yaw = F.a.yaw + (vinkel(F.a.yaw, yaw) - F.a.yaw) * u; const mal = F.a.yaw + (vinkel(yaw, F.m.yaw) - F.a.yaw), y1 = yaw + (vinkel(yaw, mal) - yaw) * v;
  F.yr = F.yr === undefined ? F.a.yaw : F.yr + (vinkel(F.yr, y1) - F.yr) * Math.min(1, dt * (4 + 10 * v)); K.yaw = F.yr; K.pitch = F.a.pitch * (1 - u) + F.m.pitch * v; K.s = F.a.s * (1 - u) + F.m.s * v; K.f = F.a.f + (F.m.f - F.a.f) * e;
  if (F.t >= 1) { Object.assign(K, F.m); fard = null; fotHar(); if (F.efter) F.efter(); }
}
const fotHar = () => { fot.l = K.z > 2.7 ? 1 : 0; const k = G.narmast(fot.l, K.x, K.y); fot.x = K.x; fot.y = K.y; if (k >= 0) { if (!G.ar(fot.l, K.x, K.y)) [fot.x, fot.y] = G.xy(k); fot.h = G.hojd[fot.l][G.ix(fot.x, fot.y)]; } };
function gaSjalv(pa) {
  if (pa) spela(false);
  L.gar = pa; $('ga').setAttribute('aria-pressed', pa); document.body.classList.toggle('gar', pa); $('spak').hidden = !(pa && liten); if (!pa) { tips(''); storlek(); return; }
  fotoAv(); if (L.lage === 'docka' || K.z > 5.2) { E.frys(); L.lage = 'vy'; S.visaPlan(null); Object.assign(K, vyK(KAPITEL[3].vy)); sattTid(); }
  fotHar(); storlek(); tips(liten ? 'Dra för att se dig om. Tryck på golvet dit du vill gå, eller använd spaken.' : 'Dra för att se dig om. Klicka på golvet dit du vill gå, eller använd piltangenterna. Trappan fungerar också.'); duk.focus({ preventScroll: true });
}
let tipsT; function tips(t) { $('tips').textContent = t; $('tips').hidden = !t; clearTimeout(tipsT); if (t) tipsT = setTimeout(() => $('tips').hidden = true, 9000); }
function stegGang(dt) {
  let fx = (tangent.has('ArrowUp') || tangent.has('w') ? 1 : 0) - (tangent.has('ArrowDown') || tangent.has('s') ? 1 : 0) - spak.y, sx = (tangent.has('d') ? 1 : 0) - (tangent.has('a') ? 1 : 0) + spak.x; const vr = (tangent.has('ArrowRight') ? 1 : 0) - (tangent.has('ArrowLeft') ? 1 : 0); if (vr) { K.yaw += vr * dt * 1.7; ror(); }
  if (fx || sx) { gavag = null; const n = Math.max(1, Math.hypot(fx, sx)), v = (tangent.has('Shift') ? 3.4 : 1.9) * dt / n; G.steg(fot, (Math.sin(K.yaw) * fx + Math.cos(K.yaw) * sx) * v, (Math.cos(K.yaw) * fx - Math.sin(K.yaw) * sx) * v); ror(); }
  if (gavag) { gavag.s = Math.min(gavag.w.L, gavag.s + dt * 2.3); const p = vagPunkt(gavag.w, gavag.s), q = vagPunkt(gavag.w, Math.min(gavag.w.L, gavag.s + .9)); fot.x = p[0]; fot.y = p[1]; fot.h = p[2]; fot.l = p[2] > 2.2 ? 1 : 0; if (!drag && gavag.w.L > 2.5 && Math.hypot(q[0] - p[0], q[1] - p[1]) > .3) K.yaw += (vinkel(K.yaw, Math.atan2(q[0] - p[0], q[1] - p[1])) - K.yaw) * Math.min(1, dt * 2.4); if (gavag.s >= gavag.w.L) { gavag = null; fotHar0(); } ror(); }
  const z = fot.h + 1.6; if (Math.abs(K.z - z) > .002 || K.x !== fot.x || K.y !== fot.y || K.s) { K.x = fot.x; K.y = fot.y; K.z += (z - K.z) * Math.min(1, dt * 9); K.s *= Math.max(0, 1 - dt * 4); if (Math.abs(K.s) < .002) K.s = 0; ror(); }
}
const fotHar0 = () => { const i = G.ix(fot.x, fot.y); if (!G.fri[fot.l][i]) [fot.x, fot.y] = G.xy(G.narmast(fot.l, fot.x, fot.y)); fot.h = G.hojd[fot.l][G.ix(fot.x, fot.y)]; };
const ror = () => E.nollstall();
// ---------- kapitel ----------
function visa(i, o = {}) {
  if (!o.spel && L.spela && L.klar && L.nu !== i) spela(false); i = klamp(i, 0, KAPITEL.length - 1); const k = KAPITEL[i], forra = L.nu; L.nu = i; L.vy = o.vy ?? k.vy; L.bild = o.bild ?? (k.vaxla ? k.vaxla[0][2] : k.id); if (L.gar) gaSjalv(false); history.replaceState(null, '', '#' + k.id);
  $('rubrik').textContent = k.rubrik; const n = KAPITEL[i + 1]; $('framtext').textContent = n ? n.flik : 'Till början'; $('bak').hidden = i === 0; [...$('kapitel').children].forEach((b, j) => { b.setAttribute('aria-current', j === i); if (j === i) { const N = $('kapitel'); N.scrollTo({ left: b.offsetLeft - N.clientWidth / 2 + b.offsetWidth / 2, behavior: lugn.matches ? 'auto' : 'smooth' }); } });
  $('kort').classList.toggle('bred', ['solen', 'planen', 'nasta'].includes(k.panel)); $('kort').scrollTop = 0; panel.visa(k, L, API); $('foto').hidden = !k.vy || !!k.panel; L.matt = k.panel === 'planen';
  if (!L.klar) { visaStill(); return; }
  fotoAv(); const byt = L.dag !== k.dag || Math.abs(L.tid - k.tid) > .01; L.lampor = true;
  if (k.docka) { E.frys(); fard = null; L.lage = 'docka'; Object.assign(D, { cx: 4.6, cy: -3.2, cz: .8 }, k.docka); L.dag = k.dag; L.tid = k.tid; tidMal = null; plan(k.docka.v); exp = null; sattTid(); return; }
  if (o.stilla) { etiketter(); return; }
  const gar = L.lage === 'vy' && !o.hopp && (forra !== i || o.vy) && k.gang && gaTill(L.vy);
  if (gar) { if (byt) { if (L.dag !== k.dag) { L.dag = k.dag; L.tid = k.tid; sattTid(); } else tidMal = { a: L.tid, b: k.tid, t: 0, T: fard.T }; } } else { E.frys(); fard = null; tidMal = null; L.lage = 'vy'; plan(null); Object.assign(K, vyK(L.vy)); fotHar(); L.dag = k.dag; L.tid = k.tid; exp = null; if (k.fran && !lugn.matches && !fragor.has('msaa')) { L.tid = k.fran; tidMal = { a: k.fran, b: k.tid, t: 0, T: 7 }; } sattTid(); }
  L.spelT = 0; etiketter();
}
// ---------- uppspelning ----------
function spela(pa) { if (pa === !!L.spela) return; L.spela = pa; $('spela').setAttribute('aria-pressed', pa); $('spela').textContent = pa ? 'Pausa' : 'Spela upp'; if (pa) { L.spelT = 0; ljus(false); tips(''); if (L.gar || L.nu >= SISTA) visa(0); } }
const SISTA = KAPITEL.findIndex(k => k.id === 'kvallen');
function stegSpel(dt) { if (fard || tidMal) return; L.spelT += dt; if (!lugn.matches && L.lage === 'vy' && KAPITEL[L.nu].vy) { K.yaw += dt * .014 * Math.sin(Math.min(1, L.spelT / 1.2) * Math.PI / 2) * (L.nu % 2 ? 1 : -1); ror(); } if (L.spelT > (L.nu ? 8 : 9)) L.nu >= SISTA ? spela(false) : visa(L.nu + 1, { spel: true }); }
function plan(v) { L.plan = v; S.visaPlan(v); E.nollstall(); etiketter(); }
// ---------- stillbilder ----------
still.onerror = () => { still.hidden = true; document.body.classList.add('utanbild'); }; still.onload = () => document.body.classList.remove('utanbild');
function visaStill() { const k = KAPITEL[L.nu]; still.src = `bilder/${k.vy && L.bild && !k.panel ? L.bild : 'kvallen'}.jpg`; still.alt = `Stillbild: ${k.rubrik}`; still.hidden = false; still.classList.remove('bort'); }
function fotoAv() { if (L.foto) { L.foto = false; $('foto').setAttribute('aria-pressed', false); } if (!still.hidden) { still.classList.add('bort'); clearTimeout(still0); still0 = setTimeout(() => still.hidden = true, 650); } }
function fotoPa() { const k = KAPITEL[L.nu]; if (!k.vy) return; spela(false); gaSjalv(false); clearTimeout(still0); L.foto = true; $('foto').setAttribute('aria-pressed', true); still.classList.add('bort'); visaStill(); still.classList.add('bort'); still.decode().catch(() => { }).then(() => { still.classList.remove('bort'); fard = null; tidMal = null; Object.assign(K, vyK(L.vy)); L.dag = k.dag; L.tid = k.tid; L.klar && sattTid(); }); }
// ---------- etiketter ovanpå bilden ----------
const punkt = new THREE.Vector3(); let etik = [], linj = [];
function etiketter() {
  const b = $('etiketter'), s = $('lager'); b.replaceChildren(); s.replaceChildren(); etik = []; linj = []; if (!L.klar || L.lage !== 'docka') return; const NS = 'http://www.w3.org/2000/svg', k = KAPITEL[L.nu], v = (L.plan || 'g').toLowerCase(), z = L.plan ? S.man.cut[L.plan] : 6;
  const text = (h, x, y, zz, c) => { const e = document.createElement('span'); e.className = c || ''; if (Array.isArray(h)) { const q = document.createElement('b'); q.textContent = h[0]; e.append(q); h[1] && e.append(h[1]); } else e.textContent = h; b.append(e); etik.push([e, x, y, zz]); return e; };
  if (k.panel === 'planen') { RUM[v].forEach(([a, c, x, y, sta]) => text([a, c], x, y, z).sta = sta); if (L.matt) MATT[v].forEach(([t, a, c]) => { const l = document.createElementNS(NS, 'path'); l.setAttribute('class', 'matt'); s.append(l); linj.push([l, [[...a, .1], [...c, .1]], 'matt']); text(t, (a[0] + c[0]) / 2, (a[1] + c[1]) / 2, .1, 'liten'); }); }
  if (k.panel === 'solen') {
    const q = [], c0 = [4.6, -3.2, 0], R = 13.5, P = t => { const { az, el } = sol(L.dag, t); if (el < 0) return null; const d = riktning(az, el); return [c0[0] + d[0] * R, c0[1] - d[2] * R, d[1] * R]; }; for (let t = 3; t < 23; t += .1) { const p = P(t); p && q.push(p); } for (const c of ['skugga', 'bana']) { const l = document.createElementNS(NS, 'path'); l.setAttribute('class', c); s.append(l); linj.push([l, q, 'bana']); }
    for (let t = 4; t <= 22; t += L.dag === 'dec' ? 1 : 2) { const p = P(t); if (p) text(String(t), ...p, 'liten'); } const p = P(L.tid); if (p) { const o = document.createElementNS(NS, 'circle'); o.setAttribute('class', 'prick'); o.setAttribute('r', 9); s.append(o); linj.push([o, [p], 'prick']); }
  }
  placera();
}
function proj(x, y, z) { punkt.set(x, z, -y).applyMatrix4(cam.matrixWorldInverse); if (punkt.z > -.1) return null; punkt.applyMatrix4(cam.projectionMatrix); return [(punkt.x * .5 + .5) * duk.clientWidth, (.5 - punkt.y * .5) * duk.clientHeight]; }
function placera() {
  if (!etik.length && !linj.length) return; stallKamera(); const tagna = []; for (const [e, x, y, z] of etik) { const p = proj(x, y, z); if (!p) { e.style.visibility = 'hidden'; continue; } const w = e.offsetWidth, h = e.offsetHeight, l = p[0] - w / 2, t = p[1] - h / 2, kr = tagna.some(q => l < q[2] && l + w > q[0] && t < q[3] && t + h > q[1]); e.style.visibility = kr ? 'hidden' : 'visible'; if (!kr) tagna.push([l, t, l + w, t + h]); e.style.transform = `translate(${l}px,${t}px)`; }
  for (const [e, q, typ] of linj) { const p = q.map(a => proj(...a)).filter(Boolean); if (typ === 'prick') { if (p[0]) { e.setAttribute('cx', p[0][0]); e.setAttribute('cy', p[0][1]); } continue; } if (p.length > 1) { let d = 'M' + p.map(a => a.map(v => v.toFixed(1)).join(' ')).join('L'); if (typ === 'matt') { const dx = p[1][0] - p[0][0], dy = p[1][1] - p[0][1], n = Math.hypot(dx, dy) || 1; for (const a of p) d += `M${a[0] - dy / n * 6} ${a[1] + dx / n * 6}L${a[0] + dy / n * 6} ${a[1] - dx / n * 6}`; } e.setAttribute('d', d); } }
}
// ---------- inmatning ----------
let drag = null, knip = null; const pek = new Map();
duk.addEventListener('pointerdown', e => { if (!L.klar) return; spela(false); duk.setPointerCapture(e.pointerId); pek.set(e.pointerId, [e.clientX, e.clientY]); drag = { x: e.clientX, y: e.clientY, x0: e.clientX, y0: e.clientY, t: e.timeStamp }; if (pek.size === 2) { const [a, b] = [...pek.values()]; knip = Math.hypot(a[0] - b[0], a[1] - b[1]); } duk.classList.add('drar'); });
duk.addEventListener('pointermove', e => {
  if (!pek.has(e.pointerId) || !drag) return; pek.set(e.pointerId, [e.clientX, e.clientY]);
  if (pek.size === 2) { const [a, b] = [...pek.values()], n = Math.hypot(a[0] - b[0], a[1] - b[1]); if (L.lage === 'docka') { D.dist = klamp(D.dist * knip / n, 14, 60); placera(); } else K.f = klamp(K.f * n / knip, 14, 60); knip = n; ror(); return; }
  const dx = e.clientX - drag.x, dy = e.clientY - drag.y; drag.x = e.clientX; drag.y = e.clientY; if (L.lage === 'docka') { D.yaw -= dx * .3; D.pitch = klamp(D.pitch + dy * .25, 12, 89); placera(); } else { if (fard) { fard = null; fotHar(); } if (L.foto) fotoAv(); const v = 2 * Math.atan(Math.tan(cam.fov * Math.PI / 360)) / duk.clientHeight * 1.15; K.yaw -= dx * v; K.pitch = klamp(K.pitch + dy * v, -1.2, 1.2); } ror();
});
const slapp = e => { if (!pek.delete(e.pointerId)) return; duk.classList.remove('drar'); const d = drag; if (pek.size) { const p = [...pek.values()][0]; drag = { x: p[0], y: p[1], x0: 1e9, y0: 0 }; return; } drag = null; if (d && Math.hypot(e.clientX - d.x0, e.clientY - d.y0) < 6 && e.timeStamp - d.t < 450) { if (L.lage === 'docka') klickPlan(e); else if (L.gar || KAPITEL[L.nu].gang) klick(e); } };
duk.addEventListener('pointerup', slapp); duk.addEventListener('pointercancel', slapp);
duk.addEventListener('wheel', e => { if (!L.klar) return; e.preventDefault(); const q = Math.exp(klamp(e.deltaY, -120, 120) * .0012); if (L.lage === 'docka') { D.dist = klamp(D.dist * q, 14, 60); placera(); } else K.f = klamp(K.f / q, 14, 60); ror(); }, { passive: false });
const straal = new THREE.Raycaster(); function klick(e) {
  const b = duk.getBoundingClientRect(); stallKamera(); straal.setFromCamera(new THREE.Vector2((e.clientX - b.left) / b.width * 2 - 1, 1 - (e.clientY - b.top) / b.height * 2), cam); straal.near = .3; straal.far = 30; const t = straal.intersectObjects(Object.entries(S.lager).filter(([l]) => l !== 'TRAD').flatMap(([, m]) => m).filter(m => m.renderOrder !== 5), false)[0]; if (!t) return;
  const m = G.golv(t.point.x, -t.point.z, t.point.y); if (!L.gar) { if (!m) return; gaSjalv(true); } const w = m && G.vag(fot.l, fot.x, fot.y, m.l, m.x, m.y); if (!w) { tips('Dit går det inte att gå. Prova en annan punkt på golvet.'); return; } gavag = { w, s: 0 };
}
// klick i planen: ställ dig i det rummet, vänd åt det håll där man ser längst
function klickPlan(e) {
  if (KAPITEL[L.nu].panel !== 'planen' || !L.plan) return; const b = duk.getBoundingClientRect(), uppe = L.plan.toLowerCase() === 'u', z = uppe ? S.man.vaning ?? 2.88 : 0; stallKamera(); straal.setFromCamera(new THREE.Vector2((e.clientX - b.left) / b.width * 2 - 1, 1 - (e.clientY - b.top) / b.height * 2), cam);
  const o = straal.ray.origin, d = straal.ray.direction, t = (z - o.y) / d.y, sta = etik.find(([q]) => { const r = q.sta && q.getBoundingClientRect(); return r && e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom; })?.[0].sta, m = sta ? G.golv(sta[0], sta[1], z) : G.golv(o.x + d.x * t, -(o.z + d.z * t), z); if (!m) return; let bast = 0, yaw = 0;
  for (let k = 0; k < 24; k++) { const a = k * Math.PI / 12; let s = 0; while (s < 9 && G.fri[m.l][G.ix(m.x + Math.sin(a) * (s + .1), m.y + Math.cos(a) * (s + .1))]) s += .1; if (s > bast) { bast = s; yaw = a; } }
  if (sta) yaw = sta[2];
  E.frys(); L.lage = 'vy'; S.visaPlan(null); Object.assign(K, { x: m.x, y: m.y, z: G.hojd[m.l][G.ix(m.x, m.y)] + 1.6, yaw, pitch: sta ? -.24 : -.04, f: 19, s: 0 }); exp = null; sattTid(); gaSjalv(true);
}
addEventListener('keydown', e => {
  if (e.target.matches('input, summary') || e.ctrlKey || e.metaKey || e.altKey) return; if (e.key === 'Escape') { if (L.gar) gaSjalv(false); else ljus(false); return; }
  if (L.gar) { if (/^(Arrow\w+|[wasdWASD]|Shift)$/.test(e.key)) { tangent.add(e.key.length === 1 ? e.key.toLowerCase() : e.key); e.preventDefault(); } return; }
  if (e.target === duk && L.lage === 'docka' && /^Arrow/.test(e.key)) { D.yaw += e.key === 'ArrowLeft' ? -6 : e.key === 'ArrowRight' ? 6 : 0; D.pitch = klamp(D.pitch + (e.key === 'ArrowUp' ? 5 : e.key === 'ArrowDown' ? -5 : 0), 12, 89); placera(); ror(); e.preventDefault(); return; }
  if (e.key === 'ArrowRight' || e.key === 'PageDown') visa((L.nu + 1) % KAPITEL.length); else if (e.key === 'ArrowLeft' || e.key === 'PageUp') visa(L.nu - 1);
});
addEventListener('keyup', e => { tangent.delete(e.key.length === 1 ? e.key.toLowerCase() : e.key); }); addEventListener('blur', () => tangent.clear());
const sp = $('spak'), spm = e => { const b = sp.getBoundingClientRect(), x = (e.clientX - b.left) / b.width * 2 - 1, y = (e.clientY - b.top) / b.height * 2 - 1, n = Math.max(1, Math.hypot(x, y)); spak.x = x / n; spak.y = y / n; sp.firstElementChild.style.transform = `translate(${spak.x * 32}px,${spak.y * 32}px)`; };
sp.addEventListener('pointerdown', e => { sp.setPointerCapture(e.pointerId); spm(e); }); sp.addEventListener('pointermove', e => e.buttons && spm(e)); for (const t of ['pointerup', 'pointercancel']) sp.addEventListener(t, () => { spak.x = spak.y = 0; sp.firstElementChild.style.transform = ''; });
const ljus = pa => { $('ljus').hidden = !pa; $('ljusknapp').setAttribute('aria-expanded', pa); };
$('bak').onclick = () => visa(L.nu - 1); $('fram').onclick = () => visa((L.nu + 1) % KAPITEL.length); $('spela').onclick = () => spela(!L.spela); $('ga').onclick = () => gaSjalv(!L.gar); $('ljusknapp').onclick = () => ljus($('ljus').hidden); $('foto').onclick = () => L.foto ? (L.klar ? (L.vy.foto ? visa(L.nu, { hopp: true }) : fotoAv()) : 0) : fotoPa();
$('stor').onclick = () => document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen?.().catch(() => { }); document.addEventListener('fullscreenchange', () => $('stor').setAttribute('aria-pressed', !!document.fullscreenElement)); if (!document.fullscreenEnabled) $('stor').hidden = true;
const andraTid = o => { fotoAv(); tidMal = null; Object.assign(L, o); L.klar ? sattTid(true) : visaKlocka(); clearTimeout(andraTid.t); andraTid.t = setTimeout(() => L.klar && S.probeStart(), 500); };
$('tid').oninput = e => andraTid({ tid: +e.target.value }); $('lampor').onchange = e => andraTid({ lampor: e.target.checked });
const dagknappar = el => { for (const [d, v] of Object.entries(DAGAR)) { const b = document.createElement('button'); b.textContent = v.namn; b.dataset.d = d; b.setAttribute('aria-pressed', d === L.dag); b.onclick = () => andraTid({ dag: d }); el.append(b); } }; dagknappar($('dagar'));
KAPITEL.forEach((k, i) => { const b = document.createElement('button'); b.textContent = k.flik; b.onclick = () => visa(i); $('kapitel').append(b); });
const API = { visa, plan: v => { E?.frys(); plan(v); }, matt: v => { L.matt = v; etiketter(); }, tid: andraTid, vy: (v, b) => { if (!L.klar || !L.foto && !v.foto) return visa(L.nu, { vy: v, bild: b }); L.vy = v; L.bild = b; panel.visa(KAPITEL[L.nu], L, API); fotoPa(); }, dagknappar, farg: (f, i) => { L.farg[f.id] = i; if (L.klar) { S.farg(f.mat, f.val[i][1]); ror(); } }, gaTillKapitel: id => visa(KAPITEL.findIndex(k => k.id === id), { hopp: true }), klar: () => L.klar };
// ---------- slinga ----------
function storlek() { if (!E) return; const q = fragor.get('skala') ? +fragor.get('skala') : Math.min(devicePixelRatio || 1, liten ? 1.5 : 2), w = duk.clientWidth, h = duk.clientHeight; let k = q; const tak = liten ? 1.6e6 : 4.2e6; if (w * h * k * k > tak) k = Math.sqrt(tak / (w * h)); r.setPixelRatio(1); r.setSize(Math.max(2, w * k | 0), Math.max(2, h * k | 0), false); E.storlek(duk.width, duk.height); $('lager').setAttribute('viewBox', `0 0 ${w} ${h}`); etiketter(); }
const halton = (i, b) => { let f = 1, s = 0; while (i) { f /= b; s += f * (i % b); i = i / b | 0; } return s; }; let sist = 0, ms = 16;
function ruta(nu) {
  requestAnimationFrame(ruta); if (!L.klar) return; const dt = Math.min(.1, (nu - sist) / 1000 || .016); sist = nu;
  if (fard) { stegFard(dt); ror(); } if (tidMal) { const m = tidMal; m.t = Math.min(1, m.t + dt / m.T); L.tid = m.a + (m.b - m.a) * mjuk(m.t); if (m.t >= 1) { tidMal = null; sattTid(); } else if (bildNr % (liten ? 4 : 2) === 0) sattTid(true); } if (L.gar) stegGang(dt); if (L.spela) stegSpel(dt);
  const zn = zonVid(), e = Math.log(malExp(zn)); S.U.uInne.value = /ute|vinter|docka/.test(zn) ? .22 + .78 * klamp(S.el / 8, 0, 1) : .1; S.glasMiljo(zn === 'vinter' ? 'vinter' : 'ute'); if (exp === null) exp = e; const d = e - exp; if (Math.abs(d) > .004) { exp += d * Math.min(1, dt * 2.6); if (Math.abs(d) < .02) exp = e; }
  const still = E.n >= (liten ? 8 : 24), rorde = Math.abs(d) > .004 || E.fade > 0; if (E.fade > 0) E.fade = lugn.matches ? 0 : Math.max(0, E.fade - dt / .7);
  if (still && !rorde && !S.ko.length) return; if (S.ko.length && !fard && E.n > 1 && !drag) { S.probeSteg(); if (!S.ko.length) ror(); }
  if (!still) { stallKamera(E.n ? halton(E.n, 2) - .5 : 0, E.n ? halton(E.n, 3) - .5 : 0); E.rita(S.scene, cam, Math.exp(exp)); bildNr++; } else E.visa(Math.exp(exp));
}
function startvy() { const i = KAPITEL.findIndex(k => '#' + k.id === location.hash); return i < 0 ? 0 : i; }
addEventListener('hashchange', () => { const i = startvy(); if (i !== L.nu) visa(i); }); new ResizeObserver(() => storlek()).observe(duk);
async function start() {
  visa(startvy()); visaKlocka();
  try {
    r = new THREE.WebGLRenderer({ canvas: duk, antialias: false, powerPreference: 'high-performance', alpha: false }); r.outputColorSpace = THREE.SRGBColorSpace; r.toneMapping = THREE.NoToneMapping; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap; r.info.autoReset = true;
    cam = new THREE.PerspectiveCamera(50, 1.5, .05, 420); S = new Scen(r, liten); E = new Efter(r, fragor.has('msaa') ? +fragor.get('msaa') : 4); storlek(); duk.addEventListener('webglcontextlost', e => { e.preventDefault(); L.klar = false; utan('3D-vyn stannade. Ladda om sidan för att starta den igen.'); });
    await S.ladda(v => { $('laddmatt').value = v; if (v >= .97) $('laddtext').textContent = 'Tänder ljuset'; }); G = new Gang(S.man.nav); for (const [z, [az, el]] of Object.entries(EXP)) { S.tid(az, el); refE[z] = S.zE(z === 'gamla' ? 'old' : z); }
    FARGER.forEach(f => L.farg[f.id] && S.farg(f.mat, f.val[L.farg[f.id]][1])); await new Promise(q => setTimeout(q)); L.klar = true; $('laddar').hidden = true; $('spela').disabled = $('ga').disabled = $('ljusknapp').disabled = false; const k = KAPITEL[L.nu]; if (k.vy) Object.assign(K, vyK(L.vy)); visa(L.nu, { hopp: true }); requestAnimationFrame(ruta); tips(liten ? 'Dra i bilden för att se dig omkring.' : 'Dra i bilden för att se dig omkring. Knappen med pilen tar dig vidare i huset.');
    window.DALSTIGEN = { L, K, D, S, E, G, r, visa, gaSjalv, fot: () => fot, exp: v => { if (v !== undefined) exp = v; return exp; }, stilla: () => !fard && !tidMal && !S.ko.length && E.n > 2 };
  } catch (f) { console.error(f); utan('3D-vyn kunde inte starta i den här webbläsaren. Bilderna och texten fungerar ändå.'); }
}
function utan(t) { $('laddar').hidden = false; $('laddmatt').hidden = true; $('laddtext').textContent = t; $('foto').disabled = true; visaStill(); }
start();
