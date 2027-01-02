# Cycles light bake: sky + bounced sun per time of day, and lamps. Direct sun is left to the viewer's shadow map.
from scene import *; import scene, prep, furn, house, site_, pyoidn
SPP = int(sys.argv[1]); ONLY = sys.argv[2].split(',') if len(sys.argv) > 2 else None; OUT = f'{HERE}/bake2'; GML = f'{HERE}/bake'; os.makedirs(OUT, exist_ok=True)
SETS = {'S0': (95, 28), 'S1': (180, 46), 'S2': (245, 36), 'S3': (285, 16), 'S4': (322, .6), 'S5': None}
SCF = .02   # the sky model is in W/m2-like units; keep the bakes near 1
reset(); prep.model(); charts, vtx, H = prep.split(); BK = dict(lib.BUCKETS); LAMPS = list(furn.LAMPS); t = load(); sc = bpy.context.scene; FC, FH = charts, H; from delmatch import match; A_, B_, ci, vi = match('../gml.npz', '../ny.npz'); assert len(ci) == len(charts) and len(vi) == sum(len(q['V']) for q in vtx) and np.allclose(B_['P'], np.concatenate([q['V'] for q in vtx])), 'ny.npz is out of date'
from tvinga import tvinga; ci, vi = tvinga(FC, B_, ci, vi)
new = np.nonzero(ci < 0)[0]; charts = [dict(FC[i]) for i in new]; ps, H = prep.pack([(c['pw'] + 6, c['ph'] + 6) for c in charts], 1024); [c.update(x=x + 3, y=y + 3) for c, (x, y) in zip(charts, ps)]; H += 3; print('scene', t, 'atlas', H, flush=True)
white = bpy.data.materials.new('proxy'); white.use_nodes = True; N = white.node_tree.nodes; N.clear(); o = N.new('ShaderNodeOutputMaterial'); d = N.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = (.8, .8, .8, 1); white.node_tree.links.new(d.outputs[0], o.inputs[0]); tn = N.new('ShaderNodeTexImage'); N.active = tn
def proxy(name, V, Nn, UV, F):
    me = bpy.data.meshes.new(name); me.from_pydata([], [], []); nv, nf = len(V), len(F); me.vertices.add(nv); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.loops.add(nf * 3); me.loops.foreach_set('vertex_index', F.astype(np.int32).ravel()); me.polygons.add(nf); me.polygons.foreach_set('loop_start', np.arange(0, nf * 3, 3, dtype=np.int32)); me.update(calc_edges=True); uv = me.uv_layers.new(name='uv'); uv.data.foreach_set('uv', UV[F].astype(np.float32).ravel()); me.normals_split_custom_set_from_vertices(Nn.astype(np.float32)); me.materials.append(white)
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); ob.visible_diffuse = ob.visible_glossy = ob.visible_transmission = ob.visible_shadow = ob.visible_volume_scatter = False; return ob
W = 1024; V, Nn, UV, F = [], [], [], []; k = 0
for c in charts:
    ins = min(.010, (c['a1'] - c['a0']) * .1, (c['b1'] - c['b0']) * .1); q = [(c['a0'] + ins, c['b0'] + ins), (c['a1'] - ins, c['b0'] + ins), (c['a1'] - ins, c['b1'] - ins), (c['a0'] + ins, c['b1'] - ins)]; V += [c['e1'] * a + c['e2'] * b + c['n'] * (c['d'] + .004) for a, b in q]; Nn += [c['n']] * 4; UV += [((c['x'] + i * c['pw']) / W, (c['y'] + j * c['ph']) / H) for i, j in ((0, 0), (1, 0), (1, 1), (0, 1))]; F += [(k, k + 1, k + 2), (k, k + 2, k + 3)]; k += 4
V, Nn, UV, F = map(np.array, (V, Nn, UV, F)); print('chart winding', round(float((np.einsum('ij,ij->i', np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), Nn[F[:, 0]]) > 0).mean()), 3)); PL = proxy('LM', V, Nn, UV, F)
P, Q = [], []
for q in vtx:
    c = np.zeros_like(q['V']); n = np.zeros(len(q['V'])); cen = q['V'][q['F']].mean(1)
    for j in range(3): np.add.at(c, q['F'][:, j], cen); np.add.at(n, q['F'][:, j], 1)
    d = c / np.maximum(n, 1)[:, None] - q['V']; L = np.linalg.norm(d, axis=1, keepdims=True); nn = q['N'].copy(); lf = q['m'] in prep.LEAF; nn = nn + [0, 0, 1.0] if lf else nn; nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9; P.append(q['V'] + d / (L + 1e-9) * np.minimum(.03, .3 * L) + nn * (.02 if lf else .006)); Q.append(nn)
P, Q = np.concatenate(P), np.nan_to_num(np.concatenate(Q)); Q[np.linalg.norm(Q, axis=1) < .5] = [0, 0, 1]; NV = len(P); P, Q = P[vi < 0], Q[vi < 0]; nv = len(P); VW = 1024; VH = math.ceil(nv / VW); t1 = np.cross(Q, np.where(np.abs(Q[:, 2:3]) < .9, [[0, 0, 1.]], [[1., 0, 0]])); t1 /= np.linalg.norm(t1, axis=1, keepdims=True); t2 = np.cross(Q, t1); px = np.arange(nv) % VW; py = np.arange(nv) // VW; e = .0008
PV = proxy('VX', np.stack([P - t1 * e - t2 * e, P + t1 * e - t2 * e, P + t2 * e], 1).reshape(-1, 3), np.repeat(Q, 3, 0), np.stack([np.stack([(px + a) / VW, (py + b) / VH], 1) for a, b in ((.1, .1), (.9, .1), (.5, .95))], 1).reshape(-1, 2), np.arange(nv * 3).reshape(-1, 3)); print('verts', nv, VW, VH, flush=True)
setup(64, 64, SPP, 0); c = sc.cycles; c.use_adaptive_sampling = False; c.samples = SPP; c.use_denoising = False; c.sample_clamp_indirect = 8; c.diffuse_bounces = 5; c.max_bounces = 8; sc.render.bake.use_pass_color = False; sc.render.bake.margin = 0; sc.render.bake.use_clear = True; sc.render.bake.use_selected_to_active = False
sunl = bpy.data.lights.new('sun', 'SUN'); so = bpy.data.objects.new('sun', sunl); sc.collection.objects.link(so); sunl.angle = math.radians(1.2); LO = [lamp(l[:3], 0, r=max(.03, l[3] * .9)) for l in LAMPS]; col = bpy.data.collections.new('noprox'); so.light_linking.receiver_collection = col; [col.objects.link(x) for x in (PL, PV)]
for co in col.collection_objects: co.light_linking.link_state = 'EXCLUDE'
def bakeimg(ob, w, h, pf={'DIRECT', 'INDIRECT'}):
    im = bpy.data.images.new('b', w, h, float_buffer=True, alpha=False); im.colorspace_settings.name = 'Non-Color'; tn.image = im
    for x in bpy.context.selected_objects: x.select_set(False)
    ob.select_set(True); bpy.context.view_layer.objects.active = ob; bpy.ops.object.bake(type='DIFFUSE', pass_filter=pf); a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); return a.reshape(h, w, 4)[..., :3] * math.pi
def denoise(a):
    d = pyoidn.Device(); d.commit(); f = pyoidn.Filter(d, 'RTLightmap'); a = np.ascontiguousarray(a, np.float32); out = np.zeros_like(a); f.set_image('color', a, pyoidn.OIDN_FORMAT_FLOAT3, a.shape[1], a.shape[0]); f.set_image('output', out, pyoidn.OIDN_FORMAT_FLOAT3, a.shape[1], a.shape[0]); f.commit(); f.execute(); return out
# direct sun colour by elevation: a white card facing the sun, disc on minus disc off
def suncol(el):
    r = []
    card = bpy.data.objects.get('card')
    if not card: card = proxy('card', np.array([[-1, -1, 0], [1, -1, 0], [0, 1, 0.]]) * 5, np.repeat([[0, 0, 1.]], 3, 0), np.array([[-.5, -.5], [1.5, -.5], [.5, 2.]]), np.array([[0, 1, 2]]))
    from mathutils import Vector
    card.location = (0, 0, 300); card.rotation_euler = Vector(sunvec(180, el)).to_track_quat('Z', 'Y').to_euler()
    for s in (1, 0): sk = sky(180, el, SCF); sk.sun_disc = bool(s); r.append(bakeimg(card, 4, 4, {'DIRECT'}).mean((0, 1)))
    return (r[0] - r[1]).tolist()
sp = c.samples; c.samples = 256
if not os.path.exists(f'{OUT}/sun.json'): T = {str(e): suncol(e) for e in (.6, 1.5, 3, 5, 8, 12, 16, 22, 28, 36, 46, 54)}; json.dump(T, open(f'{OUT}/sun.json', 'w'))
SUN = {float(k): v for k, v in json.load(open(f'{OUT}/sun.json')).items()}; c.samples = sp; print({k: [round(x, 2) for x in v] for k, v in SUN.items()}, flush=True)
glow = bpy.data.materials['glow'].node_tree.nodes['Emission']
np.save(f'{OUT}/meta.npy', np.array([prep.AW, FH, 1024, math.ceil(NV / 1024), NV]))
from scipy.ndimage import distance_transform_edt
ms = np.zeros((H, W), bool)
for c_ in charts: ms[c_['y']:c_['y'] + c_['ph'], c_['x']:c_['x'] + c_['pw']] = True
ix = distance_transform_edt(~ms, return_distances=False, return_indices=True)
def hop(s, a, b):   # old light where nothing changed, new light for the rest
    a = np.nan_to_num(a); dn = denoise(a[ix[0], ix[1]]); O, OH, _, _, onv = np.load(f'{GML}/meta.npy').astype(int)
    for kind, src in (('lm_raw', a), ('lm', dn), ('lm2', dn)):
        o = np.load(f'{GML}/{s}_{kind}.npy').reshape(OH, O, 3); f = np.zeros((FH, prep.AW, 3), np.float32); k = 0
        for i, c_ in enumerate(FC):
            if ci[i] >= 0: x0, y0 = A_['C'][ci[i]][13:15].astype(int); q = o[y0:y0 + c_['ph'], x0:x0 + c_['pw']]
            else: d_ = charts[k]; k += 1; q = src[d_['y']:d_['y'] + d_['ph'], d_['x']:d_['x'] + d_['pw']]
            f[c_['y']:c_['y'] + c_['ph'], c_['x']:c_['x'] + c_['pw']] = q
        np.save(f'{OUT}/{s}_{kind}.npy', f)
    v = np.zeros((NV, 3), np.float32); ov = np.load(f'{GML}/{s}_vx.npy'); v[vi >= 0] = ov[vi[vi >= 0]]; v[vi < 0] = np.nan_to_num(b); np.save(f'{OUT}/{s}_vx.npy', v)
    q = np.nonzero(vi < 0)[0]; w = np.nonzero(vi >= 0)[0]; print('  light level new / kept', round(float(v[q].mean()), 3), round(float(v[w].mean()), 3), flush=True)
for s, p in SETS.items():
    if ONLY and s not in ONLY: continue
    t0 = time.time()
    if p:
        sk = sky(*p, SCF); sk.sun_disc = False; sv = sunvec(*p); from mathutils import Vector; so.rotation_euler = Vector(sv).to_track_quat('Z', 'Y').to_euler(); E = [np.interp(p[1], sorted(SUN), [SUN[k][i] for k in sorted(SUN)]) for i in range(3)]; m = max(E); sunl.energy = m if s != 'S4' else 0; sunl.color = [x / m for x in E]; glow.inputs[1].default_value = 0
        for l in LO: l.data.energy = 0; l.hide_render = True
    else:
        w = bpy.data.worlds.new('n'); w.use_nodes = True; w.node_tree.nodes['Background'].inputs[1].default_value = 0; sc.world = w; sunl.energy = 0; glow.inputs[1].default_value = 0
        for l in LO: l.hide_render = False; l.data.energy = 34 if l.data.shadow_soft_size > .15 else 20
    c.samples = SPP; a = bakeimg(PL, W, H); t1 = time.time(); c.samples = SPP * 2; b = bakeimg(PV, VW, VH); t2 = time.time(); hop(s, a, b.reshape(-1, 3)[:nv]); print(s, 'lm', round(t1 - t0), 's vx', round(t2 - t1), 's', a.mean().round(3), b.mean().round(3), 'pctl', np.percentile(b, [5, 50, 95, 99.5]).round(3), flush=True)
