// Demo Shorts Pop-Up 3D (9:16, 10s): Rắn Hổ Mang Chúa (Tập 51) trong Rừng Trúc Nhiệt Đới
// Built with tools/papercraft (Three.js r187 + paperkit-2d/3d + paper-motion + paper-music)
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { imageCard } from 'papercraft/lib/paperkit-3d.js';
import { glideSchedule, polarCameraPos, checkContinuity, smootherstep } from 'papercraft/lib/paper-motion.js';
import { renderScoreOffline } from 'papercraft/lib/paper-music.js';
import { createHarness } from 'papercraft/templates/popup-3d/harness.js';

const loadImage = (src) => new Promise((resolve, reject) => {
  const img = new Image();
  img.crossOrigin = 'anonymous';
  img.onload = () => resolve(img);
  img.onerror = (e) => reject(new Error(`Failed to load ${src}: ${e}`));
  img.src = src;
});

const cobraImg = await loadImage('./cutouts/piece_01.png');

const PAL = {
  ground: '#c7c59d',
  path: '#ded2b0',
  water: '#6e9c96',
  mossLight: '#92a470',
  mossMid: '#687f4f',
  mossDark: '#445936',
  bambooLight: '#b9a662',
  bambooDark: '#7a6f3d',
  leafMain: '#587444',
  leafAccent: '#d6a442',
  crimson: '#a82f2a',
  gold: '#dfb24c',
  rock: '#8d8774',
  ink: '#342619',
};

const H = createHarness({
  bounds: { x0: -60, x1: 60, z0: -65, z1: 42 },
  ground: PAL.ground,
  stock: '#f4ecd8',
  autoOpen: false,
  roam: true,
  crossTurn: 38,
  subject: [0, 0],
  focus: [0, 4.5, 0],
  view: { pitch: 44, dist: 44, fov: 26, target: [0, 3.8, 0], closer: 1.28, subjectY: 0.14 },
  light: { key: '#ffe6bd', ki: 3.1, fill: '#b5c8c4', fi: 0.95, leak: '#6f552d' },
  lens: { focusBand: 0.56, ramp: 0.34, maxBlur: 13, grain: 0.018 },
});

// 1. Printed jungle ground with washes, winding dirt trail & jade brook
H.printGround(({ g, W, H: GH, ppu, X, Z, washes }) => {
  washes([PAL.mossLight, '#b9b689', '#d2cca4']);

  // Winding jungle brook on the left
  g.save();
  g.strokeStyle = PAL.water;
  g.lineWidth = 4.6 * ppu;
  g.lineCap = 'round';
  g.beginPath();
  g.moveTo(X(-30), Z(-62));
  g.bezierCurveTo(X(-16), Z(-28), X(-22), Z(0), X(-14), Z(40));
  g.stroke();
  g.strokeStyle = P2.rgba('#e8f2ea', 0.42);
  g.lineWidth = 0.9 * ppu;
  g.setLineDash([1.4 * ppu, 1.8 * ppu]);
  g.stroke();
  g.restore();

  // Winding sunlit dirt trail leading to the King Cobra clearing
  g.save();
  g.strokeStyle = PAL.path;
  g.lineWidth = 6.2 * ppu;
  g.lineCap = 'round';
  g.beginPath();
  g.moveTo(X(18), Z(-62));
  g.bezierCurveTo(X(9), Z(-24), X(0), Z(-8), X(0), Z(4));
  g.bezierCurveTo(X(0), Z(16), X(10), Z(26), X(7), Z(42));
  g.stroke();
  g.restore();

  // Clearing stone circle under King Cobra
  g.save();
  g.fillStyle = P2.rgba('#e2d6b8', 0.8);
  g.beginPath(); g.ellipse(X(0), Z(0), 6.2 * ppu, 5.4 * ppu, 0, 0, Math.PI * 2); g.fill();
  g.strokeStyle = P2.rgba(PAL.ink, 0.28);
  g.lineWidth = 0.18 * ppu;
  g.setLineDash([0.7 * ppu, 0.5 * ppu]);
  g.stroke();
  g.restore();
});

// Helper outlines & layered collage prints (P.layer draws in world units, y UP!)
const bambooShape = (h = 14, w = 2.4) => {
  const hw = w * 0.5, tw = w * 0.28;
  return [
    [-hw * 0.65, 0], [hw * 0.65, 0],
    [hw * 0.58, h * 0.35], [hw * 1.15, h * 0.55], [hw * 0.45, h * 0.62],
    [hw * 1.05, h * 0.84], [tw, h], [-tw, h],
    [-hw * 1.05, h * 0.84], [-hw * 0.45, h * 0.62],
    [-hw * 1.15, h * 0.55], [-hw * 0.58, h * 0.35],
  ];
};

const paintBamboo = (seed, leafCol = PAL.leafMain) => (P) => {
  const r = P2.rng(seed);
  const ymax = P.box.y1;
  P.fill(PAL.bambooLight);
  P.layer((g) => {
    g.fillRect(-0.42, 0, 0.84, ymax);
  }, PAL.bambooDark);
  P.layer((g) => {
    g.fillRect(-0.26, 0, 0.44, ymax);
  }, PAL.bambooLight);
  P.layer((g) => {
    for (let y = 1.6; y < ymax - 1; y += 2.2) g.fillRect(-0.48, y, 0.96, 0.16);
  }, PAL.ink, { shadow: 0.3, lip: 0 });
  P.layer((g) => {
    for (let i = 0; i < 12; i++) {
      const side = i % 2 === 0 ? 1 : -1;
      const ly = ymax * (0.42 + r() * 0.52);
      const lx = side * (0.35 + r() * 0.72);
      g.save(); g.translate(lx, ly); g.rotate(side * (0.35 + r() * 0.5));
      g.beginPath(); g.ellipse(0, 0, 0.65 + r() * 0.32, 0.22, 0, 0, Math.PI * 2); g.fill();
      g.restore();
    }
  }, leafCol);
  P.layer((g) => {
    for (let i = 0; i < 4; i++) {
      const side = i % 2 === 0 ? 1 : -1;
      const ly = ymax * (0.55 + r() * 0.38);
      g.save(); g.translate(side * 0.6, ly); g.rotate(side * 0.45);
      g.beginPath(); g.ellipse(0, 0, 0.55, 0.2, 0, 0, Math.PI * 2); g.fill();
      g.restore();
    }
  }, PAL.leafAccent);
};

const paintFern = (seed, baseCol = PAL.leafMain, accCol = PAL.leafAccent) => (P) => {
  const r = P2.rng(seed);
  const w = P.box.x1 - P.box.x0, ymax = P.box.y1;
  P.fill(baseCol);
  P.layer((g) => {
    for (let i = 0; i < 7; i++) {
      const a = -1.1 + (i / 6) * 2.2;
      g.save(); g.rotate(a);
      g.beginPath(); g.ellipse(0, ymax * 0.48, w * 0.11, ymax * 0.42, 0, 0, Math.PI * 2); g.fill();
      g.restore();
    }
  }, PAL.mossLight);
  P.layer((g) => {
    for (let i = 0; i < 4; i++) {
      g.beginPath(); g.arc((r() - 0.5) * w * 0.52, ymax * (0.34 + r() * 0.42), 0.26, 0, Math.PI * 2); g.fill();
    }
  }, accCol);
};

const paintMushroom = () => (P) => {
  const w = P.box.x1 - P.box.x0, ymax = P.box.y1;
  P.fill('#e8dec4');
  P.layer((g) => {
    g.beginPath(); g.ellipse(0, ymax * 0.42, w * 0.5, ymax * 0.56, 0, 0, Math.PI, false); g.closePath(); g.fill();
  }, PAL.crimson);
  P.layer((g) => {
    for (const [dx, dy, rad] of [[-0.22, 0.64, 0.13], [0.18, 0.7, 0.11], [0.02, 0.56, 0.1], [-0.08, 0.8, 0.08]]) {
      g.beginPath(); g.arc(dx * w, dy * ymax, rad * w, 0, Math.PI * 2); g.fill();
    }
  }, '#f5ebd6', { shadow: 0.4 });
};

const paintRock = () => (P) => {
  const w = P.box.x1 - P.box.x0, ymax = P.box.y1;
  P.fill(PAL.rock);
  P.layer((g) => {
    g.beginPath(); g.ellipse(w * 0.14, ymax * 0.35, w * 0.36, ymax * 0.32, 0.2, 0, Math.PI * 2); g.fill();
  }, '#6d6859');
  P.layer((g) => {
    g.beginPath(); g.ellipse(-w * 0.12, ymax * 0.76, w * 0.28, ymax * 0.17, -0.15, 0, Math.PI * 2); g.fill();
  }, PAL.mossLight);
};

const paintHill = (c1, c2) => (P) => {
  const w = P.box.x1 - P.box.x0, ymax = P.box.y1;
  P.fill(c1);
  P.layer((g) => {
    for (let i = -3; i <= 3; i++) {
      g.beginPath(); g.ellipse(i * w * 0.13, ymax * 0.46, w * 0.09, ymax * 0.34, 0, 0, Math.PI * 2); g.fill();
    }
  }, c2);
};

// 2. Background layered hills
const outerPopups = [];
const midPopups = [];

const hills = H.stack(0, -34, [
  { pts: P2.shape.mound(P2.rng(11), { w: 72, h: 17, lobes: 7, depth: 0.18 }), paint: paintHill('#5b7048', '#465a38'), d: 0 },
  { pts: P2.shape.mound(P2.rng(12), { w: 62, h: 12.5, lobes: 6, depth: 0.16 }), paint: paintHill('#708657', '#586d44'), d: 3.5 },
  { pts: P2.shape.mound(P2.rng(13), { w: 52, h: 8.5, lobes: 5, depth: 0.15 }), paint: paintHill('#899e6b', '#6d8252'), d: 6.5 },
]);
if (Array.isArray(hills)) outerPopups.push(...hills);

// 3. Bamboo & Jungle tree clusters (slotted crosses)
const bambooCoords = [
  [-12, -16, 15.5, 2.7], [-9.5, -19, 13.5, 2.4], [-15, -11, 14.5, 2.6],
  [11.5, -15, 16, 2.8], [14.5, -18, 13.8, 2.5], [9.2, -21, 15, 2.6],
  [-13.5, -3, 13.5, 2.5], [-16.5, 4, 12.5, 2.4],
  [13.5, -4, 14, 2.5], [16, 3, 12.8, 2.4],
  [-6, -24, 14.5, 2.6], [4, -25, 15, 2.6], [0, -27, 13.8, 2.5],
  [-19, -22, 15, 2.7], [19, -21, 14.8, 2.7],
];
bambooCoords.forEach(([x, z, bh, bw], idx) => {
  const pts = bambooShape(bh, bw);
  outerPopups.push(H.popup(pts, paintBamboo(200 + idx, idx % 2 ? PAL.leafMain : PAL.mossDark), { x, z, cross: true }));
});

// 4. Midground bushes, mossy boulders & crimson mushrooms framing King Cobra
const midDefs = [
  { kind: 'fern', x: -7.5, z: -5.5, w: 5.5, h: 3.2 },
  { kind: 'fern', x: 7.8, z: -6.0, w: 5.8, h: 3.4 },
  { kind: 'fern', x: -9.5, z: 3.5, w: 5.0, h: 2.8 },
  { kind: 'fern', x: 9.2, z: 4.2, w: 5.2, h: 2.9 },
  { kind: 'fern', x: -4.8, z: -10.5, w: 4.8, h: 2.7 },
  { kind: 'fern', x: 5.2, z: -11.0, w: 5.0, h: 2.8 },
  { kind: 'rock', x: -6.4, z: 0.8, w: 3.6, h: 2.3 },
  { kind: 'rock', x: 6.8, z: -0.5, w: 3.4, h: 2.1 },
  { kind: 'mush', x: -5.2, z: 3.6, w: 2.2, h: 2.4 },
  { kind: 'mush', x: 5.6, z: 3.1, w: 2.0, h: 2.2 },
  { kind: 'mush', x: -3.8, z: -7.2, w: 1.9, h: 2.1 },
];
midDefs.forEach((d, idx) => {
  const r = P2.rng(300 + idx);
  if (d.kind === 'fern') {
    midPopups.push(H.popup(P2.shape.mound(r, { w: d.w, h: d.h, lobes: 7, depth: 0.22 }), paintFern(400 + idx), { x: d.x, z: d.z }));
  } else if (d.kind === 'rock') {
    midPopups.push(H.popup(P2.shape.mound(r, { w: d.w, h: d.h, lobes: 5, depth: 0.14 }), paintRock(), { x: d.x, z: d.z, cross: 'half' }));
  } else {
    midPopups.push(H.popup(P2.shape.mound(r, { w: d.w, h: d.h, lobes: 3, depth: 0.16 }), paintMushroom(), { x: d.x, z: d.z }));
  }
});

// 5. Big blurred foreground ferns & lower framing clusters (macro miniature depth)
const fgCoords = [
  [-9.5, 13.5, 7.5, 4.6], [-3.8, 15.0, 6.2, 3.8], [3.6, 14.8, 6.5, 4.0], [9.5, 13.2, 7.5, 4.6],
  [-8.0, 9.0, 5.4, 3.2], [8.2, 8.8, 5.6, 3.4], [-11.5, 6.5, 6.0, 3.6], [11.5, 6.2, 6.0, 3.6],
  [-6.5, 18.5, 8.5, 5.2], [0.2, 19.8, 7.8, 4.6], [6.8, 18.2, 8.2, 5.0],
];
fgCoords.forEach(([x, z, w, h], idx) => {
  midPopups.push(H.popup(P2.shape.mound(P2.rng(700 + idx), { w, h, lobes: 6, depth: 0.22 }), paintFern(800 + idx, idx % 2 ? PAL.mossDark : PAL.leafMain, idx % 3 === 0 ? PAL.crimson : PAL.leafAccent), { x, z, effects: 0 }));
});

// 6. HERO CENTERPIECE: King Cobra (Tập 51 cutout) as a 3D laminated paper card!
const cobraCard = imageCard(cobraImg, {
  height: 11.2,
  paper: H.paper,
  thickness: 0.12,
  back: 'kraft',
  rim: 0.05,
  contact: 0.2,
  tooth: 0.45,
});
const cobraPop = H.popup(null, null, { node: cobraCard, height: 11.2, x: 0, z: 0, yaw: 0 });

H.lamp(-5.5, 2.5, 3.0, 0.85, 14);
H.lamp(5.5, 2.5, 3.0, 0.85, 14);

// 7. Film Choreography (10s, 30 fps)
const DURATION = 10;
const glide = glideSchedule({ duration: DURATION, fps: 30, holdStart: 1.2, easeIn: 2.0, easeOut: 1.6, holdEnd: 0.8, dips: [{ at: 0.5, amount: 0.25, width: 0.14 }] });

const evalCam = (t) => {
  const u = glide(t);
  const tgt = [0, 3.2 + u * 1.4, -1.0 + u * 1.0];
  const azim = -0.34 + u * 0.66;
  const dist = 48 - u * 15.5;
  const pitchDeg = 47 - u * 7.5;
  return { tgt, yaw: azim, dist, pitchDeg, pos: polarCameraPos({ target: tgt, azim, pitchDeg, dist, time: t, drift: 0.08 }) };
};

const cont = checkContinuity(evalCam, { duration: DURATION, fps: 30 });
if (!cont.ok) console.warn('Camera continuity issues:', cont.issues);

H.setCameraController((t, dt, ctx) => {
  const c = evalCam(t);
  ctx.target.set(...c.tgt);
  ctx.camera.position.set(...c.pos);
  ctx.camera.lookAt(ctx.target);
  H.mixMood('day', 'golden', smootherstep(2.0, 8.5, t));
  ctx.fitShadow(ctx.lights, ctx.target);
});

H.cue(0.15, () => outerPopups.forEach((h, i) => H.fold(h, true, i * 0.045)));
H.cue(0.75, () => midPopups.forEach((h, i) => H.fold(h, true, i * 0.05)));
H.cue(1.35, () => H.fold(cobraPop, true, 0));

// 8. Procedural Felt-Piano + Harp Score
const SCORE = {
  bpm: 78,
  gain: 0.62,
  seed: 51,
  bars: [
    { beats: 4, chord: [57, 64, 69], bass: [[0, 45]], melody: [[0.5, 72], [2, 74], [3, 76]] },
    { beats: 4, chord: [53, 60, 65], bass: [[0, 41]], melody: [[0.5, 76], [2, 74], [3, 72]] },
    { beats: 4, chord: [55, 62, 67], bass: [[0, 43]], melody: [[0.5, 71], [2, 74], [3, 79]] },
    { beats: 4, chord: [57, 64, 69], bass: [[0, 45]], melody: [[0.5, 76], [2.5, 72]] },
  ],
  flourishes: [{ t: 1.35, notes: [69, 72, 76, 81], vel: 0.16, step: 0.065, pan: 0 }],
  bells: [{ t: 1.55, midi: 81, vel: 0.13, pan: 0.05 }],
};
H.setMusicRenderer((sec, sr, from) => renderScoreOffline(SCORE, sec, { sampleRate: sr, from }));

H.start();
