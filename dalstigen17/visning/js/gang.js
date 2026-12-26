// Var man kan gå: två våningar, trappan och trädgården. Allt i modellens koordinater (x, y, höjd).
const bin = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
export class Gang {
  constructor(d) {
    Object.assign(this, d); const N = this.nx * this.ny;
    this.fri = d.f.map(s => { const b = bin(s), o = new Uint8Array(N); for (let i = 0; i < N; i++) o[i] = b[i >> 3] >> (7 - (i & 7)) & 1; return o; });
    this.hojd = d.h.map(s => Float32Array.from(bin(s), v => v / 32 - 4));
    // bara ytor som hänger ihop med trädgården räknas som gångbara
    const sedd = [new Uint8Array(N), new Uint8Array(N)], ko = [this.ix(-6, -3)]; sedd[0][ko[0]] = 1; while (ko.length) { const k = ko.pop(), l = k >= N ? 1 : 0, c = k % N, x = c % this.nx, y = (c - x) / this.nx; for (const [p, q] of [[1, 0], [-1, 0], [0, 1], [0, -1], [0, 0]]) for (const m of [l, 1 - l]) { const u = x + p, v = y + q, n = v * this.nx + u; if (u < 0 || v < 0 || u >= this.nx || v >= this.ny || sedd[m][n] || !this.fri[m][n] || Math.abs(this.hojd[m][n] - this.hojd[l][c]) > .4) continue; sedd[m][n] = 1; ko.push(n + m * N); } } this.fri = sedd;
    // avstånd till hinder, så att vägen hålls mitt i rummen
    this.luft = this.fri.map(f => { const L = new Uint8Array(N).fill(9); for (let i = 0; i < N; i++) if (!f[i]) L[i] = 0; for (let p = 0; p < 6; p++) for (let y = 1; y < this.ny - 1; y++) for (let x = 1; x < this.nx - 1; x++) { const i = y * this.nx + x; L[i] = Math.min(L[i], 1 + Math.min(L[i - 1], L[i + 1], L[i - this.nx], L[i + this.nx])); } return L; });
  }
  ix(x, y) { const i = Math.floor((x - this.x0) / this.g), j = Math.floor((y - this.y0) / this.g); return i < 0 || j < 0 || i >= this.nx || j >= this.ny ? -1 : j * this.nx + i; }
  xy(i) { return [this.x0 + (i % this.nx + .5) * this.g, this.y0 + (Math.floor(i / this.nx) + .5) * this.g]; }
  ar(l, x, y) { const i = this.ix(x, y); return i >= 0 && this.fri[l][i] === 1; }
  z(l, x, y) {
    // bilinjär höjd över fria rutor
    const fx = (x - this.x0) / this.g - .5, fy = (y - this.y0) / this.g - .5, i = Math.floor(fx), j = Math.floor(fy); let s = 0, w = 0, c = this.ix(x, y); if (c < 0) return 0; const h0 = this.hojd[l][c];
    for (const [a, b] of [[0, 0], [1, 0], [0, 1], [1, 1]]) { const p = i + a, q = j + b; if (p < 0 || q < 0 || p >= this.nx || q >= this.ny) continue; const k = q * this.nx + p; if (!this.fri[l][k] || Math.abs(this.hojd[l][k] - h0) > .4) continue; const v = (a ? fx - i : 1 - fx + i) * (b ? fy - j : 1 - fy + j); s += v * this.hojd[l][k]; w += v; }
    return w > 1e-3 ? s / w : h0;
  }
  narmast(l, x, y, r = 12) {
    let b = -1, bd = 1e9; const i = Math.floor((x - this.x0) / this.g), j = Math.floor((y - this.y0) / this.g);
    for (let q = -r; q <= r; q++) for (let p = -r; p <= r; p++) { const a = i + p, c = j + q; if (a < 0 || c < 0 || a >= this.nx || c >= this.ny) continue; const k = c * this.nx + a; if (!this.fri[l][k]) continue; const d = p * p + q * q; if (d < bd) { bd = d; b = k; } }
    return b;
  }
  // kortaste vägen mellan två punkter, även mellan våningarna
  vag(l0, x0, y0, l1, x1, y1) {
    const N = this.nx * this.ny, a = this.narmast(l0, x0, y0, 28), b = this.narmast(l1, x1, y1, 28); if (a < 0 || b < 0) return null;
    const S = a + l0 * N, T = b + l1 * N, D = new Float32Array(2 * N).fill(1e9), P = new Int32Array(2 * N).fill(-1), klar = new Uint8Array(2 * N), [tx, ty] = this.xy(b);
    const H = [], F = [], push = (k, f) => { let i = H.length; H.push(k); F.push(f); while (i) { const p = i - 1 >> 1; if (F[p] <= f) break; H[i] = H[p]; F[i] = F[p]; i = p; } H[i] = k; F[i] = f; };
    const pop = () => { const t = H[0], k = H.pop(), f = F.pop(); if (H.length) { let i = 0; for (;;) { let c = 2 * i + 1; if (c >= H.length) break; if (c + 1 < H.length && F[c + 1] < F[c]) c++; if (F[c] >= f) break; H[i] = H[c]; F[i] = F[c]; i = c; } H[i] = k; F[i] = f; } return t; };
    const est = k => { const [x, y] = this.xy(k % N); return Math.hypot(x - tx, y - ty) / this.g; }; D[S] = 0; push(S, est(S));
    while (H.length) {
      const k = pop(); if (k === T) break; if (klar[k]) continue; klar[k] = 1; const l = k >= N ? 1 : 0, c = k % N, x = c % this.nx, y = (c - x) / this.nx, h = this.hojd[l][c];
      for (let q = -1; q <= 1; q++) for (let p = -1; p <= 1; p++) for (const m of [l, 1 - l]) {
        if (!p && !q && m === l) continue; const u = x + p, v = y + q; if (u < 0 || v < 0 || u >= this.nx || v >= this.ny) continue; const n = v * this.nx + u, K = n + m * N;
        if (klar[K] || !this.fri[m][n] || Math.abs(this.hojd[m][n] - h) > .4) continue; if (p && q && !(this.fri[l][c + p] && this.fri[l][c + q * this.nx])) continue;
        const d = D[k] + Math.hypot(p, q) * (1 + Math.max(0, 5 - this.luft[m][n]) * .5) + (m !== l ? .01 : 0); if (d < D[K]) { D[K] = d; P[K] = k; push(K, d + est(K)); }
      }
    }
    if (P[T] < 0 && T !== S) return null; let w = []; for (let k = T; k >= 0; k = P[k]) { const l = k >= N ? 1 : 0, [x, y] = this.xy(k % N); w.push([x, y, this.hojd[l][k % N], l]); } w.reverse(); w[0][0] = x0; w[0][1] = y0;
    for (let s = 0; s < 14; s++) w = w.map((p, i) => i && i < w.length - 1 ? [(w[i - 1][0] + 2 * p[0] + w[i + 1][0]) / 4, (w[i - 1][1] + 2 * p[1] + w[i + 1][1]) / 4, (w[i - 1][2] + 2 * p[2] + w[i + 1][2]) / 4, p[3]] : p);
    let L = 0; const o = [[...w[0], 0]]; for (let i = 1; i < w.length; i++) { L += Math.hypot(w[i][0] - w[i - 1][0], w[i][1] - w[i - 1][1]); o.push([...w[i], L]); } return { p: o, L };
  }
  // ett steg med krock och glidning längs väggar; byter våning i trappan
  steg(s, dx, dy) {
    const n = Math.max(1, Math.ceil(Math.hypot(dx, dy) / .05)), ok = (x, y) => { for (const l of [s.l, 1 - s.l]) { const i = this.ix(x, y); if (i >= 0 && this.fri[l][i] && Math.abs(this.hojd[l][i] - s.h) < .42) return l; } return -1; };
    for (let i = 0; i < n; i++) { let l = ok(s.x + dx / n, s.y + dy / n); if (l >= 0) { s.x += dx / n; s.y += dy / n; } else if ((l = ok(s.x + dx / n, s.y)) >= 0) s.x += dx / n; else if ((l = ok(s.x, s.y + dy / n)) >= 0) s.y += dy / n; else return; s.l = l; s.h = this.hojd[l][this.ix(s.x, s.y)]; }
  }
  // närmaste fria golvyta till en träffad punkt
  golv(x, y, z) { const l = z > 2.5 ? 1 : 0, k = this.narmast(l, x, y, 18); return k < 0 ? null : { l, x: this.xy(k)[0], y: this.xy(k)[1] }; }
}
