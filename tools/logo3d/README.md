# 3D logo of VA Corporation

Gold chiselled "VA" on a night planet with a ring of light. Rendered with Blender (Cycles) as a Python module.

    python3 -m venv /tmp/bl && /tmp/bl/bin/pip install bpy shapely fonttools opencv-python-headless pillow numpy
    mkdir -p /tmp/va3d && cd /tmp/va3d            # work folder, nothing is written into the repo
    P=/tmp/bl/bin/python; S=<repo>/tools/logo3d
    $P $S/scene.py any.npy 1024 96 3.9            # still, transparent
    $P $S/scene.py mask.npy 1024 56 2.95          # closer view over a nebula, only for the iPhone icon
    $P $S/scene.py seq 600 20 3.9 46              # 46 frames of the start animation (about 8 minutes)
    $P $S/stills.py; $P $S/home.py; $P $S/mask.py  # any-*.png, home-*.png (Android icon), maskable-180.png (iPhone)
    $P $S/seq.py; $P $S/encode.py                  # intro3.avif

Files on the site: `assets/app/logo3-home-*.png` (Android home screen AND loading screen), `logo3-{192,512,1024}.png` (transparent),
`logo3-apple-180.png` (iPhone), `assets/app/intro3.avif` + `intro4.js`
(start animation, installed app only), `assets/logo.png` (with the name).

* **No box on the loading screen.** Android draws the `maskable` icon there, not the transparent one: Chromium asks for `maskable` first
  (`ShortcutInfo::UpdateBestSplashIcon`), and the phone shows 87.3 % of it as a plain square. So the background of `logo3-home-*` must be exactly
  `background_color` (#070A22) and all light must end inside that square. `home.py` prints the colours on its edge: only (7, 10, 34) is right.
* An installed app keeps its icon and loading screen until Chrome rebuilds it (days) or the app is removed and installed again.
* Phones keep icons and the start animation for good. A new look needs new file names (`logo4-*`, `intro4.*`) in `manifest.webmanifest`,
  `sw.js` (`APP`, `PREAPP`), `src/site.html`, `tools/news.py`, `offline.html` and `intro*.js`.
* See the animation in a normal browser: https://vacorpai.com/ru/#intro
