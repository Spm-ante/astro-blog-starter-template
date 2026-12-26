# Baked model -> raw buffers + manifest for build_glb.mjs, lightmap images, textures, zones.
from lib import *; import prep, furn, site_, mats, json, os, sys
from PIL import Image
B, O = 'bake', 'web/data'; os.makedirs(O, exist_ok=True); os.makedirs('web/raw', exist_ok=True); SN = ['S0', 'S1', 'S2', 'S3', 'S4', 'S5']; W, H, VW, VH, nv = np.load(f'{B}/meta.npy').astype(int); have = [s for s in SN if os.path.exists(f'{B}/{s}_vx.npy') and os.path.exists(f'{B}/{s}_lm.npy') and np.load(f'{B}/{s}_vx.npy', mmap_mode='r').shape[0] == nv]; pick = lambda s, k: np.load(f"{B}/{s if s in have else have[-1]}_{k}.npy"); print('sets', have)
prep.model(); charts, vtx, h = prep.split(); assert h == H and sum(len(q['V']) for q in vtx) == nv, (h, H, nv)
lumw = np.array([.2126, .7152, .0722]); L2 = lambda s: (lambda q: np.load(q) if os.path.exists(q) and os.path.getmtime(q) > os.path.getmtime(q.replace('_lm2', '_lm_raw')) else pick(s, 'lm'))(f"{B}/{s if s in have else have[-1]}_lm2.npy"); LM = [L2(s).reshape(H, W, 3) for s in SN]; RAW = [pick(s, 'lm_raw') for s in SN]; VX = [np.nan_to_num(pick(s, 'vx')) for s in SN]
# the porch soffit (cut away below) left a dark mark in the baked kitchen and bedroom ceilings: fill it from the ceiling around it
from scipy.ndimage import distance_transform_edt, gaussian_filter
for c in charts:
    if c['l'] != 'S_old' or c['m'] not in ('ceil', 'ceilp', 'lime'): continue
    sl = (slice(c['y'], c['y'] + c['ph']), slice(c['x'], c['x'] + c['pw'])); a = np.linspace(c['a0'], c['a1'], c['pw']); b = np.linspace(c['b0'], c['b1'], c['ph']); aa, bb = np.meshgrid(a, b); P_ = aa[..., None] * np.asarray(c['e1']) + bb[..., None] * np.asarray(c['e2']) + np.asarray(c['n']) * c['d']; x_, y_, z_ = P_[..., 0], P_[..., 1], P_[..., 2]
    ms_ = (y_ > 4.12) & (y_ < 5.6) & (z_ > (2.12 if c['m'] != 'lime' else 2.17)) & ((np.abs(x_ - 6.0) < .45) | (np.abs(x_ - 3.0) < .45))
    if not ms_.any() or ms_.mean() > .97: continue
    ix_ = distance_transform_edt(ms_, return_distances=False, return_indices=True)
    for L in LM + RAW: q = L.reshape(H, W, 3)[sl]; f_ = q[ix_[0], ix_[1]]; g_ = np.stack([gaussian_filter(f_[..., k], 4, mode='nearest') for k in range(3)], -1); L.reshape(H, W, 3)[sl] = np.where(ms_[..., None], g_, q)
# cloth lying on cloth got black patches where the two layers touch: lift them to the light around them (pieces here, vertices further down)
from scipy.spatial import cKDTree as KD_
CL = ('throw', 'linen', 'check', 'curtain'); cP, cN, cL, o9 = [], [], [], 0
for q in vtx:
    n = len(q['V'])
    if q['l'] != 'SITE' and q['m'].startswith(CL): cP.append(q['V']); cN.append(np.nan_to_num(q['N'])); cL.append(np.stack([v[o9:o9 + n] @ lumw for v in VX], 1))
    o9 += n
cP, cN, cL = map(np.concatenate, (cP, cN, cL)); cN /= np.linalg.norm(cN, axis=1, keepdims=True) + 1e-9; cT = KD_(cP); nc_ = 0; bed_ = [np.concatenate([v[o_:o_ + len(q['V'])] for q, o_ in zip(vtx, np.cumsum([0] + [len(q['V']) for q in vtx])) if q['l'] == 'F_up' and q['m'].startswith(CL)]).sum(0) for v in VX]; VXc = [b_ / max(1e-9, b_ @ lumw) for b_ in bed_]
from scipy.ndimage import gaussian_filter as GF_, binary_erosion as BE_
for c in charts:
    if c['l'] == 'SITE' or not c['m'].startswith(CL): continue
    j = np.array(cT.query_ball_point(np.asarray(c['V']).mean(0), .5), int); j = j[(cN[j] @ np.asarray(c['n'], float) > .6) & (cL[j].sum(1) > 1e-6)] if len(j) else j
    if len(j) < 8: continue
    sl = (slice(c['y'], c['y'] + c['ph']), slice(c['x'], c['x'] + c['pw'])); nc_ += 1; tot = sum(L.reshape(H, W, 3)[sl] @ lumw / max(1e-9, np.percentile(cL[j, s_], 60)) for s_, L in enumerate(LM)) / len(LM)
    ok = BE_(tot > .3, border_value=1)   # texels that see the room; the rest gets the light of its neighbours
    if ok.all(): continue
    for s_, (L, Rw) in enumerate(zip(LM, RAW)):
        q = L.reshape(H, W, 3)[sl]; T_ = .75 * np.percentile(cL[j, s_], 60) * VXc[s_]; w_ = ok[..., None].astype(float); num_, den_ = 1e-4 * T_[None, None], np.full(ok.shape + (1,), 1e-4)
        for sg in (2, 5, 12): k_ = {2: 1, 5: .05, 12: .002}[sg]; num_ = num_ + k_ * np.stack([GF_(q[..., k] * ok, sg) for k in range(3)], -1); den_ = den_ + k_ * GF_(ok.astype(float), sg)[..., None]
        m_ = GF_(ok.astype(float), 1.2)[..., None] * w_; L.reshape(H, W, 3)[sl] = q * m_ + num_ / den_ * (1 - m_); Rw.reshape(H, W, 3)[sl] = np.maximum(Rw.reshape(H, W, 3)[sl], 1e-3)
print('cloth charts lifted', nc_)
# a throw is lit partly per texel, partly per vertex: give both one smooth field so that no blocks show
PL = ('throw', 'check'); o9 = 0; pls = {}
for q in vtx:
    n = len(q['V'])
    if q['l'] != 'SITE' and q['m'].startswith(PL): pls.setdefault((q['l'], q['m']), []).append((slice(o9, o9 + n), q['V'], np.nan_to_num(q['N'])))
    o9 += n
for key, qs in pls.items():
    idx = np.concatenate([np.arange(s.start, s.stop) for s, _, _ in qs]); P_ = np.concatenate([v for _, v, _ in qs]); N_ = np.concatenate([n for _, _, n in qs]); E_ = np.stack([np.nan_to_num(v[idx]) for v in VX], 1); y_ = (E_ @ lumw).mean(1); tr = KD_(P_)
    d_, i_ = tr.query(P_, k=min(200, len(P_)), distance_upper_bound=.22); g_ = np.isfinite(d_); i_ = np.where(g_, i_, 0); top = np.nanpercentile(np.where(g_, y_[i_], np.nan), 85, axis=1); good = (N_[:, 2] > .2) & (y_ > .45 * top)
    if good.sum() < 20: continue
    tg = KD_(P_[good]); Eg = E_[good]; Ng = N_[good]
    def field(X, n):
        d, i = tg.query(X, k=min(60, len(Eg))); w = np.exp(-(d / .06) ** 2 / 2) * np.clip(np.einsum('ijk,ik->ij', Ng[i], n), .02, None) + 1e-9; return np.einsum('ij,ijsk->isk', w / w.sum(1, keepdims=True), Eg[i])
    up = np.nonzero(N_[:, 2] > .2)[0]; f_ = field(P_[up], N_[up])
    for s_, v in enumerate(VX): v[idx[up]] = f_[:, s_]
    for c in charts:
        if (c['l'], c['m']) != key or c['n'][2] < .2: continue
        sl = (slice(c['y'], c['y'] + c['ph']), slice(c['x'], c['x'] + c['pw'])); uv, V_ = np.asarray(c['uv'], float), np.asarray(c['V'], float); yy, xx = np.mgrid[0:c['ph'], 0:c['pw']]; A_ = np.c_[uv, np.ones(len(uv))]; M_ = np.linalg.lstsq(A_, V_, rcond=None)[0]; X = np.c_[xx.ravel() / max(1, c['pw'] - 1), yy.ravel() / max(1, c['ph'] - 1), np.ones(xx.size)] @ M_
        f_c = field(X, np.repeat(np.asarray(c['n'], float)[None], len(X), 0)).reshape(c['ph'], c['pw'], len(VX), 3)
        for s_, L in enumerate(LM): L.reshape(H, W, 3)[sl] = f_c[:, :, s_]
    print('throw field', key, len(up), 'good', int(good.sum()))
nu_ = 0
for q in vtx:   # the same for cloth undersides outside the charts (sheets only, closed cushions stay whole)
    if q['l'] == 'SITE' or not q['m'].startswith(PL + ('linen',)) or not len(q['F']): continue
    V, F = q['V'], q['F']; _, iv = np.unique(np.round(V, 4), axis=0, return_inverse=True); c_ = prep.comps(iv.reshape(-1)[F], iv.max() + 1); P = V[F]; n_ = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]) / 2; a_ = np.linalg.norm(n_, axis=1); k_ = c_.max() + 1
    net = np.bincount(c_, n_[:, 2], k_) / np.maximum(1e-12, np.bincount(c_, a_, k_)); lo_, hi_ = np.full((k_, 3), 1e9), np.full((k_, 3), -1e9); np.minimum.at(lo_, c_, P.min(1)); np.maximum.at(hi_, c_, P.max(1)); big = q['m'].startswith(PL) | ((hi_ - lo_)[:, :2].min(1) > .8)   # pillows are smaller and stay whole
    dn = (net[c_] < -.3) & big[c_] & ((n_[:, 2] < -.2 * a_) | ~np.array([q['m'].startswith(PL)])[0]); nu_ += int(dn.sum()); q['F'] = F[~dn]
print('cloth undersides removed', nu_)
# ---- lightmaps: per chart keep / cull, dilate, encode sqrt(E / R)
tot = sum(r.sum(-1) for r in RAW); mask = np.zeros((H, W), bool); keep = []
for c in charts:
    sl = (slice(c['y'], c['y'] + c['ph']), slice(c['x'], c['x'] + c['pw'])); k = tot[sl].mean() > 2e-4 and not (c['l'] != 'SITE' and c['m'].startswith(PL) and c['n'][2] < -.5); keep.append(k); mask[sl] = k
print('charts kept', sum(keep), 'of', len(charts)); R = [round(float(max(.05, np.percentile(L[mask], 99.7) * 1.15)), 3) for L in LM]
# luminance per set, scaled per chart, lossless (three sets per picture); one shared colour picture
Ls = np.stack([np.clip(L @ lumw, 0, None) for L in LM], -1); lt = [(LM[k][mask].mean(0) / max(1e-9, (LM[k][mask] @ lumw).mean())).tolist() for k in range(6)]; cs_ = sum(LM[k] / np.array(lt[k]) for k in range(6)); cl = np.maximum(cs_ @ lumw, 1e-7)
def dil(a, n=2):
    w = mask.astype(float)
    for _ in range(n):
        S8 = ((0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)); d = sum(np.roll(w, q, (0, 1)) for q in S8); m_ = sum(np.roll(a * w[..., None], q, (0, 1)) for q in S8); a = np.where(w[..., None] > 0, a, m_ / np.maximum(d, 1)[..., None]); w = np.maximum(w, d > 0)
    return a
A = np.zeros_like(Ls); rects = []; from scipy.ndimage import gaussian_filter
Cc = np.ones((H, W, 3))
for c, k in zip(charts, keep):
    if not k: continue
    sl = (slice(c['y'], c['y'] + c['ph']), slice(c['x'], c['x'] + c['pw'])); q = Ls[sl]; m_ = np.maximum(q.reshape(-1, 6).max(0), 1e-6); A[sl] = np.sqrt(q / m_); rects.append([c['x'], c['y'], c['pw'], c['ph']] + [float(f'{v:.4g}') for v in m_])
    g = np.stack([gaussian_filter(cs_[sl][..., j], 3, mode='nearest') for j in range(3)], -1); Cc[sl] = g / np.maximum(g @ lumw, 1e-7)[..., None]
A = dil(A); Cc = dil(Cc); by8 = lambda a: (np.clip(a, 0, 1)[::-1] * 255 + .5).astype(np.uint8)
for n_, ch in (('a', slice(0, 3)), ('b', slice(3, 6))): Image.fromarray(by8(A[..., ch])).save(f'{O}/lm_{n_}.webp', lossless=True, quality=70, method=4)
Image.fromarray(by8(Cc / 2.0)).save(f'{O}/lm_farg.webp', quality=92, method=5); print('lm MB', [round(os.path.getsize(f'{O}/lm_{n_}.webp') / 1e6, 2) for n_ in ('a', 'b', 'farg')], 'rutor', len(rects)); [os.remove(f'{O}/{f}') for f in os.listdir(O) if f.startswith('lm_S')]
# ---- vertex light: six luminances + one chroma
VT = np.stack(VX, 1); lum = VT @ lumw; tint = [(VT[:, k][lum[:, k] < 50].mean(0) / max(1e-6, (VT[:, k][lum[:, k] < 50] @ lumw).mean())).tolist() for k in range(6)]; RV = [round(float(max(.05, np.percentile(lum[:, k][lum[:, k] > 0], 99.2))), 3) for k in range(6)]; print('R lm', R, 'R vtx', RV, 'tint', np.round(tint, 2).tolist())
rel = VT / (np.array(tint)[None] * 1.0); num = rel.sum(1); L_ = np.maximum(num @ lumw, 1e-6)
# ---- remove sampling noise: average with near neighbours on the same kind of surface; colour over a wider reach
from scipy.spatial import cKDTree
flip = []; TURN = {'porcelain', 'oak', 'pine', 'red', 'green', 'brass'}
for q in vtx:
    fl = np.zeros(len(q['V']), bool)
    if q['m'] in TURN and q['l'] != 'X':
        V, F = q['V'], q['F']; _, iv = np.unique(np.round(V, 4), axis=0, return_inverse=True); iv = iv.reshape(-1); c = prep.comps(iv[F], iv.max() + 1); P = V[F]; k = c.max() + 1; n_ = np.maximum(1, np.bincount(c, minlength=k)); cen = np.stack([np.bincount(c, P.mean(1)[:, i], k) / n_ for i in range(3)], 1); Q = P - cen[c][:, None]; vol = np.bincount(c, np.einsum('ij,ij->i', Q[:, 0], np.cross(Q[:, 1], Q[:, 2])) / 6, k); ar = np.bincount(c, np.linalg.norm(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]), axis=1) / 2, k); b = (vol < -.002 * ar ** 1.5) & (ar > .02)
        if b.any(): f = b[c]; F = F.copy(); F[f] = F[f][:, ::-1]; fl[np.unique(F[f])] = True; q['F'] = F; q['N'] = np.where(fl[:, None], -q['N'], q['N']); print('turned', q['l'], q['m'], int(b.sum()))
    flip.append(fl)
flip = np.concatenate(flip)
PV_ = np.concatenate([q['V'] for q in vtx]); NV_ = np.nan_to_num(np.concatenate([q['N'] for q in vtx])); NV_ /= np.linalg.norm(NV_, axis=1, keepdims=True) + 1e-9; skip = np.concatenate([np.full(len(q['V']), q['l'] == 'SITE' or q['m'] in prep.NOLIGHT) for q in vtx]); act = np.nonzero(~skip)[0]; tr = cKDTree(PV_[act]); dd, ii = tr.query(PV_[act], k=20, workers=2, distance_upper_bound=.30); ok = np.isfinite(dd); ii = np.where(ok, ii, 0); al = np.clip(np.einsum('ijk,ik->ij', NV_[act][ii], NV_[act]) - .55, 0, 1) * ok; lv = lum[act]; seen_ = (lv.sum(1) > 1e-6)
wl = al * np.exp(-(dd / .05) ** 2) * seen_[ii]; wl = np.where(ok, wl, 0); s_ = wl.sum(1); lum[act] = np.where(s_[:, None] > 1e-3, np.einsum('ij,ijk->ik', wl, lv[ii]) / np.maximum(s_, 1e-9)[:, None], lv)
for _ in range(3): na = num[act]; wc = np.where(ok, al * np.exp(-(dd / .16) ** 2), 0); s_ = wc.sum(1); num[act] = np.where(s_[:, None] > 1e-3, np.einsum('ij,ijk->ik', wc, na[ii]) / np.maximum(s_, 1e-9)[:, None], na)

fi = np.nonzero(flip)[0]
if len(fi):
    ok_ = act[(~flip[act]) & (lum[act].sum(1) > 1e-6)]; t2 = cKDTree(PV_[ok_]); d2, i2 = t2.query(PV_[fi], k=400, distance_upper_bound=1.6); g2 = np.isfinite(d2); i2 = np.where(g2, i2, 0); w2 = np.exp(-(np.where(g2, d2, 9) / .5) ** 2) * (np.clip(np.einsum('ijk,ik->ij', NV_[ok_][i2], NV_[fi]), 0, 1) ** 2 + 1e-3) * g2; w2 /= w2.sum(1, keepdims=True) + 1e-9; lum[fi] = .8 * np.exp(np.einsum('ij,ijk->ik', w2, np.log(np.maximum(lum[ok_][i2], 1e-5)))); num[fi] = np.einsum('ij,ijk->ik', w2, num[ok_][i2])
# 2. narrow wall strips between two pieces: take the light of the wall beside them
grp = {}
for c, k_ in zip(charts, keep): k_ and grp.setdefault((c['l'], c['m']), []).append(c)
o1 = 0; LMs = [L.reshape(H, W, 3) for L in LM]; LS = sum(LMs); cnt_ = 0
for q in vtx:
    n = len(q['V']); cs = grp.get((q['l'], q['m'])) if q['m'] in ('lime', 'sage_parl', 'pink_parl', 'green_parl', 'ochreint_parl', 'ceilp') else None
    if cs and q['l'] != 'SITE':
        best = np.full(n, 1e9)
        for c in cs:
            nn = np.asarray(c['n'], float); s1 = (np.asarray(NV_[o1:o1 + n]) @ nn > .99) & (np.abs(q['V'] @ nn - c['d']) < .004)
            if not s1.any(): continue
            a, b = q['V'] @ np.asarray(c['e1'], float), q['V'] @ np.asarray(c['e2'], float); ca, cb = np.clip(a, c['a0'] + .03, max(c['a0'] + .03, c['a1'] - .03)), np.clip(b, c['b0'] + .03, max(c['b0'] + .03, c['b1'] - .03)); d_ = np.hypot(a - ca, b - cb); j = np.nonzero(s1 & (d_ < .14) & (d_ < best))[0]
            if not len(j): continue
            x = c['x'] + np.round((ca[j] - c['a0']) / max(1e-6, c['a1'] - c['a0']) * (c['pw'] - 1)).astype(int); y = c['y'] + np.round((cb[j] - c['b0']) / max(1e-6, c['b1'] - c['b0']) * (c['ph'] - 1)).astype(int); v_ = np.stack([L[y, x] @ lumw for L in LMs], 1); g_ = v_.sum(1) > 1e-6; j, x, y, v_ = j[g_], x[g_], y[g_], v_[g_]; best[j] = d_[j]; lum[o1 + j] = v_; num[o1 + j] = v_.sum(1)[:, None] * np.median(num[act] / np.maximum(num[act] @ lumw, 1e-6)[:, None], 0); cnt_ += len(j)
    o1 += n
print('strip vertices', cnt_)
# painted flat pieces too narrow for a chart (strips over an arch, trims, door frames): one smooth light over all pieces in the same plane, and no dark ends where they run in behind something
PNT = ('lime', 'ceil', 'trimw', 'sage', 'pink', 'green', 'ochreint', 'nblue'); WHT = ('lime', 'ceil', 'trimw'); o1 = 0; key_ = {}
for q in vtx:
    n = len(q['V'])
    if q['l'] != 'SITE' and q['m'].startswith(PNT): j = np.arange(o1, o1 + n); [key_.setdefault((q['l'], q['m'], *kk), []).append(i) for i, kk in zip(j, np.c_[np.round(NV_[j] * 20), np.round(np.einsum('ij,ij->i', NV_[j], q['V']) / .004)].astype(int).tolist())]
    o1 += n
np_ = 0; hid0 = np.zeros(len(lum), bool)
for ids in key_.values():
    if len(ids) < 3: continue
    ids = np.array(ids); hid0[ids] = lum[ids].sum(1) < 1e-6; see = lum[ids].sum(1) > 2e-4
    if not see.any(): continue
    d_, i_ = cKDTree(PV_[ids[see]]).query(PV_[ids], k=min(90, int(see.sum())), distance_upper_bound=.6)
    if d_.ndim == 1: d_, i_ = d_[:, None], i_[:, None]
    g_ = np.isfinite(d_); w_ = np.where(g_, np.exp(-(np.where(g_, d_, 9) / .15) ** 2) + 1e-7, 0); t_ = w_.sum(1); h_ = t_ > 0; w_ = w_[h_] / t_[h_][:, None]; i_ = np.where(g_, i_, 0)[h_]; sl_, sn_ = lum[ids[see]], num[ids[see]]; lum[ids[h_]] = np.einsum('ij,ijk->ik', w_, sl_[i_]); num[ids[h_]] = np.einsum('ij,ijk->ik', w_, sn_[i_]); np_ += int(h_.sum())
print('painted pieces smoothed', np_)
# colour of the light on white pieces: from the white walls and ceilings around them, too few samples of their own
pc_, cc_, pn_, pl_ = [], [], [], []
for c, k_ in zip(charts, keep):
    if not k_ or c['l'] == 'SITE' or not c['m'].startswith(WHT): continue
    na_, nb_ = max(1, int((c['a1'] - c['a0']) / .3)), max(1, int((c['b1'] - c['b0']) / .3))
    for a in (np.arange(na_) + .5) / na_:
        for b in (np.arange(nb_) + .5) / nb_: pc_.append(np.asarray(c['e1']) * (c['a0'] + a * (c['a1'] - c['a0'])) + np.asarray(c['e2']) * (c['b0'] + b * (c['b1'] - c['b0'])) + np.asarray(c['n']) * (c['d'] + .05)); pn_.append(np.asarray(c['n'], float)); cc_.append(Cc[c['y'] + min(c['ph'] - 1, int(b * c['ph'])), c['x'] + min(c['pw'] - 1, int(a * c['pw']))]); pl_.append(cl[c['y'] + min(c['ph'] - 1, int(b * c['ph'])), c['x'] + min(c['pw'] - 1, int(a * c['pw']))])
wh_ = np.nonzero(np.concatenate([np.full(len(q['V']), q['l'] != 'SITE' and q['m'].startswith(WHT)) for q in vtx]))[0]; pc_, pn_ = np.array(pc_), np.array(pn_); d_, i_ = cKDTree(pc_).query(PV_[wh_] + NV_[wh_] * .05, k=80); r_ = pc_[i_] - PV_[wh_][:, None]; fr_ = (np.einsum('ijk,ik->ij', r_, NV_[wh_]) > -.02) & (np.einsum('ijk,ijk->ij', r_, pn_[i_]) < .08); w_ = (np.exp(-(d_ / .5) ** 2) + 1e-5) * np.where(fr_, 1, 1e-6) * np.clip(np.array(pl_)[i_] / (.3 * np.median(pl_)), 1e-4, 1) ** 2; w_ /= w_.sum(1, keepdims=True); ck_ = np.einsum('ij,ijk->ik', w_, np.array(cc_)[i_]); Lw_ = np.maximum(num[wh_] @ lumw, 1e-6)[:, None]; num[wh_] = Lw_ * (.2 * num[wh_] / Lw_ + .8 * ck_)
# cloth lying on cloth got black patches where the two layers touch: lift them to the light around them
CL = ('throw', 'linen', 'check', 'curtain'); cl_ = np.concatenate([np.full(len(q['V']), q['l'] != 'SITE' and q['m'].startswith(CL)) for q in vtx]); ci = np.nonzero(cl_ & (NV_[:, 2] > .1))[0]; tc = cKDTree(PV_[ci]); d3, i3 = tc.query(PV_[ci], k=120, distance_upper_bound=.35); g3 = np.isfinite(d3); i3 = np.where(g3, i3, 0); g3 &= np.einsum('ijk,ik->ij', NV_[ci][i3], NV_[ci]) > .6; lc = lum[ci]; g3 &= lc[i3].sum(-1) > 1e-6
for s_ in range(6): T_ = np.nanpercentile(np.where(g3, lc[..., s_][i3], np.nan), 60, axis=1); lum[ci, s_] = np.maximum(lc[:, s_], .75 * np.nan_to_num(T_))
L_ = np.maximum(num @ lumw, 1e-6); chroma = num / L_[:, None]; mu = np.median(chroma[act], 0); kc = np.clip(L_ / (np.percentile(L_[act], 25) + 1e-9), 0, 1)[:, None]; chroma = mu + (chroma - mu) * (.25 + .6 * kc); chroma = np.clip(chroma, .25, 2.4); chroma /= (chroma @ lumw)[:, None]; o0 = 0; man = dict(meshes=[], lm=dict(w=int(W), h=int(H), tint=np.round(lt, 4).tolist(), rutor=rects), vx=dict(r=RV, tint=np.round(tint, 4).tolist()), inst={}); fid = 0; ntri = [0, 0]
hx = lambda h: [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; EXTRA = dict(barr=dict(c=hx('4F6A46'), t='barr', al=1, leaf=1, r=.75), tall=dict(c=hx('5E7650'), t='tall', al=1, leaf=1, r=.75), blad=dict(c=hx('93AE5C'), t='blad', al=1, leaf=1, r=.6), bladg=dict(c=hx('A5B05C'), t='blad', al=1, leaf=1, r=.6))
def cut(c):
    if not (c['V'][:, 1].min() > 4.2 and c['V'][:, 0].min() > 2.6 and c['V'][:, 0].max() < 6.4): return c
    A = np.concatenate([c['V'], c['N'], c['U'], c['uv']], 1); out = []
    def half(p, k, v, s):   # keep s * (p[k] - v) >= 0
        r = []
        for i in range(len(p)):
            a, b = p[i], p[(i + 1) % len(p)]; da, db = s * (a[k] - v), s * (b[k] - v)
            if da >= 0: r.append(a)
            if da * db < 0: r.append(a + (b - a) * da / (da - db))
        return r
    for f in c['F']:
        p = list(A[f])
        for q in (half(p, 1, 5.46, 1), half(half(p, 1, 5.46, -1), 2, 2.46, 1)):
            for i in range(1, len(q) - 1): out.append((q[0], q[i], q[i + 1]))
    if not out: out = [(A[0], A[0], A[0])]
    B_ = np.array(out).reshape(-1, A.shape[1]); d = dict(c); d.update(V=B_[:, :3], N=B_[:, 3:6], U=B_[:, 6:6 + c['U'].shape[1]], uv=B_[:, -2:], F=np.arange(len(B_)).reshape(-1, 3)); return d
def put(name, a): global fid; fn = f'web/raw/{fid}.bin'; fid += 1; np.ascontiguousarray(a).tofile(fn); return [fn, str(a.dtype), int(a.shape[1]) if a.ndim > 1 else 1]
def group(l, m, kind, V, N, U, F, **k):
    s = (1, 1) if m in EXTRA else mats.get(m).get('s'); U = U / np.array(s) if s else U * 0; U = U - np.round(U.mean(0)); assert np.abs(U).max() < 63 or l == 'SITE' or not s, (l, m, np.abs(U).max()); far = l == 'SITE' and m in ('grass', 'forest') or kind == 'inst'; n = np.nan_to_num(N); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9; n[np.linalg.norm(n, axis=1) < .5] = [0, 0, 1]; yup = lambda a: np.stack([a[:, 0], a[:, 2], -a[:, 1]], 1).astype(np.float32); e = dict(layer=l, mat=m, kind=kind, far=far, pos=put('p', yup(V)), nor=put('n', yup(n)), idx=put('i', F.astype(np.uint32)))
    if s: e['uv'] = put('u', (U.astype(np.float32) if far else np.clip(U / 64 * 32767, -32767, 32767).round().astype(np.int16)))
    e.update({a: put(a, b) for a, b in k.items()}); man['meshes'].append(e); ntri[0] += len(F)
bych = {}
for c, k in zip(charts, keep): ntri[1] += len(c['F']); k and bych.setdefault((c['l'], c['m']), []).append(c)
for (l, m), cs in bych.items():
    k = 0; P = [[], [], [], [], []]
    if l == 'R_old': cs = [cut(c) for c in cs]
    for c in cs: x = (c['x'] + .5 + c['uv'][:, 0] * (c['pw'] - 1)) / W; y = (c['y'] + .5 + c['uv'][:, 1] * (c['ph'] - 1)) / H; [p.append(q) for p, q in zip(P, (c['V'], c['N'], c['U'], np.stack([x, 1 - y], 1), c['F'] + k))]; k += len(c['V'])
    V, N, U, L2, F = map(np.concatenate, P); group(l, m, 'lm', V, N, U, F, uv1=(L2 * 65535).round().astype(np.uint16))
for q in vtx:
    n = len(q['V']); sl = slice(o0, o0 + n); o0 += n; F = q['F']; ntri[1] += len(F); g = q['m'] in prep.NOLIGHT; l = lum[sl].copy(); ch = chroma[sl]; hid = l.sum(1) < 1e-6; mark = q['l'] == 'SITE' and q['m'] in ('grass', 'forest', 'granite', 'soil'); F = F if g or mark else F[~(hid | hid0[sl])[F].all(1)]
    if not len(F): continue
    E = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); 
    if q['m'] not in prep.LEAF:
        for _ in range(10 if mark else 2):   # fill unlit vertices from their neighbours, knock the sampling noise down along the surface
            s = np.zeros_like(l); w = np.zeros(n); np.add.at(s, E[:, 0], l[E[:, 1]]); np.add.at(s, E[:, 1], l[E[:, 0]]); np.add.at(w, E[:, 0], 1); np.add.at(w, E[:, 1], 1); av = s / np.maximum(w, 1)[:, None]; l = np.where(hid[:, None], av, l if mark else l * .55 + .45 * av)
    u, inv = np.unique(F, return_inverse=True); A = np.sqrt(np.clip(l / np.array(RV), 0, 1))[u]; ch = np.clip(ch[u][:, [0, 2]] / 2.5, 0, 1); la = (np.concatenate([A, ch], 1) * 255 + .5).astype(np.uint8); group(q['l'], q['m'], 'glass' if g and q['m'] != 'glow' else 'glow' if g else 'vx', q['V'][u], q['N'][u], q['U'][u], inv.reshape(-1, 3), **({} if g else dict(_LA=la[:, :4], _LB=la[:, 4:])))
for n, (p, xf) in INST.items():
    for m, b in p.items():
        V, N, U, F = b.arrays(); sp = n.split('.')[1][:-1] if n.startswith('TREE.') else ''
        if sp and m not in ('needle', 'leafb', 'leafy'): V = V.copy(); V[:, 2] = np.minimum(V[:, 2], .93 * V[:, 2].max() if sp != 'spruce' else 1e9)   # no bare tip above the crown
        tw = {'spruce': ('barr', 1.15, .95), 'pine': ('tall', 1.2, 1.15), 'birch': ('blad', 2.0, 1.7)}.get(sp)
        if tw and m in ('needle', 'leafb', 'leafy'):   # leaf cards -> cut-out twigs, normals puffed outwards for soft shading
            q = V.reshape(-1, 4, 3); D = q[:, 2] - q[:, 0]; L = np.linalg.norm(D, axis=1, keepdims=True); S_ = q[:, 1] - q[:, 3]; S_ /= np.linalg.norm(S_, axis=1, keepdims=True) + 1e-9; W_ = S_ * L * tw[2] / 2; a, b_ = q[:, 0], q[:, 0] + D * tw[1]; V = np.stack([a - W_, a + W_, b_ + W_, b_ - W_], 1).reshape(-1, 3); k = len(q); U = np.tile([[0., 0], [1, 0], [1, 1], [0, 1]], (k, 1)); i_ = np.arange(k)[:, None] * 4; F = np.concatenate([i_ + [0, 1, 2], i_ + [0, 2, 3]]); c_ = (a + b_) / 2; rad = c_ * [1, 1, 0]; rad = rad / (np.linalg.norm(rad, axis=1, keepdims=True) + 1e-6); nn = rad * .65 + [0, 0, .5] + N.reshape(-1, 4, 3)[:, 0] * .3; N = np.repeat(nn / np.linalg.norm(nn, axis=1, keepdims=True), 4, 0); group('I:' + n, tw[0] + ('g' if m == 'leafy' else ''), 'inst', V, N, U, F)
        else: group('I:' + n, m, 'inst', V, N, U - np.round(U.min(0)), F)
    man['inst'][n] = [[round(float(T[0, 3]), 2), round(float(T[2, 3]), 2), round(float(-T[1, 3]), 2), round(math.atan2(T[1, 0], T[0, 0]), 2), round(float(np.linalg.norm(T[:3, 0])), 3), round(float(T[2, 2]), 3)] for T in xf]
# ---- mean light per zone (floor/wall charts) for exposure
Z = dict(kok=((3, 8.7), (.2, 5.3), (0, 2.3)), old=((.2, 2.9), (.2, 5.3), (0, 2.3)), vinter=((3.8, 8.6), (-5.4, -.1), (-.1, 3)), vardag=((1.1, 5.95), (-12, -5.8), (0, 2.5)), hall=((5.95, 9.1), (-9.65, -5.8), (0, 2.5)), tvatt=((6, 9.1), (-12, -9.8), (0, 2.5)), sovrum=((1.1, 4.85), (-9.2, -5.8), (2.88, 7.0)), barn1=((4.95, 8.1), (-9.2, -5.8), (2.88, 7.0)), barn2=((1.1, 3.8), (-12, -9.3), (2.88, 7.0)), uhall=((3.9, 9.1), (-10.35, -9.3), (2.88, 5.3)), dusch=((5.95, 9.1), (-12, -10.45), (2.88, 5.3)), ute=((-2, 12), (-13.5, 7), (-.5, 9))); zone = {}
for z, bb in Z.items():
    acc, w = np.zeros(6), 0
    for c, k in zip(charts, keep):
        cc = c['V'].mean(0) + c['n'] * .05
        if not k or not all(a <= v <= b for v, (a, b) in zip(cc, bb)) or z != 'ute' and c['l'] in ('SITE', 'R_old', 'R_new') or z == 'ute' and c['l'] not in ('SITE', 'S_old', 'G_new', 'U_new') or z == 'ute' and c['m'] not in ('paving', 'extold', 'ochre'): continue
        ar = c['pw'] * c['ph']; sl = (slice(c['y'], c['y'] + c['ph']), slice(c['x'], c['x'] + c['pw'])); acc += [ar * float((LM[j][sl] @ lumw).mean()) for j in range(6)]; w += ar
    zone[z] = np.round(acc / max(w, 1), 4).tolist()
man['zones'] = {z: dict(box=Z[z], e=zone[z]) for z in Z}; man['lamps'] = [[round(l[0], 2), round(l[2], 2), round(-l[1], 2), round(l[3], 3), l[4]] for l in furn.LAMPS]; man['mats'] = {k: {a: (list(b) if isinstance(b, tuple) else b) for a, b in v.items()} for k, v in mats.M.items()}; man['sun'] = json.load(open(f'{B}/sun.json')); man['sky'] = json.load(open('web/sky.json')); man['tex'] = {}; print('tris', ntri, 'groups', len(man['meshes'])); print({k: v for k, v in zone.items()})
# ---- textures
used = {mats.get(m['mat']).get('t') for m in man['meshes'] if m['mat'] not in EXTRA} - {None}; man['mats'].update(EXTRA); man['tex'].update({k: dict(n=False, r=.7) for k in ('barr', 'tall', 'blad')}); big = {'floor', 'terracotta', 'paving', 'grass'}; nrm = {'floor', 'terracotta', 'paving', 'parl', 'zellige', 'bathtile', 'clay', 'brick', 'boards', 'granite', 'extpaint', 'cane', 'linen', 'rug_green', 'rug_natural', 'rug_red', 'rug_pink', 'mosaic', 'decking'}
for t in sorted(used):
    man['tex'][t] = dict(n=t in nrm, r=round(float(np.asarray(Image.open(f'tex/{t}_r.png').convert('L')).mean() / 255), 3))
    im = Image.open(f'tex/{t}_c.png').convert('RGB'); s = 1024 if t in big or t in ('clay', 'boards', 'parl', 'pine', 'oak', 'zellige', 'bathtile') else 512; im.resize((s, s), Image.LANCZOS).save(f'{O}/{t}_c.webp', quality=82, method=5)
    if t in nrm: s = 1024 if t in ('floor', 'terracotta', 'parl', 'zellige') else 512; Image.open(f'tex/{t}_n.png').convert('RGB').resize((s, s), Image.LANCZOS).save(f'{O}/{t}_n.webp', quality=80, method=5)
print('texturer', len(used), sum(os.path.getsize(f'{O}/{f}') for f in os.listdir(O)) / 1e6, 'MB')
json.dump(man, open('web/raw/man.json', 'w'))
