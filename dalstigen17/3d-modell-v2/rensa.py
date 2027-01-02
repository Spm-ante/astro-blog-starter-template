# rensa.py : in newly baked planes, texels that only get a faint leak of light are hidden behind something; blank them so lmfix fills them like the rest
import sys, numpy as np, prep; from scipy.ndimage import uniform_filter; from delmatch import match; from tvinga import tvinga
G = float(sys.argv[1]) if len(sys.argv) > 1 else .10
prep.model(); FC, v, H = prep.split(); A, B, ci, vi = match('../gml.npz', '../ny.npz'); ci, vi = tvinga(FC, B, ci, vi)
R = {s: np.nan_to_num(np.load(f'bake/{s}_lm_raw.npy')).reshape(H, prep.AW, 3) for s in ('S0', 'S1', 'S2', 'S3', 'S4', 'S5')}; T = sum(R[s].mean(-1) / max(R[s].mean(), 1e-9) for s in ('S0', 'S1', 'S2', 'S3')); n = tot = 0
for i in np.nonzero(ci < 0)[0]:
    c = FC[i]; sl = (slice(c['y'], c['y'] + c['ph']), slice(c['x'], c['x'] + c['pw'])); t = T[sl]
    if (t > 1e-6).sum() < 12: continue
    k = min(3, *t.shape); u = uniform_filter(t, k, mode='nearest'); ref = np.percentile(u[t > 1e-6], 75); d = u < G * ref; n += int((d & (t > 1e-6)).sum()); tot += d.size
    for s in R: R[s][sl][d] = 0
for s in R: np.save(f'bake/{s}_lm_raw.npy', R[s].astype(np.float32))
print('blanked', n, 'of', tot)
# denoise the whole map at once, as the full bake does: padded small pieces get streaks along their edges
import pyoidn, os
RAW = sys.argv[2]
def dn(a):
    d = pyoidn.Device(); d.commit(); f = pyoidn.Filter(d, 'RTLightmap'); a = np.ascontiguousarray(a, np.float32); o = np.zeros_like(a); f.set_image('color', a, pyoidn.OIDN_FORMAT_FLOAT3, a.shape[1], a.shape[0]); f.set_image('output', o, pyoidn.OIDN_FORMAT_FLOAT3, a.shape[1], a.shape[0]); f.commit(); f.execute(); return o
for s in R:
    o = dn(np.nan_to_num(np.load(f'{RAW}/{s}_lm_raw.npy')).reshape(H, prep.AW, 3)); L = np.load(f'bake/{s}_lm.npy').reshape(H, prep.AW, 3)
    for i in np.nonzero(ci < 0)[0]: c = FC[i]; sl = (slice(c['y'], c['y'] + c['ph']), slice(c['x'], c['x'] + c['pw'])); L[sl] = o[sl]
    np.save(f'bake/{s}_lm.npy', L)
print('denoised')
