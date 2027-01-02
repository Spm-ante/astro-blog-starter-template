// Modellen, materialen och det förberäknade ljuset.
import * as THREE from 'three';
import { GLTFLoader } from '../lib/loaders/GLTFLoader.js';
import { MeshoptDecoder } from '../lib/libs/meshopt_decoder.module.js';
import { Pass } from './efter.js';
import { riktning } from './sol.js';
const LUM = [.2126, .7152, .0722], lum = a => a[0] * LUM[0] + a[1] * LUM[1] + a[2] * LUM[2], V3 = (...a) => new THREE.Vector3(...a);
const klamp = (x, a, b) => Math.min(b, Math.max(a, x)), mjuk = (a, b, x) => { const t = klamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
const tabell = (xs, ys, x) => { if (x <= xs[0]) return ys[0].slice(); for (let i = 1; i < xs.length; i++) if (x <= xs[i]) { const t = (x - xs[i - 1]) / (xs[i] - xs[i - 1]); return ys[i].map((v, k) => ys[i - 1][k] + (v - ys[i - 1][k]) * t); } return ys[ys.length - 1].slice(); };
const TUNN = /^(lime|curtain|leaf|petal|needle|linen|rug|check|paper|throw|grassb|cane|wicker|shade|sheer)/, LAMPA = .02, UTSIDA = /^(extold|ochre|soffit|concrete|brick|clay|white)$/;
const ZON = { S_old: 'gamla', F_old: 'gamla', S_win: 'vinter', F_win: 'vinter', G_new: 'nere', F_new: 'nere', U_new: 'uppe', F_up: 'uppe', R_old: 'ute', R_win: 'ute', R_new: 'ute', SITE: 'ute' };
const PROB = { gamla: [6.2, 1.55, -2.4], vinter: [5.6, 1.5, 2.6], nere: [4.4, 1.5, 7.6], uppe: [6.6, 4.4, 8.2], ute: [-1.2, 1.7, 3.0] };
const ANKARE = [[95, 28], [180, 46], [245, 36], [285, 16], [322, .6]];
const LJUS_V = `attribute vec4 la, lb; uniform float wv[6]; uniform vec3 tv[6]; varying vec3 vE;`;
const LJUS_VB = `vec3 kr = vec3( lb.z * 2.5, 0., lb.w * 2.5 ); kr.g = max( 0., ( 1. - .2126 * kr.r - .0722 * kr.b ) / .7152 ); vE = kr * ( la.x * la.x * wv[0] * tv[0] + la.y * la.y * wv[1] * tv[1] + la.z * la.z * wv[2] * tv[2] + la.w * la.w * wv[3] * tv[3] + lb.x * lb.x * wv[4] * tv[4] + lb.y * lb.y * wv[5] * tv[5] );`;
const SLUT = `
#if defined( RE_IndirectDiffuse )
	irradiance += bE * uB + uA;
#endif
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
	radiance += getIBLRadiance( geometryViewDir, geometryNormal, material.roughness ) * clamp( dot( bE, vec3( .2126, .7152, .0722 ) ) / uEm, .05, 1.1 ) * uB;
#endif`;
export class Scen {
  constructor(renderer, liten) {
    this.r = renderer; this.liten = liten; this.scene = new THREE.Scene(); this.lager = {}; this.mat = new Map(); this.namn = {}; this.zonE = {}; this.lampor = 1;
    this.kap = new THREE.Plane(V3(0, -1, 0), 1000); renderer.localClippingEnabled = true;
    this.U = { wv: { value: new Float32Array(6) }, tv: { value: Array.from({ length: 6 }, () => V3()) }, lm: { value: null }, uEh: { value: V3() }, uL: { value: 1 }, uInne: { value: 1 } }; this.uB = {}; this.uA = {}; for (const z of [...Object.keys(PROB), 'fasad']) { this.uB[z] = { value: 1 }; this.uA[z] = { value: 0 }; }
    this.uEm = {}; for (const z in PROB) this.uEm[z] = { value: 1 };
    this.sol = new THREE.DirectionalLight(0xffffff, 1); this.sol.castShadow = true; const s = this.sol.shadow, n = liten ? 2048 : 4096; s.mapSize.set(n, n); Object.assign(s.camera, { left: -17, right: 17, top: 17, bottom: -17, near: 1, far: 150 }); s.bias = -.0003; s.normalBias = .018; s.radius = liten ? 1.5 : 2.2; s.autoUpdate = false; this.scene.add(this.sol, this.sol.target); this.sol.target.position.set(4.6, 1.5, 3.2);
  }
  async ladda(framsteg) {
    const vikt = { 'data/hus.glb': 1, 'data/tomt.glb': 1 }, lasta = {}, visa = () => framsteg(Object.values(lasta).reduce((a, b) => a + b, 0));
    const hamta = async (u, w) => { const f = await fetch(u); if (!f.ok) throw new Error(u + ' ' + f.status); const n = +f.headers.get('content-length') || 0, rd = f.body?.getReader(); if (!rd) { lasta[u] = w; visa(); return f.arrayBuffer(); } const b = []; let t = 0; for (;;) { const { done, value } = await rd.read(); if (done) break; b.push(value); t += value.length; lasta[u] = w * Math.min(1, t / (n || 1e7)); visa(); } lasta[u] = w; visa(); const o = new Uint8Array(t); let k = 0; for (const c of b) { o.set(c, k); k += c.length; } return o.buffer; };
    const bild = (u, w, srgb, flip) => new Promise((ok, fel) => new THREE.TextureLoader().load(u, t => { t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.flipY = flip; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = this.liten ? 4 : 8; lasta[u] = w; visa(); ok(t); }, undefined, () => fel(new Error(u))));
    const man = this.man = JSON.parse(new TextDecoder().decode(await hamta('data/modell.json', .03)));
    const tx = [...new Set(Object.values(man.mats).map(m => m.t).filter(t => t && man.tex[t]))], per = .3 / tx.length;
    let avk = MeshoptDecoder; try { await avk.ready; if (!avk.supported) throw 0; } catch { avk = (await import('../lib/libs/meshopt_decoder_reference.js')).MeshoptDecoder; }
    const [him, hus, tomt, lm, ...bilder] = await Promise.all([hamta('data/himmel.bin', .02), hamta('data/hus.glb', .38), hamta('data/tomt.glb', .12), Promise.all(['a', 'b', 'farg'].map(i => bild(`data/lm_${i}.webp`, .05, false, false))), ...tx.map(async t => [t, await bild(`data/${t}_c.webp`, per, true, true), man.tex[t].n ? await bild(`data/${t}_n.webp`, 0, false, true) : null])]);
    this.tex = Object.fromEntries(bilder.map(([t, c, n]) => [t, { c, n }])); this.himmel(new Uint8Array(him)); this.lm = lm; lm.forEach(t => { t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; t.wrapS = t.wrapT = THREE.ClampToEdgeWrapping; });
    this.lmT = new THREE.WebGLRenderTarget(man.lm.w, man.lm.h, { type: THREE.HalfFloatType, depthBuffer: false }); this.U.lm.value = this.lmT.texture;
    // varje väggyta har egna skalor för de sex ljussättningarna; en ruta per yta ritas när tiden ändras
    const { w: lw, h: lh, rutor } = man.lm, P = [], A0 = [], A1 = [], ix = []; rutor.forEach(([x, y, pw, ph, ...s], n) => { const a = (x - 1) / lw, b = (x + pw + 1) / lw, c = 1 - (y - 1) / lh, d = 1 - (y + ph + 1) / lh; for (const [u, v] of [[a, d], [b, d], [b, c], [a, c]]) { P.push(u, v, 0); A0.push(s[0], s[1], s[2]); A1.push(s[3], s[4], s[5]); } const o = n * 4; ix.push(o, o + 1, o + 2, o, o + 2, o + 3); });
    const g = new THREE.BufferGeometry(); g.setIndex(ix); for (const [n, d] of [['position', P], ['a0', A0], ['a1', A1]]) g.setAttribute(n, new THREE.Float32BufferAttribute(d, 3));
    this.lmP = new Pass('uniform sampler2D a, b, f; uniform float wl[6]; uniform vec3 tl[6]; varying vec2 u; varying vec3 s0, s1; void main(){ vec3 x = texture2D( a, u ).rgb, y = texture2D( b, u ).rgb; x *= x * s0; y *= y * s1; gl_FragColor = vec4( texture2D( f, u ).rgb * 2. * ( x.r * wl[0] * tl[0] + x.g * wl[1] * tl[1] + x.b * wl[2] * tl[2] + y.r * wl[3] * tl[3] + y.g * wl[4] * tl[4] + y.b * wl[5] * tl[5] ), 1. ); }', { a: { value: lm[0] }, b: { value: lm[1] }, f: { value: lm[2] }, wl: { value: new Float32Array(6) }, tl: { value: man.lm.tint.map(v => V3(...v)) } },
      { side: THREE.DoubleSide, vertexShader: 'attribute vec3 a0, a1; varying vec2 u; varying vec3 s0, s1; void main(){ u = position.xy; s0 = a0; s1 = a1; gl_Position = vec4( position.xy * 2. - 1., 0., 1. ); }' }); this.lmP.mesh.geometry = g;
    const L = new GLTFLoader().setMeshoptDecoder(avk), [a, b] = await Promise.all([hus, tomt].map(x => L.parseAsync(x, ''))); framsteg(.97);
    for (const g of [a, b]) { g.scene.updateMatrixWorld(true); const alla = []; g.scene.traverse(o => o.isMesh && alla.push(o)); alla.forEach(o => this.lagg(o)); }
    this.kapsnitt(); this.prober();
  }
  himmel(b) {
    const { w, h, els } = this.man.sky, n = els.length, d = new Uint16Array(w * h * n * 4), hf = THREE.DataUtils.toHalfFloat; for (let i = 0; i < w * h * n; i++) { const e = 2 ** (b[i * 4 + 3] - 128) / 255; for (let k = 0; k < 3; k++) d[i * 4 + k] = hf(b[i * 4 + k] * e); d[i * 4 + 3] = hf(1); }
    const t = new THREE.Data3DTexture(d, w, h, n); t.type = THREE.HalfFloatType; t.format = THREE.RGBAFormat; t.minFilter = t.magFilter = THREE.LinearFilter; t.wrapS = THREE.RepeatWrapping; t.needsUpdate = true;
    this.hU = { sky: { value: t }, lz: { value: 0 }, sd: { value: V3(0, 1, 0) }, saz: { value: 0 }, sf: { value: V3() }, dim: { value: 1 } };
    const m = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, toneMapped: false, uniforms: this.hU, vertexShader: 'varying vec3 d; void main(){ d = position; vec4 p = projectionMatrix * vec4( mat3( viewMatrix ) * position, 1. ); gl_Position = p.xyww; }',
      fragmentShader: `precision highp sampler3D; uniform sampler3D sky; uniform float lz, saz, dim; uniform vec3 sd, sf; varying vec3 d;
      float h2( vec2 p ){ return fract( sin( dot( p, vec2( 127.1, 311.7 ) ) ) * 43758.5453 ); } float vn( vec2 p ){ vec2 i = floor( p ), f = fract( p ); f = f * f * ( 3. - 2. * f ); return mix( mix( h2( i ), h2( i + vec2( 1, 0 ) ), f.x ), mix( h2( i + vec2( 0, 1 ) ), h2( i + vec2( 1, 1 ) ), f.x ), f.y ); }
      void main(){ vec3 n = normalize( d ); float a = atan( n.x, - n.z ) - saz, v = asin( clamp( n.y, 0., 1. ) ) / 1.5707963; vec3 c = textureLod( sky, vec3( .5 + a / 6.2831853, clamp( v, .008, .992 ), lz ), 0. ).rgb;
      if( n.y > .02 ){ vec2 p = n.xz / ( n.y + .12 ) * vec2( 1.1, 2.6 ); p = mat2( .8, .6, - .6, .8 ) * p; float f = vn( p ) * .5 + vn( p * 2.3 + 4. ) * .27 + vn( p * 5.1 ) * .15 + vn( p * 11. ) * .08; c += ( dot( c, vec3( .33 ) ) * .55 + sf * .012 ) * smoothstep( .52, .86, f ) * smoothstep( .03, .3, n.y ); }
      float s = dot( n, sd ); c *= dim; c += sf * ( smoothstep( .99996, .99999, s ) * 900. + pow( max( s, 0. ), 900. ) * 1.2 ); gl_FragColor = vec4( min( c, vec3( 300. ) ), 1. ); }` });
    this.dom = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 24), m); this.dom.frustumCulled = false; this.dom.renderOrder = -10; this.scene.add(this.dom);
  }
  material(namn, slag, zon, far) {
    const key = [namn, slag, zon, far].join('|'); if (this.mat.has(key)) return this.mat.get(key); const d = this.man.mats[namn], t = d.t && this.tex[d.t]; let m;
    if (slag === 'glass') {
      m = new THREE.MeshStandardMaterial({ color: 0, roughness: .02, metalness: 0, transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor });
      m.onBeforeCompile = s => { s.uniforms.uInne = this.U.uInne; s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uInne;').replace('#include <lights_fragment_maps>', '').replace('#include <opaque_fragment>', 'float fr = .035 + .8 * pow( 1. - clamp( abs( dot( normal, normalize( vViewPosition ) ) ), 0., 1. ), 5. ); vec3 sp = vec3( 0. );\n#if defined( USE_ENVMAP ) && defined( ENVMAP_TYPE_PMREM )\nsp = min( getIBLRadiance( normalize( vViewPosition ), normal, .03 ), vec3( 60. ) );\n#endif\ngl_FragColor = vec4( sp * fr * uInne + reflectedLight.directSpecular * .4, clamp( fr + .035, 0., 1. ) );'); };
    } else if (slag === 'glow') { m = new THREE.MeshBasicMaterial({ color: new THREE.Color().setRGB(...d.c, THREE.SRGBColorSpace) }); m.onBeforeCompile = s => { s.uniforms.uL = this.U.uL; s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uL;').replace('#include <opaque_fragment>', 'outgoingLight *= .02 + uL * .35;\n#include <opaque_fragment>'); }; } else {
      const c = new THREE.Color().setRGB(...d.c, THREE.SRGBColorSpace); m = new THREE.MeshStandardMaterial({ color: c, roughness: d.r ?? this.man.tex[d.t]?.r ?? .6, metalness: d.m ?? 0, side: TUNN.test(namn) || slag === 'inst' ? THREE.DoubleSide : THREE.FrontSide, shadowSide: THREE.DoubleSide });
      if (t) { const k = far || slag === 'inst' ? 1 : 64, g = x => { const y = x.clone(); y.repeat.set(k, k); y.needsUpdate = true; return y; }; m.map = g(t.c); if (d.al) { m.alphaTest = d.t === 'blad' ? .42 : .52; m.alphaToCoverage = true; m.map.wrapS = m.map.wrapT = THREE.ClampToEdgeWrapping; } if (t.n) { m.normalMap = g(t.n); m.normalScale.setScalar(d.n ?? 1); } }
      const blad = d.leaf || d.sss || /^(linen|paper|shade|sheer|petal)/.test(namn);
      m.onBeforeCompile = s => {
        Object.assign(s.uniforms, this.U, { uEm: this.uEm[zon], uB: this.uB[zon !== 'ute' && UTSIDA.test(namn) ? 'fasad' : zon], uA: this.uA[zon !== 'ute' && UTSIDA.test(namn) ? 'fasad' : zon] }); let v = s.vertexShader, f = s.fragmentShader, uf = 'uniform float uEm, uB, uA;\n', be;
        if (slag === 'lm') { v = v.replace('#include <common>', '#include <common>\nattribute vec2 lmuv; varying vec2 vLm;').replace('#include <uv_vertex>', '#include <uv_vertex>\nvLm = lmuv;'); uf += 'uniform sampler2D lm; varying vec2 vLm;'; be = 'vec3 bE = texture2D( lm, vLm ).rgb;'; }
        else if (slag === 'vx') { v = v.replace('#include <common>', '#include <common>\n' + LJUS_V).replace('#include <uv_vertex>', '#include <uv_vertex>\n' + LJUS_VB); uf += 'varying vec3 vE;'; be = 'vec3 bE = vE;'; }
        else { uf += 'uniform vec3 uEh;'; be = 'float ny = transformNormalByInverseViewMatrix( normal, viewMatrix ).y; vec3 bE = uEh * ( .34 + .3 * ny );'; }
        const gl = blad && slag !== 'lm' ? 'reflectedLight.directDiffuse += .5 * diffuseColor.rgb * RECIPROCAL_PI * directLight.color * saturate( - dot( geometryNormal, directLight.direction ) );\n' : '';
        s.vertexShader = v; s.fragmentShader = f.replace('#include <common>', '#include <common>\n' + uf).replace('#include <lights_fragment_maps>', gl + be + SLUT);
      }; m.customProgramCacheKey = () => slag + (blad ? 'b' : '');
    }
    m.name = namn; m.zon = zon; m.glas = slag === 'glass'; if (zon !== 'ute' || slag === 'glass') m.clippingPlanes = [this.kap]; if (slag !== 'inst' && zon === 'ute' && !far) m.clippingPlanes = null; this.mat.set(key, m); (this.namn[namn] ??= []).push(m); return m;
  }
  lagg(o) {
    const { l: lager, m: namn, k: slag } = o.userData.l ? o.userData : o.parent.userData, g = o.geometry; for (const [a, b] of [['uv1', 'lmuv'], ['_la', 'la'], ['_lb', 'lb']]) if (g.attributes[a]) { g.setAttribute(b, g.attributes[a]); g.deleteAttribute(a); }
    const inst = slag === 'inst', far = lager === 'SITE' && (namn === 'grass' || namn === 'forest'), L = inst ? lager.slice(2) : lager, sl = slag, M = this.material(namn, sl, inst ? 'ute' : ZON[lager], far); let m;
    if (inst) { const xf = this.man.inst[L] ?? []; if (!xf.length) return; m = new THREE.InstancedMesh(g, M, xf.length); const T = new THREE.Matrix4(), q = new THREE.Quaternion(), Y = V3(0, 1, 0); xf.forEach(([x, y, z, r, s, sz], i) => { T.compose(V3(x, y, z), q.setFromAxisAngle(Y, r), V3(s, sz, s)).multiply(o.matrixWorld); m.setMatrixAt(i, T); }); m.computeBoundingSphere(); }
    else { m = new THREE.Mesh(g, M); m.applyMatrix4(o.matrixWorld); }
    m.castShadow = sl !== 'glass' && sl !== 'glow' && !far; m.receiveShadow = sl !== 'glass' && sl !== 'glow'; if (sl === 'glass') m.renderOrder = 5; m.matrixAutoUpdate = false; m.updateMatrix(); (this.lager[inst ? 'TRAD' : lager] ??= []).push(m); this.scene.add(m);
  }
  // mörka snittytor där väggarna är kapade i planvyn
  kapsnitt() {
    this.snitt = {}; const m = new THREE.MeshBasicMaterial({ color: 0x1a201c, side: THREE.DoubleSide }); for (const [k, q] of Object.entries(this.man.caps)) { const p = [], i = [], y = this.man.cut[k] + .002; q.forEach(([a, b, c, d], n) => { p.push(a, y, -c, b, y, -c, b, y, -d, a, y, -d); const o = n * 4; i.push(o, o + 1, o + 2, o, o + 2, o + 3); }); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(i); const x = new THREE.Mesh(g, m); x.visible = false; this.snitt[k] = x; this.scene.add(x); }
  }
  // vilka delar som syns: null = hela huset, g/G = entréplan, u/U = övervåning
  visaPlan(k) {
    if (k === this.plan) return; this.plan = k; const nere = k === 'g' || k === 'G', uppe = k === 'u' || k === 'U', dolj = nere ? ['R_old', 'R_win', 'R_new', 'U_new', 'F_up'] : uppe ? ['R_new'] : [];
    for (const [l, ms] of Object.entries(this.lager)) ms.forEach(m => m.visible = !dolj.includes(l) && !(k && l === 'TRAD' && (k === 'g' || k === 'u')));
    this.lyft(); this.kap.constant = k ? this.man.cut[k] : 1000; for (const [n, x] of Object.entries(this.snitt)) x.visible = n === k;
  }
  // solens läge -> blandning av de uträknade ljussättningarna
  tid(az, el, dir = true) {
    const T = this.man, E = T.sky, H = e => { const s = Object.keys(T.sun).map(Number).sort((a, b) => a - b); return lum(tabell(E.els, E.e, Math.max(0, e))) + .5 * lum(tabell(s, s.map(k => T.sun[k]), e)) * Math.sin(Math.max(0, e) * Math.PI / 180) * mjuk(-.3, 1, e); }, w = new Array(6).fill(0);
    let i = ANKARE.findIndex(a => az <= a[0]); if (i === 0) w[0] = 1; else if (i < 0) w[4] = 1; else { const t = (az - ANKARE[i - 1][0]) / (ANKARE[i][0] - ANKARE[i - 1][0]); w[i - 1] = 1 - t; w[i] = t; }
    const sk = 1 - mjuk(.6, 6, el); for (let k = 0; k < 4; k++) w[k] *= 1 - sk; w[4] += (1 - w[4]) * sk; const sum = w.reduce((a, b) => a + b, 0), natt = el < 0 ? Math.exp(el / 2.2) : 1; for (let k = 0; k < 5; k++) w[k] = w[k] / sum * H(el) / H(ANKARE[k][1]) * natt; w[5] = LAMPA * this.lampor;
    this.w = w; this.az = az; this.el = el; const U = this.U; for (let k = 0; k < 6; k++) { U.wv.value[k] = w[k] * T.vx.r[k]; U.tv.value[k].set(...T.vx.tint[k]); } U.uL.value = Math.min(1.4, this.lampor);
    this.lmP.u.wl.value.set(w); this.lmP.render(this.r, this.lmT);
    const d = V3(...riktning(az, Math.max(el, .3))), ks = Object.keys(T.sun).map(Number).sort((a, b) => a - b), c = el > -.3 ? tabell(ks, ks.map(k => T.sun[k]), el).map(v => Math.max(0, v) * mjuk(-.3, .6, el)) : [0, 0, 0], mx = Math.max(...c, 1e-6);
    this.sol.color.setRGB(c[0] / mx, c[1] / mx, c[2] / mx, THREE.LinearSRGBColorSpace); this.sol.intensity = mx > 1e-5 ? mx : 0; this.sol.position.copy(this.sol.target.position).addScaledVector(d, 75); this.sol.shadow.needsUpdate = true;
    const h = this.hU; h.sd.value.copy(V3(...riktning(az, el))); h.saz.value = (az - 29.5) * Math.PI / 180; h.sf.value.set(...c); h.dim.value = natt; const e = Math.max(0, el); let z = E.els.findIndex(x => e <= x); if (z < 0) z = E.els.length - 1; else if (z > 0) z = z - 1 + (e - E.els[z - 1]) / (E.els[z] - E.els[z - 1]); h.lz.value = (z + .5) / E.els.length;
    { const h = tabell(E.els, E.e, e), g = lum(h); U.uEh.value.set(...h.map((v, i) => (v * .45 + g * [.62, .56, .46][i]) * natt)); } for (const [n, q] of Object.entries({ gamla: 'kok', vinter: 'vinter', nere: 'vardag', uppe: 'uhall', ute: 'ute' })) this.uEm[n].value = Math.max(1e-5, this.zE(q)); this.lyft();
  }
  // uppifrån ska rummen gå att läsa trots att tomten är mycket ljusare
  lyft() { if (!this.w) return; const m = .34 * this.zE('ute') + .10 * this.sol.intensity * Math.sin(Math.max(.02, this.el * Math.PI / 180)); this.uB.fasad.value = this.plan ? 2.2 : 1; this.uA.fasad.value = this.plan ? m * .16 : 0; for (const [n, z] of [['gamla', ['kok', 'old']], ['vinter', ['vinter']], ['nere', ['vardag', 'hall', 'tvatt']], ['uppe', ['sovrum', 'barn1', 'barn2', 'uhall', 'dusch']]]) this.uB[n].value = this.plan ? klamp(m / Math.max(1e-5, z.reduce((s, q) => s + this.zE(q), 0) / z.length), 1, 60) : 1, this.uA[n].value = this.plan ? m * .28 : 0; }
  zE(z, w = this.w) { return this.man.zones[z].e.reduce((s, e, k) => s + e * w[k], 0); }
  // speglingar: en liten rundbild i varje del av huset
  prober() { this.pm = new THREE.PMREMGenerator(this.r); this.pk = Object.keys(PROB); this.pr = {}; this.kub = new THREE.WebGLCubeRenderTarget(this.liten ? 64 : 128, { type: THREE.HalfFloatType }); this.kc = new THREE.CubeCamera(.05, 400, this.kub); this.scene.add(this.kc); this.ko = []; }
  probeStart(forst) { this.ko = [forst, ...this.pk.filter(k => k !== forst)].filter(Boolean); }
  probeSteg() {
    const k = this.ko.shift(); if (!k) return false; const plan = this.plan; this.visaPlan(null); const glas = []; this.scene.traverse(o => { if (o.renderOrder === 5 && o.visible) { o.visible = false; glas.push(o); } }); this.kc.position.set(...PROB[k]); this.kc.update(this.r, this.scene); glas.forEach(o => o.visible = true); this.visaPlan(plan);
    const n = this.pm.fromCubemap(this.kub.texture), g = this.pr[k]; this.pr[k] = n; for (const m of this.mat.values()) if (m.zon === k && !m.glas && m.isMeshStandardMaterial) { if (!m.envMap) m.needsUpdate = true; m.envMap = n.texture; } g?.dispose(); return true;
  }
  // rutorna speglar den sida man själv står på
  glasMiljo(k) { const t = this.pr[k]?.texture; if (!t || this.gm === t) return; this.gm = t; for (const m of this.mat.values()) if (m.glas) { if (!m.envMap) m.needsUpdate = true; m.envMap = t; } }
  farg(namn, hex) { for (const n of [].concat(namn)) (this.namn[n] ?? []).forEach(m => m.color.set(hex)); }
}
