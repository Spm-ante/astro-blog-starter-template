# Procedural, tileable PBR textures (albedo / normal / roughness) for Dalstigen 17. All seamless; grain runs along U.
import numpy as np, sys, os
from PIL import Image
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex')
rng = np.random.default_rng(17)
def spec(h, w, beta=2.0, ax=1.0, ay=1.0, lo=0.0, hi=1e9, seed=None):
    """Seamless noise by spectral synthesis; ax/ay stretch along x/y (bigger = longer features)."""
    r = np.random.default_rng(seed) if seed is not None else rng
    fy = np.fft.fftfreq(h) * h; fx = np.fft.rfftfreq(w) * w
    f = np.sqrt((fx[None, :] * ax) ** 2 + (fy[:, None] * ay) ** 2); f[0, 0] = 1
    a = np.where((f >= lo) & (f <= hi), f ** (-beta / 2), 0.0); a[0, 0] = 0
    n = np.fft.irfft2(a * np.exp(2j * np.pi * r.random(a.shape)), s=(h, w)); return (n - n.mean()) / (n.std() + 1e-9)
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def lerp(a, b, t): return a + (b - a) * t
def col(*c): return np.array(c, float) / 255.0
def mixc(c1, c2, t): return c1 + (c2 - c1) * t[..., None]
def normal(hm, strength, wrap=True):
    dx = (np.roll(hm, -1, 1) - np.roll(hm, 1, 1)) * 0.5 * strength; dy = (np.roll(hm, -1, 0) - np.roll(hm, 1, 0)) * 0.5 * strength
    n = np.stack([-dx, dy, np.ones_like(hm)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); return n * 0.5 + 0.5
def save(name, alb, nor=None, rough=None):
    im = lambda a, m: Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8), m)
    im(alb, 'RGB').save(f'{OUT}/{name}_c.png')
    if nor is not None: im(nor, 'RGB').save(f'{OUT}/{name}_n.png')
    if rough is not None: im(rough, 'L').save(f'{OUT}/{name}_r.png')
def samp(a, x, y):  # bilinear wrap sample
    h, w = a.shape[:2]; x = x % w; y = y % h; x0 = np.floor(x).astype(int); y0 = np.floor(y).astype(int); fx = x - x0; fy = y - y0
    x1 = (x0 + 1) % w; y1 = (y0 + 1) % h; x0 %= w; y0 %= h
    if a.ndim == 3: fx = fx[..., None]; fy = fy[..., None]
    return (a[y0, x0] * (1 - fx) + a[y0, x1] * fx) * (1 - fy) + (a[y1, x0] * (1 - fx) + a[y1, x1] * fx) * fy

def woodboard(h, w, L, W, rings, seed, knots=2, warp=0.012, heart=None):
    """One board cut from a log: returns ring value 0..1 (1 = dark latewood), knot mask. L, W in metres; seamless along x."""
    r = np.random.default_rng(seed); X = np.linspace(0, L, w, endpoint=False)[None, :]; Y = np.linspace(-W / 2, W / 2, h)[:, None]
    cy = r.uniform(-0.6, 0.6) * W; hh = (heart if heart is not None else r.uniform(0.01, 0.07))
    ph = r.random(4) * 6.283; dz = 0.018 * np.sin(2 * np.pi * X / L + ph[0]) + 0.008 * np.sin(4 * np.pi * X / L + ph[1])
    wob = spec(h, w, 3.0, 1.0, 0.25 * h / w * L / W, seed=seed + 1) * warp * 0.35
    yy = Y - cy + 0.010 * np.sin(2 * np.pi * X / L + ph[2]) + wob; zz = hh + dz + wob * 0.6
    kn = np.zeros((h, w)); dist = np.zeros((h, w)); kr = np.zeros((h, w))
    for _ in range(knots):
        kx, ky, rr = r.uniform(0, L), r.uniform(-0.38, 0.38) * W, r.uniform(0.004, 0.011)
        dx = (X - kx + L / 2) % L - L / 2; d = np.sqrt((dx / 1.35) ** 2 + (Y - ky) ** 2)
        dist += rr * 1.9 * np.exp(-(d / (rr * 2.2)) ** 2) * np.sign(Y - ky + 1e-6) * ss(0, rr * 1.2, np.abs(Y - ky)); m = 1 - ss(rr * 0.72, rr * 1.05, d)
        kn = np.maximum(kn, m); kr = np.where(d < rr * 1.1, 0.5 + 0.5 * np.sin(d / rr * 16), kr)
    R = np.sqrt((yy + dist) ** 2 + zz ** 2); p = R * rings
    fr = p - np.floor(p); band = ss(0.0, 0.72, fr) * (1 - ss(0.90, 1.0, fr)); return band ** 1.7, kn, kr
def fiber(h, w, seed): return spec(h, w, 1.1, 30.0, 1.0, lo=6, seed=seed)

def planks(name, S, LEN, nb, light, dark, knotc, gap=0.0028, knots=2, rings=170, var=0.10, tint=None, gapdark=0.35, sheen=0.42):
    """Floor boards: S px square for LEN x nb*bw metres."""
    h = w = S; bh = h // nb; bw = LEN / nb; alb = np.zeros((h, w, 3)); hm = np.zeros((h, w)); ro = np.zeros((h, w))
    for b in range(nb):
        band, kn, kr = woodboard(bh, w, LEN, bw, rings * (0.8 + 0.5 * rng.random()), 100 * nb + b * 7 + len(name), knots=int(rng.integers(max(0, knots - 1), knots + 2)))
        f = fiber(bh, w, b * 31 + 5); v = 1 + var * (rng.random() - 0.5) * 2; warm = 1 + 0.05 * (rng.random() - 0.5)
        c = mixc(light, dark, np.clip(band * 0.75 + 0.10 * f, 0, 1)) * v; c[..., 0] *= warm; c[..., 2] /= warm
        c = mixc(c, knotc * (0.8 + 0.35 * kr[..., None]), kn * 0.9)
        yy = (np.arange(bh) + 0.5) / bh * bw; e = np.minimum(yy, bw - yy)[:, None]; g = 1 - ss(gap * 0.45, gap * 0.75, e)
        jx = rng.uniform(0, LEN); X = np.linspace(0, LEN, w, endpoint=False); dj = np.abs((X - jx + LEN / 2) % LEN - LEN / 2)[None, :]; g = np.maximum(g, (1 - ss(gap * 0.35, gap * 0.6, dj)) * 0.9)
        # board changes tone at the butt joint
        side = ((X - jx) % LEN < LEN * 0.55)[None, :, None]; c = c * np.where(side, 1.0, 0.95 + 0.06 * rng.random())
        c = c * (1 - (1 - gapdark) * g[..., None]); sl = slice(b * bh, b * bh + bh)
        alb[sl] = c; hm[sl] = -g * 1.0 + ss(0, 0.004, e) * 0.35 - band * 0.05 + f * 0.012; ro[sl] = sheen + 0.10 * band + 0.02 * f + 0.4 * g
    save(name, alb, normal(hm, 2.2), ro)
def solidwood(name, S, L, W, light, dark, rings, knots=0, knotc=None, var=0.0, staves=1, sheen=0.42, warp=0.007):
    h = w = S; alb = np.zeros((h, w, 3)); hm = np.zeros((h, w)); ro = np.zeros((h, w)); bh = h // staves
    for b in range(staves):
        band, kn, kr = woodboard(bh, w, L, W / staves, rings, 900 + b * 13 + len(name) * 3, knots=knots, warp=warp, heart=0.035); f = fiber(bh, w, 77 + b)
        c = mixc(light, dark, np.clip(band * 0.5 + 0.13 * f + 0.10, 0, 1)) * (1 + var * (rng.random() - 0.5) * 2)
        if knotc is not None: c = mixc(c, knotc * (0.8 + 0.35 * kr[..., None]), kn * 0.85)
        sl = slice(b * bh, b * bh + bh); alb[sl] = c; hm[sl] = -band * 0.12 + f * 0.05; ro[sl] = sheen + 0.10 * band + 0.02 * f
    save(name, alb, normal(hm, 1.4), ro)
def tiles(name, S, nx, ny, c1, c2, c3, joint, grout, cham=0.10, wav=0.35, bow=0.0, rough=(0.5, 0.75), var=0.12, offset=0.0, strength=3.0, mott=1.0, tilt=0.0):
    h = w = S; Y, X = np.mgrid[0:h, 0:w] / S; v = Y * ny; iy = np.floor(v).astype(int); u = X * nx + offset * (iy % 2); ix = np.floor(u).astype(int) % nx
    fu, fv = u - np.floor(u), v - np.floor(v); jitter = spec(h, w, 2.4, lo=6, hi=70, seed=3) * 0.0045
    e = np.minimum(np.minimum(fu, 1 - fu) / 1.0, np.minimum(fv, 1 - fv) * (nx / ny if nx > ny else 1.0)) + jitter; t = ss(joint * 0.7, joint * 1.25, e)
    r1, r2, r3, r4 = (rng.random((ny, nx))[iy, ix] for _ in range(4)); big = spec(h, w, 2.4, lo=3, seed=11); fine = spec(h, w, 1.2, lo=20, seed=12)
    m = np.clip(0.5 + 0.28 * mott * big + 0.06 * fine + 0.7 * (r1 - 0.5), 0, 1); c = mixc(c1, c2, m); c = mixc(c, c3, np.clip((r2 - 0.72) * 2.2, 0, 0.55)) * (1 + var * (r3 - 0.5))[..., None]
    c = c * (0.90 + 0.10 * ss(joint, joint + cham, e))[..., None]
    g = grout * (1 + 0.10 * fine[..., None]); alb = np.where(t[..., None] > 0.5, c, g); alb = mixc(g, c, t)
    hm = t * 1.0 + 0.5 * ss(joint, joint + cham, e) + wav * 0.12 * big + bow * (np.sin(np.pi * fu) * np.sin(np.pi * fv)) + 0.02 * fine + tilt * ((r4 - 0.5) * fu + (r1 - 0.5) * fv) * S / nx * 0.06
    save(name, alb, normal(hm, strength), np.clip(lerp(0.92, lerp(rough[0], rough[1], m), t), 0, 1))

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); only = set(sys.argv[1:]); go = lambda n: not only or n in only
    if go('floor'): planks('floor', 2048, 2.32, 16, col(226, 200, 162), col(196, 158, 114), col(126, 82, 52), knots=2, rings=150, var=0.055)
    if go('pine'): solidwood('pine', 1024, 1.2, 0.48, col(226, 198, 156), col(196, 154, 106), 130, knots=2, knotc=col(130, 84, 52), staves=4, var=0.04)
    if go('oak'): solidwood('oak', 1024, 1.2, 0.48, col(202, 164, 118), col(156, 114, 74), 260, staves=6, var=0.07, sheen=0.38)
    if go('ply'): solidwood('decking', 1024, 1.2, 0.48, col(170, 156, 138), col(124, 108, 92), 150, knots=2, knotc=col(86, 70, 56), staves=4, var=0.08, sheen=0.75)
    if go('terracotta'): tiles('terracotta', 2048, 6, 6, col(188, 122, 92), col(158, 94, 68), col(204, 148, 114), 0.016, col(176, 158, 138), rough=(0.42, 0.62), cham=0.05, wav=0.5, strength=2.4)
    if go('zellige'): tiles('zellige', 1024, 8, 8, col(240, 236, 226), col(224, 218, 204), col(246, 244, 238), 0.012, col(214, 208, 196), rough=(0.10, 0.22), cham=0.07, wav=1.6, strength=2.6, var=0.06, tilt=1.0, mott=0.7)
    if go('bathtile'): tiles('bathtile', 1024, 8, 4, col(150, 168, 146), col(120, 142, 122), col(170, 184, 160), 0.014, col(196, 198, 186), rough=(0.10, 0.24), cham=0.07, wav=1.6, strength=2.6, var=0.12, tilt=1.0, mott=1.1)
    if go('mosaic'): tiles('mosaic', 1024, 16, 16, col(186, 150, 126), col(168, 130, 106), col(200, 168, 142), 0.045, col(206, 196, 182), rough=(0.45, 0.6), cham=0.08, strength=1.6)
    if go('paving'):
        h = w = 2048; r = np.random.default_rng(5); n = 34; P = r.random((n, 2)) # voronoi flagstones, seamless
        for _ in range(4):
            Y, X = np.mgrid[0:128, 0:128] / 128; d = np.stack([np.hypot((X - p[0] + .5) % 1 - .5, (Y - p[1] + .5) % 1 - .5) for p in P]); own = d.argmin(0)
            for i in range(n):
                m = own == i
                if m.any(): P[i] = (P[i] + 0.6 * np.array([((X[m] - P[i][0] + .5) % 1 - .5).mean(), ((Y[m] - P[i][1] + .5) % 1 - .5).mean()])) % 1
        wx, wy = spec(h, w, 2.6, seed=21) * 0.006, spec(h, w, 2.6, seed=22) * 0.006; Y, X = np.mgrid[0:h, 0:w] / h; X = X + wx; Y = Y + wy
        D = np.sort(np.stack([(np.abs((X - p[0] + .5) % 1 - .5) ** 1.5 + np.abs((Y - p[1] + .5) % 1 - .5) ** 1.5) ** (1 / 1.5) for p in P]).astype(np.float32), 0)[:2]
        own = np.stack([(np.abs((X - p[0] + .5) % 1 - .5) ** 1.5 + np.abs((Y - p[1] + .5) % 1 - .5) ** 1.5) for p in P]).argmin(0); e = D[1] - D[0]; t = ss(0.006, 0.013, e)
        tone = r.random((n, 2))[own]; big, fine = spec(h, w, 2.2, lo=3, seed=23), spec(h, w, 1.3, lo=30, seed=24); c = mixc(col(176, 170, 160), col(138, 134, 130), np.clip(tone[..., 0] + 0.16 * big, 0, 1)); c = mixc(c, col(178, 160, 138), np.clip(tone[..., 1] - 0.6, 0, 1)) * (1 + 0.05 * fine[..., None])
        moss = np.clip(0.5 + 0.3 * big, 0, 1); g = mixc(col(120, 112, 98), col(96, 104, 66), moss); alb = mixc(g, c, t); save('paving', alb, normal(t * 2.2 + 0.5 * ss(0.01, 0.05, e) + 0.35 * big + 0.10 * fine, 2.6), 0.78 + 0.05 * fine)
    if go('plaster'):
        h = w = 1024; a, b, f = spec(h, w, 2.6, lo=1, seed=31), spec(h, w, 2.0, 1.0, 1.6, lo=5, hi=120, seed=32), spec(h, w, 1.0, lo=40, seed=33)
        c = col(255, 255, 255)[None, None] * (0.965 + 0.014 * a + 0.007 * b)[..., None]; c = c * (1 + a[..., None] * np.array([0.002, 0.0, -0.004])); save('plaster', c, normal(0.6 * b + 0.12 * f + 0.3 * a, 0.75), 0.86 + 0.02 * b)
    if go('paint'):   # brush painted wood, neutral, tinted in the material
        h = w = 1024; a, b = spec(h, w, 2.0, 14, 1, lo=3, seed=41), spec(h, w, 2.4, lo=1, seed=42); save('paint', np.repeat((0.965 + 0.012 * a + 0.012 * b)[..., None], 3, -1), normal(a, 0.5), 0.46 + 0.025 * a)
    if go('extpaint'):   # rough sawn exterior boards, neutral
        h = w = 1024; band, _, _ = woodboard(h, w, 1.2, 0.3, 170, 55, knots=0, warp=0.02); a, b, f = spec(h, w, 1.5, 24, 1, lo=5, seed=43), spec(h, w, 2.4, 2.5, 1, lo=1, seed=44), spec(h, w, 1.0, 5, 1, lo=60, seed=45)
        save('extpaint', np.repeat((0.93 + 0.030 * a + 0.030 * b - 0.05 * band)[..., None], 3, -1), normal(0.8 * a - 0.6 * band + 0.3 * f, 1.1), 0.72 + 0.04 * a)
    def parl(name, nb, W, bead):   # beaded tongue-and-groove, boards run along U
        h = w = 1024; Y = (np.arange(h) + 0.5) / h * nb; fy = Y - np.floor(Y); bw = W / nb; y = fy * bw; g = np.exp(-(np.minimum(y, bw - y) / 0.0016) ** 2)
        hm = -1.6 * g
        if bead: hm += 0.9 * np.sqrt(np.clip(1 - ((y - 0.0085) / 0.0045) ** 2, 0, 1)) - 1.0 * np.exp(-((y - 0.0145) / 0.0013) ** 2)
        a = spec(h, w, 2.0, 16, 1, lo=3, seed=46); tone = np.random.default_rng(9).random(nb)[np.floor(Y).astype(int)]; occ = np.exp(-(np.minimum(y, bw - y) / 0.0022) ** 2) * 0.42 + (np.exp(-((y - 0.0145) / 0.0018) ** 2) * 0.22 if bead else 0)
        c = (0.965 + 0.012 * a + 0.018 * (tone[:, None] - 0.5)) * (1 - occ[:, None]); save(name, np.repeat(c[..., None], 3, -1), normal(np.repeat(hm[:, None], w, 1) + 0.05 * a, 3.2), 0.46 + 0.02 * a + 0.25 * g[:, None])
    if go('parl'): parl('parl', 8, 0.76, True); parl('boards', 6, 0.72, False)
    if go('clay'):
        h = w = 1024; a, f, s = spec(h, w, 2.2, lo=2, seed=51), spec(h, w, 1.1, lo=20, seed=52), spec(h, w, 1.6, lo=10, hi=60, seed=53); c = mixc(col(178, 96, 70), col(138, 68, 50), np.clip(0.5 + 0.30 * a + 0.05 * f, 0, 1)); c = mixc(c, col(112, 96, 78), np.clip((s - 1.7) * 0.5, 0, 0.6)); save('clay', c, normal(0.3 * a + 0.2 * f, 1.0), 0.80 + 0.04 * f)
    if go('brick'): tiles('brick', 1024, 4, 12, col(170, 86, 62), col(136, 64, 48), col(188, 116, 84), 0.028, col(176, 168, 154), offset=0.5, rough=(0.8, 0.9), strength=2.6)
    if go('granite'):
        h = w = 2048; a, m, f, st = spec(h, w, 2.4, lo=1, seed=61), spec(h, w, 1.4, lo=12, hi=200, seed=62), spec(h, w, 0.5, lo=180, seed=63), spec(h, w, 2.2, 3.5, 1, lo=2, seed=64)
        c = mixc(col(168, 158, 150), col(124, 118, 116), np.clip(0.5 + 0.25 * a + 0.14 * m, 0, 1)); c = mixc(c, col(186, 158, 144), np.clip(st * 0.22 - 0.05, 0, 0.45)) * (1 + 0.06 * f[..., None]); li = ss(1.1, 1.9, spec(h, w, 1.9, lo=6, seed=65)); c = mixc(c, col(150, 156, 124), li * 0.55); mo = ss(0.9, 1.7, spec(h, w, 2.3, lo=2, seed=66)); c = mixc(c, col(92, 100, 56), mo * 0.75)
        save('granite', c, normal(0.8 * a + 0.5 * m + 0.16 * f + 0.5 * st + mo, 2.2), 0.86 + 0.03 * m)
    if go('concrete'):
        h = w = 1024; a, m, f = spec(h, w, 2.4, lo=1, seed=71), spec(h, w, 1.6, lo=8, seed=72), spec(h, w, 0.6, lo=120, seed=73); save('concrete', np.repeat((0.60 + 0.03 * a + 0.018 * m + 0.012 * f)[..., None], 3, -1) * np.array([1, 0.985, 0.955]), normal(0.4 * m + 0.2 * f, 0.9), 0.86 + 0.03 * m)
    if go('soil'):
        h = w = 1024; a, m, f = spec(h, w, 1.8, lo=3, seed=81), spec(h, w, 1.1, lo=16, seed=82), spec(h, w, 0.4, lo=100, seed=83); save('soil', mixc(col(84, 62, 46), col(48, 36, 28), np.clip(0.5 + 0.2 * a + 0.2 * m, 0, 1)) * (1 + 0.12 * f[..., None]), normal(m + 0.5 * f, 2.4), 0.95 + 0 * a)
    if go('grass'):
        h = w = 2048; a, m, f, g = spec(h, w, 2.2, lo=2, seed=84), spec(h, w, 1.4, lo=20, seed=85), spec(h, w, 0.5, 1, 1, lo=160, seed=86), spec(h, w, 0.9, 1, 3, lo=80, seed=87)
        c = mixc(col(74, 98, 40), col(112, 132, 60), np.clip(0.5 + 0.18 * a + 0.16 * m, 0, 1)) * (1 + 0.13 * f + 0.10 * g)[..., None]; c = mixc(c, col(140, 134, 82), np.clip(spec(h, w, 1.8, lo=8, seed=88) - 1.5, 0, 0.5)); save('grass', c, normal(m * 0.5 + f * 0.5 + g * 0.5, 2.6), 0.92 + 0 * a)
    if go('forest'):
        h = w = 1024; a, m, f = spec(h, w, 2.0, lo=2, seed=201), spec(h, w, 1.3, lo=14, seed=202), spec(h, w, .5, lo=110, seed=203); c = mixc(col(92, 78, 52), col(64, 70, 38), np.clip(.5 + .34 * a + .16 * m, 0, 1)); c = mixc(c, col(120, 98, 66), np.clip(m - .9, 0, 1) * .6) * (1 + .13 * f[..., None]); save('forest', c, normal(m + .5 * f, 2.8), .95 + 0 * a)
    if go('linen'):
        h = w = 1024; n = 128; Y, X = np.mgrid[0:h, 0:w] / h; sl1, sl2 = spec(h, w, 1.0, 40, 1, lo=8, seed=91), spec(h, w, 1.0, 1, 40, lo=8, seed=92); wu, wv = np.sin(2 * np.pi * X * n) , np.sin(2 * np.pi * Y * n); chk = np.sign(np.sin(np.pi * X * n) * np.sin(np.pi * Y * n)); hm = np.where(chk > 0, np.abs(np.sin(np.pi * X * n)) * (1 + 0.2 * sl2), np.abs(np.sin(np.pi * Y * n)) * (1 + 0.2 * sl1)); a = spec(h, w, 2.4, lo=2, seed=93)
        save('linen', np.repeat((0.86 + 0.08 * hm + 0.022 * (sl1 + sl2) + 0.012 * a)[..., None], 3, -1), normal(hm, 1.3), 0.93 + 0 * a)
    def weave(name, c, amp=0.10, n=160):
        h, w = c.shape[:2]; Y, X = np.mgrid[0:h, 0:w] / h; hm = np.abs(np.sin(np.pi * X * n)) * np.abs(np.sin(np.pi * Y * n * 0.6 + (np.floor(X * n) % 2) * np.pi / 2)); s = spec(h, w, 1.0, 1, 24, lo=6, seed=94); save(name, c * (1 - amp + amp * hm * 1.6 + 0.03 * s)[..., None], normal(hm, 1.6), 0.95 + 0 * hm)
    if go('textiles'):
        h = w = 1024; Y, X = np.mgrid[0:h, 0:w] / h
        for nm, c in (('check_red', col(168, 48, 38)), ('check_green', col(106, 130, 100))):
            n = 8; a = (np.floor(X * n * 2) % 2) + (np.floor(Y * n * 2) % 2); weave(nm, mixc(col(240, 234, 220), c, a / 2.0), 0.08)
        def stripes(nm, base, seq):   # stripes across U
            r = np.random.default_rng(len(nm)); c = np.zeros((h, 3)); y = 0
            while y < h:
                k, wd = seq[r.integers(len(seq))]; t = int(wd * (0.7 + 0.7 * r.random())); c[y:y + t] = k; y += t
            c = np.repeat(c[:, None], w, 1); n = 90; Yb = np.sin(np.pi * Y * n) ** 2; Xb = np.sin(np.pi * X * n * 1.6 + np.pi * (np.floor(Y * n) % 2) / 2) ** 2; hm = np.sqrt(Yb) * (0.6 + 0.4 * Xb); s = spec(h, w, 1.2, 12, 1, lo=5, seed=95)
            save(nm, c * (0.74 + 0.26 * hm + 0.045 * s)[..., None], normal(hm, 2.4), 0.96 + 0 * hm)
        cr, sg, dg, rd, oc, pk, gy, lb = col(232, 222, 200), col(140, 158, 128), col(72, 98, 76), col(162, 56, 42), col(206, 152, 66), col(196, 148, 132), col(168, 160, 146), col(206, 186, 156)
        stripes('rug_green', cr, [(cr, 90), (dg, 46), (cr, 30), (sg, 60), (lb, 70), (dg, 16)]); stripes('rug_red', cr, [(cr, 90), (oc, 40), (cr, 50), (rd, 22), (oc, 20), (cr, 100)]); stripes('rug_pink', cr, [(cr, 90), (pk, 60), (gy, 40), (lb, 60), (cr, 40), (pk, 24)]); stripes('rug_natural', cr, [(cr, 80), (gy, 50), (lb, 60), (cr, 50), (sg, 20), (gy, 18)]); stripes('throw', cr, [(pk, 120), (oc, 40), (pk, 60), (col(150, 84, 72), 46), (oc, 16)])
    if go('cane'):
        h = w = 512; Y, X = np.mgrid[0:h, 0:w] / h; n = 12; a = np.abs(np.sin(np.pi * X * n)); b = np.abs(np.sin(np.pi * Y * n)); o = np.floor(X * n) + np.floor(Y * n); hm = np.where(o % 2 > 0, a, b); s = spec(h, w, 1.5, lo=3, seed=96); save('cane', mixc(col(150, 104, 60), col(214, 170, 112), np.clip(hm * 0.9 + 0.08 * s, 0, 1)), normal(hm, 3.0), 0.55 + 0 * hm)
    if go('bark'):
        h = w = 1024; a, b, f = spec(h, w, 1.9, 5, 1, lo=3, seed=97), spec(h, w, 1.3, 3, 1, lo=20, seed=98), spec(h, w, 1.0, lo=60, seed=99); cr = ss(-0.2, 0.9, a + 0.4 * b); save('bark', mixc(col(66, 50, 40), col(150, 108, 80), cr) * (1 + 0.08 * f[..., None]), normal(cr * 2.5 + 0.3 * b, 3), 0.95 + 0 * a)
        k = spec(h, w, 1.6, 1, 7, lo=4, seed=101); m = ss(1.15, 1.7, k + 0.2 * f); save('birchbark', mixc(col(232, 228, 218), col(54, 48, 44), m) * (1 + 0.03 * a[..., None]), normal(-m + 0.1 * a, 1.2), 0.75 + 0 * a)
    print(sorted(os.listdir(OUT)))
