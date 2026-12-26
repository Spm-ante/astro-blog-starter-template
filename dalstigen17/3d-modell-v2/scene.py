# Buckets -> Blender, materials, sky, cameras, render.
import bpy, sys, os, math, time, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib, mats
HERE = os.path.dirname(os.path.abspath(__file__)); lin = lambda c: tuple((v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for v in c)
def reset(): bpy.ops.wm.read_factory_settings(use_empty=True)
def img(n, data):
    p = f'{HERE}/tex/{n}.png'
    if not os.path.exists(p): return None
    i = bpy.data.images.load(p, check_existing=True); i.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; return i
def material(n):
    if n in bpy.data.materials: return bpy.data.materials[n]
    d = mats.get(n); m = bpy.data.materials.new(n); m.use_nodes = True; T = m.node_tree; N, L = T.nodes, T.links; N.clear(); out = N.new('ShaderNodeOutputMaterial'); c = (*lin(d['c']), 1)
    if d.get('glass'):
        tr = N.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (*[v ** .5 for v in d['c']], 1); gl = N.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = 0.0; mx = N.new('ShaderNodeMixShader'); lp = N.new('ShaderNodeLightPath'); lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5
        def mth(op, a, b):
            n_ = N.new('ShaderNodeMath'); n_.operation = op
            for i_, v_ in enumerate((a, b)):
                if isinstance(v_, (int, float)): n_.inputs[i_].default_value = v_
                else: L.new(v_, n_.inputs[i_])
            return n_.outputs[0]
        F0 = d.get('f0', .035); sch = mth('ADD', mth('MULTIPLY', mth('POWER', lw.outputs['Facing'], 5), .85 - F0), F0); vis = mth('SUBTRACT', 1, mth('MAXIMUM', lp.outputs['Is Shadow Ray'], lp.outputs['Is Diffuse Ray'])); L.new(mth('MULTIPLY', sch, vis), mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(gl.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0]); return m
    if d.get('e'): e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = c; e.inputs[1].default_value = GLOW; L.new(e.outputs[0], out.inputs[0]); return m
    b = N.new('ShaderNodeBsdfPrincipled'); L.new(b.outputs[0], out.inputs[0]); b.inputs['Metallic'].default_value = d.get('m', 0); b.inputs['Roughness'].default_value = d.get('r', .5); b.inputs['Base Color'].default_value = c
    if d.get('t'):
        uv = N.new('ShaderNodeUVMap'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / d['s'][0], 1 / d['s'][1], 1); L.new(uv.outputs[0], mp.inputs[0]); a = N.new('ShaderNodeTexImage'); a.image = img(d['t'] + '_c', False); L.new(mp.outputs[0], a.inputs[0]); mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'MULTIPLY'; mix.inputs[0].default_value = 1; L.new(a.outputs[0], mix.inputs[6]); mix.inputs[7].default_value = c; col = mix.outputs[2]
        L.new(col, b.inputs['Base Color']); r = N.new('ShaderNodeTexImage'); r.image = img(d['t'] + '_r', True); L.new(mp.outputs[0], r.inputs[0]); L.new(r.outputs[0], b.inputs['Roughness']); nt = N.new('ShaderNodeTexImage'); nt.image = img(d['t'] + '_n', True); L.new(mp.outputs[0], nt.inputs[0]); nm = N.new('ShaderNodeNormalMap'); nm.inputs[0].default_value = d.get('n', 1.0); L.new(nt.outputs[0], nm.inputs[1]); L.new(nm.outputs[0], b.inputs['Normal'])
    else: col = None
    if d.get('leaf') or d.get('sss'):
        tl = N.new('ShaderNodeBsdfTranslucent'); k = .38 if d.get('leaf') else d['sss']; mx = N.new('ShaderNodeMixShader'); mx.inputs[0].default_value = k
        if col: L.new(col, tl.inputs[0])
        else: tl.inputs[0].default_value = tuple(min(1, v * (1.5 if d.get('leaf') else 1)) for v in c[:3]) + (1,)
        L.new(b.outputs[0], mx.inputs[1]); L.new(tl.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0])
        if d.get('leaf'): oi = N.new('ShaderNodeAttribute') if False else None
    return m
GLOW = 6.0
def mesh(name, V, N, U, F, mat):
    me = bpy.data.meshes.new(name); nv, nf = len(V), len(F); me.vertices.add(nv); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.loops.add(nf * 3); me.loops.foreach_set('vertex_index', F.astype(np.int32).ravel()); me.polygons.add(nf); me.polygons.foreach_set('loop_start', np.arange(0, nf * 3, 3, dtype=np.int32)); me.update(calc_edges=True)
    uv = me.uv_layers.new(name='uv'); uv.data.foreach_set('uv', U[F].astype(np.float32).ravel()); me.normals_split_custom_set_from_vertices(N.astype(np.float32)); me.materials.append(material(mat)); return me
def load(skip=()):
    t = 0
    for (l, m), b in lib.BUCKETS.items():
        if l in skip: continue
        V, N, U, F = b.arrays(); t += len(F); o = bpy.data.objects.new(f'{l}.{m}', mesh(f'{l}.{m}', V, N, U, F, m)); bpy.context.scene.collection.objects.link(o)
        if m in ('glass', 'glassr'): o.visible_shadow = True
    for name, (proto, xf) in getattr(lib, 'INST', {}).items():
        if name.split('.')[0] in skip: continue
        c = bpy.data.collections.new(name); from mathutils import Matrix
        for m, b in proto.items(): V, N, U, F = b.arrays(); c.objects.link(bpy.data.objects.new(f'{name}.{m}', mesh(f'{name}.{m}', V, N, U, F, m))); t += len(F)
        for k, T in enumerate(xf): o = bpy.data.objects.new(f'{name}.{k}', None); o.instance_type = 'COLLECTION'; o.instance_collection = c; o.matrix_world = Matrix(np.asarray(T).tolist()); bpy.context.scene.collection.objects.link(o)
    return t
NORTH = 29.5       # model +y lies 29.5 deg clockwise of true north
def sunvec(az, el): a = math.radians(az - NORTH); e = math.radians(el); return (math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))
def sky(az, el, strength=1.0, sun=1.0, turb=1.7, size=0.6):
    sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; T = w.node_tree; N = T.nodes; bg = N['Background'] if 'Background' in N else N.new('ShaderNodeBackground'); s = N.new('ShaderNodeTexSky'); s.sky_type = 'MULTIPLE_SCATTERING'; s.sun_disc = True; s.sun_size = math.radians(size); s.sun_intensity = sun; s.sun_elevation = math.radians(el); s.sun_rotation = math.radians(az - NORTH); s.aerosol_density = turb; s.altitude = 20
    T.links.new(s.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = strength; o = N.get('World Output') or N.new('ShaderNodeOutputWorld'); T.links.new(bg.outputs[0], o.inputs[0]); return s
def camera(loc, tgt, lens=24, shift=0.0, level=True, fstop=None, focus=None):
    from mathutils import Vector
    c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); bpy.context.scene.collection.objects.link(o); L, T = Vector(loc), Vector(tgt)
    if level: T.z = L.z
    o.location = L; o.rotation_euler = (T - L).to_track_quat('-Z', 'Y').to_euler(); c.lens = lens; c.shift_y = shift; c.clip_start = .03; c.clip_end = 500; bpy.context.scene.camera = o
    if fstop: c.dof.use_dof = True; c.dof.aperture_fstop = fstop; c.dof.focus_distance = focus
    return o
def portal(c, sx, sy, n):
    from mathutils import Vector
    l = bpy.data.lights.new('p', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = sx, sy; l.cycles.is_portal = True; o = bpy.data.objects.new('p', l); o.location = c; o.rotation_euler = (-Vector(n)).to_track_quat('Z', 'Y').to_euler() if False else Vector(n).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(o)
def lamp(p, w, col=(1, .80, .58), r=.05):
    l = bpy.data.lights.new('l', 'POINT'); l.energy = w; l.color = col; l.shadow_soft_size = r; o = bpy.data.objects.new('l', l); o.location = p; bpy.context.scene.collection.objects.link(o); return o
def setup(w, h, spp, exposure, look='AgX - Medium High Contrast', bounces=8, noise=.02):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = noise; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.max_bounces = bounces; c.diffuse_bounces = min(bounces, 6); c.glossy_bounces = 4; c.transparent_max_bounces = 24; c.transmission_bounces = 4; c.caustics_reflective = False; c.caustics_refractive = False; c.sample_clamp_indirect = 6; c.use_light_tree = True
    sc.render.resolution_x, sc.render.resolution_y = w, h; sc.render.resolution_percentage = 100; sc.view_settings.view_transform = 'AgX'
    try: sc.view_settings.look = look
    except Exception: print('looks', [x.identifier for x in sc.view_settings.bl_rna.properties['look'].enum_items])
    sc.view_settings.exposure = exposure; sc.render.threads_mode = 'AUTO'; sc.render.use_persistent_data = True
def shoot(path): bpy.context.scene.render.filepath = path; bpy.context.scene.render.image_settings.file_format = 'PNG' if path.endswith('png') else 'JPEG'; bpy.context.scene.render.image_settings.quality = 93; t = time.time(); bpy.ops.render.render(write_still=True); print(os.path.basename(path), round(time.time() - t, 1), 's', flush=True)
