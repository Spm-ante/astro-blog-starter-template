# film.py : develops the linear picture. Standalone: film.py dir id[,id] ev wb [key] redevelops saved .npz without rendering again
import bpy, sys, os, math, numpy as np
# ---- film: linear picture -> lens bloom, halation, corner falloff, a hair of colour fringing -> AgX -> grain
from scipy.ndimage import gaussian_filter as G, zoom, map_coordinates
def film(raw, den, path, seed=1):
    h, w = den.shape[:2]; L_ = den + np.clip(raw - den, -.10 * den - .002, .10 * den + .002) * .22; k = w / 1800; lum = L_ @ np.array([.2126, .7152, .0722]); wh = np.percentile(lum, 97); hi = L_ * np.clip((lum / wh - .75) / 1.5, 0, 1)[..., None]
    hi = np.minimum(hi, wh * 12); bl = sum(a * np.stack([G(hi[..., c], s * k) for c in range(3)], -1) for a, s in ((.045, 4), (.030, 16), (.018, 60))); bl[..., 0] *= 1.10; bl[..., 2] *= .92; L_ = L_ * .955 + bl
    yy, xx = np.mgrid[0:h, 0:w]; u, v = (xx - w / 2) / (w / 2), (yy - h / 2) / (w / 2); r2 = u * u + v * v; L_ = L_ * (1 - .17 * r2 - .05 * r2 * r2)[..., None]
    for c, e in ((0, .00035), (2, -.00035)): L_[..., c] = map_coordinates(L_[..., c], [yy + v * r2 * e * w / 2, xx + u * r2 * e * w / 2], order=1, mode='nearest')
    im = bpy.data.images.new('film', w, h, float_buffer=True, alpha=False); im.colorspace_settings.name = 'Linear Rec.709'; px = np.ones((h, w, 4), np.float32); px[..., :3] = L_[::-1]; im.pixels.foreach_set(px.ravel()); sc = bpy.context.scene; s_ = sc.render.image_settings; s_.file_format = 'PNG'; s_.color_depth = '16'; im.save_render(path + '.png', scene=sc); bpy.data.images.remove(im)
    from PIL import Image
    import cv2
    a = cv2.imread(path + '.png', cv2.IMREAD_UNCHANGED).astype(np.float32)[..., :3][..., ::-1] / 65535
    r = np.random.default_rng(seed); g = G(r.normal(size=(h, w)), .55 * max(k, .6)); g /= g.std(); gc = np.stack([G(r.normal(size=(h, w)), .7) for _ in range(3)], -1); gc /= gc.std(); y = a.mean(-1, keepdims=True); a = a + (.0068 * g[..., None] + .0026 * gc) * (.35 + 1.3 * np.sqrt(np.clip(y * (1 - y), 0, 1)))
    Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)).save(path + '.tmp.jpg', quality=94, subsampling=0); os.replace(path + '.tmp.jpg', path + '.jpg'); os.remove(path + '.png')

def auto(den, key): ly = np.clip(den @ np.array([.2126, .7152, .0722]), 1e-6, None); lo, hi = np.percentile(ly, (2, 92)); return math.log2(key / math.exp(np.log(np.clip(ly, lo, hi)).mean()))
if __name__ == '__main__':
    D, IDS, ev, wb = sys.argv[1], sys.argv[2].split(','), sys.argv[3], float(sys.argv[4]); vs = bpy.context.scene.view_settings; vs.view_transform = 'AgX'; vs.look = sys.argv[5] if len(sys.argv) > 5 else 'AgX - Medium High Contrast'; vs.use_white_balance = True; vs.white_balance_temperature = wb
    for i in IDS: z = np.load(f'{D}/{i}.npz'); den, raw = z['den'].astype(np.float64), z['raw'].astype(np.float64); e = auto(den, float(ev[1:])) if ev[0] == 'k' else float(ev); vs.exposure = e; film(raw, den, f'{D}/{i}'); print(i, 'ev', round(e, 2))
