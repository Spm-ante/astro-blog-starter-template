// skriver stills.json ur kapitlen; exponeringen fylls i ur webbvyn (exp.json) om den finns
import fs from 'fs'; import { KAPITEL } from './js/kapitel.js'; import { sol } from './js/sol.js'; const E = fs.existsSync('exp.json') ? JSON.parse(fs.readFileSync('exp.json')) : {}, o = {};
for (const k of KAPITEL) { if (!k.vy || k.panel) continue; const { az, el } = sol(k.dag, k.tid); for (const [id, v] of k.vaxla ? k.vaxla.map(x => [x[2], x[1]]) : [[k.id, k.vy]]) o[id] = { ...v, az, el, ev: E[id] ? Math.log2(E[id] / 50) : 0 }; }
fs.writeFileSync('../stills.json', JSON.stringify(o, null, 1)); console.log(Object.entries(o).map(([k, v]) => `${k} ${v.az.toFixed(0)}/${v.el.toFixed(1)} ev ${v.ev.toFixed(2)}`).join('\n'));
