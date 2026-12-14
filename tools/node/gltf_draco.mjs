// Draco mesh compression for web GLBs (KHR_draco_mesh_compression), and decoding for QA.
// usage: node gltf_draco.mjs compress <in.glb> <out.glb>
//        node gltf_draco.mjs decode   <in.glb> <out.glb>
// Blender's pip build has no Draco, so compression is applied after export with glTF-Transform.
import { NodeIO } from '@gltf-transform/core';
import { KHRONOS_EXTENSIONS, KHRDracoMeshCompression } from '@gltf-transform/extensions';
import draco3d from 'draco3dgltf';

const [mode, src, dst] = process.argv.slice(2);
const io = new NodeIO().registerExtensions(KHRONOS_EXTENSIONS).registerDependencies({
  'draco3d.decoder': await draco3d.createDecoderModule(),
  'draco3d.encoder': await draco3d.createEncoderModule(),
});
const doc = await io.read(src);
if (mode === 'compress') {
  doc.createExtension(KHRDracoMeshCompression).setRequired(true).setEncoderOptions({
    method: KHRDracoMeshCompression.EncoderMethod.EDGEBREAKER,
    encodeSpeed: 5, decodeSpeed: 5,
    quantizationBits: { POSITION: 14, NORMAL: 10, TEXCOORD: 12, COLOR: 8, GENERIC: 12 },
  });
} else if (mode === 'decode') {
  for (const ext of doc.getRoot().listExtensionsUsed())
    if (ext.extensionName === 'KHR_draco_mesh_compression') ext.dispose();
} else {
  throw new Error('mode must be compress or decode');
}
await io.write(dst, doc);
console.log(mode, dst);
