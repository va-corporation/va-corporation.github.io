# 3D logo of VA Corporation

Gold chiselled "VA" on a night planet with a ring of light. Rendered with Blender (Cycles) as a Python module.

    python3 -m venv /tmp/bl && /tmp/bl/bin/pip install bpy shapely fonttools opencv-python-headless pillow numpy
    mkdir -p /tmp/va3d && cd /tmp/va3d            # work folder, nothing is written into the repo
    P=/tmp/bl/bin/python; S=<repo>/tools/logo3d
    $P $S/scene.py any.npy 1024 96 3.9            # still, transparent
    $P $S/scene.py mask.npy 1024 56 2.95          # closer view for the home-screen icon
    $P $S/scene.py seq 600 20 3.9 46              # 46 frames of the start animation (about 8 minutes)
    $P $S/stills.py; $P $S/mask.py; $P $S/seq.py; $P $S/encode.py   # light effects, any-*.png, maskable-*.png, intro3.avif

Files on the site: `assets/app/logo3-*.png` (manifest icons and the phone's loading screen), `assets/app/intro3.avif` + `intro3.js`
(start animation, installed app only), `assets/logo.png` (with the name).

* The transparent icon must fade to nothing before its edges, otherwise the loading screen shows a box around it (`stills.py` prints `edge alpha max 0.0`).
* Phones keep icons and the start animation for good. A new look needs new file names (`logo4-*`, `intro4.*`) in `manifest.webmanifest`,
  `sw.js` (`APP`, `PREAPP`), `src/site.html`, `tools/news.py`, `offline.html` and `intro*.js`.
* See the animation in a normal browser: https://vacorpai.com/ru/#intro
