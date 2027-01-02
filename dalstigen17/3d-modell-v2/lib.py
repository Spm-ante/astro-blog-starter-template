# Mesh accumulator and primitives. x east (ridge direction), y north, z up, metres. One bucket per (layer, material).
import numpy as np, math
from contextlib import contextmanager
rng = np.random.default_rng(1717); INST = {}; WEB = [False]
BUCKETS = {}; STATE = {'layer': 'misc', 'M': np.eye(4), 'inst': None}
class Bucket:
    def __init__(s): s.V, s.N, s.U, s.F, s.n = [], [], [], [], 0
    def add(s, V, N, U, F): s.V.append(V); s.N.append(N); s.U.append(U); s.F.append(F + s.n); s.n += len(V)
    def arrays(s): return np.concatenate(s.V), np.concatenate(s.N), np.concatenate(s.U), np.concatenate(s.F)
@contextmanager
def layer(n):
    o = STATE['layer']; STATE['layer'] = n
    try: yield
    finally: STATE['layer'] = o
@contextmanager
def at(x=0, y=0, z=0, rz=0, rx=0, ry=0, s=1.0):
    o = STATE['M']; c = lambda a: (math.cos(math.radians(a)), math.sin(math.radians(a)))
    (cz, sz), (cx, sx), (cy, sy) = c(rz), c(rx), c(ry)
    Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1.0]]); Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]); Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    T = np.eye(4); T[:3, :3] = Rz @ Ry @ Rx * s; T[:3, 3] = (x, y, z); STATE['M'] = o @ T
    try: yield
    finally: STATE['M'] = o
def emit(m, V, N, U, F):
    V = np.asarray(V, float); N = np.asarray(N, float); U = np.asarray(U, float); F = np.asarray(F, np.int64)
    if len(F) == 0: return
    if F.shape[1] == 4: F = np.concatenate([F[:, [0, 1, 2]], F[:, [0, 2, 3]]])
    M = STATE['M']; V = V @ M[:3, :3].T + M[:3, 3]; N = N @ M[:3, :3].T; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12
    BUCKETS.setdefault((STATE['layer'], m), Bucket()).add(V, N, U, F)
def flat(m, polys, uvs=None, grain=None):
    """Flat shaded polygons (convex, CCW from outside)."""
    for k, P in enumerate(polys):
        P = np.asarray(P, float); n = np.cross(P[1] - P[0], P[2] - P[0]); n /= np.linalg.norm(n) + 1e-12
        U = planar(P, n, grain) if uvs is None else uvs[k]; F = [(0, i, i + 1) for i in range(1, len(P) - 1)]; emit(m, P, np.repeat(n[None], len(P), 0), U, F)
def planar(P, n, grain=None, off=(0, 0)):
    """UV in metres; U along the grain axis ('x','y','z') when it lies in the plane."""
    ax = int(np.argmax(np.abs(n))); inpl = [i for i in range(3) if i != ax]; g = {'x': 0, 'y': 1, 'z': 2}.get(grain)
    if g is None or g == ax: ext = [np.ptp(P[:, i]) for i in inpl]; g = inpl[int(np.argmax(ext))] if grain is None or g == ax else inpl[0]
    o = [i for i in inpl if i != g][0]; return np.stack([P[:, g] + off[0], P[:, o] + off[1]], 1)

# ---- chamfered box: 24 verts, normals continuous over the chamfer so edges catch light
_S = np.array([[-1, -1, -1], [1, -1, -1], [1, 1, -1], [-1, 1, -1], [-1, -1, 1], [1, -1, 1], [1, 1, 1], [-1, 1, 1]], float)
_FACES = [((0, 3, 2, 1), 2, -1), ((4, 5, 6, 7), 2, 1), ((0, 1, 5, 4), 1, -1), ((1, 2, 6, 5), 0, 1), ((2, 3, 7, 6), 1, 1), ((3, 0, 4, 7), 0, -1)]
NBOX = [0]
def box(x, y, z, m, b=0.003, grain=None, world=False, skip=()):
    x, y, z = sorted(x), sorted(y), sorted(z); lo = np.array([x[0], y[0], z[0]], float); hi = np.array([x[1], y[1], z[1]], float); d = hi - lo
    if d.min() < 1e-5: return
    if WEB[0] and b < .005: b = 0.0
    b = min(b, d.min() * 0.32); c, h = (lo + hi) / 2, d / 2
    if TAT > 1: NBOX[0] += 1; h = h + .00005 * (NBOX[0] * 7 % 11)   # photographs: up to half a millimetre apart, so two boards never share a plane (that turns black)
    g = grain or 'xyz'[int(np.argmax(d))]; off = (0, 0) if world else rng.random(2) * 7
    V, N, U, F, idx = [], [], [], [], {}
    for fi, (q, ax, sg) in enumerate(_FACES):
        if fi in skip: continue
        n = np.zeros(3); n[ax] = sg; base = len(V)
        P = np.array([c + _S[k] * (h - b * (1 - (np.arange(3) == ax))) for k in q])
        for j, k in enumerate(q): idx[(fi, k)] = base + j
        V += list(P); N += [n] * 4; U += list(planar(P, n, g, off)); F.append((base, base + 1, base + 2, base + 3))
    T = [(f[0], f[1], f[2]) for f in F] + [(f[0], f[2], f[3]) for f in F]
    if b > 1e-6:
        E = {}
        for fi, (q, ax, sg) in enumerate(_FACES):
            if fi in skip: continue
            for a in range(4): i, j = q[a], q[(a + 1) % 4]; E.setdefault(frozenset((i, j)), []).append((fi, i, j))
        for k, v in E.items():
            if len(v) == 2: (f1, i, j), (f2, _, _) = v; a, bb, cc, dd = idx[(f1, i)], idx[(f1, j)], idx[(f2, j)], idx[(f2, i)]; T += [(a, dd, cc), (a, cc, bb)]
        for k in range(8):
            fs = [fi for fi, (q, _, _) in enumerate(_FACES) if k in q and fi not in skip]
            if len(fs) == 3:
                t = [idx[(f, k)] for f in fs]; p = [np.array(V[i]) for i in t]
                if np.dot(np.cross(p[1] - p[0], p[2] - p[0]), _S[k]) < 0: t = t[::-1]
                T.append(tuple(t))
    emit(m, V, N, U, T)
TAT = 1   # denser cushions for the photographs
def rbox(x, y, z, m, r=0.05, n=4, puff=0.0, wr=0.0, grain='x', seed=0):
    """Rounded, optionally puffed box for cushions and mattresses."""
    x, y, z = sorted(x), sorted(y), sorted(z); lo = np.array([x[0], y[0], z[0]], float); hi = np.array([x[1], y[1], z[1]], float); c, h = (lo + hi) / 2, (hi - lo) / 2; r = min(r, h.min() * 0.98); inner = h - r; k = (7 if puff else 2) * TAT; n = n * (2 if TAT > 1 and puff else 1)
    ang = np.linspace(0, math.pi / 4, n + 1); prs = [(-1, a, 0) for a in ()]
    for fi, (q, ax, sg) in enumerate(_FACES):
        u, v = [i for i in range(3) if i != ax]
        if sg * (1 if (u, v) in ((0, 1), (1, 2)) else -1) < 0: u, v = v, u
        def axis(i):  # parameter pairs (inner position, tan offset)
            t = np.tan(ang); a = [(-inner[i], -tt) for tt in t[::-1]]; mid = [(p, 0.0) for p in np.linspace(-inner[i], inner[i], k + 1)[1:-1]]; b = [(inner[i], tt) for tt in t]; return np.array(a + mid + b)
        A, B = axis(u), axis(v); na, nb = len(A), len(B); D = np.zeros((na, nb, 3)); P = np.zeros((na, nb, 3)); D[..., ax] = sg; D[..., u] = A[:, 1][:, None]; D[..., v] = B[:, 1][None, :]
        D /= np.linalg.norm(D, axis=-1, keepdims=True); P[..., ax] = sg * inner[ax]; P[..., u] = A[:, 0][:, None]; P[..., v] = B[:, 0][None, :]; P = P + D * r
        if puff or wr:
            su, sv = [(q_[:, 0] + q_[:, 1] * r * .7071) / (inner[i] + r * .7071) for q_, i in ((A, u), (B, v))]; uu, vv = np.meshgrid(su, sv, indexing='ij')   # exactly +-1 on the seam, so neighbouring sides always meet
            w = np.clip(1 - uu ** 2, 0, 1) * np.clip(1 - vv ** 2, 0, 1); bump = min(puff, .30 * min(h[u], h[v])) * w ** .6
            if wr: bump = bump + wr * w * (np.sin(7 * uu + seed) * np.sin(5 * vv + 2 * seed) + 0.6 * np.sin(13 * uu - 9 * vv + seed))
            P[..., ax] += sg * bump
        gu = {'x': 0, 'y': 1, 'z': 2}[grain]; o = [i for i in (u, v) if i != gu]; a0 = gu if gu in (u, v) else u; b0 = o[0] if gu in (u, v) else v
        U = np.stack([P[..., a0] + c[a0], P[..., b0] + c[b0]], -1); grid(m, P + c, U, D if not puff else None)
def grid(m, P, U, N=None, flip=False, closeu=False):
    P = np.asarray(P, float); a, b = P.shape[:2]
    if N is None:
        du = np.gradient(P, axis=0) if not closeu else np.roll(P, -1, 0) - np.roll(P, 1, 0); dv = np.gradient(P, axis=1); N = np.cross(du, dv); L = np.linalg.norm(N, axis=-1, keepdims=True); N = N / np.maximum(L, 1e-12); z = L[..., 0] < 1e-10
        for j in range(1, b): N[:, j] = np.where(z[:, j][:, None], N[:, j - 1], N[:, j])
        for j in range(b - 2, -1, -1): N[:, j] = np.where(z[:, j][:, None], N[:, j + 1], N[:, j])
        if flip: N = -N
    I = np.arange(a * b).reshape(a, b); q = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4)
    if flip: q = q[:, ::-1]
    emit(m, P.reshape(-1, 3), np.asarray(N).reshape(-1, 3), np.asarray(U).reshape(-1, 2), q)
def sheet(m, f, nu, nv, su=1.0, sv=1.0, double=False, th=0.0):
    u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing='ij'); P = np.stack(np.broadcast_arrays(*f(u, v)), -1).astype(float); U = np.stack([u * su, v * sv], -1); grid(m, P, U)
    if double: grid(m, P, U, flip=True) if not th else None
def lathe(m, prof, x=0, y=0, z=0, seg=24, sharp=40, a0=0, a1=360):
    """prof = [(r, z)...] from bottom to top along the outside."""
    p = np.asarray(prof, float); a = np.radians(np.linspace(a0, a1, seg + 1)); d = np.diff(p, axis=0); L = np.linalg.norm(d, axis=1); k = L > 1e-9; p = np.concatenate([p[:1], p[1:][k]]); d = d[k]; L = L[k]
    sn = np.stack([d[:, 1] / L, -d[:, 0] / L], 1); s = np.concatenate([[0], np.cumsum(L)])
    for i in range(len(d)):
        n0, n1 = sn[i], sn[i]
        if i > 0 and np.dot(sn[i - 1], sn[i]) > math.cos(math.radians(sharp)): n0 = sn[i - 1] + sn[i]; n0 = n0 / np.linalg.norm(n0)
        if i < len(d) - 1 and np.dot(sn[i + 1], sn[i]) > math.cos(math.radians(sharp)): n1 = sn[i + 1] + sn[i]; n1 = n1 / np.linalg.norm(n1)
        V, N, U = [], [], []
        for (r, zz), nn, ss in ((p[i], n0, s[i]), (p[i + 1], n1, s[i + 1])):
            V.append(np.stack([x + r * np.cos(a), y + r * np.sin(a), np.full_like(a, z + zz)], -1)); N.append(np.stack([nn[0] * np.cos(a), nn[0] * np.sin(a), np.full_like(a, nn[1])], -1)); U.append(np.stack([np.full_like(a, ss), a * max(p[i][0], p[i + 1][0], 0.01)], -1))
        V, N, U = np.stack(V, 1), np.stack(N, 1), np.stack(U, 1); grid(m, V, U, N)
def cyl(m, x, y, z0, z1, r0, r1=None, seg=20): r1 = r0 if r1 is None else r1; lathe(m, [(0, 0), (r0, 0), (r1, z1 - z0), (0, z1 - z0)], x, y, z0, seg)
def tube(m, pts, r, seg=8, caps=True):
    P = np.asarray(pts, float); n = len(P); R = np.broadcast_to(np.asarray(r, float), (n,)); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-12
    ref = np.array([0, 0, 1.0]) if abs(T[0][2]) < 0.9 else np.array([1.0, 0, 0]); B = np.cross(T[0], ref); B /= np.linalg.norm(B); fr = []
    for t in T: B = B - t * np.dot(B, t); B /= np.linalg.norm(B) + 1e-12; fr.append((B, np.cross(t, B)))
    a = np.linspace(0, 2 * math.pi, seg + 1); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    N = np.stack([np.cos(a)[:, None] * b + np.sin(a)[:, None] * c for b, c in fr]); V = P[:, None] + N * R[:, None, None]; U = np.stack([np.repeat(s[:, None], seg + 1, 1), np.repeat((a * R.mean())[None], n, 0)], -1); grid(m, V, U, N, flip=True) if False else _tube(m, V, U, N)
    if caps:
        for i, sg in ((0, -1), (-1, 1)):
            c = V[i][:-1]; F = [(0, k, k + 1) if sg > 0 else (0, k + 1, k) for k in range(1, seg - 1)]; emit(m, c, np.repeat((T[i] * sg)[None], seg, 0), c[:, :2], F)
def _tube(m, V, U, N):
    a, b = V.shape[:2]; I = np.arange(a * b).reshape(a, b); q = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); A = V.reshape(-1, 3)[q[0]]; n = np.cross(A[1] - A[0], A[2] - A[0])
    if np.dot(n, N.reshape(-1, 3)[q[0][0]]) < 0: q = q[:, ::-1]
    emit(m, V.reshape(-1, 3), N.reshape(-1, 3), U.reshape(-1, 2), q)
def curve(pts, n=24):   # Catmull-Rom through points
    P = np.asarray(pts, float); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); out = []; k = len(P) - 3
    for i in range(k):
        t = np.linspace(0, 1, max(2, n // k), endpoint=(i == k - 1))[:, None]; a, b, c, d = P[i:i + 4]; out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out)
def beam(m, p0, p1, w, h, up=(0, 0, 1), b=0.003):
    """Box of width w, height h running from p0 to p1 (centre line)."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); d = p1 - p0; L = np.linalg.norm(d); d /= L; u = np.asarray(up, float); s = np.cross(d, u); s /= np.linalg.norm(s); u = np.cross(s, d); o = STATE['M']; T = np.eye(4); T[:3, 0] = d; T[:3, 1] = -s; T[:3, 2] = u; T[:3, 3] = p0; STATE['M'] = o @ T
    box((0, L), (-w / 2, w / 2), (-h / 2, h / 2), m, b, grain='x'); STATE['M'] = o
def tess(poly):
    q = [tuple(p) for p in poly]; I = list(range(len(q))); T = []; cr = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])   # ear clipping, CCW
    while len(I) > 3:
        for k in range(len(I)):
            i, j, l = I[k - 1], I[k], I[(k + 1) % len(I)]
            if cr(q[i], q[j], q[l]) <= 1e-14: continue
            if any(cr(q[i], q[j], q[p]) > 1e-12 and cr(q[j], q[l], q[p]) > 1e-12 and cr(q[l], q[i], q[p]) > 1e-12 for p in I if p not in (i, j, l)): continue
            T.append((i, j, l)); I.pop(k); break
        else: I.pop(0)   # collinear leftovers
    return T + [tuple(I)]
def prism(poly, axis, a, b, m, grain=None, ends=True, sides=True, smooth=False, mats=None):
    """Extrude a 2D polygon along x (poly in y,z), y (poly in x,z) or z (poly in x,y)."""
    q = np.asarray(poly, float); area = 0.5 * np.sum(q[:, 0] * np.roll(q[:, 1], -1) - np.roll(q[:, 0], -1) * q[:, 1]); q = q[::-1] if area < 0 else q
    put = {'x': lambda p, t: (t, p[0], p[1]), 'y': lambda p, t: (p[0], t, p[1]), 'z': lambda p, t: (p[0], p[1], t)}[axis]; ax = 'xyz'.index(axis); F = tess(q) if ends else []
    for t, sg in ((a, -1), (b, 1)):
        if not ends: break
        P = np.array([put(p, t) for p in q]); n = np.zeros(3); n[ax] = sg; T = []
        for f in F:
            c = np.cross(P[f[1]] - P[f[0]], P[f[2]] - P[f[0]]); T.append(f if c[ax] * sg > 0 else f[::-1])
        emit(m, P, np.repeat(n[None], len(P), 0), planar(P, n, grain), T)
    if sides:
        k = len(q); c = np.array([put(p, a) for p in q]); d = np.array([put(p, b) for p in q]); cen = (c.mean(0) + d.mean(0)) / 2; e = np.roll(q, -1, 0) - q; nn = np.stack([e[:, 1], -e[:, 0]], 1); nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-12; n3 = np.array([put(v, 0.0) for v in nn])
        for i in range(k):
            j = (i + 1) % k; Q = np.array([c[i], c[j], d[j], d[i]]); n = n3[i]; cr = np.cross(Q[1] - Q[0], Q[2] - Q[0]); Q = Q if np.dot(cr, n) > 0 else Q[::-1]; emit((mats or {}).get(i, m) if area >= 0 else (mats or {}).get(k - 2 - i if i < k - 1 else k - 1, m), Q, np.repeat(n[None], 4, 0), planar(Q, n, grain), [(0, 1, 2, 3)])
def arcp(cx, cz, r, a0, a1, n=20): return [(cx + r * math.cos(t), cz + r * math.sin(t)) for t in np.radians(np.linspace(a0, a1, n))]
def ring(cx, cz, r0, r1, a0, a1, axis, a, b, m, n=20):   # flat ring sector extruded, as convex pieces
    o, i = arcp(cx, cz, r1, a0, a1, n), arcp(cx, cz, r0, a0, a1, n)
    for k in range(n - 1): prism([i[k], o[k], o[k + 1], i[k + 1]], axis, a, b, m)

# ---- walls with openings
def cells(a, b, z0, z1, ops, top=None):
    cuts = sorted(set([a, b] + [min(max(v, a), b) for o in ops for v in o[:2]]))
    for u0, u1 in zip(cuts[:-1], cuts[1:]):
        if u1 - u0 < 1e-4: continue
        um, cz = (u0 + u1) / 2, z0
        for za, zb in sorted((max(o[2], z0), min(o[3], z1)) for o in ops if o[0] < um < o[1] and o[3] > z0 and o[2] < z1):
            if za - cz > 1e-4: yield u0, u1, cz, za
            cz = max(cz, zb)
        if z1 - cz > 1e-4: yield u0, u1, cz, z1
def wall(axis, a, b, t, z0, z1, m, ops=(), grain=None, bev=0.0, world=True):
    for u0, u1, za, zb in cells(a, b, z0, z1, ops): box((u0, u1) if axis == 'x' else t, t if axis == 'x' else (u0, u1), (za, zb), m, bev, grain, world)
def pbox(axis, u, d, z, m, **k):   # u along the wall, d = depth interval across it
    box(u if axis == 'x' else d, d if axis == 'x' else u, z, m, **k)

FRO = None
def fro(name):
    """Start a room from its recorded random state, so that a change in one room leaves the others (and their photographs) untouched."""
    global FRO
    if FRO is None: import json, os; FRO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fro.json')))
    rng.bit_generator.state = FRO[name]
@contextmanager
def skar(*planes, inside=False):
    """Everything built within the block is cut by a convex region {n.p <= d for all (nx, ny, nz, d)}: what lies inside it is removed (or, with inside=True, only that is kept)."""
    old = dict(BUCKETS); BUCKETS.clear()
    try: yield
    finally:
        new = dict(BUCKETS); BUCKETS.clear(); BUCKETS.update(old)
        for key, b in new.items():
            V, N, U, F = b.arrays(); D = np.stack([V @ np.array(p[:3], float) - p[3] for p in planes], 1); T = D[F]; out = (T >= -1e-7).all(1).any(1); inn = (T <= 1e-7).all((1, 2)); keep = inn if inside else out; B = BUCKETS.setdefault(key, Bucket()); add = []
            for f in F[~(out | inn)]:
                poly = [np.concatenate([V[i], N[i], U[i]]) for i in f]
                for p in planes:
                    n, d = np.array(p[:3], float), p[3]; h = [q[:3] @ n - d for q in poly]; lo, hi = [], []
                    for i in range(len(poly)):
                        a, c, da, dc = poly[i], poly[(i + 1) % len(poly)], h[i], h[(i + 1) % len(poly)]
                        if da <= 0: lo.append(a)
                        if da >= 0: hi.append(a)
                        if da * dc < 0: m = a + (c - a) * da / (da - dc); lo.append(m); hi.append(m)
                    if not inside and len(hi) > 2: add.append(hi)
                    poly = lo
                    if len(poly) < 3: break
                if inside and len(poly) > 2: add.append(poly)
            if keep.any(): vi, inv = np.unique(F[keep], return_inverse=True); B.add(V[vi], N[vi], U[vi], inv.reshape(-1, 3))
            for q in add:
                q = np.array(q); ar = np.linalg.norm(np.cross(q[1:-1, :3] - q[0, :3], q[2:, :3] - q[0, :3]), axis=1).sum()
                if ar > 1e-8: B.add(q[:, :3], q[:, 3:6], q[:, 6:8], np.array([(0, i, i + 1) for i in range(1, len(q) - 1)]))
            if not B.V: del BUCKETS[key]
def proto(fn):
    """Build geometry in its own bucket set, for instancing."""
    old, lay, M = dict(BUCKETS), STATE['layer'], STATE['M']; BUCKETS.clear(); STATE['layer'] = 'p'; STATE['M'] = np.eye(4)
    try: fn(); return {k[1]: b for k, b in BUCKETS.items()}
    finally: BUCKETS.clear(); BUCKETS.update(old); STATE['layer'] = lay; STATE['M'] = M
def place(x, y, z, rz=0.0, s=1.0, sz=None): c, q = math.cos(rz), math.sin(rz); sz = sz or s; return np.array([[c * s, -q * s, 0, x], [q * s, c * s, 0, y], [0, 0, sz, z], [0, 0, 0, 1.0]])
