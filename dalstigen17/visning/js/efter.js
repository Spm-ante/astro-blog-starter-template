// Bildbehandling: HDR-bild, utjämning när kameran står still, glöd, samma tonkurva som i stillbilderna.
import * as THREE from 'three';
const VS = 'varying vec2 u; void main(){ u = position.xy * .5 + .5; gl_Position = vec4( position.xy, 0., 1. ); }';
const agx = THREE.ShaderChunk.tonemapping_pars_fragment.replace('color = agxDefaultContrastApprox( color );', 'color = ( color - .4 ) * 1.2 + .4; color = clamp( color, 0., 1. ); color = agxDefaultContrastApprox( color );');
const tri = new THREE.BufferGeometry(); tri.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 3, -1, 0, -1, 3, 0]), 3));
export class Pass {
  constructor(fs, uniforms, o = {}) {
    this.m = new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: fs, uniforms, depthTest: false, depthWrite: false, toneMapped: false, ...o });
    this.mesh = new THREE.Mesh(tri, this.m); this.mesh.frustumCulled = false; this.s = new THREE.Scene(); this.s.add(this.mesh); this.c = new THREE.Camera(); this.u = uniforms;
  }
  render(r, t) { r.setRenderTarget(t); r.render(this.s, this.c); }
}
const rt = (w, h, o = {}) => new THREE.WebGLRenderTarget(Math.max(1, w | 0), Math.max(1, h | 0), { type: THREE.HalfFloatType, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, ...o });
export class Efter {
  constructor(r, msaa) {
    this.r = r; this.msaa = msaa; this.n = 0; this.t = [];
    // enstaka felaktiga bildpunkter (kritvita eller svarta) hålls inom grannarnas ljusstyrka innan bilderna läggs ihop
    this.blanda = new Pass(`uniform sampler2D a, b; uniform float k; varying vec2 u; vec3 h( vec2 o ){ vec3 c = texture2D( b, u + o / vec2( textureSize( b, 0 ) ) ).rgb; return c.r >= 0. && c.g >= 0. && c.b >= 0. ? min( c, vec3( 4000. ) ) : vec3( 0. ); }
      void main(){ vec3 c = h( vec2( 0. ) ), p = h( vec2( 2., 1. ) ), q = h( vec2( - 2., - 1. ) ), r = h( vec2( - 1., 2. ) ), s = h( vec2( 1., - 2. ) ); c = clamp( c, min( min( p, q ), min( r, s ) ) * .3, max( max( p, q ), max( r, s ) ) * 2.5 + 1e-5 );
      gl_FragColor = vec4( k >= 1. ? c : mix( texture2D( a, u ).rgb, c, k ), 1. ); }`, { a: { value: null }, b: { value: null }, k: { value: 1 } });
    this.ner = new Pass('uniform sampler2D a; uniform vec2 p; varying vec2 u; void main(){ vec3 c = texture2D( a, u ).rgb * .25; for( int i = 0; i < 4; i ++ ){ vec2 o = vec2( i % 2 == 0 ? - 1. : 1., i < 2 ? - 1. : 1. ); c += texture2D( a, u + o * p ).rgb * .1875; } gl_FragColor = vec4( min( c, vec3( 400. ) ), 1. ); }', { a: { value: null }, p: { value: new THREE.Vector2() } });
    this.upp = new Pass('uniform sampler2D a; uniform vec2 p; uniform float k; varying vec2 u; void main(){ vec3 c = texture2D( a, u ).rgb * .2; for( int i = 0; i < 8; i ++ ){ float t = float( i ) * .785398; c += texture2D( a, u + vec2( cos( t ), sin( t ) ) * p ).rgb * .1; } gl_FragColor = vec4( c * k, 1. ); }', { a: { value: null }, p: { value: new THREE.Vector2() }, k: { value: .8 } }, { blending: THREE.AdditiveBlending, transparent: true });
    this.ut = new Pass(agx + `uniform sampler2D a, g, f; uniform vec3 vb; uniform float gk, fk, ex; varying vec2 u;
      void main(){ vec3 c = texture2D( a, u ).rgb; c = mix( c, texture2D( g, u ).rgb, gk ); c = AgXToneMapping( c * ex * vb ); c = clamp( c, 0., 1. );
      gl_FragColor = sRGBTransferOETF( vec4( c, 1. ) ); if( fk > 0. ) gl_FragColor.rgb = mix( gl_FragColor.rgb, texture2D( f, u ).rgb, fk );
      gl_FragColor.rgb += ( fract( sin( dot( gl_FragCoord.xy, vec2( 12.9898, 78.233 ) ) ) * 43758.5453 ) - .5 ) / 255.; }`,
      { a: { value: null }, g: { value: null }, f: { value: null }, vb: { value: new THREE.Vector3(.965, 1, 1.09) }, gk: { value: .045 }, fk: { value: 0 }, ex: { value: 1 }, toneMappingExposure: { value: 1 } });
    this.fade = 0;
  }
  storlek(w, h) {
    this.w = w; this.h = h; this.t.forEach(x => x.dispose());
    this.scen = rt(w, h, { depthBuffer: true, samples: this.msaa }); this.ack = [rt(w, h), rt(w, h)]; this.gl = [2, 4, 8, 16, 32, 64].map(k => rt(w / k, h / k)); this.kvar = rt(w, h, { type: THREE.UnsignedByteType });
    this.t = [this.scen, ...this.ack, ...this.gl, this.kvar]; this.n = 0;
  }
  // spara nuvarande bild för övertoning
  frys() { if (!this.senast) return; this.ut.u.fk.value = 0; this.ut.u.f.value = null; this.ut.render(this.r, this.kvar); this.fade = 1; }
  nollstall() { this.n = 0; }
  rita(scene, cam, exp) {
    const r = this.r; r.setRenderTarget(this.scen); r.clear(); r.render(scene, cam);
    const [A, B] = this.ack; this.blanda.u.a.value = A.texture; this.blanda.u.b.value = this.scen.texture; this.blanda.u.k.value = 1 / (this.n + 1); this.blanda.render(r, B); this.ack = [B, A]; this.n++;
    this.visa(exp);
  }
  visa(exp) {
    const r = this.r, src = this.ack[0]; let p = src;
    for (const g of this.gl) { this.ner.u.a.value = p.texture; this.ner.u.p.value.set(1 / p.width, 1 / p.height); this.ner.render(r, g); p = g; }
    const ac = r.autoClear; r.autoClear = false;
    for (let i = this.gl.length - 1; i > 0; i--) { this.upp.u.a.value = this.gl[i].texture; this.upp.u.p.value.set(1.4 / this.gl[i].width, 1.4 / this.gl[i].height); this.upp.u.k.value = .5; this.ner.m.blending; this.upp.render(r, this.gl[i - 1]); }
    r.autoClear = ac;
    this.senast = true; const u = this.ut.u; u.a.value = src.texture; u.g.value = this.gl[0].texture; u.f.value = this.kvar.texture; u.fk.value = this.fade; u.ex.value = exp; this.ut.render(r, null);
  }
}
