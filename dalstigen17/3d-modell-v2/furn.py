# Furniture, fittings, textiles, plants. Local frames: front of chairs/sofas = +y, front of cabinets = -y.
from lib import *
from house import FL2, RY, ru, GM, GZR, XC
sn, cs = np.sin, np.cos
_n = np.random.default_rng(4).random((64, 64))
def noise(x, y):
    x, y = np.asarray(x, float) % 64, np.asarray(y, float) % 64; i, j = np.floor(x).astype(int), np.floor(y).astype(int); a, b = x - i, y - j; a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b); i1, j1 = (i + 1) % 64, (j + 1) % 64; i, j = i % 64, j % 64
    return (_n[i, j] * (1 - a) + _n[i1, j] * a) * (1 - b) + (_n[i, j1] * (1 - a) + _n[i1, j1] * a) * b - 0.5
# ---------- small parts ----------
def knob(x, z, y=-0.022, m='brass', s=1.0):
    with at(x, y, z, rx=90): lathe(m, [(0, 0), (.009 * s, 0), (.006 * s, .012 * s), (.014 * s, .020 * s), (.015 * s, .026 * s), (.009 * s, .031 * s), (0, .032 * s)], seg=12)
def pull(x, z, L=0.13, y=-0.022, m='brass', vert=False):
    a = [(x, y, z - L / 2), (x, y, z + L / 2)] if vert else [(x - L / 2, y, z), (x + L / 2, y, z)]
    for p in a: tube(m, [p, (p[0], y - 0.028, p[2])], 0.004, 6)
    e = 0.015; d = (0, 0, e) if vert else (e, 0, 0); tube(m, [(a[0][0] - d[0], y - 0.028, a[0][2] - d[2]), (a[1][0] + d[0], y - 0.028, a[1][2] + d[2])], 0.0055, 8)
def front(x0, x1, z0, z1, m, h=None, side=0, bead=True, th=0.022, st=0.058, g=0.0015):
    """Framed front with a beaded inset panel. h: 'pull' | 'vpull' | 'knob'."""
    x0, x1, z0, z1 = x0 + g, x1 - g, z0 + g, z1 - g; y = (-th, 0); st = min(st, (z1 - z0) * .32); box((x0, x0 + st), y, (z0, z1), m, b=.002, grain='z'); box((x1 - st, x1), y, (z0, z1), m, b=.002, grain='z'); box((x0 + st, x1 - st), y, (z0, z0 + st), m, b=.002); box((x0 + st, x1 - st), y, (z1 - st, z1), m, b=.002); box((x0 + st, x1 - st), (-th + .010, 0), (z0 + st, z1 - st), m + '_parl' if bead else m, b=0, grain='z')
    xm = (x0 + x1) / 2; xh = xm if side == 0 else (x0 + st / 2 if side < 0 else x1 - st / 2)
    if h == 'pull': pull(xm, z1 - st / 2, min(.16, (x1 - x0) * .35), -th)
    if h == 'vpull': pull(xh, (z1 - .13) if z0 < 1.0 else z0 + .25, .13, -th, vert=True)
    if h == 'knob': knob(xh, (z1 - .10) if z0 < .5 else z0 + .10, -th)
def body(w, d, z0, z1, m, toe=True, sides=True):
    box((0, w), (0.001, d), (z0, z1), m, b=.001)
    if toe: box((0.0, w), (0.055, d), (0, z0), m, b=0)
def cloth_noise(u, v, a=.01, f=3): return a * (noise(u * f, v * f) + .5 * noise(u * f * 2.3 + 9, v * f * 2.3) + .25 * noise(u * f * 5 + 3, v * f * 5 + 7))
def curtain(x0, x1, z0, z1, m='curtain', folds=7, amp=.03, gather=0.0):   # local xz-plane, y = depth
    w = x1 - x0; ph = rng.random(3) * 6
    def f(u, v):
        s = 1 - gather * sn(np.pi * v) ** 2; x = x0 + w * (.5 + (u - .5) * s); y = amp * (.55 + .45 * (1 - v)) * sn(2 * np.pi * folds * u + ph[0] + .5 * sn(3 * v + ph[1])) + .35 * amp * sn(2 * np.pi * folds * 1.7 * u + ph[2]); return x, y, z0 + (z1 - z0) * v
    P = lambda u, v: np.stack(np.broadcast_arrays(*f(u, v)), -1); u, v = np.meshgrid(np.linspace(0, 1, folds * 8 + 1), np.linspace(0, 1, 5), indexing='ij'); grid(m, P(u, v), np.stack([u * w * 1.6, v * (z1 - z0)], -1))
def rod(x0, x1, z, y=0, m='brass', r=.008): tube(m, [(x0, y, z), (x1, y, z)], r, 8); [lathe_x(m, x, y, z, .016) for x in (x0, x1)]
def lathe_x(m, x, y, z, r): a = np.linspace(-np.pi / 2, np.pi / 2, 7); lathe(m, [(r * math.cos(t), r * math.sin(t)) for t in a], x, y, z, 10)
def ball(m, x, y, z, r, sz=1.0, seg=16, n=9): a = np.linspace(-np.pi / 2, np.pi / 2, n); lathe(m, [(max(r * math.cos(t), 0), sz * r * math.sin(t)) for t in a], x, y, z, seg, sharp=60)
def bowl(m, x, y, z, r, h, t=.006, seg=22): o = [(r * .42, 0), (r * .46, .006)] + [(r * (.46 + .54 * math.sin(k * math.pi / 14)), .006 + (h - .006) * (1 - math.cos(k * math.pi / 14))) for k in range(1, 8)]; i = [(max(a - t, 0), b + t * .6) for a, b in o[::-1][:-1]]; lathe(m, [(0, 0)] + o + [(r - t * .5, h + t * .3)] + i + [(0, .012)], x, y, z, seg, sharp=50)
def vase(m, x, y, z, r, h, neck=.45, seg=20): p = [(0, 0), (r * .55, 0), (r * .8, h * .12), (r, h * .38), (r * .86, h * .62), (r * neck, h * .82), (r * neck * .95, h * .92), (r * neck * 1.2, h)]; lathe(m, p + [(r * neck * 1.0, h), (r * neck * .8, h * .9), (0, h * .85)], x, y, z, seg, sharp=50)
def jar(x, y, z, r, h, fill='bread', lid='oak'): cyl('glass', x, y, z, z + h, r, seg=14); cyl(fill, x, y, z + .004, z + h * rng.uniform(.45, .85), r * .9, seg=12); cyl(lid, x, y, z + h, z + h + .02, r * .85, seg=14)
def cup(m, x, y, z, r=.04, h=.075, a=0): lathe(m, [(0, 0), (r * .8, 0), (r, h * .25), (r, h), (r - .004, h), (r - .005, .01), (0, .008)], x, y, z, 16); t = np.linspace(-1.25, 1.25, 8); tube(m, [(x + (r + .022 * math.cos(q) * 1.1) * math.cos(a) - 0, y + (r + .022 * math.cos(q) * 1.1) * math.sin(a), z + h * .5 + .024 * math.sin(q)) for q in t], .004, 6)
def books(x0, x1, y0, z, hmax=.27, d=.19, lean=True, fill=1.0):   # row of books, spines towards -y
    x = x0; end = x0 + (x1 - x0) * fill
    while x < end - .012:
        t = rng.uniform(.014, .042); h = hmax * rng.uniform(.66, 1.0); dd = d * rng.uniform(.75, 1); m = ['book1', 'book2', 'book3', 'book4', 'book4', 'book5', 'art1', 'art5'][rng.integers(8)]
        if x + t > end: break
        box((x + .0006, x + t - .0006), (y0, y0 + dd), (z, z + h), m, b=.002, skip=(2,)); x += t
def bookstack(x, y, z, n=3, rz=0):
    with at(x, y, z, rz=rz):
        zz = 0
        for k in range(n): t = rng.uniform(.015, .035); w, d = rng.uniform(.20, .26), rng.uniform(.14, .19); box((-w / 2, w / 2), (-d / 2, d / 2), (zz, zz + t), ['book1', 'book2', 'book3', 'book4', 'book5', 'art1'][rng.integers(6)], b=.002); zz += t
# ---------- plants ----------
def leafcards(m, P, D, L, W, up=None, fold=.25):
    """Vectorised folded leaves: base points P, directions D (unit), lengths L, widths W."""
    P, D = np.asarray(P, float), np.asarray(D, float); k = len(P); L = np.broadcast_to(np.asarray(L, float), (k,))[:, None]; W = np.broadcast_to(np.asarray(W, float), (k,))[:, None]; r = rng.normal(size=(k, 3)) if up is None else np.asarray(up, float) + rng.normal(size=(k, 3)) * .25; D = D / np.linalg.norm(D, axis=1, keepdims=True); S = np.cross(D, r); S /= np.linalg.norm(S, axis=1, keepdims=True) + 1e-9; Nn = np.cross(S, D)
    a, t = P, P + D * L; mid = P + D * L * .45; l, rr = mid + S * W / 2 + Nn * W * fold, mid - S * W / 2 + Nn * W * fold; V = np.stack([a, rr, t, l], 1).reshape(-1, 3); nl, nr = Nn - S * fold * 1.5, Nn + S * fold * 1.5; N = np.stack([Nn, nr, Nn, nl], 1).reshape(-1, 3); U = np.tile(np.array([[.5, 0], [1, .5], [.5, 1], [0, .5]]), (k, 1)); b = np.arange(k)[:, None] * 4; F = np.concatenate([b + [0, 2, 1], b + [0, 3, 2]]); emit(m, V, N, U, F)
def rdir(n, zmin=-1, zmax=1): z = rng.uniform(zmin, zmax, n); a = rng.uniform(0, 2 * np.pi, n); r = np.sqrt(1 - z * z); return np.stack([r * np.cos(a), r * np.sin(a), z], 1)
def pot(x, y, z, r, h, m='pot', saucer=True, soil=True):
    lathe(m, [(0, 0), (r * .70, 0), (r * .92, h * .78), (r * 1.03, h * .78), (r * 1.06, h), (r * .93, h), (r * .90, h * .86), (0, h * .86)], x, y, z + (.012 if saucer else 0), 20)
    if saucer: lathe(m, [(0, 0), (r * .85, 0), (r * 1.05, .022), (r * .98, .022), (r * .8, .008), (0, .008)], x, y, z, 20)
    if soil: cyl('soil', x, y, z + h * .84, z + h * .90, r * .9, seg=14)
    return z + h * .9
def pelargon(x, y, z, r=.065, h=.11, s=1.0, col='petalr', n=26):
    t = pot(x, y, z, r, h); c = np.array([x, y, t]); d = rdir(n, .15, .95); L = rng.uniform(.06, .15, n) * s; tip = c + d * L[:, None] * [1.05, 1.05, 1.15]
    for k in range(0, n, 3): tube('stem', [c, tip[k]], .0025, 4, caps=False)
    for j in range(3): leafcards('leafb' if j else 'leaf', tip, d * [1, 1, .2] + rdir(n) * .5, .045 * s, .05 * s, up=(0, 0, 1), fold=.1)
    for k in range(4 if s < 1.3 else 6):
        a = rng.uniform(0, 6.28); q = c + np.array([.055 * math.cos(a), .055 * math.sin(a), rng.uniform(.15, .22)]) * s; tube('leafb', [c, q], .002, 4, caps=False); e = rdir(16, -.2, 1); leafcards(col, q + e * .012 * s, e, .020 * s, .020 * s)
def herb(x, y, z, r=.06, h=.10, m='leafb', n=130, s=1.0, tall=.16, pm='pot'):
    t = pot(x, y, z, r, h, pm); c = np.array([x, y, t]); d = rdir(n, .1, 1); P = c + d * rng.uniform(.3, 1, (n, 1)) * [r * 1.35, r * 1.35, tall] * s; leafcards(m, P, d + rdir(n) * .6, .035 * s, .022 * s, up=(0, 0, 1))
def smalltree(x, y, z, H, R, pr, ph, m='leaf', n=1200, L=.05, W=.014, fruit=None, stem=.6, pm='pot', bark='stem'):
    t = pot(x, y, z, pr, ph, pm); top = np.array([x, y, z + H]); base = np.array([x, y, t]); c = base * (1 - stem) + top * stem; tr = curve([base, base * .6 + c * .4 + [.02, .01, 0], c], 10); tube(bark, tr, np.linspace(.020, .013, len(tr)) * (H / 1.6), 8, caps=False); nb = 16; tips = []
    for k in range(nb):
        d = rdir(1, .05, .95)[0]; e = c + d * R * rng.uniform(.6, 1.0) * [1, 1, 1.05] + [0, 0, R * .12]; br = curve([c - [0, 0, rng.uniform(0, .12)], (c + e) / 2 + rng.normal(size=3) * .04, e], 7); tube(bark, br, np.linspace(.009, .003, len(br)), 5, caps=False); tips += [br[i] for i in range(2, len(br))]
    tips = np.array(tips); i = rng.integers(0, len(tips), n); d = rdir(n); P = tips[i] + rng.normal(size=(n, 3)) * R * .20; leafcards(m, P, d + (P - c) / R * .6, rng.uniform(.75, 1.2, n) * L, W)
    if fruit: [ball(fruit, *(tips[j] + rng.normal(size=3) * .05), .03, 1.25, 10, 7) for j in rng.integers(0, len(tips), 9)]
def bouquet(x, y, z, mats=('petalw', 'petalp', 'leafb'), R=.13, h=.18, n=40):
    c = np.array([x, y, z]); d = rdir(n, .35, 1); tip = c + d * [R, R, h] * rng.uniform(.7, 1.1, (n, 1))
    for k in range(0, n, 2): tube('leafb', [c, tip[k]], .0015, 4, caps=False)
    leafcards('leafb', c + d * [R, R, h] * rng.uniform(.2, .8, (n, 1)), d + rdir(n) * .4, .05, .018)
    for k in range(n): e = rdir(9, -.2, 1); leafcards(mats[k % (len(mats) - 1)], np.repeat(tip[k][None], 9, 0), e, .022, .014)
# ---------- lights ----------
LAMPS = []    # world-space lamp positions: (x, y, z, radius, group)
def wpos(p): M = STATE['M']; return tuple(M[:3, :3] @ np.array(p, float) + M[:3, 3])
def lantern(x, y, z, r, top, squash=.92, ribs=11, group='g'):
    a = np.linspace(-1.36, 1.36, ribs * 2 + 1); p = [(r * math.cos(t) * (1 + (.0 if k % 2 else -.012)), r * squash * math.sin(t)) for k, t in enumerate(a)]; lathe('paper', p, x, y, z, 28, sharp=60); tube('iron', [(x, y, z + r * squash * .98), (x, y, top)], .0025, 5, caps=False); cyl('brass', x, y, top - .025, top, .035, .045, seg=16); ball('glow', x, y, z, .03, 1, 10, 6); LAMPS.append((*wpos((x, y, z)), r, group))
def pleatlamp(x, y, z, r0, r1, h, top, m='shade', group='g'):
    n = 32; a = np.linspace(0, 2 * np.pi, n * 4 + 1); k = 1 + .045 * np.cos(a * n); V = np.stack([np.stack([x + r * k * np.cos(a), y + r * k * np.sin(a), np.full_like(a, zz)], -1) for r, zz in ((r1, z), (r0, z + h))]); U = np.stack([np.stack([a * r1 * 1.4, 0 * a + v], -1) for v in (0, h)]); grid(m, V, U, flip=True); tube('brass', [(x, y, z + h - .02), (x, y, top)], .004, 6, caps=False); cyl('brass', x, y, z + h - .02, z + h + .025, .022, .012, seg=12); cyl('brass', x, y, top - .02, top, .045, .05, seg=18); ball('glow', x, y, z + h * .5, .028, 1.1, 10, 6); LAMPS.append((*wpos((x, y, z + h * .45)), r1, group))
def sconce(x, z, m='brass', group='g'):   # wall lamp, wall plane y=0, sticking out to -y
    with at(x, 0, z, rx=90): lathe(m, [(0, 0), (.045, 0), (.045, .012), (.02, .02), (0, .02)], seg=18)
    tube(m, curve([(x, -.02, z), (x, -.09, z + .05), (x, -.15, z + .035), (x, -.16, z - .01)], 12), .006, 7)
    lathe(m, [(.012, .085), (.022, .075), (.030, .05), (.062, 0), (.060, 0), (.028, .048), (.012, .07)], x, -.16, z - .095, 18); ball('glow', x, -.16, z - .065, .018, 1.1, 8, 6); LAMPS.append((*wpos((x, -.16, z - .10)), .05, group))
def tablelamp(x, y, z, s=1.0, base='ceramic', group='g'): vase(base, x, y, z, .065 * s, .17 * s, .3); tube('brass', [(x, y, z + .16 * s), (x, y, z + .24 * s)], .005, 6); V = [(.10 * s, 0), (.06 * s, .14 * s)]; lathe('shade', V, x, y, z + .20 * s, 24); ball('glow', x, y, z + .26 * s, .022, 1, 8, 6); LAMPS.append((*wpos((x, y, z + .25 * s)), .06, group))
# ---------- seating ----------
def legs(m, w, d, h, r=.017, sp=.06, xs=None, foot=.62):
    for sx in (-1, 1):
        for sy in (-1, 1): a = np.array([sx * (w / 2 - .04), sy * (d / 2 - .045), h]); b = np.array([sx * (w / 2 - .04 + sp), sy * (d / 2 - .045 + sp), 0]); t = np.linspace(0, 1, 6)[:, None]; tube(m, a * (1 - t) + b * t, np.array([.74, .95, 1.12, 1.15, .92, foot]) * r, 8)
def pinnstol(x, y, rz, m='oak', z=0, cushion=None):
    with at(x, y, z, rz=rz):
        w, d, sh = .43, .41, .445; legs(m, w, d, sh - .015)
        for sx in (-1, 1): q = .5; xx = sx * (w / 2 - .04 + .06 * q); tube(m, [(xx, -d / 2 + .015, sh * .5), (xx, 0, sh * .5), (xx, d / 2 - .015, sh * .5)], [.008, .012, .008], 7)
        tube(m, [(-w / 2 + .01, 0, sh * .5), (0, 0, sh * .5), (w / 2 - .01, 0, sh * .5)], [.008, .012, .008], 7)
        a = np.linspace(0, 2 * np.pi, 33); rr = lambda t: (np.abs(np.cos(t)) ** 3.2 + np.abs(np.sin(t)) ** 3.2) ** (-1 / 3.2); ring_ = np.stack([w / 2 * rr(a) * np.cos(a) * (1 + .05 * np.sin(a)), d / 2 * rr(a) * np.sin(a)], -1); prof_ = [(.90, -.022), (.985, -.014), (1.0, 0), (.985, .010), (.90, .013), (.55, .002), (.0, -.002)]
        V = np.stack([np.stack([ring_[:, 0] * k, ring_[:, 1] * k, np.full(33, sh + dz)], -1) for k, dz in prof_], 1); grid(m, V, V[..., :2], closeu=False); lo = V[:, 0]; emit(m, lo, np.repeat([[0, 0, -1.0]], 33, 0), lo[:, :2], [(0, k + 1, k) for k in range(1, 32)])
        rk = .17; n = 7; top = .86; xs = np.linspace(-.165, .165, n)
        for xx in xs: b = np.array([xx, -d / 2 + .035 - .012 * (1 - (xx / .17) ** 2), sh + .008]); e = np.array([xx * 1.18, -d / 2 - rk * .55 - .030 * (1 - (xx / .17) ** 2), top]); tube(m, [b, b * .6 + e * .4 + [0, .004, 0], e], [.0065, .0085, .006], 6, caps=False)
        u = np.linspace(-1, 1, 13); c = np.stack([u * .225, -d / 2 - rk * .55 - .030 * (1 - (u * .95) ** 2), top + .030 - .012 * u ** 4], -1); hh = .036 - .010 * np.abs(u) ** 3; t = .011
        sec = [(-1, -1), (1, -1), (1, .6), (.4, 1), (-.4, 1), (-1, .6)]; V = np.stack([np.stack([c[:, 0], c[:, 1] + sy * t, c[:, 2] + sz * hh], -1) for sy, sz in sec + sec[:1]], 1); grid(m, V, np.stack([V[..., 0], V[..., 2]], -1))
        for e, k in ((0, -1), (-1, 1)): q = V[e][:-1]; emit(m, q, np.repeat([[k, 0, 0.]], 6, 0), q[:, 1:], [(0, i, i + 1) if k > 0 else (0, i + 1, i) for i in range(1, 5)])
        if cushion: rbox((-.18, .18), (-.17, .17), (sh + .008, sh + .045), cushion, r=.02, n=3, puff=.012)
def pall(x, y, rz=0, m='red', z=0, h=.44, w=.38, d=.26):   # small stool
    with at(x, y, z, rz=rz):
        box((-w / 2, w / 2), (-d / 2, d / 2), (h - .028, h), m, b=.008)
        for sx in (-1, 1):
            for sy in (-1, 1): beam(m, (sx * (w / 2 - .055), sy * (d / 2 - .05), h - .028), (sx * (w / 2 - .01), sy * (d / 2 - .015), 0), .034, .034, up=(0, 1, 0), b=.004)
            beam(m, (sx * (w / 2 - .032), -d / 2 + .035, .17), (sx * (w / 2 - .032), d / 2 - .035, .17), .02, .03)
        beam(m, (-w / 2 + .03, 0, .17), (w / 2 - .03, 0, .17), .02, .03)
def barstool(x, y, h=.66):
    with at(x, y, rz=rng.uniform(-14, 14)):
        lathe('oak', [(0, 0), (.15, 0), (.172, .012), (.175, .026), (.165, .038), (.10, .034), (0, .030)], 0, 0, h - .035, 28); legs('green', .30, .30, h - .03, .015, .055)
        for zz, q in ((.22, .67), (.34, .48)):
            k = .11 + .055 * q; [tube('green', [a, b], .008, 7) for a, b in ((((-k, -k * .95, zz), (k, -k * .95, zz)), ((-k, k * .95, zz), (k, k * .95, zz))) if zz < .3 else (((-k, -k, zz), (-k, k, zz)), ((k, -k, zz), (k, k, zz))))]
def rattan(x, y, rz, z=0, cush='linen', pil=None):
    with at(x, y, z, rz=rz):
        m = 'rattan'; r = .013; A = lambda t, R=1.0: (.355 * R * math.sin(t), -.05 - .33 * R * math.cos(t)); ts = np.linspace(-2.05, 2.05, 25)
        hz = lambda t: .60 + .20 * math.cos(t / 2.05 * 1.5) ** 2; topr = [(*A(t), hz(t)) for t in ts]; ex = lambda s: [(s * .345, .16, hz(2.05) - .01), (s * .335, .27, .56), (s * .30, .30, .40), (s * .29, .30, .0)]; tube(m, curve([ex(-1)[k] for k in (3, 2, 1, 0)] + topr[::3] + ex(1), 90), .016, 8)
        seat = [(*A(t, .90), .335) for t in ts]; tube(m, seat + [(.27, .27, .335), (-.27, .27, .335), seat[0]], r, 7); base = [(*A(t, .80), .11) for t in ts]; tube(m, base + [(.24, .22, .11), (-.24, .22, .11), base[0]], r * .8, 7)
        for t in (-1.5, -.55, .55, 1.5): tube(m, [(*A(t, 1.02), hz(t)), (*A(t, .92), .335), (*A(t, .84), 0)], r, 7)
        for k in range(26): t = -1.95 + k * .156; [tube(m, [(*A(t, 1.0), hz(t)), (*A(t + s * .16, .97), .50), (*A(t + s * .30, .91), .335)], .0045, 5, caps=False) for s in (-1, 1)]
        for k in range(13): t = -1.9 + k * .316; tube(m, [(*A(t, .90), .335), (*A(t + .15, .85), .22), (*A(t, .80), .11)], .0045, 5, caps=False)
        for k in range(9): yy = -.33 + .065 * k; q = .30 * math.sqrt(max(.05, 1 - ((yy + .05) / .34) ** 2)) if yy < -.05 else .285; tube(m, [(-q, yy, .335), (q, yy, .335)], .005, 5, caps=False)
        rbox((-.27, .27), (-.27, .26), (.345, .445), cush, r=.045, n=4, puff=.018, wr=.004, seed=x)
        with at(0, -.175, .435, rx=103): rbox((-.225, .225), (.0, .40), (-.045, .045), cush, r=.04, n=4, puff=.03, wr=.004, seed=y)
        if pil:
            with at(.03, -.045, .445, rx=108, rz=6): rbox((-.19, .19), (0, .34), (-.03, .05), pil, r=.035, n=4, puff=.05)
def pillow(x, y, z, w, h, m, rx=-66, rz=0, t=.045):
    with at(x, y, z, rz=rz, rx=180 + rx if rx < 0 else rx): rbox((-w / 2, w / 2), (0, h), (-t, t), m, r=.03, n=4, puff=t * .9, wr=.005, seed=x + y)
def sofa(x, y, rz, w=2.4, d=.92, m='linen'):
    with at(x, y, rz=rz):
        rbox((-w / 2 + .02, w / 2 - .02), (-d / 2 + .02, d / 2 - .06), (.03, .30), m, r=.03, n=3); a = .17
        for s in (-1, 1): rbox((s * w / 2, s * (w / 2 - a)), (-d / 2, d / 2 - .02), (.03, .60), m, r=.055, n=4, puff=.006)
        rbox((-w / 2 + .05, w / 2 - .05), (-d / 2, -d / 2 + .20), (.05, .74), m, r=.06, n=4, puff=.006); q = (w - 2 * a) / 2
        for k in (0, 1):
            x0 = -w / 2 + a + k * q; rbox((x0 + .004, x0 + q - .004), (-d / 2 + .17, d / 2), (.30, .455), m, r=.05, n=4, puff=.02, wr=.006, seed=k)
            with at(0, -d / 2 + .30, .44, rx=101): rbox((x0 + .01, x0 + q - .01), (.0, .42), (-.075, .075), m, r=.06, n=4, puff=.035, wr=.008, seed=k + 4)
        for s in (-1, 1): tube(m, [(s * (w / 2 - a / 2), d / 2 - .022, .06), (s * (w / 2 - a / 2), d / 2 - .022, .56)], .004, 5) if False else None
# ---------- tables, storage, rugs, beds ----------
def table(x0, x1, y0, y1, h, m='oak', top=.034, leg=.055, apron=.08, z=0, lm=None, taper=.62):
    lm = lm or m; box((x0, x1), (y0, y1), (z + h - top, z + h), m, b=.005); i = .05
    for lx in (x0 + i, x1 - i - leg):
        for ly in (y0 + i, y1 - i - leg):
            c = np.array([lx + leg / 2, ly + leg / 2]); t = leg * taper / 2; a = leg / 2; q = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
            for k in range(4): p0, p1 = np.array(q[k]), np.array(q[(k + 1) % 4]); flat(lm, [[(*(c + p0 * t), z), (*(c + p1 * t), z), (*(c + p1 * a), z + h - top), (*(c + p0 * a), z + h - top)]], grain='z')
    if apron:
        for yy in (y0 + i + .008, y1 - i - .028): box((x0 + i + leg, x1 - i - leg), (yy, yy + .02), (z + h - top - apron, z + h - top), lm)
        for xx in (x0 + i + .008, x1 - i - .028): box((xx, xx + .02), (y0 + i + leg, y1 - i - leg), (z + h - top - apron, z + h - top), lm)
def rug(x0, x1, y0, y1, m, z=0, along='x', fringe=True):
    """Stripes run across the length of the rug."""
    L = (x1 - x0) if along == 'x' else (y1 - y0); w = (y1 - y0) if along == 'x' else (x1 - x0); n, k = max(8, int(L / .07)), 5; u, v = np.meshgrid(np.linspace(0, L, n), np.linspace(0, w, k), indexing='ij'); zz = .008 + .0025 * noise(u * 5 + x0, v * 4) ; o = rng.random() * 1.6
    P = np.stack([x0 + u, y0 + v, z + zz], -1) if along == 'x' else np.stack([x1 - v, y0 + u, z + zz], -1); grid(m, P, np.stack([v, u + o], -1)); box((x0 + .002, x1 - .002), (y0 + .002, y1 - .002), (z + .0005, z + .006), 'linen', b=0)
    if fringe:
        nf = int(w / .022); vv = np.linspace(.01, w - .01, nf)
        for e, s in ((0, -1), (L, 1)):
            j = rng.normal(size=nf) * .008; W = .004; ln = rng.uniform(.045, .065, nf); q = []
            for a, b in ((vv - W, 0), (vv + W, 0), (vv + W + j, 1), (vv - W + j, 1)): uu = e + s * ln * b; hh = .007 if b == 0 else .003; q.append(np.stack([x0 + uu, y0 + a, np.full(nf, z + hh)], -1) if along == 'x' else np.stack([x1 - a, y0 + uu, np.full(nf, z + hh)], -1))
            V = np.stack(q, 1).reshape(-1, 3); F = (np.array([[0, 1, 2, 3]]) if (s < 0) == (along == 'x') and False else np.array([[0, 1, 2, 3]])) + np.arange(nf)[:, None] * 4; A = V[F[0]]; F = F[:, ::-1] if np.cross(A[1] - A[0], A[2] - A[0])[2] < 0 else F; emit('linen', V, np.repeat([[0, 0, 1.]], len(V), 0), V[:, :2], F)
def drape(m, x0, x1, y0, y1, z, dx0, dx1, dy0, dy1, wr=.012, r=.05, n=46, seed=0, uvs=1.0, fold=.022, lift=0.0):
    """Cloth lying on a box top (x0..x1, y0..y1, z), hanging down dx0/dx1/dy0/dy1 at the sides."""
    def path(s, a, b):  # arc length -> (coordinate, drop, outward sign)
        lo, hi = a + r, b - r; c = np.clip(s, lo, hi); q = np.pi / 2 * r; e0, e1 = np.clip(lo - s, 0, None), np.clip(s - hi, 0, None); e = e0 + e1; sg = np.where(e0 > 0, -1, 1); t = np.clip(e / r, 0, np.pi / 2); return c + sg * r * np.sin(t), r * (1 - np.cos(t)) + np.clip(e - q, 0, None), sg * (e > 0), np.clip(e - q * .6, 0, None)
    ex = np.pi / 2 * r - r; S = np.linspace(x0 - (dx0 + ex if dx0 else -r), x1 + (dx1 + ex if dx1 else -r), n); T = np.linspace(y0 - (dy0 + ex if dy0 else -r), y1 + (dy1 + ex if dy1 else -r), n); s, t = np.meshgrid(S, T, indexing='ij'); X, dz1, sx, hx = path(s, x0, x1); Y, dz2, sy, hy = path(t, y0, y1); k = seed * 7.3
    w = cloth_noise(s + k, t, wr * 1.6, 2.6) + cloth_noise(s * .4 + k, t * 1.6, wr, 4) ; zz = z + lift - np.maximum(dz1, dz2) - .35 * np.minimum(dz1, dz2) + w * np.clip(1 - (hx + hy) * 6, .1, 1) + lift * .0
    f = lambda a, h: fold * np.clip(h * 5, 0, 1) * (np.sin(a * 21 + 2 * np.sin(a * 5 + k)) + .5 * np.sin(a * 47 + k)); X = X + sx * (f(t, hx) + .006 + .10 * hx * .4); Y = Y + sy * (f(s, hy) + .006 + .10 * hy * .4); P = np.stack([X, Y, zz], -1); UV = np.stack([s, t], -1) * uvs; grid(m, P, UV); grid(m, P - [0, 0, .004], UV, flip=True)
def bed(x, y, rz, w, l, frame='oak', duvet='linen', sheetm='linenw', pil=('linen', 'linenw'), throw=None, z=0, head=.98, hbw=0.0, drop=.28, legsm=None):
    """Local: head at -y, foot at +y, centred in x."""
    with at(x, y, z, rz=rz):
        X, Y = w / 2, l / 2; box((-X - hbw, X + hbw), (-Y - .045, -Y - .005), (.05, head), frame, b=.006, grain='x'); [box((s * X, s * (X + .028)), (-Y, Y), (.18, .31), frame) for s in (-1, 1)]; box((-X - .028, X + .028), (Y, Y + .03), (.18, .34), frame) if w < 1.2 else None   # the big duvet hangs over it
        for sx in (-1, 1): box((sx * (X + .028), sx * (X - .03)), (Y - .05, Y + .03), (0, .34), legsm or frame, b=.004)
        rbox((-X + .005, X - .005), (-Y + .005, Y - .005), (.27, .47), sheetm, r=.05, n=4, puff=.004); np_ = 2 if w > 1.2 else 1; pw = min(.64, w / np_ - .10)
        for k in range(np_):
            cx = (k - (np_ - 1) / 2) * (w / np_)
            with at(cx, -Y + .34, .49, rz=180, rx=38): rbox((-pw / 2, pw / 2), (0.0, .42), (-.05, .075), pil[0], r=.05, n=4, puff=.055, wr=.010, seed=k)
            with at(cx + .02, -Y + .54, .50, rz=180 + 3 * (1 - 2 * k), rx=26): rbox((-pw / 2, pw / 2), (0, .44), (-.045, .065), pil[1], r=.05, n=4, puff=.05, wr=.010, seed=k + 3)
        o = .06 if w < 1.2 else .01   # a single duvet hangs clear outside the side rails
        drape(duvet, -X - o, X + o, -Y + .62, Y + (.065 if w < 1.2 else .012),   .515, drop, drop, 0, drop * .8, wr=.019, r=.06, n=52, seed=x); tube(duvet, [(-X + .02, -Y + .64, .515), (0, -Y + .635, .53), (X - .02, -Y + .64, .515)], .028, 10)
        if throw: drape(throw, -X - o - .025, X + o + .025, Y - .78, Y - .20, .572, drop + .02, drop + .02, 0, 0, wr=.010, r=.085, n=40, seed=y)
def nightstand(x, y, rz, z, m='oak', w=.42):
    with at(x, y, z, rz=rz): d = .34; box((0, w), (0, d), (.14, .50), m); box((-.01, w + .01), (-.012, d), (.50, .522), m, b=.005); front(.01, w - .01, .33, .49, m, 'knob', bead=False); [box((a, a + .035), (b, b + .035), (0, .14), m) for a in (.01, w - .045) for b in (.01, d - .045)]; box((.03, w - .03), (-.002, .02), (.16, .31), 'poche', b=0)
def wardrobe(x, y, rz, z, w, h, d, m, n, corn=True):
    with at(x, y, z, rz=rz):
        body(w, d, .09, h, m); q = w / n
        for k in range(n): front(k * q, (k + 1) * q, .10, h - .02, m, 'vpull' if False else None, st=.075); pull((k + (.88 if k % 2 == 0 else .12)) * q, 1.05, .15, vert=True)
        if corn: box((-.02, w + .02), (-.045, d), (h, h + .045), m, b=.012); box((-.01, w + .01), (-.030, d), (h - .02, h), m, b=.006)
def shelfunit(x, y, rz, z, w, h, d, m, bays, rows, fill=True, base=.10):
    with at(x, y, z, rz=rz):
        t = .025; box((0, w), (d - .012, d), (0, h), m + '_parl', b=0, grain='z'); q = (w - t) / bays; [box((k * q, k * q + t), (0, d - .012), (0, h), m, grain='z') for k in range(bays + 1)]; box((-.02, w + .02), (-.03, d), (h, h + .045), m, b=.012); zs = np.linspace(base, h, rows + 1)
        for zz in zs[:-1]: box((t, w - t), (.004, d - .012), (zz - t, zz), m)
        box((t, w - t), (.02, .04), (0, base - t), m)
        if fill:
            for k in range(bays):
                for r in range(rows):
                    x0, x1, zz, H = k * q + t + .01, (k + 1) * q - .01, zs[r], zs[r + 1] - zs[r] - t; c = rng.random()
                    if c < .56: books(x0, x1, .035, zz, min(.29, H * .92), .20, fill=rng.uniform(.55, 1.0))
                    elif c < .70: bookstack((x0 + x1) / 2, .13, zz, 4, rng.uniform(-8, 8)); bowl('ceramicg', (x0 + x1) / 2, .13, zz + .11, .05, .04)
                    elif c < .85: vase(['ceramic', 'ceramicg', 'ceramico'][rng.integers(3)], x0 + (x1 - x0) * .32, .13, zz, .065, min(.24, H * .8)); books(x0 + (x1 - x0) * .58, x1, .035, zz, min(.27, H * .9), .19)
                    else: box((x0 + .02, x1 - .02), (.03, .25), (zz, zz + min(.2, H * .7)), 'wicker', b=.02)
def pegrail(x0, x1, z, m, n, y=0.0, pm='oak'):   # on a wall at y=0, room is -y
    box((x0, x1), (y - .02, y), (z - .04, z + .04), m, b=.006); xs = np.linspace(x0 + .06, x1 - .06, n)
    for x in xs:
        with at(x, y - .02, z, rx=78): lathe(pm, [(0, 0), (.009, 0), (.007, .045), (.013, .052), (.012, .062), (0, .066)], seg=10)
    return xs
def coat(x, z, m, L=.95, w=.42, y=-.08):
    a = np.linspace(0, 2 * np.pi, 29); hs = np.linspace(0, 1, 9); V = []
    for h in hs: ww = w / 2 * (.35 + .65 * min(1, h * 3.2) ** .6 + .10 * h); dd = .055 + .035 * min(1, h * 2); f = 1 + .10 * h * np.sin(a * 5 + x * 9); V.append(np.stack([x + ww * np.cos(a) * f, y + dd * np.sin(a) * f, np.full_like(a, z - L * h)], -1))
    V = np.stack(V, 1); grid(m, V, np.stack([np.repeat((a * w / 3)[:, None], 9, 1), np.repeat((hs * L)[None], 29, 0)], -1), flip=True)
    for s in (-1, 1): p = np.array([(x + s * w * .40, y, z - .09), (x + s * w * .56, y - .02, z - .35), (x + s * w * .54, y - .035, z - .62)]); tube(m, curve(p, 9), np.linspace(.055, .043, 9 + 0 if len(curve(p, 9)) == 9 else len(curve(p, 9))), 10)
def towel(x, z, w, L, m, y=-.035):   # hanging from a peg
    def f(u, v): k = .30 + .70 * np.clip((1 - v) * 2.2, 0, 1) ** .7; return x + (u - .5) * w * k, y - .012 * np.sin(u * 19) * (.4 + v) - .008, z - L * (1 - v) - .025 * np.abs(u - .5) * v
    sheet(m, f, 28, 12, w, L)
def basket(x, y, z, r, h, m='wicker', lid=None): lathe(m, [(0, 0), (r * .85, 0), (r, h * .5), (r * 1.02, h), (r * .95, h), (r * .92, h * .5), (r * .78, .02), (0, .02)], x, y, z, 24); [tube(m, curve([(x + s * r * 1.0, y - .05, z + h * .9), (x + s * r * 1.12, y - .03, z + h * 1.1), (x + s * r * 1.12, y + .03, z + h * 1.1), (x + s * r * 1.0, y + .05, z + h * .9)], 10), .008, 6) for s in (-1, 1)]
def picture(x, z, w, h, frame='oak', art=0, y=0.0):   # framed graphic print on a wall at y=0, room -y
    t = .018; [box(a, (y - .022, y), b, frame, b=.003) for a, b in (((x - w / 2, x - w / 2 + t), (z - h / 2, z + h / 2)), ((x + w / 2 - t, x + w / 2), (z - h / 2, z + h / 2)), ((x - w / 2 + t, x + w / 2 - t), (z - h / 2, z - h / 2 + t)), ((x - w / 2 + t, x + w / 2 - t), (z + h / 2 - t, z + h / 2)))]; box((x - w / 2 + t, x + w / 2 - t), (y - .010, y - .001), (z - h / 2 + t, z + h / 2 - t), 'art5', b=0); W, H = w - .14, h - .16
    if art == 0:   # hills and sun
        ring(x + W * .14, z + H * .16, 0, W * .17, 0, 360, 'y', y - .0112, y - .0105, 'art3', 20)
        for k, m in enumerate(('art2', 'art1', 'art4')): u = np.linspace(-.5, .5, 13); tp = z - H * (.02 + .16 * k) + H * .09 * np.sin(u * 5 + k * 2.1); prism([(x - W / 2, z - H / 2)] + [(x + W / 2, z - H / 2)] + [(x + W * a, b) for a, b in zip(u[::-1], tp[::-1])], 'y', y - .0115 - .0004 * k, y - .0105, m)
    else:   # kurbits-like leaf
        beam('art4', (x, y - .011, z - H * .45), (x, y - .011, z + H * .40), .008, .002, up=(0, 1, 0))
        for k in range(5): q = z - H * .32 + k * H * .16; [prism([(x, q), (x + s * W * .22, q + H * .02), (x + s * W * (.42 - .05 * k), q + H * .16), (x + s * W * .10, q + H * .11)], 'y', y - .0115, y - .0105, ('art3', 'art2', 'book1')[(k + (s > 0)) % 3]) for s in (-1, 1)]

# =============== rooms ===============
def kitchen():
    s = 'sage'; H0, HT = .10, .86
    with at(5.4, 4.72, 0):   # north run, fronts to the south
        for x0, x1 in ((0, 1.17), (1.77, 2.13)):
            with at(x0, 0, 0): body(x1 - x0, .59, H0, HT, s)
        with at(1.17, 0, 0): body(.60, .59, H0, .66, s)
        [front(0, .57, z0, z1, s, 'pull') for z0, z1 in ((.105, .36), (.36, .615), (.615, .855))]; front(.57, 1.17, .105, .855, s, 'pull')   # drawers, dishwasher behind a panel
        front(1.17, 1.47, .105, .655, s, 'vpull', side=1); front(1.47, 1.77, .105, .655, s, 'vpull', side=-1); front(1.77, 2.13, .105, .855, s, 'pull')   # sink, pull-out
        for a, b in ((-.02, 1.175), (1.765, 2.13)): box((a, b), (-.04, .59), (.86, .90), 'oak', b=.004, grain='x')
        box((1.175, 1.765), (.50, .59), (.86, .90), 'oak', grain='x')
    with at(5.4 - .28, 4.72, 0):   # farmhouse sink, centre x 6.87
        P = 'porcelain'; box((1.455, 2.045), (-.065, -.035), (.665, .905), P, b=.010); box((1.455, 2.045), (.465, .50), (.665, .905), P, b=.010); box((1.455, 1.487), (-.035, .465), (.665, .905), P, b=.010); box((2.013, 2.045), (-.035, .465), (.665, .905), P, b=.010); box((1.487, 2.013), (-.035, .465), (.665, .70), P, b=.004); cyl('steel', 1.75, .22, .70, .703, .04, seg=18)
        # brass bridge tap
        for sx in (-.10, .10): cyl('brass', 1.75 + sx, .545, .90, .915, .026, seg=16); tube('brass', [(1.75 + sx, .545, .90), (1.75 + sx, .545, 1.02)], .010); [tube('brass', [(1.75 + sx, .545, 1.02), (1.75 + sx + .045 * math.cos(t), .545 + .045 * math.sin(t), 1.028)], .006, 6) for t in (0, 2.09, 4.19)]
        tube('brass', [(1.65, .545, .98), (1.85, .545, .98)], .010); tube('brass', curve([(1.75, .545, .98), (1.75, .545, 1.20), (1.75, .49, 1.30), (1.75, .40, 1.30), (1.75, .355, 1.21), (1.75, .35, 1.17)], 28), .0095, 10)
        # tiles, open shelves, brackets
    wx = 5.33 - .012
    for u0, u1, za, zb in cells(5.4, 7.53, .90, 1.50, [(6.585, 7.565, .96, 2.2)]): box((u0, u1), (wx, 5.33), (za, zb), 'zellige', b=0, world=True)
    for zz in (1.50, 1.87):
        box((5.40, 6.56), (5.09, 5.33), (zz, zz + .032), 'oak', b=.004)
        for bx in (5.55, 6.40): tube('brass', [(bx, 5.325, zz - .16), (bx, 5.325, zz - .004), (bx, 5.13, zz - .004)], .006, 6); tube('brass', curve([(bx, 5.325, zz - .14), (bx, 5.24, zz - .08), (bx, 5.15, zz - .006)], 10), .005, 6)
    z = 1.532
    for k, xx in enumerate((5.50, 5.60, 5.69)): cup(['ceramic', 'ceramicg', 'ceramic'][k], xx, 5.21, z, a=-1.2 + k * .3)
    [bowl('ceramic', 5.86, 5.21, z + k * .022, .085, .055) for k in range(3)]; [bowl('ceramicg', 6.06, 5.21, z + k * .022, .07, .05) for k in range(3)]
    for k in range(6): lathe('ceramic', [(0, 0), (.05, 0), (.105, .012), (.105, .015), (.05, .006), (0, .006)], 6.30, 5.21, z + k * .009, 24)
    z = 1.902
    for k, (r, h, f) in enumerate(((.05, .15, 'linenochre'), (.045, .12, 'bread'), (.05, .17, 'linenw'), (.04, .10, 'book1'))): jar(5.50 + k * .125, 5.21, z, r, h, f)
    vase('ceramicg', 6.06, 5.21, z, .06, .19, .5); bouquet(6.06, 5.21, z + .17, ('leafb', 'leaf', 'leafb'), .10, .15, 26); vase('ceramic', 6.26, 5.21, z, .055, .13, .7); bowl('ceramico', 6.42, 5.21, z, .07, .06)
    # counter: bread box, board, bottles, utensils
    with at(8.545, 3.52, .832, rz=-90): rbox((-.19, .19), (-.11, .11), (.004, .20), 'red', r=.055, n=5); box((-.193, .193), (-.113, .0), (.095, .099), 'blackm', b=0); knob(0, .15, -.112, 'steel', 1.1)
    with at(5.62, 5.26, .90, rx=-9): rbox((-.13, .13), (-.012, .012), (0, .38), 'walnut', r=.012, n=3)
    with at(5.80, 5.25, .90, rx=-8): rbox((-.09, .09), (-.010, .010), (0, .28), 'oak', r=.010, n=3)
    for xx, h, m in ((5.98, .26, 'leafd'), (6.06, .22, 'ceramico')): lathe(m, [(0, 0), (.032, 0), (.034, .01), (.034, h * .6), (.012, h * .78), (.012, h), (0, h)], xx, 5.22, .90, 16)
    vase('ceramic', 6.22, 5.19, .90, .055, .15, .85)
    for k in range(6): a = k * 1.05; tube('oak' if k % 2 else 'walnut', [(6.22, 5.19, .93), (6.22 + .045 * math.cos(a), 5.19 + .035 * math.sin(a), 1.17 + .02 * (k % 3))], .006, 6); ball('oak' if k % 2 else 'walnut', 6.22 + .049 * math.cos(a), 5.19 + .038 * math.sin(a), 1.19 + .02 * (k % 3), .021, 1.5, 10, 6)
    herb(6.80, 5.27, 1.074, .05, .085, 'leaf', 110, .8, .15); herb(7.36, 5.27, 1.074, .05, .085, 'leafb', 110, .8, .13)
    rod(6.63, 7.52, 1.62, 5.30); [None for _ in ()]
    with at(0, 5.30, 0): curtain(6.66, 6.86, 1.10, 1.62, 'curtain', 4, .016); curtain(7.29, 7.49, 1.10, 1.62, 'curtain', 4, .016)
    # full-height fridge and freezer beside the sink, shallow cupboards above
    with at(7.53, 4.72, 0):
        body(1.188, .598, .10, 2.24, s); box((-.004, .0), (-.022, .598), (.10, 2.24), s, b=0); q = .594
        for k, m in ((0, 1), (1, -1)): front(k * q, (k + 1) * q, .105, 1.90, s, None, st=.075); front(k * q, (k + 1) * q, 1.90, 2.235, s, 'knob', side=m); pull((q - .040) if k == 0 else (q + .040), 1.10, .42, vert=True)
        box((-.030, 1.188), (-.052, .598), (2.24, 2.285), s, b=.012); box((-.016, 1.188), (-.036, .598), (2.215, 2.24), s, b=.005)
    # island with oak top, oven to the north, beaded panels to the south and at the ends
    with at(-.30, 0, 0):   # 0.30 m further west than before: 0.79 m clear to the sideboard
        box((5.62, 7.78), (2.62, 3.505), (.0, .10), s, b=0); box((5.60, 7.80), (2.56, 3.55), (.10, .86), s, b=.002); [box((a, a + .022), (3.53, 3.572), (.105, .855), s, b=.002, grain='z') for a in (5.578, 7.80)]
        with at(7.80, 3.55, 0, rz=180): [front(0, .45, z0, z1, s, 'pull') for z0, z1 in ((.105, .36), (.36, .615), (.615, .855))]; front(.45, .90, .105, .855, s, 'vpull', side=1); front(1.50, 1.85, .105, .855, s, 'vpull', side=-1); front(1.85, 2.20, .105, .855, s, 'vpull', side=-1); box((.905, 1.495), (-.022, 0), (.17, .76), 'black', b=.003); box((.905, 1.495), (-.024, 0), (.765, .855), 'steel', b=.003); box((.905, 1.495), (-.022, 0), (.105, .165), s); pull(1.20, .70, .44, -.022, 'brass'); [knob(1.02 + .12 * k, .81, -.024, 'steel', 1.2) for k in range(4)]
        with at(5.60, 3.53, 0, rz=-90): front(0, .485, .105, .855, s, None, st=.07); front(.485, .97, .105, .855, s, None, st=.07)
        with at(7.80, 2.56, 0, rz=90): front(0, .485, .105, .855, s, None, st=.07); front(.485, .97, .105, .855, s, None, st=.07)
        with at(5.60, 2.56, 0): [front(k * .55, (k + 1) * .55, .105, .855, s, None, st=.07) for k in range(4)]
        box((5.57, 7.83), (2.25, 3.59), (.86, .90), 'oak', b=.005, grain='x'); box((6.30, 6.90), (2.98, 3.47), (.898, .9045), 'black', b=.002)
        for bx in (5.66, 7.70): prism([(2.56, .86), (2.56, .62), (2.50, .70), (2.33, .82), (2.33, .86)], 'x', bx, bx + .04, s)
        for sx in (6.0, 6.7, 7.4): barstool(sx, 2.26)
        # on the island
        herb(7.28, 3.20, .90, .075, .13, 'leafb', 260, 1.1, .20); herb(7.52, 3.05, .90, .06, .11, 'leaf', 200, 1.0, .17); bowl('ceramic', 7.05, 2.78, .90, .15, .08)
        for k in range(7): a = k * .95; ball('apple' if k % 3 else 'lemon', 7.05 + (.065 if k else 0) * math.cos(a), 2.78 + (.065 if k else 0) * math.sin(a), .965 + (.03 if not k else 0), .036, .92, 14, 8)
        box((5.95, 6.42), (2.40, 2.68), (.90, .922), 'walnut', b=.006); ball('bread', 6.12, 2.54, .967, .105, .55, 20, 9); box((6.24, 6.40), (2.515, 2.535), (.922, .928), 'steel', b=.002); box((6.14, 6.25), (2.512, 2.538), (.922, .936), 'walnut', b=.004) if False else None
        for px in (6.25, 7.15): pleatlamp(px, 3.05, 1.56, .055, .185, .20, 2.201, group='kok')
    rug(5.42, 7.42, 3.82, 4.44, 'rug_natural', 0)
    # the sideboard below the east windows
    with at(8.36, 3.95, 0, rz=-90):
        w = 3.60; body(w, .358, .09, .80, s); [front(k * w / 8, (k + 1) * w / 8, .62, .795, s, 'pull') for k in range(8)]; [front(k * w / 8, (k + 1) * w / 8, .095, .62, s, 'knob', side=1 if k % 2 == 0 else -1) for k in range(8)]; box((-.015, w + .015), (-.035, .358), (.80, .832), 'oak', b=.004)
    tablelamp(8.55, .55, .832, 1.25, 'ceramicg', 'kok'); [bookstack(8.55, .95, .832, 3, 80)]; vase('ceramic', 8.55, 1.30, .832, .075, .22, .5); bouquet(8.55, 1.30, 1.03, ('petalw', 'petalp', 'leafb'), .15, .22, 46); bowl('ceramico', 8.55, 2.08, .832, .10, .055)
    with at(8.73, 1.56, 0, rz=-90):    # peg rail with towel, board and copper pan
        xs = pegrail(.10, 1.05, 1.36, s, 5); towel(xs[0], 1.36, .30, .42, 'linen'); 
        with at(xs[2], -.035, 1.02): rbox((-.085, .085), (-.010, .010), (0, .25), 'walnut', r=.01, n=3); box((-.018, .018), (-.008, .008), (.24, .345), 'walnut', b=.006)
        with at(xs[4] - .02, -.03, 1.15, rx=90): lathe('copper', [(0, 0), (.095, 0), (.105, .045), (.108, .045), (.098, -.002), (0, -.003)][::-1] if False else [(0, -.002), (.10, -.002), (.108, .045), (.104, .045), (.096, .003), (0, .003)], seg=28)
        tube('copper', [(xs[4] - .02, -.045, 1.25), (xs[4] - .02, -.045, 1.37)], .007, 6)
        a, b, z0, z1 = .30, .90, 1.56, 2.12   # small glazed wall cabinet
        box((a, b), (-.012, 0), (z0, z1), s); [box(q, (-.17, -.012), (z0, z1), s) for q in ((a, a + .02), (b - .02, b))]; [box((a + .02, b - .02), (-.17, -.012), q, s) for q in ((z0, z0 + .02), (z1 - .02, z1), (1.735, 1.747), (1.915, 1.927))]; box((a - .02, b + .02), (-.20, 0), (z1, z1 + .03), s, b=.008)
        for q in ((a, (a + b) / 2), ((a + b) / 2, b)): [box(c, (-.19, -.17), d, s) for c, d in (((q[0], q[0] + .04), (z0, z1)), ((q[1] - .04, q[1]), (z0, z1)), ((q[0] + .04, q[1] - .04), (z0, z0 + .045)), ((q[0] + .04, q[1] - .04), (z1 - .045, z1)), ((q[0] + .04, q[1] - .04), (1.83, 1.846)))]; box((q[0] + .035, q[1] - .035), (-.182, -.178), (z0 + .04, z1 - .04), 'glass', b=0)
        knob((a + b) / 2 - .02, 1.80, -.19, 'brass', .8); knob((a + b) / 2 + .02, 1.80, -.19, 'brass', .8)
        for zz in (1.58, 1.747, 1.927): [cup(['ceramic', 'ceramicg', 'ceramico'][rng.integers(3)], a + .07 + k * .115, -.09, zz, .033, .065, -1.57) for k in range(5)]
    for k, yy in enumerate((1.80, 2.08, 2.40)): pelargon(8.79, yy, .874, .058, .10, 1.0)
    rod(2.74, 3.76, 1.46, 0) if False else None
    with at(8.700, 3.80, 0, rz=-90): rod(.0, 1.10, 1.45, 0); curtain(.04, 1.06, .90, 1.45, 'curtain', 11, .016)
    # reading corner and entrance zone
    rattan(3.62, .84, -8, cush='linen', pil='check_green'); rattan(4.62, .86, 10, cush='linen', pil='linenochre'); cyl('oak', 4.12, 1.72, .47, .50, .25, seg=32); legs3(4.12, 1.72, .47); bookstack(4.05, 1.70, .50, 2, 20); cup('ceramicg', 4.22, 1.78, .50); rug(3.25, 5.05, .50, 2.05, 'rug_green', 0)
    pall(5.20, 5.10, 90, 'red'); basket(3.30, 3.40, 0, .19, .30); basket(3.34, 3.86, 0, .15, .20, lid=None)
    with at(3.50, 5.33, 0): picture(0, 1.52, .42, .54, 'oak', 1)
    # bath and bedroom in the existing house (kept as today, lightly furnished)
    bed(1.02, 1.22, 0, 1.40, 2.00, 'white', 'linensage', pil=('linen', 'linenw'), drop=.22, head=.95); nightstand(2.32, .53, 180, 0, 'white') if False else None
    with at(1.95, .20, 0, rz=0): box((0, .42), (0, .34), (0, .50), 'white', b=.006); tablelamp(.21, .16, .50, 1.0, 'ceramic', 'kok')
    wardrobe(2.86, 2.72, 180, 0, 1.55, 2.12, .0001 + .56, 'white', 3) if False else wardrobe(.20, 2.76, 0, 0, 1.60, 2.10, .56, 'white', 3)
    wc(.95, 5.20, 180, 0); basin(1.75, 5.31, 180, 0, .60, 'white'); box((.17, 1.05), (3.44, 4.30), (0, .03), 'porcelain', b=.01); box((1.05, 1.06), (3.44, 4.30), (.03, 2.0), 'glass', b=0); tube('steel', [(.22, 3.60, 1.0), (.22, 3.60, 2.05), (.45, 3.80, 2.10)], .010); cyl('steel', .45, 3.80, 2.07, 2.09, .10, seg=20)
    for u0, u1, za, zb in cells(.17, 2.88, 0, 1.2, []): box((u0, u1), (5.318, 5.33), (za, zb), 'zellige', b=0, world=True)
    box((.17, 2.88), (3.44, 3.452), (0, 2.1), 'zellige', b=0, world=True); box((.17, .182), (3.45, 5.32), (0, 2.1), 'zellige', b=0, world=True); box((.17, 2.88), (3.44, 5.33), (.0, .004), 'mosaic', b=0, world=True)
def forhall():
    O = 'ochreint'
    wardrobe(3.70, 5.565, 90, 0, 1.87, 2.11, .60, O, 4)                     # full west wall
    # bench under the window, shoe shelf below, long cushion
    x0, x1, y0, y1 = 5.52, 5.886, 5.60, 7.42
    box((x0, x1), (y0, y1), (.43, .465), 'oak', b=.006, grain='y'); box((x0 + .03, x1), (y0 + .04, y1 - .04), (.13, .15), 'oak', b=.003, grain='y')
    for y in (y0 + .02, (y0 + y1) / 2 - .015, y1 - .05): box((x0 + .02, x1), (y, y + .03), (0, .43), 'oak', b=.004, grain='z')
    rbox((x0 + .01, x1 - .02), (y0 + .06, y1 - .06), (.465, .520), 'linengreen', r=.022, n=3, puff=.006, grain='y'); pillow(5.76, 5.90, .53, .40, .36, 'check_red', -66, 90)
    for k, m in enumerate(('walnut', 'walnut', 'leafd', 'leafd')):
        with at(5.70, 5.78 + k * .12, .15, rz=90): shoe(0, 0, 0, m)
    for k, m in enumerate(('book1', 'book1', 'blackm', 'blackm')):
        with at(5.69, 6.66 + k * .12, 0, rz=90): shoe(0, 0, 0, m)
    basket(5.70, 7.14, .15, .13, .19)
    # coats on the old house wall, hat shelf above; mirror and pegs beside the outer door
    with at(0, 5.52, 0, rz=180):
        xs = pegrail(-5.88, -5.13, 1.62, O, 5); [coat(xs[k], 1.605, m, L, .34) for k, m, L in ((0, 'linengreen', .92), (2, 'linenred', .80), (4, 'linengrey', .98))]
        box((-5.89, -5.12), (-.23, 0), (1.80, 1.825), O, b=.005); [prism([(0, 1.80), (-.18, 1.80), (0, 1.66)], 'x', a, a + .02, O) for a in (-5.84, -5.19)]; basket(-5.70, -.12, 1.825, .11, .14); rbox((-5.50, -5.22), (-.20, -.04), (1.826, 1.93), 'linensage', r=.05, n=4)
    with at(0, 7.48, 0):
        with at(5.47, -.012, 1.62, rx=90): lathe('oak', [(.205, 0), (.240, 0), (.240, .022), (.212, .022), (.205, .004)], seg=48)
        prism([(5.47 + .213 * math.cos(math.radians(q)), 1.62 + .213 * math.sin(math.radians(q))) for q in range(0, 360, 6)], 'y', -.022, -.013, 'mirror')
    cyl('brass', 4.52, 6.55, 2.262, 2.30, .055, seg=24); ball('paper', 4.52, 6.55, 2.165, .115, .95, 32, 17); ball('glow', 4.52, 6.55, 2.165, .03, 1, 10, 6); LAMPS.append((4.52, 6.55, 2.165, .115, 'forhall'))
    rug(4.02, 5.02, 6.35, 7.02, 'rug_red', 0, 'x'); box((4.10, 4.90), (7.10, 7.44), (0, .012), 'wicker', b=.003)
def loft():
    from house import LH
    P = 'trimw'
    bed(1.36, 2.75, 90, 1.20, 2.00, 'white', 'linensage', pil=('linen', 'linenw'), drop=.16, head=.62, z=LH)
    # cupboards along the low south side
    with at(8.71, 1.16, LH, rz=180):
        w = 8.52; n = 14; body(w, .30, .07, .76, P); [front(k * w / n, (k + 1) * w / n, .075, .755, P, 'knob', side=1 if k % 2 == 0 else -1, st=.055) for k in range(n)]; box((0, w), (-.03, .30), (.76, .785), 'pine', b=.004, grain='x')
    # reading place at the east window
    rug(5.7, 7.9, 1.95, 3.45, 'rug_green', LH); [rbox((x - .30, x + .30), (y - .30, y + .30), (LH + .01, LH + .20), m, r=.07, n=4, puff=.02) for x, y, m in ((7.55, 3.10, 'linenochre'), (7.45, 2.30, 'linen'))]
    shelfunit(5.4, 4.02, 0, LH, 2.7, .52, .26, P, 5, 1, base=.06)
    tablelamp(7.86, 4.14, LH + .567, 1.0, 'ceramicg', 'loft'); tablelamp(.46, 3.62, LH + .50, .85, 'ceramic', 'loft'); box((.24, .66), (3.44, 3.82), (LH, LH + .50), 'white', b=.006)
def legs3(x, y, h, m='oak', z=0):
    for a in (90, 210, 330): q = math.radians(a); tube(m, [(x + .12 * math.cos(q), y + .12 * math.sin(q), z + h), (x + .22 * math.cos(q), y + .22 * math.sin(q), z)], [.016, .011], 8)
def bench(x0, x1, y0, y1, h, m='oak', z=0):
    box((x0, x1), (y0, y1), (z + h - .034, z + h), m, b=.006)
    for x in (x0 + .07, x1 - .10): [beam(m, (x, ys + (.03 if s < 0 else -.03), z + h - .034), (x, ys, z), .032, .045, up=(1, 0, 0)) for ys, s in ((y0 + .01, -1), (y1 - .01, 1))]; box((x - .012, x + .012), (y0 + .03, y1 - .03), (z + .12, z + .16), m)
    box((x0 + .07, x1 - .10), ((y0 + y1) / 2 - .012, (y0 + y1) / 2 + .012), (z + .12, z + .16), m)
def shoe(x, y, z, m):
    with at(x, y, z): rbox((-.045, .045), (-.13, .13), (0, .05), m, r=.03, n=3); rbox((-.04, .04), (.01, .12), (.03, .11), m, r=.03, n=3)
def wc(x, y, rz, z):
    with at(x, y, z, rz=rz):
        P = 'porcelain'; a = np.linspace(0, 2 * np.pi, 29); sh = lambda s, zz, dy=0: np.stack([.18 * s * np.sin(a), .24 + dy + (.27 * s) * np.cos(a) * np.where(np.cos(a) < 0, .85, 1), np.full_like(a, zz)], -1); V = np.stack([sh(.45, .10, -.05), sh(.72, .20, -.03), sh(.97, .36), sh(1.0, .40)], 1); grid(P, V, V[..., :2], flip=True); q = V[:, 0]; emit(P, q, np.repeat([[0, 0, -1.]], 29, 0), q[:, :2], [(0, k, k + 1) for k in range(1, 28)]); V = np.stack([sh(1.03, .402), sh(1.03, .425), sh(.98, .435), sh(.5, .438), sh(.02, .439)], 1); grid(P, V, V[..., :2], flip=True); box((-.11, .11), (.0, .010), (.95, 1.09), 'porcelain', b=.004)
def basin(x, y, rz, z, w=.60, m='oak', tap='brass', d=.44):
    with at(x, y, z, rz=rz):   # wall at y=0, room +y
        k = d / .44; box((-w / 2, w / 2), (0, d), (.36, .82), m, b=.004, grain='x'); box((-w / 2 + .004, w / 2 - .004), (d, d + .018), (.365, .588), m, b=.003, grain='x'); box((-w / 2 + .004, w / 2 - .004), (d, d + .018), (.592, .815), m, b=.003, grain='x'); lathe('porcelain', [(0, .012), (.14 * k, .012), (.19 * k, .09), (.195 * k, .115), (.185 * k, .115), (.13 * k, .02), (0, .018)], 0, .235 * k, .82, 32); tube(tap, curve([(.0, .055 * k, .82), (.0, .055 * k, 1.02), (.0, .09 * k, 1.07), (.0, .16 * k, 1.06), (.0, .175 * k, 1.02)], 18), .009, 8); cyl(tap, 0, .055 * k, .82, .83, .024 if k == 1 else .018, seg=14); tube(tap, [(0, .055 * k, .95), (.05, .055 * k, .96)], .005, 6)
        with at(0, .012, 1.52, rx=90 if False else -90): lathe('mirror', [(0, 0), (.27, 0)][::-1] if False else [(0, -.004), (.28, -.004), (.28, .006), (0, .006)], seg=48); lathe(tap, [(.28, -.008), (.292, -.008), (.292, .010), (.28, .010)], seg=48)
def wintergarden():
    X0, X1, Y0, Y1 = 7.18, 8.10, -3.75, -1.75; table(X0, X1, Y0, Y1, .745, 'oak', top=.036, leg=.07, apron=.09)
    for k, yy in enumerate((-3.30, -2.75, -2.20)): pinnstol(7.02, yy, -90 + rng.uniform(-5, 5), 'oak', cushion='check_green' if k == 1 else None); pinnstol(8.24, yy, 90 + rng.uniform(-5, 5), 'red' if k == 2 else 'oak')
    drape('linen', X0 + .28, X1 - .28, Y0, Y1, .747, 0, 0, .22, .22, wr=.003, r=.02, n=36, fold=.006); vase('ceramicg', 7.64, -2.55, .75, .08, .21, .5); bouquet(7.64, -2.55, .94, ('petalw', 'petalv', 'leafb'), .19, .28, 70); bowl('ceramic', 7.60, -3.12, .75, .14, .075); [ball('lemon', 7.60 + .05 * math.cos(q), -3.12 + .05 * math.sin(q), .80, .033, 1.2, 12, 7) for q in (0, 2.1, 4.2)]
    for yy, xx in ((-2.15, 7.42), (-2.15, 7.86), (-3.45, 7.42), (-3.45, 7.86)): lathe('ceramic', [(0, 0), (.06, 0), (.125, .014), (.125, .018), (.06, .007), (0, .007)], xx, yy, .752, 26); cup('ceramicg', xx + .05, yy + .16, .75, .036, .08, 1.0)
    # double paper lantern
    lantern(7.64, -2.75, 1.93, .29, GZR - .18, .60, 11, 'vinter'); lathe('paper', [(.10, -.31), (.20, -.27), (.215, -.23), (.16, -.18)], 7.64, -2.75, 1.93, 28); lathe('iron', [(.162, -.185), (.166, -.17), (.162, -.155)], 7.64, -2.75, 1.93, 24)
    # lounge by the courtyard doors
    rattan(4.42, -4.78, -28, cush='linen', pil='linenochre'); rattan(5.45, -4.72, 26, cush='linen', pil='check_green'); cyl('oak', 4.92, -3.98, .42, .45, .30, seg=36); legs3(4.92, -3.98, .42); cup('ceramicg', 4.84, -4.05, .45); bookstack(5.03, -3.93, .45, 2, -15); rug(4.05, 5.85, -5.05, -3.72, 'rug_natural', 0)
    smalltree(4.22, -.62, 0, 2.05, .46, .21, .36, 'leafd', 1500, .055, .016, stem=.58); smalltree(8.28, -.50, 0, 1.50, .33, .17, .30, 'leaf', 700, .085, .042, 'lemon', stem=.52); smalltree(8.30, -5.05, 0, 1.75, .40, .20, .34, 'leafd', 1200, .055, .016, stem=.56)
    table(4.62, 5.0 - .02 + .0, -.42, -.10, .62, 'red', top=.025, leg=.035, apron=.05) if False else None
    for x, y, r, h, k in ((4.62, -.36, .13, .22, 0), (4.56, -.98, .10, .17, 1), (4.05, -5.22, .15, .26, 2), (7.75, -.35, .12, .2, 0)): (pelargon(x, y, 0, r, h, 1.7, 'petalr', 40) if k == 0 else herb(x, y, 0, r, h, 'leafb', 220, 1.5, .28) if k == 1 else herb(x, y, 0, r, h, 'leaf', 420, 2.0, .42))
    for k in range(3): pelargon(5.95 - .27 * k if False else 8.52, -4.55 + .30 * k, 0 if False else .0, .10, .17, 1.4, ('petalp', 'petalr', 'petalw')[k], 30)
def living():
    sofa(2.72, -11.45, 0, 2.4, .92, 'linen'); pillow(1.95, -11.36, .47, .46, .44, 'linenochre', -68, 6); pillow(2.30, -11.32, .47, .42, .40, 'check_green', -66, -5); pillow(3.42, -11.36, .47, .46, .44, 'linenpink', -68, -7); pillow(3.12, -11.31, .47, .40, .38, 'linenochre', -64, 5)
    rug(1.55, 4.55, -10.98, -8.75, 'rug_green', 0); table(2.25, 3.25, -10.50, -9.85, .42, 'oak', top=.032, leg=.05, apron=.06); bookstack(2.55, -10.15, .42, 3, 12); vase('ceramic', 2.98, -10.2, .42, .06, .16, .5); bouquet(2.98, -10.2, .56, ('leafb', 'petalw', 'leafb'), .11, .18, 30); cup('ceramicg', 2.80, -10.02, .42)
    rattan(1.95, -9.18, 200, cush='linen', pil='linenpink'); rattan(3.75, -9.12, 158, cush='linen', pil=None); lantern(2.75, -10.18, 1.86, .25, 2.5, group='vard'); smalltree(4.95, -11.55, 0, 1.95, .44, .20, .35, 'leafd', 1500, .055, .016, stem=.56); pall(1.42, -8.15 + .0, 90, 'red', 0)
    shelfunit(5.60, -9.98, -90, 0, 1.92, 2.12, .33, 'sage', 3, 6)
    with at(IX_, -10.60, 0, rz=90): pass
    # curtains on brass rods
    with at(0, -11.93, 0): rod(1.95, 4.65, 2.33); curtain(1.98, 2.28, .03, 2.33, 'curtain', 6, .035); curtain(4.32, 4.62, .03, 2.33, 'curtain', 6, .035)
    for yc in (-10.6, -7.2):
        with at(1.17, yc, 0, rz=90): rod(-.95, .95, 2.33); curtain(-.92, -.64, .03, 2.33, 'curtain', 6, .032); curtain(.64, .92, .03, 2.33, 'curtain', 6, .032)
    with at(1.1, -8.92, 0, rz=90): sconce(0, 1.62, group='vard')
    with at(1.1, -8.92, 0, rz=90): pass
    pelargon(1.00, -7.0, .724, .06, .10, 1.0, 'petalp'); herb(1.0, -10.3, .724, .06, .10, 'leafb', 150, 1.0, .17)
    # built-in storage wall with a writing niche
    pinnstol(3.40, -6.62, 4, 'red'); tablelamp(3.84, -6.06, .772, 1.15, 'ceramicg', 'vard'); bookstack(3.10, -6.04, .772, 3, 8)
    st = rng.bit_generator.state
    with at(0, -5.8, 0): skapvagg(1.10, 5.80)
    rng.bit_generator.state = st
def skapvagg(X0, X1, d=.60, m='sage', n='ochreint'):   # wall at y=0, room is -y: six tall cupboards, overhead cupboards and a desk niche
    N0, N1 = (X0 + X1) / 2 - .55, (X0 + X1) / 2 + .55; zu, zt = 1.90, 2.29
    for a, b in ((X0, N0), (N1, X1)):
        box((a, b), (-d, 0), (.10, 2.5), m, b=.001, world=True); box((a, b), (-d + .05, 0), (0, .10), m, b=0); q = (b - a) / 3
        for k in range(3):
            u0, u1 = a + k * q, a + (k + 1) * q; s = (k == 0) - (k != 0)
            with at(0, -d, 0):
                front(u0, u1, .10, zu - .01, m, st=.070); box((u0 + .07, u1 - .07), (-.022, 0), (.90, .97), m, b=.002); front(u0, u1, zu, zt, m, st=.060)
                xh = u1 - .037 if s > 0 else u0 + .037; knob(xh, 1.06, s=1.15); knob(xh, zu + .06, s=1.0)
                box((xh - .006, xh + .006), (-.0245, -.022), (.985, 1.015), 'brass', b=.002)
    # niche: ochre inside, oak desk with two drawers, shelf, overhead cupboards, softly arched board
    box((N0, N1), (-.016, 0), (0, zu), n + '_parl', b=0, grain='z')
    for a, b in ((N0, N0 + .014), (N1 - .014, N1)): box((a, b), (-d + .002, -.016), (0, zu), n, b=.001, grain='z')
    box((N0, N1), (-d, 0), (zu - .02, 2.5), m, b=.001, world=True); box((N0 + .014, N1 - .014), (-d + .03, -.016), (zu - .032, zu - .02), n, b=0)
    box((N0 + .014, N1 - .014), (-d - .025, -.016), (.740, .772), 'oak', b=.005)
    with at(0, -d, 0):
        for k in (0, 1): w = (N1 - N0) / 2; front(N0 + k * w, N0 + (k + 1) * w, zu, zt, m, st=.060); knob(N0 + w + (-.034, .034)[k], zu + .06)
        for k in (0, 1): w = (N1 - N0 - .028) / 2; a = N0 + .014 + k * w; box((a, a + w), (.02, .50), (.625, .738), m, b=.001); box((a + .003, a + w - .003), (0, .022), (.628, .736), m, b=.004); knob(a + w / 2, .682, 0)
        K = 24; us = np.linspace(N0, N1, K + 1); h = lambda u: zu - .150 + .100 * math.cos((u - (N0 + N1) / 2) / (N1 - N0) * math.pi)
        for k in range(K): prism([(us[k], h(us[k])), (us[k + 1], h(us[k + 1])), (us[k + 1], zu), (us[k], zu)], 'y', -.022, 0, m)
        box((X0, X1), (-.030, 0), (zt, zt + .05), m, b=.004); box((X0, X1 + .0), (-.052, 0), (zt + .035, zt + .075), m, b=.012)
    box((N0 + .014, N1 - .014), (-.235, -.016), (1.270, 1.296), 'oak', b=.004); [prism([(-.016, 1.27), (-.20, 1.27), (-.016, 1.10)], 'x', a, a + .02, n) for a in (N0 + .20, N1 - .22)]
    books(N0 + .10, N0 + .58, -.21, 1.296, .24, .16, fill=.95); vase('ceramico', N0 + .76, -.12, 1.296, .055, .17, .45); bowl('ceramicg', N0 + 1.00, -.12, 1.296, .07, .06)
    cup('ceramic', N0 + .60, -.20, .772); [cyl('oak', N0 + .60 + .012 * k, -.20 + .008 * k, .775, .90 + .01 * k, .0035, seg=6) for k in range(-1, 2)]; box((N0 + .42, N0 + .78), (-.52, -.27), (.772, .776), 'linenw', b=.001)
IX_ = 1.1
def hall():
    with at(0, -9.65, 0, rz=180): xs = pegrail(-7.0, -6.02, 1.62, 'ochreint', 6); [coat(xs[k], 1.605, m, L, .36) for k, m, L in ((1, 'linengreen', .9), (3, 'linenred', .78), (5, 'linengrey', .98))]; box((-7.02, -6.0), (-.22, 0), (1.76, 1.785), 'ochreint', b=.005); [prism([(0, 1.76), (-.17, 1.76), (0, 1.62)], 'x', a, a + .02, 'ochreint') for a in (-6.96, -6.08)]; basket(-6.78, -.11, 1.785, .10, .14); basket(-6.48, -.11, 1.785, .095, .12)
    bench(6.03, 6.98, -9.62, -9.30, .44); basket(6.30, -9.46, 0, .15, .24); [shoe(6.58 + k * .11, -9.44, 0, m) for k, m in enumerate(('walnut', 'walnut', 'book5'))]; rug(6.18, 6.98, -8.95, -6.55, 'rug_red', 0, 'y')
    with at(0, -5.8, 0): sconce(7.75, 1.95, group='hall'); sconce(8.65, 2.75, group='hall')
    with at(9.1, -7.0, 0, rz=-90): sconce(0, 3.0, group='hall') if False else None
    basket(8.70, -9.44, 0, .16, .42); [tube(m, [(8.70 + a, -9.44 + b, .04), (8.70 + a * 2.2, -9.44 + b * 1.6, .88)], .009, 7) for a, b, m in ((.05, .03, 'walnut'), (-.05, .02, 'green'), (.0, -.04, 'red'))]
    lantern(6.95, -8.0, 2.10, .172, 2.5, .8, 9, 'hall')
    # laundry
    P = 'white'; y0 = -11.40
    with at(6.10, y0 - .0, 0, rz=0): pass
    with at(9.08, y0, 0, rz=180):
        for a, b in ((0, .95), (.95, 1.60)): 
            with at(a, 0, 0): body(b - a, .58, .10, .86, P)
        front(0, .475, .105, .855, P, 'vpull', side=1); front(.475, .95, .105, .855, P, 'vpull', side=-1); front(.95, 1.275, .105, .855, P, 'vpull', side=1); front(1.275, 1.60, .105, .855, P, 'vpull', side=-1)
        for a in (1.62, 2.24): box((a, a + .60), (.0, .56), (.02, .85), 'porcelain', b=.012); box((a + .03, a + .57), (-.004, .0), (.72, .82), 'steel', b=.002); [None]; 
        for a in (1.92, 2.54):
            with at(a, 0, .40, rx=90): lathe('steel', [(.0, 0), (.19, 0), (.20, .02), (.17, .03), (.15, .012), (0, .012)], seg=36); lathe('black', [(0, .013), (.15, .013)], seg=30)
        box((-.0, 2.95), (-.03, .585), (.86, .895), 'oak', b=.004); box((1.02, 1.52), (.10, .46), (.80, .899), 'porcelain', b=.008); box((1.05, 1.49), (.13, .43), (.8985, .8995), 'poche', b=0); tube('brass', curve([(1.27, .50, .895), (1.27, .50, 1.12), (1.27, .42, 1.18), (1.27, .33, 1.10)], 16), .010, 8); wardrobe(2.38 + .60, -.0, 0, 0, .0001, .1, .1, P, 1) if False else None
    for zz in (1.52,): box((6.10, 7.30), (-11.98, -11.72), (zz, zz + .03), 'oak'); [box((6.18 + k * .28, 6.40 + k * .28), (-11.96, -11.74), (zz + .03, zz + .21), 'wicker', b=.02) for k in range(4)]
    herb(7.86, -12.10, 1.124, .055, .09, 'leaf', 110, .9, .14); basket(6.30, -9.99, 0, .22, .42)
def upstairs():
    Z = FL2
    # parents (north-west): bed below the ridge, window to the west and to the courtyard, wardrobes along the partition
    bed(2.48, -8.14, 0, 1.60, 2.00, 'oak', 'linen', pil=('linengrey', 'linenw'), throw='throw', z=Z, head=.84, hbw=.03)
    for x0, s in ((1.62, 1), (3.70, -1)):
        with at(x0, -9.17, Z, rz=90): box((0, .36), (0, .36), (.14, .50), 'oak'); box((-.005, .375), (-.005, .365), (.50, .52), 'oak', b=.005); [box((a, a + .03), (b, b + .03), (0, .14), 'oak') for a in (.01, .32) for b in (.01, .32)]; box((.36, .378), (.015, .345), (.34, .485), 'oak', b=.003); lathe_x('brass', .39, .18, .41, .012); tablelamp(.17, .18, .52, 1.05, 'ceramic', 'sov')
    with at(0, -9.2, Z, rz=180): sconce(-1.44, 1.38, group='sov'); sconce(-3.52, 1.38, group='sov'); picture(-2.80, 1.62, .50, .66, 'oak', 1); picture(-2.18, 1.62, .42, .56, 'oak', 0)
    rug(1.42, 4.02, -7.95, -6.45, 'rug_pink', Z, 'x'); pall(1.42, -6.12, 80, 'red', Z); wardrobe(4.265, -5.87, -90, Z, 2.40, 1.97, .585, 'pink', 5); lantern(2.60, -7.10, Z + 1.98, .20, ru(-7.10), group='sov')
    with at(0, -5.81, Z): roman(2.0, 3.2, .75, 1.85, .20)
    with at(1.11, 0, Z, rz=90): roman(-7.75, -6.65, .75, 2.05, .24)
    pelargon(2.88, -5.68, Z + .774, .055, .09, .9, 'petalp')
    # child 1: loft over the passage, ladder, red chest, desk by the wide window, cupboard above the stair
    bed(7.62, -8.12, 0, .90, 1.98, 'pine', 'check_red', pil=('linenw', 'check_red'), z=Z, head=.80, drop=.22); lo, hi, yf = 5.20, 5.34, -8.05
    box((4.95, 8.1), (-10.35, yf), (hi - .028, hi), 'pine', b=0, world=True); [box((4.95, 8.1), (a, a + .06), (lo + .012, hi - .028), 'pine') for a in (-9.18, -8.80, -8.42)]; box((4.95, 8.1), (yf, yf + .04), (lo - .02, hi + .02), 'pine', b=.006); plan_('ceil', 4.95, 8.1, -9.2, yf, lo - .012, lo)
    rbox((5.02, 7.00), (-9.62, -8.72), (hi + .002, hi + .15), 'linenw', r=.04, n=3, puff=.004); drape('linenochre', 5.45, 7.01, -9.62, -8.72, hi + .165, .10, .10, .10, .10, wr=.02, r=.04, n=40, seed=3); pillow(5.24, -9.17, hi + .2, .40, .60, 'linenw', 8, 90)
    gap = (6.02, 6.70)
    for a, b in ((4.97, gap[0]), (gap[1], 8.08)):
        box((a, b), (yf - .002, yf + .042), (hi + .60, hi + .645), 'pine', b=.006); n = max(1, round((b - a) / .11)); [box((a + (b - a) * k / n - .012, a + (b - a) * k / n + .012), (yf + .008, yf + .032), (hi + .02, hi + .60), 'trimw', grain='z') for k in range(0, n + 1)]
    yl = yf + .37; xa, xb = gap[0] + .04, gap[1] - .04
    for xr in (xa, xb): beam('pine', (xr, yl, Z), (xr, yf + .06, hi + .78), .035, .075, up=(0, 1, 0), b=.005)
    for k in range(1, 8): t = k / 8 * (hi - Z) / (hi + .78 - Z); yy = yl - .31 * t; zz = Z + (hi + .78 - Z) * t; box((xa + .015, xb - .015), (yy - .035, yy + .035), (zz - .014, zz + .014), 'pine', b=.005)
    lights = curve([(6.74, yf + .055, hi + .66), (7.05, yf + .07, hi + .52), (7.40, yf + .055, hi + .66), (7.72, yf + .07, hi + .52), (8.06, yf + .055, hi + .66)], 46); tube('iron', lights, .0015, 4, caps=False); [ball('glow', *lights[k], .010, 1.3, 8, 5) for k in range(2, len(lights), 4)]
    with at(5.42, -8.36, Z, rz=90): W, D, Hh = .82, .42, .42; box((0, W), (0, D), (.04, Hh), 'red', b=.004); box((-.012, W + .012), (-.012, D + .012), (Hh, Hh + .035), 'red', b=.008); box((-.012, W + .012), (-.012, D + .012), (0, .07), 'red', b=.008); tube('iron', curve([(W + .004, .15, .27), (W + .03, .16, .23), (W + .03, .26, .23), (W + .004, .27, .27)], 10), .006, 6); box((W / 2 - .03, W / 2 + .03), (-.006, 0), (.30, .40), 'iron')
    rug(5.70, 6.95, -7.55, -6.55, 'rug_red', Z, 'x'); table(5.70, 6.98, -6.44, -5.84, .73, 'pine', top=.028, leg=.045, apron=.07, z=Z); pinnstol(6.30, -6.80, 0, 'oak', Z); tablelamp(6.78, -6.04, Z + .73, 1.05, 'ceramico', 'b1'); bookstack(5.96, -6.05, Z + .73, 3, 10); cup('ceramic', 6.24, -6.06, Z + .73, .04, .09)
    wardrobe(XC - .068, -5.83, -90, Z, .86, 1.96, .018, 'ochreint', 2)   # doors of the raised cupboard, set in the wall
    with at(0, -5.81, Z): roman(5.6, 7.1, .75, 1.85, .20)
    with at(8.1, 0, Z, rz=-90): picture(7.55, 1.42, .36, .48, 'oak', 1)
    with at(4.95, 0, Z, rz=90): box((-8.34, -7.50), (-.18, 0), (1.42, 1.448), 'pine', b=.004); [prism([(0, 1.42), (-.16, 1.42), (0, 1.28)], 'x', a, a + .02, 'ochreint') for a in (-8.24, -7.62)]; books(-8.30, -7.85, -.17, 1.448, .24, .16, fill=.95); ball('art2', -7.66, -.10, 1.49, .045)
    lantern(6.90, -7.32, Z + 1.98, .19, ru(-7.32), group='b1')
    # child 2: bed in the arched nook, desk by the south window, sage wardrobe
    bed(4.90, -11.49, 90, .90, 1.98, 'sage', 'linen', pil=('linensage', 'linenw'), throw='check_green', z=Z, head=.92, drop=.22)
    with at(5.95, 0, Z, rz=-90): sconce(10.86, 1.30, group='b2')
    with at(0, -10.45, Z): box((4.40, 5.70), (-.18, 0), (1.42, 1.448), 'pine', b=.004); [prism([(0, 1.42), (-.14, 1.42), (0, 1.28)], 'x', a, a + .02, 'sage') for a in (4.55, 5.53)]; books(4.45, 5.20, -.17, 1.448, .24, .15, fill=.95); vase('ceramico', 5.36, -.09, 1.448, .05, .14); ball('art2', 5.55, -.09, 1.49, .045)
    table(2.42, 3.72, -11.96, -11.36, .73, 'pine', top=.028, leg=.045, apron=.07, z=Z); pinnstol(3.02, -11.02, 184, 'red', Z); cup('ceramic', 2.72, -11.72, Z + .73, .045, .10); tablelamp(3.50, -11.76, Z + .73, 1.05, 'ceramicg', 'b2'); bookstack(3.10, -11.74, Z + .73, 2, 5); rug(1.75, 3.55, -10.88, -10.05, 'rug_green', Z, 'x'); wardrobe(1.13, -9.885, 0, Z, 1.80, 2.10, .585, 'sage', 3); lantern(2.30, -10.75, Z + 2.02, .20, ru(-10.75), group='b2')
    with at(0, -11.99, Z): roman(2.5, 3.7, .75, 1.85, .20)
    with at(1.11, 0, Z, rz=90): roman(-11.15, -10.05, .75, 2.05, .24)
    pelargon(2.70, -12.10, Z + .774, .05, .085, .85, 'petalw')
    # passage: runner, pictures, wall lamps
    rug(4.15, 7.95, -10.08, -9.55, 'rug_natural', Z, 'x')
    with at(0, -9.3, Z): picture(6.55, 1.5, .40, .54, 'oak', 0); picture(7.10, 1.5, .40, .54, 'oak', 1); picture(7.65, 1.5, .40, .54, 'oak', 0)
    with at(0, -10.35, Z, rz=180): sconce(-5.45, 1.72, group='hall')
    with at(9.1, 0, Z, rz=-90): sconce(9.85, 1.75, group='hall')
    lantern(8.66, -7.75, Z + 1.62, .20, 5.28, .8, 9, 'hall')
    shower()
def plan_(m, x0, x1, y0, y1, z0, z1): box((x0, x1), (y0, y1), (z0, z1), m, 0, 'x', True)
def roman(x0, x1, z0, z1, drop=.34, m='curtain'):   # roman blind, room side is +y local
    w = x1 - x0 + .06; xa = x0 - .03; box((xa, xa + w), (.0, .035), (z1 - .01, z1 + .035), 'pine', b=.004)
    def f(u, v): t = v * drop; return xa + w * u, .042 + .016 * np.abs(np.sin(np.pi * np.clip(v * 4 - 1.2, 0, 3))) ** 1.2 * (v > .3), z1 + .02 - t + .012 * np.sin(u * np.pi) * (v < .95) * 0
    sheet(m, f, 9, 26, w, drop); box((xa, xa + w), (.040, .050), (z1 + .012 - drop, z1 + .03 - drop), 'oak', b=.003)
def shower():
    Z = FL2; T = 'bathtile'; B = 'brass'; x0, x1, y0, y1 = 6.05, 9.1, -12.0, -10.45; h = 1.20; xg = x0 + .90
    for ax, a, b, c, ops, hh in (('x', xg, x1, (y0, y0 + .012), [], h), ('x', x0, xg, (y0, y0 + .012), [], 2.40), ('y', y0, -11.05, (x0, x0 + .012), [], 2.40), ('y', -11.05, y1, (x0, x0 + .012), [], h), ('x', x0, x1, (y1 - .012, y1), [(7.12, 8.08, Z - 1, Z + 2.2)], h), ('y', y0, y1, (x1 - .012, x1), [(-11.34, -10.56, Z + 1.02, Z + 2.2)], h)): 
        for u0, u1, za, zb in cells(a, b, Z, min(Z + hh, 4.975 if hh > 2 else 5.28), ops): box((u0, u1) if ax == 'x' else c, c if ax == 'x' else (u0, u1), (za, zb), T, b=0, grain='x' if ax == 'x' else 'y', world=True)
    for u0, u1 in ((xg, x1),): box((u0, u1), (y0, y0 + .018), (Z + h, Z + h + .014), B, b=.003)
    box((8.42, 9.08), (y0 + .012, y0 + .17), (Z, Z + h), T, b=0, world=True); box((8.40, 9.09), (y0, y0 + .185), (Z + h, Z + h + .025), 'oak', b=.004); herb(8.95, y0 + .10, Z + h + .025, .045, .075, 'leafb', 90, .8, .12)
    box((xg - .005, xg + .005), (y0 + .012, -11.12), (Z + .01, Z + 2.02), 'glass', b=0); [box((xg - .012, xg + .012), q, r, B, b=.002) for q, r in (((y0 + .012, y0 + .03), (Z, Z + 2.03)), ((y0 + .012, -11.12), (Z + 2.02, Z + 2.045)))]; tube(B, [(xg, -11.14, Z + 2.03), (xg, y1 - .01, Z + 2.03)], .008, 8)
    xs, ys = 6.50, y0 + .05; tube(B, curve([(xs, ys, Z + 1.05), (xs, ys, Z + 1.95), (xs, ys + .05, Z + 2.10), (xs, ys + .20, Z + 2.13), (xs, ys + .30, Z + 2.10)], 26), .010, 9); lathe(B, [(0, 0), (.115, 0), (.115, .008), (.02, .022), (0, .022)], xs, ys + .30, Z + 2.06, 30); tube(B, [(xs - .13, ys, Z + 1.05), (xs + .13, ys, Z + 1.05)], .019, 12); tube(B, curve([(xs + .06, ys + .02, Z + 1.03), (xs + .10, ys + .06, Z + .55), (xs + .16, ys + .05, Z + .70), (xs + .12, ys + .03, Z + 1.45)], 26), .006, 7); tube(B, [(xs + .12, ys + .03, Z + 1.40), (xs + .12, ys + .07, Z + 1.60)], .012, 8); box((6.13, 6.33), (y0 + .012, y0 + .03), (Z + 1.0, Z + 1.012), B)
    wc(8.72, y0 + .17, 0, Z); basin(8.62, y1 - .012, 180, Z, .84, 'oak'); vase('ceramic', 8.90, -10.60, Z + .82, .035, .10); cup('ceramicg', 8.30, -10.62, Z + .82, .033, .09)
    with at(0, y0 + .014, Z): towel(7.25, 1.50, .34, .80, 'rug_natural', .05) if False else None
    with at(7.32, y0 + .012, Z, rz=180): xs = pegrail(-.22, .22, 1.32, 'oak', 3); towel(xs[0] + .0, 1.32, .34, .72, 'linen'); towel(xs[2], 1.32, .34, .62, 'linensage')
    rug(7.55, 8.35, -11.05 + .02, -10.62, 'rug_natural', Z, 'x', False) if False else rug(7.45, 8.12, -11.45, -10.95, 'rug_natural', Z, 'x', False)
    with at(0, y1 - .012, Z, rz=0): sconce(8.62, 2.05, group='dusch')
def wcrum():   # wc and basin in the laundry, as on plan A-03: concealed cistern on the hall-side wall, small basin by the door
    st = rng.bit_generator.state; T, B = 'bathtile', 'brass'; x0, y0, y1, h = 6.05, -10.95, -10.29, 1.20
    box((x0, x0 + .17), (y0, y1), (0, h), T, b=0, world=True); box((x0, x0 + .185), (y0 - .015, y1 + .015), (h, h + .025), 'oak', b=.004); wc(x0 + .17, -10.62, -90, 0)
    herb(x0 + .10, y1 - .10, h + .025, .045, .075, 'leafb', 90, .8, .12); cup('ceramicg', x0 + .10, y0 + .11, h + .025, .036, .06)
    with at(x0, -10.17, .74, rz=-90):   # paper roll on a brass arm
        tube(B, [(-.075, 0, 0), (-.075, .075, 0), (.075, .075, 0)], .006, 8)
        with at(-.052, .075, 0, ry=90): cyl('linenw', 0, 0, 0, .104, .052, seg=24)
    basin(8.60, -9.75, 180, 0, .50, 'oak', d=.36); cup('ceramicg', 8.41, -9.83, .82, .033, .09)
    with at(8.215, -9.75, 0): xs = pegrail(-.05, .05, 1.34, 'oak', 1); towel(xs[0], 1.34, .22, .62, 'linensage')
    rng.bit_generator.state = st
def build():
    with layer('F_old'): kitchen(); forhall(); loft()
    fro('wintergarden')
    with layer('F_win'): wintergarden()
    with layer('F_new'): living(); hall()
    with layer('F_up'): upstairs()
    with layer('F_new'): wcrum()
if __name__ == '__main__':
    build(); tot = 0; by = {}
    for k in sorted(BUCKETS): V, N, U, F = BUCKETS[k].arrays(); assert np.isfinite(V).all() and np.isfinite(N).all(), k; tot += len(F); by[k[0]] = by.get(k[0], 0) + len(F); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); ok = (np.einsum('ij,ij->i', fn, N[F].mean(1)) >= -1e-12).mean(); ok < .97 and print('normals?', k, round(float(ok), 3), len(F))
    print(by, tot, len(LAMPS))
