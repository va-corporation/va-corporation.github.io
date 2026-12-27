"""Golden 3D heart = radio button (Ibiza 1 Radio plays on the page itself).
heart(lang) returns the markup, CSS the styles; the player and the 3D model live in assets/radio/radio.js.
The heart stands in a slot (.rhs) of the page; when the slot is scrolled away, radio.js turns it into a small one in the corner (.mini).
Pictures: assets/radio/heart.webp = first frame of the model (seen before WebGL starts and where there is none), cover.jpg = lock screen."""
import json, html

VER = "1"   # raise when assets/radio/radio.js changes
STATION, SITE = "Ibiza 1 Radio", "https://www.ibiza1radio.com/"

# lang: (word under the heart, turn on, turn off, connecting, no signal)
T = {
 "en": ("Radio", "Turn on the radio", "Turn off the radio", "Connecting…", "No signal"),
 "de": ("Radio", "Radio einschalten", "Radio ausschalten", "Verbinde…", "Kein Signal"),
 "es": ("Radio", "Encender la radio", "Apagar la radio", "Conectando…", "Sin señal"),
 "it": ("Radio", "Accendi la radio", "Spegni la radio", "Connessione…", "Nessun segnale"),
 "fr": ("Radio", "Allumer la radio", "Éteindre la radio", "Connexion…", "Pas de signal"),
 "pl": ("Radio", "Włącz radio", "Wyłącz radio", "Łączenie…", "Brak sygnału"),
 "uk": ("Радіо", "Увімкнути радіо", "Вимкнути радіо", "Підключаю…", "Немає сигналу"),
 "ru": ("Радио", "Включить радио", "Выключить радио", "Подключаю…", "Нет сигнала"),
 "be": ("Радыё", "Уключыць радыё", "Выключыць радыё", "Падключаю…", "Няма сігналу"),
 "ka": ("რადიო", "რადიოს ჩართვა", "რადიოს გამორთვა", "დაკავშირება…", "სიგნალი არ არის"),
 "hy": ("Ռադիո", "Միացնել ռադիոն", "Անջատել ռադիոն", "Միացում…", "Ազդանշան չկա"),
 "bg": ("Радио", "Включи радиото", "Изключи радиото", "Свързване…", "Няма сигнал"),
 "cs": ("Rádio", "Zapnout rádio", "Vypnout rádio", "Připojování…", "Žádný signál"),
 "da": ("Radio", "Tænd radioen", "Sluk radioen", "Forbinder…", "Intet signal"),
 "el": ("Ραδιόφωνο", "Άνοιγμα ραδιοφώνου", "Κλείσιμο ραδιοφώνου", "Σύνδεση…", "Χωρίς σήμα"),
 "et": ("Raadio", "Lülita raadio sisse", "Lülita raadio välja", "Ühendan…", "Signaal puudub"),
 "fi": ("Radio", "Avaa radio", "Sulje radio", "Yhdistetään…", "Ei signaalia"),
 "ga": ("Raidió", "Cuir an raidió air", "Múch an raidió", "Ag nascadh…", "Gan chomhartha"),
 "hr": ("Radio", "Uključi radio", "Isključi radio", "Povezivanje…", "Nema signala"),
 "hu": ("Rádió", "Rádió bekapcsolása", "Rádió kikapcsolása", "Kapcsolódás…", "Nincs jel"),
 "lt": ("Radijas", "Įjungti radiją", "Išjungti radiją", "Jungiamasi…", "Nėra signalo"),
 "lv": ("Radio", "Ieslēgt radio", "Izslēgt radio", "Savienojas…", "Nav signāla"),
 "mt": ("Radju", "Ixgħel ir-radju", "Itfi r-radju", "Qed jaqbad…", "Ma hemmx sinjal"),
 "nl": ("Radio", "Radio aanzetten", "Radio uitzetten", "Verbinden…", "Geen signaal"),
 "pt": ("Rádio", "Ligar a rádio", "Desligar a rádio", "A ligar…", "Sem sinal"),
 "ro": ("Radio", "Pornește radioul", "Oprește radioul", "Se conectează…", "Fără semnal"),
 "sk": ("Rádio", "Zapnúť rádio", "Vypnúť rádio", "Pripájanie…", "Žiadny signál"),
 "sl": ("Radio", "Vklopi radio", "Izklopi radio", "Povezovanje…", "Ni signala"),
 "sv": ("Radio", "Sätt på radion", "Stäng av radion", "Ansluter…", "Ingen signal"),
}

RING = "M47.3 101.0C51.6 98.7 56.0 96.8 60.2 94.2C64.4 91.6 68.5 88.7 72.4 85.4C76.3 82.1 80.3 78.2 83.5 74.3C86.8 70.4 89.6 66.3 91.9 61.9C94.3 57.6 96.3 53.2 97.6 48.5C99.0 43.7 100.0 38.5 100.0 33.6C100.0 28.6 99.3 23.2 97.5 18.7C95.7 14.2 92.7 9.5 89.1 6.4C85.5 3.3 80.5 1.1 75.7 0.3C71.0 -0.5 65.4 0.4 60.7 1.7C56.0 3.0 51.9 6.0 47.6 8.1C43.4 6.2 39.4 3.5 35.0 2.5C30.5 1.5 25.2 1.0 20.9 2.1C16.5 3.2 12.1 5.8 8.9 8.9C5.7 12.0 3.3 16.5 1.8 20.9C0.3 25.2 -0.1 30.4 0.0 35.1C0.1 39.7 1.0 44.5 2.2 49.0C3.4 53.4 5.3 57.6 7.4 61.7C9.5 65.8 12.0 69.7 14.8 73.5C17.6 77.3 21.0 81.0 24.4 84.4C27.8 87.8 31.5 91.0 35.3 93.8C39.1 96.6 43.3 98.6 47.3 101.0Z"

CSS = """
.rhs{--hw:120px;position:relative;flex:none;width:var(--hw);height:calc(var(--hw)*1.02 + 30px)}
.rh{position:absolute;left:0;top:0;width:var(--hw);z-index:59}
.rh button{display:flex;flex-direction:column;align-items:center;gap:4px;width:100%;margin:0;padding:0;border:0;background:none;color:inherit;cursor:pointer;-webkit-tap-highlight-color:transparent;touch-action:manipulation;user-select:none;-webkit-user-select:none}
.rh button:focus-visible{outline:2px solid #FFE08A;outline-offset:6px;border-radius:20px}
.rb{position:relative;display:block;width:100%;aspect-ratio:1}
.rb canvas,.rb img{position:absolute;left:-23.5%;top:-12.8%;width:143.7%;height:132.2%;max-width:none;pointer-events:none}
.rb canvas{opacity:0}.rh.gl canvas{opacity:1}.rh.gl .rb img{opacity:0}
.rg{position:absolute;inset:-34%;border-radius:50%;background:radial-gradient(closest-side,rgba(255,186,73,.62),rgba(255,140,40,.2) 52%,transparent);opacity:.35;pointer-events:none}
.rr{position:absolute;inset:0;width:100%;height:100%;overflow:visible;opacity:0;pointer-events:none;fill:none;stroke:#FFD36B;stroke-width:2.4}
.rl{display:inline-flex;align-items:center;gap:7px;height:26px;padding:0 12px;border-radius:13px;background:rgba(9,13,43,.78);border:1px solid rgba(255,211,107,.55);color:#FFE8A3;font:700 13px/1 Inter,sans-serif;white-space:nowrap}
.rl::before{content:"";flex:none;border:solid transparent;border-width:5px 0 5px 8px;border-left-color:#FFC94F}
.rh[data-s=on] .rl::before{width:8px;height:8px;border:0;border-radius:50%;background:#FF4B55;animation:rlv 1.6s ease-in-out infinite}
.rh[data-s=wait] .rl::before{width:11px;height:11px;border:2px solid rgba(255,211,107,.35);border-top-color:#FFC94F;border-radius:50%;animation:rsp .8s linear infinite}
.rh[data-s=wait] .rl,.rh[data-s=fail] .rl{gap:6px;padding:0 8px;font-size:12px}
.rh[data-s=fail] .rl::before{width:8px;height:8px;border:0;border-radius:50%;background:#8b93b8}
@keyframes rlv{50%{opacity:.35}}@keyframes rsp{to{transform:rotate(1turn)}}
.rh.mini{position:fixed;left:16px;top:auto;bottom:calc(20px + var(--ckb,0px));width:58px;transition:bottom .25s;animation:rin .35s ease-out}
.rh.mini .rl{position:absolute;right:-9px;bottom:-5px;gap:0;width:24px;height:24px;padding:0;justify-content:center;border-radius:50%;font-size:0}
.rh.mini[data-s=off] .rl::before{margin-left:2px}
@keyframes rin{from{transform:scale(.4);opacity:0}}
@media (prefers-reduced-motion:reduce){.rh .rl::before,.rh.mini{animation:none!important}}
@media print{.rhs{display:none}}
"""
# the radio page: the heart is the main thing on it
CARD_CSS = """
.rcard{display:flex;flex-direction:column;align-items:center;gap:14px;margin:26px 0 10px;padding:46px 18px 24px;border-radius:26px;border:1px solid rgba(255,211,107,.32);background:radial-gradient(90% 70% at 50% 34%,rgba(255,176,60,.17),transparent 70%),var(--glass);overflow:hidden}
.rcard .rhs{--hw:clamp(170px,48vw,220px)}.rcard .rh:not(.mini) .rl{height:34px;padding:0 18px;border-radius:17px;font-size:16px;gap:8px}
.rcard p{margin:0;color:var(--muted);font-size:15px;text-align:center}
"""


def heart(l, name=None):
    word, play, stop, wait, fail = T.get(l, T["en"])
    name = name or word
    e = lambda s: html.escape(s, quote=True)
    data = e(json.dumps(dict(name=name, play=play, stop=stop, wait=wait, fail=fail), ensure_ascii=False, separators=(",", ":")))
    ring = f'<svg class="rr" viewBox="0 0 100 101" aria-hidden="true"><path d="{RING}"/></svg>'
    return (f'<div class="rhs"><div class="rh notranslate" id="rh" data-s="off" data-t="{data}">'
            f'<button type="button" aria-pressed="false" aria-label="{e(play)}"><span class="rb"><i class="rg"></i>{ring}{ring}'
            f'<img src="/assets/radio/heart.webp" alt="" width="480" height="442"><canvas aria-hidden="true"></canvas></span>'
            f'<span class="rl">{e(name)}</span></button></div></div>')


def card(l):
    return f'<div class="rcard">{heart(l, T[l][1])}<p>94.1 FM · Ibiza · Dance</p></div>'


SCRIPT = f'<script src="/assets/radio/radio.js?v={VER}" defer></script>'
