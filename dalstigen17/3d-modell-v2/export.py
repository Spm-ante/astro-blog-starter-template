# Baked model -> raw buffers + manifest for build_glb.mjs, lightmap images, textures, zones.
from lib import *; import prep, furn, site_, mats, json, os, sys
from PIL import Image
B, O = 'bake', 'web/data'; os.makedirs(O, exist_ok=True); os.makedirs('web/raw', exist_ok=True); SN = ['S0', 'S1', 'S2', 'S3', 'S4', 'S5']; W, H, VW, VH, nv = np.load(f'{B}/meta.npy').astype(int); have = [s for s in SN if os.path.exists(f'{B}/{s}_lm.npy')]; pick = lambda s, k: np.load(f"{B}/{s if s in have else have[-1]}_{k}.npy"); print('sets', have)
prep.model(); charts, vtx, h = prep.split(); assert h == H and sum(len(q['V']) for q in vtx) == nv, (h, H, nv)
lumw = np.array([.2126, .7152, .0722]); LM = [pick(s, 'lm') for s in SN]; RAW = [pick(s, 'lm_raw') for s in SN]; VX = [np.nan_to_num(pick(s, 'vx')) for s in SN]
# ---- lightmaps: per chart keep / cull, dilate, encode sqrt(E / R)
tot = sum(r.sum(-1) for r in RAW); mask = np.zeros((H, W), bool); keep = []
for c in charts:
    sl = (slice(c['y'], c['y'] + c['ph']), slice(c['x'], c['x'] + c['pw'])); k = tot[sl].mean() > 2e-4; keep.append(k); mask[sl] = k
print('charts kept', sum(keep), 'of', len(charts)); R = [round(float(max(.05, np.percentile(L[mask], 99.7) * 1.15)), 3) for L in LM]
for s, L, r in zip(SN, LM, R):
    a = np.sqrt(np.clip(L / r, 0, 1)); a[~mask] = 0
    for _ in range(2):
        w = mask.astype(float) if _ == 0 else w2; n = sum(np.roll(a * w[..., None], q, (0, 1)) for q in ((0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1))); d = sum(np.roll(w, q, (0, 1)) for q in ((0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1))); w2 = np.maximum(w, (d > 0)); a = np.where(w[..., None] > 0, a, n / np.maximum(d, 1)[..., None])
    Image.fromarray((a[::-1] * 255 + .5).astype(np.uint8)).save(f'{O}/lm_{s}.webp', quality=88, method=5)
# ---- vertex light: six luminances + one chroma
VT = np.stack(VX, 1); lum = VT @ lumw; tint = [(VT[:, k][lum[:, k] < 50].mean(0) / max(1e-6, (VT[:, k][lum[:, k] < 50] @ lumw).mean())).tolist() for k in range(6)]; RV = [round(float(max(.05, np.percentile(lum[:, k][lum[:, k] > 0], 99.2))), 3) for k in range(6)]; print('R lm', R, 'R vtx', RV, 'tint', np.round(tint, 2).tolist())
rel = VT / (np.array(tint)[None] * 1.0); num = (rel * [1, 1, 1, 1, 1, .6][0:1]).sum(1) if False else rel.sum(1); L_ = np.maximum(num @ lumw, 1e-6); chroma = num / L_[:, None]; o0 = 0; man = dict(meshes=[], lm=dict(w=int(W), h=int(H), r=R), vx=dict(r=RV, tint=np.round(tint, 4).tolist()), inst={}); fid = 0; ntri = [0, 0]
def put(name, a): global fid; fn = f'web/raw/{fid}.bin'; fid += 1; np.ascontiguousarray(a).tofile(fn); return [fn, str(a.dtype), int(a.shape[1]) if a.ndim > 1 else 1]
def group(l, m, kind, V, N, U, F, **k):
    s = mats.get(m).get('s'); U = U / np.array(s) if s else U * 0; U = U - np.round(U.mean(0)); assert np.abs(U).max() < 63 or l == 'SITE' or not s, (l, m, np.abs(U).max()); far = l == 'SITE' and m in ('grass', 'forest'); n = np.nan_to_num(N); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9; n[np.linalg.norm(n, axis=1) < .5] = [0, 0, 1]; yup = lambda a: np.stack([a[:, 0], a[:, 2], -a[:, 1]], 1).astype(np.float32); e = dict(layer=l, mat=m, kind=kind, far=far, pos=put('p', yup(V)), nor=put('n', yup(n)), idx=put('i', F.astype(np.uint32)))
    if s: e['uv'] = put('u', (U.astype(np.float32) if far else np.clip(U / 64 * 32767, -32767, 32767).round().astype(np.int16)))
    e.update({a: put(a, b) for a, b in k.items()}); man['meshes'].append(e); ntri[0] += len(F)
bych = {}
for c, k in zip(charts, keep): ntri[1] += len(c['F']); k and bych.setdefault((c['l'], c['m']), []).append(c)
for (l, m), cs in bych.items():
    k = 0; P = [[], [], [], [], []]
    for c in cs: x = (c['x'] + .5 + c['uv'][:, 0] * (c['pw'] - 1)) / W; y = (c['y'] + .5 + c['uv'][:, 1] * (c['ph'] - 1)) / H; [p.append(q) for p, q in zip(P, (c['V'], c['N'], c['U'], np.stack([x, 1 - y], 1), c['F'] + k))]; k += len(c['V'])
    V, N, U, L2, F = map(np.concatenate, P); group(l, m, 'lm', V, N, U, F, uv1=(L2 * 65535).round().astype(np.uint16))
for q in vtx:
    n = len(q['V']); sl = slice(o0, o0 + n); o0 += n; F = q['F']; ntri[1] += len(F); g = q['m'] in prep.NOLIGHT; l = lum[sl].copy(); ch = chroma[sl]; hid = l.sum(1) < 1e-6; F = F if g else F[~hid[F].all(1)]
    if not len(F): continue
    E = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); 
    if q['m'] not in prep.LEAF:
        for _ in range(2):   # knock the sampling noise down along the surface
            s = np.zeros_like(l); w = np.zeros(n); np.add.at(s, E[:, 0], l[E[:, 1]]); np.add.at(s, E[:, 1], l[E[:, 0]]); np.add.at(w, E[:, 0], 1); np.add.at(w, E[:, 1], 1); l = np.where(hid[:, None], s / np.maximum(w, 1)[:, None], l * .55 + .45 * s / np.maximum(w, 1)[:, None])
    u, inv = np.unique(F, return_inverse=True); A = np.sqrt(np.clip(l / np.array(RV), 0, 1))[u]; ch = np.clip(ch[u][:, [0, 2]] / 2.5, 0, 1); la = (np.concatenate([A, ch], 1) * 255 + .5).astype(np.uint8); group(q['l'], q['m'], 'glass' if g and q['m'] != 'glow' else 'glow' if g else 'vx', q['V'][u], q['N'][u], q['U'][u], inv.reshape(-1, 3), **({} if g else dict(_LA=la[:, :4], _LB=la[:, 4:])))
for n, (p, xf) in INST.items():
    for m, b in p.items(): V, N, U, F = b.arrays(); group('I:' + n, m, 'inst', V, N, U - np.round(U.min(0)), F)
    man['inst'][n] = [[round(float(T[0, 3]), 2), round(float(T[2, 3]), 2), round(float(-T[1, 3]), 2), round(math.atan2(T[1, 0], T[0, 0]), 2), round(float(np.linalg.norm(T[:3, 0])), 3), round(float(T[2, 2]), 3)] for T in xf]
# ---- mean light per zone (floor/wall charts) for exposure
Z = dict(kok=((3, 8.7), (.2, 5.3), (0, 2.3)), old=((.2, 2.9), (.2, 5.3), (0, 2.3)), vinter=((3.8, 8.6), (-5.4, -.1), (-.1, 3)), vardag=((1.1, 5.95), (-12, -5.8), (0, 2.5)), hall=((5.95, 9.1), (-9.65, -5.8), (0, 2.5)), tvatt=((6, 9.1), (-12, -9.8), (0, 2.5)), sovrum=((1.1, 5.85), (-12, -9.5), (2.88, 7.3)), barn1=((1.1, 3.35), (-9.4, -5.8), (2.88, 7.3)), barn2=((3.45, 7.15), (-8.3, -5.8), (2.88, 7.3)), uhall=((5.95, 9.1), (-10.3, -5.8), (2.88, 5.3)), dusch=((5.95, 9.1), (-12, -10.45), (2.88, 5.3)), ute=((-2, 12), (-13.5, 7), (-.5, 9))); zone = {}
for z, bb in Z.items():
    acc, w = np.zeros(6), 0
    for c, k in zip(charts, keep):
        cc = c['V'].mean(0) + c['n'] * .05
        if not k or not all(a <= v <= b for v, (a, b) in zip(cc, bb)) or z != 'ute' and c['l'] in ('SITE', 'R_old', 'R_new') or z == 'ute' and c['l'] not in ('SITE', 'S_old', 'G_new', 'U_new') or z == 'ute' and c['m'] not in ('paving', 'extold', 'ochre'): continue
        ar = c['pw'] * c['ph']; sl = (slice(c['y'], c['y'] + c['ph']), slice(c['x'], c['x'] + c['pw'])); acc += [ar * float((LM[j][sl] @ lumw).mean()) for j in range(6)]; w += ar
    zone[z] = np.round(acc / max(w, 1), 4).tolist()
man['zones'] = {z: dict(box=Z[z], e=zone[z]) for z in Z}; man['lamps'] = [[round(l[0], 2), round(l[2], 2), round(-l[1], 2), round(l[3], 3), l[4]] for l in furn.LAMPS]; man['mats'] = {k: {a: (list(b) if isinstance(b, tuple) else b) for a, b in v.items()} for k, v in mats.M.items()}; man['sun'] = json.load(open(f'{B}/sun.json')); json.dump(man, open('web/raw/man.json', 'w')); print('tris', ntri, 'groups', len(man['meshes'])); print({k: v for k, v in zone.items()})
# ---- textures
used = {mats.get(m['mat']).get('t') for m in man['meshes']} - {None}; big = {'floor', 'terracotta', 'paving', 'grass'}; nrm = {'floor', 'terracotta', 'paving', 'parl', 'zellige', 'bathtile', 'clay', 'brick', 'boards', 'granite', 'extpaint', 'cane', 'linen', 'rug_green', 'rug_natural', 'rug_red', 'rug_pink', 'mosaic', 'decking'}
for t in sorted(used):
    im = Image.open(f'tex/{t}_c.png').convert('RGB'); s = 1024 if t in big or t in ('clay', 'boards', 'parl', 'pine', 'oak', 'zellige', 'bathtile') else 512; im.resize((s, s), Image.LANCZOS).save(f'{O}/{t}_c.webp', quality=82, method=5)
    if t in nrm: s = 1024 if t in ('floor', 'terracotta', 'parl', 'zellige') else 512; Image.open(f'tex/{t}_n.png').convert('RGB').resize((s, s), Image.LANCZOS).save(f'{O}/{t}_n.webp', quality=80, method=5)
print('texturer', len(used), sum(os.path.getsize(f'{O}/{f}') for f in os.listdir(O)) / 1e6, 'MB')
