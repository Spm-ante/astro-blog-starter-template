# ground points that lie under another surface (rock, wall, slab, the other ground layer) get no light at all and spread black
# over the visible triangles they belong to. They take the light of the nearest lit ground points instead. Run after lmfix, before export.
import numpy as np, prep, os
from scipy.spatial import cKDTree
prep.model(); charts, vtx, h = prep.split(); S = range(6); vx = [np.nan_to_num(np.load(f'bake/S{k}_vx.npy')) for k in S]; I = []; V = []; o = 0
for q in vtx:
    n = len(q['V'])
    if q['l'] == 'SITE' and q['m'] in ('grass', 'forest'): I.append(np.arange(o, o + n)); V.append(q['V'])
    o += n
assert o == len(vx[0]); I = np.concatenate(I); V = np.concatenate(V); e = sum(vx[k][I].sum(-1) for k in range(4)); bad = e < .02; ok = ~bad
D, J = cKDTree(V[ok]).query(V[bad], k=4); w = 1 / (D + .05) ** 2; w *= D < 4; w /= np.maximum(w.sum(1, keepdims=True), 1e-9)
os.makedirs('bake/vx_fore_marklag', exist_ok=True)
for k in S:
    f = f'bake/vx_fore_marklag/S{k}.npy'
    if not os.path.exists(f): np.save(f, vx[k])
    vx[k][I[bad]] = (vx[k][I[ok]][J] * w[..., None]).sum(1); np.save(f'bake/S{k}_vx.npy', vx[k])
print('ground points', len(I), 'dark', int(bad.sum()), 'still dark', int((sum(vx[k][I].sum(-1) for k in range(4)) < .02).sum()))
