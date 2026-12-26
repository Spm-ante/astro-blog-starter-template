# delmatch.py : which planes and vertices are unchanged between two versions (light can be kept) and which need new light
import numpy as np
from scipy.spatial import cKDTree
def match(gp, np_, near=.0):
    A, B = np.load(gp), np.load(np_); key = lambda D: [(m, *np.round(c[:13], 3)) for m, c in zip(D['CM'], D['C'])]
    old = {k: i for i, k in enumerate(key(A))}; ci = np.array([old.get(k, -1) for k in key(B)]); vi = np.full(len(B['P']), -1)
    for m in np.unique(B['VM']):
        a, b = np.nonzero(A['VM'] == m)[0], np.nonzero(B['VM'] == m)[0]
        if not len(a): continue
        d, j = cKDTree(np.c_[A['P'][a], A['N'][a] * .02]).query(np.c_[B['P'][b], B['N'][b] * .02], distance_upper_bound=.0006); ok = np.isfinite(d); vi[b[ok]] = a[j[ok]]
    return A, B, ci, vi
if __name__ == '__main__':
    A, B, ci, vi = match('../gml.npz', '../ny.npz'); n = ci < 0; print('new planes', n.sum(), 'of', len(ci)); q, k = np.unique(B['CM'][n], return_counts=True); print(dict(zip(q.tolist(), k.tolist())))
    print('texels new', int((B['C'][n][:, 11] * B['C'][n][:, 12]).sum()), 'of', int((B['C'][:, 11] * B['C'][:, 12]).sum())); w = vi < 0; q, k = np.unique(B['VM'][w], return_counts=True); print('new vertices', w.sum(), dict(zip(q.tolist(), k.tolist())))
