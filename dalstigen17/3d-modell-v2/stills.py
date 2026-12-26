# stills.py W H SPP outdir id[,id] : same cameras, date and time as the chapters in the web view (stills.json)
from scene import *; import house, furn, site_
from lib import BUCKETS
W, H, SPP, OUT, IDS = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5].split(',')
V = json.load(open(f'{HERE}/stills.json')); os.makedirs(OUT, exist_ok=True); reset(); house.build(); furn.build(); site_.build()
b = BUCKETS[('R_old', 'clay')]; bV, bN, bU, bF = b.arrays(); q = bV[bF]; bad = (q[..., 2].min(1) < 2.33) & (q[..., 1].max(1) < 5.4) & (q[..., 1].min(1) > 4.1); b.V, b.N, b.U, b.F, b.n = [bV], [bN], [bU], [bF[~bad]], len(bV); print('porch tiles under the ceiling removed', int(bad.sum()))   # noqa
print('tris', load(), flush=True)
for l in furn.LAMPS: lamp(l[:3], 1.0, r=max(.03, l[3] * .9))
UTE = {'oversikt': .1, 'ankomsten': .1, 'kvallen': .45, 'vintertradgarden': .35}
DAG = {'sovrummet': (.12, .15), 'barnrum-1': (.12, .1), 'barnrum-2': (.12, .9), 'hallen': (.2, .1)}   # lamps dimmed by day
for i in IDS:
    if os.path.exists(f'{OUT}/{i}.jpg'): continue
    v = V[i]; el = v['el']; sky(v['az'], max(el, .05)); lk = DAG.get(i, (1, 0))[0] + 2.2 * min(1, max(0, (6 - el) / 6)); [setattr(o.data, 'energy', lk * (34 if o.data.shadow_soft_size > .15 else 20)) for o in bpy.data.objects if o.type == 'LIGHT']
    if el < .3: bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value = math.exp(min(0, el) / 2.2); [setattr(n, 'sun_disc', el > -.2) for n in bpy.context.scene.world.node_tree.nodes if n.type == 'TEX_SKY']
    vs = bpy.context.scene.view_settings; vs.use_white_balance = True; vs.white_balance_temperature = 5900 if i in UTE else 4900; m = tuple(v['m']); camera(v['p'], m + (v['p'][2],) if len(m) == 2 else m, v['f'], v.get('s', 0), level=len(m) == 2); setup(W, H, SPP, v['ev'] + UTE.get(i, .6) + DAG.get(i, (1, 0))[1]); bpy.context.scene.camera.data.sensor_fit = 'HORIZONTAL'; shoot(f'{OUT}/{i}.jpg')
