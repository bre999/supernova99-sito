// Supernova99 — particelle che si trasformano (Three.js) + smooth scroll (Lenis)
import * as THREE from 'three';
import { MeshSurfaceSampler } from 'three/addons/math/MeshSurfaceSampler.js';
import Lenis from 'lenis';

const root = document.documentElement;
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const small = innerWidth < 760 || matchMedia('(pointer:coarse)').matches;

// ---------- smooth scroll ----------
let lenis = null;
if (!reduce) {
  lenis = new Lenis({ lerp: 0.085, wheelMultiplier: 0.9, anchors: { offset: -70 } });
  root.classList.add('lenis');
}

// ---------- renderer ----------
const canvas = document.getElementById('nova');
let renderer;
try { renderer = new THREE.WebGLRenderer({ canvas, antialias: false, alpha: true, powerPreference: 'high-performance' }); }
catch (e) { root.classList.add('no3d'); }

if (renderer) {
// no graphics acceleration (software renderer): start light so the page stays responsive
let soft = false;
try { const gl = renderer.getContext(), ext = gl.getExtension('WEBGL_debug_renderer_info'); soft = /swiftshader|llvmpipe|software|basic render/i.test(String(ext ? gl.getParameter(ext.UNMASKED_RENDERER_WEBGL) : '')); } catch (e) {}
const DPR = soft ? 0.75 : Math.min(devicePixelRatio, small ? 1.5 : 1.75);
renderer.setPixelRatio(DPR);
renderer.setSize(innerWidth, innerHeight, false);
renderer.setClearColor(0x000000, 0);
renderer.debug.checkShaderErrors = false; // avoids a blocking wait on the shader compiler at start

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(45, innerWidth / innerHeight, 0.1, 400);
camera.position.set(0, 0, 22);

const N = soft ? 16000 : small ? 24000 : 64000;
const R = Math.random;
const gauss = () => (R() + R() + R() + R() - 2) / 2;

// ---------- shapes (each: Float32Array N*3, radius ~6) ----------
function starPts(Rr, ratio, rev) {
  const p = [];
  for (let k = 0; k < 16; k++) { const a = Math.PI / 2 - k * Math.PI / 8, r = k % 2 ? Rr * ratio : Rr; p.push(new THREE.Vector2(Math.cos(a) * r, Math.sin(a) * r)); }
  return rev ? p.reverse() : p;
}
function shapeStar() {
  const sh = new THREE.Shape(starPts(6.4, 0.38)); sh.holes.push(new THREE.Path(starPts(2.5, 0.42, true)));
  const g = new THREE.ExtrudeGeometry(sh, { depth: 1.1, bevelEnabled: true, bevelThickness: 0.35, bevelSize: 0.25, bevelSegments: 3, curveSegments: 1 });
  g.center();
  const s = new MeshSurfaceSampler(new THREE.Mesh(g)).build();
  const out = new Float32Array(N * 3), v = new THREE.Vector3();
  for (let i = 0; i < N; i++) {
    if (i % 7 === 0) { v.randomDirection().multiplyScalar(Math.pow(R(), 0.6) * 1.35); } // hot core
    else if (i % 11 === 0) { const a = R() * Math.PI * 2, r = 8.6 + gauss() * 0.12; v.set(Math.cos(a) * r, Math.sin(a) * r, gauss() * 0.08); } // thin orbit ring
    else s.sample(v);
    out.set([v.x, v.y, v.z], i * 3);
  }
  return out;
}
function shapeGalaxy() {
  const out = new Float32Array(N * 3), v = new THREE.Vector3(), e = new THREE.Euler(1.05, 0, 0.35);
  for (let i = 0; i < N; i++) {
    const arm = i % 3, r = Math.pow(R(), 0.65) * 10;
    const a = arm * Math.PI * 2 / 3 + r * 0.62 + gauss() * 0.32 / (r * 0.12 + 0.35);
    v.set(Math.cos(a) * r, gauss() * 0.45 * (1 - r / 11), Math.sin(a) * r);
    if (r < 1.2) v.multiplyScalar(0.9);
    v.applyEuler(e); out.set([v.x, v.y, v.z], i * 3);
  }
  return out;
}
function shapeCube() {
  const out = new Float32Array(N * 3), v = new THREE.Vector3(), e = new THREE.Euler(0.62, 0.78, 0), h = 4.3, L = [-h, -h / 3, h / 3, h];
  for (let i = 0; i < N; i++) {
    if (R() < 0.12) { v.set((R() - 0.5) * 2 * h, (R() - 0.5) * 2 * h, (R() - 0.5) * 2 * h).multiplyScalar(0.92); }
    else {
      const ax = Math.floor(R() * 3), sign = R() < 0.5 ? -h : h, along = (R() - 0.5) * 2 * h, line = L[Math.floor(R() * 4)];
      const c = [0, 0, 0]; c[ax] = sign; const o1 = (ax + 1) % 3, o2 = (ax + 2) % 3;
      if (R() < 0.5) { c[o1] = along; c[o2] = line; } else { c[o1] = line; c[o2] = along; }
      v.set(c[0] + gauss() * 0.04, c[1] + gauss() * 0.04, c[2] + gauss() * 0.04);
    }
    v.applyEuler(e); out.set([v.x, v.y, v.z], i * 3);
  }
  return out;
}
function shapeHelix() {
  const V = THREE.Vector3, H = 14.5, rad = 3.0, turns = 2.25, n = 500, polys = [];
  const at = (t, ph, r = rad) => { const a = t * turns * Math.PI * 2 + ph; return new V(Math.cos(a) * r, (t - 0.5) * H, Math.sin(a) * r); };
  // two backbones, each a ribbon of 3 parallel strands
  [0, Math.PI].forEach((ph) => [-0.14, 0, 0.14].forEach((dy) => { const pl = []; for (let i = 0; i <= n; i++) { const v = at(i / n, ph); v.y += dy; pl.push(v); } polys.push(pl); }));
  // evenly spaced base pairs with a gap in the middle, plus node rings at the ends
  const rungs = 22;
  for (let k = 0; k < rungs; k++) {
    const t = (k + 0.5) / rungs, a = at(t, 0), b = at(t, Math.PI), m1 = a.clone().lerp(b, 0.46), m2 = a.clone().lerp(b, 0.54);
    polys.push([a.clone(), m1], [m2, b.clone()]);
    [a, b].forEach((c) => { const ring = []; for (let j = 0; j <= 16; j++) { const q = j / 16 * Math.PI * 2; ring.push(c.clone().add(new V(Math.cos(q) * 0.2, Math.sin(q) * 0.2, 0))); } polys.push(ring); });
  }
  const out = sample3D(polys, 0.018), m = new THREE.Matrix4().makeRotationZ(-0.22), v = new V();
  for (let i = 0; i < N; i++) { v.fromArray(out, i * 3).applyMatrix4(m); v.toArray(out, i * 3); }
  return out;
}
function shapeWindow() {
  const V2 = THREE.Vector2, polys = [];
  const rect = (x0, y0, x1, y1, r = 0) => { const p = []; if (!r) { p.push(new V2(x0, y0), new V2(x1, y0), new V2(x1, y1), new V2(x0, y1), new V2(x0, y0)); return p; }
    const c = (cx, cy, a0) => { for (let k = 0; k <= 8; k++) { const a = a0 + k / 8 * Math.PI / 2; p.push(new V2(cx + Math.cos(a) * r, cy + Math.sin(a) * r)); } };
    c(x1 - r, y1 - r, 0); c(x0 + r, y1 - r, Math.PI / 2); c(x0 + r, y0 + r, Math.PI); c(x1 - r, y0 + r, Math.PI * 1.5); p.push(p[0].clone()); return p; };
  const W = 5.6, H = 3.9;
  polys.push(rect(-W, -H, W, H, 0.45));                       // frame
  polys.push([new V2(-W, H - 1.0), new V2(W, H - 1.0)]);     // top bar
  [0, 1, 2].forEach((k) => polys.push(circ(0.17, 24, 0, Math.PI * 2, -W + 0.65 + k * 0.55, H - 0.5)));
  polys.push(rect(-W + 2.6, H - 0.72, W - 1.2, H - 0.28, 0.2));  // address bar
  polys.push(rect(-W + 0.6, 0.2, 0.6, H - 1.5, 0.2));           // hero block
  [0, 1, 2].forEach((k) => polys.push([new V2(1.2, H - 1.8 - k * 0.6), new V2(W - 0.6 - k * 0.8, H - 1.8 - k * 0.6)])); // text lines
  [0, 1, 2].forEach((k) => { const x0 = -W + 0.6 + k * 3.55; polys.push(rect(x0, -H + 0.6, x0 + 3.15, -0.5, 0.2)); polys.push([new V2(x0 + 0.4, -1.2), new V2(x0 + 2.4, -1.2)]); });
  const front = lineArt(polys, 0.5, { side: 0.06 });
  // second window behind, offset: gives depth when it sways
  const back = lineArt([rect(-W * 0.8, -H * 0.8, W * 0.8, H * 0.8, 0.4), [new V2(-W * 0.8, H * 0.8 - 0.8), new V2(W * 0.8, H * 0.8 - 0.8)]], 0.3, { side: 0 });
  const out = new Float32Array(N * 3);
  for (let i = 0; i < N; i++) {
    if (i % 5 === 0) { out[i * 3] = back[i * 3] + 2.2; out[i * 3 + 1] = back[i * 3 + 1] + 1.8; out[i * 3 + 2] = back[i * 3 + 2] - 3.2; }
    else { out[i * 3] = front[i * 3] - 0.4; out[i * 3 + 1] = front[i * 3 + 1] - 0.3; out[i * 3 + 2] = front[i * 3 + 2]; }
  }
  return out;
}
function shapeGlobe() {
  const out = new Float32Array(N * 3), v = new THREE.Vector3(), rad = 5.4, e = new THREE.Euler(0.35, 0, 0.2);
  for (let i = 0; i < N; i++) {
    const q = R();
    if (q < 0.42) { const lat = (Math.floor(R() * 9) - 4) / 5 * (Math.PI / 2) * 0.95, lon = R() * Math.PI * 2; v.set(Math.cos(lat) * Math.cos(lon), Math.sin(lat), Math.cos(lat) * Math.sin(lon)).multiplyScalar(rad); }
    else if (q < 0.78) { const lon = Math.floor(R() * 14) / 14 * Math.PI * 2, lat = (R() - 0.5) * Math.PI; v.set(Math.cos(lat) * Math.cos(lon), Math.sin(lat), Math.cos(lat) * Math.sin(lon)).multiplyScalar(rad); }
    else { v.randomDirection().multiplyScalar(rad * (0.98 + R() * 0.04)); if (R() < 0.3) v.multiplyScalar(1.25 + R() * 0.4); }
    v.applyEuler(e); out.set([v.x, v.y, v.z], i * 3);
  }
  return out;
}
function shapeText(txt, sc = 8.2, fs = 300) {
  const c = document.createElement('canvas'); c.width = 640; c.height = 320;
  const x = c.getContext('2d'); x.fillStyle = '#fff'; x.textAlign = 'center'; x.textBaseline = 'middle';
  x.font = `700 ${fs}px 'Space Grotesk', system-ui, sans-serif`; x.fillText(txt, 320, 172);
  const d = x.getImageData(0, 0, 640, 320).data, px = [];
  for (let y = 0; y < 320; y += 2) for (let xx = 0; xx < 640; xx += 2) if (d[(y * 640 + xx) * 4 + 3] > 128) px.push(xx, y);
  const out = new Float32Array(N * 3), n = px.length / 2;
  for (let i = 0; i < N; i++) {
    const k = Math.floor(R() * n);
    out.set([(px[k * 2] - 320 + R() * 2) / 320 * sc, -(px[k * 2 + 1] - 160 + R() * 2) / 320 * sc, gauss() * 0.7], i * 3);
  }
  return out;
}

function sampleGeo(g, n, out, off, m) {
  const s = new MeshSurfaceSampler(new THREE.Mesh(g)).build(), v = new THREE.Vector3();
  for (let i = 0; i < n; i++) { s.sample(v); if (m) v.applyMatrix4(m); out.set([v.x, v.y, v.z], (off + i) * 3); }
}
// ---- line-art helpers: sample along polylines, front/back layers ----
function lineSampler(polys) {
  const segs = []; let tot = 0;
  polys.forEach((pl) => { for (let i = 0; i < pl.length - 1; i++) { const a = pl[i], b = pl[i + 1], l = a.distanceTo(b); if (l > 0) { segs.push([a, b, tot, l]); tot += l; } } });
  return () => { let r = R() * tot, lo = 0, hi = segs.length - 1; while (lo < hi) { const mid = (lo + hi) >> 1; if (segs[mid][2] + segs[mid][3] < r) lo = mid + 1; else hi = mid; } const [a, b, st, l] = segs[lo]; return a.clone().lerp(b, (r - st) / l); };
}
const circ = (r, n = 160, a0 = 0, a1 = Math.PI * 2, cx = 0, cy = 0) => { const p = []; for (let i = 0; i <= n; i++) { const a = a0 + (a1 - a0) * i / n; p.push(new THREE.Vector2(cx + Math.cos(a) * r, cy + Math.sin(a) * r)); } return p; };
function lineArt(polys, depth, opt = {}) {
  const out = new Float32Array(N * 3), smp = lineSampler(polys), fill = opt.fill || 0, side = opt.side ?? 0.1, m = opt.m, v = new THREE.Vector3();
  const fillS = opt.fillShape ? new MeshSurfaceSampler(new THREE.Mesh(new THREE.ShapeGeometry(opt.fillShape, 24))).build() : null;
  for (let i = 0; i < N; i++) {
    const q = R();
    if (fillS && q < fill) { fillS.sample(v); v.z = (R() - 0.5) * depth * 0.6; }
    else { const p2 = smp(); const z = q < fill + side ? (R() - 0.5) * depth : (R() < 0.5 ? -depth / 2 : depth / 2); v.set(p2.x + gauss() * 0.025, p2.y + gauss() * 0.025, z + gauss() * 0.02); }
    if (m) v.applyMatrix4(m); out.set([v.x, v.y, v.z], i * 3);
  }
  return out;
}
const shapePolys = (sh, n = 300) => [sh.getSpacedPoints(n), ...sh.holes.map((h) => h.getSpacedPoints(Math.round(n / 2)))].map((pl) => { pl.push(pl[0].clone()); return pl; });

function shapeLens() {
  const cx = -1.0, cy = 1.0, ro = 3.0, ri = 2.35;
  const a = Math.PI * 1.75, hw = 0.48, L = 3.6;
  const dx = Math.cos(a), dy = Math.sin(a), nx = -dy, ny = dx, sx = cx + dx * ro, sy = cy + dy * ro;
  const handle = [[sx + nx * hw, sy + ny * hw], [sx + dx * L + nx * hw, sy + dy * L + ny * hw], [sx + dx * L - nx * hw, sy + dy * L - ny * hw], [sx - nx * hw, sy - ny * hw]].map(([x, y]) => new THREE.Vector2(x, y));
  handle.push(handle[0].clone());
  const glint = circ(1.55, 50, Math.PI * 0.6, Math.PI * 0.95, cx, cy);
  const fill = new THREE.Shape(circ(ro, 80, 0, Math.PI * 2, cx, cy)); fill.holes.push(new THREE.Path(circ(ri, 80, 0, Math.PI * 2, cx, cy).reverse()));
  return lineArt([circ(ro, 220, 0, Math.PI * 2, cx, cy), circ(ri, 200, 0, Math.PI * 2, cx, cy), handle, glint], 0.7, { fill: 0.14, fillShape: fill, side: 0.08 });
}
function shapeGear() {
  const sh = new THREE.Shape(), T = 10;
  for (let k = 0; k <= T * 4; k++) { const a = k / (T * 4) * Math.PI * 2 + 0.08, r = (k % 4 === 1 || k % 4 === 2) ? 5.2 : 4.15; const px = Math.cos(a) * r, py = Math.sin(a) * r; k ? sh.lineTo(px, py) : sh.moveTo(px, py); }
  const h = new THREE.Path(); h.absarc(0, 0, 1.75, 0, Math.PI * 2, true); sh.holes.push(h);
  return lineArt([...shapePolys(sh, 500), circ(3.1, 160)], 1.0, { fill: 0.12, fillShape: sh, side: 0.12 });
}
function shapeCode() {
  const c = document.createElement('canvas'); c.width = 640; c.height = 320;
  const x = c.getContext('2d'); x.fillStyle = '#fff'; x.textAlign = 'center'; x.textBaseline = 'middle';
  x.font = "600 230px 'Space Grotesk', system-ui, sans-serif"; x.fillText('</>', 320, 168);
  const d = x.getImageData(0, 0, 640, 320).data, A = (xx, y) => d[(y * 640 + xx) * 4 + 3] > 128, edge = [], body = [];
  for (let y = 1; y < 319; y++) for (let xx = 1; xx < 639; xx++) if (A(xx, y)) { (A(xx - 1, y) && A(xx + 1, y) && A(xx, y - 1) && A(xx, y + 1) ? body : edge).push(xx, y); }
  const out = new Float32Array(N * 3), sc = 10 / 320;
  for (let i = 0; i < N; i++) {
    const useE = R() < 0.86, arr = useE ? edge : body, k = Math.floor(R() * arr.length / 2);
    const z = useE ? (R() < 0.5 ? -0.35 : 0.35) : (R() - 0.5) * 0.4;
    out.set([(arr[k * 2] - 320 + R()) * sc, -(arr[k * 2 + 1] - 168 + R()) * sc, z], i * 3);
  }
  return out;
}
function shapeKnot() { const out = new Float32Array(N * 3); sampleGeo(new THREE.TorusKnotGeometry(3.3, 0.3, 360, 12, 2, 3), N, out, 0); return out; }
function sparkShape(r, ox = 0, oy = 0) { const s = new THREE.Shape(), k = 0.14; s.moveTo(ox, oy + r); s.quadraticCurveTo(ox + r * k, oy + r * k, ox + r, oy); s.quadraticCurveTo(ox + r * k, oy - r * k, ox, oy - r); s.quadraticCurveTo(ox - r * k, oy - r * k, ox - r, oy); s.quadraticCurveTo(ox - r * k, oy + r * k, ox, oy + r); return s; }
function shapeSpark() {
  const a = sparkShape(5.4, -0.9, -0.7), b = sparkShape(1.9, 3.8, 3.6), c = sparkShape(1.0, 4.3, -2.6);
  const fill = new THREE.Shape(); // fill sampler on the big one only
  return lineArt([...shapePolys(a, 400), ...shapePolys(b, 200), ...shapePolys(c, 120)], 0.8, { fill: 0.12, fillShape: a, side: 0.1 });
}
function shapeBuoy() {
  const ro = 4.3, ri = 2.55, polys = [circ(ro, 240), circ(ri, 200)];
  for (let k = 0; k < 4; k++) { const a = k * Math.PI / 2 + Math.PI / 4; [-0.2, 0.2].forEach((da) => polys.push([new THREE.Vector2(Math.cos(a + da) * ri, Math.sin(a + da) * ri), new THREE.Vector2(Math.cos(a + da * 0.62) * ro, Math.sin(a + da * 0.62) * ro)])); }
  const fill = new THREE.Shape(circ(ro, 80)); fill.holes.push(new THREE.Path(circ(ri, 80).reverse()));
  return lineArt(polys, 1.1, { fill: 0.1, fillShape: fill, side: 0.1, m: new THREE.Matrix4().makeRotationX(0.25) });
}
function sample3D(polys, jitter = 0.025) {
  const smp = lineSampler(polys), out = new Float32Array(N * 3);
  for (let i = 0; i < N; i++) { const v = smp(); out.set([v.x + gauss() * jitter, v.y + gauss() * jitter, v.z + gauss() * jitter], i * 3); }
  return out;
}
function shapeGizmo() {
  const V = (x, y, z) => new THREE.Vector3(x, y, z), polys = [], L = 5.4, hw = 0.38, cone = 1.1;
  const rot = new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(0.45, -0.75, 0));
  const axes = [V(1, 0, 0), V(0, 1, 0), V(0, 0, 1)];
  axes.forEach((d, i) => {
    const u = axes[(i + 1) % 3], w = axes[(i + 2) % 3];
    // shaft as 4 parallel lines
    [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach(([a, b]) => { const o = u.clone().multiplyScalar(a * 0.09).add(w.clone().multiplyScalar(b * 0.09)); polys.push([o.clone(), o.clone().add(d.clone().multiplyScalar(L - cone))]); });
    // cone: base circle + 10 generatrices
    const base = d.clone().multiplyScalar(L - cone), tip = d.clone().multiplyScalar(L), circle = [];
    for (let k = 0; k <= 40; k++) { const a = k / 40 * Math.PI * 2; circle.push(base.clone().add(u.clone().multiplyScalar(Math.cos(a) * hw)).add(w.clone().multiplyScalar(Math.sin(a) * hw))); }
    polys.push(circle);
    for (let k = 0; k < 10; k++) { const a = k / 10 * Math.PI * 2; polys.push([base.clone().add(u.clone().multiplyScalar(Math.cos(a) * hw)).add(w.clone().multiplyScalar(Math.sin(a) * hw)), tip.clone()]); }
    // rotation ring in the plane orthogonal to this axis
    const ring = [], r = 3.6;
    for (let k = 0; k <= 200; k++) { const a = k / 200 * Math.PI * 2; ring.push(u.clone().multiplyScalar(Math.cos(a) * r).add(w.clone().multiplyScalar(Math.sin(a) * r))); }
    polys.push(ring);
  });
  // centre node
  const node = []; for (let k = 0; k <= 30; k++) { const a = k / 30 * Math.PI * 2; node.push(V(Math.cos(a) * 0.45, Math.sin(a) * 0.45, 0)); }
  polys.push(node);
  polys.forEach((pl) => pl.forEach((v) => v.applyMatrix4(rot).add(V(-0.6, -0.9, 0))));
  return sample3D(polys);
}
function shapeInfinity() {
  const a = 5.9, n = 600, mid = [], outer = [], inner = [], V3 = THREE.Vector3;
  const P = (t) => { const s = Math.sin(t), c = Math.cos(t), d = 1 + s * s; return new V3(a * c / d, a * s * c / d, Math.sin(2 * t) * 0.0 + Math.sin(t) * 0.9); };
  for (let i = 0; i <= n; i++) {
    const t = i / n * Math.PI * 2, p0 = P(t), p1 = P(t + 0.001), tan = p1.clone().sub(p0).normalize(), nor = new V3(-tan.y, tan.x, 0).normalize();
    mid.push(p0); outer.push(p0.clone().add(nor.clone().multiplyScalar(0.55))); inner.push(p0.clone().add(nor.clone().multiplyScalar(-0.55)));
  }
  const ribs = []; for (let i = 0; i < n; i += 15) ribs.push([outer[i].clone(), inner[i].clone()]);
  return sample3D([outer, inner, outer.map((v) => v.clone().add(new V3(0, 0, 0.35))), inner.map((v) => v.clone().add(new V3(0, 0, 0.35))), ...ribs]);
}
// Only the opening star is built before the first frame. The other 11 shapes are built
// one per idle slice (see below), so the page stays responsive while it loads.
const shapeFns = [shapeStar, shapeGalaxy, shapeCube, shapeHelix, shapeGlobe, () => shapeText('99'),
  shapeLens, shapeWindow, shapeCode, shapeGizmo, shapeSpark, shapeInfinity];
const geo = new THREE.BufferGeometry();
geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(N * 3), 3));
// all shapes packed in one float texture: 7 section shapes + 6 service shapes
const TW = 2048, ROWS = Math.ceil(N / TW), NS = 12;
const texData = new Float32Array(TW * ROWS * NS * 4);
function putShape(si, arr) { for (let i = 0; i < N; i++) { const o = (si * ROWS * TW + i) * 4; texData[o] = arr[i * 3]; texData[o + 1] = arr[i * 3 + 1]; texData[o + 2] = arr[i * 3 + 2]; } }
const shapeTex = new THREE.DataTexture(texData, TW, ROWS * NS, THREE.RGBAFormat, THREE.FloatType);
shapeTex.minFilter = shapeTex.magFilter = THREE.NearestFilter;
{ const star = shapeFns[0](); for (let si = 0; si < NS; si++) putShape(si, star); } // every slot starts as the star
const idx = new Float32Array(N); for (let i = 0; i < N; i++) idx[i] = i;
geo.setAttribute('aIdx', new THREE.BufferAttribute(idx, 1));
shapeTex.needsUpdate = true;
const rnd = new Float32Array(N * 4); for (let i = 0; i < N * 4; i++) rnd[i] = R();
geo.setAttribute('aR', new THREE.BufferAttribute(rnd, 4));
geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 60);
// build the remaining shapes in the order the page shows them, one per idle slice
{
  const idle = window.requestIdleCallback ? (f) => requestIdleCallback(f, { timeout: 500 }) : (f) => setTimeout(f, 40);
  const queue = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11];
  let fontOk = !document.fonts, stale = false, done = false;
  const redoText = () => { putShape(5, shapeFns[5]()); putShape(8, shapeFns[8]()); shapeTex.needsUpdate = true; };
  const next = () => {
    const si = queue.shift();
    if (si === undefined) { done = true; if (stale && fontOk) redoText(); if (reduce) requestAnimationFrame(loop); return; }
    if ((si === 5 || si === 8) && !fontOk) stale = true; // drawn with a fallback font: redo when the brand font is ready
    putShape(si, shapeFns[si]()); shapeTex.needsUpdate = true;
    idle(next);
  };
  idle(next);
  if (document.fonts) document.fonts.load("700 100px 'Space Grotesk'").then(() => { fontOk = true; if (done && stale) redoText(); }).catch(() => {});
}

const U = {
  uTime: { value: 0 }, uMorph: { value: 0 }, uPx: { value: DPR }, uSize: { value: soft ? 3.8 : small ? 2.4 : 2.1 },
  uMouse: { value: new THREE.Vector2(9, 9) }, uMouseStr: { value: 0 }, uPulseT: { value: -100 }, uIntro: { value: 0 },
  uFocus: { value: 22 }, uAlpha: { value: 1 }, uAspect: { value: innerWidth / innerHeight }, uVel: { value: 0 }, uHover: { value: 0 }, uHA: { value: 0 }, uHB: { value: 0 }, uShapes: { value: shapeTex }, uRows: { value: ROWS }, uHT: { value: 1 }, uHM: { value: 0 },
};

const mat = new THREE.ShaderMaterial({
  uniforms: U, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  vertexShader: `
uniform float uTime, uMorph, uPx, uSize, uMouseStr, uPulseT, uIntro, uFocus, uAlpha, uAspect, uVel, uHover, uHA, uHB, uHT, uHM;
uniform vec2 uMouse;
uniform sampler2D uShapes; uniform float uRows; attribute float aIdx; attribute vec4 aR;
vec3 S(float si){ int i = int(aIdx + 0.5); return texelFetch(uShapes, ivec2(i % 2048, i / 2048 + int(si + 0.5) * int(uRows + 0.5)), 0).xyz; }
varying vec3 vC; varying float vA;
vec3 mod289(vec3 x){return x-floor(x*(1.0/289.0))*289.0;}
vec4 mod289(vec4 x){return x-floor(x*(1.0/289.0))*289.0;}
vec4 permute(vec4 x){return mod289(((x*34.0)+10.0)*x);}
vec4 taylorInvSqrt(vec4 r){return 1.79284291400159-0.85373472095314*r;}
float snoise(vec3 v){
 const vec2 C=vec2(1.0/6.0,1.0/3.0); const vec4 D=vec4(0.0,0.5,1.0,2.0);
 vec3 i=floor(v+dot(v,C.yyy)); vec3 x0=v-i+dot(i,C.xxx);
 vec3 g=step(x0.yzx,x0.xyz); vec3 l=1.0-g; vec3 i1=min(g.xyz,l.zxy); vec3 i2=max(g.xyz,l.zxy);
 vec3 x1=x0-i1+C.xxx; vec3 x2=x0-i2+C.yyy; vec3 x3=x0-D.yyy; i=mod289(i);
 vec4 p=permute(permute(permute(i.z+vec4(0.0,i1.z,i2.z,1.0))+i.y+vec4(0.0,i1.y,i2.y,1.0))+i.x+vec4(0.0,i1.x,i2.x,1.0));
 float n_=0.142857142857; vec3 ns=n_*D.wyz-D.xzx;
 vec4 j=p-49.0*floor(p*ns.z*ns.z); vec4 x_=floor(j*ns.z); vec4 y_=floor(j-7.0*x_);
 vec4 x=x_*ns.x+ns.yyyy; vec4 y=y_*ns.x+ns.yyyy; vec4 h=1.0-abs(x)-abs(y);
 vec4 b0=vec4(x.xy,y.xy); vec4 b1=vec4(x.zw,y.zw); vec4 s0=floor(b0)*2.0+1.0; vec4 s1=floor(b1)*2.0+1.0; vec4 sh=-step(h,vec4(0.0));
 vec4 a0=b0.xzyw+s0.xzyw*sh.xxyy; vec4 a1=b1.xzyw+s1.xzyw*sh.zzww;
 vec3 p0=vec3(a0.xy,h.x); vec3 p1=vec3(a0.zw,h.y); vec3 p2=vec3(a1.xy,h.z); vec3 p3=vec3(a1.zw,h.w);
 vec4 norm=taylorInvSqrt(vec4(dot(p0,p0),dot(p1,p1),dot(p2,p2),dot(p3,p3))); p0*=norm.x;p1*=norm.y;p2*=norm.z;p3*=norm.w;
 vec4 m=max(0.5-vec4(dot(x0,x0),dot(x1,x1),dot(x2,x2),dot(x3,x3)),0.0); m=m*m;
 return 105.0*dot(m*m,vec4(dot(p0,x0),dot(p1,x1),dot(p2,x2),dot(p3,x3)));
}
vec3 pal(float i, vec3 p, vec4 r){
  vec3 orange = vec3(1.0, 0.42, 0.21), gold = vec3(1.0, 0.73, 0.03), coral = vec3(0.90, 0.22, 0.27), hot = vec3(1.0, 0.93, 0.80);
  vec3 c = mix(orange, gold, smoothstep(0.25, 0.95, r.z));
  if (i < 0.5) { c = mix(c, gold, 0.3); c = mix(c, coral, smoothstep(0.85, 1.0, r.w) * 0.7); c = mix(c, hot, step(0.9, r.y) * 0.6); }
  else if (i < 1.5) { float rr = length(p); c = mix(hot, mix(gold, coral, smoothstep(3.0, 9.0, rr)), smoothstep(0.0, 2.5, rr)); }
  else if (i < 2.5) { c = mix(orange, gold, smoothstep(-5.0, 5.0, p.y + p.x * 0.5)); c = mix(c, hot, step(0.9, r.y) * 0.6); }
  else if (i < 3.5) { c = mix(coral, gold, smoothstep(-6.0, 6.0, p.y)); }
  else if (i < 4.5) { c = mix(gold, orange, smoothstep(0.3, 1.0, r.z)); c = mix(c, hot, step(0.94, r.y) * 0.8); }
  else { c = mix(coral, gold, smoothstep(-6.0, 6.0, p.x)); c = mix(c, orange, 0.25); }
  return c;
}
vec3 hv(float i){ return S(6.0 + i); }
vec3 shp(float i){ return S(i); }
void main(){
  float m = clamp(uMorph, 0.0, 5.0);
  float i0 = floor(m); float f = m - i0;
  float d = aR.x * 0.4;
  float ft = smoothstep(d, d + 0.6, f);
  vec3 p = mix(shp(i0), shp(min(i0 + 1.0, 5.0)), ft);
  float hd = aR.y * 0.35; float hm = smoothstep(hd, hd + 0.65, uHM);
  float hz = aR.z * 0.35; float ht = smoothstep(hz, hz + 0.65, uHT);
  p = mix(p, mix(hv(uHA), hv(uHB), ht), hm);
  float tw = max(sin(3.14159 * ft), max(sin(3.14159 * hm), sin(3.14159 * ht) * hm) * 0.75);
  vec3 q = p * 0.16 + vec3(0.0, 0.0, uTime * 0.12 + aR.y * 0.4);
  vec3 n = vec3(snoise(q), snoise(q + vec3(31.4, 0.0, 0.0)), snoise(q + vec3(0.0, 47.2, 0.0)));
  float calm = 1.0 - hm * 0.95;
  p += n * ((0.07 + uVel * (0.6 + aR.y)) * calm + tw * (2.2 + aR.y * 2.6) + uHover * 0.35 * (1.0 - uHM));
  // intro: particles rush in from a far shell
  float it = clamp(uIntro * 1.5 - aR.x * 0.5, 0.0, 1.0); it = 1.0 - pow(1.0 - it, 3.0);
  vec3 far = normalize(vec3(aR.y - 0.5, aR.z - 0.5, aR.w - 0.5) + 0.001) * (26.0 + aR.z * 40.0);
  p = mix(far, p, it);
  // click pulse
  float pt = uTime - uPulseT; float r = length(p);
  float wave = exp(-pow((r - pt * 16.0) * 0.45, 2.0)) * step(0.0, pt) * exp(-pt * 0.8);
  p += normalize(p + 0.0001) * wave * 1.8;
  vec4 mv = modelViewMatrix * vec4(p, 1.0);
  vec4 cp = projectionMatrix * mv; vec2 ndc = cp.xy / cp.w;
  vec2 dd = ndc - uMouse; dd.x *= uAspect;
  float fm = exp(-dot(dd, dd) * 22.0) * uMouseStr * (1.0 - uHM * 0.85);
  mv.xy += normalize(dd + 1e-5) * fm * 1.9;
  gl_Position = projectionMatrix * mv;
  float depth = -mv.z; float blur = abs(depth - uFocus);
  gl_PointSize = uSize * (0.55 + aR.w * 0.9) * uPx * (1.0 + blur * 0.16) * (22.0 / depth);
  vA = uAlpha * 1.35 * (0.35 + 0.65 * aR.y) / (1.0 + blur * blur * 0.035) * (0.25 + 0.75 * it);
  vec3 hot = vec3(1.0, 0.93, 0.80);
  vC = mix(pal(i0, shp(i0), aR), pal(min(i0 + 1.0, 5.0), shp(min(i0 + 1.0, 5.0)), aR), ft);
  float core = (i0 < 0.5 && ft < 0.5) ? smoothstep(2.2, 0.0, length(S(0.0))) : 0.0;
  vC = mix(vC, hot, clamp(core * 0.9 + wave * 0.7 + fm * 0.8 + tw * 0.15, 0.0, 1.0));
  vA *= 1.0 + core * 0.8 + tw * 0.35 + uHover * 0.5;
}`,
  fragmentShader: `varying vec3 vC; varying float vA;
void main(){ vec2 d = gl_PointCoord - 0.5; float r = length(d); if (r > 0.5) discard; float a = pow(smoothstep(0.5, 0.0, r), 1.7) * vA; gl_FragColor = vec4(vC * a, a); }`,
});
const pts = new THREE.Points(geo, mat);
const group = new THREE.Group(); group.add(pts); scene.add(group);

// background dust
{
  const n = small ? 1200 : 3000, p = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) p.set([(R() - 0.5) * 120, (R() - 0.5) * 80, -20 - R() * 80], i * 3);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3));
  const dust = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xffd6b0, size: small ? 0.22 : 0.18, transparent: true, opacity: 0.45, depthWrite: false, blending: THREE.AdditiveBlending }));
  dust.name = 'dust'; scene.add(dust);
}
const dust = scene.getObjectByName('dust');

// ---------- section choreography ----------
const secs = [...document.querySelectorAll('[data-shape]')];
let centers = [];
function measure() {
  const y0 = scrollY;
  centers = secs.map((s) => { const r = s.getBoundingClientRect(); return { c: r.top + y0 + r.height / 2, shape: +s.dataset.shape, side: +(s.dataset.side || 0), dim: +(s.dataset.dim || 1), y: +(s.dataset.y || 0) }; });
}
measure(); addEventListener('load', measure); new ResizeObserver(measure).observe(document.body);
const st = { morph: 0, side: 0, dim: 1, y: 0 };
const SPIN = [0, 0.35, 1, 1, 1, 0]; let rotAcc = 0;
function target() {
  const y = scrollY + innerHeight / 2;
  if (!centers.length) return st;
  if (y <= centers[0].c) return { morph: centers[0].shape, side: centers[0].side, dim: centers[0].dim, y: centers[0].y };
  for (let i = 0; i < centers.length - 1; i++) {
    const a = centers[i], b = centers[i + 1];
    if (y <= b.c) {
      let t = (y - a.c) / (b.c - a.c); t = THREE.MathUtils.smoothstep(t, 0.2, 0.8);
      return { morph: a.shape + (b.shape - a.shape) * t, side: a.side + (b.side - a.side) * t, dim: a.dim + (b.dim - a.dim) * t, y: a.y + (b.y - a.y) * t };
    }
  }
  const l = centers[centers.length - 1]; return { morph: l.shape, side: l.side, dim: l.dim, y: l.y + (y - l.c) / (innerHeight / 2) };
}

// ---------- input ----------
const mouse = new THREE.Vector2(9, 9), mS = new THREE.Vector2(), par = new THREE.Vector2();
let mouseOn = 0;
addEventListener('pointermove', (e) => { mouse.set(e.clientX / innerWidth * 2 - 1, -(e.clientY / innerHeight * 2 - 1)); mouseOn = e.pointerType === 'mouse' ? 1 : 0.6; }, { passive: true });
addEventListener('pointerleave', () => { mouseOn = 0; });
addEventListener('nova:burst', () => { U.uPulseT.value = U.uTime.value; });
let rowT = -1, hsMix = 0, pend = -1; addEventListener('nova:row', (e) => { rowT = e.detail; });
let hoverT = 0; addEventListener('nova:hover', (e) => { hoverT = e.detail ? 1 : 0; });
let lastSY = scrollY, velS = 0;

let lastW = innerWidth, lastH = innerHeight;
addEventListener('resize', () => {
  if (small && innerWidth === lastW && Math.abs(innerHeight - lastH) < 160) return;
  lastW = innerWidth; lastH = innerHeight;
  camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); U.uAspect.value = camera.aspect;
  renderer.setSize(innerWidth, innerHeight, false); measure();
});

// ---------- loop ----------
const clock = new THREE.Clock();
let running = true, fpsN = 0, fpsT = 0, q = soft ? 2 : 0;
document.addEventListener('visibilitychange', () => { running = !document.hidden; if (running) { clock.getDelta(); requestAnimationFrame(loop); } });
const halfH = () => camera.position.z * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2));

function loop(now) {
  if (!running) return;
  if (lenis) lenis.raf(now);
  const dt = Math.min(clock.getDelta(), 0.05);
  const t = (U.uTime.value += dt);
  const k = (b) => 1 - Math.pow(b, dt * 60);

  U.uIntro.value = Math.min(1, U.uIntro.value + dt / 2.4);
  if (U.uIntro.value > 0.35 && !root.classList.contains('bang')) root.classList.add('bang');

  const tg = target();
  st.morph += (tg.morph - st.morph) * k(0.93);
  st.side += (tg.side - st.side) * k(0.94);
  st.dim += (tg.dim - st.dim) * k(0.94);
  st.y += (tg.y - st.y) * k(0.94);
  U.uMorph.value = st.morph;
  const dy = Math.abs(scrollY - lastSY); lastSY = scrollY;
  velS += (Math.min(dy / Math.max(dt, 0.001) / 2500, 1.6) - velS) * k(0.9);
  U.uVel.value = velS;
  U.uHover.value += (hoverT - U.uHover.value) * k(0.9);
  // service shapes: only while the services section (shape 2) is on screen
  const inSvc = Math.abs(st.morph - 2) < 0.5;
  const want = inSvc && rowT >= 0 ? rowT : -1;
  if (want >= 0) {
    if (hsMix === 0) { U.uHA.value = U.uHB.value = want; U.uHT.value = 1; pend = -1; }
    else if (want !== U.uHB.value) { if (U.uHT.value >= 1) { U.uHA.value = U.uHB.value; U.uHB.value = want; U.uHT.value = 0; } else pend = want; }
    else pend = -1;
    hsMix = Math.min(1, hsMix + dt / 0.9);
  } else { hsMix = Math.max(0, hsMix - dt / 0.7); pend = -1; }
  U.uHT.value = Math.min(1, U.uHT.value + dt / 0.85);
  if (U.uHT.value >= 1 && pend >= 0 && pend !== U.uHB.value) { U.uHA.value = U.uHB.value; U.uHB.value = pend; U.uHT.value = 0; pend = -1; }
  U.uHM.value = hsMix;

  const hh = halfH(), hw = hh * camera.aspect, wide = innerWidth >= 1000;
  const scl = wide ? 1 : Math.min(1, hw / 7.2);
  group.scale.setScalar(scl * (0.92 + 0.08 * U.uIntro.value));
  group.position.x = wide ? st.side * hw * 0.46 : 0;
  group.position.y = (wide ? 0 : hh * 0.34) + st.y * hh;
  U.uAlpha.value = wide ? 1 : 0.35 + 0.65 * st.dim;

  mS.lerp(mouse, k(0.9));
  par.lerp(mouseOn ? mouse : new THREE.Vector2(), k(0.96));
  U.uMouse.value.copy(mS);
  U.uMouseStr.value += (mouseOn - U.uMouseStr.value) * k(0.92);
  const mi = Math.floor(st.morph), mf = st.morph - mi; const spinW = SPIN[Math.min(mi, 5)] * (1 - mf) + SPIN[Math.min(mi + 1, 5)] * mf;
  const spinE = spinW * (1 - hsMix);
  rotAcc += dt * 0.22 * spinE;
  if (spinE < 0.15) { const tgtR = Math.round(rotAcc / (Math.PI * 2)) * Math.PI * 2; rotAcc += (tgtR - rotAcc) * k(0.96); }
  const still = 1 - hsMix * 0.9;
  group.rotation.y = rotAcc + (Math.sin(t * 0.35) * 0.28 * (1 - spinE) + par.x * 0.35) * still;
  group.rotation.x = (-par.y * 0.25 + Math.sin(t * 0.2) * 0.05) * still;
  camera.position.x = par.x * 0.8 * still; camera.position.y = par.y * 0.5 * still; camera.lookAt(group.position.x * 0.15, group.position.y * 0.15, 0);
  dust.rotation.y = t * 0.004; dust.position.y = (scrollY * 0.004) % 40;

  // adaptive quality
  if (!reduce && t > 1.5 && q < 2) { fpsN++; fpsT += dt; if (fpsT > 2) { const fps = fpsN / fpsT; fpsN = 0; fpsT = 0;
    if (fps < 45) { q++; const pr = q === 1 ? 1 : 0.75; renderer.setPixelRatio(pr); U.uPx.value = pr; renderer.setSize(innerWidth, innerHeight, false); } else q = 2; } }

  renderer.render(scene, camera);
  if (!root.classList.contains('nova-on')) root.classList.add('nova-on');
  if (!reduce) requestAnimationFrame(loop);
}
if (reduce) { U.uIntro.value = 1; U.uTime.value = 3; const r = () => { st.morph = target().morph; st.side = target().side; loop(performance.now()); }; r(); addEventListener('scroll', () => requestAnimationFrame(r), { passive: true }); }
else {
  // compile the shaders off the main thread where the browser allows it, then start
  const start = () => requestAnimationFrame(loop);
  try { renderer.compileAsync(scene, camera).then(start, start); } catch (e) { start(); }
}
}
// without WebGL, Lenis still needs its own loop
if (!renderer && lenis) { const raf = (t) => { lenis.raf(t); requestAnimationFrame(raf); }; requestAnimationFrame(raf); }
