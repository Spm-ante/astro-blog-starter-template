# tvinga.py : planes and vertices near a change also get new light, so contact shadows are right even where the surface itself is unchanged
import numpy as np
RUM = [((3.55, 8.85), (-5.62, .06), (-.10, 3.40)),      # winter garden: new posts, beams and rods
       ((1.05, 9.15), (-12.05, -5.75), (-.05, 2.52)),   # ground floor of the new house: ground and walls outside its windows are new
       ((.70, 9.50), (-12.40, -12.22), (-.60, 3.10)), ((9.32, 9.50), (-12.40, -5.40), (-.60, 5.10))]   # south and east facades behind the retaining wall
ZON = []
TAK = [((3.4, 9.0), (-5.75, 1.0), (2.2, 3.4))]          # tiles of the old house beside the glass roof
def rutor(C):
    n, e1, a0, a1, b0, b1, d = C[:, 0:3], C[:, 3:6], C[:, 6], C[:, 7], C[:, 8], C[:, 9], C[:, 10]; e2 = np.cross(n, e1)
    return n, e1, e2, a0, a1, b0, b1, d
def tvinga(FC, B, ci, vi):
    ci, vi = ci.copy(), vi.copy(); k = 0
    for i, c in enumerate(FC):
        P = np.array([c['e1'] * a + c['e2'] * b + c['n'] * c['d'] for a in (c['a0'], c['a1']) for b in (c['b0'], c['b1'])]); lo, hi = P.min(0), P.max(0); m = (lo + hi) / 2; ror = lambda r: all(hi[j] > r[j][0] - .001 and lo[j] < r[j][1] + .001 for j in range(3))
        if any(ror(r) and all(r[j][0] - .06 <= m[j] <= r[j][1] + .06 for j in range(3)) for r in RUM) or any(ror(r) for r in ZON): k += ci[i] >= 0; ci[i] = -1
    P = B['P']
    for r in RUM + TAK: vi[np.all([(P[:, j] > r[j][0]) & (P[:, j] < r[j][1]) for j in range(3)], 0)] = -1
    print('forced planes', k); return ci, vi
