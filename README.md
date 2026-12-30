# Colombo — New Year 2027 Holographic Animation 🇱🇰

A real-time **3D point-cloud / holographic-style WebGL2 animation** celebrating **New Year 2027** over **Colombo, Sri Lanka** — built as self-contained single-file Python scripts with zero external dependencies.

Every landmark, firework, ripple, and letter is drawn live on the GPU from glowing points of light, opening with a continuous one-direction FPV spiral drone shot before pulling back across **Beira Lake** for a grand **Happy New Year 2027** finale.

![Colombo New Year 2027 Finale](assets/preview-04-finale.png)

---

## Preview Frames

### Landscape Edition (`colombo_new_year.py`)

| `2.4s` — Aerial FPV Dive | `6.8s` — Mid-Spiral & `SRI LANKA` Stem |
| :---: | :---: |
| ![Aerial FPV Dive](assets/preview-01-aerial-dive.png) | ![Mid-Spiral Lotus Crown](assets/preview-02-lotus-bud-spiral.png) |
| **`10.8s` — 4-Lane Road & Dual Fireworks** | **`27.6s` — Grand Finale & Beira Lake** |
| ![4-Lane Road Traffic](assets/preview-03-road-traffic.png) | ![Grand Finale](assets/preview-04-finale.png) |

### TikTok `9:16` Portrait Edition (`colombo_new_year_tiktok.py`)

| `8.5s` — `5:7` Spiral + Scrolling Code | `32.0s` — Finale + Live-Typed Comment |
| :---: | :---: |
| <img src="assets/preview-tiktok-01-spiral.png" width="320" alt="TikTok Portrait Spiral" /> | <img src="assets/preview-tiktok-02-finale.png" width="320" alt="TikTok Portrait Finale" /> |

---

## What Happens When You Run It

When you run either Python script:

1. **Instant local launch** — Python decodes the embedded font atlas and official Sri Lankan flag bytes (`zlib` + `base85`), writes a standalone HTML/WebGL2 page to `~/.python-flowers/colombo/` (or `colombo-tiktok/`), and opens it directly in a clean Chrome/Edge app window (no server, no pip installs, no internet needed).
2. **`0.0s → 4.0s` — Lotus Tower Assembly & Aerial Dive** — Tens of thousands of glowing points spiral into place to form **Nelum Kuluna** (circular white spotlight podium, emerald stem, 32-petal magenta crown, golden spire) while the camera dives from high above the Colombo skyline surrounded by close-range `happynewyear` text fireworks.
3. **`4.0s → 12.2s` — Continuous FPV Spiral & Road Traffic** — The camera glides smoothly in **one unbroken clockwise spiral** around the tower (with natural banking roll, zero stops or cuts), revealing the vertical **`SRI LANKA`** stem text, 100+ lit Colombo buildings, and slow left-hand traffic (**Ferrari**, **Lamborghini**, **Tuk-Tuks**, motorbikes, sedans) along the straight 4-lane road.
4. **`12.2s → 16.5s` — Pullback Over Beira Lake** — Road traffic fades cleanly out, upward sky searchlight beams illuminate the night sky, **`SRI LANKA · Colombo · Nelum Kuluna`** appears on the left, the camera levels smoothly across **Beira Lake** reflections, and a foreground jet ski with a waving Sri Lankan flag enters.
5. **`16.5s → 34.0s` — Grand Fireworks Finale & Signature** — Nonstop symmetrical `happynewyear` text fireworks light up both skies, **`Happy New Year 2027`** shimmers overhead in calligraphic gold particles, and **`Built by Kasun Chamod`** floats as champagne-gold dot lights inside the lower-right lake water. *(In the TikTok portrait edition, the poetic Python code scrolls gently upward from `0s → 24.4s` and types out `# wishing everyone around the world a happy new year 2027.` letter-by-letter from `24.0s → 31.6s` with a blinking cursor.)*
6. **Seamless Loop** — Repeats every **34 seconds**; use `F` / double-click for fullscreen, `R` to replay, or `Space` to pause.

---

## Featured Country & Landmarks — Sri Lanka 🇱🇰

Set in **Colombo**, the commercial capital of **Sri Lanka**:

- **Nelum Kuluna (Colombo Lotus Tower)** — Modeled after the real tower's proportions (`356 m` silhouette): circular podium ringed with 36 white spotlights, emerald-to-teal tapered stem carrying vertical **`SRI LANKA`** signage, dark calyx bowl, 32 ribbed magenta-pink petals, observation dome cap, golden spire, and rotating beacon.
- **Colombo Skyline** — 360° multi-tier city skyline inspired by **Altair** (leaning twin diagrid towers), **World Trade Center (WTC)** twin towers, waterfront glass towers, and 7,500+ sparkling city lights.
- **Beira Lake** — Real-time rippled reflections of the Lotus Tower, skyline, fireworks, sky beams, and a floating champagne-gold dot-light signature.
- **Waving Sri Lankan Flag on Jet Ski** — A foreground jet ski racing across Beira Lake with a foaming wake and animated official Sri Lankan flag.
- **Colombo Road & Traffic (Drone Shot)** — Straight 4-lane left-hand traffic corridor visible during the spiral drone pass featuring **Ferrari**, **Lamborghini**, **Sri Lankan Tuk-Tuks**, motorbikes, and sedans.
- **Sky Typography & Fireworks** — 93 continuous fireworks where every ray is formed from the word **`happynewyear`**, sweeping sky searchlight beams, left-sky **`SRI LANKA · Colombo · Nelum Kuluna`**, and a shimmering calligraphy + serif **`Happy New Year 2027`** finale.

---

## Included Editions

| File | Format | Best For |
| --- | --- | --- |
| `colombo_new_year.py` | Widescreen Landscape (`1280×820`, scales fullscreen) | Desktop display, YouTube, wide recordings |
| `colombo_new_year_tiktok.py` | Portrait `9:16` (`540×960`, `5:7` scene + scrolling Python code) | TikTok, Instagram Reels, YouTube Shorts |

The **TikTok portrait edition** pairs the `5:7` live WebGL2 animation with a seamless dark water-to-code transition, slow poetic scrolling Python code, and a final comment that types itself out character-by-character:

```python
# wishing everyone around the world a happy new year 2027.
```

---

## Requirements

- **Python 3.8 or newer**
- A modern browser with **WebGL2** support (**Google Chrome** or **Microsoft Edge** recommended — opens automatically in a clean app window)
- **No pip installs, no external assets, and no internet connection required** — the shader code, font atlas, and Sri Lankan flag bytes are all embedded inside each Python script.

---

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/kasunchamod076-dev/New-Year-2027-Holographic-animation.git
cd New-Year-2027-Holographic-animation
```

### 2. Run Landscape Edition

```bash
python colombo_new_year.py
```

*(On macOS / Linux, use `python3 colombo_new_year.py` if needed.)*

### 3. Run TikTok / Reels Portrait Edition (`9:16`)

```bash
python colombo_new_year_tiktok.py
```

*(On macOS / Linux, use `python3 colombo_new_year_tiktok.py` if needed.)*

---

## Controls

| Key / Action | Effect |
| --- | --- |
| `F` or **Double-click** | Toggle fullscreen |
| `Esc` | Exit fullscreen |
| `R` | Replay animation from the beginning |
| `Space` | Pause / resume |

---

## Recording Tips (TikTok / Reels / YouTube)

- Press `F` (or keep the portrait `9:16` app window cleanly framed) and record using **OBS Studio**, **Xbox Game Bar** (`Win + G`), or your OS screen recorder at **60 fps**.
- Full animation loop length is **34 seconds** (`0s → 16.5s` continuous spiral drone pullback, `16.5s → 34s` wide Beira Lake & fireworks finale).

---

## Tech Stack

- **Python** — Standalone launcher, embedded resource decoding (`zlib` + `base85`), and HTML page generator
- **JavaScript (ES6+)** — Procedural 3D geometry (Lotus Tower, skyline, traffic, jet ski, fireworks), continuous C² spiral drone camera, animation loop, and live typing engine
- **GLSL / WebGL2** — GPU-accelerated particle rendering (`#version 300 es`), multi-pass bloom, text-ray fireworks, sky searchlight beams, and rippling water reflections
- **HTML5 & CSS3** — Responsive fullscreen & `9:16` portrait framing with smooth gradient masks and syntax-colored code panel

---

## Notes

- Technically this is a **real-time 3D point-cloud / particle animation** (often called *hologram-style* or *holographic* generative art on social media).
- Each script writes its generated HTML cache locally to `~/.python-flowers/colombo/` (landscape) or `~/.python-flowers/colombo-tiktok/` (portrait) before opening it.

---

## Author

Built with ❤️ by **Kasun Chamod**

Wishing everyone around the world a peaceful and joyful **Happy New Year 2027!** ✨
