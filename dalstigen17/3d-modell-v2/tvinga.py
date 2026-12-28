# tvinga.py : planes and vertices near a change also get new light, so contact shadows are right even where the surface itself is unchanged
import numpy as np
RUM = [((5.96, 9.2), (-12.05, -9.70), (-.05, 2.52))]   # laundry (the stair window gains only about 6 % of its area, too little to see)
INNE = ('G_new', 'F_new', 'U_new', 'F_up')
def rutor(C):
    n, e1, a0, a1, b0, b1, d = C[:, 0:3], C[:, 3:6], C[:, 6], C[:, 7], C[:, 8], C[:, 9], C[:, 10]; e2 = np.cross(n, e1)
    return n, e1, e2, a0, a1, b0, b1, d
def tvinga(FC, B, ci, vi):
    ci, vi = ci.copy(), vi.copy(); k = 0
    for i, c in enumerate(FC):
        if c['l'] not in INNE: continue
        P = np.array([c['e1'] * a + c['e2'] * b + c['n'] * c['d'] for a in (c['a0'], c['a1']) for b in (c['b0'], c['b1'])]); lo, hi = P.min(0), P.max(0); m = (lo + hi) / 2
        for r in RUM:
            if all(hi[j] > r[j][0] + .01 and lo[j] < r[j][1] - .01 for j in range(3)) and all(r[j][0] - .06 <= m[j] <= r[j][1] + .06 for j in range(3)): k += ci[i] >= 0; ci[i] = -1; break
    lay = np.array([x.split('|')[0] for x in B['VM']]); P = B['P']
    for r in RUM: vi[np.isin(lay, INNE) & np.all([(P[:, j] > r[j][0]) & (P[:, j] < r[j][1]) for j in range(3)], 0)] = -1
    print('forced planes', k); return ci, vi
