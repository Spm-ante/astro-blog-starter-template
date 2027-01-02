# Direct-sun study (buildings only, no trees) + quantities, straight from the model.
import bpy, json, math, datetime as dt, numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from lib import *; import house
LAT, LON, NORTH = 59.43, 18.33, 29.5
def solar(d, hour, tz):   # NOAA; local clock hour -> azimuth, elevation
    n = d.timetuple().tm_yday; g = 2 * math.pi / 365 * (n - 1 + (hour - tz - 12) / 24); eq = 229.18 * (.000075 + .001868 * math.cos(g) - .032077 * math.sin(g) - .014615 * math.cos(2 * g) - .040849 * math.sin(2 * g)); de = .006918 - .399912 * math.cos(g) + .070257 * math.sin(g) - .006758 * math.cos(2 * g) + .000907 * math.sin(2 * g) - .002697 * math.cos(3 * g) + .00148 * math.sin(3 * g)
    t = hour * 60 + eq + 4 * LON - 60 * tz; h = math.radians(t / 4 - 180); la = math.radians(LAT); se = math.sin(la) * math.sin(de) + math.cos(la) * math.cos(de) * math.cos(h); el = math.asin(se); az = math.degrees(math.atan2(-math.sin(h), math.tan(de) * math.cos(la) - math.sin(la) * math.cos(h))) % 360; return az, math.degrees(el)
WEB[0] = True; house.build(); V, F, k = [], [], 0
for (l, m), b in BUCKETS.items():
    if m in ('glass', 'glassr', 'pane'): continue
    v, _, _, f = b.arrays(); V.append(v); F.append(f + k); k += len(v)
bv = BVHTree.FromPolygons(np.concatenate(V).tolist(), np.concatenate(F).tolist()); vec = lambda az, el: Vector((math.sin(math.radians(az - NORTH)) * math.cos(math.radians(el)), math.cos(math.radians(az - NORTH)) * math.cos(math.radians(el)), math.sin(math.radians(el))))
grid_ = lambda x0, x1, y0, y1, z, n=6: [Vector((x0 + (x1 - x0) * (i + .5) / n, y0 + (y1 - y0) * (j + .5) / n, z)) for i in range(n) for j in range(n)]
AREAS = {'vinter': grid_(3.9, 8.5, -5.3, -.2, .75), 'gard': grid_(-1.5, 3.5, -5.3, -.7, .55), 'kok': grid_(5.0, 7.6, .3, 2.2, .02), 'vardag': grid_(1.4, 5.4, -11.7, -6.1, .02)}
DAYS = {'jun': (dt.date(2027, 6, 21), 2), 'maj': (dt.date(2027, 5, 1), 2), 'sep': (dt.date(2027, 9, 22), 2), 'mar': (dt.date(2027, 3, 21), 1), 'dec': (dt.date(2027, 12, 21), 1)}; step = 10; out = {}
for d, (day, tz) in DAYS.items():
    res = {a: [] for a in AREAS}; ts = np.arange(3 * 60, 23 * 60, step); path = []
    for t in ts:
        az, el = solar(day, t / 60, tz); path.append((round(az, 1), round(el, 1)))
        for a, pts in AREAS.items(): v = vec(az, el); res[a].append(0 if el < 1 else round(sum(bv.ray_cast(p + v * .002, v, 80)[0] is None for p in pts) / len(pts), 2))
    out[d] = dict(t0=180, step=step, areas=res); up = [t for t, p in zip(ts, path) if p[1] > 0]
    print(d, 'upp', up[0] // 60, up[0] % 60, 'ned', up[-1] // 60, up[-1] % 60, 'max el', max(p[1] for p in path))
    for a, r in res.items():
        r = np.array(r); on = ts[r >= .5]; anyt = ts[r > .1]; print('  ', a, 'h>=50%:', round((r >= .5).sum() * step / 60, 1), 'h>10%:', round((r > .1).sum() * step / 60, 1), 'yt-timmar', round(r.sum() * step / 60, 1), 'fönster', [f'{t // 60}:{t % 60:02d}' for t in (anyt[[0, -1]] if len(anyt) else [])], ''.join(str(min(9, int(x * 10))) for x in r[::3]))
json.dump(out, open('sun_study.json', 'w'))
# quantities
def area(sel, up=None):
    s = 0
    for (l, m), b in BUCKETS.items():
        if not sel(l, m): continue
        v, _, _, f = b.arrays(); n = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]) / 2; a = np.linalg.norm(n, axis=1); u = n / (a[:, None] + 1e-12); s += a[up(u)].sum() if up else a.sum()
    return round(float(s), 1)
top = lambda u: u[:, 2] > .99
print('trägolv NV', area(lambda l, m: m == 'floor' and l == 'G_new', top), 'övre', area(lambda l, m: m == 'floor' and l == 'U_new', top), 'terrakotta hall', area(lambda l, m: m == 'terracotta' and l == 'G_new', top), 'vinter', area(lambda l, m: m == 'terracotta' and l == 'S_win', top), 'gamla', area(lambda l, m: m == 'floor' and l == 'S_old', top))
print('glas vinter tak', area(lambda l, m: m == 'glassr') / 2, 'gavlar', area(lambda l, m: m == 'glass' and l == 'S_win') / 2, 'fönster nya', (area(lambda l, m: m == 'glass' and l in ('G_new', 'U_new'))) / 2)
O = house; per = 2 * (8.6 + 6.8); print('fasad nya huset brutto', round(per * house.HW + 6.8 * 3.4 * O.T32, 1), 'öppningar', round(sum((b - a) * (d - c) for L in (O.OPN, O.OPS, O.OPW, O.OPE) for a, b, c, d in L), 1), 'tak nya', round(2 * 9.4 * (3.4 + .45) / math.cos(math.radians(32)), 1))
