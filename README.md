# VA Corporation

Web studio in Vienna: websites, AI agents, chatbots and browser games.

**Website:** https://www.vacorpai.com/

What we have built:
- [Mafia Online](https://benzogames.com/) — a free browser party game with 13 roles, friends or bots ([role guide](https://benzogames.com/en/roles/), [how many Mafia per table](https://benzogames.com/en/how-many-mafia/))
- [LOGNA](https://logna.online/en) — hand-cut log houses with a 3D planner
- [ORVIA](https://orviahome.online/en/) — a smart home configurator with a walk-through 3D house
- [Radio VA](https://radio.vacorpai.com/) — an internet radio with an AI host

## News / blog (`/news/`)
- One JSON file per article in `news/data/YYYY-MM-DD-<slug>.json` (format documented at the top of `tools/news.py`).
- Text is plain and must be **original writing** (own summary + analysis) with links to the original sources — never copy articles.
- `python3 tools/build.py` regenerates article pages for every language present in `i18n`, the `/news/` index pages, RSS feeds (`<lang>/news/feed.xml`), the "Latest news" block on the home pages and `sitemap.xml`.

## Videos (`/videos/`)
- `videos/data.json` — newest first; format at the top of `tools/videos.py`. The daily reel task prepends each published reel (media hosted in benzogamesltd-ops/va-media via GitHub Pages) and runs `tools/build.py`.
- The home page shows the 3 newest reels; `/<lang>/videos/` lists all with VideoObject schema.

## Newsletter
- Sign-up block above the footer (en, de, ru) and its section of the privacy policy: `tools/newsletter.py`; the form is sent by `assets/nl.js`.
- Addresses live in Brevo (account benzogamesltd@gmail.com, form and list "VA Corporation newsletter") and are added only after the click in the confirmation e-mail (template "VA Corporation: confirm newsletter"); then `newsletter-ok/` opens, in the browser's language, edited by hand. The page language arrives in the field LANG.

## App (PWA)
- The site installs as a phone app: `manifest.webmanifest`, `sw.js`, `offline.html`, icons in `assets/app/`.
- The manifest link and service-worker registration live in `src/site.html` and `tools/news.py` (`page()`), so `tools/build.py` keeps them on every page.
- `sw.js` loads pages network-first (visitors always get the latest site) and only falls back to cache offline. Bump `VERSION` in `sw.js` to clear old caches.
