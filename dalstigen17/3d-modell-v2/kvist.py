# Cut-out twigs for the web trees: spruce spray, pine tuft, birch cluster (RGBA).
import numpy as np, math, os
from PIL import Image, ImageDraw, ImageFilter
Q, K = 512, 4; r = np.random.default_rng(3)
def ny(): im = Image.new('RGBA', (Q * K // 2, Q * K // 2), (0, 0, 0, 0)); return im, ImageDraw.Draw(im), Q * K // 2
def line(d, S, a, b, w, c): d.line([(a[0] * S, (1 - a[1]) * S), (b[0] * S, (1 - b[1]) * S)], fill=(*[int(max(0, min(255, v))) for v in c], 255), width=max(1, int(w * S)))
def needles(d, S, a, b, ln, n, spread, w, base):
    a, b = np.array(a), np.array(b); t = (b - a) / np.linalg.norm(b - a); s = np.array([-t[1], t[0]])
    for k in range(n): f = k / n; p = a + (b - a) * f; sg = 1 if k % 2 else -1; an = math.radians(spread + r.normal() * 9); q = p + (t * math.cos(an) + s * sg * math.sin(an)) * ln * r.uniform(.75, 1.1) * (1 - .35 * f ** 3); g = r.uniform(.72, 1.18) * (.82 + .3 * f); line(d, S, p, q, w, np.array(base) * g)
def spar(im, n):
    from scipy.ndimage import gaussian_filter as gf
    a = np.asarray(im).astype(np.float32) / 255; f = a.shape[0] // 256; al = a[..., 3:]; box = lambda x: x.reshape(256, f, 256, f, -1).mean((1, 3)); A = box(al); C = box(a[..., :3] * al); rgb = C / np.maximum(A, 1e-3)
    for s in (1.5, 4, 12, 40): W = gf(A, (s, s, 0)); D = gf(C, (s, s, 0)) / np.maximum(W, 1e-5); rgb = np.where((A < .05) & (W > 1e-3) & (rgb.sum(-1, keepdims=True) < .05), D, rgb)
    out = Image.fromarray((np.concatenate([np.clip(rgb, 0, 1), np.clip(A * 1.3, 0, 1)], -1) * 255).astype(np.uint8), 'RGBA'); out.save(f'web/data/{n}_c.webp', quality=88, method=5, exact=True); return out
os.makedirs('web/data', exist_ok=True); G = (205, 214, 196)
im, d, S = ny(); line(d, S, (.5, 0), (.5, .93), .010, (150, 128, 100)); needles(d, S, (.5, .02), (.5, .97), .075, 90, 42, .0075, G)
for k in range(8):
    y = .06 + k * .105; L = (.46 - .042 * k) * r.uniform(.88, 1.05)
    for sg in (-1, 1): an = math.radians(48 + r.normal() * 4); a = (.5, y + sg * .012); b = (.5 + sg * L * math.sin(an), y + L * math.cos(an) * .92); line(d, S, a, b, .007, (150, 128, 100)); needles(d, S, a, b, .066, int(130 * L) + 8, 42, .0072, G)
A = spar(im, 'barr'); im, d, S = ny(); line(d, S, (.5, 0), (.5, .55), .014, (170, 125, 90))
for k in range(150): f = r.uniform(.12, .58); an = r.normal() * (.95 - .5 * f); L = r.uniform(.28, .42); p = (.5, f); line(d, S, p, (.5 + math.sin(an) * L, f + math.cos(an) * L), .0062, np.array(G) * r.uniform(.72, 1.2))
B = spar(im, 'tall'); im, d, S = ny(); line(d, S, (.5, 0), (.52, .5), .007, (150, 120, 95)); line(d, S, (.52, .5), (.44, .92), .005, (150, 120, 95))
for k, (x, y, an) in enumerate(((.5, .16, -70), (.51, .27, 62), (.52, .42, -58), (.52, .52, 48), (.49, .66, -46), (.47, .74, 38), (.44, .88, -8))):
    an = math.radians(an); t = np.array([math.sin(an), math.cos(an)]); s = np.array([t[1], -t[0]]); L = r.uniform(.25, .31); p0 = np.array([x, y]); b = p0 + t * .05; line(d, S, p0, b, .005, (160, 140, 105)); g = np.array((214, 222, 196)) * r.uniform(.8, 1.12); pts = [b + t * L * f + s * sg * L * .40 * w for sg, seq in ((1, ((0, 0), (.12, .55), (.28, .95), (.45, .88), (.7, .45), (1, 0))), (-1, ((.7, .45), (.45, .88), (.28, .95), (.12, .55)))) for f, w in seq]; d.polygon([(q[0] * S, (1 - q[1]) * S) for q in pts], fill=(*[int(min(255, v)) for v in g], 255)); line(d, S, b, b + t * L * .9, .004, g * .82)
C = spar(im, 'blad'); o = Image.new('RGBA', (780, 256), (120, 150, 190, 255)); [o.paste(x, (i * 262, 0), x) for i, x in enumerate((A, B, C))]; o.convert('RGB').save('../kvist.jpg')
