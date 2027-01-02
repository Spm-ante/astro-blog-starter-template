# foto.py W H SPP out vy[,vy] : photographic stills. Same model and measures as the web view, but a real camera (lens, eye height, depth of field,
# film response) and richer surfaces: rounded edges, wear, brush marks, uneven sheen, wavy old glass, leaves that differ.
from scene import *; import house, furn, site_
from lib import BUCKETS, STATE, at, lathe, box, grid
W, H, SPP, OUT, IDS = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5].split(',')
# lens mm, eye (x, y, z), target, f-stop, focus distance (m), exposure, white balance K, lamps
ST = json.load(open(f'{HERE}/stills.json'))   # same date and time of day as the chapters in the web view
VY = {
 'kok-a': dict(f=25, p=(3.16, 1.35, 1.36), m=(8.0, 3.68), s=-.016, N=5.6, d=3.4, key=.23, wb=4550, lk=.35, k='koket'),
 'kok-b': dict(f=25, p=(3.98, 3.86, 1.36), m=(8.2, 2.42), s=-.04, N=5.6, d=3.2, key=.23, wb=4550, lk=.35, k='koket'),
 'kok-nara': dict(f=50, p=(5.25, 1.55, 1.27), m=(6.45, 3.15, 1.01), s=0, N=2.8, d=1.17, key=.205, wb=4500, lk=.35, k='koket'),
 'lofttrappan': dict(f=22, p=(5.05, 1.62, 1.36), m=(3.72, 5.0), s=.05, N=5.6, d=2.9, key=.23, wb=4550, lk=.35, k='koket'),
 'forhallen': dict(f=17, p=(3.86, 7.34, 1.36), m=(5.20, 5.70), s=-.03, N=5.6, d=1.9, key=.24, wb=4900, lk=.5, k='ankomsten'),
 'forhallen-b': dict(f=18, p=(4.60, 5.60, 1.36), m=(4.75, 7.5), s=-.03, N=5.6, d=1.9, key=.24, wb=4900, lk=.5, k='ankomsten'),
 'loftet-2': dict(f=20, p=(2.62, 2.62, 3.94), m=(8.0, 2.9), s=-.03, N=5.6, d=3.0, key=.24, wb=4700, lk=.35, k='koket'),
 'loftet': dict(f=20, p=(6.9, 2.75, 3.94), m=(2.0, 2.80), s=-.02, N=5.6, d=3.0, key=.24, wb=4700, lk=.35, k='koket'),
 'oversikt': dict(f=35, p=(-17, 7, 12), m=(4.4, -3.4, 1.0), N=8, d=24, wb=5700, lk=0, sun=.9, key=.17),
 'ankomsten': dict(f=35, p=(7.4, 15.6, 1.5), m=(4.3, 5.5), s=.07, N=8, d=10, wb=5700, lk=0, sun=.9, key=.17),
 'vintertradgarden': dict(f=24, p=(4.15, -5.05, 1.40), m=(7.9, -.7), s=.05, N=5.6, d=3.4, wb=5500, lk=.9, sun=.7, key=.18),
 'hallen': dict(f=23, p=(6.18, -9.30, 1.40), m=(8.35, -5.8), s=.05, N=5.6, d=2.6, wb=4700, lk=.35, key=0.24),
 'vardagsrummet': dict(f=25, p=(5.62, -6.75, 1.35), m=(2.05, -11.2), s=-.02, N=5.6, d=4.0, wb=4700, lk=.3, key=0.235),
 'vardagsrummet-2': dict(f=23, p=(5.35, -9.75, 1.38), m=(3.95, -6.40), s=-.02, N=5.6, d=3.4, wb=4700, lk=.3, key=0.235, k='vardagsrummet'),
 'sovrummet': dict(f=23, p=(4.02, -6.05, 4.22), m=(2.15, -9.2), s=.03, N=5.6, d=2.9, wb=4700, lk=.3, key=0.26),
 'barnrum-2': dict(f=21, p=(1.32, -10.02, 4.22), m=(4.35, -11.55), s=-.03, N=5.6, d=2.7, wb=4700, lk=.3, key=0.27),
 'barnrum-1': dict(f=18, p=(5.36, -5.96, 4.24), m=(6.72, -9.0), s=.05, N=5.6, d=2.6, wb=4700, lk=.3, key=0.26),
 'tvatt': dict(f=18, p=(8.86, -10.98, 1.45), m=(6.30, -10.42), s=-.10, N=5.6, d=2.2, wb=4900, lk=.5, key=0.25, k='hallen'),
 'passagen': dict(f=22, p=(9.0, -9.62, 4.40), m=(3.9, -9.80), s=-.03, N=5.6, d=2.6, wb=4700, lk=.5, key=0.29, k='hallen'),
 'duschen': dict(f=21, p=(6.16, -10.62, 4.24), m=(8.9, -11.55), s=-.02, N=5.6, d=2.4, wb=4700, lk=.5, key=0.24),
 'sovrummet-2': dict(f=16, p=(4.05, -8.98, 4.10), m=(2.05, -6.10, 5.12), N=5.6, d=2.6, wb=4700, lk=.3, key=0.26, k='sovrummet'),
 'prov-ute': dict(f=60, p=(-3, 6, 9), m=(4.0, -6.6, 5.2), N=8, d=14, wb=5700, lk=0, sun=.9, key=.17, k='oversikt'),
 'prov-so': dict(f=28, p=(14.6, -16.0, 5.2), m=(8.6, -11.6, .9), N=8, d=14, wb=5700, lk=0, sun=.9, key=.17, k='oversikt'),
 'prov-mur': dict(f=24, p=(1.6, -12.95, 1.5), m=(9.5, -13.9), s=0, N=8, d=5, wb=5700, lk=0, sun=.9, key=.17, k='oversikt'),
 'prov-gavel': dict(f=28, p=(-1.4, -2.75, 1.5), m=(6, -2.75), s=.06, N=8, d=5, wb=5700, lk=.3, sun=.9, key=.17, k='vintertradgarden'),
 'prov-hus': dict(f=22, p=(7.9, -5.05, 1.5), m=(4.6, -.1), s=.10, N=8, d=4, wb=5500, lk=.9, sun=.7, key=.18, k='vintertradgarden'),
 'kvallen': dict(f=25, p=(-2.4, -3.95, 1.42), m=(5.8, -1.95), s=.07, N=4, d=5.5, wb=4800, lk=2.8, key=.10),
}
os.makedirs(OUT, exist_ok=True); reset()
def lantern(x, y, z, r, top, squash=.92, ribs=11, group='g'):   # rice paper lamp, 40 cm in the bedrooms, wire ribs, small opening at the top
    r = min(r, .20) if group in ('sov', 'b1', 'b2') else .172 if group == 'hall' and z < 3 else r; n = 21; q = np.linspace(-1.40, 1.40, n * 4 + 1); w = np.abs(np.sin(np.linspace(0, n * np.pi, len(q)))); lathe('paper', [(r * math.cos(t) * (.985 + .015 * (1 - k) ** 1.5 + .004 * k), r * squash * math.sin(t)) for t, k in zip(q, w)], x, y, z, 96, sharp=70); lib.tube('iron', [(x, y, z + r * squash * .98), (x, y, top)], .0022, 6); lib.cyl('white', x, y, top - .035, top, .045, seg=24); furn.LAMPS.append((*furn.wpos((x, y, z)), r, group))
furn.lantern = lantern; pl0 = furn.pleatlamp; furn.pleatlamp = lambda x, y, z, r0, r1, h, top, **k: pl0(x, y, z, r0, r1, h, 2.201 if k.get('group') == 'kok' else top, **k)   # hung from the underside of the beam
lib.TAT = 2; house.build(); furn.build(); site_.build()
def cut(key, lo, hi):
    b = BUCKETS[key]; bV, bN, bU, bF = b.arrays(); q = bV[bF]; bad = (q.min(1) >= np.array(lo)).all(1) & (q.max(1) <= np.array(hi)).all(1); b.V, b.N, b.U, b.F, b.n = [bV], [bN], [bU], [bF[~bad]], len(bV); return int(bad.sum())
mats.M['limpa'] = dict(c=mats.C('B98249'), r=.8); mats.M['crumb'] = dict(c=mats.C('C99A5C'), r=.9)
def limpa(x, y, z, L=.29, B=.165, Hh=.112, rz=-37):   # sourdough loaf: floured crust, one long opened cut with an ear and two short ones; u = cut, v = flour
    a = math.radians(rz); u, v = np.meshgrid(np.linspace(0, 1, 460), np.linspace(0, 1, 300), indexing='ij'); t = (u - .5) * 2; r = np.clip(1 - np.abs(t) ** 2.35, 0, 1) ** .56; th = v * 2 * np.pi; c, s = np.cos(th), np.sin(th)
    X, Y, Z = t * L / 2, r * B / 2 * np.sign(c) * np.abs(c) ** .94, np.where(s > 0, r ** .85 * Hh * .76 * np.abs(s) ** .92, -r * Hh * .24 * np.abs(s) ** .45) + Hh * .24; no = furn.noise
    big = no(X * 17 + 3, Y * 19) ; med = no(X * 61, Y * 57 + Z * 31); fin = no(X * 190 + Z * 90, Y * 180); X = X + .003 * big * r; Y = Y + .003 * no(X * 15 + 9, Z * 21) * r; top = np.clip(s * 2.2, 0, 1); Z = Z + (.0035 * big + .0012 * med + .0005 * fin) * top
    def cut_(cx, cy, ang, le, wd, dp, ear):
        ca, sa = math.cos(ang), math.sin(ang); p = (X - cx) * ca + (Y - cy) * sa; q = -(X - cx) * sa + (Y - cy) * ca + .006 * no(p * 34 + cx * 50, p * 0 + 2) ; q = q - .010 * (1 - (p / le) ** 2); en = np.clip(1 - (np.abs(p) / le) ** 3, 0, 1) * top; w_ = wd * np.sqrt(np.clip(1 - (p / le) ** 2, .02, 1)); k = np.clip(1 - (np.abs(q) / w_) ** 2.4, 0, 1) * en; e = np.exp(-((q - w_ * 1.10) / .0045) ** 2) * en; return k, dp * k - ear * e, e
    C_, E_ = np.zeros_like(X), np.zeros_like(X)
    for ar in ((-.078, -.010, .80, .044, .0115, .0085, .0075), (.0, -.012, .80, .052, .0125, .0095, .0085), (.078, -.010, .80, .044, .0115, .0085, .0075)): k, d, e = cut_(*ar); Z = Z - d; C_ = np.maximum(C_, k); E_ = np.maximum(E_, e)
    Z = Z + .0016 * no(X * 120, Y * 140) * C_; fl = np.clip(.5 + .55 * no(X * 24 + 11, Y * 27) + .5 * no(X * 88, Y * 95), 0, 1) * np.clip(s * 1.7 - .15, 0, 1) * (1 - C_) * (1 - .9 * E_)
    grid('limpa', np.stack([x + X * math.cos(a) - Y * math.sin(a), y + X * math.sin(a) + Y * math.cos(a), z + Z], -1), np.stack([C_, fl + 2 * np.round(E_, 3).clip(0, .49)], -1))
def kniv(x, y, z, rz):
    with at(x, y, z, rz=rz):
        s = np.linspace(0, 1, 40); top = .016 - .003 * s - .012 * np.clip(s - .75, 0, 1) ** 2 * 16; bot = -.012 + .020 * np.clip(s - .55, 0, 1) ** 2 * 4.9; X = s * .19
        for zz, fl in ((.0032, False), (.0008, True)): grid('steel', np.stack([np.stack([X, bot, np.full(40, zz * .4 + .0005)], -1), np.stack([X, top, np.full(40, zz)], -1)], 1), np.stack([np.stack([X, bot], -1), np.stack([X, top], -1)], 1), flip=fl)
        lib.rbox((-.115, .004), (-.012, .015), (0, .018), 'walnut', r=.006, n=3); [cyl_('brass', -.09 + k * .035, .0015) for k in range(3)]
def cyl_(m, x, y): lib.cyl(m, x, y, .0178, .0186, .0032, seg=14)
print('foot board under the duvet', cut(('F_up', 'oak'), (3.14, -11.65, 3.0), (3.27, -9.85, 3.26)))
print('bread', cut(('F_old', 'bread'), (5.6, 2.3, .9), (6.0, 2.7, 1.1))); K = next(k for k in BUCKETS if k == ('F_old', 'bread'))
def smul():   # crumbs around the loaf
    r = np.random.default_rng(5); n = 90; a, q = r.uniform(0, 6.28, n), np.abs(r.normal(0, .10, n)) + .09; return [(5.87 + math.cos(i) * j * 1.5, 2.55 + math.sin(i) * j, r.uniform(.0008, .0022)) for i, j in zip(a, q)]
print('knife', cut(('F_old', 'steel'), (5.9, 2.5, .9), (6.15, 2.55, .94)))
with lib.layer('F_old'): limpa(5.87, 2.545, .922); kniv(6.30, 2.44, .9004, 62)
[furn.ball('crumb', x, y, (.9225 if 5.65 < x < 6.12 and 2.40 < y < 2.68 else .9005) + r * .5, r * .75, .6, 6, 4) for x, y, r in smul() if 5.3 < x < 7.5 and 2.27 < y < 3.5]
print('tris', load(), flush=True)

# ---- surfaces
def rik(name):
    m = bpy.data.materials.get(name)
    if not m or not m.use_nodes: return
    T = m.node_tree; N, L = T.nodes, T.links; b = next((n for n in N if n.type == 'BSDF_PRINCIPLED'), None)
    def nd(t, **k):
        n = N.new(t)
        for a, v in k.items(): n.inputs[a].default_value = v
        return n
    geo = N.new('ShaderNodeNewGeometry')
    def noise(scale, detail=4, stretch=None, rough=.55):
        n = nd('ShaderNodeTexNoise', Scale=scale, Detail=detail, Roughness=rough); src = geo.outputs['Position']
        if stretch: mp = nd('ShaderNodeMapping', Scale=stretch); L.new(src, mp.inputs[0]); src = mp.outputs[0]
        L.new(src, n.inputs['Vector']); return n.outputs[0]
    def rng_(v, a, b_, c, d):
        n = N.new('ShaderNodeMapRange'); L.new(v, n.inputs[0]); [setattr(n.inputs[i], 'default_value', x) for i, x in zip((1, 2, 3, 4), (a, b_, c, d))]; return n.outputs[0]
    def mt(op, a, b_):
        n = N.new('ShaderNodeMath'); n.operation = op
        for i, v in enumerate((a, b_)):
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L.new(v, n.inputs[i])
        return n.outputs[0]
    if name in ('glass', 'glassr'):   # old panes are never quite flat
        for g in [n for n in N if n.type == 'BSDF_GLOSSY']: bp = nd('ShaderNodeBump', Strength=.35, Distance=.002); L.new(noise(5, 2), bp.inputs['Height']); L.new(bp.outputs[0], g.inputs['Normal'])
        return
    if b is None: return
    def src(k): l = b.inputs[k].links; return l[0].from_socket if l else None
    def scale_col(f):
        c = src('Base Color'); mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1; cb = N.new('ShaderNodeCombineColor'); [L.new(f, cb.inputs[i]) for i in range(3)]
        if c: L.new(c, mx.inputs[6])
        else: mx.inputs[6].default_value = b.inputs['Base Color'].default_value
        L.new(cb.outputs[0], mx.inputs[7]); L.new(mx.outputs[2], b.inputs['Base Color'])
        for t in [n for n in N if n.type == 'BSDF_TRANSLUCENT']: L.new(mx.outputs[2], t.inputs[0])
    def rough(f, add=0.0):
        r = src('Roughness') or b.inputs['Roughness'].default_value; v = mt('ADD', mt('MULTIPLY', f, r), add); L.new(v, b.inputs['Roughness'])
    def bump(h, dist, strength=1.0):
        n0 = src('Normal'); bp = nd('ShaderNodeBump', Strength=strength, Distance=dist); L.new(h, bp.inputs['Height']); n0 and L.new(n0, bp.inputs['Normal']); L.new(bp.outputs[0], b.inputs['Normal'])
    def bevel(r, wear=0.0):
        n0 = src('Normal'); bv = N.new('ShaderNodeBevel'); bv.samples = 4; bv.inputs[0].default_value = r; n0 and L.new(n0, bv.inputs[1]); L.new(bv.outputs[0], b.inputs['Normal'])
        if wear:
            b2 = N.new('ShaderNodeBevel'); b2.samples = 3; b2.inputs[0].default_value = r * 1.3; dt = N.new('ShaderNodeVectorMath'); dt.operation = 'DOT_PRODUCT'; L.new(b2.outputs[0], dt.inputs[0]); L.new(geo.outputs['True Normal'], dt.inputs[1]); e = rng_(dt.outputs['Value'], .97, .80, 0, 1); k = mt('MULTIPLY', e, rng_(noise(14, 5), .52, .66, 0, wear)); scale_col(mt('SUBTRACT', 1, k))
    base = name.replace('_parl', '')
    if base in ('sage', 'green', 'red', 'white', 'trimw', 'ochreint', 'pink', 'extold', 'ochre'):
        scale_col(rng_(noise(1.7, 4), .3, .7, .955, 1.03)); bump(noise(1, 3, (26, 26, 420) if base != 'red' else (200, 200, 200)), .00022, .55); rough(rng_(noise(7, 5), .3, .7, .80, 1.18)); bevel(.0022, .30)
    elif name in ('oak', 'walnut', 'pine'):
        scale_col(rng_(noise(2.3, 5), .3, .7, .90, 1.06)); rough(rng_(noise(9, 6), .3, .7, .72, 1.25)); bump(noise(1, 4, (14, 260, 260)), .00025, .6); bevel(.0030, .22)
    elif name == 'floor': scale_col(rng_(noise(1.1, 5), .3, .7, 1.0, 1.12)); rough(rng_(noise(3.5, 6), .3, .7, .68, 1.20)); bump(noise(1, 4, (12, 240, 240)), .0003, .6)
    elif name == 'lime': scale_col(rng_(noise(.9, 5), .3, .7, .965, 1.015)); bump(noise(2.6, 5), .006, .28); bump(noise(38, 5, rough=.65), .0009, .55)
    elif name in ('ceilp', 'ceil'): scale_col(rng_(noise(1.3, 4), .3, .7, .965, 1.02)); bevel(.0020)
    elif name == 'brass': b.inputs['Roughness'].default_value = .27; scale_col(rng_(noise(22, 6), .35, .7, .78, 1.02)); rough(rng_(noise(35, 6), .3, .7, .75, 1.7)); bevel(.0012)
    elif name in ('steel', 'copper'): rough(rng_(noise(30, 6), .3, .7, .95, 1.12)); bevel(.001)
    elif name == 'black': rough(rng_(noise(6, 7, rough=.7), .42, .72, .5, 2.6)); bevel(.0015)
    elif name in ('porcelain', 'ceramic', 'ceramicg', 'ceramico'): scale_col(rng_(noise(9, 5), .3, .7, .95, 1.02)); bump(noise(11, 3), .0011, .35); rough(rng_(noise(18, 4), .3, .7, .8, 1.4)); bevel(.0035)
    elif name == 'zellige': bevel(.001)
    elif name in ('pot', 'clay', 'terracotta'): scale_col(rng_(noise(16, 6), .3, .72, .80, 1.10)); bump(noise(90, 5), .0005, .5)
    elif name == 'bread':
        z = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Position'], z.inputs[0]); cr = N.new('ShaderNodeValToRGB'); h = mt('ADD', rng_(geo.outputs['Pointiness'], .47, .53, 0, 1), mt('MULTIPLY', mt('SUBTRACT', noise(34, 6), .5), .9)); L.new(h, cr.inputs[0]); el = cr.color_ramp.elements; el[0].position, el[0].color = .12, (*lin((.86, .72, .50)), 1); el[1].position, el[1].color = .80, (*lin((.50, .27, .12)), 1); e = cr.color_ramp.elements.new(.42); e.color = (*lin((.72, .46, .23)), 1); L.new(cr.outputs[0], b.inputs['Base Color']); bump(noise(120, 6), .0014, .8); b.inputs['Roughness'].default_value = .62
    elif name == 'limpa':
        uv = N.new('ShaderNodeUVMap'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(uv.outputs[0], sp.inputs[0]); cr = N.new('ShaderNodeValToRGB'); L.new(mt('ADD', noise(19, 7, rough=.62), mt('MULTIPLY', noise(150, 3), .12)), cr.inputs[0]); el = cr.color_ramp.elements; el[0].position, el[0].color = .40, (*lin((.50, .28, .13)), 1); el[1].position, el[1].color = .74, (*lin((.80, .56, .31)), 1)
        def blend(c1, c2, f):
            mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(f, mx.inputs[0]); L.new(c1, mx.inputs[6]); (L.new(c2, mx.inputs[7]) if not isinstance(c2, tuple) else setattr(mx.inputs[7], 'default_value', (*lin(c2), 1))); return mx.outputs[2]
        fl = rng_(sp.outputs[1], .12, .80, 0, .95); fl = mt('MULTIPLY', fl, rng_(noise(240, 5, rough=.7), .34, .62, .25, 1.0)); ear = rng_(sp.outputs[1], 1.0, 1.9, 0, .8); c1 = blend(cr.outputs[0], (.90, .85, .76), fl); c2 = blend(c1, (.24, .12, .06), ear)
        c0 = N.new('ShaderNodeValToRGB'); L.new(noise(95, 6, rough=.65), c0.inputs[0]); q = c0.color_ramp.elements; q[0].position, q[0].color = .34, (*lin((.60, .36, .17)), 1); q[1].position, q[1].color = .68, (*lin((.88, .68, .42)), 1); L.new(blend(c2, c0.outputs[0], rng_(sp.outputs[0], .10, .55, 0, 1)), b.inputs['Base Color'])
        vo = nd('ShaderNodeTexVoronoi', Scale=95.0); vo.feature = 'DISTANCE_TO_EDGE'; L.new(geo.outputs['Position'], vo.inputs['Vector']); bump(rng_(vo.outputs[0], 0, .10, 0, 1), .0004, .18); bump(noise(210, 7, rough=.7), .0016, .9); b.inputs['Roughness'].default_value = .72
    elif name == 'crumb': scale_col(rng_(noise(70, 6), .3, .7, .78, 1.05)); bump(noise(260, 6), .0022, 1.0)
    elif name == 'paper': bump(noise(60, 5), .0008, .4); b.inputs['Roughness'].default_value = .95
    elif name in ('apple', 'lemon'):
        if name == 'apple': cr = N.new('ShaderNodeValToRGB'); L.new(noise(16, 5), cr.inputs[0]); el = cr.color_ramp.elements; el[0].position, el[0].color = .40, (*lin((.66, .16, .12)), 1); el[1].position, el[1].color = .68, (*lin((.86, .66, .32)), 1); L.new(cr.outputs[0], b.inputs['Base Color'])
        bump(noise(160 if name == 'lemon' else 60, 3), .0006, .4)
    elif name.startswith(('leaf', 'petal', 'needle', 'grassb')): scale_col(rng_(geo.outputs['Random Per Island'], 0, 1, .62, 1.30))
    elif name.startswith(('linen', 'curtain', 'rug', 'check', 'throw')): scale_col(rng_(noise(5, 4), .3, .7, .94, 1.04)); bump(noise(420, 2), .0005, .5)
if not os.environ.get('RAK'): [rik(m) for m in [m.name for m in bpy.data.materials]]

from film import film
def exr(p):
    i = bpy.data.images.load(p); w, h = i.size; a = np.empty(w * h * 4, np.float32); i.pixels.foreach_get(a); bpy.data.images.remove(i); return a.reshape(h, w, 4)[::-1, :, :3].astype(np.float64)
for l in furn.LAMPS: lamp(l[:3], 1.0, r=max(.03, l[3] * .9))
for i in IDS:
    if os.path.exists(f'{OUT}/{i}.jpg'): continue   # a stopped queue goes on where it was
    v = {'s': 0, 'sun': .5, 'k': i, **VY[i]}; el = ST[v['k']]['el']; sky(ST[v['k']]['az'], max(el, .05), size=1.2, sun=v['sun'])
    if el < .3: bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value = math.exp(min(0, el) / 2.2); [setattr(n, 'sun_disc', el > -.2) for n in bpy.context.scene.world.node_tree.nodes if n.type == 'TEX_SKY']
    [setattr(o.data, 'energy', v['lk'] * ((34 if v['lk'] > 1 else 2.6) if o.data.shadow_soft_size > .15 else 20)) for o in bpy.data.objects if o.type == 'LIGHT']; [setattr(n.inputs[1], 'default_value', 1.5 + 4.5 * v['lk']) for n in bpy.data.materials['glow'].node_tree.nodes if n.type == 'EMISSION']
    lv = len(v['m']) == 2; m = v['m'] + (v['p'][2],) if lv else v['m']; cam = camera(v['p'], m, v['f'], v['s'], level=lv, fstop=v['N'], focus=v['d']); cam.data.sensor_width = 36; cam.data.sensor_fit = 'HORIZONTAL'; cam.data.dof.aperture_blades = 9
    RU = [float(a) for a in os.environ.get('RUTA', '0,0,1,1').split(',')]   # x0,y0,x1,y1 from the top left: render only that part (repairs)
    setup(W, H, SPP, v.get('ev', 0), look='AgX - Base Contrast' if 0 else 'AgX - Medium High Contrast', bounces=10, noise=.008); sc = bpy.context.scene; vs = sc.view_settings; vs.use_white_balance = True; vs.white_balance_temperature = v['wb']; sc.cycles.sample_clamp_indirect = 12; sc.cycles.denoising_prefilter = 'ACCURATE'; sc.render.use_border = RU != [0, 0, 1, 1]; sc.render.use_crop_to_border = False; sc.render.border_min_x, sc.render.border_max_x, sc.render.border_min_y, sc.render.border_max_y = RU[0], RU[2], 1 - RU[3], 1 - RU[1]; vl = sc.view_layers[0]; vl.cycles.denoising_store_passes = True
    s_ = sc.render.image_settings; t = time.time(); p = f'{OUT}/{i}'
    s_.media_type = 'MULTI_LAYER_IMAGE' if hasattr(s_, 'media_type') else None; s_.file_format = 'OPEN_EXR_MULTILAYER'; s_.color_depth = '16'; sc.render.filepath = p + '.exr'; bpy.ops.render.render(write_still=True); print(i, 'render', round(time.time() - t, 1), 's', flush=True)
    import OpenEXR
    f = OpenEXR.File(p + '.exr', separate_channels=True); ch = {}
    for part in f.parts: ch.update({k: c.pixels for k, c in part.channels.items()})
    pick = lambda key: np.stack([next(np.asarray(a, np.float64) for k, a in ch.items() if key in k and k.endswith('.' + c)) for c in 'RGB'], -1)
    den, raw = pick('Combined'), pick('Noisy Image')
    if hasattr(s_, 'media_type'): s_.media_type = 'IMAGE'
    np.savez_compressed(p + '.npz', den=den.astype(np.float16), raw=raw.astype(np.float16)); ly = np.clip(den @ np.array([.2126, .7152, .0722]), 1e-6, None); lo, hi = np.percentile(ly, (2, 92)); ev = v.get('ev', math.log2(v.get('key', .19) / math.exp(np.log(np.clip(ly, lo, hi)).mean())) + v.get('dev', 0)); vs.exposure = ev; print(i, 'ev', round(ev, 2), 'logmedel', round(math.exp(np.log(np.clip(ly, lo, hi)).mean()) * 2 ** ev, 3)); film(raw, den, p); os.remove(p + '.exr'); print(i, 'klar', round(time.time() - t, 1), 's', flush=True)
