// Textkortets innehåll: solstudie, planer, färger, siffror.
import { FARGER, RUM } from './kapitel.js';
import { DAGAR, klocka } from './sol.js';
const E = (t, a = {}, ...b) => { const e = document.createElement(t); for (const [k, v] of Object.entries(a)) k === 'class' ? e.className = v : k.startsWith('on') ? e[k] = v : e.setAttribute(k, v); e.append(...b.filter(x => x !== undefined)); return e; };
const NS = 'http://www.w3.org/2000/svg', G = (t, a) => { const e = document.createElementNS(NS, t); for (const [k, v] of Object.entries(a)) e.setAttribute(k, v); return e; };
const tabell = (rader, sum) => E('table', {}, E('tbody', {}, ...rader.map((r, i) => E('tr', sum && i === rader.length - 1 ? { class: 'sum' } : {}, ...r.map(c => E('td', {}, c))))));
const tim = h => h.toFixed(1).replace('.', ',') + ' h';
const YTOR = [['gard', 'Gården'], ['vinter', 'Vinterträdgården'], ['kok', 'Köksgolvet'], ['vardag', 'Vardagsrummet']], T0 = 3.5, T1 = 22.5, klass = v => v < .1 ? 0 : v < .35 ? 1 : v < .6 ? 2 : v < .85 ? 3 : 4;
const SOLTEXT = {
  jun: 'Gården har sol på förmiddagen, skugga av nya huset mitt på dagen och full sol från halv fem till halv tio. Vinterträdgården ligger i skugga mellan halv tre och fem, när det är som varmast.',
  sep: 'Vinterträdgården får sin sol före lunch. Gården får den från klockan tre till solnedgången.',
  mar: 'Som i september, men med vintertid: vinterträdgården före lunch, gården från klockan två till solnedgången.',
  dec: 'Solen når bara sju grader över horisonten. Vinterträdgården får förmiddagssol och släpper den vidare till köket. Gården får drygt en halvtimme.',
};
let studie = null, malar = null; const hamta = () => studie ??= fetch('data/solstudie.json').then(r => r.json());
const bubbla = E('div', { id: 'pratbubbla', hidden: '' }); document.body.append(bubbla);
const timmar = (d, a) => d.areas[a].filter(v => v >= .5).length * d.step / 60;
function solen(el, L, API) {
  const dagar = E('div', { class: 'val', role: 'group', 'aria-label': 'Datum' }); API.dagknappar(dagar); const text = E('p'), diagram = E('div', { class: 'strip' }), tab = E('details', {}, E('summary', {}, 'Timmar med sol, som tabell'));
  el.append(dagar, E('div', { style: 'height:12px' }), text, diagram, E('div', { class: 'skala' }, 'Skugga', ...[0, 1, 2, 3, 4].map(i => E('i', { style: `background:var(--h${i})` })), 'Hela ytan i sol'), tab, E('p', { class: 'dov', style: 'margin-top:10px' }, 'Räknat på husen, utan träd. Klicka i diagrammet för att se den tiden i modellen.'));
  hamta().then(S => {
    tab.append(E('table', { class: 'soltab' }, E('thead', {}, E('tr', {}, E('th', {}, ''), ...Object.keys(DAGAR).map(d => E('th', {}, DAGAR[d].namn.replace('ember', '.').replace(' mars', ' mars'))))), E('tbody', {}, ...YTOR.map(([a, n]) => E('tr', {}, E('td', {}, n), ...Object.keys(DAGAR).map(d => E('td', {}, tim(timmar(S[d], a)))))))), E('p', { class: 'dov' }, 'Tid då minst halva ytan har sol.'));
    let dag = null; const W = 300, X = t => (t - T0) / (T1 - T0) * W; malar = l => {
      [...dagar.children].forEach(b => b.setAttribute('aria-pressed', b.dataset.d === l.dag)); if (l.dag !== dag) {
        dag = l.dag; const D = S[dag]; text.textContent = SOLTEXT[dag]; diagram.replaceChildren(); for (const [a, n] of YTOR) {
          const s = G('svg', { viewBox: `0 0 ${W} 26`, preserveAspectRatio: 'none', role: 'img', 'aria-label': `${n}: ${tim(timmar(D, a))} med sol på minst halva ytan` }), v = D.areas[a]; let i = 0; while (i < v.length) { let j = i; while (j < v.length && klass(v[j]) === klass(v[i])) j++; const x0 = Math.max(0, X((D.t0 + i * D.step) / 60)), x1 = Math.min(W, X((D.t0 + j * D.step) / 60)); if (x1 > x0) s.append(G('rect', { x: x0, y: 0, width: x1 - x0 + .3, height: 26, style: `fill:var(--h${klass(v[i])})` })); i = j; }
          s.append(G('line', { class: 'nu', y1: 0, y2: 26, style: 'stroke:var(--text);stroke-width:1.6;vector-effect:non-scaling-stroke' })); const vid = e => { const b = s.getBoundingClientRect(), t = T0 + (e.clientX - b.left) / b.width * (T1 - T0); return [t, v[Math.max(0, Math.min(v.length - 1, Math.floor((t * 60 - D.t0) / D.step)))]]; };
          s.addEventListener('pointermove', e => { const [t, q] = vid(e); bubbla.textContent = `kl. ${klocka(Math.floor(t * 6) / 6)}: ${Math.round(q * 100)} % av ytan i sol`; bubbla.hidden = false; bubbla.style.left = Math.min(innerWidth - bubbla.offsetWidth - 8, e.clientX + 12) + 'px'; bubbla.style.top = e.clientY - 38 + 'px'; }); s.addEventListener('pointerleave', () => bubbla.hidden = true); s.addEventListener('click', e => API.tid({ tid: Math.max(3, Math.min(23, vid(e)[0])) })); s.style.cursor = 'pointer'; diagram.append(E('span', {}, n), s);
        }
        const ax = G('svg', { class: 'axel', viewBox: `0 0 ${W} 18`, 'aria-hidden': 'true' }); for (const t of [4, 8, 12, 16, 20]) { const q = G('text', { x: X(t), y: 13, 'text-anchor': t === 4 ? 'start' : 'middle' }); q.textContent = t; ax.append(q); } diagram.append(E('span'), ax);
      } diagram.querySelectorAll('.nu').forEach(q => { const x = X(l.tid); q.setAttribute('x1', x); q.setAttribute('x2', x); });
    }; malar(L);
  }).catch(() => text.textContent = 'Solstudien kunde inte hämtas. Ladda om sidan för att försöka igen.');
}
function planen(el, L, API) {
  const val = E('div', { class: 'val', role: 'group', 'aria-label': 'Våning' }), tab = E('div', { style: 'margin-top:12px' }), rita = v => { [...val.children].forEach(b => b.setAttribute('aria-pressed', b.dataset.v === v)); const u = v === 'u'; tab.replaceChildren(tabell(u ? [...RUM.u.map(r => [r[0], r[1]]), ['Nya huset, övre plan', 'ca 44 m²']] : [['Befintligt hus, utan loft', 'ca 43 m²'], ['Förhall', 'knappt 6 m²'], ['Nya huset, två plan', 'ca 93 m²'], ['Vinterträdgård', 'ca 26 m²'], ['Tillsammans', 'ca 168 m²']], true)); };
  for (const [v, n] of [['g', 'Entréplan'], ['u', 'Övervåning']]) val.append(E('button', { 'data-v': v, onclick: () => { rita(v); API.plan(v); } }, n));
  el.append(val, tab, E('p', { class: 'dov', style: 'margin-top:12px' }, 'Golvyta räknad rum för rum, som på ritningarna. Rumshöjden är ca 2,5 m nere och 2,4 m uppe, öppet till nock i sovrummen, som mest ca 4 m. Klicka på ett rum för att ställa dig där. Dra i modellen för att luta och vrida den.'), E('label', { class: 'kryss' }, (() => { const c = E('input', { type: 'checkbox', checked: '' }); c.onchange = () => API.matt(c.checked); return c; })(), ' Visa mått')); rita('g');
}
function farger(el, L, API) {
  el.append(E('p', {}, 'Välj en kulör och se den i huset, i samma ljus. Ockra och salvia är det vi har ritat med hittills.')); for (const f of FARGER) {
    const g = E('div', { class: 'prover', role: 'group', 'aria-label': f.namn }); f.val.forEach(([n, h], i) => g.append(E('button', { 'aria-pressed': L.farg[f.id] === i, onclick: () => { API.farg(f, i); [...g.children].forEach((b, j) => b.setAttribute('aria-pressed', j === i)); if (f.kap !== 'farger') visaRum.hidden = false; } }, E('i', { style: `background:${h}` }), n))); const visaRum = E('button', { class: 'lank', onclick: () => API.gaTillKapitel(f.kap) }, 'Se det i ' + (f.id === 'kok' ? 'köket' : 'hallen')); visaRum.hidden = f.kap === 'farger'; el.append(E('h2', {}, f.namn), g); if (f.kap !== 'farger') el.append(E('div', { class: 'val', style: 'margin-top:8px' }, visaRum));
  }
}
function nasta(el, L) {
  el.append(E('h2', { style: 'margin-top:0' }, 'Det som ska byggas'), tabell([['Byggnadsarea, använd av tillåten', 'ca 143 av 160 m²'], ['Trägolv i rummen, utan loftet', 'ca 115 m²'], ['Terrakotta i hallar och vinterträdgård', 'ca 45 m²'], ['Isolerglas i vinterträdgårdens tak', 'ca 29 m²'], ['Isolerglas i vinterträdgårdens gavlar', 'ca 27 m²'], ['Fasadpanel på nya huset', 'ca 148 m²'], ['Tegeltak på nya huset', 'ca 85 m²']]), E('p', { class: 'dov', style: 'margin-top:8px' }, 'Uppmätt direkt i modellen, utan spill.'),
    E('h2', {}, 'Kostnad'), E('p', {}, 'Troligt 6,9 miljoner kronor, rimligt spann 5,8–7,7, med moms och före rotavdrag. Bara det nödvändiga landar runt 6,0 miljoner. Förhallen, lofttrappan, köket, marken och förstärkningarna från förgranskningen är med.'), E('p', {}, E('a', { href: 'https://claude.ai/artifact/ACw83ZDzToH29do8D2xphe', target: '_blank', rel: 'noopener' }, 'Öppna byggindex'), ' och välj bland alla 85 poster, med mängd, svårighet och pris.'),
    E('h2', {}, 'Att bestämma nu'), E('ol', {}, E('li', {}, 'Kulörerna. Just nu: ' + FARGER.map(f => `${f.kort} i ${f.val[L.farg[f.id]][0].toLowerCase()}`).join(', ') + '.'), E('li', {}, 'Vinterträdgården: färdigt system från en leverantör, ca 300 000–650 000 kr, eller platsbyggd.')),
    E('h2', {}, 'Därefter'), E('ol', {}, E('li', {}, 'Ta med ritningssatsen till byggaren: 20 blad i A3, A-00 till A-19, och en CAD-fil. Försättsbladet listar vad ni ska fråga om.'), E('li', {}, 'Marken mäts in med en nybyggnadskarta. Detaljplanen tillåter 6,0 m byggnadshöjd och huset landar på 5,8–6,1 m, så höjden måste kontrolleras först.'), E('li', {}, 'Fyra provgropar, en i varje hörn, visar var berget ligger och hur mycket stödmur som behövs.'), E('li', {}, 'Konstruktören räknar om bärningen. Underlaget är klart: fyra blad, K-01 till K-04.'), E('li', {}, 'Bygglovsritningar tas fram och ansökan lämnas till Vaxholms stad.'), E('li', {}, 'Offerter begärs på samma mängder, så att de går att jämföra.')));
}
export const panel = {
  visa(k, L, API) {
    const el = document.getElementById('innehall'); el.replaceChildren(); malar = null; bubbla.hidden = true; if (k.text) el.append(E('p', {}, k.text));
    if (k.vaxla) { const g = E('div', { class: 'val', role: 'group', 'aria-label': 'Välj bild', style: 'margin-top:12px' }); k.vaxla.forEach(([n, v, b]) => g.append(E('button', { 'aria-pressed': L.bild === b, onclick: () => L.bild !== b && API.vy(v, b) }, n))); el.append(g); }
    ({ solen, planen, farger, nasta })[k.panel]?.(el, L, API);
  }, tid(L) { malar?.(L); },
};
