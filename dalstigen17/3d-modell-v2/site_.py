# Plot, courtyard, planting and trees. HI = dense foliage for the stills, otherwise the light version for the web model.
from lib import *
from furn import leafcards, rdir, noise, pinnstol, pelargon, herb, smalltree, pot, bench, LAMPS, ball, bouquet, basket, cup
G0 = -0.45
def sm(v, a, b): f = np.clip((v - a) / (b - a), 0, 1); return f * f * (3 - 2 * f)
_M = np.load(__file__.rsplit('/', 1)[0] + '/mark_so.npz'); MUR = (10.7, -13.6); PASS, TERR = -.30, .70   # real ground south and east of the new house, height data smoothed; retaining wall in two steps
def real(x, y):
    X, Y, Z = _M['X'], _M['Y'], _M['Z']; i, j = np.clip((np.clip(x, -9, 19) - X[0]) / .25, 0, len(X) - 1.001), np.clip((np.clip(y, -23, 17) - Y[0]) / .25, 0, len(Y) - 1.001); a, b = np.floor(i).astype(int), np.floor(j).astype(int); u, v = i - a, j - b
    return Z[a, b] * (1 - u) * (1 - v) + Z[a + 1, b] * u * (1 - v) + Z[a, b + 1] * (1 - u) * v + Z[a + 1, b + 1] * u * v
def dmur(x, y): return np.maximum(x - MUR[0], MUR[1] - y)   # distance outside the lower wall line
def mark(x, y):
    d = dmur(x, y); st = lambda t: np.clip((d - t - .03) / .24, 0, 1); e = sm(x, 4.4, 5.2) * sm(-y, 10.4, 11.2); v = sm(x, -.6, .6); f = np.maximum
    low = PASS + (TERR - PASS) * v * st(0) + (1 - v) * .5 * f(d + .9, 0); return np.minimum(real(x, y), np.where(d < .03, PASS + (1 - v) * .5 * f(d + .9, 0), low + e * (st(1.0) + 1.2 * f(d - 1.3, 0)) + (1 - e) * .65 * f(d - .3, 0)))
def sten(r, x, y, z, HI):
    """Field stone that fills its place in the wall: rounded block with uneven faces."""
    n, m = (17, 9) if HI else (13, 7); u, v = np.meshgrid(np.linspace(0, 2 * np.pi, n), np.linspace(-np.pi / 2, np.pi / 2, m), indexing='ij'); p = lambda a, e: np.sign(a) * np.abs(a) ** e; e = r.uniform(.30, .55)
    d = np.stack([p(np.cos(v), e) * p(np.cos(u), e), p(np.cos(v), e) * p(np.sin(u), e), p(np.sin(v), e)], -1); o = r.uniform(0, 40, 2); k = 1.03 + .13 * noise(d[..., 0] * 1.7 + o[0], d[..., 1] * 1.7 + d[..., 2] * 1.3 + o[1]); k[-1] = k[0]
    c = np.array([sum(x), sum(y), sum(z)]) / 2; hs = np.array([x[1] - x[0], y[1] - y[0], z[1] - z[0]]) / 2; P = c + d * k[..., None] * hs; du, dv = np.gradient(P, axis=0), np.gradient(P, axis=1); du[0] = du[-1] = (P[1] - P[-2]) / 2; N = np.cross(du, dv); L = np.linalg.norm(N, axis=-1, keepdims=True); N = np.where(L > 1e-7, N / np.maximum(L, 1e-9), np.sign(d) * [0, 0, 1])
    I = np.arange(n * m).reshape(n, m); f = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); q = u / 6.28 * 2 * (hs[0] + hs[1]) + r.uniform(0, 9); emit('granite', P.reshape(-1, 3), N.reshape(-1, 3), np.stack([q, P[..., 2] + d[..., 1] * .1 + o[0]], -1).reshape(-1, 2), f)
def stodmur(HI):
    """Dry stone wall in two steps of at most one metre, a planted ledge between them."""
    r = np.random.default_rng(61); X0, Y0 = MUR; n = 0
    for t, zb, (xs, ye) in ((0.0, PASS, (.45, -6.9)), (1.0, TERR, (4.9, -10.9))):
        for leg, a, b in (('x', xs, X0 + t + .35), ('y', Y0 - t, ye)):
            L = abs(b - a); sg = 1 if b > a else -1; top = lambda u: float(mark(u, Y0 - t - .31) if leg == 'x' else mark(X0 + t + .31, u)) + .03; z = zb - .14; c = 0
            while z < zb + 1.0:
                h = min(r.uniform(.17, .29), zb + 1.03 - z); h = zb + 1.03 - z if zb + 1.03 - z - h < .11 else h; u = -.25 * (c % 2) * r.uniform(.4, 1)
                while u < L - .02:
                    w = r.uniform(.22, .70) * (1.2 if c == 0 else 1); p, q = max(u, 0), min(u + w, L); u += w
                    if q - p < .08: continue
                    m = a + sg * (p + q) / 2; tp = top(m)
                    if tp - z < .10: continue
                    zt = min(z + h, tp) if tp - z - h < .10 else z + h; o = r.uniform(-.018, .012); lo, hi = sorted((a + sg * (p + .004), a + sg * (q - .004))); b_ = (z, zt - .005); k = .35 + r.uniform(-.04, .02); n += 1
                    sten(r, *(((lo, hi), (Y0 - t - k, Y0 - t + o)) if leg == 'x' else ((X0 + t - o, X0 + t + k), (lo, hi))), b_, HI)
                z += h; c += 1
    return n
def H(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float); bump = lambda cx, cy, r: sm(1 - np.hypot(x - cx, y - cy) / r, 0, 1); hill = 3.0 * bump(19, -1, 7.5) + 2.2 * bump(17, -13, 6.5) + 2.4 * bump(18, 10, 6.5) + 1.5 * bump(-14, 16, 7)
    h = G0 - 3.0 * sm(y, 7, 22) + 1.6 * sm(-y, 13, 40) - 0.8 * sm(-x, 4, 30) + hill + .10 * noise(x * .35 + 9, y * .35 + 4) * sm(np.hypot(x - 4.5, y + 3), 9, 14); w = sm(-y, 6, 8.5) * sm(x, -11, -2) * (1 - sm(-y, 27, 55)) * (1 - sm(x, 17, 32)); w = np.maximum(w, 0); h = h * (1 - w) + mark(x, y) * w; pad = ((x > .9) & (x < 9.3) & (y > -12.2) & (y < -.1)) | ((x > .1) & (x < 8.8) & (y > .1) & (y < 5.4)); return np.where(pad, np.minimum(h, -.75), h), hill
def gz(x, y): return float(H(x, y)[0])
def field(m, X, Y, Z, tile=1.0, keep=None):
    P = np.stack([X, Y, Z], -1); a, b = X.shape; du, dv = np.gradient(P, axis=0), np.gradient(P, axis=1); N = np.cross(du, dv); N /= np.linalg.norm(N, axis=-1, keepdims=True); I = np.arange(a * b).reshape(a, b); q = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4)
    if keep is not None: q = q[keep.ravel()[q].any(1)]
    used = np.unique(q); mp = np.zeros(a * b, int); mp[used] = np.arange(len(used)); emit(m, P.reshape(-1, 3)[used], N.reshape(-1, 3)[used], np.stack([X, Y], -1).reshape(-1, 2)[used], mp[q])
# ---------- trees, real metres ----------
def limb(m, pts, r0, r1, seg=6): p = curve(pts, 8); tube(m, p, np.linspace(r0, r1, len(p)), seg, caps=False); return p
def birch(seed, hi):
    r = np.random.default_rng(seed); Ht = 14.0; lean = r.normal(size=2) * .35; tr = curve([(0, 0, -.4), (lean[0] * .2, lean[1] * .2, 4), (lean[0], lean[1], 9), (lean[0] * 1.3, lean[1] * 1.2, Ht)], 16); tube('birchbark', tr, np.linspace(.17, .02, len(tr)), 10, caps=False); T, A = [], []
    for k in range(46 if hi else 30):
        f = r.uniform(.28, .97); p = tr[int(f * (len(tr) - 1))]; a = k * 2.4 + r.uniform(-.4, .4); L = (1 - f) * 3.2 + .7; d = np.array([math.cos(a), math.sin(a), 0]); q = limb('birchbark' if f < .6 else 'stem', [p, p + d * L * .5 + [0, 0, L * .55], p + d * L + [0, 0, L * .62]], .05 * (1 - f) + .012, .006, 5)
        for j in range(16 if hi else 9): s = q[r.integers(2, len(q))]; o = s + r.normal(size=3) * [.32, .32, .2]; dl = r.uniform(.4, 1.3); t = r.uniform(0, 1, 34 if hi else 5)[:, None]; T.append(o + np.array([d[0] * .15, d[1] * .15, -dl]) * t + r.normal(size=(len(t), 3)) * (.07 if hi else .13)); A.append(rdir(len(t)) * .8 + [0, 0, -.7])
    T, A = np.concatenate(T), np.concatenate(A); n = len(T); i = r.random(n) < .55; s = 1 if hi else 2.9; leafcards('leafb', T[i], A[i], .062 * s, .046 * s); leafcards('leafy', T[~i], A[~i], .058 * s, .044 * s)
def pine(seed, hi):
    r = np.random.default_rng(seed); Ht = 17.0; lean = r.normal(size=2) * .4; tr = curve([(0, 0, -.4), (lean[0] * .3, lean[1] * .3, 6), (lean[0], lean[1], 12), (lean[0] * 1.2, lean[1] * 1.1, Ht)], 18); n0 = len(tr) * 5 // 9; tube('bark', tr[:n0 + 1], np.linspace(.21, .14, n0 + 1), 10, caps=False); tube('pinebark', tr[n0:], np.linspace(.14, .035, len(tr) - n0), 9, caps=False); T, A = [], []
    for k in range(44 if hi else 30):
        f = r.uniform(.50, .99) ** .9; p = tr[int(f * (len(tr) - 1))]; a = k * 2.4 + r.uniform(-.5, .5); L = (1 - f) * 4.2 + .8; d = np.array([math.cos(a), math.sin(a), 0]); up = r.uniform(.05, .5) + (f - .5) * .8; q = limb('pinebark', [p, p + d * L * .55 + [0, 0, L * up * .3], p + d * L + [0, 0, L * up]], .06 * (1 - f) + .02, .012, 5)
        for j in range(11 if hi else 7): s = q[r.integers(len(q) // 2, len(q))] + r.normal(size=3) * [.34, .34, .16]; m = 60 if hi else 9; e = rdir(m, -.25, 1); T.append(s + e * r.uniform(0, .20, (m, 1))); A.append(e + d * .3 + [0, 0, .35])
    T, A = np.concatenate(T), np.concatenate(A); leafcards('needle', T, A, .17 if hi else .36, .014 if hi else .085)
def spruce(seed, hi):
    r = np.random.default_rng(seed); Ht = 17.0; tube('bark', [(0, 0, -.4), (0, 0, Ht * .5), (0, 0, Ht)], [.20, .11, .015], 9, caps=False); T, A, Lg = [], [], []; W = 46 if hi else 24
    for w in range(W):
        f = .06 + .92 * w / W; z = Ht * f; R = (1 - f) ** 1.05 * 4.0 + .05
        for k in range(11 if hi else 7):
            a = k * 6.283 / (11 if hi else 7) + w * .7 + r.uniform(-.2, .2); L = R * r.uniform(.75, 1.1); d = np.array([math.cos(a), math.sin(a), 0]); m = int((58 if hi else 7) * (.4 + L / 3)); t = r.uniform(.12, 1, m); P = np.outer(t, d) * L + [0, 0, z] - np.outer(L * (.42 * t - .16 * t ** 3), [0, 0, 1]); side = np.array([-d[1], d[0], 0]); s = r.choice([-1, 1], m); T.append(P); A.append(d * .75 + side * s[:, None] * .8 + [0, 0, -.45] + r.normal(size=(m, 3)) * .22); Lg.append(np.full(m, 1) * (.27 + .12 * (1 - t)) * (1 if hi else 2.1) * (.30 + .70 * min(1, (1 - f) * 3.2)))
    T, A, Lg = map(np.concatenate, (T, A, Lg)); leafcards('needle', T, A, Lg, Lg * (.26 if hi else .42), up=(0, 0, 1))
def bush(x, y, R, h, m, n, l, w, flower=None, nf=0, fs=.05, z=None, seed=0):
    r = np.random.default_rng(int(abs(x * 91 + y * 37)) + seed); z = gz(x, y) if z is None else z; d = rdir(n, -.1, 1); q = r.uniform(.45, 1.0, (n, 1)) ** .5; P = np.array([x, y, z]) + d * q * [R, R, h] * (1 + .22 * noise(d[:, 0] * 3 + x, d[:, 1] * 3 + y))[:, None]; leafcards(m, P, d + rdir(n) * .8, l * r.uniform(.7, 1.2, n), w, up=(0, 0, 1))
    for k in range(6): a = r.uniform(0, 6.28); tube('stem', [(x, y, z - .05), (x + .5 * R * math.cos(a), y + .5 * R * math.sin(a), z + h * .6)], .008, 4, caps=False)
    if flower:
        d = rdir(nf, .1, 1); P = np.array([x, y, z]) + d * [R, R, h] * r.uniform(.96, 1.1, (nf, 1))
        for p in P: e = rdir(14, -.3, 1); leafcards(flower, np.repeat(p[None], 14, 0), e, fs, fs * .7)
def spikes(x0, x1, y0, y1, n, h, mats, z, leaf='leaf', dens=1.0):   # lupins, lavender, salvia
    for k in range(n):
        x, y, hh = rng.uniform(x0, x1), rng.uniform(y0, y1), h * rng.uniform(.75, 1.15); b = np.array([x, y, z]); t = b + [rng.normal() * .04, rng.normal() * .04, hh]; tube(leaf, [b, t], .003, 4, caps=False); m = int(40 * dens); s = rng.uniform(.45, 1, m); a = rng.uniform(0, 6.28, m); rr = .030 * (1.15 - s) + .008; P = b + (t - b) * s[:, None] + np.stack([rr * np.cos(a), rr * np.sin(a), 0 * a], 1); leafcards(mats[k % len(mats)], P, np.stack([np.cos(a), np.sin(a), .5 + 0 * a], 1), .026, .020); d = rdir(12, .1, .9); leafcards(leaf, b + d * [.10, .10, hh * .35], d + [0, 0, .3], .10, .025)
def stones(pts, w=.42):
    for k, (x, y) in enumerate(pts):
        n = 9; a = np.linspace(0, 2 * np.pi, n, endpoint=False); r = w * (1 + .22 * rng.normal(size=n).clip(-1, 1)) ; z = gz(x, y); q = [(x + r[i] * math.cos(a[i]), y + r[i] * .78 * math.sin(a[i])) for i in range(n)]; qi = [(x + (p[0] - x) * .95, y + (p[1] - y) * .95) for p in q]; prism(q, 'z', z - .08, z + .018, 'paving', ends=False); prism(qi, 'z', z - .05, z + .028, 'paving')
def rocks(x, y, s, seed, flat=.6, z=None):
    r = np.random.default_rng(seed); n = 15; u, v = np.meshgrid(np.linspace(0, 2 * np.pi, n), np.linspace(-1.2, 1.5, 9), indexing='ij'); d = np.stack([np.cos(u) * np.cos(v), np.sin(u) * np.cos(v), np.sin(v)], -1); o = r.uniform(0, 40, 3); k = 1 + .55 * noise(d[..., 0] * 1.3 + o[0], d[..., 1] * 1.3 + d[..., 2] + o[1]) + .25 * noise(d[..., 0] * 3 + o[1], d[..., 1] * 3 - d[..., 2] * 2 + o[2]); k[-1] = k[0]; P = d * k[..., None] * s * [1, .8, flat] + [x, y, (gz(x, y) if z is None else z) + s * flat * .25]; grid('granite', P, np.stack([P[..., 0] + P[..., 2], P[..., 1] + P[..., 2] * .5], -1))
TREES = [('pine', 14.2, -4.6, 1.0), ('pine', 16.4, 1.6, 1.12), ('pine', 21.5, -6.5, 1.1), ('pine', 24, 4, 1.2), ('birch', 12.9, 1.9, 1.05), ('birch', 13.2, 8.0, 1.1), ('birch', 11.6, -15.5, 1.1), ('birch', -10.5, -17.5, 1.05), ('birch', -9.0, 13.5, 1.0), ('birch', 16.5, 13.0, 1.15), ('pine', 11.5, 16.5, 1.1), ('spruce', 7.5, 21.5, 1.15), ('pine', 1.0, 24, 1.2), ('spruce', -6.5, 22, 1.0), ('pine', 15.5, -20.5, 1.15), ('spruce', 20.5, -13, 1.2), ('spruce', 22.5, 9.5, 1.15), ('spruce', 25.0, -1.0, 1.1), ('spruce', 8, -25, 1.1), ('pine', 1.5, -27, 1.2), ('spruce', -5, -28, 1.05)]
_r = np.random.default_rng(12)
for k in range(64):
    a = k * 2 * math.pi / 64 + _r.uniform(-.04, .04); R = _r.uniform(31, 47); x, y = 4 + R * math.cos(a), -3 + R * math.sin(a)
    if not (150 < math.degrees(a) % 360 < 205 and R < 60): TREES.append((('spruce', 'pine', 'birch', 'spruce', 'pine')[k % 5], x, y, _r.uniform(.9, 1.35)))   # open towards the west: evening light over the courtyard
for k in range(34): a = math.radians(146 + 64 * (k + _r.uniform(-.3, .3)) / 33); R = _r.uniform(62, 82); TREES.append((('birch', 'pine', 'spruce', 'birch', 'spruce')[k % 5], 4 + R * math.cos(a), -3 + R * math.sin(a), _r.uniform(.5, .72)))   # distant low tree line
def espalje(x0, x1, y, z, HI):
    """Green trellis with a climbing rose on the yellow wall. Own random sequence, so the rest of the garden stays the same."""
    r = np.random.default_rng(17); st = rng.bit_generator.state; z0, z1 = z + .30, z + 2.42
    for u in np.linspace(x0, x1, 7): box((u - .011, u + .011), (y, y + .018), (z0, z1), 'green', b=.002, grain='z')
    for w in np.linspace(z0 + .10, z1 - .06, 9): box((x0 - .04, x1 + .04), (y + .018, y + .034), (w - .011, w + .011), 'green', b=.002)
    tips = []
    for k in range(5):
        a = x0 + .10 + k * (x1 - x0 - .2) / 4; q = curve([(a, y + .07, z), (a + r.normal() * .06, y + .05, z + .7), (a + r.normal() * .16, y + .05, z + 1.4), (a + r.normal() * .22, y + .05, z + 1.75 + .5 * r.random())], 14); tube('stem', q, np.linspace(.013, .005, len(q)), 6, caps=False); tips += list(q[2:])
    tips = np.array(tips); n = 1500 if HI else 420; P = tips[r.integers(0, len(tips), n)] + r.normal(size=(n, 3)) * [.15, .035, .13]; P[:, 1] = np.maximum(P[:, 1], y + .03); leafcards('leafb', P, rdir(n) + [0, .5, -.1], .055 if HI else .085, .038 if HI else .06)
    m = 34 if HI else 20; F = tips[r.integers(0, len(tips), m)] + r.normal(size=(m, 3)) * [.14, .02, .12]; F[:, 1] = y + .09
    for f in F: d = rdir(9) * .6 + [0, .6, .15]; leafcards('petalp', np.repeat(f[None], 9, 0) + d * .012, d, .036, .032)
    rng.bit_generator.state = st
def build(HI=True):
    fro('site')
    with layer('SITE'):
        g = np.unique(np.concatenate([np.linspace(-170, -20, 18), np.linspace(-20, -12, 9), np.linspace(-12, 20, 81 if HI else 65), np.linspace(20, 32, 13), np.linspace(32, 170, 14), [10.73, 10.98, 11.73, 11.98]])); gy = np.unique(np.concatenate([np.linspace(-170, -26, 16), np.linspace(-26, -14, 13), np.linspace(-14, 14, 71 if HI else 57), np.linspace(14, 26, 13), np.linspace(26, 170, 16), [-13.63, -13.88, -14.63, -14.88]])); X, Y = np.meshgrid(g, gy, indexing='ij'); Z, HL = H(X, Y); inn = (X > -2.2) & (X < 3.5) & (Y > -5.5) & (Y < -.3); Z = np.where(inn, np.minimum(Z, -.62), Z); ff = np.maximum(np.hypot((X - 3) / 1.12, Y + 2.5) + 3.2 * noise(X * .22, Y * .22) - 17.5, 0) * ((X > -9) | (Y > 12) | (Y < -14) | (X < -46)); field('grass', X, Y, Z, keep=ff <= .6); field('forest', X, Y, Z + .012 - .05 * (ff <= 0), keep=ff > 0)
        d = .30 if HI else .5
        for cx, cy, rr in ((19, -1, 8.2), (17, -13, 7), (18, 10, 7), (-14, 16, 6.5)):
            xs, ys = np.arange(cx - rr, cx + rr, d), np.arange(cy - rr, cy + rr, d); X, Y = np.meshgrid(xs, ys, indexing='ij'); Z, HL = H(X, Y); n = noise(X * .55, Y * .7) * .9 + noise(X * 1.7 + 5, Y * 1.3) * .32 + noise(X * 4.3, Y * 3.1) * .10; q = Z + (HL - .95) * .55 + n * np.clip(HL, .2, 1.4) * .8; q = np.floor(q * 2.2 + .35 * noise(X * .8, Y * .8)) / 2.2 * .25 + q * .75; field('granite', X, Y, q, keep=q > Z - .12)
        for k, (x, y, s) in enumerate(((10.9, -3.6, .55), (11.6, -2.7, .85), (11.0, -1.0, .38), (12.4, -6.2, .9), (11.9, 4.6, .6), (-6.8, 8.9, .8), (-7.7, 8.0, .45), (13.4, -10.8, .5), (13.0, -9.2, .8), (-8.6, -13, .7), (9.9, 7.2, .4))): rocks(x, y, s, k + 3)
        # courtyard: flagstones, granite edge, steps
        T = -.15; box((-1.6, 3.62), (-5.46, -.62), (-.45, T), 'paving', b=.006, world=True, grain='x')
        for k in range(14): y0 = -5.46 + k * .3457; box((-1.78, -1.6), (y0 + .004, y0 + .342), (-.5, T + .012 + rng.normal() * .003), 'granite', b=.012)
        box((-2.16, -1.80), (-4.3, -1.8), (-.6, -.30), 'granite', b=.015); box((3.18, 3.66), (-3.55, -1.95), (-.4, -.07), 'granite', b=.012);
        box((-1.6, 3.62), (-.62, -.06), (-.6, -.17), 'soil', b=0); box((-1.6, 3.62), (-.68, -.60), (-.5, -.10), 'granite', b=.012)
        spikes(-1.4, 1.0, -.55, -.15, 34, .46, ('petalv',), -.17, 'leaf', .8); spikes(2.3, 3.5, -.55, -.15, 14, .42, ('petalv',), -.17, 'leaf', .8); bush(1.68, -.34, .34, .52, 'leaf', 420, .055, .036, 'petalp', 12, .036, -.17); bush(-.15, -.36, .30, .60, 'leafb', 340, .055, .034, 'petalw', 10, .036, -.17)
        # cafe table, two chairs, bench, pots
        cx, cy = .75, -2.95
        with at(cx, cy, T): lathe('green', [(0, .70), (.37, .70), (.38, .712), (.37, .724), (0, .724)], seg=36); tube('green', [(0, 0, .70), (0, 0, .28)], .018, 10); [tube('green', curve([(0, 0, .34), (.13 * math.cos(q), .13 * math.sin(q), .22), (.28 * math.cos(q), .28 * math.sin(q), .012)], 9), .011, 7) for q in (.5, 2.6, 4.7)]; cup('ceramic', .12, .05, .724); cup('ceramicg', -.14, -.08, .724); herb(.02, .20, .724, .05, .085, 'leafb', 90, .8, .12)
        pinnstol(cx - .16, cy + .66, 170, 'green', T); pinnstol(cx + .14, cy - .68, 8, 'red', T); bench(1.78, 3.18, -5.36, -5.00, .44, 'oak', T); espalje(1.72, 3.24, -5.47, T, HI)
        smalltree(3.18, -4.35, T, 1.95, .42, .23, .40, 'leafd', 1300 if HI else 420, .055 if HI else .09, .016 if HI else .034, stem=.56); pelargon(3.10, -1.55, T, .13, .22, 1.8, 'petalr', 46); pelargon(3.32, -3.80, T, .11, .19, 1.5, 'petalp', 36); herb(1.42, -5.22, T, .14, .24, 'leaf', 260, 1.7, .32); herb(-1.25, -4.9, T, .17, .30, 'leafb', 320, 2.0, .38); pelargon(-1.28, -1.05, T, .13, .22, 1.7, 'petalw', 40)
        # multi-stem serviceberry by the courtyard
        bx, by = -2.9, -.9; z0 = gz(bx, by); tips = []
        for k in range(6): a = k * 1.05; q = curve([(bx + .08 * math.cos(a), by + .08 * math.sin(a), z0 - .05), (bx + .30 * math.cos(a), by + .30 * math.sin(a), z0 + 1.4), (bx + .85 * math.cos(a), by + .85 * math.sin(a), z0 + 3.1)], 12); tube('stem', q, np.linspace(.030, .008, len(q)), 7, caps=False); tips += list(q[len(q) // 2:])
        tips = np.array(tips); n = 5200 if HI else 900; i = rng.integers(0, len(tips), n); P = tips[i] + rng.normal(size=(n, 3)) * [.34, .34, .30]; leafcards('leafb', P, rdir(n) + [0, 0, -.2], .062 if HI else .13, .036 if HI else .085)
        # festoon lights across the courtyard
        for (p, q, sag) in (((.35, -.10, 2.10 + .02), (.9, -5.40, 2.62), .35), ((3.0, -.10, 2.12), (.9, -5.40, 2.62), .35)):
            t = np.linspace(0, 1, 26); c = np.outer(1 - t, p) + np.outer(t, q) - np.outer(sag * 4 * t * (1 - t), [0, 0, 1]); tube('iron', c, .004, 5, caps=False)
            for k in range(2, 25, 2): b = c[k]; cyl('iron', *b[:2], b[2] - .055, b[2], .012, seg=8); ball('glow', b[0], b[1], b[2] - .085, .024, 1.2, 10, 6); LAMPS.append((b[0], b[1], b[2] - .085, .024, 'gard')) if k % 4 == 0 else None
        # entrance side: beds, lilac, stepping stones
        for x0, x1 in ((.0, 2.82), (6.18, 8.9)):
            box((x0, x1), (5.62, 6.32), (-.7, G0 + .05), 'soil', b=0); [rocks(x0 + (x1 - x0) * (k + .5) / 9, 6.38, .13, k + int(x0 * 7), .8) for k in range(9)]
        zb = G0 + .05; spikes(.2, 1.4, 5.75, 6.2, 16, .85, ('petalv', 'petalp', 'petalv'), zb, 'leafb', 1.5); bush(2.35, 6.0, .42, .62, 'leaf', 560, .075, .040, 'petalp', 12, .062, zb); bush(1.72, 6.05, .30, .50, 'leaf', 360, .07, .038, 'petalw', 9, .058, zb); spikes(6.32, 8.8, 5.75, 6.2, 34, .52, ('petalv',), zb, 'leaf', .9); bush(6.64, 6.0, .32, .56, 'leaf', 420, .07, .04, 'petalw', 10, .055, zb); bush(8.35, 5.98, .36, .60, 'leafb', 420, .07, .04, 'petalp', 9, .05, zb)
        for x, y, R, h, c in ((-1.4, 6.4, 1.15, 2.5, 'petalv'), (10.3, 6.0, 1.0, 2.2, 'petalw'), (-2.3, 4.6, .9, 1.9, 'petalv')): bush(x, y, R, h, 'leaf', 3600 if HI else 800, .085 if HI else .16, .060 if HI else .12, c, 46 if HI else 22, .085)
        pelargon(3.60, 8.62, gz(3.60, 8.62), .14, .24, 1.9, 'petalr', 44); pelargon(5.40, 8.62, gz(5.40, 8.62), .14, .24, 1.9, 'petalr', 44)
        stones([(4.40, 9.98), (4.12, 10.56), (3.74, 11.08), (3.28, 11.56), (2.78, 12.0), (2.2, 12.5), (1.55, 12.95)]); stones([(-2.55, -3.05), (-3.25, -3.0), (-3.95, -2.85), (-4.65, -2.6), (-5.3, -2.25), (-5.95, -1.8)], .36)
        fro('site2_' + str(int(HI)))
        for x0, x1, yb in ((2.4, 9.6, -14.24),): [bush(x0 + (x1 - x0) * k / 6, yb + .03 * (k % 2), .42, .55, ('leaf', 'leafb')[k % 2], 420, .07, .038, ('petalw', 'petalp', None)[k % 3], 8, .05) for k in range(7)]
        for k in range(5): bush(12.5 + .1 * (k % 2), -12.6 + 1.25 * k, .5, .7, ('leafd', 'leafb')[k % 2], 420, .09, .036, None, 0)
        for k in range(8): bush(10.4 + 1.1 * math.cos(k * 2.1), -4.6 + .62 * k, .30, .42, ('leafb', 'leaf')[k % 2], 180, .13, .030, None, 0)   # ferns by the rocks
        st = rng.bit_generator.state; rng.bit_generator.state = np.random.PCG64(77).state; stodmur(HI)
        for x0, x1, y0, y1 in ((2.8, 9.6, -14.48, -14.02), (11.12, 11.55, -13.2, -11.4)): spikes(x0, x1, y0, y1, 22, .40, ('petalv',), TERR, 'leaf', .8)
        for x, y, R, h, f in ((10.3, -14.25, .34, .46, 'petalw'), (11.1, -14.2, .36, .40, None), (11.33, -10.7, .30, .36, 'petalp')): bush(x, y, R, h, 'leaf', 380, .06, .036, f, 9, .05)
        rng.bit_generator.state = st
        # exterior lamps at the doors
        for x, y, sg in ((5.36, 7.735, 1), (3.62 - .0, -5.47, 1)): tube('iron', [(x, y, 1.78), (x, y + .10 * sg, 1.80), (x, y + .12 * sg, 1.74)], .008, 6); box((x - .055, x + .055), (y + .065, y + .175), (1.50, 1.70), 'glass', b=0); box((x - .065, x + .065), (y + .055, y + .185), (1.70, 1.73), 'iron'); box((x - .06, x + .06), (y + .06, y + .18), (1.485, 1.50), 'iron'); [box((x + a - .005, x + a + .005), (y + .12 + b - .005, y + .12 + b + .005), (1.5, 1.7), 'iron', b=0) for a in (-.055, .055) for b in (-.055, .055)]; ball('glow', x, y + .12, 1.58, .022, 1.4, 8, 6); LAMPS.append((x, y + .12, 1.58, .03, 'ute'))
    def under():
        n = 1500 if HI else 130; P = np.stack([rng.uniform(-1.5, 1.5, n), rng.uniform(-1.5, 1.5, n), np.zeros(n)], 1); hh = np.clip(.32 + .5 * noise(P[:, 0] * 1.4, P[:, 1] * 1.4), .05, .6); P[:, 2] = rng.uniform(0, 1, n) * hh; s = 1 if HI else 2.6; i = rng.random(n) < .6; leafcards('leafd', P[i], rdir(i.sum(), 0, 1), .075 * s, .042 * s, up=(0, 0, 1)); leafcards('leaf', P[~i], rdir((~i).sum(), .2, 1), .13 * s, .022 * s)
    q = np.random.default_rng(8); XF = []
    for k in range(420 if HI else 130):
        a, R = q.uniform(0, 6.283), q.uniform(17, 34); x, y = 3 + 1.1 * R * math.cos(a), -2.5 + R * math.sin(a)
        if x < -9 and -14 < y < 12 or H(x, y)[1] > .7: continue
        XF.append(place(x, y, gz(x, y) - .03, q.uniform(0, 6.28), q.uniform(.7, 1.25)))
    INST['UNDER.p'] = (proto(under), XF); fn = dict(birch=birch, pine=pine, spruce=spruce)
    for kind in fn:
        for v in (0, 1): INST[f'TREE.{kind}{v}'] = (proto(lambda: fn[kind](40 + v * 11 + len(kind), HI)), [place(x, y, gz(x, y) - .1, i * 1.7, s * .93, s) for i, (k, x, y, s) in enumerate(TREES) if k == kind and i % 2 == v])
    if HI:   # grass blades for the stills
        def patch():
            n = 1500; P = np.stack([rng.uniform(-.55, .55, n), rng.uniform(-.55, .55, n), np.zeros(n)], 1); d = rdir(n, .55, 1); i = rng.random(n) < .8; leafcards('grassb', P[i], d[i], rng.uniform(.04, .095, i.sum()), .0045, fold=.1); leafcards('leafy', P[~i], d[~i], rng.uniform(.05, .11, (~i).sum()), .004, fold=.1)
        XF = []
        for x in np.arange(-11, 13, .95):
            for y in np.arange(-17, 16, .95):
                if (-2.4 < x < 9.9 and -13.2 < y < 6.6) and not (x < -2.2) and not (y > -.2 and x < -.6 or y < -6 and x < .2): continue
                h, hl = H(x, y)
                if hl > .5 or min(math.hypot(x - a, y - b) for a, b in ((4.5, 8.2), (4.36, 9.45), (3.9, 10.5), (3.3, 11.42), (2.2, 12.5), (-3.2, -3.0), (-4.6, -2.6), (-5.9, -1.8))) < .62: continue
                e = .3; T_ = place(x, y, float(h), rng.integers(4) * math.pi / 2); T_[2, 0] = (gz(x + e, y) - gz(x - e, y)) / (2 * e) * T_[0, 0] + (gz(x, y + e) - gz(x, y - e)) / (2 * e) * T_[1, 0]; T_[2, 1] = (gz(x + e, y) - gz(x - e, y)) / (2 * e) * T_[0, 1] + (gz(x, y + e) - gz(x, y - e)) / (2 * e) * T_[1, 1]; (2.0 < x < 7.0 and 6.6 <= y < 8.4 or 3.2 < x < 5.8 and y < 10.0 and y > 6) or XF.append(T_)
        INST['GRASS.p'] = (proto(patch), XF)
if __name__ == '__main__':
    import sys
    for hi in (True, False):
        BUCKETS.clear(); INST.clear(); build(hi); a = sum(len(b.arrays()[3]) for b in BUCKETS.values()); print('HI' if hi else 'web', 'site', a); [print(' ', k, sum(len(b.arrays()[3]) for b in p.values()), 'x', len(x)) for k, (p, x) in INST.items()]
