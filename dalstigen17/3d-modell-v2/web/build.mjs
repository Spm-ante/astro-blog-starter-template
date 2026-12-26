import { Document, NodeIO, Accessor } from '@gltf-transform/core'; import { EXTMeshoptCompression, KHRMeshQuantization } from '@gltf-transform/extensions'; import { quantize, reorder, prune } from '@gltf-transform/functions'; import { MeshoptEncoder } from 'meshoptimizer'; import fs from 'fs';
await MeshoptEncoder.ready; const man = JSON.parse(fs.readFileSync('raw/man.json')); const T = { float32: Float32Array, uint32: Uint32Array, uint16: Uint16Array, int16: Int16Array, uint8: Uint8Array };
const rd = ([f, t]) => { const b = fs.readFileSync('../' + f); return new T[t](b.buffer.slice(b.byteOffset, b.byteOffset + b.length)); };
async function out(name, ms, vol) {
  const d = new Document(), buf = d.createBuffer(), sc = d.createScene(); let tri = 0;
  for (const m of ms) {
    const acc = (a, n) => { const [, t, c0] = m[a], c = a === 'idx' ? 1 : c0; return d.createAccessor().setArray(rd(m[a])).setType({ 1: 'SCALAR', 2: 'VEC2', 3: 'VEC3', 4: 'VEC4' }[c]).setNormalized(!!n).setBuffer(buf); };
    const p = d.createPrimitive().setIndices(acc('idx')).setAttribute('POSITION', acc('pos')).setAttribute('NORMAL', acc('nor')); if (m.uv) p.setAttribute('TEXCOORD_0', acc('uv', m.uv[1] !== 'float32')); if (m.uv1) p.setAttribute('TEXCOORD_1', acc('uv1', true)); if (m._LA) p.setAttribute('_LA', acc('_LA', true)).setAttribute('_LB', acc('_LB', true));
    tri += m.idx.length && rd(m.idx).length / 3; const n = `${m.layer}|${m.mat}|${m.kind}`; sc.addChild(d.createNode(n).setExtras({ l: m.layer, m: m.mat, k: m.kind }).setMesh(d.createMesh(n).addPrimitive(p)));
  }
  d.createExtension(KHRMeshQuantization).setRequired(true);
  await d.transform(reorder({ encoder: MeshoptEncoder, target: 'size' }), quantize({ pattern: /^(POSITION|NORMAL)$/, quantizePosition: 16, quantizationVolume: vol, quantizeNormal: 8 }));
  d.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.FILTER });
  const io = new NodeIO().registerExtensions([EXTMeshoptCompression, KHRMeshQuantization]).registerDependencies({ 'meshopt.encoder': MeshoptEncoder }); const g = await io.writeBinary(d); fs.writeFileSync(`data/${name}.glb`, g); console.log(name, ms.length, 'grupper', tri, 'trianglar', (g.length / 1e6).toFixed(2), 'MB');
}
await out('hus', man.meshes.filter(m => !m.far && m.kind !== 'inst'), 'scene'); await out('tomt', man.meshes.filter(m => m.far || m.kind === 'inst'), 'mesh');
const { meshes, ...rest } = man; fs.writeFileSync('data/modell.json', JSON.stringify({ ...rest, ...JSON.parse(fs.readFileSync('plan.json')) }));
