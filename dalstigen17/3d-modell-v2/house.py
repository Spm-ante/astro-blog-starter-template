# Architecture of Dalstigen 17, alternative 2 (5.5 m between the houses, three bedrooms). Dimensions follow sheets 1, 1B and 2.
from lib import *
T40, T32, T15, T35 = (math.tan(math.radians(a)) for a in (40, 32, 15, 35))
WT = 0.17                                                                    # existing house wall
NX0, NX1, NYA, NYB = 0.8, 9.4, -12.3, -5.5; IX0, IX1, IYA, IYB = 1.1, 9.1, -12.0, -5.8; RY = -8.9; FL2 = 2.88; NW = 0.3; HW = 5.00   # HW: top of the new outer walls, 0.3 m lower than sheet 1B for the 6.0 m building height
XC, LOFT = 7.70, 5.20   # west edge of the stair opening upstairs, underside of the loft and the passage ceiling
W = 5.5; GM = -W / 2; GZ0 = 2.42; GZR = GZ0 + W / 2 * T15
VST = (GM + 2.66, GM + 1.605, GM + 0.55, GM - 0.55, GM - 1.605, GM - 2.66); VSX = (3.7, 4.72, 7.78, 8.7)   # winter garden: posts 90 x 90 in the glass gables, 1010 clear in the middle bay; own posts along the old house
FX0, FX1, FY = 2.9, 6.1, 7.7; FM = 4.5; FZW, FO = 2.56, 1.84; FZR = FZW + 1.6 * T35; FWIN = [(5.95, 7.05, 1.0, 2.0)]   # entrance hall: outer walls, middle, roof over the wall, half width of the roof, ridge
LH = 2.44; LX0, LX1, LY0, LY1 = 2.98, 3.68, 3.02, 4.34                        # loft floor and the opening for the loft stair
def ru(y): return 6.925 - abs(y - RY) * T32                                   # underside of the open ceiling
TFX, TFY, TFB, TFL = (2.6, 6.35), -7.27, 0.55, 1.18; TFD = (HW + 0.33 + 3.4 * T32 - 0.03 - 6.925) * math.cos(math.radians(32)); TFK = (-8.00 + 0.03, -6.852 + 0.03)   # roof windows in the north slope: centres, frame width and length (fits between rafters at 600), depth from roof deck to ceiling, hole in the ceiling
OLD_S = [(1.26, 2.14, 0.85, 2.0), (4.9, 7.6, -0.3, 2.05)]; OLD_N = [(2.04, 2.76, 1.2, 1.8), (4.08, 4.98, -0.3, 2.05), (6.26, 7.46, 1.0, 2.0)]; OLD_E = [(1.61, 2.61, 0.85, 2.0), (2.72, 3.78, 0.85, 2.0)]
OPN = [(6.0, 7.0, -0.1, 2.1), (2.0, 3.2, 3.63, 4.73), (5.6, 7.1, 3.63, 4.73)]
OPS = [(2.3, 4.3, 0.5, 2.2), (7.5, 8.1, 1.1, 2.1), (2.5, 3.7, 3.63, 4.73)]
OPW = [(-11.2, -10.0, 0.7, 2.2), (-7.8, -6.6, 0.7, 2.2), (-11.15, -10.05, 3.63, 4.93), (-7.75, -6.65, 3.63, 4.93)]
OPE = [(-11.25, -10.65, 1.1, 2.1), (-11.25, -10.65, 3.98, 4.98), (-8.5, -7.5, 1.6, 3.5)]

# ---------------- joinery ----------------
def grow(ops, w): return [(a - w, b + w, c - w, d + w) for a, b, c, d in ops]
def battens(axis, c, sg, a, b, z0, z1, ops, m, step=0.19, w=0.042, t=0.022, top=None, start=0.10):
    n = max(1, round((b - a - 2 * start) / step)); us = np.linspace(a + start, b - start, n + 1); ops = grow(ops, 0.112)
    for u in us:
        zt = z1 if top is None else top(u)
        for u0, u1, za, zb in cells(u - w / 2, u + w / 2, z0, zt, [o for o in ops if o[0] < u + w / 2 and o[1] > u - w / 2 and not (o[0] > u - w / 2 or o[1] < u + w / 2)]):
            if zb - za > 0.03: pbox(axis, (u0, u1), (c, c + sg * t), (za, zb), m, b=0.004, grain='z')
def window(axis, c, sg, th, u0, u1, z0, z1, sash='green', trim='trimw', inner='trimw', lining='pine', nsash=2, bars=1, door=False, casing=True, shared=(0, 0), inre=None):
    def p(ua, ub, t0, t1, za, zb, m, **k): pbox(axis, (ua, ub), (c - sg * t0, c - sg * t1), (za, zb), m, **k)
    cw = 0.105; wl, wr = (0.055 if shared[0] else cw), (0.055 if shared[1] else cw); el, er = (0 if shared[0] else 1), (0 if shared[1] else 1)
    for ua, ub in ((u0 - wl, u0), (u1, u1 + wr)): p(ua, ub, -0.030, 0, z0 - (0 if door else cw), z1, trim)
    p(u0 - wl - 0.015 * el, u1 + wr + 0.015 * er, -0.034, 0, z1, z1 + cw + 0.01, trim); p(u0 - wl - 0.03 * el, u1 + wr + 0.03 * er, -0.055, 0, z1 + cw + 0.01, z1 + cw + 0.03, trim)
    if not door: p(u0, u1, -0.030, 0, z0 - cw, z0, trim); p(u0 - 0.03 * el, u1 + 0.03 * er, -0.062, 0.05, z0 - 0.004, z0 + 0.012, trim)
    f = 0.042; t0, t1 = 0.03, min(0.145, th - 0.02)
    p(u0, u0 + f, t0, t1, z0, z1, sash); p(u1 - f, u1, t0, t1, z0, z1, sash); p(u0 + f, u1 - f, t0, t1, z1 - f, z1, sash); p(u0 + f, u1 - f, t0, t1, z0, z0 + (0.02 if door else f), 'oak' if door else sash)
    a0, a1, b0, b1 = u0 + f + 0.003, u1 - f - 0.003, z0 + (0.025 if door else f + 0.003), z1 - f - 0.003; sw = (a1 - a0) / nsash; st = 0.095 if door else 0.052; br = 0.20 if door else 0.06; s0, s1 = 0.042, 0.092
    for k in range(nsash):
        q0, q1 = a0 + k * sw + 0.0015, a0 + (k + 1) * sw - 0.0015
        p(q0, q0 + st, s0, s1, b0, b1, sash); p(q1 - st, q1, s0, s1, b0, b1, sash); p(q0 + st, q1 - st, s0, s1, b1 - st, b1, sash); p(q0 + st, q1 - st, s0, s1, b0, b0 + br, sash)
        g0, g1, h0, h1 = q0 + st, q1 - st, b0 + br, b1 - st; p(g0 - 0.005, g1 + 0.005, 0.064, 0.070, h0 - 0.005, h1 + 0.005, 'glass', b=0)
        for j in range(bars): zz = h0 + (h1 - h0) * (j + 1) / (bars + 1); p(g0, g1, 0.050, 0.086, zz - 0.011, zz + 0.011, sash)
        if door or nsash > 1:
            hu = (q1 - st / 2) if k == 0 else (q0 + st / 2)
            if not door and k == 0: p(hu - 0.008, hu + 0.008, s1, s1 + 0.012, b0 + 0.25, b0 + 0.33, 'brass')
            if door and k == nsash - 1: p(hu - 0.018, hu + 0.018, s1, s1 + 0.008, 0.92, 1.14, 'brass'); p(hu - 0.012, hu + 0.10, s1 + 0.035, s1 + 0.052, 1.03, 1.05, 'brass', b=0.005); p(hu - 0.009, hu + 0.009, s1, s1 + 0.045, 1.03, 1.05, 'brass')
    if casing:
        if th - t1 > 0.03:
            l = 0.018; p(u0, u0 + l, t1, th, z0, z1, lining, grain='z'); p(u1 - l, u1, t1, th, z0, z1, lining, grain='z'); p(u0, u1, t1, th, z1 - l, z1, lining)
        if not door: p(u0 - 0.05 * el, u1 + 0.05 * er, t1, th + 0.055, z0 - 0.004, z0 + 0.024, lining if lining != 'lime' else inner, b=0.006)
        iw = 0.085; il, ir = (0.055 if shared[0] else iw), (0.055 if shared[1] else iw); er_ = er; il, ir, er = (il, inre, 0) if inre else (il, ir, er)
        for ua, ub in ((u0 - il, u0 + 0.006), (u1 - 0.006, u1 + ir)): p(ua, ub, th, th + 0.018, (z0 if door else z0 + 0.024), z1 - 0.006, inner)
        p(u0 - il - 0.012 * el, u1 + ir + 0.012 * er, th, th + 0.022, z1 - 0.006, z1 + iw + 0.01, inner)
        if not door: p(u0 - il, u1 + ir, th, th + 0.018, z0 - 0.075, z0 - 0.004, inner)
def leaf(w, h, m, th=0.04, rows=((0.10, 0.36), (0.42, 0.90)), cols=2, handle=1, hm='brass', glazed=False):
    """Panelled door leaf in local coordinates: x 0..w, y -th/2..th/2, z 0..h; rows as fractions of the height."""
    st = 0.105; y = (-th / 2, th / 2); box((0, st), y, (0, h), m); box((w - st, w), y, (0, h), m); zs = [0.0] + [v * h for r in rows for v in r] + [h]
    for k in range(0, len(zs), 2): box((st, w - st), y, (zs[k], zs[k + 1]), m)
    cs = np.linspace(st, w - st, cols + 1)
    for (r0, r1) in rows:
        for k in range(cols):
            x0, x1 = cs[k] + (0.045 if k else 0), cs[k + 1] - (0.045 if k < cols - 1 else 0)
            if k: box((cs[k] - 0.045, cs[k] + 0.045), y, (r0 * h, r1 * h), m)
            if glazed and r0 > 0.4: box((x0, x1), (-0.003, 0.003), (r0 * h, r1 * h), 'glass', b=0); continue
            box((x0 - 0.005, x1 + 0.005), (-th / 2 + 0.013, th / 2 - 0.013), (r0 * h - 0.005, r1 * h + 0.005), m); box((x0 + 0.03, x1 - 0.03), (-th / 2 + 0.005, th / 2 - 0.005), (r0 * h + 0.03, r1 * h - 0.03), m, b=0.008)
    if handle:
        hx = w - 0.055
        for sg in (-1, 1):
            f = sg * th / 2; box((hx - 0.02, hx + 0.02), (f, f + sg * 0.005), (0.93, 1.13), hm); tube(hm, [(hx, f, 1.05), (hx, f + sg * 0.05, 1.05)], 0.008); tube(hm, [(hx + 0.008, f + sg * 0.05, 1.05), (hx - 0.11, f + sg * 0.05, 1.05)], 0.009)
def door(axis, d0, d1, u0, u1, h, m, trim='trimw', z0=0.0, hinge=0, ang=0, swing=1, casing=(1, 1), slide=None, **k):
    """Interior door in a wall between depth d0 and d1. hinge 0 = at u0, 1 = at u1; swing +1 opens towards +depth."""
    f, l = 0.075, 0.022; dm = (d0 + d1) / 2; pb = lambda u, d, z, mm=trim, **kk: pbox(axis, u, d, z, mm, **kk); w = u1 - u0 - 2 * l - 0.006
    pb((u0, u0 + l), (d0, d1), (z0, z0 + h)); pb((u1 - l, u1), (d0, d1), (z0, z0 + h)); pb((u0, u1), (d0, d1), (z0 + h - l, z0 + h)); pb((u0 + l, u1 - l), (d0, d1), (z0, z0 + 0.012), 'oak')
    for on, (a, s) in zip(casing, ((d0, -1), (d1, 1))):
        if on: pb((u0 - f, u0 + 0.006), (a, a + s * 0.018), (z0, z0 + h)); pb((u1 - 0.006, u1 + f), (a, a + s * 0.018), (z0, z0 + h)); pb((u0 - f - 0.012, u1 + f + 0.012), (a, a + s * 0.022), (z0 + h, z0 + h + f + 0.015))
    hu = (u0 + l + 0.003) if hinge == 0 else (u1 - l - 0.003); hd = (d1 - 0.02) if swing > 0 else (d0 + 0.02); a = ang * swing * (1 if hinge == 0 else -1)
    if slide is not None:   # sliding leaf on a rail outside the wall, slide = its left end
        with at(slide, d1 + 0.052, z0 + 0.016): leaf(w + 0.06, h - 0.012, m, **k)
        pb((min(slide, u0) - 0.03, u1 + 0.10), (d1 + 0.030, d1 + 0.040), (z0 + h + 0.055, z0 + h + 0.090), 'iron')
        for u in (slide + 0.12, slide + w - 0.06): pb((u - 0.012, u + 0.012), (d1 + 0.040, d1 + 0.080), (z0 + h - 0.06, z0 + h + 0.115), 'iron')
        return
    if axis == 'x':
        with at(hu, hd, z0 + 0.016, rz=(a if hinge == 0 else 180 + a)): leaf(w, h - l - 0.022, m, **k)
    else:
        with at(hd, hu, z0 + 0.016, rz=((90 - a) if hinge == 0 else (270 - a))): leaf(w, h - l - 0.022, m, **k)
def wainscot(axis, c, sg, a, b, z0, h, m, ops=(), cap=True, base=True, tex=None):
    ops = [(o[0] - 0.085, o[1] + 0.085, o[2] - 0.08, o[3]) for o in ops]
    for u0, u1, za, zb in cells(a, b, z0, z0 + h, ops): pbox(axis, (u0, u1), (c, c + sg * 0.014), (za, zb), m + '_parl', b=0, grain='z', world=True)
    full = lambda zz: [o for o in ops if o[2] < zz < o[3]]
    if base:
        for u0, u1, _, _ in cells(a, b, z0 + 0.05, z0 + 0.06, full(z0 + 0.055)): pbox(axis, (u0, u1), (c, c + sg * 0.030), (z0, z0 + 0.115), m, b=0.006); pbox(axis, (u0, u1), (c, c + sg * 0.022), (z0 + 0.115, z0 + 0.135), m, b=0.006)
    if cap:
        zt = z0 + h
        for u0, u1, _, _ in cells(a, b, zt - 0.01, zt, full(zt - 0.005)): pbox(axis, (u0, u1), (c, c + sg * 0.040), (zt - 0.012, zt + 0.012), m, b=0.006); pbox(axis, (u0, u1), (c, c + sg * 0.024), (zt - 0.05, zt - 0.012), m, b=0.005)
def skirting(axis, c, sg, a, b, z0, m, ops=(), h=0.12):
    for u0, u1, _, _ in cells(a, b, z0 + 0.05, z0 + 0.06, [(o[0] - 0.08, o[1] + 0.08, o[2], o[3]) for o in ops if o[2] < z0 + 0.05]): pbox(axis, (u0, u1), (c, c + sg * 0.018), (z0, z0 + h), m, b=0.005)
def plan(xr, yr, z, m, holes=(), grain='x', b=0.0):   # horizontal slab with rectangular holes (x0,x1,y0,y1)
    for x0, x1, y0, y1 in cells(xr[0], xr[1], yr[0], yr[1], [(h[0], h[1], h[2], h[3]) for h in holes]): box((x0, x1), (y0, y1), z, m, b, grain, True)

# ---------------- roofs ----------------
def tilesheet(x0, x1, e, r, m, cl=0.335, tw=0.205, hal=()):   # hal: (x0,x1,s0,s1) in the roof plane, tiles that touch it are left out
    e, r = np.array(e, float), np.array(r, float); L = np.linalg.norm(r - e); d = (r - e) / L; n = np.array([-d[1], d[0]]); n = n if n[1] > 0 else -n; nt = max(1, round((x1 - x0) / tw)); w = (x1 - x0) / nt; nc = max(1, math.ceil(L / cl)); cl = L / nc; K = 7
    u = np.linspace(0, 1, K); hp = 0.040 * (0.5 - 0.5 * np.cos(2 * math.pi * u)) ** 1.25; dh = np.gradient(hp, u * w)
    for c in range(nc):
        kv = np.array([not any(x0 + (k + 1) * w > a and x0 + k * w < b and (c + 1) * cl > s_ and c * cl < t_ for a, b, s_, t_ in hal) for k in range(nt)]); q_ = lambda M: M[kv]; ka = int(kv.sum())
        s0, s1 = c * cl - 0.02, (c + 1) * cl + 0.01; j = rng.normal(size=(nt, 1)) * 0.0018; X = x0 + (np.arange(nt)[:, None] + u[None]) * w; H0, H1 = hp[None] + 0.040 + j, hp[None] + 0.010 + j
        P = lambda s, H: np.stack([X, e[0] + d[0] * s + n[0] * H, e[1] + d[1] * s + n[1] * H], -1); A, B, C = P(s0, H0), P(min(s1, L), H1), P(s0, H0 - 0.034)
        nn = np.stack([-np.broadcast_to(dh, X.shape), np.full(X.shape, n[0]), np.full(X.shape, n[1])], -1); o = rng.random((nt, 1, 2)) * 3; Uv = lambda s: np.stack([X, np.full(X.shape, s)], -1) + o
        V = np.concatenate([A, B], 1); N = np.concatenate([nn, nn], 1); U = np.concatenate([Uv(0), Uv(cl)], 1); q = np.array([(k, k + 1, K + k + 1, K + k) for k in range(K - 1)]); flip = (d[0] < 0); q = q[:, ::-1] if flip else q
        emit(m, q_(V).reshape(-1, 3), q_(N).reshape(-1, 3), q_(U).reshape(-1, 2), (q[None] + np.arange(ka)[:, None, None] * 2 * K).reshape(-1, 4))
        V = np.concatenate([C, A], 1); N = np.broadcast_to(np.array([0, -d[0], -d[1]]), V.shape); U = np.concatenate([Uv(0), Uv(0.03)], 1); emit(m, q_(V).reshape(-1, 3), q_(N).reshape(-1, 3), q_(U).reshape(-1, 2), (q[None] + np.arange(ka)[:, None, None] * 2 * K).reshape(-1, 4))
def ridge(x0, x1, y, z, m):
    n = round((x1 - x0) / 0.36); w = (x1 - x0) / n
    for k in range(n):
        a = np.linspace(-0.2, math.pi + 0.2, 11); V = []; N = []
        for xx, rr in ((x0 + k * w - 0.02, 0.105), (x0 + (k + 1) * w, 0.092)): V.append(np.stack([np.full_like(a, xx), y + rr * np.cos(a), z + rr * np.sin(a) * 0.9], -1)); N.append(np.stack([0 * a, np.cos(a), np.sin(a)], -1))
        U = np.stack([np.stack([a * 0.1, 0 * a + j * w], -1) for j in (0, 1)]) + rng.random(2) * 3; grid(m, np.stack(V), U, np.stack(N), flip=True) if False else _tube_like(m, np.stack(V), U, np.stack(N))
def _tube_like(m, V, U, N):
    from lib import _tube; _tube(m, V, U, N)
def barge(x, ya, yb, zw, tan, os, on, m, h=0.21, up=0.055, t=0.028, sides='sn'):
    yc = (ya + yb) / 2; zr = zw + (yc - ya) * tan
    for s, ye in (('s', ya - os), ('n', yb + on)):
        if s not in sides: continue
        ze = zr - abs(ye - yc) * tan; prism([(ye, ze + up), (yc, zr + up), (yc, zr + up - h), (ye, ze + up - h)], 'x', x, x + t, m, grain='y'); prism([(ye, ze + up + 0.022), (yc, zr + up + 0.022), (yc, zr + up), (ye, ze + up)], 'x', x - 0.045, x + t + 0.045, m, grain='y')
def gutter(x0, x1, y, z, m='zinc', r=0.055):
    a = np.linspace(math.pi, 2 * math.pi, 9); V = np.stack([np.stack([np.full_like(a, xx), y + r * np.cos(a), z + r * np.sin(a)], -1) for xx in (x0, x1)]); N = np.stack([np.stack([0 * a, np.cos(a), np.sin(a)], -1)] * 2); U = np.stack([np.stack([np.full_like(a, xx), a * r], -1) for xx in (x0, x1)])
    from lib import _tube; _tube(m, V, U, N); _tube(m, V, U, -N); tube(m, [(x0, y + r, z), (x1, y + r, z)], 0.006, 6); tube(m, [(x0, y - r, z), (x1, y - r, z)], 0.006, 6)

# ================= existing house =================
def old_house():
    wn = dict(sash='white', trim='white', inner='sage', lining='sage', bars=2)
    with layer('S_old'):
        for ax, a, b, t, ops in (('x', 0, 8.9, (0, WT - 0.02), OLD_S), ('x', 0, 8.9, (5.5 - WT + 0.02, 5.5), OLD_N), ('y', WT, 5.5 - WT, (0, WT - 0.02), []), ('y', WT, 5.5 - WT, (8.9 - WT + 0.02, 8.9), OLD_E)): wall(ax, a, b, t, -0.25, 2.24, 'extold', ops, 'z')
        lu = [(2.75 - .42, 2.24), (2.75 - .42, 2.95)] + arcp(2.75, 2.95, .42, 180, 0, 17)[1:-1] + [(2.75 + .42, 2.95), (2.75 + .42, 2.24)]   # gables with a real half-round window
        for xa, xi in ((0, WT - 0.02), (8.9 - WT + 0.02, 8.9 - WT)):
            prism([(0, 2.24)] + lu + [(5.5, 2.24), (5.5, 2.31), (2.75, 4.60), (0, 2.31)], 'x', xa, xa + WT - 0.02, 'extold', grain='z'); box((xa, xa + WT - 0.02), (2.33, 3.17), (2.24, 2.95), 'extold', b=0, grain='z', world=True)
            li = [(2.33, LH), (2.33, 2.95)] + lu[2:-2] + [(3.17, 2.95), (3.17, LH)]; prism([(0.20, LH)] + li + [(5.30, LH), (2.75, 4.57)], 'x', xi, xi + 0.02, 'lime'); box((xi, xi + 0.02), (2.33, 3.17), (LH, 2.95), 'lime', b=0, world=True)
        gt = lambda u: 2.20 + (2.75 - abs(u - 2.75)) * T40; lun = (2.2, 3.3, 2.86, 3.5)
        battens('y', 0, -1, 0, 5.5, -0.24, 0, [lun], 'extold', top=gt); battens('y', 8.9, 1, 0, 5.5, -0.24, 0, OLD_E + [lun], 'extold', top=gt)
        battens('x', 0, -1, 0, 3.66, -0.24, 2.2, OLD_S, 'extold'); battens('x', 0, -1, 3.74, 8.9, 0.02, 2.2, OLD_S, 'extold'); battens('x', 5.5, 1, 0, FX0 - 0.02, -0.24, 2.2, OLD_N, 'extold'); battens('x', 5.5, 1, FX1 + 0.02, 8.9, -0.24, 2.2, OLD_N, 'extold')
        for x, y, sx, sy in ((0, 0, -1, -1), (0, 5.5, -1, 1), (8.9, 0, 1, -1), (8.9, 5.5, 1, 1)):
            box((x, x + sx * 0.03), (y + sy * 0.03, y - sy * 0.10), (-0.26, 2.22), 'white', grain='z'); box((x + sx * 0.03, x - sx * 0.10), (y, y + sy * 0.03), (-0.26, 2.22), 'white', grain='z')
        for a, b in (((-0.02, 8.92), (-0.028, 0)), ((-0.02, FX0), (5.5, 5.528)), ((FX1, 8.92), (5.5, 5.528)), ((-0.028, 0), (0, 5.5)), ((8.9, 8.928), (0, 5.5))): box(a, b, (-0.27, -0.235), 'white')
        for px in (0.3, 3.0, 5.9, 8.6):
            for py in (0.25, 2.75, 5.25): box((px - 0.17, px + 0.17), (py - 0.17, py + 0.17), (-1.6, -0.25), 'concrete', b=0.02)
        box((0.02, 8.88), (0.02, 5.48), (-0.25, -0.03), 'poche', b=0)
        # inner lining, floor, ceiling
        lin = lambda ops: ops
        wall('x', WT, 8.9 - WT, (WT - 0.02, WT), 0, 2.3, 'lime', OLD_S, 'x'); wall('x', WT, 8.9 - WT, (5.5 - WT, 5.5 - WT + 0.02), 0, 2.3, 'lime', OLD_N, 'x'); wall('y', WT, 5.5 - WT, (8.9 - WT, 8.9 - WT + 0.02), 0, 2.3, 'lime', OLD_E, 'y'); wall('y', WT, 5.5 - WT, (WT - 0.02, WT), 0, 2.3, 'lime', [], 'y')
        plan((WT, 8.9 - WT), (WT, 5.5 - WT), (-0.03, 0), 'floor', grain='x'); plan((WT, 8.9 - WT), (WT, 5.5 - WT), (2.30, 2.42), 'ceil', [(LX0, LX1, LY0, LY1)], grain='x')
        for y0, xa in ((1.05, 2.98), (2.05, 2.98), (3.05, LX1 + 0.09), (4.4, 2.98)): box((xa, 8.72), (y0 - 0.045, y0 + 0.045), (2.20, 2.30), 'ceilp', b=0.006)
        box((LX1, LX1 + 0.09), (2.095, 4.355), (2.20, 2.30), 'ceilp', b=0.006); box((LX0, LX1), (LY0 - 0.09, LY0), (2.20, 2.30), 'ceilp', b=0.006)   # trimmer and header round the stair opening
        d1, d2 = (2.22, 3.0, 0, 2.0), (4.45, 5.23, 0, 2.0); wall('y', WT, 5.5 - WT, (2.88, 2.98), 0, 2.3, 'lime', [d1, d2], 'y'); box((WT, 2.88), (3.34, 3.44), (0, 2.3), 'lime', b=0)
        door('y', 2.88, 2.98, 2.22, 3.0, 2.0, 'sage', 'sage', hinge=1); door('y', 2.88, 2.98, 4.45, 5.23, 2.0, 'sage', 'sage', hinge=0)
        # wainscot in the open kitchen
        wainscot('y', 8.9 - WT, -1, WT, 4.71, 0, 0.98, 'sage', OLD_E); wainscot('x', WT, 1, 2.98, 8.72, 0, 0.98, 'sage', [(4.9, 7.6, 0, 2.05)]); wainscot('y', 2.98, 1, WT, 4.36, 0, 0.98, 'sage', [d1]); wainscot('x', 5.5 - WT, -1, 2.98, 5.36, 0, 0.98, 'sage', [(4.08, 4.98, 0, 2.05)])
        window('x', 0, -1, WT, 1.26, 2.14, 0.85, 2.0, **wn); window('x', 5.5, 1, WT, 2.04, 2.76, 1.2, 1.8, sash='white', trim='white', inner='sage', lining='sage', bars=1); window('x', 5.5, 1, WT, *OLD_N[2], inre=0.055, **wn)
        for k, (u0, u1, z0, z1) in enumerate(OLD_E): window('y', 8.9, 1, WT, u0, u1, z0, z1, shared=(k, 1 - k), **wn)
        # sliding glass partition to the winter garden
        c = 0.02
        for px in (4.9, 6.19, 7.54): box((px, px + 0.06), (c, 0.15), (0, 2.05), 'green', b=0.004)
        box((4.9, 7.6), (c, 0.15), (1.985, 2.05), 'green', b=0.004); box((4.9, 7.6), (c, 0.15), (-0.02, 0.012), 'greyalu', b=0.002)
        for x0, x1, y in ((4.96, 6.25, 0.055), (4.99, 6.28, 0.105)):       # both leaves parked open to the left
            for a, b in (((x0, x0 + 0.055), (0.015, 1.985)), ((x1 - 0.055, x1), (0.015, 1.985)), ((x0, x1), (0.015, 0.085)), ((x0, x1), (1.92, 1.985))): box(a, (y - 0.02, y + 0.02), b, 'green', b=0.004)
            box((x0 + 0.05, x1 - 0.05), (y - 0.004, y + 0.004), (0.08, 1.925), 'glass', b=0)
        box((6.17, 6.185), (0.125, 0.150), (0.85, 1.25), 'brass')
        for ua, ub in ((4.82, 4.905), (7.595, 7.68)): box((ua, ub), (WT, WT + 0.02), (0, 2.05), 'sage')
        box((4.80, 7.70), (WT, WT + 0.024), (2.05, 2.15), 'sage')
        for ua, ub in ((4.80, 4.905), (7.595, 7.70)): box((ua, ub), (-0.03, 0.0), (0, 2.05), 'white', grain='z')
        box((4.78, 7.72), (-0.034, 0.0), (2.05, 2.17), 'white')
        # entrance double door with transom (north)
        for a, b in (((4.08, 4.13), (0, 2.05)), ((4.93, 4.98), (0, 2.05))): box(a, (5.36, 5.48), b, 'white')
        box((4.08, 4.98), (5.36, 5.48), (2.0, 2.05), 'white'); box((4.13, 4.93), (5.36, 5.48), (1.74, 1.79), 'white'); box((4.13, 4.93), (5.34, 5.53), (-0.03, 0.02), 'oak')
        for k in range(1, 4): box((4.13 + 0.2 * k - 0.01, 4.13 + 0.2 * k + 0.01), (5.40, 5.43), (1.79, 2.0), 'white')
        box((4.13, 4.93), (5.412, 5.418), (1.79, 2.0), 'glass', b=0)
        for hx, a, h in ((4.137, 96, 0), (4.923, 84, 1)):   # both leaves stand open into the entrance hall
            with at(hx, 5.44, 0.022, rz=a): leaf(0.392, 1.715, 'green', rows=((0.09, 0.40), (0.47, 0.92)), cols=1, handle=h)
        for ua, ub in ((3.97, 4.085), (4.975, 5.09)): box((ua, ub), (5.52, 5.542), (0, 2.05), 'ochreint', grain='z')
        box((3.95, 5.11), (5.52, 5.546), (2.05, 2.16), 'ochreint')
        for ua, ub in ((4.0, 4.09), (4.97, 5.06)): box((ua, ub), (5.31, 5.33), (0, 2.05), 'sage', grain='z')
        box((3.98, 5.08), (5.306, 5.33), (2.05, 2.15), 'sage')
        # lunette windows in the gables
        for xg, sg in ((0, -1), (8.9, 1)):
            x2 = xg + sg * 0.035; ring(2.75, 2.95, 0.42, 0.52, 0, 180, 'x', min(xg, x2), max(xg, x2), 'white'); box((xg, xg + sg * 0.04), (2.19, 3.31), (2.86, 2.95), 'white'); xi = xg - sg * WT; prism(arcp(2.75, 2.95, 0.425, 0, 180, 21), 'x', min(xg - sg * 0.03, xg - sg * 0.036), max(xg - sg * 0.03, xg - sg * 0.036), 'glass'); ring(2.75, 2.95, 0.395, 0.419, 0, 180, 'x', min(xi, xg - sg * 0.04), max(xi, xg - sg * 0.04), 'sage'); box((min(xi - sg * 0.03, xg - sg * 0.04), max(xi - sg * 0.03, xg - sg * 0.04)), (2.28, 3.22), (2.928, 2.952), 'sage'); ring(2.75, 2.95, 0.395, 0.48, 0, 180, 'x', min(xi, xi - sg * 0.018), max(xi, xi - sg * 0.018), 'sage')
            for an in (45, 90, 135): q = np.radians(an); beam('white', (xg + sg * 0.014, 2.75, 2.95), (xg + sg * 0.014, 2.75 + 0.43 * math.cos(q), 2.95 + 0.43 * math.sin(q)), 0.022, 0.022, up=(1, 0, 0))
            ring(2.75, 2.95, 0.15, 0.172, 0, 180, 'x', min(xg, xg + sg * 0.024), max(xg, xg + sg * 0.024), 'white', 12)
    rng.bit_generator.advance(-6 % 2**128)   # the wider kitchen window cuts more battens: keeps the pattern of the old roof
    with layer('R_old'):
        zw, t = 2.55, 0.25; tv = t * math.sqrt(1 + T40 ** 2); zr = zw + 2.75 * T40
        for x0, x1, o, s in ((-0.55, 9.45, 0.6, 1), (-0.55, 3.7, 0.6, -1), (3.7, 9.45, 0.02, -1)):
          with skar(*(((-1, 0, 0, -FX0), (1, 0, 0, FX1), (0, -1, 0, -5.5)) if s > 0 else ((0, 0, 1, -99),))):   # noqa
            ye = 5.5 + o if s > 0 else -o; ze = zw - o * T40; prism([(ye, ze - 0.03), (2.75, zr - 0.03), (2.75, zr - tv), (ye, ze - tv + 0.06)], 'x', x0, x1, 'soffit', grain='x'); tilesheet(x0, x1, (ye, ze - 0.03), (2.75, zr - 0.03), 'clay')
            box((x0, x1), (ye - 0.012 if s < 0 else ye, ye if s < 0 else ye + 0.012), (ze - tv + 0.05, ze - 0.02), 'white')
        ridge(-0.55, 9.45, 2.75, zr + 0.01, 'clay'); barge(-0.59, 0, 5.5, zw, T40, 0.62, 0.62, 'white', h=0.24); barge(9.45, 0, 5.5, zw, T40, 0.03, 0.62, 'white', h=0.24)
        gutter(-0.55, FX0 - 0.02, 6.17, 2.0); gutter(FX1 + 0.02, 9.45, 6.17, 2.0); tube('zinc', curve([(0.15, 6.17, 1.96), (0.15, 6.10, 1.8), (0.10, 5.60, 1.62), (0.10, 5.58, 1.4), (0.10, 5.58, -0.2), (0.10, 5.66, -0.32)], 30), 0.038, 10); gutter(-0.55, 3.7, -0.67, 2.0); tube('zinc', curve([(8.75, 6.17, 1.96), (8.75, 6.10, 1.8), (8.80, 5.60, 1.62), (8.80, 5.58, 1.4), (8.80, 5.58, -0.2), (8.80, 5.66, -0.32)], 30), 0.038, 10); tube('zinc', curve([(0.12, -0.67, 1.96), (0.12, -0.6, 1.8), (0.14, -0.10, 1.62), (0.14, -0.08, 1.4), (0.14, -0.08, -0.05), (0.14, -0.16, -0.16)], 30), 0.038, 10)
        with skar((0, T40, 1, 2.55 + 5.5 * T40 - 0.15)): box((4.2, 4.72), (2.95, 3.47), (4.2, 5.35), 'brick', b=0.004, grain='x', world=True)   # not drawn below the roof: what stands under the chimney is not known
        box((4.15, 4.77), (2.90, 3.52), (5.35, 5.42), 'brick', b=0.006); box((4.13, 4.79), (2.88, 3.54), (5.42, 5.45), 'zincd'); box((4.27, 4.65), (3.02, 3.40), (5.45, 5.56), 'poche'); box((4.2, 4.72), (2.95, 3.47), (5.56, 5.58), 'zincd'); box((4.12, 4.80), (2.82, 3.62), (4.55, 4.60), 'zincd') if False else None
    loft(); lofttrappa(); forhall()
def loft():
    """Loft floor, rail round the stair opening. The lining is the underside of the roof."""
    S = 'sage'
    with layer('S_old'):
        plan((WT, 8.9 - WT), (0.30, 5.20), (2.42, LH), 'floor', [(LX0 - 0.015, LX1 + 0.005, LY0 - 0.02, LY1 + 0.02)], grain='x')
        for a, b, c in (((LX1 - 0.02, LX1 + 0.005), (LY0 - 0.02, LY1 + 0.02), 2.19), ((LX0 - 0.015, LX0 + 0.005), (LY0 - 0.02, LY1 + 0.02), 2.301), ((LX0 + 0.005, LX1 - 0.02), (LY0 - 0.02, LY0 + 0.002), 2.19), ((LX0 + 0.005, LX1 - 0.02), (LY1 - 0.002, LY1 + 0.014), 2.21)): box(a, b, (c, LH + 0.004), S, b=0.002)
        h, yk, he = 0.90, 4.02, 0.60; xe, xw, yn = LX1 + 0.045, LX0 - 0.055, LY1 + 0.055
        def stolpe(x, y, z1): box((x - 0.035, x + 0.035), (y - 0.035, y + 0.035), (LH, LH + z1), S, b=0.006, grain='z'); lathe('red', [(0, 0), (0.026, 0), (0.021, 0.010)] + [(0.036 * math.cos(math.radians(q)), 0.044 + 0.036 * math.sin(math.radians(q))) for q in range(-50, 91, 14)], x, y, LH + z1, 24)
        for x in (xe, xw):
            stolpe(x, LY0 - 0.015, 0.98); box((x - 0.03, x + 0.03), (yn - 0.03, yn + 0.03), (LH, LH + he - 0.02), S, b=0.005, grain='z'); beam('red', (x, LY0 + 0.02, LH + h), (x, yk, LH + h), 0.045, 0.045, b=0.012); beam('red', (x, yk - 0.01, LH + h), (x, yn, LH + he), 0.045, 0.045, b=0.012); box((x - 0.02, x + 0.02), (LY0 + 0.02, yn - 0.03), (LH + 0.05, LH + 0.09), S)
            for k in range(1, 13):
                y = LY0 + 0.02 + 0.107 * k
                if y < yn - 0.05: box((x - 0.011, x + 0.011), (y - 0.011, y + 0.011), (LH + 0.09, LH + (h if y < yk else h - (y - yk) / (yn - yk) * (h - he)) - 0.02), S, b=0.002, grain='z')
        beam('red', (xw, yn, LH + he), (xe, yn, LH + he), 0.045, 0.045, b=0.012); box((xw + 0.03, xe - 0.03), (yn - 0.02, yn + 0.02), (LH + 0.05, LH + 0.09), S)
        for k in range(1, 7): x = xw + (xe - xw) * k / 7; box((x - 0.011, x + 0.011), (yn - 0.011, yn + 0.011), (LH + 0.09, LH + he - 0.02), S, b=0.002, grain='z')
def lofttrappa():
    """Fixed steep stair with alternating treads on the old ladder's place: 11 rises of 0.22 m, 0.14 m going, about 58 degrees."""
    S, T, H = 'sage', 'pine', 'red'; R, G = LH / 11, 0.14; sl = R / G; Y0 = 4.42; XA, XB = 3.022, 3.654; t = 0.032; YT = LY0 + 0.004
    hi = lambda y: sl * (Y0 - y) + R + 0.06; lo = lambda y: hi(y) - 0.50
    with layer('S_old'):
        yb = Y0 - (0.50 - 0.06 - R) / sl; yh = Y0 - (LH + 0.02 - R - 0.06) / sl
        for xa in (XA, XB - t): prism([(Y0 + 0.03, 0), (Y0 + 0.03, hi(Y0 + 0.03)), (yh, LH + 0.02), (YT, LH + 0.02), (YT, lo(YT)), (yb, 0)], 'x', xa, xa + t, S, grain='y')
        a, b = XA + t, XB - t; w = b - a
        for i in range(1, 11):
            y = Y0 - G * (i - 1); f = i % 2; dp = min(0.262, y - LY0 - 0.012); P = [(0, 0), (w, 0), (w, -0.13), (w * 0.60, -0.13), (w * 0.46, -dp), (0, -dp)] if dp > 0.14 else [(0, 0), (w, 0), (w, -dp), (0, -dp)]; P = [(a + (u if f else w - u), y + v) for u, v in P]; prism(P, 'z', R * i - 0.036, R * i, T, grain='x')
        # newel, hand rail that runs on through the opening to the rail on the loft, rail on the wall
        nx = XB - 0.022; box((nx - 0.036, nx + 0.036), (Y0 + 0.03, Y0 + 0.102), (0, 1.06), S, b=0.007, grain='z'); box((nx - 0.045, nx + 0.045), (Y0 + 0.021, Y0 + 0.111), (1.06, 1.078), S, b=0.005); lathe(H, [(0, 0), (0.028, 0), (0.022, 0.011)] + [(0.041 * math.cos(math.radians(q)), 0.049 + 0.041 * math.sin(math.radians(q))) for q in range(-50, 91, 10)], nx, Y0 + 0.066, 1.078, 28)
        zr = lambda y: sl * (Y0 - y) + R + 0.84; ye = Y0 - (LH + 0.90 - R - 0.84) / sl; beam(H, (nx, Y0 + 0.05, zr(Y0 + 0.05)), (nx, ye, zr(ye)), 0.042, 0.050, b=0.013)
        beam(H, (nx, ye + 0.012, LH + 0.90), (nx, LY0 + 0.02, LH + 0.90), 0.042, 0.045, b=0.012); box((nx, LX1 + 0.045), (LY0 - 0.036, LY0 + 0.006), (LH + 0.88, LH + 0.92), H, b=0.008)
        for k in range(1, 15):
            y = Y0 - 0.094 * k
            if zr(y) < LH + 0.90 and hi(y) + 0.02 < zr(y): box((nx - 0.011, nx + 0.011), (y - 0.011, y + 0.011), (hi(y) - 0.005, zr(y) - 0.028), S, b=0.002, grain='z')
        wx = LX0 + 0.062; y0, y1 = 4.30, 3.62; beam(H, (wx, y0, zr(y0)), (wx, y1, zr(y1)), 0.040, 0.045, b=0.012); [tube('brass', [(LX0, y, zr(y) - 0.075), (wx - 0.012, y, zr(y) - 0.07), (wx, y, zr(y) - 0.024)], 0.007, 8) for y in (4.16, 3.76)]
def forhall():
    """Entrance hall built on where the porch stood: 3.2 x 2.2 m outside, 2.8 x 2.0 m inside. Same gable roof and ornament as the porch had."""
    P, O = 'white', 'ochreint'; X0, X1, Y1 = FX0, FX1, FY; D = (4.0, 5.0, -0.03, 2.10); wt = 2.46
    with layer('S_old'):
        wall('y', 5.5, Y1, (X0, X0 + 0.18), -0.25, wt, 'extold', [], 'z'); wall('y', 5.5, Y1, (X1 - 0.18, X1), -0.25, wt, 'extold', FWIN, 'z'); wall('x', X0 + 0.18, X1 - 0.18, (Y1 - 0.18, Y1), -0.25, wt, 'extold', [D], 'z')
        gt = lambda u: wt + (1.6 - abs(u - FM)) * T35; prism([(X0, wt), (X1, wt), (FM, gt(FM))], 'y', Y1 - 0.18, Y1, 'extold', grain='z')
        battens('y', X0, -1, 5.53, Y1, -0.24, wt, [], 'extold'); battens('y', X1, 1, 5.53, Y1, -0.24, wt, FWIN, 'extold'); battens('x', Y1, 1, X0, X1, -0.24, 2.43, [(D[0], D[1], -0.3, 2.20)], 'extold'); battens('x', Y1, 1, X0 + 0.02, X1 - 0.02, 2.53, 0, [], 'extold', top=lambda u: gt(u) - 0.02)
        box((X0 - 0.03, X1 + 0.03), (Y1, Y1 + 0.034), (2.43, 2.53), P)
        for x, sx in ((X0, -1), (X1, 1)): box((x, x + sx * 0.03), (Y1 + 0.03, Y1 - 0.10), (-0.26, 2.44), P, grain='z'); box((x, x - sx * 0.10), (Y1, Y1 + 0.03), (-0.26, 2.43), P, grain='z')
        for a, b in (((X0 - 0.028, X0), (5.53, Y1)), ((X1, X1 + 0.028), (5.53, Y1)), ((X0 - 0.02, 3.88), (Y1, Y1 + 0.028)), ((5.12, X1 + 0.02), (Y1, Y1 + 0.028))): box(a, b, (-0.27, -0.235), P)
        for px in (X0 + 0.25, X1 - 0.25): box((px - 0.17, px + 0.17), (Y1 - 0.42, Y1 - 0.08), (-1.6, -0.25), 'concrete', b=0.02)
        box((X0 + 0.02, X1 - 0.02), (5.51, Y1 - 0.02), (-0.24, -0.03), 'poche', b=0)
        # inside: terracotta floor as in the new hall, ochre panelling, boarded ceiling
        a0, a1, b0, b1 = X0 + 0.20, X1 - 0.20, 5.52, Y1 - 0.20
        plan((X0 + 0.18, X1 - 0.18), (5.5, Y1 - 0.18), (-0.03, 0), 'terracotta'); plan((X0 + 0.18, X1 - 0.18), (5.5, Y1 - 0.18), (2.30, 2.36), 'ceil', grain='y')
        wall('x', a0, a1, (5.5, b0), 0, 2.30, 'lime', [(4.08, 4.98, -0.3, 2.05)], 'x'); wall('x', a0, a1, (b1, b1 + 0.02), 0, 2.30, 'lime', [D], 'x'); wall('y', b0, b1, (a0 - 0.02, a0), 0, 2.30, 'lime', [], 'y'); wall('y', b0, b1, (a1, a1 + 0.02), 0, 2.30, 'lime', FWIN, 'y')
        wainscot('x', b0, 1, a0, a1, 0, 1.10, O, [(4.05, 5.01, 0, 2.05)]); wainscot('x', b1, -1, a0, a1, 0, 1.10, O, [(D[0] - 0.02, D[1] + 0.02, 0, 2.10)]); wainscot('y', a1, -1, b0, b1, 0, 1.10, O, FWIN)
        for a, b, c in (((a0, a1), (b0, b0 + 0.03), 0), ((a0, a1), (b1 - 0.03, b1), 0), ((a1 - 0.03, a1), (b0 + 0.03, b1 - 0.03), 0), ((a0, a0 + 0.03), (b0 + 0.03, b1 - 0.03), 0)): box(a, b, (2.262, 2.30), 'trimw')
        window('y', X1, 1, 0.20, *FWIN[0], sash='white', trim='white', inner=O, lining=O, bars=2)
        # outer door: glazed above, oak threshold
        for a in ((D[0], D[0] + 0.05), (D[1] - 0.05, D[1])): box(a, (Y1 - 0.16, Y1 - 0.01), (0, 2.05), P, grain='z')
        box((D[0], D[1]), (Y1 - 0.16, Y1 - 0.01), (2.05, 2.10), P); box((D[0], D[1]), (Y1 - 0.24, Y1 + 0.04), (-0.03, 0.016), 'oak')
        with at(D[0] + 0.052, Y1 - 0.055, 0.02): leaf(0.896, 2.026, 'green', th=0.05, rows=((0.08, 0.38), (0.45, 0.93)), cols=2, glazed=True); [box((0.10, 0.796), (-0.012, 0.012), (z - 0.011, z + 0.011), 'green') for z in (1.24, 1.57)]
        for a in ((3.91, D[0]), (D[1], 5.09)): box(a, (Y1, Y1 + 0.035), (-0.05, 2.10), P, grain='z')
        box((3.88, 5.12), (Y1, Y1 + 0.04), (2.10, 2.26), P); box((3.85, 5.15), (Y1, Y1 + 0.07), (2.26, 2.285), P)
        for a in ((D[0] - 0.085, D[0] + 0.006), (D[1] - 0.006, D[1] + 0.085)): box(a, (b1 - 0.018, b1), (0, 2.10), O, grain='z')
        for a in ((D[0], D[0] + 0.018), (D[1] - 0.018, D[1])): box(a, (b1, Y1 - 0.16), (0, 2.10), O, grain='z')
        box((D[0], D[1]), (b1, Y1 - 0.16), (2.08, 2.10), O); box((D[0] - 0.097, D[1] + 0.097), (b1 - 0.022, b1), (2.10, 2.21), O)
        # landing with rails and three low steps
        A0, A1, YF = 3.9, 5.1, 8.63; zl = -0.045
        for k in range(6): y = Y1 + 0.045 + k * 0.1475; box((A0, A1), (y, y + 0.140), (zl - 0.035, zl), 'decking', grain='x')
        box((A0, A1), (YF - 0.035, YF), (-0.25, zl - 0.035), P); [box(a, (Y1 + 0.03, YF - 0.035), (-0.25, zl - 0.035), P) for a in ((A0, A0 + 0.035), (A1 - 0.035, A1))]
        for px in (A0 + 0.14, A1 - 0.14): box((px - 0.11, px + 0.11), (YF - 0.33, YF - 0.11), (-1.3, -0.25), 'concrete', b=0.02)
        for i in range(3):
            z, y = zl - 0.145 * (i + 1), YF + 0.27 * i; [box((A0 - 0.03, A1 + 0.03), (y + 0.137 * j, y + 0.137 * j + 0.131), (z - 0.032, z), 'decking', grain='x') for j in range(2)]; box((A0, A1), (y + 0.225, y + 0.245), (z - 0.145, z - 0.032), P)
        for px in (A0 + 0.045, A1 - 0.045):
            for z, h, w in ((0.84, 0.045, 0.075), (0.05, 0.05, 0.05)): beam(P, (px, Y1 + 0.035, z), (px, YF - 0.09, z), w, h)
            for k in range(1, 8): y = Y1 + 0.035 + k * 0.101; box((px - 0.014, px + 0.014), (y - 0.014, y + 0.014), (0.06, 0.83), P, grain='z')
            box((px - 0.045, px + 0.045), (YF - 0.105, YF - 0.015), (zl, 0.98), P, b=0.006, grain='z'); lathe(P, [(0, 0), (0.048, 0), (0.053, 0.015), (0.032, 0.03), (0.045, 0.065), (0.022, 0.1), (0, 0.105)], px, YF - 0.06, 0.98, 14)
        # brackets that carry the gable, with the porch's fretwork
        for sx, px in ((1, X0 + 0.075), (-1, X1 - 0.075)):
            box((px - 0.03, px + 0.03), (Y1 + 0.03, Y1 + 0.07), (1.72, 2.40), P, grain='z'); box((px - 0.03, px + 0.03), (Y1 + 0.03, Y1 + 0.40), (2.335, 2.40), P); ring(Y1 + 0.07 + 0.31, 2.335 - 0.31, 0.275, 0.31, 90, 180, 'x', px - 0.014, px + 0.014, P, 12)
            for r, cy, cz in ((0.052, 0.062, 2.272), (0.032, 0.138, 2.300), (0.032, 0.036, 2.190)): ring(Y1 + 0.07 + cy, cz, r - 0.014, r, 0, 360, 'x', px - 0.012, px + 0.012, P, 14)
    with layer('R_old'):
        main = (0, -T40, -1, -(2.55 - 0.03 - 0.03 + 5.5 * T40))   # n.p <= d  <=>  z >= plane of the old roof, just under its tiles
        YR = Y1 + 0.42; ze = FZR - FO * T35
        with skar(main, inside=True):
            for s in (-1, 1):
                xe = FM + s * FO; prism([(xe, ze), (FM, FZR), (FM, FZR - 0.09), (xe, ze - 0.09)], 'y', 3.6, YR, 'soffit', grain='y')
                with at(FM, 0, 0, rz=90): tilesheet(3.6, YR, (-s * FO, ze), (0, FZR), 'clay')
                box((min(xe, xe + s * 0.012), max(xe, xe + s * 0.012)), (3.6, YR), (ze - 0.105, ze + 0.005), P)
            with at(FM, 0, 0, rz=90): ridge(3.6, YR, 0, FZR + 0.01, 'clay')
        for s in (-1, 1):
            xe = FM + s * (FO + 0.02); zz = FZR - (FO + 0.02) * T35; prism([(xe, zz + 0.055), (FM, FZR + 0.055), (FM, FZR - 0.13), (xe, zz - 0.13)], 'y', YR, YR + 0.028, P, grain='x'); prism([(xe, zz + 0.075), (FM, FZR + 0.075), (FM, FZR + 0.055), (xe, zz + 0.055)], 'y', YR - 0.04, YR + 0.07, P, grain='x')
            with at(FM + s * (FO + 0.068), 0, 0, rz=90): gutter(6.02, YR - 0.02, 0, ze - 0.035, r=0.048)
            gx, wx = FM + s * (FO + 0.068), (X1 + 0.045 if s > 0 else X0 - 0.045); tube('zinc', curve([(gx, 7.50, ze - 0.08), (gx - s * 0.03, 7.50, ze - 0.18), (wx + s * 0.02, 7.50, ze - 0.36), (wx, 7.50, ze - 0.52), (wx, 7.50, -0.2), (wx + s * 0.06, 7.50, -0.33)], 30), 0.034, 10)
        dz = FZR - (2.33 + 1.55 * T35); ya, yb, ym = YR - 0.005, YR + 0.018, YR + 0.006; cz = 2.92 + dz                 # gable ornament, moved from the porch
        for r0, r1, a0, a1 in ((0.30, 0.335, 20, 160), (0.145, 0.17, 0, 360), (0.05, 0.07, 0, 360)): ring(FM, cz, r0, r1, a0, a1, 'y', ya, yb, P, 24)
        for an in range(0, 360, 45): q = math.radians(an); beam(P, (FM + 0.06 * math.cos(q), ym, cz + 0.06 * math.sin(q)), (FM + 0.16 * math.cos(q), ym, cz + 0.16 * math.sin(q)), 0.016, 0.02, up=(0, 1, 0))
        for s in (-1, 1):
            for r, cx, cz2 in ((0.09, 0.42, 2.86), (0.065, 0.60, 2.76), (0.045, 0.74, 2.68)): ring(FM + s * cx, cz2 + dz, r - 0.018, r, 0, 360, 'y', ya, yb, P, 16)
        beam(P, (FM - 0.95, ym, 2.585 + dz), (FM + 0.95, ym, 2.585 + dz), 0.022, 0.03); box((FM - 0.025, FM + 0.025), (YR - 0.01, YR + 0.02), (2.585 + dz, FZR + 0.02), P)

# ================= winter garden =================
def winter():
    g = 'green'; st = rng.bit_generator.state
    with layer('S_win'):
        plan((3.75, 8.65), (-W + 0.05, -0.05), (-0.04, 0), 'terracotta', grain='x'); box((3.72, 8.68), (-W + 0.02, -0.02), (-0.5, -0.04), 'concrete', b=0)
        for xg in (3.63, 8.66): box((xg, xg + 0.11), (-W, 0.0), (-0.7, 0.03), 'granite', b=0.01, world=True)
        ys = VST; h_ = 0.045
        for xg, isdoor in ((3.7, True), (8.7, False)):
            for i, yp in enumerate(ys): zt = GZR - 0.585 if i in (2, 3) else GZ0 - 0.19 if i == 0 else GZ0 - 0.145 + (W / 2 - abs(yp - GM) - h_) * T15; box((xg - h_, xg + h_), (yp - h_, yp + h_), (0.03, zt), g, b=0.004, grain='z')   # cut under the gable board
            for a, b in ((-0.045, 0), (-W, -W + 0.045)): box((xg - 0.04, xg + 0.04), (a, b), (0.03, GZ0 - 0.03), g, b=0.003, grain='z')   # 45 mm stud against each house, the one at the old house can slide
            box((xg - h_, xg + h_), (GM - 0.595, GM + 0.595), (GZR - 0.585, GZR - 0.36), g, b=0.005, grain='y'); zu = lambda y: GZR - 0.17 - abs(y - GM) * T15; prism([(GM - 0.55, GZR - 0.365), (GM + 0.55, GZR - 0.365), (GM + 0.55, zu(GM + 0.55)), (GM, zu(GM)), (GM - 0.55, zu(GM - 0.55))], 'x', xg - 0.03, xg + 0.03, g, grain='y')   # beam 90 x 225 under the end of the ridge beam, solid gable above it
            for i in range(5):
                y1, y0 = ys[i] - h_, ys[i + 1] + h_; zt = (lambda y: GZR - 0.58) if i == 2 else lambda y: GZ0 + (W / 2 - abs(y - GM)) * T15 - 0.05; dbay = isdoor and i == 2
                box((xg - 0.04, xg + 0.04), (y0, y1), (2.12, 2.18), g, b=0.004)
                if not dbay: box((xg - 0.04, xg + 0.04), (y0, y1), (0.03, 0.10), g, b=0.004); box((xg - 0.012, xg + 0.012), (y0 - 0.01, y1 + 0.01), (0.09, 2.125), 'glass', b=0)
                pl = [(y0 - 0.01, 2.175), (y1 + 0.01, 2.175), (y1 + 0.01, zt(y1))] + [(y0 - 0.01, zt(y0))]; prism(pl, 'x', xg - 0.012, xg + 0.012, 'glass')
        # glazed double door to the courtyard, standing open
        for xp in VSX[1:3]: box((xp - h_, xp + h_), (VST[0] - h_, VST[0] + h_), (0.0, GZ0 - 0.19), g, b=0.004, grain='z')   # own posts beside the opening, so that nothing hangs on the old wall
        ya, yb = ys[3] + h_, ys[2] - h_; w = (yb - ya) / 2 - 0.004; box((3.66, 3.74), (ya, yb), (-0.02, 0.018), 'greyalu')
        for hy, rz in ((ya, 90 + 82), (yb, -90 - 82)):
            with at(3.665, hy, 0.02, rz=rz):
                for a, b in (((0, 0.075), (0, 2.09)), ((w - 0.075, w), (0, 2.09)), ((0.075, w - 0.075), (0, 0.14)), ((0.075, w - 0.075), (2.015, 2.09))): box(a, (-0.025, 0.025), b, g, b=0.004)
                box((0.07, w - 0.07), (-0.01, 0.01), (0.13, 2.02), 'glass', b=0)
                for sg in (-1, 1): tube('brass', [(w - 0.038, sg * 0.025, 1.02), (w - 0.038, sg * 0.065, 1.02), (w - 0.14, sg * 0.065, 1.02)], 0.008)
    with layer('R_win'):
        for xr in np.linspace(3.7, 8.7, 6):
            for s in (-1, 1): zs = lambda d: GZ0 + d * T15; y_ = lambda d: GM + s * (W / 2 - d); d0 = 0.1475 if s > 0 else 0.09; prism([(y_(d0), zs(d0) - 0.196), (y_(d0), GZ0 - 0.025), (y_(0.205), GZ0 - 0.025), (y_(0.205), zs(0.205) - 0.01), (GM, GZR - 0.01), (GM, GZR - 0.196)], 'x', xr - 0.039, xr + 0.039, g, grain='y')   # glulam 78 x 180, sized for drifted snow, cut below the gutter
        for s in (-1, 1):
            ye = GM + s * (W / 2 - 0.19); ze = GZ0 + 0.19 * T15; prism([(ye, ze), (GM + s * 0.03, GZR), (GM + s * 0.03, GZR + 0.028), (ye, ze + 0.028)], 'x', 3.66, 8.74, 'glassr')
            for xr in np.linspace(3.7, 8.7, 6): prism([(ye, ze + 0.028), (GM + s * 0.03, GZR + 0.028), (GM + s * 0.03, GZR + 0.045), (ye, ze + 0.045)], 'x', xr - 0.034, xr + 0.034, g, grain='y')
        for xg in (3.66, 8.70):
            for s in (-1, 1): ye = GM + s * W / 2; prism([(ye, GZ0 - 0.15), (ye, GZ0 + 0.05), (GM, GZR + 0.05), (GM, GZR - 0.15)], 'x', xg - 0.005, xg + 0.045, g, grain='y')
        box((3.65, 8.75), (GM - 0.0575, GM + 0.0575), (GZR - 0.36, GZR), g, b=0.005); box((3.63, 8.77), (GM - 0.09, GM + 0.09), (GZR + 0.03, GZR + 0.075), g, b=0.01)   # ridge beam 115 x 360, gable to gable, with cap
        box((3.668, 8.732), (VST[0] - 0.0575, VST[0] + 0.0575), (GZ0 - 0.19, GZ0 - 0.01), g, b=0.005, grain='x'); box((3.668, 8.732), (-W, -W + 0.09), (GZ0 - 0.235, GZ0 - 0.01), g, b=0.005, grain='x')   # own beam 115 x 180 along the old house, ledger 90 x 225 on the new one
        for ya, yb in ((-0.205, -0.03), (-W, -W + 0.205)): box((3.668, 8.732), (ya, yb), (GZ0 - 0.025, GZ0 - 0.004), g, b=0.002, grain='x')
        for xa, xb in ((3.745, 4.655), (7.745, 8.655)):   # crossed tie rods in the outer bays of the glass roof
            for s in (-1, 1):
                za, zb = GZ0 + 0.22 * T15 - 0.09, GZR - 0.09 - 0.07 * T15; ya, yb = GM + s * (W / 2 - 0.22), GM + s * 0.07
                for k, (p, q) in enumerate(((xa, xb), (xb, xa))): d = 0.008 * (1 - 2 * k); P, Q = np.array([p, ya, za + d]), np.array([q, yb, zb + d]); tube('steel', [P, Q], 0.006, 8); tube('steel', [P + (Q - P) * 0.30, P + (Q - P) * 0.36], 0.011, 8)
        for ya, yb, l in ((-0.20, 0.0, 0), (-W, -W + 0.20, 1)): z0 = GZ0 - 0.003; box((3.58, 8.82), (ya, yb), (z0, z0 + 0.01), 'zincd', b=0.001); box((3.58, 8.82), (ya, ya + 0.008), (z0, GZ0 + (0.12 if l else 0.05)), 'zincd', b=0.001); box((3.58, 8.82), (yb - 0.008, yb), (z0, GZ0 + (0.05 if l else 0.12)), 'zincd', b=0.001)   # gutters lie on the beams, 200 wide
        for y in (-0.10, -W + 0.10): tube('zinc', [(3.56, y, 2.42), (3.56, y, -0.12)], 0.036, 10); tube('zinc', [(8.86, y, 2.42), (8.86, y, -0.3)], 0.036, 10)
    rng.bit_generator.state = st; rng.bit_generator.advance(124)   # keeps the boards and tiles of the new house as they were

# ================= new house =================
def prof(y0, y1, zb, dz=0.0):
    pts = [(y0, zb), (y1, zb), (y1, ru(y1) + dz)]
    if y0 < RY < y1: pts.append((RY, ru(RY) + dz))
    return pts + [(y0, ru(y0) + dz)]
def pw_y(x0, x1, y0, y1, ops=(), m='lime'):
    cur = y0
    for d0, d1, zh in ops: prism(prof(cur, d0, FL2), 'x', x0, x1, m, 'y'); prism(prof(d0, d1, zh), 'x', x0, x1, m, 'y'); cur = d1
    prism(prof(cur, y1, FL2), 'x', x0, x1, m, 'y')
def pw_x(x0, x1, y0, y1, ops=(), m='lime'):
    cur = x0; zt = lambda: ru((y0 + y1) / 2)
    for d0, d1, zh in ops: box((cur, d0), (y0, y1), (FL2, zt()), m, 0, 'x', True); box((d0, d1), (y0, y1), (zh, zt()), m, 0, 'x', True); cur = d1
    box((cur, x1), (y0, y1), (FL2, zt()), m, 0, 'x', True)
def new_house():
    X, Y = (NX0, NX1), (NYA, NYB); o = 'ochre'; lo, up = (-0.05, 2.60), (2.60, HW)
    for lay, (za, zb) in (('G_new', lo), ('U_new', up)):
        with layer(lay):
            t = NW - 0.03
            wall('x', *X, (NYB - t, NYB), za, zb, o, OPN, 'z'); wall('x', *X, (NYA, NYA + t), za, zb, o, OPS, 'z'); wall('y', NYA + t, NYB - t, (NX0, NX0 + t), za, zb, o, OPW, 'z'); wall('y', NYA + t, NYB - t, (NX1 - t, NX1), za, zb, o, OPE, 'z')
            z0, z1 = (0, 2.5) if lay == 'G_new' else (2.5, HW); L = lambda ops: ops
            wall('x', IX0, IX1, (IYB, IYB + 0.03), z0, z1, 'lime', OPN, 'x'); wall('x', IX0, IX1, (IYA - 0.03, IYA), z0, z1, 'lime', OPS, 'x'); wall('y', IYA, IYB, (IX0 - 0.03, IX0), z0, z1, 'lime', OPW, 'y'); wall('y', IYA, IYB, (IX1, IX1 + 0.03), z0, z1, 'lime', OPE, 'y')
            band = 2.56; za2, zb2 = (za, band - 0.06) if lay == 'G_new' else (band + 0.06, HW - 0.05)
            battens('x', NYB, 1, NX0, 3.60, za2, zb2, OPN, o)
            battens('x', NYB, 1, 3.70, NX1, 0.02 if lay == 'G_new' else za2, zb2, OPN, o); battens('x', NYA, -1, *X, za2, zb2, OPS, o)
            gt = (lambda u: HW - 0.05 + (3.4 - abs(u - RY)) * T32 - 0.04) if lay == 'U_new' else None
            battens('y', NX0, -1, *Y, za2, zb2, OPW, o, top=gt); battens('y', NX1, 1, *Y, za2, zb2, OPE, o, top=gt)
            for x, y, sx, sy in ((NX0, NYA, -1, -1), (NX0, NYB, -1, 1), (NX1, NYA, 1, -1), (NX1, NYB, 1, 1)):
                box((x, x + sx * 0.032), (y + sy * 0.032, y - sy * 0.115), (za, zb), 'trimw', grain='z'); box((x + sx * 0.032, x - sx * 0.115), (y, y + sy * 0.032), (za, zb), 'trimw', grain='z')
            if lay == 'G_new':
                E = (NX1, NX1 + 0.036); s0, s1 = OPE[2][0] - 0.105, OPE[2][1] + 0.105   # the belt board stops at the casing of the stair window
                for a, b in ((X, (NYA - 0.036, NYA)), (X, (NYB, NYB + 0.036)), ((NX0 - 0.036, NX0), Y), (E, (NYA, s0))): box(a, b, (band - 0.06, band + 0.06), 'trimw', b=0.006)
                st = rng.bit_generator.state; box(E, (s1, NYB), (band - 0.06, band + 0.06), 'trimw', b=0.006); rng.bit_generator.state = st   # keeps the random tile pattern
                t2 = 0.04; box((NX0 + t2, NX1 - t2), (NYA + t2, NYB - t2), (-1.6, -0.05), 'concrete', b=0.004)
            else:
                for xa in (NX0, NX1 - t): prism([(NYA, HW), (NYB, HW), (RY, HW + 3.4 * T32)], 'x', xa, xa + t, o, grain='z')
    win = dict(sash='green', trim='trimw')
    with layer('G_new'):
        for u0, u1, z0, z1 in OPW[:2]: window('y', NX0, -1, NW, u0, u1, z0, z1, inner='sage', lining='pine', bars=2, **win)
        window('x', NYA, -1, NW, 2.3, 4.3, 0.5, 2.2, inner='sage', lining='pine', bars=0, **win); window('x', NYA, -1, NW, 7.5, 8.1, 1.1, 2.1, inner='trimw', lining='pine', nsash=1, bars=1, **win); window('y', NX1, 1, NW, *OPE[0], inner='trimw', nsash=1, bars=1, **win)
        window('y', NX1, 1, NW, -8.5, -7.5, 1.6, 3.5, inner='trimw', lining='pine', bars=3, **win)
        # opening to the winter garden: lined with pine
        for a, b in (((6.0, 6.03), (0, 2.1)), ((6.97, 7.0), (0, 2.1))): box(a, (IYB, NYB + 0.01), b, 'pine', grain='z')
        box((6.0, 7.0), (IYB, NYB + 0.01), (2.07, 2.1), 'pine'); box((6.0, 7.0), (IYB, NYB), (-0.04, 0.002), 'oak')
        for c, sg, m in ((IYB, -1, 'ochreint'), (NYB, 1, 'trimw')):
            for ua, ub in ((5.915, 6.01), (6.99, 7.085)): box((ua, ub), (c, c + sg * 0.026), (0, 2.1), m, grain='z')
            box((5.90, 7.10), (c, c + sg * 0.03), (2.095, 2.21), m)
        # floors: pine boards in the living room, terracotta in the hall
        plan((IX0, 5.95), (IYA, IYB), (-0.04, 0), 'floor', grain='x'); plan((5.95, IX1), (-9.65, IYB), (-0.04, 0), 'terracotta'); box((5.93, 5.97), (-9.75, IYB), (-0.04, 0.004), 'oak'); plan((5.95, IX1), (IYA, -9.65), (-0.04, 0), 'mosaic')
        hole = [(XC, 8.2, -6.7, IYB), (8.2, IX1, -9.2, IYB)]
        plan((IX0, 5.95), (IYA, IYB), (2.5, 2.62), 'ceil', grain='x'); plan((5.95, IX1), (IYA, IYB), (2.5, 2.62), 'ceil', hole, grain='x')
        for xb in (2.55, 4.05): box((xb - 0.06, xb + 0.06), (IYA, IYB), (2.38, 2.5), 'ceilp', b=0.008)
        box((5.87, 6.03), (IYA + 2.25, IYB), (2.33, 2.5), 'ceilp', b=0.008)
        wall('x', 5.95, IX1, (-9.75, -9.65), 0, 2.5, 'lime', [(7.1, 8.0, 0, 2.10)], 'x'); box((5.95, 6.05), (IYA, -9.75), (0, 2.5), 'lime', b=0, world=True)
        door('x', -9.75, -9.65, 7.1, 8.0, 2.10, 'ochreint', 'ochreint', hinge=1)
        W1 = [(a, b, c, d) for a, b, c, d in OPW[:2]]; h = 0.95
        wainscot('y', IX0, 1, IYA, IYB, 0, h, 'sage', W1); wainscot('x', IYA, 1, IX0, 5.95, 0, h, 'sage', [OPS[0]]); wainscot('y', 5.95, -1, IYA, -9.75, 0, h, 'sage'); pbox('y', (-9.75, -9.65), (5.90, 5.95), (0, h + 0.012), 'sage')
        wainscot('x', IYB, -1, 7.085, IX1, 0, h, 'ochreint'); wainscot('x', -9.65, 1, 5.95, IX1, 0, h, 'ochreint', [(7.1, 8.0, 0, 2.10)]); wainscot('y', IX1, -1, -9.65, -9.2, 0, h, 'ochreint')
    with layer('G_new'): stair()
    with layer('U_new'):
        # one straight passage under the ridge; parents to the north-west, child 1 with loft beside the stair, child 2 to the south
        for (u0, u1, z0, z1), m in zip(OPW[2:], ('sage', 'pink')): window('y', NX0, -1, NW, u0, u1, z0, z1, inner=m, bars=1, **win)
        for (u0, u1, z0, z1), m in zip(OPN[1:], ('pink', 'ochreint')): window('x', NYB, 1, NW, u0, u1, z0, z1, inner=m, bars=1, **win)
        window('x', NYA, -1, NW, *OPS[2], inner='sage', bars=1, **win); window('y', NX1, 1, NW, *OPE[1], inner='trimw', bars=1, nsash=1, **win)
        hole = [(XC, 8.2, -6.7, IYB), (8.2, IX1, -9.2, IYB)]
        plan((IX0, 5.95), (IYA, IYB), (2.62, FL2), 'floor', grain='x'); plan((5.95, IX1), (-10.4, IYB), (2.62, FL2), 'floor', hole, grain='x'); plan((5.95, IX1), (IYA, -10.4), (2.62, FL2), 'mosaic')
        for a, b in (((XC - 0.02, XC + 0.004), (-6.696, IYB)), ((XC - 0.02, 8.204), (-6.72, -6.696)), ((8.18, 8.204), (-9.196, -6.72)), ((8.18, IX1), (-9.22, -9.196))): box(a, b, (2.48, FL2 + 0.004), 'trimw', b=0.004)
        box((8.165, 8.236), (-9.2, -6.70), (2.44, 2.50), 'trimw', b=0.006)
        # partitions
        D = FL2 + 2.10; dp, d1, d2, ds = (3.95, 4.75), (5.15, 5.95), (-10.25, -9.45), (7.2, 8.0); ys0, ys1 = -10.45, -10.35; yn0, yn1 = -9.3, -9.2
        pw_x(IX0, 4.95, yn0, yn1, [(*dp, D)]); wall('x', 4.95, 8.2, (yn0, yn1), FL2, LOFT, 'lime', [(*d1, FL2, D)], 'x')
        pw_y(4.85, 4.95, yn1, IYB); prism(prof(ys1, yn0, LOFT), 'x', 4.85, 4.95, 'lime', 'y')
        pw_y(3.75, 3.85, ys0, yn0, [(*d2, D)]); pw_x(3.85, 6.05, ys0, ys1); wall('x', 6.05, IX1, (ys0, ys1), FL2, 5.28, 'lime', [(*ds, FL2, D)], 'x'); box((6.05, 8.2), (ys0, ys1), (5.28, ru(ys0)), 'lime', 0, 'x', True)
        pw_y(5.95, 6.05, IYA, ys0); pw_y(8.1, 8.2, yn1, -6.8); prism(prof(ys1, yn1, LOFT), 'x', 8.1, 8.2, 'lime', 'y'); pw_x(XC - 0.05, 8.2, -6.8, -6.7)
        # raised cupboard above the stair landing, 2.1 m of headroom below it
        box((XC, IX1), (-6.74, IYB), (3.00, 3.06), 'ceil', b=0, world=True); box((8.2, IX1), (-6.74, -6.70), (3.06, 5.28), 'lime', b=0, world=True); pw_y(XC - 0.05, XC, -6.7, IYB)
        # arched opening to the sleeping nook of child 2
        n = 18; ya = np.linspace(IYA, ys0, n + 1); ar = lambda y: FL2 + 1.70 + 0.26 * math.sin((y - IYA) / (ys0 - IYA) * math.pi) ** .8
        for k in range(n):
            a, b = ya[k], ya[k + 1]; prism([(a, ar(a)), (b, ar(b)), (b, ru(b)), (a, ru(a))], 'x', 3.75, 3.85, 'lime', 'y')
            for x0, x1 in ((3.734, 3.75), (3.85, 3.866)): prism([(a, ar(a) - 0.004), (b, ar(b) - 0.004), (b, ar(b) + 0.066), (a, ar(a) + 0.066)], 'x', x0, x1, 'sage')
        box((3.732, 3.75), (ys0 - 0.004, ys0 + 0.066), (FL2, FL2 + 1.766), 'sage', b=0.003, grain='z')
        door('x', yn0, yn1, *dp, 2.10, 'trimw', 'trimw', FL2, hinge=1, ang=88, swing=1); door('x', yn0, yn1, *d1, 2.10, 'trimw', 'trimw', FL2, hinge=0, ang=88, swing=1); door('y', 3.75, 3.85, *d2, 2.10, 'trimw', 'trimw', FL2, hinge=1, ang=86, swing=-1); door('x', ys0, ys1, *ds, 2.10, 'sage', 'trimw', FL2, slide=6.40)
        h = 0.92; o = lambda d: (*d, FL2, D)
        wainscot('y', IX0, 1, yn1, IYB, FL2, h, 'pink', [OPW[3]]); wainscot('x', IYB, -1, IX0, 4.85, FL2, h, 'pink', [OPN[1]]); wainscot('x', yn1, 1, IX0, 4.85, FL2, h, 'pink', [o(dp)]); wainscot('y', 4.85, -1, yn1, IYB, FL2, h, 'pink')
        wainscot('y', 4.95, 1, yn1, IYB, FL2, h, 'ochreint'); wainscot('x', IYB, -1, 4.95, XC - 0.05, FL2, h, 'ochreint', [OPN[2]]); wainscot('x', yn1, 1, 4.95, 8.1, FL2, h, 'ochreint', [o(d1)]); wainscot('y', 8.1, -1, yn1, -6.8, FL2, h, 'ochreint'); wainscot('x', -6.8, -1, XC - 0.05, 8.1, FL2, h, 'ochreint')
        wainscot('y', IX0, 1, IYA, yn0, FL2, h, 'sage', [OPW[2]]); wainscot('x', IYA, 1, IX0, 5.95, FL2, h, 'sage', [OPS[2]]); wainscot('x', yn0, -1, IX0, 3.75, FL2, h, 'sage'); wainscot('y', 3.75, -1, ys1 + 0.03, yn0, FL2, h, 'sage', [o(d2)]); wainscot('y', 5.95, -1, IYA, ys0, FL2, h, 'sage'); wainscot('x', ys0, -1, 3.866, 5.95, FL2, h, 'sage')
        for a in (('x', yn0, -1, 3.85, 8.2, [o(dp), o(d1)]), ('x', ys1, 1, 3.85, IX1, [o(ds)]), ('y', 3.85, 1, ys1, yn0, [o(d2)]), ('y', IX1, -1, ys1, -9.2, [])): skirting(a[0], a[1], a[2], a[3], a[4], FL2, 'trimw', a[5])
        # sloped board ceilings, open to the ridge in the bedrooms; flat over passage, stair and shower
        def slope(x0, x1, ya, yb): prism([(ya, ru(ya)), (yb, ru(yb)), (yb, ru(yb) + 0.03), (ya, ru(ya) + 0.03)], 'x', x0, x1, 'ceil', grain='x')
        slope(IX0, 3.80, IYA, yn0); slope(3.80, 5.95, IYA, ys0); slope(IX0, 4.85, yn1, RY); slope(4.95, 8.1, ys1, RY)
        for (xa, xb), xc in zip(((IX0, 4.85), (4.95, 8.1)), TFX): h_ = TFB / 2 - 0.025; slope(xa, xc - h_, RY, IYB); slope(xc + h_, xb, RY, IYB); slope(xc - h_, xc + h_, RY, TFK[0]); slope(xc - h_, xc + h_, TFK[1], IYB)   # opening for the roof window
        yf = RY - (ru(RY) - 5.28) / T32; slope(6.05, IX1, IYA, yf); plan((6.05, IX1), (yf, ys0), (5.28, 5.34), 'ceil', grain='x'); plan((3.85, 8.1), (ys1, yn0), (LOFT - 0.012, LOFT + 0.02), 'ceil', grain='x'); plan((8.15, IX1), (ys1, -6.75), (5.28, 5.34), 'ceil', grain='x')
        box((IX0, 8.1), (RY - 0.0825, RY + 0.0825), (ru(RY) - 0.15, ru(RY) - 0.02), 'pine', b=0.008)   # ridge beam 165 x 495, clear span gable to gable: most of it sits inside the roof
        # gable wall up to the ridge, inside
        prism([(IYA, HW), (IYB, HW), (IYB, ru(IYB) + 0.02), (2 * RY - yf, 5.32), (yf, 5.32), (IYA, ru(IYA) + 0.02)], 'x', IX1, IX1 + 0.03, 'lime', 'y')
        prism([(IYA, HW), (IYB, HW), (IYB, ru(IYB) + 0.02), (RY, ru(RY) + 0.02), (IYA, ru(IYA) + 0.02)], 'x', IX0 - 0.03, IX0, 'lime', 'y')
    rng.bit_generator.advance(24)   # openings and partitions on standard modules draw fewer numbers: this keeps the tile pattern and the kitchen as they were
    with layer('R_new'):
        zw, t, fas = HW + 0.33, 0.45, 0.22; tv = t * math.sqrt(1 + T32 ** 2); zr = zw + 3.4 * T32; os = 0.45; x0, x1 = NX0 - 0.4, NX1 + 0.4
        for s, yw in ((-1, NYA), (1, NYB)):
            e = yw + s * os; ze = zw - os * T32 - 0.03; pl = [(e, ze), (RY, zr - 0.03), (RY, zr - 0.30), (yw - s * 0.2, zw - 0.30 + 0.2 * T32), (yw, ze - fas), (e, ze - fas)]; c32 = math.cos(math.radians(32)); sm = (e - TFY) / c32
            if s < 0: prism(pl, 'x', x0, x1, 'soffit', grain='x')
            else:
                dk = lambda y: zr - 0.03 - abs(y - RY) * T32; ya, yb, yc = TFY + TFL / 2 * c32, TFY - TFL / 2 * c32, TFY - TFL / 2 * c32 - 0.27 * c32 * math.sin(math.radians(32)); X_ = [x0] + [q for xc in TFX for q in (xc - TFB / 2, xc + TFB / 2)] + [x1]
                for i in range(0, 6, 2): prism(pl, 'x', X_[i], X_[i + 1], 'soffit', grain='x')
                for i in (1, 3): prism([pl[0], (ya, dk(ya)), (ya, dk(ya) - 0.27)] + pl[3:], 'x', X_[i], X_[i + 1], 'soffit', grain='x'); prism([(yb, dk(yb)), pl[1], pl[2], (yc, dk(yc) - 0.27)], 'x', X_[i], X_[i + 1], 'soffit', grain='x')
            tilesheet(x0, x1, (e, ze), (RY, zr - 0.03), 'clay', hal=[(xc - TFB / 2 - 0.01, xc + TFB / 2 + 0.01, sm - TFL / 2 - 0.01, sm + TFL / 2 + 0.01) for xc in TFX] if s > 0 else ())
            box((x0, x1), (e, e + s * 0.022), (ze - fas - 0.01, ze - 0.005), 'trimw'); gutter(x0, x1, e + s * 0.09, ze - 0.06); yy = yw + s * 0.085
            for px in ((NX0 + 0.07,) if s > 0 else (NX1 - 0.07, NX0 + 0.07)): tube('zinc', curve([(px, e + s * 0.09, ze - 0.10), (px, e + s * 0.05, ze - 0.26), (px, yy + s * 0.05, ze - 0.55), (px, yy, ze - 0.75), (px, yy, -0.25), (px, yy + s * 0.09, -0.40)], 40), 0.04, 10)
        ridge(x0, x1, RY, zr + 0.01, 'clay')
        for xa in (x0 - 0.028, x1): barge(xa, NYA, NYB, zw, T32, os + 0.02, os + 0.02, 'trimw', h=0.26)
    st = rng.bit_generator.state
    for xc in TFX: takfonster(xc)
    with layer('R_new'):
        for e, rz in ((NYB + os, 180), (NYA - os, 0)): snorasskydd(x0 + 0.12, x1 - 0.12, e, zw - os * T32 - 0.03, rz)
    rng.bit_generator.state = st
def takfonster(xc):
    """Pivot roof window 55 x 118 between two rafters. Local axes: x across, y up the slope, z out of the roof, origin on the roof deck."""
    w, l, D = TFB / 2, TFL / 2, TFD; zd = HW + 0.33 + 3.4 * T32 - 0.03 - abs(TFY - RY) * T32; vb = -l + 0.03; vn = vb - (D - 0.05) * T32
    with at(xc, TFY, zd, rz=180, rx=32):
        with layer('U_new'):   # white lining: straight sides and top, plumb below the window so that the light spreads down
            for a, b in ((-w + 0.025, -w + 0.040), (w - 0.040, w - 0.025)): prism([(vb, -0.05), (l - 0.03, -0.05), (l - 0.03, -D), (vn, -D)], 'x', a, b, 'trimw', grain='y')
            prism([(vb, -0.05), (vn, -D), (vn - 0.015, -D), (vb - 0.015, -0.05)], 'x', -w + 0.025, w - 0.025, 'trimw', grain='x'); box((-w + 0.025, w - 0.025), (l - 0.03, l - 0.015), (-D, -0.05), 'trimw', b=0, grain='x')
            for a, b in ((-w - 0.02, -w + 0.036), (w - 0.036, w + 0.02)): box((a, b), (vn - 0.045, l + 0.015), (-D - 0.014, -D), 'trimw', b=0.004, grain='y')
            for a, b in ((vn - 0.045, vn + 0.004), (l - 0.034, l + 0.015)): box((-w + 0.036, w - 0.036), (a, b), (-D - 0.014, -D), 'trimw', b=0.004, grain='x')
        with layer('R_new'):
            for a, b in ((-w, -w + 0.045), (w - 0.045, w)): box((a, b), (-l, l), (-0.055, 0.075), 'trimw', b=0.003, grain='y')
            for a, b in ((-l, -l + 0.045), (l - 0.045, l)): box((-w + 0.045, w - 0.045), (a, b), (-0.055, 0.075), 'trimw', b=0.003, grain='x')
            i, o = w - 0.095, w - 0.048; p, q = l - 0.100, l - 0.048
            for a, b in ((-o, -i), (i, o)): box((a, b), (-q, q), (-0.035, 0.080), 'trimw', b=0.004, grain='y')
            for a, b in ((-q, -p), (p, q)): box((-i, i), (a, b), (-0.035, 0.080), 'trimw', b=0.004, grain='x')
            box((-i - 0.005, i + 0.005), (-p - 0.005, p + 0.005), (0.050, 0.056), 'glass', b=0); tube('steel', [(-0.12, p + 0.012, -0.052), (0.12, p + 0.012, -0.052)], 0.007, 8); [box((a - 0.006, a + 0.006), (p + 0.006, p + 0.018), (-0.052, -0.035), 'steel', b=0) for a in (-0.11, 0.11)]
            g = 'zincd'   # sheet metal cladding, flashing at the sides, apron over the tiles below
            for a, b in ((-w - 0.012, -i - 0.004), (i + 0.004, w + 0.012)): box((a, b), (-l - 0.01, l + 0.01), (0.080, 0.096), g, b=0.004, grain='y')
            box((-w - 0.012, w + 0.012), (p + 0.004, l + 0.03), (0.082, 0.112), g, b=0.006, grain='x'); box((-w - 0.012, w + 0.012), (-l - 0.012, -p - 0.004), (0.080, 0.096), g, b=0.004, grain='x')
            for a, b in ((-w - 0.012, -w), (w, w + 0.012)): box((a, b), (-l, l), (0.0, 0.082), g, b=0)
            [box(a, b, (0.004, 0.012), g, b=0) for a, b in (((-w - 0.20, -w), (-l - 0.10, l + 0.06)), ((w, w + 0.20), (-l - 0.10, l + 0.06)), ((-w, w), (-l - 0.10, -l)), ((-w, w), (l, l + 0.06)))]; box((-w - 0.012, w + 0.012), (-l - 0.012, -l), (0.0, 0.082), g, b=0)
            prism([(-l - 0.005, 0.064), (-l - 0.24, 0.094), (-l - 0.24, 0.088), (-l - 0.005, 0.058)], 'x', -w - 0.14, w + 0.14, g, grain='x')
def snorasskydd(x0, x1, e, ze, rz):
    """Two rails on brackets just above the outer wall, along the whole roof."""
    with at((x0 + x1) / 2, e, ze, rz=rz, rx=32):
        L = (x1 - x0) / 2; s = 0.52; n = 11
        for h in (0.155, 0.250): tube('zincd', [(-L, s, h), (L, s, h)], 0.016, 10)
        for k in range(n): x = -L + 0.10 + (2 * L - 0.20) * k / (n - 1); box((x - 0.015, x + 0.015), (s - 0.02, s + 0.30), (0.084, 0.090), 'zincd', b=0); prism([(s - 0.022, 0.084), (s + 0.022, 0.084), (s + 0.018, 0.272), (s - 0.018, 0.272)], 'x', x - 0.003, x + 0.003, 'zincd')
def stair():
    """L-stair: 4 steps, landing, 11 rises. Closed strings, oiled pine treads, turned newels, falu red handrail."""
    R, G = 0.18, 0.25; y0, y1 = -6.7, IYB; x0 = 7.2; P, St, H = 'trimw', 'pine', 'red'
    def tread(x, y, z, grain): box(x, y, (z - 0.034, z), St, b=0.007, grain=grain)
    for i in range(1, 5):
        xa = x0 + G * (i - 1); tread((xa - 0.03, xa + G + (0.0 if i < 4 else 0.02)), (y0 + 0.012, y1), R * i, 'y'); box((xa, xa + 0.018), (y0 + 0.03, y1), (R * (i - 1), R * i - 0.034), P)
    box((8.18, IX1), (y0, y1), (0.866, 0.90), St, b=0.004, grain='x'); box((8.2, 8.218), (y0 + 0.03, y1), (0.72, 0.866), P)
    for j in range(1, 11):
        yb = y0 - G * (j - 1); z = 0.90 + R * j; tread((8.212, IX1), (yb - G, yb + 0.03), z, 'x'); box((8.23, IX1), (yb - 0.018, yb), (z - R, z - 0.034), P)
    box((8.23, IX1), (y0 - 2.5 - 0.018, y0 - 2.5), (2.70, FL2 - 0.034), P)
    # strings
    sl = R / G; prism([(x0 - 0.05, 0), (x0 + 0.02, 0.30), (x0 + 1.0, 0.30 + 1.0 * sl), (x0 + 1.0, 0)], 'y', y0 - 0.02, y0 + 0.018, P + '_parl', grain='z')
    beam(P, (x0 - 0.02, y0 - 0.004, 0.30), (x0 + 1.0, y0 - 0.004, 0.30 + 1.02 * sl), 0.05, 0.045); ytop = y0 - 2.5
    lo = lambda y: 0.90 + (y0 - y) * sl - 0.16; hi = lambda y: 0.90 + (y0 - y) * sl + 0.24
    prism([(y0, lo(y0)), (y0, hi(y0)), (ytop - 0.02, hi(ytop - 0.02)), (ytop - 0.02, lo(ytop - 0.02))], 'x', 8.19, 8.228, P, grain='y')
    beam(P, (8.209, y0, hi(y0) + 0.008), (8.209, ytop, hi(ytop) + 0.008), 0.05, 0.022)
    # cupboard under the stair, pearl board with two doors
    prism([(y0, 0), (y0, lo(y0)), (-9.12, lo(-9.12)), (-9.2, 2.5), (-9.2, 0)], 'x', 8.196, 8.214, 'ochreint_parl', grain='z'); box((8.196, IX1), (-9.218, -9.2), (0, 2.5), 'ochreint_parl', b=0, grain='z', world=True)
    for ya, yb, h in ((-9.12, -8.42, 1.95), (-8.36, -7.66, 1.42)):
        for a, b, c, d in ((ya, ya + 0.07, 0.10, h), (yb - 0.07, yb, 0.10, h), (ya + 0.07, yb - 0.07, h - 0.07, h), (ya + 0.07, yb - 0.07, 0.10, 0.17)): box((8.178, 8.198), (a, b), (c, d), 'ochreint', b=0.004)
        lathe('brass', [(0, 0), (0.012, 0), (0.008, 0.012), (0.016, 0.022), (0.012, 0.03), (0, 0.032)], 0, 0, 0, 12) if False else box((8.150, 8.178), (yb - 0.045, yb - 0.02), (0.95 if h > 1.5 else 0.80, 0.975 if h > 1.5 else 0.825), 'brass', b=0.008)
    box((8.176, 8.2), (-9.2, y0), (0, 0.10), 'ochreint')
    # newels and balusters
    def newel(x, y, z0, z1): box((x - 0.045, x + 0.045), (y - 0.045, y + 0.045), (z0, z1), P, b=0.008, grain='z'); box((x - 0.056, x + 0.056), (y - 0.056, y + 0.056), (z1, z1 + 0.022), P, b=0.006); lathe(H, [(0, 0), (0.030, 0), (0.024, 0.012), (0.046, 0.045), (0.040, 0.075), (0.018, 0.094), (0, 0.097)], x, y, z1 + 0.022, 18)
    hr = 0.92; newel(x0 - 0.02, y0, 0, 1.12); newel(8.209, y0, 0.74, 2.02);
    beam(H, (x0, y0, 0.18 + hr - 0.02), (8.19, y0, 0.18 + hr - 0.02 + 0.99 * sl), 0.055, 0.045, b=0.014)
    zr = lambda y: 0.90 + hr + 0.10 + (y0 - 0.03 - y) * sl; ye = y0 - 0.03 - (2.45 - 0.90 - hr - 0.10) / sl; beam(H, (8.209, y0 - 0.03, zr(y0 - 0.03)), (8.209, ye, zr(ye)), 0.055, 0.045, b=0.014)   # the open rail ends below the floor above, a wall rail takes over
    beam(H, (8.262, -7.62, zr(-7.62)), (8.262, ytop - 0.02, zr(ytop - 0.02)), 0.05, 0.045, b=0.014); [tube('brass', [(8.2, y, zr(y) - 0.07), (8.25, y, zr(y) - 0.065), (8.262, y, zr(y) - 0.02)], 0.007, 8) for y in (-7.8, -8.45, -9.08)]
    for k in range(1, 9): x = x0 + 0.115 * k - 0.02; zb = 0.32 + (x - x0) * sl; box((x - 0.0125, x + 0.0125), (y0 - 0.0165, y0 + 0.0085), (zb, 0.18 + hr - 0.04 + (x - x0) * sl), P, grain='z')
    for k in range(1, 21): y = y0 - 0.119 * k; box((8.1965, 8.2215), (y - 0.0125, y + 0.0125), (hi(y) + 0.015, min(2.445, 0.90 + hr + 0.08 + (y0 - y - 0.03) * sl)), P, grain='z') if hi(y) < 2.38 else None
def build():
    old_house(); fro('winter'); winter(); new_house()
if __name__ == '__main__':
    build(); tot = 0
    for k in sorted(BUCKETS): V, N, U, F = BUCKETS[k].arrays(); tot += len(F); print(k, len(V), len(F))
    print('tris', tot)
