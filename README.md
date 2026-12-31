# Colombo - New Year 2027 holographic-style animation

This project renders a real-time 3D point-cloud animation of Colombo, Sri Lanka for New Year 2027. It includes both a browser-ready web edition (`index.html` with `music.mp3`) and standalone Python scripts with no pip packages required.

Live web demo: https://colombo-new-year-2027.netlify.app/

The camera opens high above the Lotus Tower (Nelum Kuluna), loops down in a single clockwise spiral past the skyline and a four-lane road, and pulls back across Beira Lake for the fireworks finale.

Built by Kasun Chamod.

![Colombo New Year 2027 finale](assets/preview-04-finale.png)

## Preview frames

### Landscape edition (`index.html` / `colombo_new_year.py`)

| 2.4s - Aerial dive | 6.8s - Mid-spiral and vertical stem text |
| :---: | :---: |
| ![Aerial dive](assets/preview-01-aerial-dive.png) | ![Mid-spiral lotus crown](assets/preview-02-lotus-bud-spiral.png) |
| 10.8s - Four-lane road and dual fireworks | 27.6s - Wide lake finale |
| ![Four-lane road traffic](assets/preview-03-road-traffic.png) | ![Wide lake finale](assets/preview-04-finale.png) |

### Portrait edition (`colombo_new_year_tiktok.py`)

| 8.5s - 5:7 spiral and scrolling code | 32.0s - Finale and typed comment |
| :---: | :---: |
| <img src="assets/preview-tiktok-01-spiral.png" width="320" alt="Portrait spiral frame" /> | <img src="assets/preview-tiktok-02-finale.png" width="320" alt="Portrait finale frame" /> |

## Files

- `index.html` - Browser-ready landscape WebGL2 edition with responsive fullscreen controls (`F11` badge on PC, hidden on mobile), mobile landscape orientation lock on fullscreen, and background audio playback with a speaker toggle.
- `music.mp3` - A 53-second stereo MP3 track (`128 kbps`, fade-in and fade-out) that loops with `index.html`.
- `colombo_new_year.py` - Standalone widescreen landscape Python script (`1280x820`, scales fullscreen). Decodes embedded font and flag data, writes a local HTML cache to `~/.python-flowers/colombo/`, and opens it in Chrome or Edge.
- `colombo_new_year_tiktok.py` - Standalone 9:16 portrait Python script (`540x960`). The top 5:7 area runs the WebGL2 animation and the bottom section scrolls Python-style code lines before typing the closing New Year comment.
- `assets/` - Preview screenshots used in this README.

## What happens in the animation

1. `0.0s - 4.0s`: Light points assemble into the Lotus Tower while the camera drops from overhead. Close-range `happynewyear` text fireworks burst around the tower.
2. `4.0s - 12.2s`: The camera makes one continuous clockwise spiral with a banking roll and no cuts. You see the vertical `SRI LANKA` text on the green stem, more than 100 Colombo buildings, and left-hand traffic (Ferrari, Lamborghini, tuk-tuks, motorbikes, and sedans) along the four-lane road.
3. `12.2s - 16.5s`: Traffic fades out before the wide shot settles. Upward searchlight beams turn on around the tower and shoreline, the `SRI LANKA - Colombo - Nelum Kuluna` label appears on the left, the camera levels out over Beira Lake, and a jet ski carrying a waving Sri Lankan flag enters the foreground.
4. `16.5s - 34.0s`: Fireworks continue across both sides of the sky, `Happy New Year 2027` forms in gold particles above the tower, and `Built by Kasun Chamod` floats in champagne-gold dots in the lower-right water. In the portrait script, short Python-style code lines scroll upward from `0s` to `24.4s`, then the last line types out letter by letter between `24.0s` and `31.6s`: `# wishing everyone around the world a happy new year 2027.`
5. Loop: The visual sequence repeats every 34 seconds. In the web edition, `music.mp3` loops continuously in the background.

## Country and landmarks

The scene depicts Colombo, Sri Lanka:

- Nelum Kuluna (Colombo Lotus Tower): Modeled after the 356 m tower proportions, with a circular podium and 36 white spotlights, a tapered green-to-teal stem with vertical `SRI LANKA` lettering, a dark calyx bowl, 32 ribbed magenta-pink petals, an observation cap, a gold spire, and a rotating beacon.
- Colombo skyline: A 360-degree skyline modeled after Altair (leaning twin towers), the World Trade Center twin towers, waterfront glass blocks, and more than 7,500 city lights.
- Beira Lake: Rippled reflections of the tower, skyline, fireworks, sky beams, and the gold dot-light signature.
- Jet ski and Sri Lankan flag: A foreground jet ski leaves a wake while carrying an animated 84x42 Sri Lankan flag sampled from the real flag colors.
- Road and traffic: A straight four-lane left-hand road (modeled after D. R. Wijewardena Mawatha) shown only during the spiral pass, with headlights, taillights, lane dividers, a median, and zebra crossings.
- Fireworks and sky text: 93 shells where every ray prints the word `happynewyear`, paired with `SRI LANKA - Colombo - Nelum Kuluna` on the left and `Happy New Year 2027` above the tower.

## Run online

Open the live web edition in any modern desktop or mobile browser:

https://colombo-new-year-2027.netlify.app/

Because modern browsers restrict unmuted autoplay and automatic OS fullscreen until a visitor interacts with the page, audio starts automatically when allowed or on the first click, tap, or key press.

## Run locally

### Option 1: Web edition (`index.html` and `music.mp3`)

Serve the folder over HTTP so audio loading and browser features work properly.

Step-by-step instructions:

1. Clone the repository (or click Code > Download ZIP on GitHub and extract it):

```bash
git clone -b Development https://github.com/kasunchamod076-dev/New-Year-2027-Holographic-animation.git
```

2. Open a terminal inside the project folder:

```bash
cd New-Year-2027-Holographic-animation
```

3. Start a local HTTP server using Python:

```bash
python -m http.server 8000
```

   - On Windows, if `python` is not recognized, run `py -m http.server 8000`.
   - On macOS or Linux, run `python3 -m http.server 8000`.
   - With Node.js instead of Python, run `npx --yes serve .`.
   - In VS Code, you can also right-click `index.html` and select Open with Live Server.

4. Open `http://localhost:8000` in your browser.

5. To stop the server when you are done, press `Ctrl + C` in the terminal.

Optional URL parameters for previewing specific moments:

- `http://localhost:8000/?t=27.6&freeze=1` - Freeze on the wide lake finale frame.

### Option 2: Standalone Python editions

Requirements: Python 3.8 or newer and a browser with WebGL2 support (Chrome or Edge recommended). No pip installs and no internet connection needed after cloning.

1. Run the widescreen landscape edition:

```bash
python colombo_new_year.py
```

2. Run the 9:16 portrait edition:

```bash
python colombo_new_year_tiktok.py
```

On macOS or Linux, use `python3` if `python` is not available.

To open the web edition straight in true fullscreen on Windows for recording or display:

```powershell
Start-Process "C:\Program Files\Google\Chrome\Application\chrome.exe" "--start-fullscreen", "--app=https://colombo-new-year-2027.netlify.app"
```

## Controls

Desktop (PC):

- `F11` button, `F` / `F11` key, or double-click: enter or exit fullscreen.
- Speaker button or `M` key: turn background music on or off.
- `R` key: replay the 34-second loop and restart the music from the beginning.
- `Space`: pause or resume playback and music.
- `Esc`: exit fullscreen.

Mobile:

- The `F11` key badge is hidden on mobile and touch screens. Only the fullscreen icon and label are shown.
- On browsers that support element fullscreen and orientation locking, tapping Fullscreen switches to fullscreen landscape view.
- On browsers that block element fullscreen (such as iPhone Safari), the button shows a short tip to rotate the phone or use Share and Add to Home Screen.

## Fork and customize

You can fork this repository and build your own city, celebration, or soundtrack on top of it.

- Replace `music.mp3` with your own audio track and bump the `?v=` parameter in `index.html` so browsers load the new file.
- Edit `WISH` (`'happynewyear'`), the sky text (`Happy New Year 2027`), or the lower-right credit text (`Built by Kasun Chamod`) inside `index.html` or the Python scripts.
- Host your forked web edition on Netlify, GitHub Pages, or Cloudflare Pages by publishing `index.html` and `music.mp3` from the root directory.

## Recording tips

Keep the window clean or switch to fullscreen, then record at 60 fps with OBS Studio, Xbox Game Bar (`Win + G`), or your system screen recorder. One full loop takes 34 seconds.

## Tech stack

- HTML5 and CSS3 (`100dvh` layout, responsive PC/mobile controls)
- JavaScript (ES6+) for 3D point data, camera spline, render loop, and audio/fullscreen controls
- GLSL (WebGL2 `#version 300 es`) for glowing particles, two-pass bloom, text-ray fireworks, searchlight beams, and lake ripples
- HTML5 Audio API
- Python 3 (stdlib only) to decode embedded font and flag data, write the standalone HTML cache, and launch the browser window

## Notes

Technically this is a real-time 3D point-cloud and particle animation, not a physical light hologram. People on social media often refer to glowing dark-background particle visuals as holographic style.

The Python scripts save their generated HTML cache locally under `~/.python-flowers/colombo/` or `~/.python-flowers/colombo-tiktok/`.

## Author

Built by Kasun Chamod.
GitHub: https://github.com/kasunchamod076-dev
Live demo: https://colombo-new-year-2027.netlify.app/

Wishing everyone around the world a happy New Year 2027.
