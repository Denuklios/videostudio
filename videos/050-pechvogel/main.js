// „Pechvogel“ — Paper Pop-up Book, 1080×1920 (Serie „Woher kommt das?“, Folge 5)
import { basis, A, sh, crescent, INK, paperFill, mulberry, track, seg, eio, back, lerp, mensch, schild, TAU, blob } from './basis.js';

const BRAUN = '#8a6a4a', BRUST = '#e07a3a', PECH = '#1c1814';

// ---------- Vogel (Rotkehlchen) im Profil nach rechts, 300 × 260 Einheiten ----------
function vogel(x, pose = 'sitz', klebt = false) {
  // Schwanz
  x.beginPath(); x.moveTo(70, 150); x.lineTo(0, 120); x.lineTo(10, 175); x.closePath(); sh(x, BRAUN, 9);
  // Beine
  x.lineCap = 'round'; x.strokeStyle = INK; x.lineWidth = 9;
  x.beginPath(); x.moveTo(140, 200); x.lineTo(132, 248); x.moveTo(168, 200); x.lineTo(172, 248); x.stroke();
  // Körper
  const koerper = () => blob(x, 150, 150, 95, 70, .03, 4);
  crescent(x, koerper, '#6e5238', 0, 18, BRAUN); koerper(); sh(x, null, 12);
  x.beginPath(); x.ellipse(195, 160, 50, 48, .2, 0, TAU); sh(x, BRUST, 8);
  // Kopf
  blob(x, 220, 85, 52, 50, .03, 7); sh(x, BRAUN, 12);
  x.beginPath(); x.ellipse(238, 100, 30, 26, 0, 0, TAU); x.fillStyle = BRUST; x.fill();
  x.beginPath(); x.moveTo(266, 78); x.lineTo(298, 88); x.lineTo(266, 98); x.closePath(); sh(x, '#f0b030', 7);
  x.beginPath(); x.arc(240, 74, 9, 0, TAU); x.fillStyle = INK; x.fill();
  x.beginPath(); x.arc(243, 71, 3, 0, TAU); x.fillStyle = '#fff'; x.fill();
  if (klebt) {   // ängstliche Augenbraue
    x.lineWidth = 6; x.strokeStyle = INK; x.beginPath(); x.moveTo(226, 56); x.lineTo(252, 50); x.stroke();
  }
  // Flügel
  x.save(); x.translate(130, 130);
  if (pose === 'auf') x.rotate(-1.0); else if (pose === 'ab') x.rotate(.55);
  x.beginPath(); x.moveTo(0, 0); x.bezierCurveTo(-30, -80, -110, -60, -120, -10); x.bezierCurveTo(-90, 20, -40, 30, 0, 0); x.closePath(); sh(x, '#6e5238', 10);
  x.restore();
}
const vogelKarte = (pose, klebt) => A.cut(.032, .028, (x, Wp) => { const s = Wp / 300; x.scale(s, s); vogel(x, pose, klebt); }, { pad: 24, border: 10 });

// ---------- Baum mit Zweig nach rechts (ohne / mit Pech) ----------
const ZW_Y = .42, ZW_D = .05;   // Zweig: Mitte bei 42 % von oben, Dicke 5 % der Höhe
function baum(x, w, h, pech) {
  // Stamm
  x.beginPath(); x.moveTo(w * .2, h); x.lineTo(w * .24, h * .2); x.lineTo(w * .36, h * .2); x.lineTo(w * .4, h); x.closePath(); sh(x, '#8d5a31', 12);
  x.strokeStyle = '#6b4222'; x.lineWidth = 5; for (let i = 0; i < 6; i++) { x.beginPath(); x.moveTo(w * (.26 + (i % 3) * .04), h * (.35 + i * .1)); x.lineTo(w * (.27 + (i % 3) * .04), h * (.4 + i * .1)); x.stroke(); }
  // Zweig
  x.beginPath(); x.moveTo(w * .34, h * (ZW_Y - ZW_D / 2 - .01)); x.lineTo(w * .98, h * (ZW_Y - ZW_D / 2 + .005)); x.lineTo(w * .98, h * (ZW_Y + ZW_D / 2 - .005)); x.lineTo(w * .34, h * (ZW_Y + ZW_D / 2 + .02)); x.closePath(); sh(x, '#9b6a3c', 10);
  x.beginPath(); x.moveTo(w * .7, h * (ZW_Y - .02)); x.lineTo(w * .8, h * (ZW_Y - .1)); x.lineWidth = 16; x.strokeStyle = INK; x.stroke(); x.lineWidth = 8; x.strokeStyle = '#9b6a3c'; x.stroke();
  x.beginPath(); x.ellipse(w * .82, h * (ZW_Y - .115), 26, 14, -.5, 0, TAU); sh(x, '#6aa84f', 6);
  if (pech) {    // glänzende schwarze Pech-Schicht mit Tropfen
    x.beginPath(); x.moveTo(w * .5, h * (ZW_Y - ZW_D / 2 - .006)); x.lineTo(w * .97, h * (ZW_Y - ZW_D / 2 + .0)); x.lineTo(w * .97, h * (ZW_Y + ZW_D / 2)); x.lineTo(w * .5, h * (ZW_Y + ZW_D / 2 + .012)); x.closePath(); sh(x, PECH, 8);
    for (const [px, len] of [[.58, .05], [.72, .035], [.86, .06]]) { x.beginPath(); x.moveTo(w * px - 10, h * (ZW_Y + ZW_D / 2)); x.quadraticCurveTo(w * px - 10, h * (ZW_Y + ZW_D / 2 + len), w * px, h * (ZW_Y + ZW_D / 2 + len)); x.quadraticCurveTo(w * px + 10, h * (ZW_Y + ZW_D / 2 + len), w * px + 10, h * (ZW_Y + ZW_D / 2)); x.closePath(); x.fillStyle = PECH; x.fill(); }
    x.beginPath(); x.moveTo(w * .55, h * (ZW_Y - .012)); x.lineTo(w * .9, h * (ZW_Y - .008)); x.lineWidth = 6; x.strokeStyle = 'rgba(255,255,255,.55)'; x.stroke();
  }
  // Krone
  const krone = () => blob(x, w * .3, h * .14, w * .3, h * .14, .08, 11);
  crescent(x, krone, '#3f7a3a', 30, 24, '#5c9a4a'); krone(); sh(x, null, 12);
}
const BAUM_W = .10, BAUM_H = .17;
const baumKarte = pech => A.cut(BAUM_W, BAUM_H, (x, w, h) => baum(x, w, h, pech), { pad: 40, border: 16 });

// Pechtopf mit Pinsel in der Hand des Vogelfängers
const pechTopf = (x, hx, hy) => {
  x.save(); x.translate(hx - 40, hy - 30);
  x.beginPath(); x.moveTo(0, 0); x.lineTo(80, 0); x.lineTo(70, 70); x.lineTo(10, 70); x.closePath(); sh(x, '#6a6a6a', 8);
  x.beginPath(); x.ellipse(40, 4, 40, 10, 0, 0, TAU); sh(x, PECH, 6);
  x.beginPath(); x.moveTo(50, 0); x.lineTo(80, -70); x.lineWidth = 14; x.strokeStyle = INK; x.stroke(); x.lineWidth = 7; x.strokeStyle = '#c9935a'; x.stroke();
  x.restore();
};

const B = await basis({
  coverZeilen: [['italic 96px "IM Fell English"', 'Woher kommt', .24], ['175px "Lilita One"', '»Pech-', .46], ['175px "Lilita One"', 'vogel«?', .68]],
  coverIcon: (x, px, py, w, h) => { x.save(); x.translate(px + w * .2, py + h * .2); const s = w * .6 / 300; x.scale(s, s); vogel(x, 'sitz'); x.restore(); },
  boden: (x, w, h) => {                    // Waldboden: Moos und Laub
    paperFill(x, w, h, '#8fae6a', 4, .08); const R = mulberry(9);
    for (let i = 0; i < 180; i++) { const px = R() * w, py = R() * h; x.beginPath(); x.ellipse(px, py, 16 + R() * 10, 8 + R() * 5, R() * 3, 0, TAU); x.fillStyle = ['#c98a3a', '#a86a2a', '#d9b25a', '#6f8f4a'][(R() * 4) | 0]; x.fill(); }
  },
  himmel: (x, w, h) => {                   // Waldhintergrund: Himmel, Baumstämme, Laub
    paperFill(x, w, h, '#bfe0e8', 5, .05);
    const R = mulberry(3);
    for (let i = 0; i < 9; i++) { const px = w * (i / 8) + (R() - .5) * 60, bw = 50 + R() * 40; x.fillStyle = '#7a5a3a'; x.fillRect(px - bw / 2, h * .25, bw, h); x.lineWidth = 8; x.strokeStyle = INK; x.strokeRect(px - bw / 2, h * .25, bw, h); }
    for (let i = 0; i < 14; i++) { blob(x, R() * w, h * (.05 + R() * .3), 120 + R() * 80, 90 + R() * 50, .08, i + 2); sh(x, ['#4f8a44', '#5c9a4a', '#3f7a3a'][i % 3], 8); }
  },
});
const { popper, figur, zeige, renderBasis, logoItem, K, DUR } = B;

// ---------- Kulisse, Figuren, Schilder ----------
const hinten = [
  popper(A.pine(.16, '#3f7a3a', '#2f5a2c', 3), -.14, 0, .03),
  popper(A.lolliTree(.15, '#5c9a4a', '#3f7a3a', 5), .13, 0, .04),
  popper(A.pine(.13, '#4f8a44', '#2f5a2c', 7), .03, 0, .02),
];
const vorne = [
  popper(A.bush(.06, .035, '#5c9a4a', '#3f7a3a', 4), -.15, 0, .25),
  popper(A.bush(.05, .03, '#4f8a44', '#2f5a2c', 8), .15, 0, .26),
  popper(A.mushroom(.025, '#d9443a', 3), .11, 0, .23),
];
const BAUM = figur({ leer: baumKarte(false), pech: baumKarte(true) });
// Vogelfänger (nach links gespiegelt) auf breiterer Karte, damit Arm und Pechtopf nicht abgeschnitten werden
const faengerKarte = A.cut(.11, .13, (x, Wp) => { const sc = .078 * 5200 / 300; x.translate(Wp, 0); x.scale(-1, 1); x.scale(sc, sc);
  mensch(x, { hut: '#6b5a3a', haar: '#4a3422', bart: '#5a4030', rock: '#7a6a4a', rockS: '#5a4c34', arm: [.2, 2.0], hand: pechTopf }); }, { pad: 40, border: 16 });
const faenger = popper(faengerKarte, .1, 0, .16);
const VOGEL = figur({ auf: vogelKarte('auf'), ab: vogelKarte('ab'), sitz: vogelKarte('sitz'), angst: vogelKarte('sitz', true), zappel: vogelKarte('auf', true) });
const spruch = popper(schild('Pechvogel!', .1), -.04, 0, .25);
const logo = popper(logoItem, -.052, .0, .21);
const wds = popper(schild('Welche als Nächstes?', .095), .05, 0, .23);

// ---------- Zeitplan ----------
const BX = .02, BZ = .17;                                // Baum
const SITZ = [BX + (.78 - .5) * BAUM_W, BAUM_H * (1 - ZW_Y + ZW_D / 2) - .002, BZ + .004];   // Landeplatz auf dem Zweig
const OPEN0 = K.l2 - .1, WALD0 = OPEN0 + 1.2, BAUM0 = K.l2 + 1.6, FANG0 = K.l3 - .1, PECH0 = K.l3 + 1.4,
  FLUG0 = K.l4 - .1, LAND = K.l4 + 1.3, SPRUCH0 = K.l5 + 1.1, END0 = K.l7 - .2;
hinten.forEach((p, i) => { p.rise = WALD0 + i * .12; p.fold = END0; });
vorne.forEach((p, i) => { p.rise = WALD0 + .4 + i * .12; p.fold = END0; });
faenger.rise = FANG0; faenger.fold = FLUG0 - .2;
spruch.rise = SPRUCH0; spruch.fold = END0; logo.rise = END0 + .5; wds.rise = END0 + .3;
window.EV = [{ t: OPEN0, type: 'creak' }, ...B.pops.filter(p => p.rise < 1e8).map(p => ({ t: p.rise, type: 'pop' })),
  { t: BAUM0, type: 'pop' }, { t: PECH0, type: 'splat' }, { t: LAND, type: 'splat' }, { t: SPRUCH0 + .2, type: 'pling' }];

const CAM = track([
  [0, [.05, .78, .44, .05, .0, .155]], [OPEN0 - .2, [.05, .76, .46, .05, .0, .155]],
  [WALD0 + 1.2, [0, .19, .85, 0, .06, .13]],                     // Wald
  [PECH0 + .2, [.05, .15, .7, .05, .075, .16]],                // Vogelfänger streicht Pech auf den Zweig
  [LAND - .3, [.02, .13, .55, .02, .085, .17]],                  // Vogel fliegt an
  [LAND + 1.4, [.045, .115, .4, .045, .1, .17]],                 // klebt fest (Makro)
  [SPRUCH0 + .6, [0, .16, .76, 0, .075, .19]],             // Schild + Vogel
  [END0 + 1.2, [0, .2, .82, 0, .06, .2]], [DUR, [0, .2, .8, 0, .06, .2]],
]);

window.DUR = DUR;
window.render = t => {
  const kB = back(seg(t, BAUM0, BAUM0 + .45), 1.7) * (1 - eio(seg(t, END0, END0 + .4)));
  zeige(BAUM, t >= PECH0 ? 'pech' : 'leer', BX, 0, BZ, kB);
  // Vogel: Anflug im Bogen mit Flügelschlag → Landung → klebt und zappelt
  const kV = 1 - eio(seg(t, END0, END0 + .4));
  if (t < FLUG0 || kV <= .002) zeige(VOGEL, null);
  else if (t < LAND) {
    const u = seg(t, FLUG0, LAND), e = eio(u);
    const x = lerp(-.17, SITZ[0], e), y = lerp(.19, SITZ[1], e) + Math.sin(Math.PI * u) * .03, z = lerp(.2, SITZ[2], e);
    zeige(VOGEL, Math.floor(t * 9) % 2 ? 'auf' : 'ab', x, y, z, 1);
  } else {
    const st = t - LAND, zapp = st > .5 && st < 4.5 && Math.floor(t * 7) % 2 === 0;
    const pose = st < .5 ? 'sitz' : zapp ? 'zappel' : 'angst';
    zeige(VOGEL, pose, SITZ[0] + (zapp ? .001 : 0), SITZ[1], SITZ[2], kV);
  }
  renderBasis(t, CAM, OPEN0);
};
window.READY = true;
