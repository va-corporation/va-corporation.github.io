"""Golden 3D heart = the way to Radio VA, our own radio with four AI DJs (its own site, made in another repository).
heart(lang) returns the link, card(lang) and djs(lang) the blocks of the page /radio/; the 3D model and the beat live in assets/radio/heart.js.
The heart stands in a slot (.rhs) of the page; when the slot is scrolled away, heart.js turns it into a small one in the corner (.mini).
Pictures in assets/radio: heart.webp = first frame of the model (seen before WebGL starts and where there is none), va.webp = letters on the heart,
radio-va.webp, beach*.webp and dj-*.webp come from the radio site, share.jpg = preview card of /radio/ in messengers."""
import html

VER = "1"   # raise when assets/radio/heart.js changes
SITE = "https://radio.vacorpai.com/"   # the old address radio-va.benzogamesltd.workers.dev keeps working too


def site(l):
    """The radio speaks Russian, German and English."""
    return SITE + {"ru": "ru/", "be": "ru/", "de": "de/"}.get(l, "en/")


# lang: (the word "radio", listen to Radio VA)
T = {
 "en": ("Radio", "Listen to Radio VA"),
 "de": ("Radio", "Radio VA hören"),
 "es": ("Radio", "Escuchar Radio VA"),
 "it": ("Radio", "Ascolta Radio VA"),
 "fr": ("Radio", "Écouter Radio VA"),
 "pl": ("Radio", "Słuchaj Radio VA"),
 "uk": ("Радіо", "Слухати Radio VA"),
 "ru": ("Радио", "Слушать Radio VA"),
 "be": ("Радыё", "Слухаць Radio VA"),
 "ka": ("რადიო", "მოუსმინე Radio VA-ს"),
 "hy": ("Ռադիո", "Լսել Radio VA"),
 "bg": ("Радио", "Слушай Radio VA"),
 "cs": ("Rádio", "Poslouchat Radio VA"),
 "da": ("Radio", "Lyt til Radio VA"),
 "el": ("Ραδιόφωνο", "Άκουσε το Radio VA"),
 "et": ("Raadio", "Kuula Radio VA"),
 "fi": ("Radio", "Kuuntele Radio VA"),
 "ga": ("Raidió", "Éist le Radio VA"),
 "hr": ("Radio", "Slušaj Radio VA"),
 "hu": ("Rádió", "Radio VA hallgatása"),
 "lt": ("Radijas", "Klausytis Radio VA"),
 "lv": ("Radio", "Klausīties Radio VA"),
 "mt": ("Radju", "Isma’ Radio VA"),
 "nl": ("Radio", "Luister naar Radio VA"),
 "pt": ("Rádio", "Ouvir a Radio VA"),
 "ro": ("Radio", "Ascultă Radio VA"),
 "sk": ("Rádio", "Počúvať Radio VA"),
 "sl": ("Radio", "Poslušaj Radio VA"),
 "sv": ("Radio", "Lyssna på Radio VA"),
}
DJS = [("katishka", "Katishka", "Lo-fi · Lounge", "Лоу-фай и лаунж"), ("marisol", "Marisol", "Deep house · 120 BPM", "Дипхаус · 120 BPM"),
       ("volt", "Volt", "Electro house · 128 BPM", "Электрохаус · 128 BPM"), ("nord", "Nord", "Techno · 136 BPM", "Техно · 136 BPM")]

RING = "M47.3 101.0C51.6 98.7 56.0 96.8 60.2 94.2C64.4 91.6 68.5 88.7 72.4 85.4C76.3 82.1 80.3 78.2 83.5 74.3C86.8 70.4 89.6 66.3 91.9 61.9C94.3 57.6 96.3 53.2 97.6 48.5C99.0 43.7 100.0 38.5 100.0 33.6C100.0 28.6 99.3 23.2 97.5 18.7C95.7 14.2 92.7 9.5 89.1 6.4C85.5 3.3 80.5 1.1 75.7 0.3C71.0 -0.5 65.4 0.4 60.7 1.7C56.0 3.0 51.9 6.0 47.6 8.1C43.4 6.2 39.4 3.5 35.0 2.5C30.5 1.5 25.2 1.0 20.9 2.1C16.5 3.2 12.1 5.8 8.9 8.9C5.7 12.0 3.3 16.5 1.8 20.9C0.3 25.2 -0.1 30.4 0.0 35.1C0.1 39.7 1.0 44.5 2.2 49.0C3.4 53.4 5.3 57.6 7.4 61.7C9.5 65.8 12.0 69.7 14.8 73.5C17.6 77.3 21.0 81.0 24.4 84.4C27.8 87.8 31.5 91.0 35.3 93.8C39.1 96.6 43.3 98.6 47.3 101.0Z"

CSS = """
.rhs{--hw:120px;position:relative;flex:none;width:var(--hw);height:calc(var(--hw)*1.02 + 30px)}
.rh{position:absolute;left:0;top:0;width:var(--hw);z-index:59}
.rh a{display:flex;flex-direction:column;align-items:center;gap:4px;width:100%;color:inherit;text-decoration:none;-webkit-tap-highlight-color:transparent;touch-action:manipulation;user-select:none;-webkit-user-select:none}
.rh a:focus-visible{outline:2px solid #FFE08A;outline-offset:6px;border-radius:20px}
.rb{position:relative;display:block;width:100%;aspect-ratio:1;transition:transform .15s}.rh a:active .rb{transform:scale(.93)}
.rb canvas,.rb img{position:absolute;left:-23.5%;top:-12.8%;width:143.7%;height:132.2%;max-width:none;pointer-events:none}
.rb canvas{opacity:0}.rh.gl canvas{opacity:1}.rh.gl .rb img{opacity:0}
.rg{position:absolute;inset:-34%;border-radius:50%;background:radial-gradient(closest-side,rgba(255,186,73,.62),rgba(255,140,40,.2) 52%,transparent);opacity:.35;pointer-events:none}
.rr{position:absolute;inset:0;width:100%;height:100%;overflow:visible;opacity:0;pointer-events:none;fill:none;stroke:#FFD36B;stroke-width:2.4}
.rl{display:inline-flex;align-items:center;gap:7px;height:26px;padding:0 12px;border-radius:13px;background:rgba(9,13,43,.78);border:1px solid rgba(255,211,107,.55);color:#FFE8A3;font:700 13px/1 Inter,sans-serif;white-space:nowrap}
.rl::before{content:"";flex:none;border:solid transparent;border-width:5px 0 5px 8px;border-left-color:#FFC94F}
.rh.mini{position:fixed;left:16px;top:auto;bottom:calc(20px + var(--ckb,0px));width:58px;transition:bottom .25s;animation:rin .35s ease-out}
.rh.mini .rl{position:absolute;right:-9px;bottom:-5px;gap:0;width:24px;height:24px;padding:0 0 0 2px;justify-content:center;border-radius:50%;font-size:0}
@keyframes rin{from{transform:scale(.4);opacity:0}}
@media (prefers-reduced-motion:reduce){.rh.mini{animation:none!important}}
@media print{.rhs{display:none}}
"""
# the page /radio/: the beach of the radio with the heart in the middle, then the four DJs
CARD_CSS = """
.rcard{position:relative;display:flex;flex-direction:column;align-items:center;margin:26px 0 10px;padding:30px 18px 26px;border-radius:26px;border:1px solid rgba(255,211,107,.4);overflow:hidden;isolation:isolate}
.rcard picture img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-1}
.rcard .rcv{position:absolute;inset:0;z-index:0}
.rcard .rlogo{width:min(82%,430px);height:auto;filter:drop-shadow(0 2px 5px rgba(60,30,5,.55));margin-bottom:14px;pointer-events:none}
.rcard .rhs{--hw:clamp(150px,42vw,190px);margin-bottom:12px}
.rcard .rh:not(.mini) a{gap:10px}.rcard .rh:not(.mini) .rl{height:42px;padding:0 22px;border-radius:21px;border:0;font-size:16.5px;gap:9px;background:linear-gradient(#FFD27A,#F7A93A);color:#3A1E08;box-shadow:0 4px 14px rgba(70,35,5,.45)}
.rcard .rh:not(.mini) .rl::before{border-left-color:#3A1E08}
.djs{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:18px 0}
.djs a{display:block;border-radius:18px;overflow:hidden;border:1px solid var(--line);background:var(--glass);color:inherit;text-decoration:none;transition:transform .2s,border-color .2s}
.djs a:hover{transform:translateY(-3px);border-color:rgba(255,211,107,.6)}
.djs img{display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover}
.djs b,.djs span{display:block;padding:0 12px}.djs b{padding-top:10px;color:#FFE8A3;font-size:17px}.djs span{padding-bottom:12px;color:var(--muted);font-size:13.5px;line-height:1.4}
@media (max-width:700px){.djs{grid-template-columns:1fr 1fr}}
@media (min-width:701px){.rcard{padding-left:calc(18px + 21%)}}      
"""
e = lambda s: html.escape(s, quote=True)


def ld(l, base):
    """Structured data for search engines: what "Radio VA" is and where it plays."""
    return {"@type": "RadioBroadcastService", "name": "Radio VA", "broadcastDisplayName": "Radio VA", "alternateName": ["Радио ВА", "RadioVA", "VA Radio"],
            "url": site(l), "inLanguage": ["ru", "en", "de"], "provider": {"@type": "Organization", "name": "VA Corporation", "url": base}}


def heart(l, name="Radio VA"):
    # on every page language the heart opens the English radio page (owner, 29.12.2026)
    ring = f'<svg class="rr" viewBox="0 0 100 101" aria-hidden="true"><path d="{RING}"/></svg>'
    return (f'<div class="rhs"><div class="rh notranslate" id="rh"><a href="{SITE}en/" target="_blank" rel="noopener" aria-label="{e(T[l][1])}">'
            f'<span class="rb"><i class="rg"></i>{ring}{ring}<img src="/assets/radio/heart.webp?v={VER}" alt="" width="480" height="442"><canvas aria-hidden="true"></canvas></span>'
            f'<span class="rl">{e(name)}</span></a></div></div>')


def card(l):
    return (f'<div class="rcard"><picture><source media="(max-width:700px)" srcset="/assets/radio/beach-m.webp"><img src="/assets/radio/beach.webp" alt="" width="1280" height="720"></picture>'
            f'<a class="rcv" href="{site(l)}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true"></a>'
            f'<img class="rlogo" src="/assets/radio/radio-va.webp" alt="Radio VA" width="820" height="188">{heart(l, T[l][1])}</div>')


def djs(l):
    return '<div class="djs notranslate">' + "".join(
        f'<a href="{site(l)}#{k}" target="_blank" rel="noopener"><img src="/assets/radio/dj-{k}.webp" alt="{e(n)}" width="320" height="400" loading="lazy"><b>{n}</b><span>{ru if l == "ru" else en}</span></a>'
        for k, n, en, ru in DJS) + "</div>"


SCRIPT = f'<script src="/assets/radio/heart.js?v={VER}" defer></script>'
