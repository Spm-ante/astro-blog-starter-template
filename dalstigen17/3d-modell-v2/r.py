# usage: r.py W H SPP out-prefix view[,view...]
from scene import *; import house, furn, importlib.util
W, H, SPP, OUT, VS = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5].split(',')
Z = 2.88
# view: loc, target, lens, shift, portrait, exposure, (azimuth, elevation), lamps
VIEWS = {'trapp': ((6.3, -6.2, 1.5), (8.9, -9.0), 20, .05, 0, -.1, (262, 30), 1), 'vind': ((8.9, -7.6, Z + 1.55), (6.2, -9.6), 19, 0, 0, .1, (262, 30), 1), 'gavel': ((7.6, -4.9, 1.5), (3.7, -1.2), 20, .1, 0, -2.5, (265, 26), 1), 'kok': ((3.22, 2.30, 1.55), (8.73, 3.02), 21, -.02, 0, -.55, (258, 26), 1), 'vinter': ((5.35, -5.05, 1.55), (8.2, -.6), 20, .10, 0, -2.5, (265, 30), 1), 'vardag': ((5.75, -6.35, 1.5), (1.9, -11.2), 21, -.03, 0, -.35, (258, 26), 1), 'hall': ((6.12, -9.5, 1.5), (8.55, -6.0), 20, .06, 0, -.15, (262, 30), 1),
 'sovrum': ((4.55, -9.66, Z + 1.5), (1.45, -11.35), 21, .02, 0, -.4, (245, 26), 1), 'barn1': ((3.05, -5.95, Z + 1.55), (1.75, -9.0), 20, .05, 1, -.2, (285, 20), 1), 'barn2': ((5.35, -8.22, Z + 1.5), (4.55, -5.9), 19, .0, 0, .25, (290, 20), 1), 'dusch': ((6.05, -10.62, Z + 1.5), (8.9, -11.6), 18, -.02, 0, .2, (110, 25), 1), 'uhall': ((6.1, -10.2, Z + 1.55), (8.6, -6.6), 20, 0, 0, .1, (262, 30), 1), 'skank': ((5.9, 1.0, 1.5), (8.8, 1.35), 24, -.03, 0, -.5, (258, 24), 1), 'entrein': ((5.9, 3.95, 1.5), (3.6, 5.0), 22, -.02, 0, -.3, (262, 24), 1), 'lounge': ((7.9, -1.0, 1.5), (4.2, -4.6), 20, .06, 0, -2.4, (285, 18), 1),
 'gard': ((-1.9, -3.9, 1.45), (6.0, -1.9), 20, .10, 0, -3.6, (285, 14), 1), 'kvall': ((-1.9, -3.9, 1.45), (6.0, -1.9), 20, .10, 0, -.9, (322, .4), 1.6), 'entre': ((5.6, 12.4, .75), (4.5, 5.5), 26, .14, 0, -3.6, (330, 20), 1), 'soder': ((-5.0, -19.0, 1.5), (5.0, -8.5), 26, .13, 0, -4.4, (235, 34), 1), 'vast': ((-16.0, -5.5, 2.6), (4.0, -3.2), 30, .06, 0, -4.2, (275, 22), 1), 'flyg': ((-17, 7, 13), (4.2, -3.6, 1.2), 32, 0, 0, -4.4, (270, 32), 1)}
if __name__ == '__main__':
    reset(); house.build(); furn.build()
    import site_; site_.build()
    print('tris', load(), flush=True); w = None
    for l in furn.LAMPS: lamp(l[:3], 1.0, r=max(.03, l[3] * .9))
    for v in VS:
        loc, tgt, f, sh, por, ex, (az, el), lk = VIEWS[v]; sky(az, el); [setattr(o.data, 'energy', lk * (34 if o.data.shadow_soft_size > .15 else 20)) for o in bpy.data.objects if o.type == 'LIGHT']
        bpy.context.scene.view_settings.use_white_balance = True; bpy.context.scene.view_settings.white_balance_temperature = 5900
        camera(loc, tgt + (loc[2],) if len(tgt) == 2 else tgt, f, sh, level=len(tgt) == 2); setup(*((H, W) if por else (W, H)), SPP, ex); bpy.context.scene.camera.data.sensor_fit = 'VERTICAL' if por else 'HORIZONTAL'; bpy.context.scene.camera.data.sensor_height = 36; shoot(f'{OUT}_{v}.jpg')
