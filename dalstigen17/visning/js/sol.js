// Solens läge på Resarö (NOAA:s formler) och modellens norrpil.
export const LAT = 59.43, LON = 18.33, NORR = 29.5;
export const DAGAR = {
  jun: { namn: '21 juni', n: 172, tz: 2 }, sep: { namn: '22 september', n: 265, tz: 2 },
  dec: { namn: '21 december', n: 355, tz: 1 }, mar: { namn: '21 mars', n: 80, tz: 1 },
};
const R = Math.PI / 180;
export function sol(dag, tim) {
  const { n, tz } = DAGAR[dag], g = 2 * Math.PI / 365 * (n - 1 + (tim - tz - 12) / 24), { sin, cos } = Math;
  const eq = 229.18 * (.000075 + .001868 * cos(g) - .032077 * sin(g) - .014615 * cos(2 * g) - .040849 * sin(2 * g));
  const de = .006918 - .399912 * cos(g) + .070257 * sin(g) - .006758 * cos(2 * g) + .000907 * sin(2 * g) - .002697 * cos(3 * g) + .00148 * sin(3 * g);
  const h = ((tim * 60 + eq + 4 * LON - 60 * tz) / 4 - 180) * R, la = LAT * R;
  const el = Math.asin(sin(la) * sin(de) + cos(la) * cos(de) * cos(h));
  const az = (Math.atan2(-sin(h), Math.tan(de) * cos(la) - sin(la) * cos(h)) / R + 360) % 360;
  return { az, el: el / R };
}
export function uppNed(dag) {
  let upp = null, ned = null;
  for (let t = 0; t < 24; t += 1 / 60) { const e = sol(dag, t).el; if (e > -.83) { upp ??= t; ned = t; } }
  return { upp, ned };
}
export const klocka = t => { const m = Math.round(t * 60); return `${Math.floor(m / 60)}.${String(m % 60).padStart(2, '0')}`; };
// riktning mot solen i three-koordinater (x öst längs nocken, y upp, z = -modellens norr)
export function riktning(az, el) { const a = (az - NORR) * R, e = el * R; return [Math.sin(a) * Math.cos(e), Math.sin(e), -Math.cos(a) * Math.cos(e)]; }
