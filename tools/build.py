"""Build one static page per language from src/site.html.

Run from the repo root:  python3 tools/build.py
Output: index.html (English, x-default) and <lang>/index.html for every other language,
plus sitemap.xml with hreflang alternates.
"""
import re, news, newsletter, pages, videos, extra, legal, prices, radio, datetime, os, html as _html, glob

BASE = "https://vacorpai.com/"
LANGS = ["en", "de", "es", "it", "fr", "pl", "uk", "ru", "be", "ka", "hy"]
OG = {"en": "en_US", "de": "de_DE", "es": "es_ES", "it": "it_IT", "fr": "fr_FR", "ru": "ru_RU", "be": "be_BY", "uk": "uk_UA", "pl": "pl_PL", "ka": "ka_GE", "hy": "hy_AM"}
META = {
    "en": ("Website Development & AI Agents in Vienna — VA Corporation",
           "Vienna-based web studio: landing page from €{p:landing}, company website from €{p:site5}, online shop from €{p:shop}, plus AI agents, chatbots and games. Free consultation."),
    "de": ("Webdesign Wien: Websites ab {p:landing} € & KI-Agenten",
           "Webdesign in Wien: One-Pager ab {p:landing} €, Firmenwebsite ab {p:site5} €, Online-Shop ab {p:shop} €. Dazu KI-Agenten, Chatbots und Spiele. Kostenlose Beratung."),
    "es": ("Diseño web y agentes de IA — VA Corporation",
           "VA Corporation es un estudio de Viena que crea sitios web, agentes de IA, chatbots y juegos. Trabajamos con empresas de Austria, Alemania y toda Europa. Landing page: desde {p:landing} €."),
    "it": ("Siti web e agenti IA per aziende — VA Corporation",
           "VA Corporation è uno studio di Vienna che realizza siti web, agenti IA, chatbot e giochi. Lavoriamo con aziende in Austria, Germania e in tutta Europa. Landing page: da {p:landing} €."),
    "fr": ("Création de sites web et agents IA — VA Corporation",
           "VA Corporation est un studio viennois spécialisé dans les sites web, les agents IA, les chatbots et les jeux. Nous travaillons avec des entreprises en Autriche, en Allemagne et dans toute l'Europe. Landing page: dès {p:landing} €."),
    "ru": ("Создать сайт под ключ от {p:landing} € — студия в Вене",
           "Создание сайтов в Вене и по всей Европе: лендинг от {p:landing} €, сайт компании от {p:site5} €, интернет-магазин от {p:shop} €, ИИ-агенты и чат-боты. Консультация бесплатно."),
    "be": ("Стварэнне сайтаў і AI-агентаў — VA Corporation",
           "VA Corporation — студыя ў Вене: сайты, AI-агенты, чат-боты і гульні. Працуем з бізнесам у Аўстрыі, Германіі і па ўсёй Еўропе. Лендынг: ад {p:landing} €."),
    "uk": ("Створення сайтів та AI-агентів — VA Corporation",
           "VA Corporation — студія у Відні: сайти, AI-агенти, чат-боти та ігри. Працюємо з бізнесом в Австрії, Німеччині та по всій Європі. Лендинг: від {p:landing} €."),
    "pl": ("Strony internetowe i agenci AI — VA Corporation",
           "VA Corporation to studio z Wiednia: strony internetowe, agenci AI, chatboty i gry. Pracujemy z firmami w Austrii, Niemczech i całej Europie. Landing page: od {p:landing} €."),
    "ka": ("საიტების დამზადება და AI აგენტები — VA Corporation",
           "VA Corporation არის სტუდია ვენაში: ვებსაიტები, AI აგენტები, ჩატბოტები და თამაშები. ვმუშაობთ ბიზნესებთან ავსტრიაში, გერმანიასა და მთელ ევროპაში. ლენდინგი: {p:landing} €-დან."),
    "hy": ("Կայքերի ստեղծում և AI գործակալներ — VA Corporation",
           "VA Corporation-ը ստուդիա է Վիեննայում՝ կայքեր, AI գործակալներ, չաթբոտներ և խաղեր։ Աշխատում ենք Ավստրիայի, Գերմանիայի և ողջ Եվրոպայի բիզնեսների հետ։ Լենդինգ: {p:landing} €-ից."),
}

PATH = {"be": "by", "uk": "ua", "ka": "ge", "hy": "am"}

EXTRA = extra.load()
CORE = list(LANGS)
for _c, _d in EXTRA.items():
    LANGS.append(_c)
    OG[_c] = _d["og"]
    META[_c] = tuple(_d["meta"])
    news.OG[_c] = _d["og"]
    news.LANG_NAME[_c] = _d["name"].split(" ")[0]
    news.UI[_c] = dict(news.UI["en"], **_d.get("news", {}))
    pages.UI[_c] = dict(pages.UI["en"], **_d.get("pages", {}))
    videos.UI[_c] = tuple(_d.get("videos", videos.UI["en"]))


def url(l):
    return BASE if l == "en" else f"{BASE}{PATH.get(l, l)}/"

# a data-l span: inner content may contain one level of nested <span>…</span>
SPAN = re.compile(r'<span data-l="(\w+)">((?:[^<]|<span[^>]*>[^<]*</span>|<(?!/?span\b)[^>]*>)*?)</span>')

def build(tpl, lang):
    s = SPAN.sub(lambda m: m.group(0) if m.group(1) == lang else "", tpl)
    s = s.replace('<html lang="en" translate="no">', f'<html lang="{lang}">', 1)
    title, desc = META[lang]
    s = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', s, count=1)
    s = re.sub(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{title}">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url(lang)}">', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url(lang)}">', s, count=1)
    # og:locale = this language, alternates = the others
    s = re.sub(r'<meta property="og:locale"[^>]*>(<meta property="og:locale:alternate"[^>]*>)*', "", s)
    alts = "".join(f'<meta property="og:locale:alternate" content="{OG[o]}">' for o in LANGS if o != lang)
    hreflang = "".join(f'\n<link rel="alternate" hreflang="{o}" href="{url(o)}">' for o in LANGS) + f'\n<link rel="alternate" hreflang="x-default" href="{BASE}">'
    s = re.sub(r'\n?<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", s)
    s = s.replace(f'<link rel="canonical" href="{url(lang)}">',
                  f'<link rel="canonical" href="{url(lang)}">{hreflang}\n<meta property="og:locale" content="{OG[lang]}">{alts}', 1)
    # selected option
    s = s.replace(f'<option value="{lang}">', f'<option value="{lang}" selected>', 1)
    # root-relative assets so sub-folders work
    s = s.replace('src="assets/', 'src="/assets/').replace('href="assets/', 'href="/assets/')
    return s

def latest_extra(arts, l, n=3):
    u = news.UI[l]
    mine = [a for a in arts if "en" in a["i18n"]][:n]
    if not mine:
        return ""
    e = news.e
    cards = "".join(
        f'<a class="ncard" href="/{news.art_path(a, "en")}" hreflang="en"><time datetime="{a["date"]}">{news.fmt_date(a["date"], l)}</time>'
        f'<h3>{e(a["i18n"]["en"]["title"])}</h3><p>{e(a["i18n"]["en"]["desc"])}</p><span>{e(u["read"])} (EN) →</span></a>' for a in mine)
    return (f'<section id="news"><div class="wrap"><div class="kicker">{e(u["news"])}</div><h2>{e(u["latest"])}</h2>'
            f'<div class="ngrid">{cards}</div><p style="margin-top:22px"><a class="btn ghost" href="/news/">{e(u["all"])} →</a></p></div></section>')


# orviahome.online speaks ten languages: Russian on "/", the others under /<lang>/
def orvia(l):
    return "https://orviahome.online/" + ("" if l in ("ru", "be") else (l if l in ("de", "fr", "it", "es", "pl", "ro", "nl", "pt") else "en") + "/")


# logna.online speaks six languages: Russian on "/", the others under /<lang>
def logna(l):
    return "https://logna.online/" + ("" if l in ("ru", "be") else l if l in ("de", "it", "es", "fr") else "en")


def home(tpl, l, arts, pgs):
    h = build(tpl, l).replace("<!--NEWS-->", latest_extra(arts, l) if l in EXTRA else news.latest_block(arts, l))
    h = h.replace('href="news/"', f'href="/{"" if l in EXTRA else news.prefix(l)}news/"')   # absolute: TikTok shows a language page at the root address
    if l in EXTRA:
        h = h.replace("</head>", f'<style>[data-l="{l}"]{{display:revert}}</style>\n</head>', 1)
        h = h.replace("OK={en:", "OK={" + l + ":" + repr(EXTRA[l].get("ok", "Copied!")) + ",en:", 1)
    svc, case = pages.home_links(pgs, l)
    h = h.replace("{logna}", logna(l)).replace("{orvia}", orvia(l))
    h = h.replace("/*HEARTCSS*/", radio.CSS.strip(), 1).replace("<!--HEART-->", radio.heart(l), 1).replace("<!--HEARTJS-->", radio.SCRIPT, 1)
    nl = newsletter.block(l)
    h = h.replace("<!--NEWSLETTER-->\n", nl, 1)
    if nl:
        h = h.replace("</head>", f"<style>{newsletter.CSS}</style>\n</head>", 1).replace("</body>", newsletter.SCRIPT + "</body>", 1)
    h = h.replace("{radiova}", radio.site(l)).replace("{radio}", f'/{"" if l in EXTRA else news.prefix(l)}radio/').replace("<!--SVCLINKS-->", svc).replace("<!--CASELINKS-->", case).replace("<!--WEBLINKS-->", pages.web_links(pgs, l))
    foot = '<nav class="footlinks">' + "".join(
        f'<a href="/{news.prefix(l)}{p["path"]}">{news.e(p["i18n"][l]["h1"])}</a>' for p in pgs if l in p["i18n"] and not p.get("noindex")) + \
        f'<a href="/{"" if l in EXTRA else news.prefix(l)}news/">{news.e(news.UI[l]["news"])}</a><a href="/{news.prefix(l)}videos/">{news.e(videos.UI[l][0])}</a>' + legal.links(l) + '</nav>'
    h = h.replace("<!--FOOTLINKS-->", foot)
    h = h.replace("</head>", pages.faq_ld(h, l) + "\n</head>", 1)
    return h


def fill_alts(html):
    """Give every content image with an empty alt the text of the heading that follows it (per language, SEO)."""
    def rep(m):
        h = re.search(r"<h3[^>]*>(.*?)</h3>", html[m.end():m.end() + 2500], re.S)
        if not h:
            return m.group(0)
        txt = re.sub(r"<[^>]+>", "", h.group(1)).strip().replace('"', "&quot;")
        return m.group(0).replace('alt=""', f'alt="{txt} — VA Corporation"', 1) if txt else m.group(0)
    return re.sub(r'<img src="/assets/(?:projects|site)/[^"]+" alt=""', rep, html)

def main():
    tpl = open("src/site.html", encoding="utf-8").read()
    opts = "".join(f'<option value="{c}">{_html.escape(d["name"])}</option>' for c, d in EXTRA.items())
    tpl = tpl.replace('<option value="hy">AM · Հայերեն</option>', '<option value="hy">AM · Հայերեն</option>' + opts, 1) if opts else tpl
    tpl = tpl.replace("var SUP=['en','de','es','it','fr','ru','be','uk','pl','ka','hy'];",
                      "var SUP=" + repr(CORE + list(EXTRA)).replace(" ", "") + ";", 1)
    for c, d in EXTRA.items():
        tpl = extra.inject(tpl, c, d)
    nentries, arts = news.build_all(CORE)
    pentries, pgs = pages.build_all(LANGS)
    nentries = pentries + nentries + videos.build_all(LANGS) + legal.build_all()
    vids = videos.load()
    for l in LANGS:
        out = "index.html" if l == "en" else f"{PATH.get(l, l)}/index.html"
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        open(out, "w", encoding="utf-8").write(prices.fill(fill_alts(home(tpl, l, arts, pgs).replace("<!--REELS-->", videos.home_block(vids, l)).replace("<!--VPHONE-->", videos.phone(vids))), l))
    for l in LANGS:  # short, hashtag-free links for social posts: /<lang>/prices/ -> /<lang>/#prices
        t = "/" if l == "en" else f"/{PATH.get(l, l)}/"
        d = "prices" if l == "en" else f"{PATH.get(l, l)}/prices"
        os.makedirs(d, exist_ok=True)
        open(f"{d}/index.html", "w", encoding="utf-8").write(
            f'<!DOCTYPE html><html lang="{l}" translate="no"><head><meta charset="utf-8"><meta name="google" content="notranslate"><title>VA Corporation — Prices</title>'
            f'<meta name="robots" content="noindex,follow"><link rel="canonical" href="{BASE[:-1]}{t}#prices">'
            f'<meta http-equiv="refresh" content="0; url={t}#prices"><script>location.replace("{t}#prices")</script></head>'
            f'<body><a href="{t}#prices">VA Corporation — Prices</a></body></html>')
    today = datetime.date.today().isoformat()
    links = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{o}" href="{url(o)}"/>' for o in LANGS) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}"/>'
    urls = "".join(f"\n  <url>\n    <loc>{url(l)}</loc>\n    <lastmod>{today}</lastmod>{links}\n  </url>" for l in LANGS)
    for loc, mod, alts in nentries:
        al = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{o}" href="{h}"/>' for o, h in alts)
        urls += f"\n  <url>\n    <loc>{loc}</loc>\n    <lastmod>{mod}</lastmod>{al}\n  </url>"
    open("sitemap.xml", "w", encoding="utf-8").write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}\n</urlset>\n')
    allurls = [url(l) for l in LANGS] + [loc for loc, _, _ in nentries]
    open("sitemap.txt", "w", encoding="utf-8").write("\n".join(dict.fromkeys(allurls)) + "\n")  # plain list: some crawlers fetch it more reliably
    open("sitemap-pages.xml", "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(f"\n  <url><loc>{u}</loc></url>" for u in dict.fromkeys(allurls)) + "\n</urlset>\n")
    # languages without their own news: old addresses such as /pt/news/ (Google still remembers them) lead to the English news
    open("_redirects", "w", encoding="utf-8").write("".join(f"/{c}/news /news/ 301\n/{c}/news/* /news/:splat 301\n" for c in EXTRA))
    # links on the pages carry no domain: whoever opened www.vacorpai.com stays on www (TikTok stops hops between addresses).
    # canonical, hreflang, sitemap and structured data keep BASE, the address Google has indexed.
    for f in glob.glob("**/*.html", recursive=True):
        if f.startswith(("src/", "tools/", "node_modules/")):
            continue
        h = open(f, encoding="utf-8").read()
        r = re.sub(r'(<a\b[^>]*?\shref=")' + re.escape(BASE), r"\1/", h)
        # footer: company name as the owner asked on 26.12.2026 (name only, no notes)
        if "BENZOGAMES LTD" not in r:
            r = re.sub(r"(<span>© \d{4} VA Corporation)(</span>)", r"\1 · BENZOGAMES LTD\2", r, count=1)
        if r != h:
            open(f, "w", encoding="utf-8").write(r)
    print("built", LANGS, "news pages:", len(nentries))

if __name__ == "__main__":
    main()
