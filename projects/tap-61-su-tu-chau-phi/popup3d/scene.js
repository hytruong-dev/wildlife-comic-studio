// Pop-Up 3D Savanna Book (16:9, 1080p) — Tập 61: Sư Tử Châu Phi (Phim Tài Liệu Toàn Tập #01)
// Parameterized by ?chapter=intro|scene01..scene08 so every chapter transition shifts lighting, cutout hero, banner & score!
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { imageCard } from 'papercraft/lib/paperkit-3d.js';
import { glideSchedule, polarCameraPos, checkContinuity, smootherstep } from 'papercraft/lib/paper-motion.js';
import { renderScoreOffline } from 'papercraft/lib/paper-music.js';
import { createHarness } from 'papercraft/templates/popup-3d/harness.js';

const params = new URLSearchParams(location.search);
const CHAPTER = params.get('chapter') || 'intro';

const CHAPTERS = {
  intro: {
    dur: 10,
    badge: 'PHIM TÀI LIỆU TOÀN TẬP #01',
    title: 'SƯ TỬ CHÂU PHI',
    sub: 'CUỘC ĐỜI · KHOA HỌC · HUYỀN THOẠI CÓ THẬT',
    cutout: './cutouts/intro.png',
    heroHeight: 11.4,
    moodA: 'day', moodB: 'golden', moodT0: 1.5, moodT1: 8.5,
    ground: '#d4be8a',
    key: '#ffe2ad', ki: 3.2, fill: '#b8cde0', fi: 0.95, leak: '#8f5b28',
    cam: { az0: -0.38, az1: 0.36, d0: 49, d1: 38, p0: 30, p1: 23 },
    lamps: [[-6, 2.2, 2.5, 0.9, 16], [6, 2.2, 2.5, 0.9, 16]],
    seed: 610,
    bars: [
      { beats: 4, chord: [62, 69, 74], bass: [[0, 50]], melody: [[0.5, 74], [1.5, 76], [2.5, 78], [3.5, 81]] },
      { beats: 4, chord: [57, 64, 69], bass: [[0, 45]], melody: [[0.5, 78], [2, 76], [3, 74]] },
      { beats: 4, chord: [59, 66, 71], bass: [[0, 47]], melody: [[0.5, 74], [2, 78], [3, 81]] },
      { beats: 4, chord: [62, 69, 74], bass: [[0, 50]], melody: [[0.5, 86], [2.5, 81]] },
    ],
  },
  scene01: {
    dur: 6,
    badge: 'CHƯƠNG 01',
    title: 'LIÊN MINH MAPOGO',
    sub: 'SÁU ANH EM ĐỔI LUẬT SABI SAND (2006 - 2012)',
    cutout: './cutouts/scene01.png',
    heroHeight: 10.6,
    moodA: 'day', moodB: 'golden', moodT0: 0.6, moodT1: 4.8,
    ground: '#cfa976',
    key: '#ffbd7a', ki: 3.1, fill: '#9db4cc', fi: 0.85, leak: '#944324',
    cam: { az0: -0.32, az1: 0.26, d0: 47, d1: 37, p0: 30, p1: 23 },
    lamps: [[-5.5, 2.4, 2.5, 0.95, 16], [5.5, 2.4, 2.5, 0.95, 16]],
    seed: 611,
    bars: [
      { beats: 4, chord: [57, 64, 69], bass: [[0, 45]], melody: [[0.5, 72], [2, 74], [3, 76]] },
      { beats: 4, chord: [53, 60, 65], bass: [[0, 41]], melody: [[0.5, 76], [2, 72], [3, 69]] },
      { beats: 4, chord: [55, 62, 67], bass: [[0, 43]], melody: [[0.5, 74], [2, 76], [3, 79]] },
    ],
  },
  scene02: {
    dur: 6,
    badge: 'CHƯƠNG 02',
    title: 'ĐẾ CHẾ KỶ BĂNG HÀ',
    sub: 'SƯ TỬ HANG · SƯ TỬ MỸ · 500.000 NĂM TIẾN HÓA',
    cutout: './cutouts/scene02.png',
    heroHeight: 10.6,
    moodA: 'day', moodB: 'day', moodT0: 0, moodT1: 5,
    ground: '#c7c9bc',
    key: '#e8f1ff', ki: 3.0, fill: '#99b8d4', fi: 1.05, leak: '#5c738a',
    cam: { az0: 0.32, az1: -0.26, d0: 47, d1: 37, p0: 30, p1: 23 },
    lamps: [[-5.5, 2.4, 2.5, 0.7, 15], [5.5, 2.4, 2.5, 0.7, 15]],
    seed: 612,
    bars: [
      { beats: 4, chord: [60, 67, 72], bass: [[0, 48]], melody: [[0.5, 74], [2, 76], [3, 79]] },
      { beats: 4, chord: [57, 64, 69], bass: [[0, 45]], melody: [[0.5, 76], [2, 74], [3, 72]] },
      { beats: 4, chord: [55, 62, 67], bass: [[0, 43]], melody: [[0.5, 71], [2, 74], [3, 79]] },
    ],
  },
  scene03: {
    dur: 6,
    badge: 'CHƯƠNG 03',
    title: 'VÒNG ĐỜI SINH TỬ',
    sub: 'TỪ HANG ĐÁ KOPJE ĐẾN KIẾP DU MỤC NOMAD',
    cutout: './cutouts/scene03.png',
    heroHeight: 10.2,
    moodA: 'day', moodB: 'golden', moodT0: 1.0, moodT1: 5.0,
    ground: '#d8c593',
    key: '#ffe5b8', ki: 3.15, fill: '#b8cbb8', fi: 0.95, leak: '#8c6936',
    cam: { az0: -0.28, az1: 0.30, d0: 46, d1: 36.5, p0: 30, p1: 23 },
    lamps: [[-5, 2.2, 2.2, 0.85, 14], [5, 2.2, 2.2, 0.85, 14]],
    seed: 613,
    bars: [
      { beats: 4, chord: [62, 69, 74], bass: [[0, 50]], melody: [[0.5, 78], [2, 76], [3, 74]] },
      { beats: 4, chord: [55, 62, 67], bass: [[0, 43]], melody: [[0.5, 74], [2, 71], [3, 74]] },
      { beats: 4, chord: [57, 64, 69], bass: [[0, 45]], melody: [[0.5, 76], [2, 78], [3, 81]] },
    ],
  },
  scene04: {
    dur: 6,
    badge: 'CHƯƠNG 04',
    title: 'GIẢI PHẪU SIÊU VŨ KHÍ',
    sub: 'TIẾNG GẦM 114 dB & BÍ MẬT BỜM ĐEN',
    cutout: './cutouts/scene04.png',
    heroHeight: 10.8,
    moodA: 'golden', moodB: 'golden', moodT0: 0, moodT1: 5,
    ground: '#d9b574',
    key: '#ffd185', ki: 3.3, fill: '#b5a898', fi: 0.85, leak: '#9c5222',
    cam: { az0: 0.28, az1: -0.28, d0: 47, d1: 37, p0: 30, p1: 23 },
    lamps: [[-6, 2.5, 2.5, 1.0, 16], [6, 2.5, 2.5, 1.0, 16]],
    seed: 614,
    bars: [
      { beats: 4, chord: [57, 64, 69], bass: [[0, 45]], melody: [[0.5, 76], [1.5, 79], [2.5, 81]] },
      { beats: 4, chord: [55, 62, 67], bass: [[0, 43]], melody: [[0.5, 79], [2, 76], [3, 74]] },
      { beats: 4, chord: [57, 64, 69], bass: [[0, 45]], melody: [[0.5, 76], [2, 81], [3, 84]] },
    ],
  },
  scene05: {
    dur: 6,
    badge: 'CHƯƠNG 05',
    title: 'VƯƠNG QUỐC MẪU HỆ',
    sub: 'BẦY ĐÀN PRIDE & SƯ TỬ TRÈO CÂY ISHASHA',
    cutout: './cutouts/scene05.png',
    heroHeight: 10.5,
    moodA: 'day', moodB: 'golden', moodT0: 1.2, moodT1: 5.2,
    ground: '#c7bd8a',
    key: '#ffebb8', ki: 3.1, fill: '#a9c7b5', fi: 0.95, leak: '#6f6b35',
    cam: { az0: -0.30, az1: 0.26, d0: 47, d1: 37, p0: 30, p1: 23 },
    lamps: [[-5.5, 2.2, 2.5, 0.85, 15], [5.5, 2.2, 2.5, 0.85, 15]],
    seed: 615,
    bars: [
      { beats: 4, chord: [60, 67, 72], bass: [[0, 48]], melody: [[0.5, 76], [2, 79], [3, 81]] },
      { beats: 4, chord: [53, 60, 65], bass: [[0, 41]], melody: [[0.5, 79], [2, 77], [3, 76]] },
      { beats: 4, chord: [55, 62, 67], bass: [[0, 43]], melody: [[0.5, 74], [2, 76], [3, 79]] },
    ],
  },
  scene06: {
    dur: 6,
    badge: 'CHƯƠNG 06',
    title: 'SĂN ĐÊM KHÔNG TRĂNG',
    sub: 'CHIẾN THUẬT CÁNH CUNG & KẺ THÙ TRUYỀN KIẾP',
    cutout: './cutouts/scene06.png',
    heroHeight: 10.5,
    moodA: 'golden', moodB: 'night', moodT0: 0.5, moodT1: 4.2,
    ground: '#a39978',
    key: '#9ab4dc', ki: 2.4, fill: '#617a9c', fi: 0.9, leak: '#364463',
    cam: { az0: 0.32, az1: -0.26, d0: 47, d1: 37, p0: 30, p1: 23 },
    lamps: [[-5.2, 2.5, 2.8, 1.35, 16], [5.2, 2.5, 2.8, 1.35, 16]],
    seed: 616,
    bars: [
      { beats: 4, chord: [52, 59, 64], bass: [[0, 40]], melody: [[0.5, 67], [2, 69], [3, 71]] },
      { beats: 4, chord: [48, 55, 60], bass: [[0, 36]], melody: [[0.5, 71], [2, 67], [3, 64]] },
      { beats: 4, chord: [50, 57, 62], bass: [[0, 38]], melody: [[0.5, 69], [2, 71], [3, 74]] },
    ],
  },
  scene07: {
    dur: 6,
    badge: 'CHƯƠNG 07',
    title: 'HUYỀN THOẠI CÓ THẬT',
    sub: 'TSAVO 1898 · CHRISTIAN · BI KỊCH CECIL',
    cutout: './cutouts/scene07.png',
    heroHeight: 10.6,
    moodA: 'golden', moodB: 'night', moodT0: 1.0, moodT1: 4.8,
    ground: '#bfa57d',
    key: '#f5be82', ki: 2.8, fill: '#8294b0', fi: 0.85, leak: '#6b4528',
    cam: { az0: -0.28, az1: 0.30, d0: 47, d1: 37, p0: 30, p1: 23 },
    lamps: [[-5.8, 2.4, 2.8, 1.4, 16], [5.8, 2.4, 2.8, 1.4, 16], [0, 2.2, 5.2, 1.1, 12]],
    seed: 617,
    bars: [
      { beats: 4, chord: [57, 64, 69], bass: [[0, 45]], melody: [[0.5, 72], [2, 71], [3, 69]] },
      { beats: 4, chord: [53, 60, 65], bass: [[0, 41]], melody: [[0.5, 69], [2, 72], [3, 76]] },
      { beats: 4, chord: [55, 62, 67], bass: [[0, 43]], melody: [[0.5, 74], [2, 72], [3, 71]] },
    ],
  },
  scene08: {
    dur: 6,
    badge: 'CHƯƠNG 08',
    title: 'ÁNH ĐÈN LION LIGHTS',
    sub: 'BẢO TỒN VUA THẢO NGUYÊN & CẬU BÉ 11 TUỔI',
    cutout: './cutouts/scene08.png',
    heroHeight: 10.5,
    moodA: 'night', moodB: 'golden', moodT0: 0.8, moodT1: 4.8,
    ground: '#c8b88a',
    key: '#ffe0a3', ki: 3.1, fill: '#a9c4d6', fi: 0.95, leak: '#785a32',
    cam: { az0: 0.28, az1: -0.30, d0: 47, d1: 37, p0: 30, p1: 23 },
    // Ring of Lion Lights around the savanna clearing!
    lamps: [
      [-8, 2.0, 2.5, 1.5, 14], [8, 2.0, 2.5, 1.5, 14],
      [-4.5, 2.0, 5.5, 1.35, 12], [4.5, 2.0, 5.5, 1.35, 12],
      [0, 2.2, -5.5, 1.25, 14],
    ],
    seed: 618,
    bars: [
      { beats: 4, chord: [62, 69, 74], bass: [[0, 50]], melody: [[0.5, 74], [1.5, 78], [2.5, 81]] },
      { beats: 4, chord: [55, 62, 67], bass: [[0, 43]], melody: [[0.5, 79], [2, 78], [3, 76]] },
      { beats: 4, chord: [62, 69, 74], bass: [[0, 50]], melody: [[0.5, 81], [2, 86], [3, 81]] },
    ],
  },
};

const CFG = CHAPTERS[CHAPTER] || CHAPTERS.intro;

const loadImage = (src) => new Promise((resolve) => {
  const img = new Image();
  img.crossOrigin = 'anonymous';
  img.onload = () => resolve(img);
  img.onerror = () => resolve(null);
  img.src = src;
});

const heroImg = await loadImage(CFG.cutout);

const PAL = {
  ground: CFG.ground,
  trail: '#e5d4ad',
  river: '#648f9c',
  grassLight: '#d8b768',
  grassMid: '#b59246',
  grassDark: '#876b33',
  acaciaLeaf: '#5b6f3e',
  acaciaLight: '#7b8e52',
  acaciaDark: '#3f502b',
  trunk: '#5c422c',
  rockLight: '#a98e6e',
  rockDark: '#7a634b',
  ochre: '#b85a32',
  gold: '#e3b24f',
  cream: '#f6eedb',
  ink: '#2d2015',
};

const H = createHarness({
  bounds: { x0: -68, x1: 68, z0: -64, z1: 42 },
  ground: PAL.ground,
  stock: '#f6eedb',
  autoOpen: false,
  roam: true,
  crossTurn: 36,
  subject: [0, 0],
  focus: [0, 4.4, 0],
  view: { pitch: 40, dist: 38, fov: 26, target: [0, 3.8, 0], closer: 1.15, subjectY: 0.12 },
  light: { key: CFG.key, ki: CFG.ki, fill: CFG.fill, fi: CFG.fi, leak: CFG.leak },
  lens: { focusBand: 0.56, ramp: 0.34, maxBlur: 12, grain: 0.016 },
});

// 1. Printed Serengeti Savanna ground with washes, winding Mara river, dusty safari trail & Pride Rock circle
H.printGround(({ g, ppu, X, Z, washes }) => {
  washes([PAL.grassLight, '#cbb379', '#dfd1aa']);

  // Winding savanna river on the left
  g.save();
  g.strokeStyle = PAL.river;
  g.lineWidth = 4.4 * ppu;
  g.lineCap = 'round';
  g.beginPath();
  g.moveTo(X(-38), Z(-60));
  g.bezierCurveTo(X(-22), Z(-26), X(-27), Z(2), X(-16), Z(40));
  g.stroke();
  g.strokeStyle = P2.rgba('#edf5f7', 0.45);
  g.lineWidth = 0.85 * ppu;
  g.setLineDash([1.6 * ppu, 2.0 * ppu]);
  g.stroke();
  g.restore();

  // Dusty red-gold safari trail curving past Pride Rock
  g.save();
  g.strokeStyle = PAL.trail;
  g.lineWidth = 6.5 * ppu;
  g.lineCap = 'round';
  g.beginPath();
  g.moveTo(X(28), Z(-60));
  g.bezierCurveTo(X(14), Z(-24), X(2), Z(-6), X(0), Z(4));
  g.bezierCurveTo(X(-2), Z(16), X(14), Z(26), X(10), Z(42));
  g.stroke();
  g.restore();

  // Pride Rock Kopje compass stage under hero
  g.save();
  g.fillStyle = P2.rgba('#e8d9b5', 0.85);
  g.beginPath(); g.ellipse(X(0), Z(0), 7.4 * ppu, 5.8 * ppu, 0, 0, Math.PI * 2); g.fill();
  g.strokeStyle = P2.rgba(PAL.ochre, 0.38);
  g.lineWidth = 0.22 * ppu;
  g.setLineDash([0.8 * ppu, 0.55 * ppu]);
  g.stroke();
  g.restore();
});

// 2. Iconic African Umbrella Acacia Tree silhouette & painterly cardstock layers
const acaciaShape = (h = 12, w = 13) => {
  const hw = w * 0.5;
  return [
    [-0.75, 0], [0.75, 0],
    [0.58, h * 0.48], [hw * 0.55, h * 0.66],
    [hw, h * 0.76], [hw * 0.94, h * 0.90], [hw * 0.52, h * 0.98],
    [0, h], [-hw * 0.52, h * 0.98], [-hw * 0.94, h * 0.90],
    [-hw, h * 0.76], [-hw * 0.55, h * 0.66], [-0.58, h * 0.48],
  ];
};

const paintAcacia = (seed, leafCol = PAL.acaciaLeaf) => (P) => {
  const r = P2.rng(seed);
  const w = P.box.x1 - P.box.x0, ymax = P.box.y1;
  P.fill(PAL.trunk);
  // Gnarled trunk & Y-branches
  P.layer((g) => {
    g.strokeStyle = PAL.trunk;
    g.lineWidth = 0.55;
    g.lineCap = 'round';
    g.beginPath();
    g.moveTo(0, 0); g.lineTo(0, ymax * 0.58);
    g.moveTo(0, ymax * 0.52); g.lineTo(-w * 0.24, ymax * 0.78);
    g.moveTo(0, ymax * 0.56); g.lineTo(w * 0.26, ymax * 0.78);
    g.stroke();
  }, PAL.ink, { shadow: 0.25, lip: 0 });
  // Flat umbrella canopy layered washes
  P.layer((g) => {
    g.beginPath(); g.ellipse(0, ymax * 0.84, w * 0.49, ymax * 0.16, 0, 0, Math.PI * 2); g.fill();
  }, leafCol);
  P.layer((g) => {
    for (let i = -3; i <= 3; i++) {
      g.beginPath(); g.ellipse(i * w * 0.11, ymax * (0.87 + (r() - 0.5) * 0.05), w * 0.12, ymax * 0.10, 0, 0, Math.PI * 2); g.fill();
    }
  }, PAL.acaciaLight);
  P.layer((g) => {
    for (let i = -2; i <= 2; i++) {
      g.beginPath(); g.ellipse(i * w * 0.15, ymax * 0.92, w * 0.09, ymax * 0.05, 0, 0, Math.PI * 2); g.fill();
    }
  }, PAL.gold);
};

const paintSavannaGrass = (seed, baseCol = PAL.grassMid, tipCol = PAL.grassLight) => (P) => {
  const r = P2.rng(seed);
  const w = P.box.x1 - P.box.x0, ymax = P.box.y1;
  P.fill(baseCol);
  P.layer((g) => {
    for (let i = 0; i < 9; i++) {
      const a = -0.9 + (i / 8) * 1.8;
      g.save(); g.rotate(a);
      g.beginPath(); g.ellipse(0, ymax * 0.48, w * 0.075, ymax * 0.44, 0, 0, Math.PI * 2); g.fill();
      g.restore();
    }
  }, tipCol);
  P.layer((g) => {
    for (let i = 0; i < 4; i++) {
      g.beginPath(); g.arc((r() - 0.5) * w * 0.55, ymax * (0.52 + r() * 0.32), 0.22, 0, Math.PI * 2); g.fill();
    }
  }, PAL.ochre);
};

const paintKopje = () => (P) => {
  const w = P.box.x1 - P.box.x0, ymax = P.box.y1;
  P.fill(PAL.rockLight);
  P.layer((g) => {
    g.beginPath(); g.ellipse(w * 0.12, ymax * 0.38, w * 0.38, ymax * 0.34, 0.18, 0, Math.PI * 2); g.fill();
  }, PAL.rockDark);
  P.layer((g) => {
    g.beginPath(); g.ellipse(-w * 0.14, ymax * 0.72, w * 0.28, ymax * 0.18, -0.14, 0, Math.PI * 2); g.fill();
  }, '#c9af8b');
};

const paintMesa = (c1, c2) => (P) => {
  const w = P.box.x1 - P.box.x0, ymax = P.box.y1;
  P.fill(c1);
  P.layer((g) => {
    for (let i = -3; i <= 3; i++) {
      g.beginPath(); g.ellipse(i * w * 0.13, ymax * 0.45, w * 0.10, ymax * 0.34, 0, 0, Math.PI * 2); g.fill();
    }
  }, c2);
};

// 3. Folded Paper Title Plaque (printed in crisp Vietnamese typography!)
const bannerShape = (w = 13.8, h = 3.2) => [
  [-w * 0.5, 0], [w * 0.5, 0],
  [w * 0.47, h * 0.5], [w * 0.5, h],
  [-w * 0.5, h], [-w * 0.47, h * 0.5],
];

const paintTitlePlaque = () => (P) => {
  const w = P.box.x1 - P.box.x0, ymax = P.box.y1;
  P.fill(PAL.cream);
  P.layer((g) => {
    // Rich dark border frame (drawn with y UP, so we flip text cleanly!)
    g.strokeStyle = PAL.ochre;
    g.lineWidth = 0.18;
    g.strokeRect(-w * 0.46, 0.18, w * 0.92, ymax - 0.36);
    g.fillStyle = PAL.ochre;
    g.fillRect(-w * 0.46, ymax - 0.85, w * 0.92, 0.67);
  }, PAL.ochre, { shadow: 0.15, lip: 0 });
  P.layer((g) => {
    g.save();
    g.scale(1, -1); // Flip Y so canvas text renders right-side up in paperkit's y-UP coordinate space!
    g.textAlign = 'center';
    g.textBaseline = 'middle';
    g.fillStyle = PAL.cream;
    g.font = '700 0.42px "Segoe UI", Arial, sans-serif';
    g.fillText(CFG.badge, 0, -(ymax - 0.52));
    g.fillStyle = PAL.ink;
    g.font = '900 0.88px "Segoe UI", Arial, sans-serif';
    g.fillText(CFG.title, 0, -(ymax * 0.47));
    g.fillStyle = '#6c492c';
    g.font = '600 0.34px "Segoe UI", Arial, sans-serif';
    g.fillText(CFG.sub, 0, -(ymax * 0.19));
    g.restore();
  }, PAL.ink, { shadow: 0, lip: 0 });
};

// 4. Layered Serengeti Horizon Hills & Kilimanjaro Backdrop
const outerPopups = [];
const midPopups = [];

const hills = H.stack(0, -34, [
  { pts: P2.shape.mound(P2.rng(601), { w: 86, h: 17.5, lobes: 7, depth: 0.16 }), paint: paintMesa('#8a6b48', '#6e5235'), d: 0 },
  { pts: P2.shape.mound(P2.rng(602), { w: 74, h: 12.0, lobes: 6, depth: 0.14 }), paint: paintMesa('#a88557', '#8a6941'), d: 4.0 },
  { pts: P2.shape.mound(P2.rng(603), { w: 62, h: 7.8, lobes: 5, depth: 0.13 }), paint: paintMesa('#c29f66', '#a3824c'), d: 7.5 },
]);
if (Array.isArray(hills)) outerPopups.push(...hills);

// 5. Iconic Umbrella Acacia Trees framing the savanna stage (visible lush flat-topped canopies!)
const acaciaCoords = [
  [-14.5, -11.5, 10.6, 11.4], [14.8, -11.0, 11.0, 11.8],
  [-21.5, -3.5, 10.2, 10.8], [21.0, -4.0, 10.4, 11.0],
  [-9.5, -20.0, 11.5, 12.2], [10.0, -20.5, 11.8, 12.4],
  [0.5, -23.5, 10.8, 11.5],
  [-19.5, 6.5, 9.6, 10.2], [19.5, 6.0, 9.8, 10.4],
];
acaciaCoords.forEach(([x, z, ah, aw], idx) => {
  outerPopups.push(H.popup(acaciaShape(ah, aw), paintAcacia(700 + idx, idx % 2 ? PAL.acaciaLeaf : PAL.acaciaDark), { x, z, cross: true }));
});

// 6. Midground Pride Rock Kopje Boulders & Golden Grass Tufts
const midDefs = [
  { kind: 'rock', x: -8.2, z: -3.2, w: 5.4, h: 3.1 },
  { kind: 'rock', x: 8.6, z: -2.8, w: 5.0, h: 2.8 },
  { kind: 'rock', x: -5.8, z: -9.0, w: 6.2, h: 3.6 },
  { kind: 'rock', x: 6.4, z: -8.8, w: 5.8, h: 3.3 },
  { kind: 'grass', x: -11.5, z: 2.5, w: 5.2, h: 2.8 },
  { kind: 'grass', x: 11.8, z: 2.8, w: 5.4, h: 2.9 },
  { kind: 'grass', x: -13.0, z: -8.0, w: 5.0, h: 2.7 },
  { kind: 'grass', x: 13.2, z: -7.5, w: 5.2, h: 2.8 },
  { kind: 'grass', x: -4.2, z: -13.5, w: 4.8, h: 2.6 },
  { kind: 'grass', x: 4.6, z: -13.8, w: 4.8, h: 2.6 },
];
midDefs.forEach((d, idx) => {
  const r = P2.rng(800 + idx);
  if (d.kind === 'rock') {
    midPopups.push(H.popup(P2.shape.mound(r, { w: d.w, h: d.h, lobes: 5, depth: 0.14 }), paintKopje(), { x: d.x, z: d.z, cross: 'half' }));
  } else {
    midPopups.push(H.popup(P2.shape.mound(r, { w: d.w, h: d.h, lobes: 7, depth: 0.24 }), paintSavannaGrass(850 + idx), { x: d.x, z: d.z }));
  }
});

// 7. Foreground blurred macro grasses for tilt-shift depth
const fgCoords = [
  [-14.0, 12.5, 7.6, 4.2], [-6.5, 14.5, 6.4, 3.5], [6.5, 14.2, 6.4, 3.5], [14.2, 12.2, 7.8, 4.3],
  [-10.5, 18.0, 8.5, 4.8], [10.8, 17.8, 8.5, 4.8],
];
fgCoords.forEach(([x, z, w, h], idx) => {
  midPopups.push(H.popup(P2.shape.mound(P2.rng(900 + idx), { w, h, lobes: 6, depth: 0.24 }), paintSavannaGrass(950 + idx, PAL.grassDark, PAL.grassMid), { x, z, effects: 0 }));
});

// 8. HERO CENTERPIECE: Real Tập 61 Cutout laminated on heavy cream cardstock + Folded Chapter Title Plaque!
let heroPop = null;
if (heroImg) {
  const heroCard = imageCard(heroImg, {
    height: CFG.heroHeight,
    paper: H.paper,
    thickness: 0.13,
    back: 'kraft',
    rim: 0.055,
    contact: 0.22,
    tooth: 0.42,
  });
  heroPop = H.popup(null, null, { node: heroCard, height: CFG.heroHeight, x: 0, z: -0.6, yaw: 0 });
}

const plaquePop = H.popup(bannerShape(13.6, 3.2), paintTitlePlaque(), { x: 0, z: 5.0, yaw: 0 });

// Warm accent lamps / Lion Lights
for (const [lx, ly, lz, li, ld] of CFG.lamps) {
  H.lamp(lx, ly, lz, li, ld);
}

// 9. Cinematic Camera Choreography
const DURATION = CFG.dur;
const glide = glideSchedule({
  duration: DURATION,
  fps: 30,
  holdStart: DURATION >= 9 ? 1.1 : 0.65,
  easeIn: DURATION >= 9 ? 2.0 : 1.3,
  easeOut: DURATION >= 9 ? 1.5 : 1.0,
  holdEnd: 0.6,
  dips: [{ at: 0.52, amount: 0.2, width: 0.14 }],
});

const evalCam = (t) => {
  const u = glide(t);
  const tgt = [0, 4.1 + u * 0.4, 0.8 + u * 0.4];
  const azim = CFG.cam.az0 + u * (CFG.cam.az1 - CFG.cam.az0);
  const dist = CFG.cam.d0 + u * (CFG.cam.d1 - CFG.cam.d0);
  const pitchDeg = CFG.cam.p0 + u * (CFG.cam.p1 - CFG.cam.p0);
  return { tgt, yaw: azim, dist, pitchDeg, pos: polarCameraPos({ target: tgt, azim, pitchDeg, dist, time: t, drift: 0.05 }) };
};

const cont = checkContinuity(evalCam, { duration: DURATION, fps: 30 });
if (!cont.ok) console.warn('Camera continuity:', cont.issues);

H.setCameraController((t, dt, ctx) => {
  const c = evalCam(t);
  ctx.target.set(...c.tgt);
  ctx.camera.position.set(...c.pos);
  ctx.camera.lookAt(ctx.target);
  H.mixMood(CFG.moodA, CFG.moodB, smootherstep(CFG.moodT0, CFG.moodT1, t));
  ctx.fitShadow(ctx.lights, ctx.target);
});

// Staggered cardstock unfold choreography
H.cue(0.12, () => outerPopups.forEach((h, i) => H.fold(h, true, i * 0.038)));
H.cue(0.55, () => midPopups.forEach((h, i) => H.fold(h, true, i * 0.038)));
H.cue(0.95, () => { if (heroPop) H.fold(heroPop, true, 0); });
H.cue(1.35, () => H.fold(plaquePop, true, 0));

// 10. Procedural Felt-Piano + Harp Score
const SCORE = {
  bpm: 82,
  gain: 0.62,
  seed: CFG.seed,
  bars: CFG.bars,
  flourishes: [{ t: 0.95, notes: [62, 66, 69, 74, 78], vel: 0.16, step: 0.055, pan: 0 }],
  bells: [{ t: 1.35, midi: 81, vel: 0.14, pan: 0.04 }],
};
H.setMusicRenderer((sec, sr, from) => renderScoreOffline(SCORE, sec, { sampleRate: sr, from }));

H.start();

