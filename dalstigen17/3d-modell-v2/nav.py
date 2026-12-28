# Walk grid (two floors + stair) and wall caps for the cut views.
import bpy, json, base64, math, numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector
import lib, house, furn, site_
REC = []
def rec_box(orig):
    def f(x, y, z, m, *a, **k):
        M = lib.STATE['M']; c = np.array([[p, q, r] for p in sorted(x) for q in sorted(y) for r in sorted(z)], float) @ M[:3, :3].T + M[:3, 3]; ax = np.abs(M[:3, :3]); REC.append((lib.STATE['layer'], m, c.min(0), c.max(0), bool((np.sort(ax, 1)[:, :2] < 1e-6).all()))); return orig(x, y, z, m, *a, **k)
    return f
def rec_prism(orig):
    def f(poly, axis, a, b, m, *r, **k): REC.append((lib.STATE['layer'], m, axis, (np.array(poly, float), min(a, b), max(a, b)), None)); return orig(poly, axis, a, b, m, *r, **k)
    return f
b0, p0 = lib.box, lib.prism
for mod in (lib, house): mod.box = rec_box(b0); mod.prism = rec_prism(p0)
lib.WEB[0] = True; house.build(); REC2 = list(REC); furn.build(); site_.build(False)
CUT = {'g': 1.22, 'G': 2.15, 'u': 2.88 + 1.25, 'U': 4.7}; WALL = ('lime', 'ochre', 'extold', 'extpaint', 'sage', 'ochreint', 'pink', 'trimw', 'white', 'green', 'poche', 'pine', 'concrete', 'brick')
caps = {}
for k, z in CUT.items():
    q = []
    for r in REC2:
        l, m = r[0], r[1]
        if not (l in (('S_old', 'S_win', 'G_new') if k in 'gG' else ('U_new',)) and m.split('_')[0] in WALL): continue
        if r[4] is None:
            if r[2] == 'x':
                P, a, b = r[3]; y = [P[i][0] + (P[(i + 1) % len(P)][0] - P[i][0]) * (z - P[i][1]) / (P[(i + 1) % len(P)][1] - P[i][1]) for i in range(len(P)) if (P[i][1] - z) * (P[(i + 1) % len(P)][1] - z) < 0]
                if len(y) == 2: q.append((a, b, min(y), max(y), 1))
        elif r[4] and r[2][2] < z < r[3][2] and not (m == 'green' and l == 'G_new' and False): lo, hi = r[2], r[3]; (hi - lo)[:2].min() < .6 and q.append((lo[0], hi[0], lo[1], hi[1], 0 if m in ('lime', 'ochre', 'extold') or m.endswith('_parl') else 1))
    caps[k] = [[round(float(v), 3) for v in c[:4]] for c in q]; print('caps', k, len(q))
V, F, k = [], [], 0
for (l, m), b in lib.BUCKETS.items():
    if m in ('glow',) or m.startswith(('leaf', 'petal')) or m == 'needle' or (l == 'F_win' and m.startswith('leaf')): continue
    v, _, _, f = b.arrays(); V.append(v); F.append(f + k); k += len(v)
bv = BVHTree.FromPolygons(np.concatenate(V).tolist(), np.concatenate(F).tolist()); G = .1; X0, X1, Y0, Y1 = -11.0, 12.0, -16.0, 14.0; nx, ny = round((X1 - X0) / G), round((Y1 - Y0) / G); out = {}
def level(zf, inside, rng):
    free = np.zeros((nx, ny), bool); hgt = np.zeros((nx, ny), np.float32)
    for i in range(nx):
        for j in range(ny):
            x, y = X0 + (i + .5) * G, Y0 + (j + .5) * G; z = zf(x, y)
            if z is None: continue
            for ox, oy in ((0, 0), (.027, .031), (-.029, -.027)):   # a ray may fall between two deck boards
                h = bv.ray_cast(Vector((x + ox, y + oy, z + 1.75)), Vector((0, 0, -1)), 3)[0]
                if h is not None and -.35 < h.z - z < .13: break
            else: continue
            hgt[i, j] = h.z; o = Vector((x, y, h.z + .95)); o2 = Vector((x, y, h.z + .35)); free[i, j] = all(bv.ray_cast(p, Vector((math.cos(a), math.sin(a), 0)), .17)[0] is None for p in (o, o2) for a in np.linspace(0, 2 * np.pi, 8, endpoint=False))
    return free, hgt
def z0(x, y):
    if .17 < x < 8.73 and 0 < y < 5.33 or 3.7 < x < 8.7 and -5.5 <= y <= 0 or 1.1 < x < 9.1 and -12 < y < -5.5: return 0.0
    if -1.6 < x < 3.7 and -5.46 < y < -.6: return -.13
    if 3.1 < x < 5.9 and 5.33 < y < 7.5: return 0.0
    if 3.9 < x < 5.1 and 7.72 < y < 8.63: return -.045
    if 3.9 < x < 5.1 and 8.63 <= y < 9.42: return -.19 - .145 * int((y - 8.63) / .27)
    if 2.8 < x < 6.2 and 5.4 < y < 7.75: return None
    if -2.2 < x < -1.6 and -4.3 < y < -1.8: return -.30
    if (.7 < x < 9.5 and -12.5 < y < -5.4) or (-.1 < x < 9 and -.1 < y < 5.6) or (3.6 < x < 8.8 and -5.5 < y < 0): return None
    return float(site_.H(x, y)[0])
f0, h0 = level(z0, None, None)
# door openings: glazed / panelled leaves are open or pass-through in the walk
def openx(f, h, xa, xb, ya, yb, z):
    i0, i1, j0, j1 = [round(v) for v in ((xa - X0) / G, (xb - X0) / G, (ya - Y0) / G, (yb - Y0) / G)]; f[i0:i1, j0:j1] = True; h[i0:i1, j0:j1] = z
openx(f0, h0, 4.3, 4.8, 5.2, 5.75, 0); openx(f0, h0, 4.3, 4.8, 7.2, 7.95, 0); openx(f0, h0, 7.3, 7.7, -9.95, -9.45, 0); openx(f0, h0, 2.7, 3.2, 2.4, 2.8, 0); openx(f0, h0, 2.7, 3.2, 4.65, 5.05, 0); openx(f0, h0, 3.2, 3.9, -3.1, -2.4, -.02); openx(f0, h0, 6.4, 7.3, -.2, .35, 0); openx(f0, h0, 6.2, 7.0, -6.0, -5.3, 0)
loft = lambda x, y: house.LH if .2 < x < 8.7 and abs(y - 2.75) < .42 and not (house.LX0 - .1 < x < house.LX1 + .1 and y > house.LY0) else None
f1, h1 = level(lambda x, y: loft(x, y) or 2.88 if loft(x, y) or 1.1 < x < 9.1 and -12 < y < -5.8 and not (x > 7.6 and y > -6.85 or x > 8.05 and y > -9.25) else None, None, None)
openx(f1, h1, 4.1, 4.6, -9.55, -8.95, 2.88); openx(f1, h1, 5.3, 5.8, -9.55, -8.95, 2.88); openx(f1, h1, 3.55, 4.15, -10.1, -9.6, 2.88); openx(f1, h1, 7.55, 7.95, -10.65, -10.15, 2.88)
# stair: shared by both levels, analytic height
for i in range(nx):
    for j in range(ny):
        x, y = X0 + (i + .5) * G, Y0 + (j + .5) * G
        if 7.1 < x < 8.96 and -6.45 < y < -6.0: z = 0 if x < 7.2 else min(.9, .18 * (math.floor((x - 7.2) / .25) + 1)); f0[i, j] = True; h0[i, j] = z
        if 8.35 < x < 8.96 and -9.35 < y <= -6.0: z = .9 if y > -6.7 else min(2.88, .9 + .18 * (math.floor((-6.7 - y) / .25) + 1)); f0[i, j] = True; h0[i, j] = z; (z > 2.2) and (f1.__setitem__((i, j), True), h1.__setitem__((i, j), z))
# loft stair in the old house: 0.157 m per cell, shared by both levels
for i in range(nx):
    for j in range(ny):
        x, y = X0 + (i + .5) * G, Y0 + (j + .5) * G
        if 3.10 < x < 3.60 and 2.92 < y < 4.52: z = min(house.LH, max(0, (4.46 - y) / .14 * .222)); f0[i, j] = y > 3.0; h0[i, j] = z if y > 3.0 else h0[i, j]; (z > 1.6) and (f1.__setitem__((i, j), True), h1.__setitem__((i, j), z))
b64 = lambda a: base64.b64encode(np.packbits(a.T.ravel()).tobytes()).decode()
from PIL import Image; Image.fromarray(np.concatenate([f0.T[::-1], f1.T[::-1]], 1).astype(np.uint8) * 255).save('../nav.png')
q8 = lambda h: base64.b64encode(np.clip((h.T.ravel() + 4) * 32, 0, 255).round().astype(np.uint8).tobytes()).decode()
json.dump(dict(caps=caps, cut=CUT, nav=dict(x0=X0, y0=Y0, g=G, nx=nx, ny=ny, f=[b64(f0), b64(f1)], h=[q8(h0), q8(h1)])), open('web/plan.json', 'w')); print('nav', nx, ny, f0.mean().round(3), f1.mean().round(3))
