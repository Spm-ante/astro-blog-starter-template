# Sky dome for the web view: same sky model as the stills, sun-relative, upper half only.
from scene import *
ELS = [.0, .6, 2, 5, 10, 18, 30, 46, 56]; W_, H_ = 128, 64; reset(); sc = bpy.context.scene; setup(W_, H_ * 2, 16, 0); sc.cycles.use_denoising = False; sc.render.threads_mode = 'FIXED'; sc.render.threads = 1
c = bpy.data.cameras.new('p'); c.type = 'PANO'; c.panorama_type = 'EQUIRECTANGULAR'; o = bpy.data.objects.new('p', c); sc.collection.objects.link(o); sc.camera = o; o.rotation_euler = (math.pi / 2, 0, 0); out, info = [], {}
for el in ELS:
    sky(NORTH, max(el, .05), .02).sun_disc = False; p = f'{HERE}/sky_{el}.exr'; sc.render.image_settings.file_format = 'OPEN_EXR'; sc.render.image_settings.color_depth = '32'; sc.render.filepath = p; bpy.ops.render.render(write_still=True); im = bpy.data.images.load(p); a = np.empty(W_ * H_ * 2 * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(H_ * 2, W_, 4)[H_:, :, :3].copy(); os.remove(p)
    th = (np.arange(H_) + .5) / H_ * math.pi / 2; dw = (math.pi / 2 / H_) * (2 * math.pi / W_) * np.cos(th); info[el] = [round(float(x), 5) for x in (a * (np.sin(th) * dw)[:, None, None]).sum((0, 1))]; out.append(a)
A = np.stack(out); m = np.maximum(A.max(-1), 1e-9); e = np.ceil(np.log2(m)); rgbe = np.concatenate([np.clip(A / 2 ** e[..., None] * 255, 0, 255), np.clip(e + 128, 0, 255)[..., None]], -1).round().astype(np.uint8); os.makedirs('web/data', exist_ok=True); rgbe.tofile('web/data/himmel.bin'); json.dump(dict(w=W_, h=H_, els=ELS, e=[info[x] for x in ELS]), open('web/sky.json', 'w')); print(json.dumps(info), rgbe.nbytes)
