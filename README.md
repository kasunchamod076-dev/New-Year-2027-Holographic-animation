# Colombo - New Year 2027 holographic-style animation

This project renders a real-time 3D point-cloud animation of Colombo, Sri Lanka for New Year 2027. Everything lives inside standalone Python scripts with no pip packages and no external asset files.

The camera opens high above the Lotus Tower (Nelum Kuluna), loops down in a single clockwise spiral past the skyline and a four-lane road, and pulls back across Beira Lake for the fireworks finale.

![Colombo New Year 2027 finale](assets/preview-04-finale.png)

## Preview frames

### Landscape edition (`colombo_new_year.py`)

| 2.4s - Aerial dive | 6.8s - Mid-spiral and vertical stem text |
| :---: | :---: |
| ![Aerial dive](assets/preview-01-aerial-dive.png) | ![Mid-spiral lotus crown](assets/preview-02-lotus-bud-spiral.png) |
| 10.8s - Four-lane road and dual fireworks | 27.6s - Wide lake finale |
| ![Four-lane road traffic](assets/preview-03-road-traffic.png) | ![Wide lake finale](assets/preview-04-finale.png) |

### Portrait edition (`colombo_new_year_tiktok.py`)

| 8.5s - 5:7 spiral and scrolling code | 32.0s - Finale and typed comment |
| :---: | :---: |
| <img src="assets/preview-tiktok-01-spiral.png" width="320" alt="Portrait spiral frame" /> | <img src="assets/preview-tiktok-02-finale.png" width="320" alt="Portrait finale frame" /> |

## What happens when you run it

1. Launch: Python decodes the embedded font atlas and Sri Lankan flag bytes (`zlib` and `base85`), writes a single HTML file to `~/.python-flowers/colombo/` (or `~/.python-flowers/colombo-tiktok/`), and opens it in a Chrome or Edge app window. You do not need a local server or an internet connection.
2. 0.0s to 4.0s: Light points assemble into the Lotus Tower while the camera drops from overhead. Close-range `happynewyear` text fireworks burst around the tower.
3. 4.0s to 12.2s: The camera makes one continuous clockwise spiral with a banking roll and no cuts. You see the vertical `SRI LANKA` text on the green stem, more than 100 Colombo buildings, and slow left-hand traffic (Ferrari, Lamborghini, tuk-tuks, motorbikes, and sedans) along the four-lane road.
4. 12.2s to 16.5s: Traffic fades out before the wide shot settles. Upward searchlight beams turn on around the tower and shoreline, the `SRI LANKA - Colombo - Nelum Kuluna` label appears on the left, the camera levels out over Beira Lake, and a jet ski carrying a waving Sri Lankan flag enters the foreground.
5. 16.5s to 34.0s: Fireworks continue across both sides of the sky, `Happy New Year 2027` forms in gold particles above the tower, and `Built by Kasun Chamod` floats in champagne-gold dots in the lower-right water. In the portrait script, short Python-style code lines scroll upward from 0s to 24.4s, then the last line types out letter by letter between 24.0s and 31.6s: `# wishing everyone around the world a happy new year 2027.`
6. Loop: The sequence repeats every 34 seconds.

## Country and landmarks

The scene depicts Colombo, Sri Lanka:

- Nelum Kuluna (Colombo Lotus Tower): Modeled after the 356 m tower proportions, with a circular podium and 36 white spotlights, a tapered green-to-teal stem with vertical `SRI LANKA` lettering, a dark calyx bowl, 32 ribbed magenta-pink petals, an observation cap, a gold spire, and a rotating beacon.
- Colombo skyline: A 360-degree skyline modeled after Altair (leaning twin towers), the World Trade Center twin towers, waterfront glass blocks, and more than 7,500 city lights.
- Beira Lake: Rippled reflections of the tower, skyline, fireworks, sky beams, and the gold dot-light signature.
- Jet ski and Sri Lankan flag: A foreground jet ski leaves a wake while carrying an animated 84x42 Sri Lankan flag sampled from the real flag colors.
- Road and traffic: A straight four-lane left-hand road (modeled after D. R. Wijewardena Mawatha) shown only during the spiral pass, with headlights, taillights, lane dividers, a median, and zebra crossings.
- Fireworks and sky text: 93 shells where every ray prints the word `happynewyear`, paired with `SRI LANKA - Colombo - Nelum Kuluna` on the left and `Happy New Year 2027` above the tower.

## Files

- `colombo_new_year.py` is the widescreen landscape script (`1280x820`, scales fullscreen). Use it for desktop viewing or YouTube recordings.
- `colombo_new_year_tiktok.py` is the 9:16 portrait script (`540x960`). The top 5:7 area runs the WebGL2 animation and the bottom section scrolls Python-style code lines before typing the closing New Year comment. Use it for TikTok, Instagram Reels, or YouTube Shorts.

## Requirements

- Python 3.8 or newer
- A browser with WebGL2 support (Chrome or Edge recommended)
- No pip installs and no internet connection after cloning

## How to run

Clone the repository:

```bash
git clone https://github.com/kasunchamod076-dev/New-Year-2027-Holographic-animation.git
cd New-Year-2027-Holographic-animation
```

Run the landscape edition:

```bash
python colombo_new_year.py
```

Run the 9:16 portrait edition:

```bash
python colombo_new_year_tiktok.py
```

On macOS or Linux, use `python3` if `python` is not available.

## Controls

- `F` or double-click toggles fullscreen.
- `Esc` exits fullscreen.
- `R` replays the 34-second loop from the start.
- `Space` pauses or resumes playback.

## Recording tips

Keep the window clean or press `F`, then record at 60 fps with OBS Studio, Xbox Game Bar (`Win + G`), or your system screen recorder. One full loop takes 34 seconds.

## Tech stack

- Python decodes the embedded font and flag data, writes the HTML file, and launches the browser window.
- JavaScript (ES6+) builds the 3D point data for the tower, skyline, road, traffic, jet ski, and fireworks, runs the spiral camera and render loop, and handles the portrait code scroll and typing effect.
- GLSL (WebGL2 `#version 300 es`) renders the glowing particles, two-pass bloom, text-ray fireworks, searchlight beams, and lake ripples on the GPU.
- HTML5 and CSS3 handle the fullscreen canvas, 9:16 portrait layout, water-to-black gradient, and code panel styling.

## Notes

Technically this is a real-time 3D point-cloud and particle animation, not a physical light hologram. People on social media often refer to glowing dark-background particle visuals as holographic style.

Each script saves its generated HTML cache locally under `~/.python-flowers/colombo/` or `~/.python-flowers/colombo-tiktok/`.

## Author

Built by Kasun Chamod.

Wishing everyone around the world a happy New Year 2027.
