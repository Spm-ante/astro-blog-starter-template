# tvinga.py : planes and vertices near a change also get new light, so contact shadows are right even where the surface itself is unchanged
import numpy as np
RUM = [((5.90, 9.20), (-12.05, -10.30), (2.80, 5.45)), ((1.05, 6.10), (-12.05, -9.20), (2.80, 7.00)), ((3.70, 9.15), (-10.50, -9.15), (2.80, 5.35)),   # shower room, bedroom 3, passage
       ((5.96, 9.20), (-12.05, -9.70), (-.05, 2.52)), ((5.90, 9.15), (-9.68, -5.75), (-.05, 2.52)), ((1.05, 5.90), (-6.60, -5.75), (-.05, 2.52)),
       ((1.05, 4.90), (-9.25, -5.75), (2.80, 7.00)), ((4.90, 8.15), (-9.25, -5.75), (2.80, 7.00)), ((2.95, 8.76), (.14, 5.36), (-.05, 2.46))]   # bedrooms with roof windows, kitchen with the wider window; laundry, hall, storage wall
ZON = [((5.84, 6.10), (-12.0, -10.4), (2.80, 5.40)), ((3.70, 3.95), (-12.0, -9.2), (2.80, 7.00)), ((7.60, 7.72), (-6.8, -5.8), (2.80, 5.0))]          # walls that moved: every plane that touches them
INNE = ('G_new', 'F_new', 'U_new', 'F_up', 'S_old', 'F_old')
TAK = [((0.4, 9.8), (-5.70, -5.02), (4.7, 5.5)), ((0.4, 9.8), (-12.78, -12.10), (4.7, 5.5)), ((2.1, 3.1), (-8.0, -6.5), (5.5, 7.2)), ((5.85, 6.85), (-8.0, -6.5), (5.5, 7.2))]   # tiles beside the snow guards and the roof windows
def rutor(C):
    n, e1, a0, a1, b0, b1, d = C[:, 0:3], C[:, 3:6], C[:, 6], C[:, 7], C[:, 8], C[:, 9], C[:, 10]; e2 = np.cross(n, e1)
    return n, e1, e2, a0, a1, b0, b1, d
def tvinga(FC, B, ci, vi):
    ci, vi = ci.copy(), vi.copy(); k = 0
    for i, c in enumerate(FC):
        if c['l'] not in INNE: continue
        P = np.array([c['e1'] * a + c['e2'] * b + c['n'] * c['d'] for a in (c['a0'], c['a1']) for b in (c['b0'], c['b1'])]); lo, hi = P.min(0), P.max(0); m = (lo + hi) / 2; ror = lambda r: all(hi[j] > r[j][0] + .01 and lo[j] < r[j][1] - .01 for j in range(3))
        if any(ror(r) and all(r[j][0] - .06 <= m[j] <= r[j][1] + .06 for j in range(3)) for r in RUM) or any(ror(r) for r in ZON): k += ci[i] >= 0; ci[i] = -1
    lay = np.array([x.split('|')[0] for x in B['VM']]); P = B['P']
    for r in RUM: vi[np.isin(lay, INNE) & np.all([(P[:, j] > r[j][0]) & (P[:, j] < r[j][1]) for j in range(3)], 0)] = -1
    for r in TAK: vi[(lay == 'R_new') & np.all([(P[:, j] > r[j][0]) & (P[:, j] < r[j][1]) for j in range(3)], 0)] = -1
    print('forced planes', k); return ci, vi
