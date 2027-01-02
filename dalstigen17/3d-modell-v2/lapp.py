# lapp.py base.npz patch.npz x0,y0,x1,y1 : puts a separately rendered part into a finished linear picture, soft edge
import sys, numpy as np
b, p, r = np.load(sys.argv[1]), np.load(sys.argv[2]), [float(a) for a in sys.argv[3].split(',')]; h, w = b['den'].shape[:2]; F = 14
yy, xx = np.mgrid[0:h, 0:w]; d = lambda a, lo, hi, n: np.minimum(np.where(lo <= 0, 1e9, a - lo * n - 3), np.where(hi >= 1, 1e9, hi * n - 3 - a))
k = np.clip(np.minimum(d(xx, r[0], r[2], w), d(yy, r[1], r[3], h)) / F, 0, 1)[..., None]; k = k * k * (3 - 2 * k)
i = k[..., 0] >= 1; e = (k[..., 0] > 0) & ~i; print('edge difference', round(float(np.abs(b['den'][e] - p['den'][e]).mean() / b['den'][e].mean()), 3), 'part', round(float(i.mean()), 3))
np.savez_compressed(sys.argv[1], **{n: (b[n] * (1 - k) + p[n] * k).astype(np.float16) for n in ('den', 'raw')})
