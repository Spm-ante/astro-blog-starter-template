# Denoise the baked light over whole planes instead of piece by piece, so that wall segments meet without seams.
from lib import *; import prep, pyoidn, time, sys, os
from scipy.ndimage import distance_transform_edt, map_coordinates, gaussian_filter
B = 'bake'; W, H, VW, VH, nv = np.load(f'{B}/meta.npy').astype(int); prep.model(); charts, _, h = prep.split(); assert h == H
dens = np.array([c['pw'] / max(1e-6, c['a1'] - c['a0']) for c in charts]); area = np.array([(c['a1'] - c['a0']) * (c['b1'] - c['b0']) for c in charts]); o_ = np.argsort(-area)[:12]; print('native px/m', np.round(np.percentile(dens, [5, 50, 95]), 1), 'largest', np.round(dens[o_], 1), flush=True); G = {}
for i, c in enumerate(charts): G.setdefault((*np.round(c['n'], 3), round(float(c['d']) / .004)), []).append(i)
planes = []   # split groups into parts that actually touch, so that distant pieces do not waste space
for ids in G.values():
    left = set(ids)
    while left:
        part = [left.pop()]; q = list(part)
        while q:
            a = charts[q.pop()]
            for j in list(left):
                b = charts[j]
                if a['a0'] - .06 < b['a1'] and b['a0'] - .06 < a['a1'] and a['b0'] - .06 < b['b1'] and b['b0'] - .06 < a['b1']: left.discard(j); part.append(j); q.append(j)
        planes.append(part)
sz = []
for p in planes: a0, b0 = min(charts[i]['a0'] for i in p), min(charts[i]['b0'] for i in p); a1, b1 = max(charts[i]['a1'] for i in p), max(charts[i]['b1'] for i in p); big = max(p, key=lambda i: area[i]); d = min(float(dens[big]) * .5, 900 / max(a1 - a0, b1 - b0)); sz.append((a0, b0, d, max(4, math.ceil((a1 - a0) * d)), max(4, math.ceil((b1 - b0) * d))))
M = 6; AW = 3072; pos, AH = prep.pack([(s[3] + 2 * M, s[4] + 2 * M) for s in sz], AW); print('planes', len(planes), 'of', len(charts), 'atlas', AW, AH, flush=True)
def dn(a): d = pyoidn.Device(); d.commit(); f = pyoidn.Filter(d, 'RTLightmap'); a = np.ascontiguousarray(a, np.float32); o = np.zeros_like(a); f.set_image('color', a, pyoidn.OIDN_FORMAT_FLOAT3, a.shape[1], a.shape[0]); f.set_image('output', o, pyoidn.OIDN_FORMAT_FLOAT3, a.shape[1], a.shape[0]); f.commit(); f.execute(); return o
def bin_(im, h, w):   # area average down to h x w (keeps noise independent per pixel), bilinear only when growing
    from PIL import Image
    H_, W_ = im.shape[:2]; f = Image.BOX if (h <= H_ and w <= W_) else Image.BILINEAR; return np.stack([np.asarray(Image.fromarray(im[..., k].astype(np.float32)).resize((w, h), f)) for k in range(3)], -1)
def samp(im, x, y): return np.stack([map_coordinates(im[..., k], [y, x], order=1, mode='nearest') for k in range(3)], -1)
# texels buried in other parts get no light in any set: give them the light of the visible surface beside them, otherwise they darken its edge
from scipy.ndimage import binary_dilation, binary_erosion
DARK = sum(np.nan_to_num(np.load(f'{B}/S{k}_lm_raw.npy')).reshape(H, W, 3).sum(-1) for k in range(6)) < 1e-5; FILL = []; nf_ = 0
from PIL import Image as Im_, ImageDraw as Dr_
for c in charts:   # texels outside the piece itself (above the roof line of a gable wall, say) see the sky: they are not part of it either
    w_, h_ = c['pw'], c['ph']; m_ = Im_.new('1', (w_ * 2, h_ * 2)); d_ = Dr_.Draw(m_); uv = np.asarray(c['uv'], float) * [w_ * 2, h_ * 2]
    for t in c['F']: d_.polygon([tuple(x) for x in uv[t]], fill=1, outline=1)
    i_ = np.asarray(m_).reshape(h_, 2, w_, 2).mean((1, 3)) >= .5
    if i_.any(): DARK[c['y']:c['y'] + h_, c['x']:c['x'] + w_] |= ~i_
for c in charts:
    k = DARK[c['y']:c['y'] + c['ph'], c['x']:c['x'] + c['pw']]; f = None
    if k.any() and not k.all():
        nf_ += 1; f = [(k, distance_transform_edt(k, return_distances=False, return_indices=True))]
        for r in (4, 2, 1, 0):
            g = binary_dilation(k, iterations=r) if r else k
            if (~g).sum() > .25 * (~k).sum(): break
        f.append((g, distance_transform_edt(g, return_distances=False, return_indices=True)))
    FILL.append(f)
print('charts with buried parts', nf_, flush=True)
def fill(im, j, sg):
    for c, f in zip(charts, FILL):
        if f is None: continue
        k, ix = f[j]; sl = (slice(c['y'], c['y'] + c['ph']), slice(c['x'], c['x'] + c['pw'])); q = im[sl]
        if f[0][0].mean() > .85 and not binary_erosion(~f[0][0], iterations=2).any():   # only a thin edge is visible: its texels are half buried, so use the light of the brightest of them
            v = q[~f[0][0]]; y_ = v.sum(1); im[sl] = v[y_ >= np.percentile(y_, 80)].mean(0); continue
        q = q[ix[0], ix[1]]
        if sg: q = np.where(k[..., None], gaussian_filter(q, (sg, sg, 0), mode='nearest'), q)
        im[sl] = q
    return im
idx = None
for s in sys.argv[1].split(','):
    t0 = time.time(); R = np.load(f'{B}/{s}_lm_raw.npy').reshape(H, W, 3); R = fill(np.nan_to_num(R).copy(), 0, 0); A = np.zeros((AH, AW, 3), np.float32); ms = np.zeros((AH, AW), bool)
    for p, (a0, b0, d, w, hh), (X, Y) in zip(planes, sz, pos):
        for i in p:
            c = charts[i]; x0, x1 = round((c['a0'] - a0) * d), max(round((c['a0'] - a0) * d) + 1, round((c['a1'] - a0) * d)); y0, y1 = round((c['b0'] - b0) * d), max(round((c['b0'] - b0) * d) + 1, round((c['b1'] - b0) * d)); q = bin_(R[c['y']:c['y'] + c['ph'], c['x']:c['x'] + c['pw']], y1 - y0, x1 - x0); sl = (slice(Y + M + y0, Y + M + y0 + q.shape[0]), slice(X + M + x0, X + M + x0 + q.shape[1])); A[sl] = q; ms[sl] = True
    if idx is None: idx = distance_transform_edt(~ms, return_distances=False, return_indices=True)
    A = dn(A[idx[0], idx[1]]); O_ = np.zeros((H, W, 3), np.float32)
    for p, (a0, b0, d, w, hh), (X, Y) in zip(planes, sz, pos):
        for i in p: c = charts[i]; xs = X + M + (c['a0'] - a0 + (np.arange(c['pw']) + 0) / max(1, c['pw'] - 1) * (c['a1'] - c['a0'])) * d - .5; ys = Y + M + (c['b0'] - b0 + (np.arange(c['ph']) + 0) / max(1, c['ph'] - 1) * (c['b1'] - c['b0'])) * d - .5; xx, yy = np.meshgrid(xs, ys); O_[c['y']:c['y'] + c['ph'], c['x']:c['x'] + c['pw']] = samp(A, xx, yy)
    L = np.load(f'{B}/{s}_lm.npy').reshape(H, W, 3); L = fill(np.maximum(np.nan_to_num(L), 0).copy(), 1, 2); F_ = np.zeros_like(O_); e = 1e-5
    for c in charts:
        sl = (slice(c['y'], c['y'] + c['ph']), slice(c['x'], c['x'] + c['pw'])); q, l = np.maximum(O_[sl], 0), L[sl]; g = lambda x: gaussian_filter(x, (5, 5, 0), mode='nearest'); F_[sl] = l * np.clip((g(q) + e) / (g(l) + e), .5, 2)
    np.save(f'{B}/{s}_lm2.npy', F_); print(s, round(time.time() - t0, 1), 's', flush=True)
