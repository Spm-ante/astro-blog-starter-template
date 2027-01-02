# Split the model into lightmapped planes and vertex-lit parts, shared by bake.py and export.
from lib import *
import house, furn, site_
SKIPLM = {'glass', 'glassr', 'pane', 'glow', 'paper', 'mirror', 'brass', 'steel', 'copper', 'iron', 'water', 'grass', 'forest', 'granite', 'soil', 'clay', 'leaf', 'leafd', 'leafb', 'leafy', 'needle'}; NOLIGHT = {'glass', 'glassr', 'glow'}
LEAF = {'leaf', 'leafd', 'leafb', 'leafy', 'needle', 'petalr', 'petalp', 'petalw', 'petalv', 'grassb'}
OUTM = {'extold', 'ochre', 'soffit', 'concrete', 'brick'}; FLOORM = {'floor', 'terracotta', 'mosaic', 'paving'}; AW = 2048
def comps(F, nv):
    p = np.arange(nv)
    def find(a):
        while p[a] != a: p[a] = p[p[a]]; a = p[a]
        return a
    for a, b, c in F: ra, rb, rc = find(a), find(b), find(c); p[rb] = ra; p[find(rc)] = ra
    return np.array([find(f[0]) for f in F])
def tess(V, N, U, F, L):
    """Split edges longer than L (conforming)."""
    for _ in range(6):
        E = np.stack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]], 1); el = np.linalg.norm(V[E[..., 0]] - V[E[..., 1]], axis=-1); lg = el > L
        if not lg.any(): break
        es = np.sort(E, -1); key = es[..., 0] * len(V) + es[..., 1]; uq, inv = np.unique(key[lg], return_inverse=True); a, b = uq // len(V), uq % len(V); mid = np.full(key.shape, -1); mid[lg] = inv + len(V); V = np.concatenate([V, (V[a] + V[b]) / 2]); n = N[a] + N[b]; N = np.concatenate([N, n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-12)]); U = np.concatenate([U, (U[a] + U[b]) / 2]); out = [F[~lg.any(1)]]; k = lg.sum(1)
        for i in np.nonzero(k)[0]:
            v, m = F[i], mid[i]
            if k[i] == 3: out.append([[v[0], m[0], m[2]], [m[0], v[1], m[1]], [m[2], m[1], v[2]], [m[0], m[1], m[2]]])
            elif k[i] == 1: j = int(np.argmax(lg[i])); q = [v[j], v[(j + 1) % 3], v[(j + 2) % 3]]; out.append([[q[0], m[j], q[2]], [m[j], q[1], q[2]]])
            else: j = int(np.argmin(lg[i])); q = [v[j], v[(j + 1) % 3], v[(j + 2) % 3]]; m1, m2 = m[(j + 1) % 3], m[(j + 2) % 3]; out.append([[m1, q[2], m2], [q[0], q[1], m1], [q[0], m1, m2]])
        F = np.concatenate([np.asarray(o, np.int64).reshape(-1, 3) for o in out])
    return V, N, U, F
def pack(sz, W):
    """Skyline packing; returns positions and height."""
    o = np.argsort([-h * 10000 - w for w, h in sz]); sky = np.zeros(W, int); pos = [None] * len(sz)
    for i in o:
        w, h = sz[i]; from numpy.lib.stride_tricks import sliding_window_view as sw; t = sw(sky, w).max(1); x = int(np.argmin(t)); y = int(t[x]); pos[i] = (x, y); sky[x:x + w] = y + h
    return pos, int(sky.max())
def split(scale=.86):
    charts, vtx = [], []
    for (l, m), b in sorted(BUCKETS.items()):
        V, N, U, F = b.arrays(); isf = np.zeros(len(F), bool)
        if m not in SKIPLM and not m.startswith('petal'):
            fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); ar = np.linalg.norm(fn, axis=1); fn = fn / (ar[:, None] + 1e-15); fl = (np.einsum('ijk,ik->ij', N[F], fn) > .9995).all(1) & (ar > 1e-6); idx = np.nonzero(fl)[0]
            if len(idx):
                c = comps(F[idx], len(V))
                for r in np.unique(c):
                    fi = idx[c == r]; vi, inv = np.unique(F[fi], return_inverse=True); n = fn[fi[0]]; ax = int(np.argmax(np.abs(n))); e1 = np.zeros(3); e1[1 if ax == 0 else 0] = 1; e1 -= n * e1.dot(n); e1 /= np.linalg.norm(e1); e2 = np.cross(n, e1); P = V[vi]; a, bb = P @ e1, P @ e2; w, h = np.ptp(a), np.ptp(bb)
                    if w * h < .16 or min(w, h) < .16: continue
                    d = (24 if m in OUTM and n[2] > -.5 else 58 if m in FLOORM and l != 'SITE' else 30 if l == 'SITE' else 42) * scale; pw, ph = max(4, round(w * d)), max(4, round(h * d)); pw, ph = min(pw, 700), min(ph, 700); isf[fi] = True
                    charts.append(dict(l=l, m=m, V=P, N=N[vi], U=U[vi], F=inv.reshape(-1, 3), n=n, e1=e1, e2=e2, a0=a.min(), a1=a.max(), b0=bb.min(), b1=bb.max(), d=P[0] @ n, pw=pw, ph=ph, uv=np.stack([(a - a.min()) / w, (bb - bb.min()) / h], 1)))
        R = F[~isf]
        if len(R): vi, inv = np.unique(R, return_inverse=True); q = (V[vi], N[vi], U[vi], inv.reshape(-1, 3)); q = tess(*q, .8 if l[0] in 'SR' and l != 'S_old' or m in OUTM else .55) if l != 'SITE' and m not in NOLIGHT and m != 'clay' else q; vtx.append(dict(l=l, m=m, V=q[0], N=q[1], U=q[2], F=q[3]))
    pos, H = pack([(c['pw'] + 2, c['ph'] + 2) for c in charts], AW)
    for c, (x, y) in zip(charts, pos): c['x'], c['y'] = x + 1, y + 1
    return charts, vtx, H
def model(): WEB[0] = True; house.build(); furn.build(); site_.build(False)
if __name__ == '__main__':
    model(); c, v, H = split(); print('charts', len(c), 'atlas', AW, H, 'tris', sum(len(q['F']) for q in c), 'vtx tris', sum(len(q['F']) for q in v), 'verts', sum(len(q['V']) for q in v)); by = {}
    for q in v: by[q['l']] = by.get(q['l'], 0) + len(q['F'])
    print(by)
