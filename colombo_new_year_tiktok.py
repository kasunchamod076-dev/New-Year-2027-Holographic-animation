#!/usr/bin/env python3
"""
colombo, one minute before midnight (9:16 TikTok Portrait Edition)
=================================================================
a cinematic FPV drone reel over the lotus tower (nelum kuluna),
dense 360-degree colombo skyline, clean 4-lane road with slow traffic,
white podium spotlights & upward sky beams, beira lake,
a jet ski flying the waving sri lankan flag,
and citywide "happynewyear" text fireworks.
no external files: everything is embedded inside this single Python script.

    python colombo_new_year.py       opens a window and there it is

    F or a double click: full screen    Esc: back    R: replay    Space: pause

It needs Python 3.8 or newer and a browser, nothing else. Nothing gets installed.

Built by Kasun Chamod.
"""
import base64, json, os, shutil, subprocess, sys, webbrowser, zlib
from pathlib import Path

HOME = Path.home() / ".python-flowers" / "colombo-tiktok"


def flag_data():
    """decompress embedded 84x42 official Sri Lankan flag RGB bytes"""
    raw = zlib.decompress(base64.b85decode("".join(SL_FLAG_B85.split())))
    return json.dumps(list(raw), separators=(",", ":"))


def page():
    """the scene, font, and flag data, all in one standalone page"""
    HOME.mkdir(parents=True, exist_ok=True)
    out = HOME / "colombo_tiktok.html"
    out.write_text(
        SHELL.replace("/*LETTERS*/", "".join(LETTERS.split()))
        .replace("/*SCENE*/", SCENE)
        .replace("/*FLAG_RGB*/", flag_data()),
        encoding="utf-8",
    )
    return out.as_uri()


def window(url):
    """a window of its own if there is Chrome or Edge, otherwise a tab in your browser"""
    folders = [os.environ.get(k, "") for k in ("ProgramFiles", "ProgramFiles(x86)", "LocalAppData")]
    spots = [
        f + p
        for f in folders
        if f
        for p in (r"\Google\Chrome\Application\chrome.exe", r"\Microsoft\Edge\Application\msedge.exe")
    ]
    spots.append("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    spots += [shutil.which(n) or "" for n in ("google-chrome", "chromium", "chromium-browser", "microsoft-edge")]
    for spot in spots:
        if spot and Path(spot).exists():
            return subprocess.Popen([spot, "--app=" + url, "--window-size=540,960"], stdout=-3, stderr=-3)
    webbrowser.open(url)


# ======================================================================================
#  the scene. this is what you watch, drawn by your graphics card
# ======================================================================================
SCENE = r"""// ------------------------------------------------------------
//  colombo, one minute before midnight
//  pure points of light:
//  - Nelum Kuluna (exact real engineering 1.24:1 pod H/W ratio,
//    30m->16m tapered shaft, 36m wide x 45m tall 32-petal crown)
//  - White circular podium lights & upward sky searchlight beams
//  - Dense 3-tier 360° Colombo skyline (Altair, WTC, Mall Podium, Port City)
//  - Beira Lake reflections + Jet ski w/ waving Sri Lankan flag
//  - Citywide "happynewyear" text fireworks (93 shells!)
//  - Luxury calligraphy + serif "Happy New Year 2027"
//  built by kasun chamod
// ------------------------------------------------------------
const cv = document.getElementById('gl');
const gl = cv.getContext('webgl2', {antialias: false, alpha: false, preserveDrawingBuffer: true});
gl.getExtension('EXT_color_buffer_float');
const TAU = Math.PI * 2, GOLDEN = Math.PI * (3 - Math.sqrt(5)), WISH = 'happynewyear';
const LOOP = 34.0;
const rnd = (s => () => (s = Math.imul(s ^ s >>> 15, 2246822519) + 0x9e3779b9 | 0, ((s ^ s >>> 13) >>> 0) / 4294967296))(20270101);
const mix = (a, b, t) => a + (b - a) * t, clamp = (x, a, b) => Math.min(Math.max(x, a), b);
const smooth = (a, b, x) => (x = clamp((x - a) / (b - a), 0, 1), x * x * (3 - 2 * x));
const easeIO = t => (t = clamp(t, 0, 1), t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);

// ============================================================
//  1. THE LOTUS TOWER (NELUM KULUNA) — EXACT REAL PROPORTIONS
//     Engineering spec: 356m total, shaft 30m->16m, pod 36m dia x 45m H (1.24:1!)
// ============================================================
const TH = 2.08;
const lotus = [];
const pushL = (x, y, z, glow, part) => lotus.push(x, y, z, glow, rnd(), rnd(), y / TH, part);

const stemR = y => {
  if (y < 0.28) return mix(0.090, 0.060, Math.pow(clamp((y - 0.14) / 0.14, 0, 1), 0.62));
  if (y < 1.02) return mix(0.060, 0.045, Math.pow((y - 0.28) / 0.74, 0.90));
  return mix(0.045, 0.056, clamp((y - 1.02) / 0.06, 0, 1));
};

// 1a) Circular illuminated podium + crisp WHITE spotlight rings
for (let i = 0; i < 4200; i++) {
  const a = rnd() * TAU, rr = mix(0.092, 0.305, Math.pow(rnd(), 0.72));
  pushL(Math.cos(a) * rr, 0.105 + (rnd() - 0.5) * 0.004, Math.sin(a) * rr, 0.26 + 0.22 * rnd(), 0);
}
for (let k = 0; k < 36; k++) {
  const a = (k / 36) * TAU;
  for (const [r, yy, g] of [[0.312, 0.025, 2.2], [0.296, 0.114, 2.1], [0.228, 0.114, 1.9], [0.148, 0.114, 1.8]]) {
    for (let j = 0; j < 10; j++) pushL(Math.cos(a) * r + (rnd() - 0.5) * 0.008, yy + (rnd() - 0.5) * 0.006, Math.sin(a) * r + (rnd() - 0.5) * 0.008, g, 7);
  }
}
for (const [r, yy, cnt] of [[0.318, 0.012, 380], [0.268, 0.012, 320], [0.185, 0.012, 240], [0.304, 0.112, 360]]) {
  for (let i = 0; i < cnt; i++) { const a = (i / cnt) * TAU; pushL(Math.cos(a) * r, yy, Math.sin(a) * r, 1.35, 7); }
}
for (let k = 0; k < 24; k++) {
  const a = (k / 24) * TAU;
  for (let i = 0; i < 30; i++) pushL(Math.cos(a) * 0.282, mix(0.004, 0.104, i / 29), Math.sin(a) * 0.282, 0.68 + 0.24 * rnd(), 0);
}
const SCALLOPS = 28;
for (let i = 0; i < 1680; i++) {
  const t = i / 1680, a = t * TAU, wave = Math.abs(Math.sin(t * SCALLOPS * Math.PI));
  pushL(Math.cos(a) * (0.295 + 0.009 * wave), 0.104 + 0.014 * Math.pow(wave, 0.7), Math.sin(a) * (0.295 + 0.009 * wave), 1.25 + 0.50 * wave, 0);
}
for (const [r, y0, y1, n] of [[0.286, 0.012, 0.095, 2400], [0.222, 0.008, 0.088, 1400]]) {
  for (let i = 0; i < n; i++) {
    const a = rnd() * TAU, row = Math.floor(rnd() * 4);
    const y = mix(y0, y1, (row + 0.5) / 4) + (rnd() - 0.5) * 0.008;
    pushL(Math.cos(a) * r, y, Math.sin(a) * r, (0.44 + 0.58 * rnd()) * ((Math.sin(a * 24) > -0.25 || rnd() < 0.55) ? 1 : 0.35), 0);
  }
}
for (let i = 0; i < 1200; i++) {
  const a = rnd() * TAU, v = rnd(), y = mix(0.106, 0.150, v), r = mix(0.132, 0.090, v);
  pushL(Math.cos(a) * r, y, Math.sin(a) * r, 0.72 + 0.42 * rnd(), 0);
}

// 1b) Green tapered cylindrical stem ("kada kotasa", part = 1)
for (let i = 0; i < 21000; i++) {
  const v = rnd(), y = mix(0.135, 1.065, v), a = rnd() * TAU;
  const r = stemR(y) * (1 + 0.014 * Math.cos(a * 16));
  pushL(Math.cos(a) * r + (rnd() - 0.5) * 0.0014, y + (rnd() - 0.5) * 0.002, Math.sin(a) * r + (rnd() - 0.5) * 0.0014, 0.56 + 0.46 * rnd(), 1);
}
for (let k = 0; k < 16; k++) {
  const a = (k / 16) * TAU;
  for (let i = 0; i < 200; i++) { const y = mix(0.14, 1.06, i / 199), r = stemR(y) * 1.020; pushL(Math.cos(a) * r, y, Math.sin(a) * r, 0.90 + 0.22 * rnd(), 1); }
}
for (const [yC, rC, nC, gC, pt] of [[1.036, 0.062, 260, 1.12, 1], [1.056, 0.070, 360, 1.62, 6], [1.076, 0.064, 260, 1.02, 1], [1.094, 0.056, 220, 0.92, 1]]) {
  for (let i = 0; i < nC; i++) { const a = (i / nC) * TAU; pushL(Math.cos(a) * rC, yC, Math.sin(a) * rC, gC, pt); }
}
for (let k = 0; k < 32; k++) { const a = (k / 32) * TAU; pushL(Math.cos(a) * 0.068, 1.064, Math.sin(a) * 0.068, 1.68, 6); }

// 1c) Flared chalice/calyx bowl (part = 2)
for (let i = 0; i < 5200; i++) {
  const v = rnd(), y = mix(1.085, 1.215, v), a = rnd() * TAU;
  const r = mix(0.055, 0.118, Math.pow(v, 0.68)) * (1 + 0.025 * Math.cos(a * 16));
  pushL(Math.cos(a) * r, y, Math.sin(a) * r, 0.62 + 0.42 * rnd(), 2);
}
for (let k = 0; k < 16; k++) {
  const a = (k / 16) * TAU;
  for (let i = 0; i < 38; i++) { const v = i / 37, y = mix(1.088, 1.215, v), r = mix(0.057, 0.120, Math.pow(v, 0.68)); pushL(Math.cos(a) * r, y, Math.sin(a) * r, 1.04, 2); }
}

// 1d) Exact real 1.24:1 H/W Nelum Kuluna 32-petal lotus bud (part = 3)
function realLotusRadius(v) {
  const pts = [[0.00, 0.064], [0.18, 0.104], [0.40, 0.132], [0.56, 0.139], [0.74, 0.132], [0.88, 0.114], [1.00, 0.094]];
  const vc = clamp(v, 0, 1);
  for (let i = 0; i < pts.length - 1; i++) {
    const [t0, r0] = pts[i], [t1, r1] = pts[i + 1];
    if (vc <= t1) { const f = (vc - t0) / (t1 - t0); return mix(r0, r1, f * f * (3 - 2 * f)); }
  }
  return 0.094;
}
function lotusCrownTier(count, phase, y0, h, radScale, radOffset, halfAng, archCount, bodyFill) {
  const petalPt = (p, v, u) => {
    const c = (p / count) * TAU + phase;
    const width = Math.pow(Math.sin(Math.pow(clamp(v, 0.002, 0.998), 0.56) * Math.PI), 0.56);
    const a = c + u * halfAng * width;
    const baseR = realLotusRadius(clamp((y0 + v * h - 1.155) / 0.343, 0, 1));
    const r = baseR * radScale + radOffset + (1 - u * u) * 0.014 * Math.sin(v * Math.PI);
    return [Math.cos(a) * r, y0 + v * h, Math.sin(a) * r];
  };
  for (let p = 0; p < count; p++) {
    for (let i = 0; i < bodyFill; i++) { const [x, y, z] = petalPt(p, rnd(), rnd() * 2 - 1); pushL(x, y, z, 0.14 + 0.13 * rnd(), 3); }
    for (let i = 0; i < 46; i++) {
      const v = i / 45;
      for (const u of [-0.99, 0.99]) { const [x, y, z] = petalPt(p, v, u); pushL(x, y, z, 1.48 + 0.32 * Math.sin(v * Math.PI * 0.85), 3); }
    }
    for (let i = 0; i < 30; i++) { const v = i / 29, [x, y, z] = petalPt(p, v, 0.0); pushL(x, y, z, 1.14 + 0.24 * v, 3); }
    for (let rIdx = 1; rIdx <= archCount; rIdx++) {
      const frac = rIdx / (archCount + 0.35), vStart = 0.04 + frac * 0.56, vSpan = (0.34 + 0.10 * (1 - frac)) * (1 - 0.16 * frac);
      for (let s = 0; s <= 22; s++) {
        const u = (s / 22) * 2 - 1, v = clamp(vStart + vSpan * (1 - Math.abs(u) * 0.86), 0.02, 0.98);
        const [x, y, z] = petalPt(p, v, u * 0.96); pushL(x, y, z, 0.94 + 0.54 * (1 - Math.abs(u) * 0.42), 3);
      }
    }
  }
}
lotusCrownTier(16, 0.0,           1.155, 0.295, 1.00, 0.003, 0.212, 5, 118);
lotusCrownTier(16, Math.PI / 16,  1.210, 0.288, 0.98, 0.007, 0.205, 5, 128);
lotusCrownTier(16, 0.0,           1.315, 0.183, 0.94, 0.004, 0.196, 4,  88);

// 1e) Dark upper observation cap + 1f) stepped golden spire
for (let i = 0; i < 2600; i++) {
  const v = rnd(), y = mix(1.480, 1.585, v), a = rnd() * TAU, r = mix(0.082, 0.044, Math.pow(v, 0.72));
  pushL(Math.cos(a) * r, y, Math.sin(a) * r, 0.36 + 0.30 * rnd(), 2);
}
for (let k = 0; k < 28; k++) {
  const a = (k / 28) * TAU;
  pushL(Math.cos(a) * 0.072, 1.555, Math.sin(a) * 0.072, 1.62, 7);
  pushL(Math.cos(a) * 0.046, 1.592, Math.sin(a) * 0.046, 1.48, 7);
}
for (const [y0, y1, r0, r1, n, g] of [
  [1.585, 1.755, 0.024, 0.016, 1350, 1.25], [1.755, 1.772, 0.028, 0.028, 380, 1.82],
  [1.772, 1.930, 0.013, 0.008, 980, 1.38], [1.930, 1.950, 0.016, 0.016, 280, 1.88], [1.950, 2.080, 0.007, 0.0026, 860, 1.55],
]) {
  for (let i = 0; i < n; i++) { const v = rnd(), y = mix(y0, y1, v), a = rnd() * TAU, r = mix(r0, r1, v); pushL(Math.cos(a) * r, y, Math.sin(a) * r, g * (0.72 + 0.45 * rnd()), 4); }
}
for (let i = 0; i < 200; i++) {
  const a = rnd() * TAU, b = rnd() * Math.PI, rr = 0.010 * Math.pow(rnd(), 0.55);
  pushL(Math.cos(a) * Math.sin(b) * rr, TH + Math.cos(b) * rr, Math.sin(a) * Math.sin(b) * rr, 2.35, 4);
}
for (let k = 0; k < 16; k++) { const a = (k / 16) * TAU; pushL(Math.cos(a) * 0.088, 1.505, Math.sin(a) * 0.088, 1.72, 4); }

// ============================================================
//  2. VERTICAL "SRI LANKA" TEXT ON THE GREEN STEM (TOP -> BOTTOM)
// ============================================================
function buildVerticalStemText(word) {
  const pts = [], c = document.createElement('canvas'); c.width = 160; c.height = 160;
  const ctx = c.getContext('2d', {willReadFrequently: true});
  const chars = [...word], yTop = 0.99, yBot = 0.22;
  const sr = (s => () => (s = Math.imul(s ^ s >>> 15, 2246822519) + 0x9e3779b9 | 0, ((s ^ s >>> 13) >>> 0) / 4294967296))(202711);
  for (let idx = 0; idx < chars.length; idx++) {
    if (chars[idx] === ' ') continue;
    ctx.fillStyle = '#000'; ctx.fillRect(0, 0, c.width, c.height);
    ctx.fillStyle = '#fff'; ctx.font = 'bold 138px "Segoe UI", "DejaVu Sans Mono", Arial, sans-serif';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(chars[idx], 80, 84);
    const img = ctx.getImageData(0, 0, c.width, c.height).data, lit = [];
    for (let py = 0; py < c.height; py += 2) for (let px = 0; px < c.width; px += 2) if (img[(py * c.width + px) * 4] > 120) lit.push(px, py);
    const yCenter = mix(yTop, yBot, idx / (chars.length - 1)), charH = 0.062, nLit = lit.length / 2, samples = Math.min(260, Math.max(130, nLit));
    for (const faceAng of [0, Math.PI]) {
      for (let s = 0; s < samples; s++) {
        const k = Math.floor(sr() * nLit) * 2, lx = (lit[k] - 80) / 140, ly = (80 - lit[k + 1]) / 140;
        const y = yCenter + ly * charH, r = stemR(y) * 1.052, ang = faceAng + lx * 0.78;
        pts.push(Math.sin(ang) * r, y, Math.cos(ang) * r, 1.35 + 0.35 * sr(), sr(), sr(), y / TH, 5);
      }
    }
  }
  return pts;
}
const stemTextPts = buildVerticalStemText('SRI LANKA');
for (let i = 0; i < stemTextPts.length; i++) lotus.push(stemTextPts[i]);

// ============================================================
//  3. DENSE 3-TIER 360° COLOMBO SKYLINE (100+ 4-wall towers!)
// ============================================================
const city = [];
const dotC = (x, y, z, size, r, g, b, kind = 0) => city.push(x, y, z, size, r, g, b, kind);

const ROAD_Z = -0.56, ROAD_HW = 0.22, ROAD_X0 = -5.4, ROAD_X1 = 5.4;

function building(cx, z, w, h, opts = {}) {
  const {d = 0.24, skewTop = 0, style = 'warm', winDen = 0.70, edge = 0.92, crane = false, beacon = false, setback = false, diagrid = false, bands = true, allWalls = true, yBase = 0.014, rot = 0} = opts;
  // HARD GUARANTEE: never place ANY building overlapping the straight 4-lane road corridor!
  const halfExtentZ = Math.abs(Math.sin(rot)) * w * 0.5 + Math.abs(Math.cos(rot)) * d * 0.5;
  if (z + halfExtentZ > ROAD_Z - ROAD_HW - 0.14 && z - halfExtentZ < ROAD_Z + ROAD_HW + 0.14) return;
  const cr = Math.cos(rot), sr = Math.sin(rot);
  const putW = (lx, ly, lz, sz, r, g, b, k) => dotC(cx + lx * cr - lz * sr, ly, z + lx * sr + lz * cr, sz, r, g, b, k);
  const xAt = y => skewTop * clamp((y - yBase) / h, 0, 1);
  const wAt = y => (setback && y > yBase + h * 0.72 ? w * 0.68 : w);
  const dAt = y => (setback && y > yBase + h * 0.72 ? d * 0.72 : d);
  const fl = Math.max(5, Math.floor(h / 0.023));
  const pal = () => {
    if (style === 'altair') return rnd() < 0.72 ? [1.58, 1.28, 0.85] : [0.80, 1.00, 1.45];
    if (style === 'wtc') return rnd() < 0.76 ? [1.45, 1.48, 1.62] : [1.65, 1.22, 0.62];
    if (style === 'blue') return rnd() < 0.80 ? [0.28, 0.74, 1.70] : [1.48, 1.08, 0.50];
    if (style === 'brightBlue') return rnd() < 0.88 ? [0.24, 0.70, 1.92] : [0.95, 1.08, 1.58];
    if (style === 'cool') return rnd() < 0.68 ? [0.60, 0.90, 1.54] : [1.52, 1.05, 0.48];
    if (style === 'roseWarm') return rnd() < 0.72 ? [1.58, 0.76, 0.48] : [1.48, 1.14, 0.68];
    if (style === 'darkGlass') return rnd() < 0.62 ? [0.54, 0.82, 1.38] : [1.65, 1.08, 0.45];
    if (style === 'podium') return rnd() < 0.86 ? [1.90, 1.35, 0.64] : [0.95, 1.18, 1.48];
    if (style === 'emerald') return rnd() < 0.62 ? [0.30, 1.32, 0.95] : [1.55, 1.15, 0.52];
    return rnd() < 0.82 ? [1.62, 0.96, 0.38] : [0.74, 0.94, 1.40];
  };
  for (let i = 0; i < fl; i++) {
    const y = yBase + 0.015 + i * 0.023; if (y > yBase + h - 0.008) break;
    const x0 = xAt(y), ww = wAt(y), dd = dAt(y);
    const colsF = Math.max(3, Math.floor(ww / 0.022)), colsS = Math.max(2, Math.floor(dd / 0.028));
    for (const fz of (allWalls ? [0.5, -0.5] : [0.5])) {
      for (let j = 0; j < colsF; j++) {
        if (rnd() > winDen * (fz > 0 ? 1.0 : 0.78)) continue;
        const [r, g, b] = pal(), s = 0.78 + 0.74 * rnd();
        putW(x0 + ((j + 0.5) / colsF - 0.5) * ww * 0.90, y, fz * dd, fz > 0 ? 2.0 + 0.75 * Math.min(s, 1.2) : 1.75, r * s, g * s, b * s, 0);
      }
    }
    if (allWalls) for (const fx of [-0.5, 0.5]) for (let j = 0; j < colsS; j++) {
      if (rnd() > winDen * 0.72) continue;
      const [r, g, b] = pal(), s = 0.70 + 0.62 * rnd();
      putW(x0 + fx * ww, y, ((j + 0.5) / colsS - 0.5) * dd * 0.88, 1.76, r * s, g * s, b * s, 0);
    }
    if (bands && i % 3 === 0) {
      const bn = Math.max(5, Math.floor(ww * 42));
      for (let b = 0; b <= bn; b++) {
        const lx = x0 + (b / bn - 0.5) * ww;
        putW(lx, y, dd * 0.51, 1.50, 0.72, 0.90, 1.22, 1);
        if (allWalls) putW(lx, y, -dd * 0.51, 1.38, 0.56, 0.70, 1.00, 1);
      }
    }
  }
  if (diagrid) {
    const diagN = Math.max(4, Math.floor(h / 0.072));
    for (let k = -1; k <= diagN; k++) for (const dir of [-1, 1]) for (let s = 0; s <= 16; s++) {
      const u = s / 16, y = yBase + (k / diagN + u * (1.2 / diagN)) * h; if (y < yBase || y > yBase + h) continue;
      const ww = wAt(y), dd = dAt(y), lx = xAt(y) + dir * (u - 0.5) * ww * 0.96;
      putW(lx, y, dd * 0.515, 1.85, 1.32, 1.20, 1.02, 1); putW(lx, y, -dd * 0.515, 1.65, 1.15, 1.05, 0.92, 1);
    }
  }
  const er = style === 'wtc' ? 1.35 : style === 'blue' || style === 'brightBlue' || style === 'darkGlass' ? 0.46 : style === 'emerald' ? 0.34 : style === 'altair' || style === 'podium' ? 1.28 : style === 'cool' ? 0.82 : 1.08;
  const eg = style === 'wtc' ? 1.38 : style === 'blue' || style === 'brightBlue' || style === 'darkGlass' ? 0.90 : style === 'emerald' ? 1.24 : style === 'altair' || style === 'podium' ? 1.06 : style === 'cool' ? 0.98 : 0.80;
  const eb = style === 'wtc' ? 1.48 : style === 'blue' || style === 'brightBlue' || style === 'darkGlass' ? 1.68 : style === 'emerald' ? 0.98 : style === 'altair' || style === 'podium' ? 0.80 : style === 'cool' ? 1.54 : 0.50;
  const steps = Math.max(16, Math.floor(h * 115));
  for (let i = 0; i <= steps; i++) {
    const y = mix(yBase, yBase + h, i / steps), x0 = xAt(y), ww = wAt(y), dd = dAt(y);
    for (const sx of [-0.5, 0.5]) for (const sz of [-0.5, 0.5]) putW(x0 + sx * ww, y, sz * dd, 1.88, er * edge, eg * edge, eb * edge, 1);
  }
  const topSteps = Math.max(10, Math.floor(w * 84)), yT = yBase + h, xT = xAt(yT), wT = wAt(yT), dT = dAt(yT);
  for (let i = 0; i <= topSteps; i++) {
    const t = i / topSteps - 0.5;
    putW(xT + t * wT, yT, dT * 0.5, 2.25, er * (edge + 0.35), eg * (edge + 0.35), eb * (edge + 0.35), 1);
    putW(xT + t * wT, yT, -dT * 0.5, 1.95, er * (edge + 0.15), eg * (edge + 0.15), eb * (edge + 0.15), 1);
  }
  for (let i = 0; i <= 8; i++) { const t = i / 8 - 0.5; putW(xT - wT * 0.5, yT, t * dT, 1.9, er * edge, eg * edge, eb * edge, 1); putW(xT + wT * 0.5, yT, t * dT, 1.9, er * edge, eg * edge, eb * edge, 1); }
  for (let i = 0; i <= 12; i++) putW((i / 12 - 0.5) * w, yBase + 0.015, d * 0.52, 2.05, 1.65, 1.25, 0.65, 1);
  if (style === 'brightBlue') for (let i = 0; i < 220; i++) { const y = mix(yBase + 0.02, yBase + h - 0.01, rnd()); putW(xAt(y) + (rnd() - 0.5) * wAt(y) * 0.94, y, dAt(y) * 0.52, 2.6, 0.22, 0.72, 1.78, 0); }
  if (setback) { const ys = yBase + h * 0.72; for (let i = 0; i <= 16; i++) putW(xAt(ys) + (i / 16 - 0.5) * w, ys, d * 0.5, 2.15, er * 1.15, eg * 1.15, eb * 1.15, 1); }
  if (beacon) putW(xT, yT + 0.036, dT * 0.5, 3.4, 2.9, 0.22, 0.16, 4);
  if (crane) {
    const xc = xT - wT * 0.34;
    for (let i = 0; i < 20; i++) putW(xc, yT + i * 0.0085, dT * 0.5, 1.9, 1.40, 1.05, 0.68, 1);
    for (let i = -9; i <= 18; i++) putW(xc + i * 0.010, yT + 0.17, dT * 0.5, 1.9, 1.40, 1.05, 0.68, 1);
    putW(xc, yT + 0.18, dT * 0.5, 3.0, 2.9, 0.22, 0.16, 4);
  }
}

building(-3.45, -1.24, 0.26, 0.42, {style: 'warm', winDen: 0.68});
building(-3.04, -1.14, 0.29, 0.48, {style: 'cool', winDen: 0.70});
building(-2.66, -1.32, 0.24, 0.30, {style: 'warm', winDen: 0.64});
building(-2.28, -1.12, 0.125, 0.66, {style: 'altair', skewTop: 0.17, winDen: 0.76, diagrid: true, edge: 1.08});
building(-2.05, -1.12, 0.118, 0.69, {style: 'altair', winDen: 0.78, edge: 1.08, beacon: true});
building(-1.74, -1.10, 0.21, 0.30, {style: 'warm', winDen: 0.70});
building(-1.46, -1.28, 0.24, 0.25, {style: 'warm', winDen: 0.60});
building(-1.22, -1.16, 0.20, 0.40, {style: 'cool', winDen: 0.68});
building(-0.98, -1.22, 0.18, 0.46, {style: 'darkGlass', winDen: 0.70});
building(-0.74, -1.12, 0.13, 0.66, {style: 'cool', winDen: 0.74, edge: 0.96, beacon: true});
building(-0.50, -1.16, 0.165, 0.88, {style: 'darkGlass', winDen: 0.76, setback: true, edge: 1.02, beacon: true});
building(-0.30, -1.28, 0.145, 0.48, {style: 'warm', winDen: 0.64});
building(0.46, -1.28, 0.24, 0.22, {style: 'warm', winDen: 0.60});
building(0.76, -1.16, 0.22, 0.40, {style: 'cool', winDen: 0.68});
building(1.02, -1.24, 0.18, 0.34, {style: 'roseWarm', winDen: 0.65});
building(1.48, -1.12, 0.54, 0.22, {style: 'podium', d: 0.30, winDen: 0.88, edge: 1.12});
building(1.62, -1.28, 0.27, 0.78, {style: 'darkGlass', d: 0.26, winDen: 0.76, edge: 0.98, beacon: true});
building(2.04, -1.18, 0.20, 0.42, {style: 'warm', winDen: 0.68});
building(2.30, -1.10, 0.22, 0.30, {style: 'brightBlue', winDen: 0.80, edge: 1.02});
building(2.58, -1.22, 0.24, 0.28, {style: 'cool', winDen: 0.64});
building(2.88, -1.16, 0.17, 0.44, {style: 'warm', winDen: 0.68});
building(3.22, -1.12, 0.22, 0.60, {style: 'cool', winDen: 0.72, edge: 0.92, crane: true});
building(3.58, -1.24, 0.26, 0.36, {style: 'warm', winDen: 0.62});
building(1.92, -1.98, 0.145, 0.52, {style: 'wtc', d: 0.145, winDen: 0.74, edge: 1.05, beacon: true});
building(2.14, -1.98, 0.145, 0.52, {style: 'wtc', d: 0.145, winDen: 0.74, edge: 1.05, beacon: true});

const ringStyles = ['cool', 'warm', 'darkGlass', 'blue', 'roseWarm', 'emerald', 'altair', 'wtc'];
for (let k = 0; k < 24; k++) {
  const a = (k / 24) * TAU, dist = 1.12 + 0.34 * rnd(), bx = Math.cos(a) * dist, bz = Math.sin(a) * dist;
  if (bz > 0.22 && Math.abs(bx) < 2.2) continue; if (Math.hypot(bx, bz) < 0.96) continue;
  if (Math.abs(bz + 0.56) < 0.44) continue; // keep straight road 100% clear!
  building(bx, bz, 0.14 + 0.10 * rnd(), 0.14 + 0.26 * rnd(), {d: 0.14 + 0.10 * rnd(), style: ringStyles[(k + 1) % ringStyles.length], winDen: 0.68, edge: 0.88, bands: true, allWalls: true, beacon: k % 4 === 0, rot: a + Math.PI * 0.5});
}
for (let k = 0; k < 36; k++) {
  const a = (k / 36) * TAU, dist = 1.68 + 0.62 * rnd(), bx = Math.cos(a) * dist, bz = Math.sin(a) * dist;
  if (bz > 0.35 && Math.abs(bx) < 3.4) continue; if (Math.hypot(bx, bz) < 1.50) continue;
  if (Math.abs(bz + 0.56) < 0.46) continue; // keep straight road 100% clear!
  building(bx, bz, 0.17 + 0.13 * rnd(), 0.20 + 0.44 * rnd(), {d: 0.16 + 0.12 * rnd(), style: ringStyles[k % ringStyles.length], winDen: 0.66, edge: 0.86, bands: true, allWalls: true, beacon: k % 3 === 0, rot: a + Math.PI * 0.5});
}
for (let k = 0; k < 44; k++) {
  const a = (k / 44) * TAU + 0.06, dist = 2.65 + 1.35 * rnd(), bx = Math.cos(a) * dist, bz = Math.sin(a) * dist;
  if (bz > 0.55 && Math.abs(bx) < 4.6) continue;
  if (Math.abs(bz + 0.56) < 0.48) continue; // keep straight road 100% clear!
  building(bx, bz, 0.20 + 0.20 * rnd(), 0.18 + 0.52 * rnd(), {d: 0.18 + 0.16 * rnd(), style: ringStyles[(k + 3) % ringStyles.length], winDen: 0.60, edge: 0.80, bands: true, allWalls: true, beacon: k % 4 === 0, rot: a + Math.PI * 0.5});
}
for (const side of [-1, 1]) for (let i = 0; i < 8; i++) {
  building(side * (2.6 + i * 0.38), -1.08 - 0.55 * rnd(), 0.22 + 0.12 * rnd(), 0.18 + 0.36 * rnd(), {d: 0.20, style: ringStyles[(i + (side > 0 ? 2 : 5)) % ringStyles.length], winDen: 0.64, edge: 0.82, bands: true, allWalls: true, beacon: i % 3 === 0});
}
for (let k = 0; k < 20; k++) {
  const a = (k / 20) * TAU; if (Math.sin(a) > 0.28 && Math.abs(Math.cos(a)) < 0.88) continue;
  for (let r = 0.44; r < 4.8; r += 0.11) {
    const px_ = Math.cos(a) * r, pz_ = Math.sin(a) * r;
    if (Math.abs(pz_ + 0.56) < 0.28) continue; // keep straight road asphalt crisp & clean!
    dotC(px_, 0.022, pz_, 2.3, 1.62, 1.12, 0.52, 3);
  }
}
for (let i = 0; i < 7500; i++) {
  const a = rnd() * TAU, rr = 0.48 + 4.4 * Math.sqrt(rnd()), x = Math.cos(a) * rr, z = Math.sin(a) * rr;
  if (z > 0.50 && Math.abs(x) < 4.2) continue;
  if (Math.abs(z + 0.56) < 0.27) continue;
  const warm = rnd() < 0.72; dotC(x, 0.015, z, 1.75, warm ? 1.42 : 0.68, warm ? 0.92 : 0.98, warm ? 0.38 : 1.50, 0);
}
// ============================================================
//  3b. REALISTIC STRAIGHT 4-LANE ROAD (D. R. Wijewardena Mawatha!)
//      Authentic Sri Lankan markings: dark asphalt, solid white edges,
//      broken white lane dividers, central concrete median, zebra crossings,
//      warm-white streetlights — NO neon/disco colors!
// ============================================================
// (ROAD_Z, ROAD_HW, ROAD_X0, ROAD_X1 declared above building())
// Subtle charcoal asphalt road bed
for (let i = 0; i < 4200; i++) {
  const rx = mix(ROAD_X0, ROAD_X1, rnd());
  const rz = ROAD_Z + (rnd() * 2 - 1) * ROAD_HW;
  const g = 0.14 + 0.08 * rnd();
  dotC(rx, 0.008, rz, 1.85, g * 0.96, g * 0.98, g * 1.04, 0);
}
// Continuous SOLID WHITE outer edge lines
for (let x = ROAD_X0; x <= ROAD_X1; x += 0.032) {
  for (const sgn of [-1, 1]) {
    dotC(x, 0.012, ROAD_Z + sgn * (ROAD_HW - 0.008), 1.75, 1.52, 1.54, 1.56, 1);
  }
}
// Central concrete median divider + crisp double white center lines
for (let x = ROAD_X0; x <= ROAD_X1; x += 0.036) {
  dotC(x, 0.014, ROAD_Z, 1.75, 0.42, 0.43, 0.45, 1);
  dotC(x, 0.012, ROAD_Z - 0.016, 1.65, 1.48, 1.48, 1.46, 1);
  dotC(x, 0.012, ROAD_Z + 0.016, 1.65, 1.48, 1.48, 1.46, 1);
}
// Broken (dashed) WHITE lane divider lines separating same-direction lanes
for (let x = ROAD_X0; x <= ROAD_X1; x += 0.34) {
  for (let d = 0; d < 0.16; d += 0.028) {
    dotC(x + d, 0.012, ROAD_Z - 0.114, 1.75, 1.52, 1.54, 1.56, 1);
    dotC(x + d, 0.012, ROAD_Z + 0.114, 1.75, 1.52, 1.54, 1.56, 1);
  }
}
// Crisp WHITE zebra pedestrian crossings near Lotus Tower entrance
for (const zx of [-0.92, 0.92]) {
  for (let zOff = -ROAD_HW + 0.022; zOff <= ROAD_HW - 0.022; zOff += 0.032) {
    if (Math.abs(zOff) < 0.024) continue; // skip median
    for (let dx = -0.065; dx <= 0.065; dx += 0.022) {
      dotC(zx + dx, 0.013, ROAD_Z + zOff, 1.72, 1.55, 1.56, 1.58, 1);
    }
  }
}
// Subtle directional lane arrows (Sri Lanka LEFT-hand traffic: +X on north/far side, -X on south/near side!)
for (const ax of [-2.4, -0.25, 2.2]) {
  for (const [lz, dir] of [[ROAD_Z - 0.065, 1], [ROAD_Z - 0.162, 1], [ROAD_Z + 0.065, -1], [ROAD_Z + 0.162, -1]]) {
    for (let s = 0; s < 5; s++) dotC(ax - dir * s * 0.016, 0.013, lz, 1.45, 1.32, 1.34, 1.36, 1);
    dotC(ax + dir * 0.016, 0.013, lz - 0.012, 1.45, 1.32, 1.34, 1.36, 1);
    dotC(ax + dir * 0.016, 0.013, lz + 0.012, 1.45, 1.32, 1.34, 1.36, 1);
  }
}
// Clean concrete sidewalks & natural warm-white highway streetlights along both curbs (NO rainbow colors!)
for (let x = ROAD_X0 + 0.3; x <= ROAD_X1 - 0.3; x += 0.56) {
  for (const sgn of [-1, 1]) {
    const lz = ROAD_Z + sgn * (ROAD_HW + 0.032);
    for (let h = 0; h < 6; h++) dotC(x, 0.012 + h * 0.018, lz, 1.35, 0.58, 0.58, 0.56, 1);
    dotC(x, 0.120, lz - sgn * 0.025, 2.6, 1.55, 1.42, 1.18, 3); // neutral warm-white street lamp
  }
}

// ============================================================
//  3c. REALISTIC MOVING VEHICLE FLEET (LEFT-HAND TRAFFIC!)
//      Ferrari, Lamborghini, Sri Lankan Tuk-Tuk (3-wheeler),
//      Motorbikes & Sedans/SUVs — real white headlights & red taillights!
// ============================================================
const traffic = []; // [lx, ly, lz, size, r, g, b, metaA, metaB] -> split into 3 vec4 attributes
const tPos = [], tCol = [], tMeta = []; // tMeta: (laneZ, dir, speed, phase)
function addVeh(laneZ, dir, speed, phase, buildFn) {
  const local = [];
  const vp = (x, y, z, sz, r, g, b) => local.push([x, y, z, sz, r, g, b]);
  buildFn(vp);
  for (const [x, y, z, sz, r, g, b] of local) {
    tPos.push(x * dir, y + 0.012, z * dir, sz);
    tCol.push(r, g, b, 1.0);
    tMeta.push(laneZ, dir, speed, phase);
  }
}
const mkSedan = (cr, cg, cb) => vp => {
  // Body lower shell
  for (let i = -5; i <= 5; i++) for (const sz of [-0.034, 0.034]) vp(i * 0.016, 0.018, sz, 1.75, cr, cg, cb);
  for (let i = -5; i <= 5; i++) vp(i * 0.016, 0.028, 0, 1.80, cr * 0.9, cg * 0.9, cb * 0.9);
  // Roof cabin
  for (let i = -2; i <= 2; i++) for (const sz of [-0.026, 0.026]) vp(i * 0.015, 0.044, sz, 1.65, cr * 0.85, cg * 0.85, cb * 0.85);
  // Wheels
  for (const wx of [-0.055, 0.055]) for (const wz of [-0.036, 0.036]) vp(wx, 0.008, wz, 1.55, 0.35, 0.35, 0.38);
  // Crisp warm-white headlights + subtle road glow beam
  for (const wz of [-0.024, 0.024]) {
    vp(0.088, 0.022, wz, 2.35, 2.0, 1.92, 1.65);
    for (let b = 1; b <= 3; b++) vp(0.088 + b * 0.045, 0.004, wz * 1.1, 2.0, 0.55 / b, 0.52 / b, 0.42 / b);
    vp(-0.088, 0.024, wz, 2.15, 2.1, 0.18, 0.14); // bright red taillights
  }
};
const mkFerrari = () => vp => {
  // Low-slung Rosso Corsa red wedge supercar!
  for (let i = -6; i <= 6; i++) {
    const t = i / 6;
    const hDeck = t > 0.2 ? 0.016 : 0.024;
    for (const sz of [-0.038, -0.018, 0.018, 0.038]) vp(i * 0.016, hDeck, sz, 1.85, 2.05, 0.16, 0.12);
  }
  // Low teardrop cockpit canopy
  for (let i = -2; i <= 1; i++) for (const sz of [-0.024, 0.024]) vp(i * 0.015, 0.036, sz, 1.75, 0.55, 0.58, 0.68);
  // Rear engine deck vents & classic sleek spoiler edge
  for (const sz of [-0.034, 0, 0.034]) vp(-0.098, 0.028, sz, 1.85, 2.15, 0.22, 0.14);
  // Wheels
  for (const wx of [-0.062, 0.060]) for (const wz of [-0.040, 0.040]) vp(wx, 0.008, wz, 1.60, 0.45, 0.45, 0.48);
  // Sharp white headlights + iconic twin round red Ferrari taillights!
  for (const wz of [-0.028, 0.028]) {
    vp(0.102, 0.018, wz, 2.55, 2.3, 2.28, 2.15);
    for (let b = 1; b <= 4; b++) vp(0.102 + b * 0.052, 0.004, wz * 1.15, 2.15, 0.68 / b, 0.66 / b, 0.58 / b);
    vp(-0.104, 0.024, wz, 2.45, 2.6, 0.12, 0.10);
  }
};
const mkLambo = (cr, cg, cb) => vp => {
  // Razor-sharp angular Lamborghini wedge hypercar (Giallo Orion yellow or Bianco pearl!)
  for (let i = -6; i <= 6; i++) {
    const t = i / 6;
    const w = t > 0.35 ? 0.034 : 0.042;
    const y = t > 0.45 ? 0.012 : (t > -0.2 ? 0.022 : 0.026);
    for (const sz of [-w, 0, w]) vp(i * 0.0165, y, sz, 1.9, cr, cg, cb);
  }
  // Steeply raked angular cabin
  vp(0.025, 0.032, 0, 1.75, 0.45, 0.52, 0.62);
  for (const sz of [-0.026, 0.026]) vp(-0.018, 0.036, sz, 1.75, cr * 0.9, cg * 0.9, cb * 0.9);
  // Aggressive raised rear wing spoiler!
  for (let s = -3; s <= 3; s++) vp(-0.105, 0.044, s * 0.013, 1.85, cr * 0.95, cg * 0.95, cb * 0.95);
  for (const sz of [-0.026, 0.026]) vp(-0.098, 0.032, sz, 1.65, 0.4, 0.4, 0.42);
  // Y-headlights + sleek rear LED lightbar!
  for (const wz of [-0.028, 0.028]) {
    vp(0.104, 0.015, wz, 2.6, 2.35, 2.38, 2.45);
    for (let b = 1; b <= 4; b++) vp(0.104 + b * 0.055, 0.004, wz * 1.15, 2.15, 0.72 / b, 0.72 / b, 0.66 / b);
  }
  for (let s = -2; s <= 2; s++) vp(-0.108, 0.024, s * 0.016, 2.25, 2.55, 0.14, 0.10);
};
const mkTukTuk = (cr, cg, cb) => vp => {
  // Iconic Sri Lankan three-wheeler (curved canopy roof + compact triangular front!)
  for (const sz of [-0.024, 0.024]) for (let i = -2; i <= 1; i++) vp(i * 0.018, 0.018, sz, 1.85, cr, cg, cb);
  vp(0.042, 0.018, 0, 1.85, cr, cg, cb);
  // Rounded high canopy roof
  for (let i = -2; i <= 1; i++) for (const sz of [-0.022, 0, 0.022]) vp(i * 0.018, 0.052, sz, 1.78, cr * 0.9, cg * 0.9, cb * 0.9);
  for (const px_ of [-0.036, 0.018]) for (const sz of [-0.023, 0.023]) vp(px_, 0.035, sz, 1.55, cr * 0.85, cg * 0.85, cb * 0.85);
  // Single front wheel + twin rear wheels
  vp(0.044, 0.008, 0, 1.55, 0.35, 0.35, 0.38);
  for (const sz of [-0.026, 0.026]) vp(-0.036, 0.008, sz, 1.55, 0.35, 0.35, 0.38);
  // Single bright front headlight + twin red taillights
  vp(0.052, 0.022, 0, 2.25, 2.0, 1.9, 1.55);
  vp(0.105, 0.004, 0, 1.85, 0.48, 0.44, 0.34);
  for (const sz of [-0.020, 0.020]) vp(-0.046, 0.020, sz, 2.05, 2.1, 0.16, 0.12);
};
const mkBike = () => vp => {
  // Slim motorbike frame + leaning rider + helmet
  vp(0.032, 0.009, 0, 1.55, 0.42, 0.42, 0.46);
  vp(-0.032, 0.009, 0, 1.55, 0.42, 0.42, 0.46);
  for (let i = -2; i <= 2; i++) vp(i * 0.013, 0.022, 0, 1.65, 1.25, 1.28, 1.35);
  vp(-0.005, 0.042, 0, 1.75, 1.45, 1.48, 1.55); // rider torso
  vp(0.006, 0.058, 0, 1.85, 1.85, 1.82, 1.78);  // helmet
  // Crisp headlight + road beam + red tail LED
  vp(0.042, 0.026, 0, 2.35, 2.15, 2.05, 1.75);
  vp(0.095, 0.004, 0, 1.85, 0.52, 0.48, 0.38);
  vp(-0.042, 0.024, 0, 2.10, 2.35, 0.14, 0.10);
};

// Populate all 4 lanes realistically — SMOOTH GENTLE SPEEDS (LEFT-HAND TRAFFIC: +X north, -X south!)
// North fast lane (z = -0.624, +X): Ferrari, Lamborghini, sporty sedan!
addVeh(ROAD_Z - 0.064,  1, 0.42, 0.28, mkFerrari());
addVeh(ROAD_Z - 0.064,  1, 0.46, 0.66, mkLambo(2.15, 1.75, 0.18));
addVeh(ROAD_Z - 0.064,  1, 0.26, 0.48, mkSedan(1.35, 1.38, 1.45));
// North slow lane (z = -0.725, +X): Sedans, Sri Lankan Tuk-Tuks & Motorbike!
addVeh(ROAD_Z - 0.165,  1, 0.21, 0.14, mkSedan(1.05, 1.10, 1.18));
addVeh(ROAD_Z - 0.165,  1, 0.16, 0.36, mkTukTuk(0.28, 1.38, 0.56));
addVeh(ROAD_Z - 0.165,  1, 0.27, 0.54, mkBike());
addVeh(ROAD_Z - 0.165,  1, 0.17, 0.74, mkTukTuk(1.85, 1.48, 0.25));
addVeh(ROAD_Z - 0.165,  1, 0.22, 0.90, mkSedan(1.42, 1.40, 1.36));
// South fast lane (z = -0.496, -X): White Lamborghini, Red Ferrari, sporty SUV!
addVeh(ROAD_Z + 0.064, -1, 0.48, 0.34, mkLambo(2.05, 2.08, 2.15));
addVeh(ROAD_Z + 0.064, -1, 0.43, 0.72, mkFerrari());
addVeh(ROAD_Z + 0.064, -1, 0.25, 0.52, mkSedan(0.68, 0.82, 1.18));
// South slow lane (z = -0.395, -X): Motorbike, Tuk-Tuks & Sedans!
addVeh(ROAD_Z + 0.165, -1, 0.28, 0.18, mkBike());
addVeh(ROAD_Z + 0.165, -1, 0.17, 0.42, mkTukTuk(1.75, 0.32, 0.28));
addVeh(ROAD_Z + 0.165, -1, 0.22, 0.62, mkSedan(1.22, 1.20, 1.15));
addVeh(ROAD_Z + 0.165, -1, 0.26, 0.82, mkBike());
addVeh(ROAD_Z + 0.165, -1, 0.18, 0.94, mkTukTuk(1.92, 1.52, 0.26));
for (let i = 0; i < 6800; i++) {
  const c = Math.floor(rnd() * 46) - 23, x = c * 0.19 + (rnd() - 0.5) * 0.06; if (Math.abs(x) < 0.42) continue;
  const a = rnd() * TAU, r = 0.062 * Math.sqrt(rnd()), z = (x > -2.05 && x < -1.45) ? 0.28 + 0.12 * rnd() : 0.44 + 0.07 * rnd(), underlit = rnd() < 0.38;
  dotC(x + r * Math.cos(a), 0.080 + r * Math.sin(a) * 0.72, z, 2.1, underlit ? 0.46 : 0.08, underlit ? 0.36 : 0.25, underlit ? 0.10 : 0.09, 2);
}
for (let i = -46; i <= 46; i++) {
  const x = i * 0.105, z = (x > -2.05 && x < -1.45) ? 0.52 : 0.62;
  dotC(x, 0.062, z, 4.6, 2.35, 1.28, 0.42, 3);
  for (let k = 0; k < 6; k++) dotC(x, 0.060 * rnd(), z, 2.0, 0.85, 0.46, 0.16, 1);
}

// ============================================================
//  4. JET SKI + RIDER + FOAMING WAKE + WAVING SRI LANKAN FLAG
// ============================================================
const FLAG_W = 84, FLAG_H = 42, FLAG_BYTES = /*FLAG_RGB*/;
const flagPts = [];
for (let py = 0; py < FLAG_H; py++) for (let px = 0; px < FLAG_W; px++) {
  const idx = (py * FLAG_W + px) * 3, r = FLAG_BYTES[idx] / 255, g = FLAG_BYTES[idx + 1] / 255, b = FLAG_BYTES[idx + 2] / 255;
  const boost = Math.max(r, g, b) > 0.65 ? 1.85 : 1.48;
  flagPts.push(px / (FLAG_W - 1), 1.0 - py / (FLAG_H - 1), r * boost, g * boost, b * boost, 1.0);
}
const jetskiPts = [];
const jDot = (x, y, z, sz, r, g, b, k = 0) => jetskiPts.push(x, y, z, sz, r, g, b, k);
for (let i = 0; i < 620; i++) {
  const t = rnd(), halfW = 0.048 * Math.pow(Math.sin(Math.pow(1 - t, 0.72) * Math.PI * 0.92), 0.7);
  const lx = (t - 0.5) * 0.34, side = (rnd() * 2 - 1) * halfW, tilt = t * 0.022;
  if (rnd() < 0.55) {
    const isCyan = Math.abs(side) > halfW * 0.75 && t > 0.18 && t < 0.72, isTrim = Math.abs(side) > halfW * 0.65 || (t > 0.55 && t < 0.75);
    jDot(lx, 0.036 + tilt + (t > 0.5 ? 0.014 * Math.sin((t - 0.5) * Math.PI * 2) : 0), side, 2.15, isCyan ? 0.32 : isTrim ? 1.85 : 1.65, isCyan ? 1.65 : isTrim ? 1.92 : 1.72, isCyan ? 1.95 : isTrim ? 2.05 : 1.85, 0);
  } else jDot(lx, 0.012 + tilt + 0.018 * rnd(), Math.sign(side || 1) * halfW, 1.9, 0.55, 0.65, 0.85, 0);
}
for (let i = 0; i < 18; i++) jDot(0.165, 0.052, (rnd() - 0.5) * 0.025, 2.8, 2.4, 2.35, 2.1, 0);
for (let i = 0; i < 190; i++) {
  const part = rnd();
  if (part < 0.58) { const h = rnd(); jDot(-0.025 + h * 0.032, 0.072 + h * 0.088, (rnd() - 0.5) * 0.032, 2.1, 1.95, 1.55, 0.28, 0); }
  else if (part < 0.80) { const a = rnd() * TAU, b = rnd() * Math.PI; jDot(0.015 + Math.cos(a) * Math.sin(b) * 0.016, 0.178 + Math.cos(b) * 0.017, Math.sin(a) * Math.sin(b) * 0.015, 2.05, 1.65, 1.25, 0.92, 0); }
  else { const t = rnd(); jDot(mix(0.005, 0.068, t), mix(0.132, 0.098, t), (rnd() < 0.5 ? -1 : 1) * 0.020, 1.9, 1.55, 1.18, 0.86, 0); }
}
for (let i = 0; i < 88; i++) { const t = i / 87; jDot(-0.145 - t * 0.042, 0.036 + t * 0.44, 0.0, 2.0, 1.95, 1.65, 0.78, 1); }
jDot(-0.187, 0.486, 0.0, 3.0, 2.4, 2.0, 0.95, 1);
for (let i = 0; i < 1200; i++) {
  const t = Math.pow(rnd(), 0.78), lx = -0.12 - t * 1.15, spread = 0.032 + t * 0.24, side = (rnd() < 0.5 ? -1 : 1) * (0.25 + 0.75 * rnd()) * spread;
  const sprayH = (1 - t) * (0.085 * Math.pow(rnd(), 1.4)) + 0.004, fade = 1 - t * 0.78;
  jDot(lx, sprayH, side, (1.6 + 1.4 * rnd()) * (0.65 + 0.55 * fade), 1.55 * fade, 1.78 * fade, 2.05 * fade, 2);
}

// (Face portrait removed cleanly for a pure symmetrical Colombo fireworks finale.)

// ============================================================
//  6. FIREWORKS — 100% "happynewyear" TEXT RAYS!
// ============================================================
const RAYS = 108, spark = [], letter = [];
for (let i = 0; i < RAYS; i++) {
  const y = 1 - 2 * (i + 0.5) / RAYS, a = i * GOLDEN, r = Math.sqrt(1 - y * y);
  const d = [Math.cos(a) * r, y, Math.sin(a) * r], id = (i + 0.5) / RAYS;
  for (let k = 0; k < 76; k++) spark.push(...d, Math.pow(rnd(), 0.62), 1, id, rnd(), rnd());
  for (let j = 0; j < 12; j++) letter.push(...d, (j + 0.5) / 12, j, id, 11 - j, 0);
}
for (let k = 0; k < 1200; k++) spark.push(0, 1, 0, rnd(), 0, 0, rnd(), rnd());

// ============================================================
//  7. LUXURY CALLIGRAPHY + CLASSIC SERIF "Happy New Year 2027"
// ============================================================
function sampleTextPoints(lines, targetCount, seed, opts = {}) {
  const {preferredFonts, jitter = 1.1, lineStretch = 1.45, flourish = false} = opts;
  const sr = (s => () => (s = Math.imul(s ^ s >>> 15, 2246822519) + 0x9e3779b9 | 0, ((s ^ s >>> 13) >>> 0) / 4294967296))(seed);
  const c = document.createElement('canvas'); c.width = 1800; c.height = 760;
  const ctx = c.getContext('2d', {willReadFrequently: true});
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, c.width, c.height);
  ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  const fonts = preferredFonts || ['"Gabriola"', '"Apple Chancery"', '"Snell Roundhand"', '"Segoe Script"', '"Brush Script MT"', 'cursive'];
  let chosen = fonts[fonts.length - 1];
  ctx.font = 'bold 120px monospace';
  const baseW = ctx.measureText('Happy New Year').width;
  for (const f of fonts) {
    ctx.font = `italic 120px ${f}, monospace`;
    if (Math.abs(ctx.measureText('Happy New Year').width - baseW) > 1.5) { chosen = f; break; }
  }
  for (const item of lines) {
    ctx.font = `${item.weight || 'italic'} ${item.size}px ${item.family || chosen}, serif`;
    if (item.track) {
      const chars = [...item.text], widths = chars.map(ch => ctx.measureText(ch).width);
      const total = widths.reduce((a, b) => a + b, 0) + item.track * (chars.length - 1);
      let x = c.width / 2 - total / 2;
      for (let i = 0; i < chars.length; i++) { ctx.fillText(chars[i], x + widths[i] / 2, c.height / 2 + item.dy); x += widths[i] + item.track; }
    } else ctx.fillText(item.text, c.width / 2, c.height / 2 + item.dy);
  }
  if (flourish) {
    // Elegant thin ornamental divider bar & tiny center diamond between "Happy New Year" & "2027"
    ctx.fillRect(c.width / 2 - 260, c.height / 2 + 12, 220, 4);
    ctx.fillRect(c.width / 2 + 40,  c.height / 2 + 12, 220, 4);
    ctx.save(); ctx.translate(c.width / 2, c.height / 2 + 14); ctx.rotate(Math.PI / 4); ctx.fillRect(-10, -10, 20, 20); ctx.restore();
  }
  const img = ctx.getImageData(0, 0, c.width, c.height).data, lit = [];
  let minX = c.width, maxX = 0, minY = c.height, maxY = 0;
  for (let y = 0; y < c.height; y += 2) for (let x = 0; x < c.width; x += 2) if (img[(y * c.width + x) * 4] > 110) {
    lit.push(x, y); if (x < minX) minX = x; if (x > maxX) maxX = x; if (y < minY) minY = y; if (y > maxY) maxY = y;
  }
  const out = [], bw = Math.max(1, maxX - minX), bh = Math.max(1, maxY - minY);
  const mx = (minX + maxX) * 0.5, my = (minY + maxY) * 0.5, sc = 1 / Math.max(bw, bh * lineStretch), nLit = lit.length / 2;
  for (let i = 0; i < targetCount; i++) {
    const k = Math.floor(sr() * nLit) * 2;
    out.push((lit[k] + (sr() - 0.5) * jitter - mx) * sc, (my - (lit[k + 1] + (sr() - 0.5) * jitter)) * sc);
  }
  return out;
}

// Upgraded luxury font pairing: sweeping calligraphic "Happy New Year" + ornamental rule + majestic tracked serif "2027"!
const HAPPY_POINTS = sampleTextPoints([
  {text: 'Happy New Year', size: 220, dy: -118, weight: 'italic', family: '"Gabriola", "Apple Chancery", "Palatino Linotype", "Georgia"'},
  {text: '2027',           size: 168, dy:  132, weight: 'normal', family: '"Georgia", "Palatino Linotype", "Times New Roman"', track: 54},
], 48000, 202705, {jitter: 0.72, lineStretch: 1.85, flourish: true});

const SL_POINTS = sampleTextPoints([
  {text: 'SRI LANKA', size: 120, dy: -22, weight: 'normal', family: '"Georgia", "Palatino Linotype", "Times New Roman"', track: 22},
  {text: 'Colombo  ·  Nelum Kuluna', size: 46, dy: 72, weight: 'italic', family: '"Georgia", "Palatino Linotype"', track: 6},
], 16000, 202794, {jitter: 0.95, lineStretch: 1.0});

// Larger sparkling dot-light signature floating gently inside lower-right Beira Lake!
const CREDIT_POINTS = sampleTextPoints([
  {text: 'Built by Kasun Chamod', size: 132, dy: 0, weight: 'italic', family: '"Georgia", "Palatino Linotype", "Times New Roman"', track: 11},
], 7200, 202788, {jitter: 0.95, lineStretch: 1.0});

// ============================================================
//  8. SHADERS
// ============================================================
const COMMON = `#version 300 es
precision highp float;
uniform float T, asp, px; uniform mat3 R; uniform vec3 eye;
out vec4 col; const float F = 2.7475;
float ease(float a, float b, float x){ x = clamp((x - a) / (b - a), 0., 1.); return x * x * (3. - 2. * x); }
float h1(float x){ return fract(sin(x * 91.345) * 47453.545); }
float put(vec3 p, float size){ vec3 v = R * (p - eye); float z = -v.z; gl_Position = vec4(v.x * F / asp, v.y * F, 0., z);
  if (z < 0.08) { gl_Position = vec4(9.); return 0.; }
  float b = size * 5. / z; gl_PointSize = clamp(max(b, 1.15) * px, 0.9, 12.0 * px); return min(b * b / 1.32, 1.); }
`;

const LOTUS = COMMON + `
layout(location=0) in vec4 A; layout(location=1) in vec4 B;
void main(){
  float h = B.z, part = B.w;
  float up = (T + 0.35) / 1.65 * 1.18, k = ease(h + 0.05 * B.x - 0.08, h + 0.05 * B.x + 0.14, up);
  float a = B.y * 6.283185 + T * 1.8 + 5. * k;
  vec3 p = A.xyz + vec3(cos(a) * (0.08 + 0.22 * B.z), 0.18 * B.x - 0.14, sin(a) * (0.08 + 0.22 * B.z)) * pow(1. - k, 2.);
  vec2 rad = normalize(A.xz + vec2(1e-5));
  float shade = 0.68 + 0.36 * clamp(dot(rad, normalize(vec2(-0.36, 0.93))), -0.4, 1.0);
  float show = ease(2.0, 3.0, T), tw = pow(0.5 + 0.5 * sin(T * (5. + 8. * B.x) + B.y * 95.), 28.) * step(0.96, B.y) * show;
  float dimFactor = mix(0.46, 1.0, smoothstep(0.65, 2.35, length(eye - A.xyz)));
  if (part > 4.5 && part < 5.5 && dot(rad, normalize(eye.xz + vec2(1e-5))) < 0.22) { gl_Position = vec4(9.); col = vec4(0.); return; }
  vec3 c;
  if (part < 0.5) c = mix(vec3(1.12, 0.78, 0.30), vec3(1.48, 1.24, 0.78), clamp(A.w * 0.65, 0., 1.)) * (0.34 + 0.48 * min(A.w, 1.5));
  else if (part < 1.5) { float tS = clamp((A.y - 0.135) / 0.92, 0., 1.); c = mix(vec3(0.52, 0.95, 0.22), vec3(0.015, 0.86, 0.26), smoothstep(0.0, 0.12, tS)); c = mix(c, vec3(0.015, 0.68, 0.48), smoothstep(0.48, 1.0, tS)) * shade * (0.28 + 0.36 * A.w); }
  else if (part < 2.5) { float tC = clamp((A.y - 1.08) / 0.50, 0., 1.); c = mix(vec3(0.08, 0.30, 0.40), vec3(0.28, 0.12, 0.50), tC) * shade * (0.38 + 0.44 * A.w); }
  else if (part < 3.5) { float isRib = smoothstep(0.45, 0.95, A.w); c = mix(vec3(0.30, 0.015, 0.30), mix(vec3(1.45, 0.05, 0.58), vec3(2.15, 0.32, 0.96), clamp((A.w - 0.95) * 0.95, 0., 1.)), isRib) * (0.64 + 0.38 * shade); }
  else if (part < 4.5) { float tS = clamp((A.y - 1.58) / 0.50, 0., 1.); c = mix(vec3(1.75, 0.96, 0.28), vec3(2.18, 1.82, 1.08), smoothstep(0.25, 1.0, tS)) * (0.42 + 0.46 * min(A.w, 1.6)); }
  else if (part < 5.5) c = vec3(2.35, 2.02, 1.18) * (0.90 + 0.10 * sin(T * 2.4 - A.y * 5.0)) * (0.78 + 0.35 * A.w);
  else if (part < 6.5) c = vec3(1.55, 1.95, 1.85) * (0.56 + 0.44 * A.w);
  else { float wp = 0.85 + 0.22 * sin(T * 3.8 + atan(A.z, A.x) * 6.0); c = vec3(2.15, 2.22, 2.38) * wp * (0.60 + 0.48 * min(A.w, 1.8)); }
  c = c * dimFactor * (1. + 0.10 * show) + vec3(4.2, 4.0, 3.8) * tw;
  float basePt = part > 6.5 ? 2.25 : part > 4.5 && part < 5.5 ? 2.15 : part > 2.5 && part < 3.5 ? (A.w > 0.7 ? 1.80 : 1.40) : part > 0.5 && part < 1.5 ? 1.68 : part > 3.5 && part < 4.5 ? 1.82 : 1.72;
  float s = put(p, basePt + 1.15 * tw + 0.22 * min(A.w, 1.2));
  float alpha = part > 6.5 ? 0.78 : part > 4.5 && part < 5.5 ? 0.92 : part > 2.5 && part < 3.5 ? 0.52 : part > 0.5 && part < 1.5 ? 0.34 : 0.40;
  col = vec4(c * s * mix(0.0, alpha, k * k), 0.);
}`;

const CITY = COMMON + `
layout(location=0) in vec4 A; layout(location=1) in vec4 B;
void main(){
  float on = ease(0., 0.50, T - 0.08 - 0.05 * abs(A.x));
  vec3 c = B.rgb; vec3 p = A.xyz; float k = B.w;
  if (k > 1.5 && k < 2.5) p.x += 0.0025 * sin(T * 1.4 + A.x * 15.);
  float blink = k > 3.5 ? 0.25 + 0.95 * pow(0.5 + 0.5 * sin(T * 3.1 + A.x * 4.3), 8.0) : 0.90 + 0.10 * sin(T * 2.6 + A.x * 37. + A.y * 51.);
  float s = put(p, A.w);
  col = vec4(c * s * on * blink * (k > 2.5 && k < 3.5 ? 1.55 : 1.38), 0.);
}`;

const TRAFFIC = COMMON + `
layout(location=0) in vec4 A; // local x, y, z, size
layout(location=1) in vec4 C; // r, g, b, 1
layout(location=2) in vec4 M; // laneZ, dir, speed, phase
uniform float trafficVis;
void main(){
  if (trafficVis < 0.01) { gl_Position = vec4(9.); col = vec4(0.); return; }
  float span = 10.8;
  float travel = fract(M.w + T * M.z / span);
  float wx = M.y > 0.0 ? (-5.4 + travel * span) : (5.4 - travel * span);
  vec3 p = vec3(wx + A.x, A.y, M.x + A.z);
  float s = put(p, A.w * 1.12);
  col = vec4(C.rgb * s * 1.42 * trafficVis, 0.);
}`;

const JETSKI = COMMON + `
layout(location=0) in vec4 A; layout(location=1) in vec4 B;
uniform vec3 shipPos; uniform float shipVis, shipScale, flipY;
void main(){
  vec3 p = A.xyz * shipScale;
  if (B.w > 1.5) p.y += sin(T * 14. + p.x * 35. + p.z * 50.) * 0.004 * clamp(-p.x, 0., 1.);
  if (flipY < 0.0) { p.y = -p.y * 0.65; p.x += sin(T * 5.0 + p.y * 42.0) * 0.012; }
  p += shipPos; float s = put(p, A.w);
  col = vec4(B.rgb * s * shipVis * (flipY < 0.0 ? 0.30 : 1.15), 0.);
}`;

const FLAG = COMMON + `
layout(location=0) in vec2 UV; layout(location=1) in vec4 C;
uniform vec3 shipPos; uniform float shipVis, shipScale, flipY;
void main(){
  float u = UV.x, v = UV.y, fw = 0.44 * shipScale, fh = 0.22 * shipScale;
  float wave1 = sin(u * 9.5 - T * 9.0 + v * 1.8) * 0.036 * shipScale * pow(u, 0.85);
  float wave2 = sin(u * 18.0 - T * 14.5 - v * 2.4) * 0.013 * shipScale * u;
  float flutterY = cos(u * 7.5 - T * 7.2) * 0.014 * shipScale * u;
  vec3 p = vec3((-0.185 * shipScale) - u * fw, (0.255 * shipScale) + v * fh + flutterY, wave1 + wave2);
  if (flipY < 0.0) { p.y = -p.y * 0.62; p.x += sin(T * 5.2 + v * 16.0) * 0.016; }
  p += shipPos; float shade = 0.84 + 0.26 * cos(u * 9.5 - T * 9.0 + v * 1.8);
  float s = put(p, flipY < 0.0 ? 2.1 : 2.3);
  col = vec4(C.rgb * shade * s * shipVis * (flipY < 0.0 ? 0.26 : 0.90), 0.);
}`;

const SKY = `
layout(location=2) in vec4 P; layout(location=3) in vec4 Q;
vec3 tint(float h, float t){ vec3 a, b;
  if (h < .5) { a = vec3(1.8, 1.10, .38); b = vec3(1.5, .48, .07); }
  else if (h < 1.5) { a = vec3(1.9, .45, .90); b = vec3(1.35, .07, .40); }
  else if (h < 2.5) { a = vec3(.55, .95, 1.9); b = vec3(.08, .22, 1.6); }
  else if (h < 3.5) { a = vec3(1.2, .70, 1.9); b = vec3(.52, .12, 1.5); }
  else if (h < 4.5) { a = vec3(1.7, 1.65, 1.6); b = vec3(1.1, 1.1, 1.25); }
  else if (h < 5.5) { a = vec3(1.9, .42, .32); b = vec3(1.5, .04, .06); }
  else { a = vec3(.28, 1.85, .88); b = vec3(.04, 1.35, .45); }
  return mix(a, b, t); }
vec3 fall(vec3 d, float s, float id, float a){
  if (Q.z > 1.5) { float t = id * 6.2831853, x = 16. * pow(sin(t), 3.), y = 13. * cos(t) - 5. * cos(2. * t) - 2. * cos(3. * t) - cos(4. * t); d = vec3(x, y + 1.5, 2.6 * sin(id * 170.)) / 16.; }
  float long_ = Q.z > .5 && Q.z < 1.5 ? 1. : 0., r = Q.x * (1. - exp(-a * mix(3.1, 2.1, long_))) * mix(Q.z > 1.5 ? .46 : .16, 1., s) * (Q.z > 1.5 ? 1. : .70 + .38 * h1(id * 57. + Q.w));
  vec3 p = P.xyz + d * r; float g = mix(.050, .135, long_); p.y -= g * a * a * pow(s, 1.4) * .8 + g * .22 * a * a; p.x += .012 * a * a * s; return p; }
float life(float a, float s){ float long_ = Q.z > .5 ? 1. : 0.; return ease(0., .05, a) * exp(-max(a - mix(.95, 1.5, long_), 0.) / mix(.55, .85, long_)) * smoothstep(-.12, .10, s - ease(.7, mix(2.3, 3.6, long_), a) * .92); }
`;

const SPARK = COMMON + `layout(location=0) in vec4 A; layout(location=1) in vec4 B;` + SKY + `
void main(){ float a = T - P.w; vec3 c, p; float s = A.w, size = 1.4, b;
  if (B.x < .5) { float up = clamp((a + 1.05) / 1.05, 0., 1.), k = 1. - pow(1. - up, 1.9), t = max(k - .20 * s * s * (1.2 - up), 0.);
    p = vec3(P.x * mix(.72, 1., t) + .010 * sin(t * 18. + Q.w * 40.) + (B.z - .5) * .012 * s, P.y * t, P.z); p.y -= .05 * s * B.w * up; c = vec3(1.7, .95, .38); b = step(-1.05, a) * step(a, .06) * pow(1. - s, 1.6) * (.4 + .6 * B.w) * ease(0., .1, up); }
  else { p = fall(A.xyz, s, B.y, max(a, 0.)); p += (vec3(B.z, B.w, h1(B.z * 7.)) - .5) * .030 * (.3 + a * .6); c = tint(Q.y, ease(.0, .75, a) * (1. - .4 * s)); c += vec3(1.2) * exp(-a * 5.);
    b = step(0., a) * life(a, s) * (.28 + .50 * pow(s, 1.5)) * (.45 + .55 * sin(T * (16. + 14. * B.z) + B.w * 80.)); size = 1.4 + 1.8 * step(.955, s) * step(.5, B.w); b *= 1. + 1.1 * step(.955, s); }
  float z = put(p, size); col = vec4(c * z * b * 0.96, 0.); if (b < .002) gl_Position = vec4(9.); }`;

const LETTER = COMMON + `layout(location=0) in vec4 A; layout(location=1) in vec4 B; flat out vec3 ink;` + SKY + `
void main(){ float a = max(T - P.w, 0.), side = dot(A.xyz, vec3(R[0][0], R[1][0], R[2][0])) < 0. && Q.z < 1.5 ? -1. : 1.;
  vec3 p = fall(A.xyz, A.w, B.y, a), q = fall(A.xyz, A.w + .02, B.y, a), u = R * (p - eye), v = R * (q - eye);
  vec2 d = v.xy / -v.z - u.xy / -u.z; ink = vec3(normalize(d + 1e-7) * side, side > 0. ? B.x : B.z);
  float step_ = length(p - fall(A.xyz, A.w + .0833, B.y, a)), s = min(step_ * 1.52, .092), z = -u.z; put(p, 1.); gl_PointSize = clamp(s * F * 650. / z * px * 1.52, 2.0, 26.0 * px);
  float flat_ = smoothstep(.18, .58, length(d) / .02 * .0833 * z / max(step_, 1e-4));
  vec3 c = tint(Q.y, ease(.1, 1.1, a) * .72) + .34 + vec3(1.3) * exp(-a * 5.);
  col = vec4(c * life(a, A.w) * step(P.w, T) * flat_ * (.68 + .32 * sin(T * 9. + B.y * 300. + B.x)) * ease(.03, .20, a) * 1.04, 0.); }`;

const WORDS = COMMON + `
layout(location=0) in vec2 A;
uniform float born, scale, dripAmt, mode;
uniform vec3 anchor, tintA, tintB;
void main(){
  float i = float(gl_VertexID), r1 = h1(i * .137), r2 = h1(i * .731 + 3.), r3 = h1(i * .377 + 9.), a = T - born;
  vec3 to = vec3(A.x * scale + anchor.x, A.y * scale + anchor.y, anchor.z);
  vec3 p, c; float fade = 1.0;
  if (mode < 0.5) {
    float k = 1. - exp(-max(a - .09 * r1, 0.) * 3.0), th = r2 * 6.283185;
    p = mix(vec3(anchor.x, anchor.y - 0.14, anchor.z) + vec3(cos(th), sin(th) * .76, r3 - .5) * (.22 + .84 * sqrt(r1)) * k, to, ease(.32, 1.42, a - .24 * r3));
    float drip = step(.90, r1) * dripAmt, t = fract(a * (.24 + .20 * r2) + r3);
    p.y -= drip * ease(1.5, 2.3, a) * t * t * .28;
    fade = mix(1., 1. - t, drip * ease(1.5, 2.3, a));
    // Crisp champagne-gold calligraphy + rose-gold/emerald lotus shimmer wave + white diamond sparks!
    float wave = 0.5 + 0.5 * sin(A.x * 5.2 - T * 2.4 + A.y * 2.6);
    vec3 gold = mix(vec3(2.85, 2.35, 1.48), vec3(2.45, 1.42, 0.48), r2);
    vec3 lotusPink = vec3(2.45, 0.62, 1.38);
    vec3 pearl = vec3(3.0, 2.9, 2.75);
    c = mix(gold, lotusPink, smoothstep(0.62, 1.0, wave) * step(0.64, r3) * 0.68);
    float tw = pow(0.5 + 0.5 * sin(T * (8. + 12. * r1) + r2 * 95.), 18.) * step(0.92, r3);
    c = mix(c, pearl, tw * 0.85) + vec3(2.2) * tw + vec3(1.4) * exp(-max(a, 0.) * 3.0);
  } else {
    p = to + vec3(0., (1. - ease(0., 1.1, a - 0.2 * r1)) * -0.10, 0.);
    fade = ease(0., 1.0, a - 0.15 * r1);
    c = mix(tintA, tintB, r2) + vec3(0.4) * exp(-max(a, 0.) * 3.);
  }
  float s = put(p, mode < 0.5 ? (1.72 + 1.85 * step(0.96, r3)) : (1.55 + 1.45 * step(0.97, r3)));
  col = vec4(c * s * fade * step(0., a) * (.72 + .28 * sin(T * (6. + 8. * r1) + r2 * 80.)) * (mode < 0.5 ? 0.90 : 0.92), 0.);
}`;

const STARS = COMMON + `
layout(location=0) in vec4 A; void main(){ vec3 p = vec3((A.x - .5) * 42., .3 + 22. * A.y, -26.); put(p, 1.); gl_PointSize = (1.1 + 1.6 * pow(A.z, 9.)) * px;
  col = vec4(vec3(.6, .75, 1.1) * (.05 + .6 * pow(A.z, 7.)) * (.7 + .3 * sin(T * (1. + 2. * A.w) + A.x * 90.)), 0.); }`;
const DOT = `#version 300 es
precision highp float; in vec4 col; out vec4 o; void main(){ float r = length(gl_PointCoord - .5) * 2.; o = vec4(col.rgb * (1. - smoothstep(.25, 1., r)), 1.); }`;
const GLYPH = `#version 300 es
precision highp float; in vec4 col; flat in vec3 ink; uniform sampler2D font; out vec4 o;
void main(){ vec2 g = gl_PointCoord - .5; g.y = -g.y; vec2 r = vec2(dot(g, ink.xy), dot(g, vec2(-ink.y, ink.x))) * 1.45;
  if (max(abs(r.x), abs(r.y)) > .5) discard; o = vec4(col.rgb * texture(font, vec2((r.x + .5 + floor(ink.z + .5)) / 12., .5 - r.y)).r, 1.); }`;
const FULL = `#version 300 es
out vec2 q; void main(){ q = vec2(gl_VertexID & 1, gl_VertexID >> 1) * 2.; gl_Position = vec4(q * 2. - 1., 0., 1.); }`;
const BLUR = `#version 300 es
precision highp float; in vec2 q; out vec4 o; uniform sampler2D tx; uniform vec2 dir; uniform float cut;
void main(){ vec4 s = vec4(0.); float w = 0.; for (int i = -9; i <= 9; i++) { float g = exp(-float(i * i) / 26.); vec4 c = texture(tx, q + dir * float(i)); if (cut > 0.) c = min(max(c - cut, 0.), 6.); s += c * g; w += g; } o = s / w; }`;

const SHOW = `#version 300 es
precision highp float; in vec2 q; out vec4 o; uniform sampler2D tx, b1, b2; uniform float T, asp, shore, showWater, showBeams;
uniform vec2 tip, bud, stemMid, baseCtr; uniform int n; uniform vec4 G[56]; uniform vec3 K[56];
float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
float noise(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + 1.), f.x), f.y); }
float cloud(vec2 p){ return noise(p) * .5 + noise(p * 2.1 + 7.) * .27 + noise(p * 4.3 + 3.) * .15 + noise(p * 8.7) * .08; }
float skyBeam(vec2 q, vec2 origin, float angle, float spread, float power){
  vec2 d = (q - origin) * vec2(asp, 1.), dir = vec2(sin(angle), cos(angle));
  float al = dot(d, dir); if (al <= 0.) return 0.;
  float ac = abs(d.x * dir.y - d.y * dir.x), w = 0.005 + al * spread;
  return power * exp(-pow(ac / w, 2.)) * exp(-al * 2.15) * smoothstep(0., 0.025, al);
}
vec3 air(vec2 q){ float up = max(q.y - shore, 0.);
  vec3 c = vec3(.0014, .0040, .018) + vec3(.018, .015, .040) * exp(-up * 6.) + vec3(.070, .034, .012) * exp(-up * 17.) * smoothstep(1., 3.4, T);
  float m = cloud(q * vec2(asp, 1.) * 4.2 + vec2(T * .03, -T * .02));
  for (int i = 0; i < n; i++) {
    vec2 d = (q - G[i].xy) * vec2(asp, 1.); float r = dot(d, d) / (G[i].z * G[i].z);
    c += K[i] * G[i].w * (exp(-r * 1.4) * (.25 + 1.5 * m * m) * .10 + exp(-r * 14.) * .08 + exp(-r * .16) * .014);
  }
  vec2 d = (q - tip) * vec2(asp, 1.); float on = smoothstep(2.0, 3.0, T);
  for (int k = 0; k < 2; k++) {
    float a = T * .62 + float(k) * 3.14159; vec2 v = vec2(cos(a), .06 + .05 * sin(a));
    float l = length(v), al = dot(d, v / l), ac = abs(d.x * v.y - d.y * v.x) / l, w = .004 + al * .055 / max(l, .15);
    if (al > 0.) c += vec3(.85, .80, .72) * on * .13 * exp(-pow(ac / w, 2.)) * exp(-al * 2.4) * smoothstep(0., .02, al) * (.4 + .6 * l);
  }
  if (showBeams > 0.01) {
    c += vec3(0.92, 0.96, 1.05) * skyBeam(q, baseCtr + vec2(-0.025, 0.01), -0.44 + 0.14 * sin(T * 0.65), 0.052, 0.125) * showBeams;
    c += vec3(0.92, 0.96, 1.05) * skyBeam(q, baseCtr + vec2( 0.025, 0.01),  0.44 - 0.14 * sin(T * 0.62 + 0.8), 0.052, 0.125) * showBeams;
    c += vec3(0.88, 0.96, 1.00) * skyBeam(q, vec2(0.18, shore + 0.02), -0.32 + 0.16 * sin(T * 0.52 + 1.2), 0.048, 0.088) * showBeams;
    c += vec3(0.75, 0.92, 1.08) * skyBeam(q, vec2(0.32, shore + 0.02),  0.22 + 0.18 * sin(T * 0.58 + 2.5), 0.046, 0.082) * showBeams;
    c += vec3(0.96, 0.80, 0.95) * skyBeam(q, vec2(0.68, shore + 0.02), -0.24 - 0.16 * sin(T * 0.55 + 0.5), 0.046, 0.082) * showBeams;
    c += vec3(0.78, 0.94, 1.08) * skyBeam(q, vec2(0.84, shore + 0.02),  0.34 - 0.15 * sin(T * 0.49 + 1.8), 0.048, 0.086) * showBeams;
  }
  float tLit = smoothstep(0.4, 2.0, T);
  vec2 db = (q - bud) * vec2(asp, 1.); c += vec3(0.95, 0.12, 0.52) * exp(-dot(db, db) * 44.) * 0.052 * tLit;
  vec2 ds = (q - stemMid) * vec2(asp, 1.); c += vec3(0.04, 0.78, 0.34) * exp(-dot(ds * vec2(2.6, 0.8), ds * vec2(2.6, 0.8)) * 28.) * 0.036 * tLit;
  return c; }
vec3 lights(vec2 q){ return texture(tx, q).rgb + texture(b1, q).rgb * .34 + texture(b2, q).rgb * .62 + air(q); }
void main(){ vec3 c;
  if (q.y >= shore || showWater < 0.01) c = lights(q);
  else {
    float d = (shore - q.y) / max(shore, 0.01), per = 1. / (.05 + d); vec2 w = vec2(0.);
    w.x = sin(per * 9. + T * 1.6 + 3. * noise(vec2(q.x * 9., per * 2. + T * .4))) + .7 * sin(per * 21. - T * 2.3 + 6. * noise(vec2(q.x * 16., per * 3. - T * .5))) + .5 * (noise(vec2(q.x * 60. * (1. - .5 * d), per * 14. + T)) - .5);
    vec2 p = vec2(q.x + w.x * (.0010 + .0080 * d), shore + (shore - q.y) * (1.22 + 2.05 * d) + w.x * (.002 + .015 * d));
    vec3 s = vec3(0.); for (int i = -2; i <= 2; i++) s += lights(p + vec2(0., float(i) * (.0015 + .010 * d))) / 5.;
    c = mix(lights(q), s * vec3(.52, .56, .66) * (1. - .28 * d) * (.82 + .35 * w.x * .5) + vec3(.0008, .0018, .006), showWater);
  }
  float m = max(c.r, max(c.g, c.b)); c *= 1. / (1. + .36 * m); c += max(m - 1.8, 0.) * .05; c = pow(max(c, 0.), vec3(1. / 2.1)); c = mix(c * c * 1.10, c, .55);
  c *= 1. - .46 * dot(q - .5, q - .5); o = vec4(c + (h(gl_FragCoord.xy + fract(T) * 61.) - .5) * .012, 1.); }`;

// Floating dot-light signature shader ("Built by Kasun Chamod" — champagne-gold dot lights drifting inside Beira Lake!)
const CREDIT_DOT_VS = `#version 300 es
precision highp float;
layout(location=0) in vec2 A;
uniform float T, fade, px, isEcho;
uniform vec2 center, scale;
out vec4 col;
float ch(float x){ return fract(sin(x * 91.345) * 47453.545); }
void main(){
  float i = float(gl_VertexID);
  float r1 = ch(i * 0.173), r2 = ch(i * 0.619 + 4.1), r3 = ch(i * 0.431 + 9.7);
  // Subtle flat water-plane perspective foreshortening + diagonal organic float (never straight or stiff!)
  float persp = mix(1.10, 0.78, clamp(A.y * 8.0 + 0.5, 0.0, 1.0));
  float x = A.x * persp + A.y * 0.36;
  float y = A.y + A.x * (-0.018 + 0.008 * sin(T * 0.52));
  // Layered lake wave undulation so dot lights truly float & ripple inside the water!
  float swell = sin(A.x * 16.0 - T * 1.45 + A.y * 8.0) * 0.011 + sin(A.x * 32.0 + T * 2.1) * 0.004;
  float ripX = sin(A.y * 55.0 + T * 1.9 + A.x * 14.0 + r1 * 1.4) * mix(0.0065, 0.020, isEcho);
  float driftX = sin(T * 0.58) * 0.006;
  float driftY = sin(T * 0.85 + 1.0) * 0.004;
  // Echo layer gently trails underneath each letter like a submerged golden water shimmer
  float echoDrop = isEcho * (-0.016 - 0.022 * r2);
  vec2 pos = center + vec2(driftX, driftY + echoDrop) + vec2(x + ripX, y + swell) * scale;
  gl_Position = vec4(pos * 2.0 - 1.0, 0.0, 1.0);

  // Dark water troughs gently modulate sparkle brightness as ripples pass over the letters
  float crest = 0.5 + 0.5 * sin(A.y * 48.0 + T * 1.85 + A.x * 11.0);
  float waveMask = mix(0.46, 1.12, crest);
  float tw = pow(0.5 + 0.5 * sin(T * (5.5 + 9.0 * r1) + r2 * 90.0), 18.0) * step(0.92, r3);
  float shimmer = 0.72 + 0.28 * sin(T * (3.2 + 5.0 * r1) + r2 * 65.0);

  // True Lotus Tower spire antique champagne-gold dot lights (keeps crisp golden hue without white clipping!)
  vec3 spireAmber = vec3(1.42, 0.92, 0.30);
  vec3 spireChampagne = vec3(1.92, 1.50, 0.72);
  vec3 pearl = vec3(2.35, 2.05, 1.45);
  vec3 c = mix(spireAmber, spireChampagne, r2);
  c = mix(c, pearl, tw * 0.65) + vec3(0.55, 0.42, 0.20) * tw;

  float baseSz = isEcho > 0.5 ? (1.25 + 1.1 * r1) : (1.42 + 1.45 * step(0.95, r3) + 0.65 * r1);
  gl_PointSize = clamp(baseSz * px, 0.95, 4.6 * px);
  float alpha = isEcho > 0.5 ? 0.09 : 0.24;
  col = vec4(c * fade * waveMask * shimmer * alpha, 0.0);
}`;

function program(v, f) {
  const p = gl.createProgram();
  [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]].forEach(([t, s]) => {
    const h = gl.createShader(t); gl.shaderSource(h, s); gl.compileShader(h);
    if (!gl.getShaderParameter(h, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(h) + s.slice(0, 900));
    gl.attachShader(p, h);
  });
  gl.linkProgram(p);
  const u = {}; for (let i = 0; i < gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i++) { const n = gl.getActiveUniform(p, i).name; u[n.replace('[0]', '')] = gl.getUniformLocation(p, n); }
  return {p, u};
}

const P = {
  lotus: program(LOTUS, DOT), city: program(CITY, DOT), traffic: program(TRAFFIC, DOT),
  jetski: program(JETSKI, DOT), flag: program(FLAG, DOT),
  spark: program(SPARK, DOT), letter: program(LETTER, GLYPH),
  words: program(WORDS, DOT), stars: program(STARS, DOT), blur: program(FULL, BLUR), show: program(FULL, SHOW),
  credit: program(CREDIT_DOT_VS, DOT),
};
const buffer = d => { const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(d), gl.STATIC_DRAW); return b; };
const live = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, live); gl.bufferData(gl.ARRAY_BUFFER, 64 * 64, gl.DYNAMIC_DRAW);
function shape(data, size, inst) {
  const a = gl.createVertexArray(); gl.bindVertexArray(a); buffer(data);
  const k = size > 4 ? 2 : 1;
  for (let i = 0; i < k; i++) { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, size / k, gl.FLOAT, false, size * 4, i * 16); }
  if (inst) { gl.bindBuffer(gl.ARRAY_BUFFER, live); for (const i of [2, 3]) { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, 4, gl.FLOAT, false, 32, (i - 2) * 16); gl.vertexAttribDivisor(i, 1); } }
  return {a, n: data.length / size};
}
function shapeFlag(data) {
  const a = gl.createVertexArray(); gl.bindVertexArray(a); buffer(data);
  gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 24, 0);
  gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 4, gl.FLOAT, false, 24, 8);
  return {a, n: data.length / 6};
}

function shapeTraffic(pos, col, meta) {
  const a = gl.createVertexArray(); gl.bindVertexArray(a);
  buffer(pos); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 4, gl.FLOAT, false, 16, 0);
  buffer(col); gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 4, gl.FLOAT, false, 16, 0);
  buffer(meta); gl.enableVertexAttribArray(2); gl.vertexAttribPointer(2, 4, gl.FLOAT, false, 16, 0);
  return {a, n: pos.length / 4};
}

const V = {
  lotus: shape(lotus, 8), city: shape(city, 8), traffic: shapeTraffic(tPos, tCol, tMeta),
  jetski: shape(jetskiPts, 8), flag: shapeFlag(flagPts),
  spark: shape(spark, 8, 1), letter: shape(letter, 8, 1),
  wordsMain: shape(HAPPY_POINTS, 2), wordsSL: shape(SL_POINTS, 2), creditDots: shape(CREDIT_POINTS, 2),
  stars: shape(Array.from({length: 5200}, rnd), 4),
};
const empty = gl.createVertexArray();

{
  const c = document.createElement('canvas'); c.width = 1536; c.height = 128;
  const x = c.getContext('2d'); x.fillStyle = '#fff'; x.font = 'bold 122px "DejaVu Sans Mono",monospace';
  x.textAlign = 'center'; x.textBaseline = 'middle';
  [...WISH].forEach((l, i) => x.fillText(l, i * 128 + 64, 60));
  gl.activeTexture(gl.TEXTURE5); gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, c);
  gl.generateMipmap(gl.TEXTURE_2D); gl.activeTexture(gl.TEXTURE0);
}

// (Credit rendered directly via shimmering champagne-gold dot-light points!)

// 93 citywide fireworks (0.8s -> 34.0s!), leaving right-middle sky clean for the talking dot-matrix face after 23.8s!
const SHELLS = [
  [ 0.92, 1.98,  1.25,  0.8, 0.56, 0, 0], [-1.08, 0.96, -0.82,  1.1, 0.62, 1, 0], [ 1.28, 1.02, -0.95,  1.4, 0.66, 6, 0],
  [-0.55, 1.85,  0.88,  1.8, 0.52, 1, 0], [ 0.85, 0.78,  0.92,  2.1, 0.56, 2, 0], [-1.82, 1.28, -1.65,  2.4, 0.68, 5, 0],
  [-1.42, 1.12, -0.22,  2.8, 0.60, 0, 0], [ 1.85, 1.15, -2.10,  3.1, 0.74, 5, 0], [ 0.95, 1.62, -0.35,  3.4, 0.58, 4, 0],
  [-0.85, 0.90,  0.85,  3.7, 0.54, 3, 0], [-2.20, 1.18, -0.95,  4.0, 0.64, 6, 0], [ 0.05, 2.48, -1.25,  4.4, 0.74, 0, 1],
  [ 1.62, 1.44,  0.35,  4.8, 0.58, 1, 0], [-2.25, 1.32, -2.25,  5.1, 0.76, 1, 0], [ 1.68, 1.48, -0.55,  5.5, 0.60, 0, 0],
  [ 2.08, 1.22, -1.80,  5.8, 0.70, 6, 1], [-1.55, 0.98,  0.65,  6.2, 0.58, 4, 0], [ 1.48, 1.12,  0.55,  6.6, 0.60, 2, 0],
  [-2.05, 1.52,  0.25,  7.0, 0.66, 5, 0], [ 2.75, 1.46, -2.55,  7.4, 0.74, 0, 0], [ 0.00, 2.58, -1.55,  7.8, 0.78, 1, 0],
  [-2.55, 1.18, -1.45,  8.2, 0.68, 2, 0], [ 2.38, 1.28, -0.92,  8.6, 0.72, 3, 0], [-1.82, 1.14, -1.80,  9.0, 0.66, 6, 0],
  [ 1.12, 0.98, -2.55,  9.4, 0.74, 4, 0], [-1.12, 1.58, -0.60,  9.9, 0.64, 0, 1], [ 1.85, 1.68, -2.20, 10.3, 0.72, 5, 0],
  [-2.62, 1.42, -2.85, 10.8, 0.76, 1, 0], [ 0.92, 1.32,  0.35, 11.2, 0.58, 6, 0], [ 0.00, 2.58, -0.95, 11.7, 0.74, 1, 0],
  [-1.35, 1.40, -0.80, 12.1, 0.68, 6, 0], [ 1.45, 1.44, -0.75, 12.5, 0.70, 0, 1], [-2.45, 1.28, -1.85, 12.9, 0.66, 3, 0],
  [ 2.55, 1.35, -1.95, 13.3, 0.70, 2, 0], [-2.82, 1.54, -2.65, 13.8, 0.78, 2, 0], [ 2.92, 1.62, -2.85, 14.2, 0.80, 5, 0],
  [-1.85, 1.88, -1.80, 14.6, 0.70, 0, 0], [ 1.92, 1.92, -1.75, 15.0, 0.72, 1, 0], [ 0.05, 2.72, -1.35, 15.4, 0.72, 4, 0],
  [-3.25, 1.22, -3.20, 15.7, 0.76, 6, 0], [ 3.32, 1.28, -3.30, 15.9, 0.78, 0, 0],
  [-1.02, 1.42, -0.25, 16.0, 0.72, 1, 0], [ 1.08, 1.46, -0.35, 16.2, 0.74, 0, 0], [-2.85, 1.26, -2.90, 16.6, 0.70, 3, 0],
  [ 2.75, 1.38, -3.10, 16.9, 0.74, 2, 0], [ 1.36, 1.62, -0.40, 17.3, 0.72, 6, 0], [-3.45, 1.12, -3.40, 17.6, 0.68, 5, 0],
  [ 3.55, 1.18, -3.45, 17.9, 0.72, 4, 0], [-1.16, 1.26,  0.05, 18.2, 0.60, 2, 0], [ 0.00, 2.62, -0.85, 18.6, 0.76, 0, 0],
  [ 1.22, 1.34,  0.00, 19.0, 0.64, 3, 0], [-2.40, 1.45, -2.35, 19.3, 0.72, 5, 0], [ 2.48, 1.48, -2.25, 19.6, 0.70, 1, 0],
  [-1.02, 1.56, -0.30, 20.0, 0.72, 1, 1], [ 2.55, 1.58, -2.50, 20.3, 0.74, 6, 0], [-3.18, 1.36, -3.15, 20.7, 0.72, 0, 0],
  [ 1.15, 1.88, -0.45, 21.1, 0.76, 0, 0], [ 3.22, 1.42, -3.20, 21.4, 0.70, 2, 0], [ 0.00, 2.68, -1.25, 21.8, 0.72, 1, 0],
  [-1.24, 1.32, -0.05, 22.2, 0.58, 5, 0], [ 1.52, 1.52, -0.15, 22.6, 0.66, 6, 1], [-2.68, 1.18, -2.85, 23.0, 0.68, 4, 0],
  [ 2.72, 1.24, -2.75, 23.3, 0.68, 3, 0],
  // Finale (23.8s+: nonstop wide symmetrical citywide barrage filling BOTH left & right skies!)
  [ 1.36, 1.82, -0.30, 24.0, 0.58, 1, 2], [-1.12, 1.36, -0.15, 24.3, 0.68, 0, 0], [-3.38, 1.22, -3.35, 24.7, 0.72, 6, 0],
  [ 3.42, 1.26, -3.30, 25.0, 0.72, 5, 0], [ 2.82, 1.28, -2.85, 25.3, 0.68, 5, 0], [ 1.22, 1.42, -0.20, 25.6, 0.68, 2, 0],
  [-2.92, 1.20, -3.10, 25.9, 0.66, 3, 0], [-1.95, 1.62, -1.85, 26.2, 0.66, 1, 0], [ 1.98, 1.66, -1.80, 26.5, 0.68, 0, 1],
  [-1.04, 1.46, -0.30, 26.8, 0.68, 6, 1], [ 3.35, 1.44, -3.15, 27.1, 0.72, 2, 0], [-3.32, 1.36, -3.05, 27.4, 0.70, 0, 0],
  [ 1.52, 1.58, -0.20, 27.6, 0.66, 3, 0], [ 2.68, 1.12, -2.65, 28.0, 0.64, 0, 0], [-1.18, 1.28,  0.05, 28.4, 0.60, 5, 0],
  [-2.42, 1.52, -2.45, 28.7, 0.68, 4, 0], [ 2.48, 1.56, -2.55, 29.0, 0.68, 6, 0], [ 1.10, 1.42, -0.15, 29.4, 0.68, 0, 1],
  [-2.65, 1.28, -2.75, 29.8, 0.64, 1, 0], [ 3.45, 1.22, -3.25, 30.1, 0.70, 3, 0], [-0.98, 1.44, -0.25, 30.4, 0.66, 1, 0],
  [-3.15, 1.18, -3.20, 30.8, 0.68, 2, 0], [ 1.42, 1.52, -0.25, 31.2, 0.68, 6, 0], [ 2.62, 1.36, -2.65, 31.6, 0.68, 5, 0],
  [-1.14, 1.36, -0.10, 32.0, 0.64, 4, 0], [ 1.20, 1.42, -0.15, 32.4, 0.68, 0, 1], [-2.85, 1.44, -2.75, 32.8, 0.70, 1, 0],
  [ 2.88, 1.48, -2.85, 33.1, 0.70, 6, 0], [-1.42, 1.26, -0.35, 33.4, 0.62, 0, 0], [ 1.38, 1.30, -0.30, 33.6, 0.64, 2, 0],
];
const HUES = [[1.5, 0.62, 0.14], [1.5, 0.16, 0.56], [0.16, 0.38, 1.6], [0.70, 0.24, 1.5], [1.0, 1.0, 1.15], [1.5, 0.10, 0.10], [0.14, 1.45, 0.58]];

// Single continuous C2-smooth one-direction FPV spiral pullback (ZERO stops, ZERO reversals, ZERO snaps!)
// Starts high overhead -> spirals smoothly around Lotus Tower in ONE direction -> glides seamlessly back to Beira Lake hero view!
function droneCamera(T, zoomOut) {
  const spiralDur = 16.5;
  const heroDist = 5.65 * zoomOut;
  const u = clamp(T / spiralDur, 0, 1);

  // Quintic smoothstep-derived monotonic curve: zero jerk at start & seamless glide into hero view!
  const s = u * u * u * (u * (u * 6 - 15) + 10);
  // Strictly ONE direction (clockwise, monotonically decreasing angle ending cleanly at front +Z = 0!)
  // Starts at +1.45 * TAU (about 1.45 full smooth laps!) -> eases gracefully to 0 facing the front +Z!
  const totalTurns = 1.45 * TAU;
  const theta = totalTurns * Math.pow(1 - u, 1.65);

  // Radius starts tight high above the lotus crown, opens organically past the 4-lane road,
  // and pulls back continuously & smoothly into the wide Beira Lake hero distance!
  const radBase = mix(0.95, 2.25, Math.pow(u, 0.72));
  const radPull = mix(0.0, heroDist - 2.25, Math.pow(clamp((u - 0.35) / 0.65, 0, 1), 1.85));
  const rad = radBase + radPull;

  // Height glides smoothly from high aerial dive (3.25) past the glowing lotus bud & road (0.85..1.4) down to lake horizon (0.34)!
  const yEye = mix(3.15, 0.34, Math.pow(u, 0.68)) + 0.24 * Math.sin(u * Math.PI) * (1 - u);

  let eye, look, bank, showWater;
  if (T <= spiralDur) {
    eye = [Math.sin(theta) * rad, yEye, Math.cos(theta) * rad];
    // Always smoothly keeps the Lotus Tower locked right in frame (subtle dip toward the road as drone swings behind!)
    const roadPeek = Math.sin(clamp((u - 0.42) / 0.32, 0, 1) * Math.PI) * 0.28;
    look = [0, mix(1.32, 1.04, s) - roadPeek, -roadPeek * 0.85];
    // Crisp continuous FPV banking roll proportional to angular turning speed (naturally flattens to 0° as pullback straightens!)
    const dTheta = Math.pow(1 - u, 0.65);
    bank = -0.22 * dTheta * Math.sin(u * Math.PI * 0.92 + 0.15);
    showWater = smooth(11.8, 15.8, T);
  } else {
    // Seamless ultra-gentle wide drift continuing in the exact same motion (zero stop at 16.5s!)
    const v = (T - spiralDur) / (LOOP - spiralDur);
    const D = mix(heroDist, heroDist + 0.42 * zoomOut, smooth(0.0, 0.85, v));
    const gentleYaw = -0.04 * Math.sin(v * Math.PI);
    eye = [Math.sin(gentleYaw) * D, mix(0.34, 0.38, v), Math.cos(gentleYaw) * D];
    look = [0, mix(1.04, 1.10, smooth(0.0, 0.75, v)), 0];
    bank = 0;
    showWater = 1.0;
  }
  return {eye, look, bank, showWater};
}

let W, H, S, B1, B2;
function target(w, h) {
  const t = gl.createTexture(), f = gl.createFramebuffer();
  gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA16F, w, h, 0, gl.RGBA, gl.HALF_FLOAT, null);
  for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v);
  gl.bindFramebuffer(gl.FRAMEBUFFER, f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t, 0);
  return {t, f, w, h};
}
function fit() {
  const r = cv.getBoundingClientRect();
  const dpr = Math.min(devicePixelRatio || 1, 2);
  W = cv.width = Math.max(2, Math.round((r.width || innerWidth) * dpr));
  H = cv.height = Math.max(2, Math.round((r.height || innerHeight) * dpr));
  S = target(W, H); B1 = [0, 1].map(() => target(Math.max(2, W >> 2), Math.max(2, H >> 2))); B2 = [0, 1].map(() => target(Math.max(2, W >> 4), Math.max(2, H >> 4)));
}
fit(); onresize = fit;
const into = t => { gl.bindFramebuffer(gl.FRAMEBUFFER, t ? t.f : null); gl.viewport(0, 0, t ? t.w : W, t ? t.h : H); };
function blur(from, to, cut) {
  const u = P.blur.u; gl.useProgram(P.blur.p);
  into(to[0]); gl.bindTexture(gl.TEXTURE_2D, from.t); gl.uniform1f(u.cut, cut); gl.uniform2f(u.dir, 1 / to[0].w, 0); gl.drawArrays(gl.TRIANGLES, 0, 3);
  into(to[1]); gl.bindTexture(gl.TEXTURE_2D, to[0].t); gl.uniform1f(u.cut, 0); gl.uniform2f(u.dir, 0, 1 / to[0].h); gl.drawArrays(gl.TRIANGLES, 0, 3);
  return to[1];
}

// (credit rendered directly as rippling golden reflection in Beira Lake!)

function draw(T) {
  const asp = W / H, px = H / 1180;
  const zoomOut = asp < 1.0 ? 1.54 : Math.max(1.0, 1.32 / Math.max(asp, 0.55));
  const {eye, look, bank, showWater} = droneCamera(T, zoomOut);

  const n = v => { const l = Math.hypot(...v); return v.map(x => x / l); };
  const X = (a, b) => [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]];
  const f = n(eye.map((e, i) => e - look[i])), upWorld = [Math.sin(bank), Math.cos(bank), 0];
  let r = X(upWorld, f); if (Math.hypot(...r) < 1e-4) r = [1, 0, 0]; r = n(r);
  const u = X(f, r), R = [r[0], u[0], f[0], r[1], u[1], f[1], r[2], u[2], f[2]];

  const see = p => {
    const v = p.map((q, i) => q - eye[i]), d = a => a[0]*v[0] + a[1]*v[1] + a[2]*v[2], z = -d(f);
    return [0.5 + d(r) * 2.7475 / asp / z / 2, 0.5 + d(u) * 2.7475 / z / 2, z];
  };
  const faceDir = ([x, y, z]) => [x * r[0] + z * f[0], y, x * r[2] + z * f[2]];
  const now = SHELLS.filter(s => T > s[3] - 1.05 && T < s[3] + (s[6] ? 6 : 4)).slice(0, 56);
  const data = now.flatMap(s => [...faceDir(s), s[3], s[4], s[5], s[6], (s[3] * 7.31) % 1]);
  gl.bindBuffer(gl.ARRAY_BUFFER, live); if (now.length) gl.bufferSubData(gl.ARRAY_BUFFER, 0, new Float32Array(data));

  const shipVis = smooth(15.2, 17.5, T), shipX = mix(-1.45, 1.48, clamp((T - 15.2) / (LOOP - 15.2), 0, 1));
  const shipZ = 2.85, shipY = -0.34 + Math.sin(T * 5.2) * 0.008, shipScale = 0.96;

  into(S); gl.clearColor(0, 0, 0, 1); gl.clear(gl.COLOR_BUFFER_BIT);
  gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE);

  // Vehicles ONLY visible during the continuous spiral drone shot -> fade cleanly off for wide landscape!
  const trafficVis = 1.0 - smooth(12.2, 14.4, T);
  for (const k of ['stars', 'spark', 'letter', 'city', 'traffic', 'lotus']) {
    if (k === 'traffic' && trafficVis < 0.01) continue;
    const {p, u: U} = P[k]; gl.useProgram(p);
    gl.uniform1f(U.T, T); gl.uniform1f(U.asp, asp); gl.uniform1f(U.px, px);
    gl.uniformMatrix3fv(U.R, false, R); gl.uniform3fv(U.eye, eye);
    if (U.font) gl.uniform1i(U.font, 5);
    if (U.trafficVis) gl.uniform1f(U.trafficVis, trafficVis);
    gl.bindVertexArray(V[k].a);
    if (k === 'spark' || k === 'letter') { if (now.length) gl.drawArraysInstanced(gl.POINTS, 0, V[k].n, now.length); }
    else gl.drawArrays(gl.POINTS, 0, V[k].n);
  }

  // Sky typography: refined "SRI LANKA" on left + new luxury calligraphy & serif "Happy New Year 2027"!
  {
    const {p, u: U} = P.words; gl.useProgram(p);
    gl.uniform1f(U.T, T); gl.uniform1f(U.asp, asp); gl.uniform1f(U.px, px);
    gl.uniformMatrix3fv(U.R, false, R); gl.uniform3fv(U.eye, eye);

    gl.uniform1f(U.mode, 1.0); gl.uniform1f(U.born, 15.6); gl.uniform1f(U.scale, 1.16); gl.uniform1f(U.dripAmt, 0.0);
    gl.uniform3f(U.anchor, -1.22, 2.28, 0.35);
    gl.uniform3f(U.tintA, 2.35, 2.08, 1.55); gl.uniform3f(U.tintB, 1.65, 1.98, 1.88);
    gl.bindVertexArray(V.wordsSL.a); gl.drawArrays(gl.POINTS, 0, V.wordsSL.n);

    gl.uniform1f(U.mode, 0.0); gl.uniform1f(U.born, 23.8); gl.uniform1f(U.scale, 2.25); gl.uniform1f(U.dripAmt, 0.85);
    gl.uniform3f(U.anchor, 0.0, 3.06, 0.35);
    gl.uniform3f(U.tintA, 2.85, 2.35, 1.48); gl.uniform3f(U.tintB, 2.45, 1.42, 0.48);
    gl.bindVertexArray(V.wordsMain.a); gl.drawArrays(gl.POINTS, 0, V.wordsMain.n);
  }

  gl.disable(gl.BLEND); gl.bindVertexArray(empty);
  const g1 = blur(S, B1, 0.34), g2 = blur(g1, B2, 0), {p, u: U} = P.show;
  into(null); gl.useProgram(p);
  [S, g1, g2].forEach((t, i) => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, t.t); });
  gl.activeTexture(gl.TEXTURE0);
  gl.uniform1i(U.tx, 0); gl.uniform1i(U.b1, 1); gl.uniform1i(U.b2, 2);
  gl.uniform1f(U.T, T); gl.uniform1f(U.asp, asp);
  gl.uniform1f(U.showWater, showWater); gl.uniform1f(U.showBeams, smooth(13.2, 16.5, T));
  gl.uniform1f(U.shore, see([0, -0.012, 0.66])[1]);
  gl.uniform2fv(U.tip, see([0, TH, 0]).slice(0, 2));
  gl.uniform2fv(U.bud, see([0, 1.34, 0]).slice(0, 2));
  gl.uniform2fv(U.stemMid, see([0, 0.60, 0]).slice(0, 2));
  gl.uniform2fv(U.baseCtr, see([0, 0.12, 0]).slice(0, 2));
  const lit = now.filter(s => T > s[3]).slice(0, 56);
  gl.uniform1i(U.n, lit.length);
  if (lit.length) {
    gl.uniform4fv(U.G, lit.flatMap(s => { const q = see(faceDir(s)), a = T - s[3]; return [q[0], q[1] - 0.012 * a, s[4] * 1.37 / q[2], Math.min(a / 0.06, 1) * (Math.exp(-a / 1.1) + 1.5 * Math.exp(-a / 0.16))]; }));
    gl.uniform3fv(U.K, lit.flatMap(s => HUES[s[5]]));
  }
  gl.drawArrays(gl.TRIANGLES, 0, 3);

  // Foreground composite pass: Jet ski + wake + waving Sri Lankan flag + reflection
  if (shipVis > 0.01) {
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE);
    for (const flipY of [-1.0, 1.0]) for (const k of ['jetski', 'flag']) {
      const {p, u: U} = P[k]; gl.useProgram(p);
      gl.uniform1f(U.T, T); gl.uniform1f(U.asp, asp); gl.uniform1f(U.px, px);
      gl.uniformMatrix3fv(U.R, false, R); gl.uniform3fv(U.eye, eye);
      gl.uniform3f(U.shipPos, shipX, shipY, shipZ);
      gl.uniform1f(U.shipVis, shipVis); gl.uniform1f(U.shipScale, shipScale); gl.uniform1f(U.flipY, flipY);
      gl.bindVertexArray(V[k].a); gl.drawArrays(gl.POINTS, 0, V[k].n);
    }
    gl.disable(gl.BLEND);
  }

  // Larger sparkling champagne-gold dot-light signature floating gently in lower-right Beira Lake!
  const cFade = smooth(13.5, 16.2, T) * showWater;
  if (cFade > 0.01) {
    gl.enable(gl.BLEND);
    gl.blendFunc(gl.ONE, gl.ONE);
    const U = P.credit.u;
    gl.useProgram(P.credit.p);
    gl.uniform1f(U.T, T);
    gl.uniform1f(U.fade, cFade);
    gl.uniform1f(U.px, px);
    gl.uniform2f(U.center, 0.695, 0.095);
    gl.uniform2f(U.scale, 0.50, 0.28);
    gl.bindVertexArray(V.creditDots.a);
    gl.uniform1f(U.isEcho, 1.0); gl.drawArrays(gl.POINTS, 0, V.creditDots.n);
    gl.uniform1f(U.isEcho, 0.0); gl.drawArrays(gl.POINTS, 0, V.creditDots.n);
    gl.disable(gl.BLEND);
  }
}
""".rstrip('\n')

SHELL = r"""<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>colombo 2027 — tiktok portrait</title>
<style>
  html,body{
    margin:0;height:100%;background:#000;overflow:hidden;
    display:flex;align-items:center;justify-content:center;
    font-family:'JetBrains Mono','DejaVu Sans Mono','Cascadia Code','Consolas',monospace;
  }
  #stage{
    position:relative;
    height:100vh;
    width:56.25vh;
    max-width:100vw;
    max-height:177.7778vw;
    background:#000;
    display:flex;
    flex-direction:column;
    overflow:hidden;
    container-type:inline-size;
  }
  #top{
    position:relative;
    width:100%;
    aspect-ratio:5 / 7;
    flex:0 0 auto;
    overflow:hidden;
    background:#000;
  }
  canvas{width:100%;height:100%;display:block}
  #water-fade{
    position:absolute;left:0;right:0;bottom:0;height:13%;
    background:linear-gradient(to bottom,
      rgba(0,0,0,0) 0%,
      rgba(0,0,0,0.42) 48%,
      rgba(0,0,0,0.90) 86%,
      #000 100%);
    pointer-events:none;
  }
  #code-panel{
    position:relative;
    flex:1 1 auto;
    width:100%;
    background:#000;
    overflow:hidden;
    padding:0 3.8cqw;
    box-sizing:border-box;
    -webkit-mask-image:linear-gradient(to bottom, transparent 0%, #000 16%, #000 86%, transparent 100%);
            mask-image:linear-gradient(to bottom, transparent 0%, #000 16%, #000 86%, transparent 100%);
  }
  #code-scroll{
    position:relative;
    will-change:transform;
    font-size:2.12cqw;
    line-height:1.58;
    letter-spacing:0.01em;
    color:#d4d4dc;
    white-space:pre;
    padding-top:1.5cqw;
    padding-bottom:3.5cqw;
  }
  .ln{display:flex;align-items:baseline;min-height:1.58em}
  .no{
    width:6.2cqw;
    flex:0 0 auto;
    color:#3a3b44;
    text-align:right;
    padding-right:2.8cqw;
    user-select:none;
    font-size:0.88em;
  }
  .tx{flex:1 1 auto}
  .kw{color:#cf6f8a}
  .fn{color:#e6e7ef}
  .st{color:#d8b36a}
  .cn{color:#e0b872}
  .cm{color:#676e7a;font-style:italic}
  .op{color:#8c919e}
  .num{color:#b6c6d8}
  .final-cm{
    color:#e4c583;
    text-shadow:0 0 8px rgba(228,197,131,0.28);
    font-style:italic;
  }
  .cursor{
    display:inline-block;
    width:0.46em;
    height:1.05em;
    vertical-align:-0.16em;
    margin-left:0.10em;
    background:#e4c583;
    box-shadow:0 0 8px rgba(228,197,131,0.6);
  }
</style></head>
<body>
<div id="stage">
  <div id="top">
    <canvas id="gl"></canvas>
    <div id="water-fade"></div>
  </div>
  <div id="code-panel">
    <div id="code-scroll"></div>
  </div>
</div>
<script type="text/plain" id="scene">/*SCENE*/</script>
<script>
const CODE_LINES = [
  ['# ---- colombo, one minute before midnight', 'cm'],
  ['<span class="kw">def</span> <span class="fn">lotus_tower</span>(height=<span class="num">356</span>):'],
  ['    stem  <span class="op">=</span> <span class="fn">light</span>(color=<span class="cn">EMERALD</span>, text=<span class="st">"SRI LANKA"</span>)'],
  ['    crown <span class="op">=</span> <span class="fn">petals</span>(count=<span class="num">32</span>, color=<span class="cn">MAGENTA</span>)'],
  ['    spire <span class="op">=</span> <span class="fn">beacon</span>(color=<span class="cn">GOLD</span>, glow=<span class="kw">True</span>)'],
  ['    <span class="kw">return</span> <span class="fn">stack</span>(podium, stem, crown, spire)'],
  [''],
  ['# ---- a city breathes in reflections', 'cm'],
  ['<span class="kw">def</span> <span class="fn">skyline</span>(city=<span class="st">"Colombo"</span>):'],
  ['    towers <span class="op">=</span> [altair, wtc, mall, port_city]'],
  ['    <span class="kw">return</span> <span class="fn">scatter_lights</span>(towers, n=<span class="num">7500</span>)'],
  [''],
  ['<span class="kw">def</span> <span class="fn">midnight_sky</span>(year=<span class="num">2027</span>):'],
  ['    <span class="kw">for</span> shell <span class="kw">in</span> <span class="fn">range</span>(<span class="num">93</span>):'],
  ['        <span class="kw">yield</span> <span class="fn">burst</span>(word=<span class="st">"happynewyear"</span>)'],
  ['    <span class="kw">return</span> <span class="fn">write_stars</span>(<span class="st">"Happy New Year 2027"</span>)'],
  [''],
  ['# ---- one unbroken breath around the tower', 'cm'],
  ['<span class="kw">def</span> <span class="fn">drone_spiral</span>(t):'],
  ['    turn <span class="op">=</span> <span class="num">1.45</span> <span class="op">*</span> TAU <span class="op">*</span> (1 <span class="op">-</span> t)<span class="op">**</span><span class="num">1.65</span>'],
  ['    <span class="kw">return</span> <span class="fn">orbit</span>(lotus_tower, turn, pull_back=<span class="kw">True</span>)'],
  [''],
  ['<span class="kw">def</span> <span class="fn">beira_lake</span>(t):'],
  ['    flag <span class="op">=</span> <span class="fn">wave</span>(<span class="cn">SL_FLAG</span>, wind=t)'],
  ['    <span class="kw">return</span> <span class="fn">reflect</span>(lotus_tower, sky, <span class="fn">jet_ski</span>(flag))'],
  [''],
  ['<span class="kw">while</span> <span class="kw">True</span>:'],
  ['    scene <span class="op">=</span> <span class="fn">render</span>(sky, lotus_tower, beira_lake)'],
  ['    scene.<span class="fn">drift</span>(<span class="st">"Built by Kasun Chamod"</span>)'],
  ['    scene.<span class="fn">shine</span>(t)'],
  [''],
];
const FINAL_COMMENT = '# wishing everyone around the world a happy new year 2027.';

const scrollEl = document.getElementById('code-scroll');
const panelEl = document.getElementById('code-panel');
CODE_LINES.forEach((item, idx) => {
  const row = document.createElement('div');
  row.className = 'ln';
  const no = document.createElement('span');
  no.className = 'no';
  no.textContent = idx + 1;
  const tx = document.createElement('span');
  tx.className = 'tx';
  if (item[1] === 'cm') tx.innerHTML = `<span class="cm">${item[0]}</span>`;
  else tx.innerHTML = item[0] || '&nbsp;';
  row.append(no, tx);
  scrollEl.append(row);
});
const finalRow = document.createElement('div');
finalRow.className = 'ln';
const finalNo = document.createElement('span');
finalNo.className = 'no';
finalNo.textContent = CODE_LINES.length + 1;
const finalTx = document.createElement('span');
finalTx.className = 'tx final-cm';
const typedSpan = document.createElement('span');
const cursorSpan = document.createElement('span');
cursorSpan.className = 'cursor';
cursorSpan.style.opacity = '0';
finalTx.append(typedSpan, cursorSpan);
finalRow.append(finalNo, finalTx);
scrollEl.append(finalRow);

function updateCode(T) {
  const maxScroll = Math.max(0, scrollEl.scrollHeight - panelEl.clientHeight + 8);
  // Smooth dreamy upward scroll from 0.0s -> 24.4s, settling gently right on the final block!
  const u = Math.min(Math.max(T / 24.4, 0), 1);
  const eased = u < 0.08
    ? (u / 0.08) * (u / 0.08) * 0.04
    : 0.04 + 0.96 * Math.min(1, (u - 0.08) / 0.92);
  const smoothEnd = 1 - Math.pow(1 - Math.min(Math.max((u - 0.80) / 0.20, 0), 1), 2);
  const progress = u < 0.80 ? (u / 0.80) * 0.88 : 0.88 + smoothEnd * 0.12;
  const y = -progress * maxScroll;
  scrollEl.style.transform = `translate3d(0, ${y.toFixed(2)}px, 0)`;

  // Character-by-character live typing of the final New Year comment (24.0s -> 31.6s!)
  if (T < 23.6) {
    typedSpan.textContent = '';
    cursorSpan.style.opacity = '0';
  } else {
    const p = Math.min(Math.max((T - 24.0) / 7.2, 0), 1);
    // Natural human-like smooth typing pace
    const count = Math.floor(p * FINAL_COMMENT.length + 0.001);
    typedSpan.textContent = FINAL_COMMENT.slice(0, count);
    const blink = p < 1.0 ? 0.95 : (Math.sin(T * 5.6) > -0.15 ? 0.92 : 0.08);
    cursorSpan.style.opacity = String(blink);
  }
}

new FontFace('DejaVu Sans Mono', 'url(data:font/ttf;base64,/*LETTERS*/)', {weight: 'bold'}).load().then(f => {
  document.fonts.add(f);
  const s = document.createElement('script'); s.textContent = document.getElementById('scene').textContent + ';window.ready = true';
  document.body.append(s);
  const full = () => document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen();
  let t0 = performance.now(), paused = false, held = 0;
  ondblclick = full;
  onkeydown = e => {
    if (e.key === 'f' || e.key === 'F') full();
    if (e.key === 'r' || e.key === 'R') { t0 = performance.now(); held = 0; paused = false; }
    if (e.key === ' ') {
      e.preventDefault();
      if (paused) { t0 = performance.now() - held; paused = false; }
      else { held = performance.now() - t0; paused = true; }
    }
  };
  (function tick() {
    const T = ((performance.now() - t0) / 1000) % LOOP;
    if (!paused) { draw(T); updateCode(T); }
    requestAnimationFrame(tick);
  })();
});
</script></body></html>
"""

SL_FLAG_B85 = """
c-lRB2b5G**X21kyjZVt>gwDi36e!cl-vz;Lz6**WR%!sI_I2o1e%<hoO1&L5>yZn5K#mL1QfqCGynW+{#kR2Z)VmytJbTku
D5#MbMCqO?EQ8n(Y*<{Z8bK2fz=bBd>qt%3iUH!-E3^0k6Y%$jxTWk3Ottv*9zf$HC|eeUp3>oT6(IIezl3-+(p0JMXzna?{
@HSw(-mLcyk>-*hbG3V&h_{oe$OXY4u#JoJ%WbW9=8%xDZbj<M;dFp+D%&9dNN0S~6hMTG)|*EopeD5HHo^jZOH?Hu!EA+}Q
=+x8VI2{C)?1w~dN_VB0EeT#BbEQGE5FMcf1*9KeT%@S%9!F9PoG#XBu1ek<<q%@(}Y?7!iuQo26}j}+pK^|W+4t{8*~ky!H
u-MND7OQd@<v=yJ37f&=T9j7cEEys<PR*hwACQ2#O^sEJ@;?<_ARP%*2^>&JMWvz5(vDCU$evl(SE0bT8D^H8%XXVPX675cr
e7%ZXDkghZ(Xw%BevF(qLdlMlG6%8TD5-R`Ts}tH_qlo_)qFF<ax>F<HQ9V_xv_tqY1e1^{@JF3^Yr73P3Kn{m)06r5{;{g=
1WO>YrJ}Xt@dTSaeTSnFik0lk?Y3Er{j$4$>y8smRp(DTbVX-tD71A_$J+QBh`8>*>XA2xUj}_W|ekgiFSCtx_6$o=`;24BJ
;lGTERq?G8}V9p;(04nRNGRvZcrZ{lj5k2N=*6J_v_*-O$#6b_R5|LoY9U6at^Lt?FaB)`sqN(X9sE?Ic%w&_@I5qe1-P0QO
K^^yAm2sXOCo)90jdt~A~v4FMboJQ}nKX01QSk-%aB7lN82`?4i}6lfv&YEU-!W^+%D?9HOCOzO&Fo=oaa17|W=<3L^vd^K2
7h+{FRV*n-rSp}vH;>@6~Y#xv&2jwfl|BhTaFiY}fFi$Ev62P(sOv^!E0Op0dF$2^opsWD<D9%?$v6PXR9)s(bV(o0QZUNbx
Yo>hzVNiQIq6;0_jgRWiqq~q{9Y|z*64?QUzXQWMZ0K*f)fo<Yakq`^ageWjvZuq?lVSXEBz-)TJQ+lPj?*qxvR!L%=L$K_u
FgfRVzTqg63c_Frd>(aF&1?qzzU|8S%M2po>XQO83C2H(ElH0mY@=ouh{VAs;(5&mjho2B%W$ns;$`YmRbX|RC|_UFVsB+nm
b)GCr~Yk=^3&mTXSTq&MeiDE?d$ha|$!1a3d8hi9Y+`G~2~8ebZ7cV~FcBVj3dT<dH0M9HvI&fegNL6)m3%)d?1TXbAKTCBr
+Dn64!HT^`#*8vh<2-<yr?39(%v`kk#q%#ZrOnFw;wgZo_MMpyDYnm>zXPomf_k^IR3`eK##?5O;3JAJrCZ43!4=@jzxu=?8
p_-#LZeN@UEVIB)Kk?Ymg&|*_S5-OQYFEs^J*+Q!vVInGQA!X*EVl5zz>PrCU1Fj%ax@^wV>{Zs_dRLoTM|h<rxWW=tW)93&
tgBIq1G<dx)kIF9N+MO0sG7?3bZ%rzmQ-+UoaKCel-+EA3nk>+X4B*_{bNEiVtLvqNQ}Y*Y4mJ9YhFl_Co0-UVPt3r{5XURZ
AV6S#gSb|Y<E84JwB-qjOz|DopwZ8e;<HfcOz#)@VF1Jy-Qw1^H(GJ^AYUXaQ@o>_I$ba`w98wQTp2+rP}ArYU94&V*cAX>G
?r=e<PMo(#8Qz;d-q-wA>t&M$}Xy7pbmVTUeblyv7z%WezGg1!QnzF_6yz<A5bGEkm&ssP=kWSd+6&y(7HV?*FqYb6}zF6yJ
*4@WTgO1vCNWG^XcD)<VryZgOXlphK%%FOJ~X_2lL{^-{GlEKnc7Sk4%hHHIV(A!keZ#Zq=Ek7iF(sD+bWK50Z}7TJ~ziXg+
<qe%Cdu54m&GO0I=?6N!3{ALK=|Bzg2hi8MyR~^ZV5zLQ$7<)dPJsUuOU8+9WFFo1@_t(o6LFOFlseCtV!$fEGG=1xGZDX8y
D(A^etFwjHSc0>dNx(0Voptu`Mt7S!Ye==>D^%@k30;B^hqwxPnq=fC)_-GP?`kW4SZxiiGzXUH-a^%p!A*%MCjd`Co<bCn>
r&laZT5*jYp{mpT0$<C*-sW|)srmM;~f)%wZ1^dn|bAQB_o!^52jyM^Bc9&g(6xXucM2C1!$;=eG<+_cBE15=#U5!{SJ=qN+
$M(3BC42S>6nUpFXD7JEMSqxgC8L#a_oyvD1HxWWRk(AJ3D2*v{^(!@G@qU4*C32rrS`i$D?$YCM-yV_Zu*Ti1YEFACTimIL
N=R13Jh!5+5G)u!GWQe_Ir;l^4ZYtSD_OwCZNnX*NsQb2BSgw+^96}q=XbC;-&64hCxItyfbzHBR2oRua4Ii$%M(d39|u!WU
Kp4=V*CDR<UC9!?XvB07MCIU_|c+MD}8Uv!&oh+ocoB5YzxH;Rxx>~`DXaleUiO|`=a5lONjcSXL?O@cq0{g*O`(K0L=TGSE
o&r9(+>YGo#r_t{ANMCeeoTMpNp4M1Za35Wo8Y%y>ef!d6>4z0WGqL%1nDe*ag<MT8)6IB7=cxKSVmh<BGdBGTxSkm?`k9d;
d0%ZM5HwUsmRl*mMNP>9}{;-XIio5t}zEy8zKU$O}-jkL}0BR++Yq9KWwmvHrRse%t2+UJBRD3D8&OV_E?t7#xkPKAoMfDX^
62vA~lvZj^$6r@@ZsyJpHzT-fSS7b1Zy7D0DV35YP!|2CxI^Y-6K3u@UWHNH~n@e0Z$=KcdO6gXx10={H?b^ty{}$j<{r>e-
`@$=&YkhxzKW!_uqc?2p6hmUnz*k}pd#3xLb1G#l|#faw5>kY=Fk=%S!KE4^z`%>#3#7SQC1XtakGDb5vuBJU}{bGSJZ>}g;
mgPa6PA$L^i0SyAU5?UgMS2)9KLqcmpL(AR4#aeI?4XBVk6{@>Lb`;3wEZLN#=u4?KAEkweOA)6d8H4ySV2p{^%;X!Fl09o_
^*n4Xrgt`wZTTiD@;j(4>1M`YKo5W$1$+$Ve0W=o=>P*mc8@UsS1cDuf9_9i^&mHUqR9T2ZOG#R?9W*KM<oAarS|HmEIQk({
o2+JA~m5kR$sB^Okw&$LZ={z^`8Nl*46xvYnF9U&J@r^<>!OD(H7ch56NNXIDnP9mg+ODW{%Piy;<S*1fQ*>mopPQ`Fdcc9@
6-J$koh%>y?g6W!4Kt+Q9_9Wr3}HkTWU3wG6B)(6pGVbNx$A76GmnuL3pT7$hT*L;_B;^WAHuLs{f}G07TF_b1bvjdV|mL5H
-*m~J$xJ@&F<1i>IcABsgF5sZ!L3PU5BKT`e~MgBILy&gdyd_ZpZBKP{>jn3pk1m5h<?sjG0jFrA_ptqXv={99cCsC7OjrOo
6M|ip6S;N(tNInCc1bowC^Y2Hss!l=KV9N4Ywomeu2ZtA9#2PRbYTCBNw!2%@6RGwGTa9~L^&9opUk@8+QoTDC2Nh2Yez3!F
y~b2M-8?_sw0niRFF`GvZataHb|p$VvD$REEUHT^ps0C)eFBo9NJb-xMKTItswgV2bf!Q$DVTFPSu+$iE+$v2*zR&G9ohk+y
V2P0ba+Sdp@(!-Faj|I#3GOn+&I3+#*a+T`rxxj^7k?PMI^o72OoS$eh~HlE;$zgXFcTfAo*Moy;SP&^IJOlYP8TY)l+2zh|
O4RaxJBN3czfadMr!*s#2>A4bBEf*--00Zz$(;oTpZ}P9&R7=U7@RoL^PyFAr%yx0s%`n7(cbxxd~1rqx<C(Q~cVSu@-j1?p
6vc|5S>Pb{0_Y%!{_b(!Trs(L)n*s{`D7G;?We5x*w^{Io9juxv;a2&u~B+Ed`3(_uEO08vhrHU*ah$U0-bT-*pYGETf!iab
2m>zs|4;tN>eC)$6DzszRS%E$_oY-ssNc)SA;O=|m*CFKZqxo+`$h{Bn;YZ}r$Ml<?cqs(W4VBIo(6c#kxlC?s>#8?}RT`po
o5jghWA<e$W>N5QUG>%ydGBhqz!6xd1t%EROGWnoyh8r#3jW#x*K3r$sX^z8?Dw|WZmjeCwA=dQPRE;L@~b0q-6Z$PweEdu&
3R*t)M#rz)IJTd%(SWFEZXN?%#%#=@?Q2i9;0TOC3~W^aJs2<wrvFG(*<@!(PZL@91m)4uzs~hzF0v7_V{Sbj>XLjaAT%fj_
Cx^T}f;=LFDL|?t;+bdv*aI2Zg}6uA<K$8DsyCk>saO*qvVF@j&wDX!`3A`rv)|;UoM}eAty-9V1^XC#`vSCP&Kl>7}x#(Gg
Z+a;Kq|%ghxf&nnOpKh&<2Nt+faYh`PbHLO5)ud&-tCORK%b$nTDy}gdztY_b^=YJjNua2lc?zH~A({i@hdwsqA*kVtzJMeV
AdZmJ;k1*ngT88QJAfS;zqkw!W(a%hLibWbsrE!7Uf*$HLw=xImG=xP!lTk?_S_0_#p~m$(xwRb67LlxpSU3?&Ct}GWU5#po
qk3X&H!`*-8`q1D>Wck?ptp@gcfjd=VN8#MqwN0~OaF-FPX@E^-}7huRWyGQ#UA!0KlH^P`>=a6m2cM3D`jw@P+IMgR)JJ$@
ijR@i&ZgPNLk#J3(m3_%f({0exYd=N~PRY(ItFKoUbA_AiHlwd}#2tILrNJ-dbwAy~)#B5qPP}b7zC~%L>=G8(qiZ0uln;&C
8rA159-@jUB7C<~U<llDQ?>QaIg`I>wYa&Xg8w<W4eYjxxq;%50!>5ybKOmO!eBL|zMOUa;v>xqKoIk7bjz(OCHzDVm6a(<;
5(B)YSxc^uP2a5*mEkL(EjgUImq<kLP7-C@U2^S_4SAF=FjWBJQy`Nw|j!TX~A`R~KoPahL;zCWC+KG?y&Yl0gUQleLy1CYS
A8jG*d5t=Jo*8(JgdCz>8sJFT~mdU_YgId)q_`yNvt!?J7n*;VFhc(6dT8k~WYNdNy?YGw1ziqU)mU&uBoImb$*GBsmQ}r{e
Nid}ez?K?%W0$~fABHq_^;Crftg%>Q35f<8BTJ=|&AV4xXE7@1ZmuM#ku6)cW{BAbOql`t@oecpDmk7_;)naO*UTabu`&--@
RJZewi_MSlTPT(C%(tV^~C6RNK^zF)d>cLR`t~Gb;NJGkp~~q=fkDH#z-$m_>=yqA9)_df9Xpe%vK-nWIt>ncN&!}pS(bv=0
L=7QD+Tmu!Uz*?Q@{}m)IWf=G8OJqT$a4$ZG4{JUO^!vExL#_3n1(nOx_&65~pRezwqiy)p1;USMmv`-iR8Z#H<Ac5=-DaZ<
nxfX@Lk!CcFOt4L@igp`4&jt9qsS@g6R;0-g3Lz(7<Os&)d>K&oA_OMEONSRGcyT0-^w#yaLxiY*|<;Pw+1sgvnX%iK0Fz8@
r!`jpFz36y9b}E?s*zP2%4fgjzFKeogpVY|?h3q!)n1_7z4*ls9aokJKBl)9#^hsa(bgA}ex4;fRY*fm8`WhgM{bvmkb7j3P
MDVUf!0V@Je;(&smYKv%H`l*7JeT@P)sU57NeT~WnBYBKWIvqcJDqPomgl)#6L_)0bEV9BAk`Mv+cw>z&$3DjY|<*LnqW7r_
Gl>)MpaL5bN|4mzMgH-zQ)PM&K3H;BujjVrP36#!PCCM6<+5E7eivDBecW_YwF^?w^_N_Ozv%ENik6JDQTRKxwBMeP_Plw!^
uZ>_K$B9-^PUAB)T2xqC=Rp%8(99WV?bpRR0QWm58`F5y0;B;V(w;-}><%=POSRutz)bL9<-#GiQJn4|EB@QlvSmZG$5$83I
a189(nNM-s(6%S79s4X~O@<#JGQgs)|R^-6unttR6_srFTs{b0Il%PMzkzI-Hwx2)0DFLjHz7faRK8}xe{)oV4%p>*kBIzL;
)Zf}xaol;+)X8$_J-yCBt%WS!F$OdPdS}_}10xON65-}y|-W=|!Xk)+GBwcGj!M*dwW5ragpMwSSHOa@pEcgtg?|b>^cbTYp
fAkidmV{AolT{{uM92LWa>U7wdC7@Da>7RsIp`h}J?5r&yGk!sYGRK2X$Sdfn^NI3GC|Mw!x!0y<wVMr-Mgm*?@kFmm#=PH<
*XU&oG$U1Z<$^~TidS(oG*_EYNTJO^&QT19m{duTyMWrVcD_T)w0&SG0wI>UcHzHHyh~hhuGgvkk^OktvWoCgr_se#Uk=eEq
S_||GuBRIZFP=C2ea=NF@)i5|h4|_#{Ujw-+kTEaoT-v9%Vf2U4Z|$#Uf^Y?w=`XNtUQQhNnLC~*LW%Jic^HnzLi^-M%`dlK
r$zQ)2&7-Wx5TQsuAg!`@Jn2VeVB&{LrR3JNKBIhIJU-ru{MC!Mw)xow5KXyF}^?3AW{|i(PuW*06(YG(ty>*Ra>vG2uNt+G
$siJIIVf?h6{CQORc{_cuS^9O4bf<y*unC{-BagPRZ>sTpE;*HfC)43#AwJkl{y571ev-X8#_u-KV<~t#6R(!iYvt_wX6eap
No4;*hO>mXsWk-(hMy-{Qx(ff*))U7(=2lCSb6neOpL^)#khSrHq3*p>8jjTfzCQcQ1k+}RY<=e7TbxA>%m5Kp=}iKkpw3{W
2O5obhnCI2sQ(50Md+P3njaCa@59-eIlR8X15yYi@kb%xIG&zIcUlOQ#StJ;-3pjZj|pxSwvM_#Omn4MGkE)kfoiCvxVx(Ot
{}n-yD;E-a?-2!l!%Kw{`UU_4LJl@?tMO*hsHe((`%bOqM^(54X@aN7+A5@qe9WKksBG(#ZZbcs7SzETmUT=$&<ZcbsJzu_Q
2kIalUUCbTlaX@>$vX>9Fa7S|7!^~3F}@Ms#{u@ZA;Xgr)lCk4Bju$_b<1l#HK0}qXCOGkF5oec=4sUE4-NlpdgrMBd9dvYd
-?z7Mhl-2^)0M-K8*g-m+uAE3GU*=02+65GGml#iSh$#y+k^LlKqCY1NbRRDZi<{iBIX?7grZz9swE8{cY=L|#gP+b6xhB6K
)UH(7uGToN)!R=OTF;iae%x+)b%;D^5#kRKI`H{CY|V#TjpX@0k$w8#&+?atgapBMuOJ83;;|Ikn$OY(8501e_-A$)3osfn2
4NuJAeAN#W68tGs{Ukm0-VVsM>0v-LY;?k=paK^6LdGQlT6xj>>!J=PH=ndYCr_b43fSM^K<w=qWNF3?9C|Y)o?CO`Kul2K?
e~vP#wr>X7imZ_=$8a-m4U-?n=X(O^qy~XA1bBuLZWGjZwcW`16>y$BIM#JU~unD`^v)hf~#)sRFxvEKNF??S0&0{b`%@WT!
|j{kp++slxvHAiO>dZ%*LL<K*#PcB7iL=CP|4_;53Qb&&n*wEWLA^3U7Z#e8}sk+vjgQ#|T;0UTj0!YC96AB+Tu0+?py$I|8
V<>X8O+mi(63d!kQQn%8?+pF-7>d$)*GwER^0&gc-@OdI;x;COD^onlE>j6~Eae~bMHHyC(N&ko@FGrA<!|Agj?C!hl<R{YR
CA4xHZe6S`_sU`~ml+<xZL+wKXtWHFQ%vUUp#d9~ITpR|&W~~Y&o7nd2k5CBrFyR8WI8>WPPVRa>|Sf!X@r-D#m=Ro_`h!QJ
l&_iI*yO`D3|iB`(`*BhXx!>^IooX9Llhr&eguF$Dg){72y9oBmL`){P)wmWvOE>NDG0^L!6BuSivIXtAv=zY&9L7cQ*(=@1
JFkWZ|U>a<LfKrx>iK9lDyay9Ih$$$L)no&$TD{o_m<3c&z99Q$Lf|9dq3BZmDxj0v#64q`%^6{5}K{`8jt<VipBWRY^GSvr
tN>SpnoPI;zZjVGmsyTKlkuh=qBO9Uysi~V|&{R^iS7h>9-V0*gP5MAp`k=__*Kas_EtTgY9H=oO5mrL>aKK^8{`AmiH+Zto
v3~yQcz%29@fG-OIw}0yX$0h0U4&_XV`(&Q=Ry}@O3%8rd;~n(%DY^cWfI_fmGb4-Y+1y;DxXOi6Bs6d%yt1wHTp>S{j;%#_
p%QOzq+;)ED=^r=5a<_z@4HEF7xZ!Chi~J32lOz380Fqkwhz$$a}@t0hQ1uepA98X2h%45nIH84@^l~y?7u8lo*(AF>?G%Mq
zP_mERZ<}3y~IT4#Db66<4y;$mwgnT5rwlX<1@3O#vysv+-@c<-taKW^dPm2sL}Wy?KfGOuBR?OTJn~H_UbxwF}Kry_w*sk%
O9SAz~h^QoNbWvwx}U%_;V3zt|LxmNlNM70T@mq8q@CCMl<#y%?P3x?8B4HP%qSy6cJ%^d^hD(%tHj47NWNTSc{(;&<zrkga
wUS)`$Dgbl%lw&4TA=!ZV?frs?<kbYk5=Y<cP&_&OS;P*Qdq1U|_#$LtH*CW~Mkz8E78bSXU!TyM(ujAD>r=>rRk>7SJ2|@A
@(QOEs^_JOYN=CIFT->AW$ujpZE$m2cKvI}(6~H{e&lN4%WUr8Y>3&kmQlpGhS?pMfv}vjBQ;^qyEHunoOJI>-pLEn(gM=7T
Zv<!XpwlUiSBLTL24lJIPWGC2ePO-TB;Vag8^$?vq<}_;U;b@$w-vljxE?vOV>Kv=F6n3nJ0!YsDLs%yFPBSKD%tvEGjDGr?
ajQKlXozr4i-K*g7ou|PXgg%AAIP69@e5x^7Rlr9Yij7Am6-8#U%Sve=0_~H>22JvHZ{B?9U|iAFcdfXW2iFYK`HR89;|2nT
j|QVF6%@q!miOvVNiGD_lwKZEHc!L@`@2!Fz=upDGzOmVg3oTjJ6Wr>m#4pni_FAi_LP;^NyZ)mm!{68dwY;wV-e)fQis6ux
O#@S9fo`F?h-+L_nJy8>*dvTVN}#J{)d2bP9bn%guuBdV=IMVeDIoMfu41UcEG9M9%QvhhkKEuMiJ7LfG|F?F)abP5`v4nnC
WZsdJ~Sae4g)s95Bhsd@N*=F+)<4JE6r(0_{3YGH9c0?$aFW#zH0{fd`>`jvP@;Lu>4}G~$+wqPs15DynjY2ZzZO>T%bS;(3
wV*stV7C9zSJOZ=KrKo53rIv~SOIDgxYJDmr}Ipgi^-8xHEonFR+hyWF1}q(dA{xx5>Tx<u$Vcr!CunS`{ya;Z>`e7If0dGn
_P%Elj#0mUkhU6stO6K(u0KXTO`|scq04`F;cApCB>_r%9W4j<JB6WSz-Pd{|p-+t8$%#PKiO#LePT{MA%1xd_)JK)#JpTFs
|FdQMUg!T&OhcyYA$6524V~XT!+LX!<fr9C`e&VeG+N?NmP7vkDF;Na+ElbTsB78vrm|h_nRfAbug}D^Y4q!DXteRC8qzJq?
s}RFXhm>(MekR5N;NhvJ-nKcn1iG!_Jyg}x`w=&^)MCG>M73y`d&vasH2+K1G1^tH@!2@mK|i<}eYt!wYyJ}%(VX5*iir0S1
Euk%)@o)X!aFI#gYOC~o`xar^6Pv%M|^2xPYI;S@#MUngoxOTL{H4Y4s07^)_1cMO+k@XK{BZNfX2BJIeiZuT<1YQgmdIf(r
g#0y%{TV~=^da}&$A64vKlG;i-jkabvvu=u!+d3mgNuoB4xu9v`yvh}=+FM!@iRxZRha`s|F5?CvY0syq_w)fJHdN(y>T?pe
7;<}QLBHq-koZ7tnqIL5c;;T6~-f(PRJa<W$n#d*0|1<+3#&}-rHdRe!XMe(x3~~p6_?q?ryeyx6XPr)0=L%%9x{AI2Vdd_%
$N$LMs+>L27`=yL3E{To>4T;<ArO>IhstN|h82fG9$xe(YgLLXiX${&5hFd<TZK**3`Zx<5V{NS+TPqQyOrqz^wNH@lIa`_t
FM<-<B@2<Hv+Y26G`H&dG6lp=*4gF-CD!HAzAjsPlVw`qV&fK(XX0?Aru53aR_6v)<OSxK}S={9SUZeC?EzEIS)cB4%9iSkI
J>dLn@KOI3V<~ZRpShP8sJXe)wY4T#-NOyZmLxSr%bgpRoZb|!h3Pai!M+E08=5%7sC060uWXqNe$)ERsV?Uj*oGK(=H;}@q
w0JU07>aR`iX<~&01ASYVt`O+5yO#$p`YJ==oQ|?wjt)1{ot1Y0zUlQU&wUi{`>UDe)P|1<!mSu%(g0o*Uh1|(`n;OX^Kl84
t_^qyq{CyARq%ZB{tA92FO$Z;V_m7M@g}XvrlZ{GEx7aiTcleOaGEVSuRu^B4sI-63vyzEo+D*P6VMp3$Z;0gy4)qaGv{i1Q
zFrpfT~NimhF#dMXrmF|p->CAn)ra<DTA)GRbauS@-Zc|VyapUB4>^>oV`JeI+VCzH6L3YVAwjwXUOL^l!vU*uiD4<`@;(Am
6Wu=yX6?AO6e9P4lS40}45KOUr<4rVm~4M>{X$?F%=`kA=#b7i(y9xqG*z@fkgGi73+o;l7sCRi7XFi!M6q=N3|Qge+tut8X
des?lZ<S5;bUCSn>bfT|Cc`4B4gvV1=I6LzZry_`z6xPy6B+-bYP-w73$o@0lnm*G277&)A80BV9l@d_U(S0!6lil6A#xM)d
LOhBfu%~!MpO=p25Yg){h{t9sn9wfPj#4B=0u6~3(T?aubP#kB5<o~85j7xMU$&Qj+m_z!#%}lIw|cM}UHJJhzEdOX0JlkG3
zEjSHQ&4dcde8cd-x>6*1T`Y8m(8&QV*oa71Ol=AP)pGL~I0My2*y1A9>U&fY;kYg*#bi3oA1Ma+y_-e?bCMi58EtaH2(v6S
mGGBD6=Gg~DR+PbjfOv``WSC|<`RolN|viMXxU7h)-rBqLSwp3QbXJ*c)8YX=fdrP21qTuX5&$1<fu8RSYOIg*3Nv&hE9m^M
LZRuWhQWFRhrE<b$YB>oi$@B;@gP4-GBOk|scTRCo_bQ2{TM6MCH%VYz^DlyB1vkeRB);Qe1T3%%3^MdtL1=@);yi`Ii6hPK
!Qxx!#K!>9^_fdFrMJAVU4-2`yPGGl(*H}Y@3tuC)fXSPu*hQhHF_ZAD*HC%&+gQVtc&3VrrG)zpJ|vU;{Y2O<808O9Q8<wZ
&ryUZ57s!-_Tr%Qw1s`Y5wADPE86R;Ok&cM4y57LYTB>>x38p|mXNHeDtAiYKy(oh;US{QV=w_96<YwD1l%;<&Q93K76ls#X
#i4>SP!_7(gup<0F^-MBBXT-=!S)`W0|zTE=^RGU5S=QyZEpB*sTrf>b`=uk!f$8!AX8sR5Wl>Y<8FE?p$uGvIN)Ig?}ehCg
HFL|NHrha<i|*@D}OrBHdGD@`$$;7N1x#VQ~ttK{yV=;F}EoVJ!wpe<ZyThrC?@u^k2ieAY=nlqO%RV2}4mm+S2dE!O20-V)
CaXNsp0__la#Nx;o<Bxk0E9!ZEZAWnASLb^n*5yVs*s)CDyiGYbN)A&J+Y?84W1XzF61E~Tm04#lry*iB7&ZV`pplQB5%^?p
HZOx|_jxcsDu;dSMd`gt5ek)e=C^iS^IKW|V-)5?gBGsEggp(dnW)c%eSg9UTq=@bB6H%lEiMQhOQaw~$=SuE$Vu=TBF|e5c
pZcFZ@;8A|{&tFe0K0<UZ;kf1MCcEEawpUBA=-jI+Wc_KYVZ^U+gppIFKg(x>)7#PdL)x>SpfxeP0kLgrM+bBK&@?<EsWXPO
OCF(v%A^Z&2YS<8G$^`%6Hm$vxAkZtU#fq8ZD4Xx<qmnTCB1%iI=sL%Ri%~Q=x2{JSjknR@hid#{ip7rFmSQud}&2n`dGR4S
BIenPc#=Dj%+}X&TM&SSmw3B|+9ApIuzkwe^Xpjqp|mJ4=0*q5w-_fUU@9EAU!!J?1Q@mSmNdTi9Z=KNgsnxbtj-#p-OZ%-)
me2NH`^*l2}`eLRrx-oQQrI+D=ox}5xu`Ao6WT1G_b&sXppReWzE?oFgS5~Ll8T)b{xE^UmHcE|G*dD6v7<w~`3u|hhUEALy
yx6WhhXY%TatZXdL9nLd`(7YI4KGy$9-DF<#DXW}DDyL$_6jC~omrds7B0lA{Gx&!2Y}YdBz#92*B0rkU4kt=2aZ>X<sbnJ0
8p$iBu>Gr~Z>yDi&GOwQ>Hd2D<0kfaoAk>z{>xVW!zS@82fbC#Zr1W|s@b&)ex;aS$mbXH<xBbU^>X?CI{8k$vS+2#G+Qbd!
!w4{qOq)UDzBf(*Ugctrt-`fo;8Y>P2ub2%bS<__xPp-<o^KXmSS4
"""


LETTERS = """
AAEAAAARAQAABAAQR0RFRgARAAkAABDMAAAAFkdQT1NEdkx1AAAQ5AAAACBHU1VCUDNj+AAAEQQAAABCT1MvMmtkcS0AAAcMAAAAVmNtYXAB/AJPAAAHZA
AAAGxjdnQgtEmxKgAADXQAAAGEZnBnbXE0OWoAAAfQAAAAq2dhc3AABwAHAAAQwAAAAAxnbHlmij5yYgAAARwAAAVMaGVhZCNzS1QAAAacAAAANmhoZWEJ
uAHoAAAG6AAAACRobXR4BnECzgAABtQAAAAUbG9jYQVrBpIAAAaIAAAAFG1heHAEBwPzAAAGaAAAACBuYW1lIh47KAAADvgAAAGocG9zdP/bAFsAABCgAA
AAIHByZXBMUZ8zAAAIfAAABPgAAgBe/+MEVAR7AAoAJQCFQC8JBgAZHxcODAYLAGcXBmcRH2ggihxnI4kRcheFDAAjHBcDAxgNCRYLLh8DFhQpJhD87Mz8
7DIyERc5OTEAL+Tk9Oz07BDuEO45ERI5ERI5ERI5MEAtNB4wHzAgNCF1AnIVchaIAIgBiAqBFYEWoACgAaAJoAqmFKYVoBWgFqAXoBgWXQEiBhUUFjMyNj
0BJREhNQ4BIyImNTQ2ITM1NCYjIgYHNT4BMyAWArykglpNdIABI/7dNaZkv9X+AQrLZ2RpxWthyHABEd0CDlRmTFqvnRRx/YF9SlDKtcS7MUdJNTr6KCbe
AAACAFz/4wR9BHsAFAAbAExAIwwVDRSLABWPDRFoAHkDDY4YaAmJA3IcFRYADC4OFhsWBikcEPzs7PzE7DEAEOT07OwQ5u4Q7hDuERI5MEALzwzPDc8Ozx
XPGwVdJQ4BIyAAERAAMzIAERUhHgEzMjY3Ay4BIyIGBwROZtR2/uf+1wEe9/kBE/0JAZqZZcRr+AJzcGV4CzcqKgEtARsBEgE+/tn+9HeEgjo/AWl0d3tx
AAEArAAABC8GFAATAC5AGA4RCQMAAQZoEYkMdAoBAhYANw0JFgs1FBD87DL87DEALzzs9OwROTk5ETkwAREhETQmIyIGFREhESERPgEzMhYEL/7dRU5QWv
7dASMflmqfogLX/SkCqnlojX39fwYU/aRdZtMAAQCsAAAELwR7ABMAMEAZCQMBDgwAAQZoEYkMkAoBAhYANw0JFgs1FBD87DL87DEALzzk9OwRORE5ETk5
MAERIRE0JiMiBhURIREhFT4BMzIWBC/+3UVOT1v+3QEjH5Zqn6IC1/0pAqp6aY5+/X8EYKhdZtMAAAIAlv5WBHcEewAQABwAOUAfABoOBRQDGmgOFGgIiQ
5yAZEDkB0RFgsyFwQAFgIwHRD87DIy/OwxABDk5OT07BDuERI5ERI5MCURIREhFT4BMzISERACIyImATQmIyIGFRQWMzI2Abr+3AEkLpZlwNTXx1qPAWJs
X19ubl9fbJ79uAYKqGFi/sz+6P7k/tBdAfGiuLiiori4AAABASMAAAR/BHsAFAApQBQOFAMJCgAUA2gRiQyQCg0JFgALFRDUxOwyMQAv5PTs1MQRORESOT
ABLgEjIgYHDgEVESERIRU+ATMyFhcEfzCBTV2LJhgT/tsBJSuydzxzNAMrLCxBPiZsbv38BGCuYGkdHAABAAAAAATRBGAADAC/QEAFBgUJCgkECgkDCgsK
AgECCwsKBgcIBwUEBQgIBwIDAgwADAEADCUKBQIDCAMGAJALCAwLCgkIBgUEAwIBCwcAL8wXOTEALzz0PMQRFzkwS1NYBwXJBxAIyQcQCMkHEAXJBxAIyQ
cQBckHBckHEAjJWSKyaAkBAV1AQBQKAR8AHwEfAh8DGgkbChwLHwwpASYGJwgpDDkBNgZrCWMLdwB4B3UIeQyHAIgHhgiJDJcAlwGYBpgHlgiZDB5dAF0R
MxsBMxsBMwMhCwEh9IV57XeH9Mv+6oiH/uoEYPymAjX9ywNa+6ACRv26AAEAO/5YBJgEYAAPAHdAQQoLCgAPBgcIAwUJAAAPDg8ADw0MDQAADw0ODQoLCg
wLCwolDQsJEAALBY8DkQ4LkBAODQwKCQYDAAgPBA8xCy8QEPzsxBEXOTEAEOQy9OwRORE5EjkwS1NYBxAFyQcQCMkHEAjJBxAFyQcQBckRFzkHCMlZIgUO
ASsBNTMyNj8BASEBEyECxzuldvJ3WlQrFv5WATQBAPUBNHmekd89bzwEQf0pAtcAAQAAAAkCJAArAGUABgACABAAQAAIAAADrwEkAAUABAAAAAAAfADUAQ
4BSQGWAc8CSwKmAAEAAAACXrhzfeBIXw889QAfCAAAAAAA4PrROQAAAADg+tE5/G382QXbCFQAAQAIAAIAAAAAAAAE0QBoAF4AXACsAKwAlgEjAAAAOwAB
AAAHbf4dAAAE0fxt/vgF2wABAAAAAAAAAAAAAAAAAAAAAQABBNECvAAFAAAFMwWZAAABHgUzBZkAAAPXAGYCEgAAAgsHCQMGBAICBAAAAAEAAAAAAAAAAA
AAAABQZkVkACAAYQB5BhT+FAGaB20B4wAAAAEAAAAAAAAAAAACAAAAAwAAABQAAwABAAAAFAAEAFgAAAASABAAAwACAGEAZQBoAG4AcAByAHcAef//AAAA
YQBlAGgAbgBwAHIAdwB5////oP+d/5v/lv+V/5T/kP+PAAEAAAAAAAAAAAAAAAAAAAAAAAC3BwYFBAMCAQAsIBCwAiVJZLBAUVggyFkhLSywAiVJZLBAUV
ggyFkhLSwgEAcgsABQsA15ILj//1BYBBsFWbAFHLADJQiwBCUj4SCwAFCwDXkguP//UFgEGwVZsAUcsAMlCOEtLEtQWCCwwEVEWSEtLLACJUVgRC0sS1NY
sAIlsAIlRURZISEtLEVELSywAiWwAiVJsAUlsAUlSWCwIGNoIIoQiiM6ihBlOi0AuAKAQHS+/gO7uwO6uwO5+gO3+gO2tUcFtrsDtUcDtDIDs5YDsjIDsW
QDsJYDr64TBa9rA64TA6wTA6v+A6qpDQWq+gOpDQOop4wFqP4DqMAEp6ZZBaeMA6eABKalJgWmWQOmQASlJgOk/gOjMgOiFQOhoEcFof4Dobj/0UD/BKCf
QQWgRwOfQQOenTIFnmsDnTIDnP4Dm/oDmvoDmf4DmBIDlyUDlhgDk/4Dkv4Dkf4DkP4Dj2UQBY99A46NFAWOFgONjBAFjRQDjBADi2YeBYsyA4oMA4mIuw
WJ/gOIh10FiLsDiIAEh4YlBYddA4dABIYlA4WEDwWFGQOEDwODlgOC/gOBZRAFgTIDgH8TBYBkA38TA36WA31kA3xTA3tmHgV7MgN6ZRAFejIDeRgDeGYe
BXhkA3f+A3b+A3RzDQVzDQNycS4Fcv4DcS4DcGYeBXB9A28YA25tuwVu/gNtbF0FbbsDbYAEbGklBWxdA2xABGtrA2ppJQVquwNpQP8lA2hmHgVoZANnZh
4FZ2QDZmUQBWYeA2UQA2T+A2P+A2L+A2F9A2D+A15kA1xbFAVc/gNbFANaMgNZLRIFWRYDWBYDVwASBVf+A1YyA1X+A1RTCwVUEANTCwNSURYFUpYDUVAQ
BVEWA1AQA0/+A05NZAVOlgNNZANM/gNL/gNKSRMFSpYDSRMDSPoDR/oDRn0DRUQTBUV9A0QTA0MYA0EOAz8yAz4RAz08DgU9/gM8OwsFPA4DOwsDOjkXBT
qWAzk4CwU5FwM5gAQ4CwM4QAQ3NhgFNzcDNi0SBTYYAzU0GAU1SwM0MxQFNBgDMxQDMjEYBTJkAzEtEgUxGAMwLxhAFgUwRAMvGAMuLRIFLh4DLSwRBS0S
Ay24AkBACQQsKw8FLBEDLLgCAEAJBCsqDgUrDwMruAHAQAkEKgYKBSoOAyq4AYBAVwQpSwMoDwMnSwMmJBgFJiQDJSQYBSVLAyQAEgUkGAMjFAMiHBQFIj
IDISA0BSE+AyAAEgUgNAMfGxQFHxoDHhsUBR7+Ax0cFAUdMgMcFAMbGhMFGxQDG7gCgEAJBBoZEQUaEwMauAJAQAkEGQgPBRkRAxm4AgBAVwQYFAMXSwMW
ABIFFpYDFTcDFDcDEwEeBRP6AxIyAxEQMgUR+gMQABIFEDIDDw5YBQ99Aw4AEgUOWAMNCA8FDR4DDAsPBQweAwsPAwoAEgUIBwwFCA8DCLgBwEAJBAcGCg
UHDAMHuAGAQAkEBgUJBQYKAwa4AUC0BAUJAwW4AQBAGQQElgMDAg0FAx4DAg0DAQASBQEeAwASAwG4AWSFjQErKysrKysrKysrKysrKysrKysrKysrKysr
KysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKy
srKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKwArKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysr
KysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysrKysdATMBIwGuAY
0AtgACAAIAAgACAO4BTgBcAHsD2wEjAScBIwEZASMBCABcBAwBIwDNAFwAAgACAAIAXAB3BBkDvAEjATMAiQBiASMA/gEjAFwAAgBiAAIAAgACAAIEDABi
AJYEDAPhAGIAhQCkA80DgwACAAIA8AKPAs0CjwACAQAAogACAIMArgC6AKYAmAC8ALAA9AElAKIAwwElATEAngEvASMA8AACAS8B1QEKATkAYgPNAFIAtg
CiAKQAxQEAAaQBBgBzBAAF1QDDAOEA0wDuBdUFmACiBdUF1QXwAHEBBAAAAB0GuAYUByMA7gFvAPoAVgESAPoAwQDpAmQDXAOcAUgAvgZmApoCwwRgBGAE
YAR7AAAA7gJcAnsCmgDhBGABqgDfBhQAogCDAJoAbwACBBIAzQM3BEwA+ADRAAAAAAAnAAIAqgM1BY0FjQWNBY0BJQEIANMF1QI9AHsAogCkBfAAjwNEAD
0AAAAhAM8HogYOAS8HfwXuANEAcwAAFAAA5gAAAAcAWgADAAEECQAAAL4AAAADAAEECQABACAAvgADAAEECQACAAgA3gADAAEECQADACoA5gADAAEECQAE
ACoA5gADAAEECQAFABgBEAADAAEECQAGACYBKABDAG8AcAB5AHIAaQBnAGgAdAAgACgAYwApACAAMgAwADAAMwAgAGIAeQAgAEIAaQB0AHMAdAByAGUAYQ
BtACwAIABJAG4AYwAuACAAQQBsAGwAIABSAGkAZwBoAHQAcwAgAFIAZQBzAGUAcgB2AGUAZAAuAAoARABlAGoAYQBWAHUAIABjAGgAYQBuAGcAZQBzACAA
YQByAGUAIABpAG4AIABwAHUAYgBsAGkAYwAgAGQAbwBtAGEAaQBuAAoARABlAGoAYQBWAHUAIABTAGEAbgBzACAATQBvAG4AbwBCAG8AbABkAEQAZQBqAG
EAVgB1ACAAUwBhAG4AcwAgAE0AbwBuAG8AIABCAG8AbABkAFYAZQByAHMAaQBvAG4AIAAyAC4AMwA3AEQAZQBqAGEAVgB1AFMAYQBuAHMATQBvAG4AbwAt
AEIAbwBsAGQAAwAAAAAAAP/YAFoAAAABAAAAAAAAAAAAAAAAAAAAAAAAAAIACAAC//8AAwABAAAADAAAAAAAAAACAAEAAQAIAAEAAAABAAAACgAcAB4AAU
RGTFQACAAEAAAAAP//AAAAAAAAAAEAAAAKAD4AQAAGREZMVAAmYXJhYgAwY3lybAAwZ3JlawAwbGFvIAAwbGF0bgAwAAQAAAAA//8AAAAAAAAAAAAAAAA=
"""


if __name__ == "__main__":
    if "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__)
    else:
        window(page())
        print("colombo is open. happy new year 2027 - sri lanka (built by kasun chamod)")
