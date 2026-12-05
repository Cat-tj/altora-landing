/* /preview-padang — Markas Altora di padang rumput saat senja (Three.js, real-time).
   Pendekatan "technical artist": geometri asli untuk yang dekat & interaktif, ilusi untuk detail mahal.
   - Kaca: MeshPhysical (ior tinggi, Fresnel, pantulan langit dari CubeCamera) + interior mapping (ruang kantor berkedalaman
     tanpa geometri: dinding/lantai/plafon + 2 lapisan perabot paralaks, digambar prosedural ke atlas)
   - Lobi: geometri asli (meja resepsionis, dinding kayu, lampu, tanaman GLB)
   - Alam: tekstur PBR Poly Haven (CC0, lihat assets/3d/CREDITS.md), pohon prosedural dengan kartu daun (alpha-tested),
     bunga jacaranda prosedural, semak & batu GLB (meshopt), pegunungan berlapis + kabut lembah (impostor), langit & awan di shader
   - Bayangan dihitung sekali (statis); kualitas adaptif (ultra/high/medium/low) dari kemampuan GPU + pemantauan frame time
   ?stats=1 menampilkan tier, fps, frame time, draw call, segitiga, memori. ?q=ultra|high|medium|low memaksa tier. */
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { SVGLoader } from 'three/addons/loaders/SVGLoader.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RGBELoader } from 'three/addons/loaders/RGBELoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

const host = document.getElementById('gp-stage');
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const coarse = matchMedia('(pointer:coarse)').matches;
const mobile = coarse || innerWidth < 900;
const STATS = /[?&]stats=1/.test(location.search);
const FORCE_Q = (location.search.match(/[?&]q=(ultra|high|medium|low)/) || [])[1];
const A3 = '/assets/3d/';

// lantai 1 (lobi) .. 9 (atas): urutan sama dengan menu atas, Beranda di puncak
const PAGES = [
  ['Support', '/support', 'Bantuan teknis'], ['Karier', '/careers', 'Gabung tim Altora'], ['Tentang', '/about', 'Kenali Altora'],
  ['Artikel', '/blog', 'Panduan & wawasan'], ['Portofolio', '/portofolio', 'Proyek yang sudah berjalan'], ['Aplikasi', '/aplikasi', 'Buatan Altora'],
  ['Pengadaan', '/pengadaan', 'Perangkat & jasa instalasi'], ['Layanan', '/services', 'Software, AI, CCTV & IT'], ['Beranda', '/beranda', 'Kenalan dengan Altora'],
];
// tema interior per lantai (indeks 1..8 = lantai atas): 0 kerja, 1 rapat/lounge, 2 IT
const THEME = [0, 0, 1, 1, 1, 0, 2, 2, 1];

const floorsNav = document.getElementById('gp-floors');
if (floorsNav) floorsNav.innerHTML = PAGES.slice().reverse().map(([n, u]) => `<a href="${u}">${n}</a>`).join('');

function webglOK() { try { const c = document.createElement('canvas'); return !!c.getContext('webgl2'); } catch (e) { return false; } }
function fallback(e) { if (e) console.warn('gedung-padang dimatikan:', e); document.documentElement.classList.add('gp-fallback', 'gp-ready'); }

// ───────────────────────── tingkat kualitas ─────────────────────────
function detectTier(gl) {
  if (FORCE_Q) return FORCE_Q;
  const ext = gl.getExtension('WEBGL_debug_renderer_info');
  const gpu = ext ? String(gl.getParameter(ext.UNMASKED_RENDERER_WEBGL)) : '';
  const mem = navigator.deviceMemory || 8, cores = navigator.hardwareConcurrency || 4;
  if (/SwiftShader|llvmpipe|Software/i.test(gpu)) return 'low';
  if (!mobile) {
    if (/Apple M\d|RTX|Radeon RX|Radeon Pro|Arc A|GeForce GTX 1[06-9]|GeForce GTX 20|Quadro/i.test(gpu) && cores >= 8) return 'ultra';
    if (/Intel.*(UHD|HD) Graphics [56]\d\d|Mali|PowerVR/i.test(gpu) || mem <= 4) return 'medium';
    return 'high';
  }
  if (/Apple GPU/i.test(gpu)) return mem >= 4 ? 'high' : 'medium';
  if (/Adreno \(TM\) (7[3-9]\d|8\d\d)|Mali-G7[1-9]|Immortalis|Xclipse/i.test(gpu) && mem >= 6) return 'high';
  if (/Adreno \(TM\) ([3-5]\d\d|6[0-3]\d)|Mali-(T|G5|G3)|PowerVR/i.test(gpu) || mem <= 3) return 'low';
  return 'medium';
}
const TIERS = ['low', 'medium', 'high', 'ultra'];
const Q = {
  ultra:  { px: 8.3e6, dpr: 2.5, msaa: 4, bloom: true,  shadow: 4096, soft: true,  grass: 16000, layers: 2, transmission: false, mist: true,  sky: 5, trees: 1, props: 1 },
  high:   { px: 5.2e6, dpr: 2,   msaa: 4, bloom: true,  shadow: 2048, soft: true,  grass: 10000, layers: 2, transmission: false, mist: true,  sky: 4, trees: 1, props: 0.8 },
  medium: { px: 3.0e6, dpr: 2,   msaa: 0, bloom: false, shadow: 2048, soft: false, grass: 5500,  layers: 2, transmission: false, mist: true,  sky: 3, trees: 0.8, props: 0.55 },
  low:    { px: 1.6e6, dpr: 1.5, msaa: 0, bloom: false, shadow: 1024, soft: false, grass: 2500,  layers: 1, transmission: false, mist: false, sky: 3, trees: 0.6, props: 0.35 },
};

function init() {
  // ── ukuran gedung (bentuk, jumlah lantai, dan fungsi sama seperti sebelumnya) ──
  const W = 18, D = 13, FH = 4, LOBBY = 5.6, BASE = 0.7;
  const NF = PAGES.length;
  const floorY = i => BASE + (i === 0 ? 0 : LOBBY + (i - 1) * FH);
  const floorH = i => (i === 0 ? LOBBY : FH);
  const Y0 = BASE + LOBBY;
  const TOP = floorY(NF - 1) + FH;

  const renderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: 'high-performance', stencil: false });
  const gl = renderer.getContext();
  let tierName = detectTier(gl), T = Q[tierName];
  const ANISO = Math.min(16, renderer.capabilities.getMaxAnisotropy());
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.12;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = T.soft ? THREE.PCFSoftShadowMap : THREE.PCFShadowMap;
  renderer.shadowMap.autoUpdate = false;
  host.appendChild(renderer.domElement);
  let dprCap = Math.min(devicePixelRatio, T.dpr), dpr = dprCap;

  const scene = new THREE.Scene();
  const FOG = new THREE.Color(0xE7B4CF);
  scene.fog = new THREE.Fog(FOG, 230, 900);
  const camera = new THREE.PerspectiveCamera(36, 1, 0.5, 2400);

  // matahari di langit sengaja dekat tepi kanan layar (terlihat); cahaya directional lebih ke samping supaya sisi kanan
  // gedung tersinari hangat (kecurangan sinematografi yang lazim)
  const SKY_SUN = new THREE.Vector3(-0.399, 0.075, -0.917).normalize();
  const LIGHT_DIR = new THREE.Vector3(0.48, 0.3, -0.83).normalize();

  // ── loader & tekstur ──
  const TL = new THREE.TextureLoader();
  const tex = (url, { srgb = false, rep = 1 } = {}) => {
    const t = TL.load(A3 + 'tex/' + url.replace(/\.jpg$/, '.webp'), () => { renderer.shadowMap.needsUpdate = true; });   // semua tekstur disimpan sebagai WebP
    t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace;
    t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep); t.anisotropy = ANISO; return t;
  };
  const gltfL = new GLTFLoader(); gltfL.setMeshoptDecoder(MeshoptDecoder);
  const loadGLB = name => new Promise(res => gltfL.load(A3 + 'models/' + name, g => res(g), undefined, e => { console.warn(name, e); res(null); }));

  // ───────────────────────── langit (shader) ─────────────────────────
  const uTime = { value: 0 };
  const skyUniforms = { uSun: { value: SKY_SUN }, uTime, uOct: { value: T.sky } };
  const skyMat = new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false, uniforms: skyUniforms,
    vertexShader: 'varying vec3 vD; void main(){ vD = normalize(position); vec4 p = projectionMatrix * modelViewMatrix * vec4(position,1.); gl_Position = p.xyww; }',
    fragmentShader: `uniform vec3 uSun; uniform float uTime; uniform float uOct; varying vec3 vD;
      float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float n2(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f);
        return mix(mix(h(i), h(i+vec2(1,0)), f.x), mix(h(i+vec2(0,1)), h(i+vec2(1,1)), f.x), f.y); }
      float fbm(vec2 p){ float a = .5, s = 0.; for (int i = 0; i < 6; i++){ if (float(i) >= uOct) break; s += a * n2(p); p = p * 2.03 + 17.1; a *= .5; } return s; }
      void main(){
        vec3 d = normalize(vD); float y = d.y;
        vec3 top = vec3(.20,.10,.50), upper = vec3(.45,.24,.82), mid = vec3(.80,.38,.80), low = vec3(1.,.52,.62), hor = vec3(1.,.72,.55);
        top = pow(top, vec3(2.2)); upper = pow(upper, vec3(2.2)); mid = pow(mid, vec3(2.2)); low = pow(low, vec3(2.2)); hor = pow(hor, vec3(2.2));
        vec3 c = mix(hor, low, smoothstep(-.02, .05, y)); c = mix(c, mid, smoothstep(.05, .16, y));
        c = mix(c, upper, smoothstep(.16, .42, y)); c = mix(c, top, smoothstep(.42, .95, y));
        float s = max(dot(d, uSun), 0.);
        vec3 sunC = vec3(1., .62, .26);
        c += sunC * (pow(s, 14.) * 1.1 + pow(s, 3.) * .3) * (1. - smoothstep(.0, .5, y));
        if (y > 0.) {
          vec2 uv = d.xz / (y + .12) * 1.6 + vec2(uTime * .006, uTime * .002);
          float base = fbm(uv * .9);
          float band = smoothstep(.02, .07, y) * (1. - smoothstep(.10, .26, y));                 // pita awan rendah di cakrawala
          float cov = smoothstep(.30, .62, base + .24 * (1. - smoothstep(0., .45, y)) + band * .18);
          float thick = fbm(uv * 2.3 + 4.);
          float lit = clamp(pow(s, 4.) * 1.4 + .25, 0., 1.);
          vec3 cc = pow(mix(vec3(.46,.22,.68), vec3(1.15, .66, .82), lit), vec3(2.2)) * (.8 + .5 * thick);
          cc = mix(cc, vec3(1., .75, .5), pow(s, 30.) * .8);
          c = mix(c, cc, cov * smoothstep(.0, .06, y) * .92);
        }
        float disk = smoothstep(.99935, .99965, s);
        c = mix(c, vec3(1., .93, .8) * 6., disk);
        c *= 1.1;
        gl_FragColor = vec4(c, 1.);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`,
  });
  const sky = new THREE.Mesh(new THREE.SphereGeometry(2000, 48, 24), skyMat); sky.frustumCulled = false; sky.renderOrder = -10;
  scene.add(sky);

  // ───────────────────────── cahaya ─────────────────────────
  const hemi = new THREE.HemisphereLight(0xD2C2FF, 0x6B8A45, 0.9); scene.add(hemi);
  const sun = new THREE.DirectionalLight(0xFFB67E, 4.2);
  sun.position.copy(LIGHT_DIR).multiplyScalar(160);
  sun.castShadow = true;
  const setShadow = size => {
    sun.shadow.mapSize.set(size, size);
    if (sun.shadow.map) { sun.shadow.map.dispose(); sun.shadow.map = null; }
    renderer.shadowMap.needsUpdate = true;
  };
  setShadow(T.shadow);
  Object.assign(sun.shadow.camera, { left: -70, right: 70, top: 60, bottom: -50, near: 40, far: 330 });
  sun.shadow.bias = -0.0003; sun.shadow.normalBias = 0.035; sun.shadow.radius = 3;
  scene.add(sun);
  const rim = new THREE.DirectionalLight(0xA98BFF, 0.5); rim.position.set(80, 50, 120); scene.add(rim);

  // HDRI untuk pencahayaan berbasis gambar (difus); pantulan kaca memakai cubemap langit & lanskap asli (bakeReflections)
  new RGBELoader().load(A3 + 'hdri/kiara_1_dawn_1k.hdr', hdr => {
    hdr.mapping = THREE.EquirectangularReflectionMapping;
    const pm = new THREE.PMREMGenerator(renderer);
    scene.environment = pm.fromEquirectangular(hdr).texture;
    scene.environmentIntensity = 0.75;
    scene.environmentRotation = new THREE.Euler(0, 2.2, 0);
    hdr.dispose(); pm.dispose();
  });

  // ───────────────────────── utilitas ─────────────────────────
  const rnd = mulberry(7);
  const std = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.8, metalness: 0, ...o });
  const rbox = (w, h, d, r = 0.06, seg = 2) => new RoundedBoxGeometry(w, h, d, seg, Math.min(r, w / 2 - 1e-3, h / 2 - 1e-3, d / 2 - 1e-3));
  const at = (g, x, y, z, ry = 0) => { if (ry) g.rotateY(ry); return g.translate(x, y, z); };
  const withFloor = (g, f) => { const n = g.attributes.position.count; g.setAttribute('aFloor', new THREE.Float32BufferAttribute(new Float32Array(n).fill(f), 1)); return g; };
  const merge = (geos, mat, { cast = true, receive = true, name } = {}) => {
    const list = geos.map(g => { const n = g.index ? g.toNonIndexed() : g; if (!n.attributes.uv) n.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(n.attributes.position.count * 2), 2)); return n; });
    const keys = Object.keys(list[0].attributes);
    list.forEach(g => Object.keys(g.attributes).forEach(k => { if (!keys.includes(k)) g.deleteAttribute(k); }));
    const m = new THREE.Mesh(mergeGeometries(list), mat);
    m.castShadow = cast; m.receiveShadow = receive; m.matrixAutoUpdate = false; m.name = name || ''; scene.add(m); return m;
  };
  const noise = (x, z) => Math.sin(x * 0.045 + 1.3) * Math.cos(z * 0.05 - 0.4) + 0.55 * Math.sin(x * 0.11 + z * 0.08) + 0.3 * Math.cos(x * 0.21 - z * 0.17);
  const ground = (x, z) => { const r = Math.hypot(x, z); return smooth(50, 150, r) * (noise(x, z) * 3.6 + 2) + smooth(170, 420, r) * 9; };
  const pathX = z => Math.sin(z * 0.03) * 6 * smooth(26, 70, z);

  // ───────────────────────── GEDUNG ─────────────────────────
  const concTex = { map: tex('concrete_floor_01_diff.jpg', { srgb: true }), normalMap: tex('concrete_floor_01_nor.jpg'), roughnessMap: tex('concrete_floor_01_arm.jpg') };
  const alu = new THREE.MeshPhysicalMaterial({ color: 0xF1EFF6, metalness: 0.55, roughness: 0.26, clearcoat: 0.6, clearcoatRoughness: 0.18, envMapIntensity: 1.0 });
  const concrete = std(0xF4F1F7, { roughness: 0.62, ...concTex, normalScale: new THREE.Vector2(0.35, 0.35) });
  concrete.onBeforeCompile = sh => { sh.fragmentShader = sh.fragmentShader.replace('#include <map_fragment>', '#include <map_fragment>\n diffuseColor.rgb = mix(vec3(.93, .92, .95), vec3(dot(diffuseColor.rgb, vec3(.33))) * 1.9, .22);'); };
  const darkAlu = new THREE.MeshPhysicalMaterial({ color: 0x2A2B3D, metalness: 0.85, roughness: 0.3, clearcoat: 0.3 });
  const uHover = { value: -1 }, uHoverAmt = { value: 0 };
  const led = new THREE.MeshBasicMaterial({ color: 0xFFE4C2, fog: false });
  led.onBeforeCompile = sh => {
    sh.uniforms.uHover = uHover; sh.uniforms.uHoverAmt = uHoverAmt;
    sh.vertexShader = 'attribute float aFloor; varying float vF;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vF = aFloor;');
    sh.fragmentShader = 'uniform float uHover, uHoverAmt; varying float vF;\n' + sh.fragmentShader.replace('#include <opaque_fragment>',
      'float hv = (1. - step(.5, abs(vF - uHover))) * uHoverAmt; outgoingLight = outgoingLight * (2.2 + hv * 1.8) + vec3(.6,.5,1.) * hv;\n#include <opaque_fragment>');
  };

  const aluG = [], concG = [], darkG = [], ledG = [];
  const PIL = 0.55;
  [[1, 1], [1, -1], [-1, 1], [-1, -1]].forEach(([sx, sz]) => aluG.push(at(rbox(1.25, TOP - BASE + 0.4, 1.25, 0.14, 3), sx * (W / 2 + 0.05), BASE + (TOP - BASE) / 2, sz * (D / 2 + 0.05))));
  for (let k = 1; k < 3; k++) { const x = -W / 2 + k * W / 3; aluG.push(at(rbox(PIL, TOP - Y0, 0.7, 0.08, 2), x, Y0 + (TOP - Y0) / 2, D / 2 + 0.2), at(rbox(PIL, TOP - Y0, 0.7, 0.08, 2), x, Y0 + (TOP - Y0) / 2, -D / 2 - 0.2)); }
  { const z = 0; aluG.push(at(rbox(0.7, TOP - Y0, PIL, 0.08, 2), W / 2 + 0.2, Y0 + (TOP - Y0) / 2, z), at(rbox(0.7, TOP - Y0, PIL, 0.08, 2), -W / 2 - 0.2, Y0 + (TOP - Y0) / 2, z)); }
  for (let i = 1; i <= NF; i++) {
    const y = i === NF ? TOP : floorY(i);
    concG.push(at(rbox(W + 1.5, 0.52, D + 1.5, 0.12, 2), 0, y, 0));
    const ly = y - 0.29;
    [[W + 1.3, 0.05, 0.05, 0, ly, D / 2 + 0.72], [W + 1.3, 0.05, 0.05, 0, ly, -D / 2 - 0.72], [0.05, 0.05, D + 1.3, W / 2 + 0.72, ly, 0], [0.05, 0.05, D + 1.3, -W / 2 - 0.72, ly, 0]]
      .forEach(([w, h, d, x, yy, z]) => ledG.push(withFloor(at(new THREE.BoxGeometry(w, h, d), x, yy, z), i - 1)));
  }
  const MUL = 3;
  for (let i = 1; i < NF; i++) {
    const y0 = floorY(i) + 0.26, h = FH - 0.52, cy = y0 + h / 2;
    for (let u = MUL; u < W - 0.2; u += MUL) { const x = u - W / 2; darkG.push(at(new THREE.BoxGeometry(0.06, h, 0.16), x, cy, D / 2 + 0.06), at(new THREE.BoxGeometry(0.06, h, 0.16), x, cy, -D / 2 - 0.06)); }
    for (let u = MUL; u < D - 0.2; u += MUL) { const z = u - D / 2; darkG.push(at(new THREE.BoxGeometry(0.16, h, 0.06), W / 2 + 0.06, cy, z), at(new THREE.BoxGeometry(0.16, h, 0.06), -W / 2 - 0.06, cy, z)); }
    const ty = y0 + 1.05;
    darkG.push(at(new THREE.BoxGeometry(W, 0.05, 0.08), 0, ty, D / 2 + 0.12), at(new THREE.BoxGeometry(W, 0.05, 0.08), 0, ty, -D / 2 - 0.12),
      at(new THREE.BoxGeometry(0.08, 0.05, D), W / 2 + 0.12, ty, 0), at(new THREE.BoxGeometry(0.08, 0.05, D), -W / 2 - 0.12, ty, 0));
  }
  concG.push(at(rbox(W + 1.5, 1.4, 0.5, 0.1), 0, TOP + 0.7, D / 2 + 0.5), at(rbox(W + 1.5, 1.4, 0.5, 0.1), 0, TOP + 0.7, -D / 2 - 0.5),
    at(rbox(0.5, 1.4, D + 1.5, 0.1), W / 2 + 0.5, TOP + 0.7, 0), at(rbox(0.5, 1.4, D + 1.5, 0.1), -W / 2 - 0.5, TOP + 0.7, 0),
    at(rbox(6, 2.2, 4, 0.15), 4.5, TOP + 1.1, -3.2));
  darkG.push(at(rbox(0.32, 3.4, 0.32, 0.05), -3.6, TOP + 1.7, 1.4), at(rbox(0.32, 3.4, 0.32, 0.05), 3.6, TOP + 1.7, 1.4), at(rbox(8, 0.36, 0.6, 0.06), 0, TOP + 3.3, 1.4));
  ledG.push(withFloor(at(new THREE.BoxGeometry(W + 1.4, 0.05, 0.05), 0, TOP + 1.42, D / 2 + 0.76), 8));

  // ── lobi (lantai 1): geometri asli ──
  const LZ = D / 2 - 0.9;
  const lobbyFloor = std(0xF2EEF2, { roughness: 0.18, emissive: 0x3A2818, emissiveIntensity: 0.6, map: tex('marble_01_diff.jpg', { srgb: true, rep: 3 }), normalMap: tex('marble_01_nor.jpg', { rep: 3 }), envMapIntensity: 1.2 });
  const wood = std(0x5E3A24, { roughness: 0.5, emissive: 0x4A2410, emissiveIntensity: 0.35 });
  const white = std(0xF7F5FA, { roughness: 0.4, emissive: 0xFFE2C0, emissiveIntensity: 0.22 });
  const warmGlow = new THREE.MeshBasicMaterial({ color: new THREE.Color(0xFFD9A8).multiplyScalar(2.2), fog: false });
  {
    const fl = new THREE.Mesh(new THREE.BoxGeometry(W - 0.4, 0.1, D - 0.4), lobbyFloor); fl.position.set(0, BASE + 0.05, 0); fl.receiveShadow = true; scene.add(fl);
    const woodG = [], whiteG = [], glowG = [];
    for (let x = -W / 2 + 0.6; x < W / 2 - 0.4; x += 0.32) woodG.push(at(new THREE.BoxGeometry(0.18, LOBBY - 0.4, 0.12), x, BASE + LOBBY / 2, -D / 2 + 1.6));
    whiteG.push(at(rbox(6.4, 1.1, 1.3, 0.12), 0, BASE + 0.6, -0.6), at(rbox(6.8, 0.08, 1.5, 0.03), 0, BASE + 1.18, -0.6));
    glowG.push(at(new THREE.BoxGeometry(6.1, 0.04, 0.04), 0, BASE + 0.1, 0.06));
    whiteG.push(at(new THREE.BoxGeometry(W - 0.5, 0.25, D - 0.5), 0, BASE + LOBBY - 0.15, 0));
    for (let x = -6; x <= 6; x += 3) for (let z = -3; z <= 3.5; z += 3.2) glowG.push(at(new THREE.CylinderGeometry(0.28, 0.28, 0.03, 20), x, BASE + LOBBY - 0.28, z));
    [[-5, 2.4], [5.5, 2.4]].forEach(([x, z]) => { glowG.push(at(new THREE.TorusGeometry(0.9, 0.05, 8, 48).rotateX(Math.PI / 2), x, BASE + LOBBY - 1.2, z)); darkG.push(at(new THREE.CylinderGeometry(0.01, 0.01, 0.9, 4), x, BASE + LOBBY - 0.75, z)); });
    whiteG.push(at(rbox(3.2, 0.45, 1.0, 0.18), -5.5, BASE + 0.32, 3.2), at(rbox(3.2, 0.7, 0.3, 0.12), -5.5, BASE + 0.7, 2.75));
    merge(woodG, wood, { cast: false }); merge(whiteG, white, { cast: false }); merge(glowG, warmGlow, { cast: false, receive: false });
    // papan nama di dinding kayu: logo asli Altora (SVG) + tulisan ALTORA, menyala (ikut bloom)
    const sc = document.createElement('canvas'); sc.width = 1024; sc.height = 640;
    const sx = sc.getContext('2d'), signTex = new THREE.CanvasTexture(sc); signTex.colorSpace = THREE.SRGBColorSpace; signTex.anisotropy = ANISO;
    const logoImg = new Image();
    logoImg.onload = () => {
      sx.clearRect(0, 0, 1024, 640); sx.shadowColor = 'rgba(255,220,180,.9)'; sx.shadowBlur = 28;
      sx.drawImage(logoImg, 362, 40, 300, 300);
      sx.fillStyle = '#FFF6EA'; sx.font = '800 150px "Plus Jakarta Sans", "Segoe UI", Arial, sans-serif'; sx.textAlign = 'center'; sx.letterSpacing = '18px';
      sx.fillText('ALTORA', 512, 540); signTex.needsUpdate = true;
    };
    logoImg.src = '/assets/img/altora-logo-icon-v2.svg';
    const sign = new THREE.Mesh(new THREE.PlaneGeometry(5.2, 3.25), new THREE.MeshBasicMaterial({ map: signTex, transparent: true, color: new THREE.Color(2.2, 2.0, 1.9), fog: false }));
    sign.position.set(0, BASE + 3.2, -D / 2 + 1.68); scene.add(sign);
    const lp = new THREE.Mesh(new THREE.PlaneGeometry(14, 9).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: radialTex([[0, 'rgba(255,200,150,.55)'], [0.5, 'rgba(255,180,120,.18)'], [1, 'rgba(255,160,100,0)']]), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, polygonOffset: true, polygonOffsetFactor: -4 }));
    lp.position.set(0, BASE + 0.11, 0.5); scene.add(lp);
  }
  concG.push(at(rbox(10, 0.4, 4.6, 0.12), 0, BASE + 4.5, D / 2 + 2.2));
  [-3.2, 0, 3.2].forEach(x => ledG.push(withFloor(at(new THREE.CylinderGeometry(0.22, 0.22, 0.03, 16), x, BASE + 4.29, D / 2 + 2.6), 0)));
  darkG.push(at(rbox(0.16, 4.3, 0.16, 0.04), -4.6, BASE + 2.15, D / 2 + 4.2), at(rbox(0.16, 4.3, 0.16, 0.04), 4.6, BASE + 2.15, D / 2 + 4.2));
  for (let x = -W / 2 + 1.5; x < W / 2 - 0.5; x += 1.5) darkG.push(at(new THREE.BoxGeometry(0.07, LOBBY - 0.3, 0.12), x, BASE + LOBBY / 2, LZ));
  darkG.push(at(new THREE.BoxGeometry(W - 0.8, 0.08, 0.12), 0, BASE + 3.0, LZ));

  merge(aluG, alu, { name: 'alu' });
  merge(concG, concrete, { name: 'concrete' });
  merge(darkG, darkAlu, { name: 'mullion' });
  merge(ledG, led, { cast: false, receive: false, name: 'led' });

  // kaca lobi: transmisi fisik di ultra, Fresnel-alpha di tier lain
  {
    // transmisi fisik merender ulang seluruh scene (2x biaya) demi kaca sekecil lobi: tidak sepadan, jadi semua tier memakai kaca Fresnel
    const lobbyGlass = T.transmission
      ? new THREE.MeshPhysicalMaterial({ color: 0xE9E4FF, metalness: 0, roughness: 0.02, transmission: 1, thickness: 0.05, ior: 1.5, envMapIntensity: 1.2 })
      : fresnelGlass(new THREE.MeshPhysicalMaterial({ color: 0xD8D2F5, metalness: 0, roughness: 0.03, ior: 1.7, transparent: true, opacity: 0.14, depthWrite: false, envMapIntensity: 1.3 }));
    const geos = [at(new THREE.PlaneGeometry(W - 0.6, LOBBY - 0.3), 0, BASE + LOBBY / 2, LZ),
      at(new THREE.PlaneGeometry(D - 0.6, LOBBY - 0.3).rotateY(Math.PI / 2), W / 2 - 0.1, BASE + LOBBY / 2, 0),
      at(new THREE.PlaneGeometry(D - 0.6, LOBBY - 0.3).rotateY(-Math.PI / 2), -W / 2 + 0.1, BASE + LOBBY / 2, 0)];
    const m = merge(geos, lobbyGlass, { cast: false, receive: false, name: 'lobbyGlass' }); m.renderOrder = 2;
  }

  // ── kaca lantai atas + interior mapping (1 draw call) ──
  const panoTex = name => { const t = tex('room_' + name + '.jpg', { srgb: true }); t.wrapS = THREE.RepeatWrapping; t.wrapT = THREE.ClampToEdgeWrapping; return t; };
  const glassU = { uPanoA: { value: panoTex('comfy_cafe') }, uPanoB: { value: panoTex('wooden_lounge') }, uPanoC: { value: panoTex('lythwood_lounge') },
    uY0: { value: Y0 }, uFH: { value: FH }, uRD: { value: 6.2 }, uHover, uHoverAmt, uTheme: { value: THEME.map(Number) } };
  const glass = new THREE.MeshPhysicalMaterial({ color: 0x05030C, metalness: 0, roughness: 0.03, ior: 2.1, specularColor: new THREE.Color(0xD2C8FF), specularIntensity: 1, envMapIntensity: 1.7, clearcoat: 0.4, clearcoatRoughness: 0.04 });
  glass.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, glassU);
    sh.vertexShader = 'varying vec3 vWPos; varying vec3 vWNrm;\n' + sh.vertexShader.replace('#include <worldpos_vertex>',
      '#include <worldpos_vertex>\n vWPos = (modelMatrix * vec4(transformed, 1.)).xyz; vWNrm = normalize(mat3(modelMatrix) * objectNormal);');
    sh.fragmentShader = INTERIOR_GLSL(W, D) + '\n' + sh.fragmentShader.replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
      {
        vec3 Vw = normalize(vWPos - cameraPosition);
        float fres = pow(1. - clamp(dot(-Vw, vWNrm), 0., 1.), 5.);
        totalEmissiveRadiance += interiorColor(vWPos, vWNrm, Vw) * vec3(.80, .76, 1.) * 1.35 * (1. - fres) * (1. - fres);
      }`);
  };
  {
    const geos = [];
    for (let i = 1; i < NF; i++) {
      const y0 = floorY(i) + 0.26, h = FH - 0.52, cy = y0 + h / 2;
      geos.push(at(new THREE.PlaneGeometry(W, h), 0, cy, D / 2), at(new THREE.PlaneGeometry(W, h).rotateY(Math.PI), 0, cy, -D / 2),
        at(new THREE.PlaneGeometry(D, h).rotateY(Math.PI / 2), W / 2, cy, 0), at(new THREE.PlaneGeometry(D, h).rotateY(-Math.PI / 2), -W / 2, cy, 0));
    }
    merge(geos, glass, { cast: false, receive: false, name: 'glass' });
  }
  // inti gedung tak terlihat: memberi massa untuk bayangan
  { const core = new THREE.Mesh(new THREE.BoxGeometry(W - 0.6, TOP - Y0, D - 0.6), new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false })); core.position.set(0, Y0 + (TOP - Y0) / 2, 0); core.castShadow = true; scene.add(core); }

  // ── logo Altora 3D di atap (aset asli SVG) ──
  const logo = new THREE.Group(); logo.position.set(0, TOP + 3.5, 1.4); scene.add(logo);
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: radialTex([[0, 'rgba(216,107,255,.75)'], [0.45, 'rgba(124,92,232,.25)'], [1, 'rgba(124,92,232,0)']]), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0.45, fog: false }));
  halo.scale.set(24, 24, 1); halo.position.set(0, 6.3, -2); logo.add(halo);
  new SVGLoader().load('/assets/img/altora-logo-icon-v2.svg', data => {
    const all = new THREE.Box3(), parts = { navy: [], ribbon: [] };
    data.paths.forEach(pth => {
      const ribbon = String(pth.userData?.style?.fill || '').includes('ribbon');
      const g = new THREE.ExtrudeGeometry(SVGLoader.createShapes(pth), { depth: ribbon ? 150 : 110, bevelEnabled: true, bevelThickness: 14, bevelSize: 10, bevelSegments: 5, curveSegments: mobile ? 12 : 20 });
      if (ribbon) g.translate(0, 0, -20);
      g.computeBoundingBox(); all.union(g.boundingBox);
      (ribbon ? parts.ribbon : parts.navy).push(g);
    });
    const c = all.getCenter(new THREE.Vector3()), size = all.getSize(new THREE.Vector3()), sc = 11.5 / Math.max(size.x, size.y);
    const add = (geos, mat) => { if (!geos.length) return; const g = mergeGeometries(geos); g.translate(-c.x, -c.y, -c.z); g.computeVertexNormals(); const m = new THREE.Mesh(g, mat); m.castShadow = true; m.scale.set(sc, -sc, sc); m.position.y = 6.1; logo.add(m); };
    add(parts.navy, new THREE.MeshPhysicalMaterial({ color: 0x1D3FA8, roughness: 0.18, metalness: 0.35, clearcoat: 1, clearcoatRoughness: 0.08, emissive: 0x2440C0, emissiveIntensity: 0.35 }));
    add(parts.ribbon, new THREE.MeshPhysicalMaterial({ color: 0xE07BF2, roughness: 0.2, metalness: 0.05, clearcoat: 1, clearcoatRoughness: 0.1, emissive: 0xE86CF5, emissiveIntensity: 0.9 }));
    renderer.shadowMap.needsUpdate = true;
  });

  // ───────────────────────── PLAZA & JALAN ─────────────────────────
  const plazaMat = std(0xEDE6EE, { roughness: 0.55, map: tex('concrete_floor_01_diff.jpg', { srgb: true, rep: 6 }), normalMap: tex('concrete_floor_01_nor.jpg', { rep: 6 }), normalScale: new THREE.Vector2(0.5, 0.5) });
  plazaMat.onBeforeCompile = sh => { sh.fragmentShader = sh.fragmentShader.replace('#include <map_fragment>', '#include <map_fragment>\n diffuseColor.rgb = mix(diffuseColor.rgb, vec3(dot(diffuseColor.rgb, vec3(.33))), .5) * 1.45;'); };
  const PR = { x: 23, z: 19 };
  {
    const geos = [];
    const disc = new THREE.CylinderGeometry(1, 1, BASE, 96, 1); disc.scale(PR.x, 1, PR.z); geos.push(at(disc, 0, BASE / 2, 0));
    for (let s = 0; s < 4; s++) geos.push(at(rbox(13, 0.18, 1.0, 0.03), 0, BASE - 0.18 * (s + 0.5), PR.z - 0.2 + s * 0.95));
    merge(geos, plazaMat, { cast: false, name: 'plaza' });
    const lg = [];
    const ring = new THREE.TorusGeometry(1, 0.012, 4, 160).rotateX(Math.PI / 2); ring.scale(PR.x + 0.02, 1, PR.z + 0.02); lg.push(withFloor(at(ring, 0, BASE - 0.12, 0), -5));
    for (let s = 0; s < 4; s++) lg.push(withFloor(at(new THREE.BoxGeometry(12.6, 0.025, 0.025), 0, BASE - 0.18 * (s + 1) + 0.02, PR.z + 0.32 + s * 0.95), -5));
    merge(lg, led, { cast: false, receive: false });
    const planter = [];
    for (let a = 0; a < 52; a++) {
      const t = a / 52 * Math.PI * 2;
      if (Math.sin(t) > 0.9 && Math.abs(Math.cos(t)) < 0.35) continue;      // celah tangga depan
      planter.push(at(rbox(2.6, 0.55, 1.3, 0.12), Math.cos(t) * (PR.x - 1.6), BASE + 0.27, Math.sin(t) * (PR.z - 1.6), -t + Math.PI / 2));
    }
    merge(planter, std(0xE4DDE6, { roughness: 0.5 }), { name: 'planter' });
  }
  const slabs = [], bollards = [], pools = [];
  for (let z = PR.z + 4.2, k = 0; z < PR.z + 150; z += 1.62, k++) {
    const x = pathX(z), y = ground(x, z);
    slabs.push([x, y, z, (pathX(z + 1) - x)]);
    if (k % 5 === 2) [-1, 1].forEach(sd => { const bx = x + sd * 2.6; bollards.push([bx, ground(bx, z), z]); pools.push([bx, ground(bx, z) + 0.04, z, 3.2]); });
    if (k % 5 === 2) pools.push([x, y + 0.16, z, 2.4]);
  }
  const dummy = new THREE.Object3D();
  const instance = (geo, mat, items, set, { cast = false, receive = false } = {}) => {
    const m = new THREE.InstancedMesh(geo, mat, items.length);
    items.forEach((it, i) => { dummy.position.set(0, 0, 0); dummy.rotation.set(0, 0, 0); dummy.scale.set(1, 1, 1); set(it, i); dummy.updateMatrix(); m.setMatrixAt(i, dummy.matrix); });
    m.castShadow = cast; m.receiveShadow = receive; m.frustumCulled = false; scene.add(m); return m;
  };
  instance(rbox(3.4, 0.22, 1.42, 0.05, 2), plazaMat, slabs, ([x, y, z, r]) => { dummy.position.set(x, y + 0.03, z); dummy.rotation.y = Math.atan(r) + (rnd() - 0.5) * 0.04; }, { receive: true });
  instance(new THREE.CylinderGeometry(0.11, 0.13, 0.95, 12).translate(0, 0.47, 0), darkAlu, bollards, ([x, y, z]) => dummy.position.set(x, y, z), { cast: true });
  instance(new THREE.CylinderGeometry(0.115, 0.115, 0.16, 12), warmGlow, bollards, ([x, y, z]) => dummy.position.set(x, y + 0.82, z));
  const poolMat = new THREE.MeshBasicMaterial({ map: radialTex([[0, 'rgba(255,200,140,.9)'], [0.35, 'rgba(255,170,110,.35)'], [1, 'rgba(255,150,90,0)']]), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, polygonOffset: true, polygonOffsetFactor: -4 });
  pools.push([0, BASE + 0.02, D / 2 + 2.6, 9], [-3.2, BASE + 0.02, D / 2 + 2.6, 4], [3.2, BASE + 0.02, D / 2 + 2.6, 4]);
  instance(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), poolMat, pools, ([x, y, z, s]) => { dummy.position.set(x, y, z); dummy.scale.set(s, 1, s); });

  // ───────────────────────── TANAH ─────────────────────────
  {
    const seg = { ultra: 260, high: 220, medium: 160, low: 120 }[tierName];
    const g = new THREE.PlaneGeometry(1300, 1300, seg, seg).rotateX(-Math.PI / 2);
    const p = g.attributes.position, col = [], uv = g.attributes.uv;
    const cA = new THREE.Color(0x6A9C3A), cB = new THREE.Color(0x467A2E), cC = new THREE.Color(0x9DBA4C), cDry = new THREE.Color(0x8E8E52), c = new THREE.Color();
    for (let i = 0; i < p.count; i++) {
      const x = p.getX(i), z = p.getZ(i);
      p.setY(i, ground(x, z));
      const n = noise(x * 1.9 + 40, z * 1.9 - 12);
      c.copy(cA).lerp(cB, smooth(0.1, 1.2, n)).lerp(cC, smooth(0.3, 1.4, -n) * 0.55).lerp(cDry, smooth(0.9, 1.6, noise(x * 0.7, z * 0.7)) * 0.3);
      if (Math.abs(x - pathX(z)) < 3.2 && z > PR.z) c.multiplyScalar(0.85);
      const ex = x / PR.x, ez = z / PR.z, e = Math.sqrt(ex * ex + ez * ez);
      c.multiplyScalar(0.72 + 0.28 * smooth(1.0, 1.35, e));
      col.push(c.r, c.g, c.b);
      uv.setXY(i, x / 6, z / 6);
    }
    g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
    g.computeVertexNormals();
    const gm = std(0xffffff, { vertexColors: true, roughness: 1, map: tex('leafy_grass_diff.jpg', { srgb: true }), normalMap: tex('leafy_grass_nor.jpg'), normalScale: new THREE.Vector2(0.8, 0.8) });
    gm.onBeforeCompile = sh => {
      sh.fragmentShader = sh.fragmentShader.replace('#include <map_fragment>', `
        vec4 g1 = texture2D(map, vMapUv); vec4 g2 = texture2D(map, vMapUv * .173 + .31);
        vec3 gt = mix(g1.rgb, g2.rgb, .45); float lum = dot(gt, vec3(.3,.59,.11));
        diffuseColor.rgb *= mix(vec3(lum), gt, .35) * 2.3;`);
    };
    const m = new THREE.Mesh(g, gm); m.receiveShadow = true; m.matrixAutoUpdate = false; scene.add(m);
  }

  // ───────────────────────── RUMPUT HELAI ─────────────────────────
  const keepOut = (x, z) => ((x / (PR.x + 1.5)) ** 2 + (z / (PR.z + 1.5)) ** 2 < 1) || (z > PR.z && Math.abs(x - pathX(z)) < 2.4);
  const place = (n, rMin, rMax, ok = () => true, tries = 50) => {
    const out = [];
    for (let i = 0; i < n; i++) for (let t = 0; t < tries; t++) {
      const a = rnd() * Math.PI * 2, r = Math.sqrt(rMin * rMin + rnd() * (rMax * rMax - rMin * rMin));
      const x = Math.cos(a) * r, z = Math.sin(a) * r;
      if (keepOut(x, z) || !ok(x, z)) continue;
      out.push([x, z]); break;
    }
    return out;
  };
  // titik di tanah relatif terhadap kamera (jarak, sudut kanan+ derajat): untuk menata foreground seperti sinematografer
  const VIEW_AZ = 0.62, VIEW_D = mobile ? 166 : 108;
  const camXZ = [Math.sin(VIEW_AZ) * VIEW_D, Math.cos(VIEW_AZ) * VIEW_D];
  const fwd = [-Math.sin(VIEW_AZ), -Math.cos(VIEW_AZ)], rgt = [Math.cos(VIEW_AZ), -Math.sin(VIEW_AZ)];
  const fg = (d, deg) => { const a = deg * Math.PI / 180, c = Math.cos(a), sn = Math.sin(a); return [camXZ[0] + (fwd[0] * c + rgt[0] * sn) * d, camXZ[1] + (fwd[1] * c + rgt[1] * sn) * d]; };
  const around = (c, R, n) => { const out = []; for (let i = 0; i < n * 3 && out.length < n; i++) { const a = rnd() * 6.28, r = Math.sqrt(rnd()) * R, x = c[0] + Math.cos(a) * r, z = c[1] + Math.sin(a) * r; if (!keepOut(x, z)) out.push([x, z]); } return out; };
  const FG = fg(70, 6);                                                     // pusat area foreground
  let grassMesh;
  {
    const blade = new THREE.BufferGeometry(), P = [], C = [], I = [], seg = 4;
    const base = new THREE.Color(0x4C7A30), tip = new THREE.Color(0xB9CF6A);
    for (let s = 0; s <= seg; s++) {
      const t = s / seg, w = 0.045 * (1 - t * 0.92), bend = t * t * 0.12;
      P.push(-w, t, bend, w, t, bend); const c = base.clone().lerp(tip, Math.pow(t, 1.4)); C.push(c.r, c.g, c.b, c.r, c.g, c.b);
      if (s < seg) { const a = s * 2; I.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
    }
    blade.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); blade.setAttribute('color', new THREE.Float32BufferAttribute(C, 3));
    blade.setIndex(I); blade.computeVertexNormals();
    const mat = new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide });
    mat.onBeforeCompile = sh => {
      sh.uniforms.uTime = uTime;
      sh.vertexShader = 'uniform float uTime;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
        vec4 ip = instanceMatrix * vec4(0., 0., 0., 1.);
        float hh = position.y * position.y;
        float gust = sin(uTime * .55 + ip.x * .025 + ip.z * .035) * .5 + .5;
        float w = (sin(uTime * 1.6 + ip.x * .13 + ip.z * .11) * .2 + sin(uTime * 2.8 + ip.x * .5) * .05) * (.5 + gust);
        transformed.x += w * hh; transformed.z += w * .5 * hh;`);
    };
    const A = place(Math.round(Q.ultra.grass * 0.5), 4, 46, (x, z) => z > -30 || Math.abs(x) > 30), B = around(FG, 32, Math.round(Q.ultra.grass * 0.5));
    const spots = []; for (let i = 0; i < Math.max(A.length, B.length); i++) { if (A[i]) spots.push(A[i]); if (B[i]) spots.push(B[i]); }
    grassMesh = instance(blade, mat, spots, ([x, z]) => {
      const fade = Math.max(1 - smooth(26, 46, Math.hypot(x, z)), 1 - smooth(18, 32, Math.hypot(x - FG[0], z - FG[1])));   // helai mengecil ke tepi area
      const s = (0.35 + rnd() * 0.5) * (0.15 + 0.85 * fade);
      dummy.position.set(x, ground(x, z), z); dummy.rotation.set(0, rnd() * Math.PI, (rnd() - 0.5) * 0.25); dummy.scale.set((0.8 + rnd() * 0.7) * (0.4 + 0.6 * fade), s, 1);
    }, { receive: T.soft });
    grassMesh.count = Math.min(T.grass, spots.length);
  }

  // ───────────────────────── VEGETASI ─────────────────────────
  const leafMap = tex('jacaranda_leaves_diff.jpg', { srgb: true }), leafAlpha = tex('jacaranda_leaves_alpha.jpg');
  [leafMap, leafAlpha].forEach(t => { t.wrapS = t.wrapT = THREE.ClampToEdgeWrapping; });
  const blossomTex = blossomTexture();
  const barkMat = std(0x6B5446, { roughness: 0.95, map: tex('jacaranda_bark_diff.jpg', { srgb: true }), normalMap: tex('jacaranda_bark_nor.jpg') });
  const foliage = opts => {
    const m = new THREE.MeshStandardMaterial({ roughness: 0.75, side: THREE.DoubleSide, alphaTest: 0.45, alphaToCoverage: T.msaa > 0, ...opts });
    m.onBeforeCompile = sh => {
      sh.uniforms.uTime = uTime;
      sh.vertexShader = 'uniform float uTime; attribute vec3 aCenter;\n' + sh.vertexShader
        .replace('#include <beginnormal_vertex>', 'vec3 objectNormal = normalize(mix(normal, normalize(position - aCenter), .75));\n#ifdef USE_TANGENT\n vec3 objectTangent = vec3(tangent.xyz);\n#endif')
        .replace('#include <begin_vertex>', `#include <begin_vertex>
          vec4 ip = instanceMatrix * vec4(0., 0., 0., 1.);
          float sway = sin(uTime * 1.1 + ip.x * .07 + position.y * .4) * .06 + sin(uTime * 2.3 + position.x * 1.7) * .02;
          transformed.x += sway * position.y * .35; transformed.z += sway * .5 * position.y * .25;`);
    };
    m.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: opts.map, alphaMap: opts.alphaMap, alphaTest: 0.45 });
    return m;
  };
  const leafMat = foliage({ map: leafMap, alphaMap: leafAlpha, color: 0x86AE5C });
  const flowerMat = foliage({ map: blossomTex, color: 0xffffff, emissive: 0x3A1E66, emissiveIntensity: 0.25 });
  function makeTree(seed, { height = 9, spread = 6, flowers = 0.7, cards = 140 } = {}) {
    const r = mulberry(seed), bark = [], leaf = [], blos = [], tips = [];
    const grow = (p, dir, len, rad, depth) => {
      const end = p.clone().addScaledVector(dir, len);
      const mid = p.clone().lerp(end, 0.5).add(new THREE.Vector3((r() - 0.5) * len * 0.25, 0, (r() - 0.5) * len * 0.25));
      bark.push(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([p, mid, end]), depth >= 2 ? 6 : 3, rad, depth === 3 ? 8 : depth === 2 ? 6 : 4, false));   // LOD per ranting: ranting kecil lebih sederhana
      if (depth === 0) { tips.push(end); return; }
      const n = depth === 3 ? 3 + Math.floor(r() * 2) : 2 + Math.floor(r() * 2);
      for (let i = 0; i < n; i++) {
        const a = r() * Math.PI * 2, tilt = depth === 3 ? 0.55 + r() * 0.35 : 0.35 + r() * 0.5;
        const nd = new THREE.Vector3(Math.cos(a) * Math.sin(tilt), Math.cos(tilt), Math.sin(a) * Math.sin(tilt)).lerp(dir, 0.3).normalize();
        grow(end, nd, len * (0.62 + r() * 0.18), rad * 0.62, depth - 1);
      }
    };
    grow(new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, 1, 0), height * 0.36, height * 0.028, 3);
    const center = new THREE.Vector3(); tips.forEach(t => center.add(t)); center.divideScalar(tips.length); center.y -= 0.6;
    const per = Math.max(3, Math.round(cards / tips.length));
    tips.forEach(t => {
      for (let i = 0; i < per; i++) {
        const s = 2.2 + r() * 1.5;
        const q = new THREE.PlaneGeometry(s, s * 0.9);
        q.rotateZ(r() * Math.PI); q.rotateY(r() * Math.PI); q.rotateX((r() - 0.5) * 1.2);
        q.translate(t.x + (r() - 0.5) * spread * 0.45, t.y + (r() - 0.35) * 2.0, t.z + (r() - 0.5) * spread * 0.45);
        q.setAttribute('aCenter', new THREE.Float32BufferAttribute(new Float32Array(q.attributes.position.count * 3).map((_, k) => center.getComponent(k % 3)), 3));
        (r() < flowers ? blos : leaf).push(q);
      }
    });
    const mg = list => list.length ? mergeGeometries(list.map(g => g.index ? g.toNonIndexed() : g)) : null;
    return { bark: mg(bark), leaf: mg(leaf), blos: mg(blos) };
  }
  const treeKinds = [
    makeTree(11, { height: 10, spread: 7, flowers: 0.8, cards: Math.round(420 * T.trees) }),
    makeTree(23, { height: 8, spread: 6, flowers: 0.76, cards: Math.round(340 * T.trees) }),
    makeTree(37, { height: 11, spread: 7.5, flowers: 0, cards: Math.round(460 * T.trees) }),
    makeTree(41, { height: 7.5, spread: 6, flowers: 0, cards: Math.round(320 * T.trees) }),
  ];
  {
    const camDir = [Math.sin(0.62), Math.cos(0.62)];
    const inView = (x, z) => { const r = Math.hypot(x, z); return (x * camDir[0] + z * camDir[1]) / r > 0.6 && r > 45 && r < 150; };
    const spots = place(46, 30, 170, (x, z) => !inView(x, z));
    [[-PR.x - 4, 6], [PR.x + 5, 4], [-PR.x - 2, -10], [PR.x + 3, -12], [-14, PR.z + 9], [16, PR.z + 10]].forEach(p => spots.push(p));
    const groups = treeKinds.map(() => []);
    spots.forEach(([x, z], i) => {
      const k = Math.hypot(x, z) < 45 ? (i % 2) : (rnd() < 0.28 ? (rnd() < 0.5 ? 0 : 1) : (rnd() < 0.5 ? 2 : 3));
      groups[k].push([x, z, 0.85 + rnd() * 0.45, rnd() * 6.28]);
    });
    groups.forEach((items, k) => {
      if (!items.length) return;
      const kind = treeKinds[k];
      const set = ([x, z, s, ry]) => { dummy.position.set(x, ground(x, z) - 0.1, z); dummy.rotation.y = ry; dummy.scale.setScalar(s); };
      instance(kind.bark, barkMat, items, set, { cast: true, receive: true });
      if (kind.leaf) instance(kind.leaf, leafMat, items, set, { cast: true, receive: true });
      if (kind.blos) instance(kind.blos, flowerMat, items, set, { cast: true, receive: true });
    });
  }
  // bunga ungu rendah di bak plaza & padang
  {
    const bush = []; const r = mulberry(5);
    for (let i = 0; i < 9; i++) { const q = new THREE.PlaneGeometry(1.1, 0.8); q.rotateY(r() * Math.PI); q.translate((r() - 0.5) * 1.2, 0.42, (r() - 0.5) * 1.2);
      q.setAttribute('aCenter', new THREE.Float32BufferAttribute(new Float32Array(q.attributes.position.count * 3).map((_, k) => [0, 0.1, 0][k % 3]), 3)); bush.push(q); }
    const bg = mergeGeometries(bush.map(g => g.toNonIndexed()));
    const items = [];
    for (let a = 0; a < 60; a++) { const t = a / 60 * Math.PI * 2; if (Math.sin(t) > 0.9 && Math.abs(Math.cos(t)) < 0.35) continue; items.push([Math.cos(t) * (PR.x - 1.6), BASE + 0.5, Math.sin(t) * (PR.z - 1.6), 0.9 + rnd() * 0.4]); }
    const clumps = [fg(62, 12), fg(68, 17), fg(58, 20), fg(76, 8), fg(60, -21), fg(70, -16), fg(84, -11), fg(66, 3)];
    clumps.forEach(c => around(c, 5.5, Math.round(16 * T.props) + 4).forEach(([x, z]) => items.push([x, ground(x, z), z, 0.55 + rnd() * 0.6])));
    instance(bg, flowerMat, items, ([x, y, z, s]) => { dummy.position.set(x, y, z); dummy.scale.setScalar(s); dummy.rotation.y = rnd() * 6; }, { receive: true });
  }

  // ── model GLB (Poly Haven, CC0) ──
  const glbInstances = (gltf, items, set, opts) => {
    if (!gltf) return;
    gltf.scene.updateMatrixWorld(true);
    gltf.scene.traverse(o => {
      if (!o.isMesh) return;
      const m = new THREE.InstancedMesh(o.geometry, o.material, items.length);
      if (o.material.map) o.material.map.anisotropy = ANISO;
      items.forEach((it, i) => { dummy.position.set(0, 0, 0); dummy.rotation.set(0, 0, 0); dummy.scale.set(1, 1, 1); set(it, i); dummy.updateMatrix(); m.setMatrixAt(i, dummy.matrix.clone().multiply(o.matrixWorld)); });
      m.castShadow = !!opts?.cast; m.receiveShadow = true; m.frustumCulled = false; scene.add(m);
    });
    renderer.shadowMap.needsUpdate = true;
  };
  loadGLB('shrub_02.glb').then(g => {
    const items = [];
    for (let a = 0; a < 34; a++) { const t = a / 34 * Math.PI * 2; if (Math.sin(t) > 0.9 && Math.abs(Math.cos(t)) < 0.35) continue; items.push([Math.cos(t) * (PR.x - 1.6), BASE + 0.45, Math.sin(t) * (PR.z - 1.6), 0.45 + rnd() * 0.15]); }
    glbInstances(g, items, ([x, y, z, s]) => { dummy.position.set(x, y, z); dummy.scale.setScalar(s); dummy.rotation.y = rnd() * 6; }, { cast: true });
  });
  loadGLB('shrub_04.glb').then(g => glbInstances(g, place(Math.round(40 * T.props), 24, 95).concat(around(FG, 26, Math.round(26 * T.props))), ([x, z]) => { dummy.position.set(x, ground(x, z), z); dummy.scale.setScalar(1.4 + rnd() * 1.2); dummy.rotation.y = rnd() * 6; }));
  loadGLB('rock_07.glb').then(g => {
    const items = place(Math.round(26 * T.props), 26, 110).map(([x, z]) => [x, z, 1.2 + rnd() * 2.6]);
    [[fg(68, 15), 36], [fg(74, 20), 22], [fg(64, 23), 16], [fg(86, 11), 14], [fg(66, -24), 30], [fg(80, -17), 15]]   /* model membawa skala internal ~0.16 */.forEach(([[x, z], sc]) => items.push([x, z, sc]));
    glbInstances(g, items, ([x, z, s]) => { dummy.position.set(x, ground(x, z) - s * 0.15, z); dummy.scale.setScalar(s); dummy.rotation.set(rnd() * 0.3, rnd() * 6, rnd() * 0.3); }, { cast: true });
  });
  loadGLB('potted_plant_02.glb').then(g => glbInstances(g, [[-7.6, -4.6], [7.6, -4.6], [-7.8, 4.6], [7.8, 4.6], [-3.6, D / 2 + 0.4], [3.6, D / 2 + 0.4]],
    ([x, z]) => { dummy.position.set(x, BASE + 0.1, z); dummy.scale.setScalar(1.7); dummy.rotation.y = rnd() * 6; }, { cast: true }));

  // ───────────────────────── PEGUNUNGAN BERLAPIS + KABUT LEMBAH ─────────────────────────
  {
    const away = Math.atan2(-Math.cos(0.62), -Math.sin(0.62));
    const layers = [
      { r: 330, h: 34, c0: 0x3D4A3A, c1: 0x5B6E4C, f: 3.1 }, { r: 430, h: 52, c0: 0x4E4E6E, c1: 0x6E6A90, f: 2.3 },
      { r: 560, h: 74, c0: 0x6C5F92, c1: 0x9483B8, f: 1.7 }, { r: 720, h: 96, c0: 0x9A84C0, c1: 0xC7A7D6, f: 1.2 },
    ];
    layers.forEach((L, li) => {
      const N = 220, P = [], C = [], I = [];
      const c0 = new THREE.Color(L.c0), c1 = new THREE.Color(L.c1);
      for (let i = 0; i <= N; i++) {
        const a = away + (i / N - 0.5) * Math.PI * 1.9, x = Math.cos(a) * L.r, z = Math.sin(a) * L.r;
        const t = a * L.f;
        const hgt = L.h * (0.45 + 0.35 * Math.sin(t * 1.7 + li) * Math.cos(t * 0.9) + 0.2 * Math.sin(t * 5.1 + li * 2) + 0.08 * Math.sin(t * 13.7));
        P.push(x, -8, z, x, Math.max(6, hgt), z);
        C.push(c0.r, c0.g, c0.b, c1.r, c1.g, c1.b);
        if (i < N) { const k = i * 2; I.push(k, k + 2, k + 1, k + 1, k + 2, k + 3); }
      }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); g.setIndex(I);
      const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.DoubleSide })); m.matrixAutoUpdate = false; m.name = 'ridge'; scene.add(m);
      if (T.mist && li < 3) {
        const mp = [], mi = [], muv = [];
        for (let i = 0; i <= 80; i++) { const a = away + (i / 80 - 0.5) * Math.PI * 1.9, rr = L.r - 30, x = Math.cos(a) * rr, z = Math.sin(a) * rr; mp.push(x, -6, z, x, 34 + li * 10, z); muv.push(i / 80, 0, i / 80, 1); if (i < 80) { const k = i * 2; mi.push(k, k + 2, k + 1, k + 1, k + 2, k + 3); } }
        const mg = new THREE.BufferGeometry(); mg.setAttribute('position', new THREE.Float32BufferAttribute(mp, 3)); mg.setAttribute('uv', new THREE.Float32BufferAttribute(muv, 2)); mg.setIndex(mi);
        const mm = new THREE.Mesh(mg, new THREE.MeshBasicMaterial({ map: mistTexture(), color: 0xFADBEA, transparent: true, opacity: 0.8, depthWrite: false, side: THREE.DoubleSide, fog: false }));
        mm.renderOrder = 1; mm.matrixAutoUpdate = false; scene.add(mm);
      }
    });
  }

  // ── kunang-kunang (Points) ──
  const uScale = { value: 1 };
  {
    const n = { ultra: 180, high: 150, medium: 100, low: 60 }[tierName], P = [], A = [], S = [];
    for (let i = 0; i < n; i++) { const a = rnd() * 6.28, r = 14 + rnd() * 50, x = Math.cos(a) * r, z = Math.sin(a) * r; P.push(x, ground(x, z) + 0.6 + rnd() * 4, z); A.push(rnd()); S.push(0.35 + rnd() * 0.45); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('seed', new THREE.Float32BufferAttribute(A, 1)); g.setAttribute('size', new THREE.Float32BufferAttribute(S, 1));
    const pts = new THREE.Points(g, new THREE.ShaderMaterial({
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uTime, uScale },
      vertexShader: `uniform float uTime, uScale; attribute float seed, size; varying float vA;
        void main(){ vec3 p = position; p.y += sin(uTime * .5 + seed * 20.) * .9; p.x += cos(uTime * .35 + seed * 9.) * .8;
          vec4 mv = modelViewMatrix * vec4(p, 1.); gl_Position = projectionMatrix * mv;
          vA = .2 + .8 * pow(.5 + .5 * sin(uTime * 1.6 + seed * 31.), 3.); gl_PointSize = uScale * size * 30. * (60. / -mv.z); }`,
      fragmentShader: 'varying float vA; void main(){ float d = length(gl_PointCoord - .5); float c = smoothstep(.5, 0., d); gl_FragColor = vec4(1., .84, .5, vA * c * c); }',
    }));
    pts.frustumCulled = false; scene.add(pts);
  }

  // ── pantulan: cubemap dari langit & lanskap asli, dibuat sekali ──
  function bakeReflections() {
    const rt = new THREE.WebGLCubeRenderTarget(mobile ? 256 : 512, { type: THREE.HalfFloatType });
    const cc = new THREE.CubeCamera(1, 2400, rt);
    cc.position.set(0, TOP * 0.5, 0);
    const hide = scene.children.filter(o => /glass|alu|concrete|mullion|lobbyGlass|led/.test(o.name));
    hide.forEach(o => (o.visible = false)); logo.visible = false;
    cc.update(renderer, scene);
    hide.forEach(o => (o.visible = true)); logo.visible = true;
    const pm = new THREE.PMREMGenerator(renderer);
    const env = pm.fromCubemap(rt.texture).texture; pm.dispose(); rt.dispose();
    [glass, alu, darkAlu].forEach(m => { m.envMap = env; m.needsUpdate = true; });
    scene.traverse(o => { if (o.name === 'lobbyGlass') { o.material.envMap = env; o.material.needsUpdate = true; } });
  }

  // ───────────────────────── interaksi ─────────────────────────
  const hits = PAGES.map((p, i) => {
    const h = floorH(i), m = new THREE.Mesh(new THREE.BoxGeometry(W + 1.4, h, D + 1.4), new THREE.MeshBasicMaterial());
    m.position.set(0, floorY(i) + h / 2, 0); m.visible = false; m.userData.i = i; m.updateMatrixWorld(); scene.add(m); return m;
  });
  const tip = document.getElementById('gp-tip'), tipB = tip.querySelector('b'), tipS = tip.querySelector('span'), tipA = tip.querySelector('a');
  const ray = new THREE.Raycaster(), ptr = new THREE.Vector2(), par = { x: 0, y: 0, tx: 0, ty: 0 };
  let hover = -1, flying = null;
  const pick = (cx, cy) => { const r = renderer.domElement.getBoundingClientRect(); ptr.set(((cx - r.left) / r.width) * 2 - 1, -((cy - r.top) / r.height) * 2 + 1); ray.setFromCamera(ptr, camera); const h = ray.intersectObjects(hits, false)[0]; return h ? h.object.userData.i : -1; };
  function setHover(i) {
    if (i === hover) return; hover = i;
    host.classList.toggle('is-hover', i >= 0);
    if (i < 0) { tip.classList.remove('on'); return; }
    uHover.value = i;
    const [n, u, s] = PAGES[i]; tipB.textContent = n; tipS.textContent = s; tipA.href = u; tip.classList.add('on');
  }
  const tipPos = new THREE.Vector3();
  function placeTip() {
    if (hover < 0) return;
    if (mobile) tipPos.set(0, floorY(hover) + floorH(hover), D / 2 + 0.6); else tipPos.set(W / 2 + 0.9, floorY(hover) + floorH(hover) / 2, D / 2 + 0.9);
    tipPos.project(camera); tip.style.left = ((tipPos.x + 1) / 2 * VW) + 'px'; tip.style.top = ((1 - tipPos.y) / 2 * VH) + 'px';
  }
  const target = new THREE.Vector3(0, TOP * 0.58, 0);
  function go(i) {
    if (flying) return;
    flying = { i, t0: performance.now(), from: camera.position.clone(), tFrom: target.clone() };
    setTimeout(() => { location.href = PAGES[i][1]; }, reduce ? 0 : 950);
  }
  const cv = renderer.domElement;
  let lastInput = performance.now();
  if (!mobile) {
    cv.addEventListener('pointermove', e => { lastInput = performance.now(); setHover(pick(e.clientX, e.clientY)); par.tx = e.clientX / VW * 2 - 1; par.ty = e.clientY / VH * 2 - 1; });
    cv.addEventListener('pointerleave', () => { setHover(-1); par.tx = par.ty = 0; });
    cv.addEventListener('click', e => { const i = pick(e.clientX, e.clientY); if (i >= 0) go(i); });
  } else {
    cv.addEventListener('click', e => { lastInput = performance.now(); setHover(pick(e.clientX, e.clientY)); });
    tipA.addEventListener('click', e => { if (hover >= 0) { e.preventDefault(); go(hover); } });
  }

  // ───────────────────────── pascaproses ─────────────────────────
  let composer = null, bloom = null;
  function buildComposer() {
    composer = null; bloom = null;
    if (!T.bloom && !T.msaa) return;
    const rt = new THREE.WebGLRenderTarget(1, 1, { type: THREE.HalfFloatType, samples: T.msaa });
    composer = new EffectComposer(renderer, rt);
    composer.addPass(new RenderPass(scene, camera));
    if (T.bloom) { bloom = new UnrealBloomPass(new THREE.Vector2(256, 256), 0.35, 0.5, 1.9); /* ambang tinggi: hanya matahari, lampu & LED yang berpendar */ composer.addPass(bloom); }
    composer.addPass(new OutputPass());
  }
  buildComposer();

  // ───────────────────────── kamera & tata letak ─────────────────────────
  const view = { az: 0.62, el: -0.018, dist: 108 };                       // kamera ±18 m di atas tanah, hampir datar: dasar gedung di ~75% tinggi layar
  let VW = 1, VH = 1;
  const pxCap = () => Math.min(dprCap, Math.sqrt(T.px / (VW * VH)));
  function layout() {
    VW = host.clientWidth || innerWidth; VH = host.clientHeight || innerHeight;
    dpr = Math.min(dpr, pxCap());
    renderer.setPixelRatio(dpr); renderer.setSize(VW, VH, false);
    if (composer) { composer.setPixelRatio(dpr); composer.setSize(VW, VH); if (bloom) bloom.resolution.set(VW / 2, VH / 2); }
    camera.aspect = VW / VH;
    const portrait = VW / VH < 0.9;
    camera.setViewOffset(VW, VH, portrait || VW < 900 ? 0 : -VW * 0.16, portrait ? VH * 0.085 : VH * 0.035, VW, VH);
    view.dist = portrait ? 166 * Math.max(1, 0.46 / (VW / VH)) : VW < 1200 ? 126 : 116;   // potret: gedung+logo pas di antara navbar & kartu hero
    camera.updateProjectionMatrix();
    uScale.value = dpr * VH / 900;
  }
  VW = host.clientWidth || innerWidth; VH = host.clientHeight || innerHeight; dpr = pxCap();
  layout();
  addEventListener('resize', () => { dpr = dprCap; layout(); });

  // ───────────────────────── kualitas adaptif (frame time) ─────────────────────────
  const budget = mobile ? 1000 / 40 : 1000 / 58;
  let ftAvg = 16, ftN = 0, ftAcc = 0, lastChange = 0;
  function applyTier(name) {
    tierName = name; T = Q[name];
    grassMesh.count = Math.min(T.grass, grassMesh.instanceMatrix.count);
    renderer.shadowMap.type = T.soft ? THREE.PCFSoftShadowMap : THREE.PCFShadowMap; setShadow(T.shadow);
    skyUniforms.uOct.value = T.sky; dprCap = Math.min(devicePixelRatio, T.dpr);
    buildComposer(); layout();
  }
  function adapt(now) {
    if (now - lastChange < 2500 || flying) return;
    if (ftAvg > budget * 1.15) {
      lastChange = now;
      const floorDpr = tierName === 'low' ? 0.85 : 1;
      if (dpr > floorDpr + 0.24) { dpr = Math.max(floorDpr, dpr - 0.25); layout(); }
      else { const k = TIERS.indexOf(tierName); if (k > 0) { applyTier(TIERS[k - 1]); dpr = pxCap(); layout(); } }
    } else if (ftAvg < budget * 0.55 && dpr < pxCap() - 0.01) {
      lastChange = now; dpr = Math.min(pxCap(), dpr + 0.25); layout();
    }
  }

  // ───────────────────────── loop ─────────────────────────
  const stats = STATS ? Object.assign(document.createElement('div'), { className: 'gp-stats' }) : null;
  if (stats) document.body.appendChild(stats);
  if (STATS) window.__gp = { renderer, scene, camera, get tier() { return tierName; }, get dpr() { return dpr; }, get ft() { return ftAvg; },
    snap(w = 1600) {                                                         // tangkapan untuk verifikasi (render ulang lalu baca kanvas di task yang sama)
      if (composer) composer.render(); else renderer.render(scene, camera);
      const src = renderer.domElement, c = document.createElement('canvas'); c.width = w; c.height = Math.round(w * src.height / src.width);
      c.getContext('2d').drawImage(src, 0, 0, c.width, c.height); return c.toDataURL('image/jpeg', 0.88);
    } };
  renderer.info.autoReset = false;
  let last = performance.now(), t0 = last, baked = false, frames = 0, statT = last;
  const INTRO = reduce ? 0 : 3800;
  renderer.shadowMap.needsUpdate = true;
  const camPos = new THREE.Vector3(), goal = new THREE.Vector3(), tGoal = new THREE.Vector3();

  function frame(now) {
    requestAnimationFrame(frame);
    if (document.hidden) { last = now; return; }
    const dtMs = now - last; last = now;
    const dt = Math.min(0.1, dtMs / 1000), t = (now - t0) / 1000;
    frames++;
    if (mobile && now - lastInput > 10000 && (frames & 1)) return;          // HP diam lama: 30 fps hemat baterai
    if (!reduce) uTime.value = t;
    if (!baked && t > 0.3) { bakeReflections(); baked = true; }

    const k = INTRO ? easeInOut(Math.min(1, (now - t0) / INTRO)) : 1;
    par.x += (par.tx - par.x) * Math.min(1, dt * 2.5); par.y += (par.ty - par.y) * Math.min(1, dt * 2.5);
    const sway = reduce ? 0 : Math.sin(t * 0.09) * 0.05;
    const az = lerp(0.98, view.az, k) + sway + par.x * 0.045, el = lerp(0.34, view.el, k) - par.y * 0.02, dist = lerp(view.dist * 1.7, view.dist, k);
    camPos.set(target.x + Math.sin(az) * Math.cos(el) * dist, target.y + Math.sin(el) * dist, target.z + Math.cos(az) * Math.cos(el) * dist);
    if (flying) {
      const f = easeInOut(Math.min(1, (now - flying.t0) / 900));
      const fy = floorY(flying.i) + floorH(flying.i) / 2;
      goal.set(Math.sin(az) * 26, fy + 1, Math.cos(az) * 26 + 3);
      camPos.lerpVectors(flying.from, goal, f);
      target.lerpVectors(flying.tFrom, tGoal.set(0, fy, 0), f);
      uHover.value = flying.i;
    }
    camera.position.copy(camPos); camera.lookAt(target);
    uHoverAmt.value += ((hover >= 0 || flying ? 1 : 0) - uHoverAmt.value) * Math.min(1, dt * 8);
    halo.material.opacity = 0.42 + Math.sin(t * 1.3) * 0.08;
    placeTip();

    renderer.info.reset();
    if (composer) composer.render(); else renderer.render(scene, camera);
    if (k > 0.2) document.documentElement.classList.add('gp-ready');

    if (k >= 1 && t > 5) { ftAcc += Math.min(dtMs, 100); ftN++; if (ftN >= 45) { ftAvg = ftAcc / ftN; ftAcc = 0; ftN = 0; adapt(now); } }
    if (stats && now - statT > 1000) {
      statT = now; const i = renderer.info;
      stats.textContent = `tier ${tierName}  dpr ${dpr.toFixed(2)}  ${VW * dpr | 0}x${VH * dpr | 0}\nframe ${ftAvg.toFixed(1)} ms (~${(1000 / ftAvg).toFixed(0)} fps)\ncalls ${i.render.calls}  tris ${(i.render.triangles / 1000).toFixed(0)}k\ngeo ${i.memory.geometries}  tex ${i.memory.textures}  msaa ${T.msaa}  bloom ${bloom ? 'on' : 'off'}`;
    }
  }
  requestAnimationFrame(frame);
}

// ───────────────────────── GLSL: interior mapping ─────────────────────────
function INTERIOR_GLSL(W, D) {
  // interior mapping "panorama": tiap ruangan = kotak; titik tumbukan sinar pandang dengan dinding/lantai/plafon diubah jadi arah
  // dari titik tengah ruangan, lalu dipakai untuk membaca foto 360° ruangan asli (Poly Haven, CC0). Diputar acak per ruangan.
  return `
  uniform sampler2D uPanoA, uPanoB, uPanoC; uniform float uY0, uFH, uRD, uHover, uHoverAmt; uniform float uTheme[9];
  varying vec3 vWPos; varying vec3 vWNrm;
  float ih(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
  vec3 pano(float which, vec3 dir, float yaw){
    float u = atan(dir.x, dir.z) / 6.2831853 + .5 + yaw;
    float v = asin(clamp(dir.y, -1., 1.)) / 3.1415927 + .5;
    // turunan bebas sambungan (hindari garis di sambungan atan)
    float ua = fract(u), ub = fract(u + .5) - .5;
    vec2 dxa = vec2(dFdx(ua), dFdx(v)), dya = vec2(dFdy(ua), dFdy(v));
    vec2 dxb = vec2(dFdx(ub), dFdx(v)), dyb = vec2(dFdy(ub), dFdy(v));
    bool useB = abs(dxb.x) + abs(dyb.x) < abs(dxa.x) + abs(dya.x);
    vec2 uv = vec2(ua, v), gx = useB ? dxb : dxa, gy = useB ? dyb : dya;
    if (which < .5) return textureGrad(uPanoA, uv, gx, gy).rgb;
    if (which < 1.5) return textureGrad(uPanoB, uv, gx, gy).rgb;
    return textureGrad(uPanoC, uv, gx, gy).rgb;
  }
  vec3 interiorColor(vec3 wp, vec3 N, vec3 V){
    vec3 Tn = normalize(cross(vec3(0., 1., 0.), N));
    float halfW = abs(dot(vec3(${(W / 2).toFixed(2)}, 0., ${(D / 2).toFixed(2)}), Tn));
    float faceW = halfW * 2.;
    float nR = max(1., floor(faceW / 5.6)); float RW = faceW / nR;
    float u = dot(wp, Tn) + halfW;
    float yy = wp.y - uY0; float fl = clamp(floor(yy / uFH), 0., 7.); float ly = clamp(yy - fl * uFH, 0., uFH);
    float cell = floor(u / RW); float lu = u - cell * RW;
    vec3 d = vec3(dot(V, Tn), V.y, dot(V, -N));
    float faceId = dot(N, vec3(1., 2.3, 3.7));
    vec2 rid = vec2(cell + faceId * 7.31, fl * 3.17 + faceId);
    float r0 = ih(rid), r1 = ih(rid + 9.1), r2 = ih(rid + 21.7);
    float theme = uTheme[int(fl) + 1];
    vec3 o = vec3(lu, ly, 0.);
    float tB = uRD / max(d.z, 1e-3);
    float tS = d.x > 0. ? (RW - lu) / d.x : -lu / min(d.x, -1e-4);
    float tV = d.y > 0. ? (uFH - ly) / d.y : -ly / min(d.y, -1e-4);
    float t = min(tB, min(tS, tV));
    vec3 h = o + d * t;
    vec3 c = vec3(RW * .5, uFH * .42, uRD * .55);                          // "kamera" panorama di tengah ruangan, setinggi mata
    vec3 dir = normalize(h - c);
    float which = theme > 1.5 ? 2. : (theme > .5 ? 1. : 0.);
    if (r2 < .28) which = mod(which + 1. + floor(r2 * 7.), 3.);             // sebagian ruangan berbeda dari tema lantainya
    vec3 col = pano(which, dir, floor(r0 * 4.) * .25 + r1 * .08);
    float ao = smoothstep(0., .5, h.x) * smoothstep(0., .5, RW - h.x) * smoothstep(0., .35, h.y) * smoothstep(0., .35, uFH - h.y);
    col *= mix(.6, 1., ao);
    float on = r1 < .08 ? .2 : 1.;                                          // sebagian kecil ruangan lampunya mati
    col *= on * (theme > 1.5 ? vec3(.78, .74, 1.18) : vec3(1.06, .98, .9));      // lantai IT: cahaya ungu-biru dingin
    float hv = (1. - step(.5, abs(fl + 1. - uHover))) * uHoverAmt;          // sorot lantai: lampu ruangan menyala lebih terang
    col *= 1. + hv * .8; col += vec3(.16,.12,.30) * hv;
    return col;
  }`;
}

// kaca lobi tanpa transmisi: alpha naik pada sudut miring (Fresnel) supaya pantulan tidak ikut memudar
function fresnelGlass(m) {
  m.onBeforeCompile = sh => {
    sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>', `
      float fr = pow(1. - clamp(abs(dot(normalize(-vViewPosition), normal)), 0., 1.), 4.);
      diffuseColor.a = mix(diffuseColor.a, .85, fr);
      #include <opaque_fragment>`);
  };
  return m;
}

// ───────────────────────── tekstur prosedural ─────────────────────────
function radialTex(stops) {
  const c = document.createElement('canvas'); c.width = c.height = 256;
  const x = c.getContext('2d'), g = x.createRadialGradient(128, 128, 0, 128, 128, 128);
  stops.forEach(([o, s]) => g.addColorStop(o, s)); x.fillStyle = g; x.fillRect(0, 0, 256, 256);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
let _mist;
function mistTexture() {
  if (_mist) return _mist;
  const c = document.createElement('canvas'); c.width = 256; c.height = 64;
  const x = c.getContext('2d'), g = x.createLinearGradient(0, 64, 0, 0);
  g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(0.25, 'rgba(255,255,255,.85)'); g.addColorStop(0.55, 'rgba(255,255,255,.35)'); g.addColorStop(1, 'rgba(255,255,255,0)');
  x.fillStyle = g; x.fillRect(0, 0, 256, 64);
  const r = mulberry(3); x.globalCompositeOperation = 'destination-out';
  for (let i = 0; i < 60; i++) { const gx = r() * 256, gy = r() * 40 + 10, rr = 6 + r() * 18; const gg = x.createRadialGradient(gx, gy, 0, gx, gy, rr); gg.addColorStop(0, 'rgba(0,0,0,.35)'); gg.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = gg; x.fillRect(gx - rr, gy - rr, rr * 2, rr * 2); }
  _mist = new THREE.CanvasTexture(c); _mist.colorSpace = THREE.SRGBColorSpace; _mist.wrapS = THREE.RepeatWrapping; _mist.repeat.set(6, 1); return _mist;
}
function blossomTexture() {
  const S = 512, c = document.createElement('canvas'); c.width = c.height = S;
  const x = c.getContext('2d'), r = mulberry(19);
  const cols = ['#4E3399', '#5E3FB4', '#6E4BC9', '#8559D8', '#9A6BE3', '#B183EE', '#C9A2F7'];
  for (let p = 0; p < 11; p++) {
    const cx = 80 + r() * (S - 160), cy = 80 + r() * (S - 160), rad = 70 + r() * 60;
    for (let i = 0; i < 150; i++) {
      const a = r() * Math.PI * 2, d = Math.sqrt(r()) * rad, fx = cx + Math.cos(a) * d, fy = cy + Math.sin(a) * d * 0.85;
      const s = 8 + r() * 8, shade = d / rad, col = cols[Math.min(cols.length - 1, Math.floor(r() * 3 + (1 - shade) * 4))];
      x.save(); x.translate(fx, fy); x.rotate(r() * 6.28);
      for (let k = 0; k < 5; k++) { x.rotate(Math.PI * 2 / 5); x.beginPath(); x.ellipse(0, -s * 0.55, s * 0.42, s * 0.62, 0, 0, 7); x.fillStyle = col; x.fill(); }
      x.beginPath(); x.arc(0, 0, s * 0.28, 0, 7); x.fillStyle = 'rgba(255,240,255,.75)'; x.fill();
      x.restore();
    }
  }
  x.globalCompositeOperation = 'destination-over';
  for (let i = 0; i < 40; i++) { const lx = r() * S, ly = r() * S; x.save(); x.translate(lx, ly); x.rotate(r() * 6.28); for (let k = 0; k < 7; k++) { x.beginPath(); x.ellipse(k * 6, 0, 4, 2, 0.6, 0, 7); x.fillStyle = '#5F7A3A'; x.fill(); } x.restore(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}

// ── matematika kecil ──
function smooth(a, b, v) { const t = Math.min(1, Math.max(0, (v - a) / (b - a))); return t * t * (3 - 2 * t); }
function lerp(a, b, t) { return a + (b - a) * t; }
function easeInOut(t) { return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
function mulberry(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

// mulai (di akhir modul supaya semua konstanta di atas sudah terdefinisi)
if (!host || !webglOK()) fallback();
else { try { init(); } catch (e) { fallback(e); } }
