"""Service and case-study landing pages (one per language).

Data: pages/data/<id>.json
{
  "id": "ai-agents", "path": "ai-agents/",        # URL path under the language prefix
  "kind": "service" | "case" | "extra" (own page, not listed among the services) | "landing" (landing = keyword/city page: footer + related links only, not in the home services list),
  "noindex": true (optional: page stays online but is kept out of Google and the sitemaps),
  body blocks: {"h"}, {"h3"}, {"p"} (with [link](/path/) and **bold**), {"ul": [...]}, {"table": [[head],[row]]}, {"btn","href"}, {"widget": "calc"|"check"|"radio"|"djs"};
  prices are tokens like {p:landing}, see tools/prices.py,
  "area": "Vienna" (optional areaServed), "price": "landing" (optional: key from tools/prices.py or a number),
  "image": "/assets/kulak-kombat.jpg" (optional), "link": "https://..." (optional external button),
  "i18n": {lang: {"title", "desc", "h1", "lead", "body": [{"h"}, {"p"}...], "faq": [[q, a], ...], "link_label"?}}
}
"""
import json, glob, os, html, re, prices, radio, widgets
import news

e = news.e
BASE = news.BASE

UI = {
 "en": dict(services="Services", cases="Case studies", more="Learn more", faq="Questions & answers", crumbs="Home", ours="Our services", work="Our work"),
 "de": dict(services="Leistungen", cases="Fallstudien", more="Mehr erfahren", faq="Fragen & Antworten", crumbs="Startseite", ours="Unsere Leistungen", work="Unsere Projekte"),
 "es": dict(services="Servicios", cases="Casos", more="Saber más", faq="Preguntas y respuestas", crumbs="Inicio", ours="Nuestros servicios", work="Nuestros proyectos"),
 "it": dict(services="Servizi", cases="Casi studio", more="Scopri di più", faq="Domande e risposte", crumbs="Home", ours="I nostri servizi", work="I nostri progetti"),
 "fr": dict(services="Services", cases="Études de cas", more="En savoir plus", faq="Questions et réponses", crumbs="Accueil", ours="Nos services", work="Nos projets"),
 "pl": dict(services="Usługi", cases="Studia przypadków", more="Dowiedz się więcej", faq="Pytania i odpowiedzi", crumbs="Strona główna", ours="Nasze usługi", work="Nasze projekty"),
 "uk": dict(services="Послуги", cases="Кейси", more="Детальніше", faq="Питання й відповіді", crumbs="Головна", ours="Наші послуги", work="Наші проєкти"),
 "ru": dict(services="Услуги", cases="Кейсы", more="Подробнее", faq="Вопросы и ответы", crumbs="Главная", ours="Наши услуги", work="Наши проекты"),
 "be": dict(services="Паслугі", cases="Кейсы", more="Падрабязней", faq="Пытанні і адказы", crumbs="Галоўная", ours="Нашы паслугі", work="Нашы праекты"),
 "ka": dict(services="სერვისები", cases="ქეისები", more="დაწვრილებით", faq="კითხვები და პასუხები", crumbs="მთავარი", ours="ჩვენი სერვისები", work="ჩვენი პროექტები"),
 "hy": dict(services="Ծառայություններ", cases="Դեպքերի ուսումնասիրություններ", more="Մանրամասն", faq="Հարցեր և պատասխաններ", crumbs="Գլխավոր", ours="Մեր ծառայությունները", work="Մեր նախագծերը"),
}

EXTRA_CSS = """
.hero-img{width:100%;border-radius:22px;border:1px solid var(--line);margin:22px 0 6px;display:block}
.faq details{background:var(--glass);border:1px solid var(--line);border-radius:16px;padding:16px 20px;margin:10px 0}
.faq summary{cursor:pointer;font-weight:700;font-size:17px}.faq details p{color:var(--muted);margin:10px 0 0}
.crumbs{font-size:14px;color:var(--muted);margin-top:30px}.crumbs a{color:var(--muted)}.crumbs a:hover{color:#fff}
.rel{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin:14px 0}
.rel a{display:block;padding:18px 20px;border-radius:18px;background:var(--glass);border:1px solid var(--line);color:var(--text);font-weight:700}
.rel a:hover{border-color:rgba(103,232,249,.55)}.rel a span{display:block;color:var(--gold);font-size:13px;margin-top:6px}
.calc{background:var(--glass);border:1px solid var(--line);border-radius:20px;padding:20px;margin:18px 0}.calc fieldset{border:0;padding:0;margin:0 0 14px}.calc legend{font-weight:700;margin-bottom:8px}.calc label{display:flex;gap:10px;align-items:center;padding:9px 0;min-height:44px;cursor:pointer}.calc label span:last-child{margin-left:auto;color:var(--gold);font-weight:700;white-space:nowrap}.calc input[type=radio],.calc input[type=checkbox]{width:20px;height:20px;accent-color:#FFC15E;flex:none}.calc input[type=text],.calc input[type=url]{width:100%;min-height:48px;border-radius:12px;border:1px solid var(--line);background:#0b1033;color:#fff;font:16px Inter,sans-serif;padding:0 14px;margin:6px 0 14px}.calc .sum{font:800 26px Montserrat,Inter,sans-serif;margin:6px 0 14px}.calc .btn{border:0;cursor:pointer;font:700 16px Inter,sans-serif}.tw{overflow-x:auto}.ptab.list td{white-space:normal!important}@media(max-width:640px){.ptab.list tr:first-child{display:none}.ptab.list tr,.ptab.list td{display:block}.ptab.list tr{padding:14px 0;border-bottom:1px solid rgba(255,255,255,.14)}.ptab.list td{border:0!important;padding:2px 0!important;font-weight:400!important}.ptab.list td:first-child{font-weight:800!important}.ptab.list td+td::before{content:attr(data-h) ": ";color:var(--muted)}.ptab.stack tr:first-child{display:none}.ptab.stack tr{display:grid;grid-template-columns:1fr auto;gap:3px 14px;padding:14px 0;border-bottom:1px solid rgba(255,255,255,.14)}.ptab.stack td{border:0!important;padding:0!important}.ptab.stack td:nth-child(1){grid-area:1/1}.ptab.stack td:nth-child(4){grid-area:1/2}.ptab.stack td:nth-child(2),.ptab.stack td:nth-child(3){grid-column:1/3;font-size:15px;color:var(--muted);font-weight:400}}article h3,main h3{font:800 20px Montserrat,Inter,sans-serif;margin:22px 0 6px}main ul{padding-left:20px;margin:10px 0 16px}main ul li{margin:7px 0;line-height:1.55}.ptab{width:100%;border-collapse:collapse;margin:14px 0}.ptab td,.ptab th{text-align:left;padding:11px 8px;border-bottom:1px solid var(--line);vertical-align:top}.ptab td:last-child{white-space:nowrap;font-weight:700}
.btn.ghost{background:var(--glass);border:1px solid var(--line);color:#fff}
"""


def load():
    out = []
    for f in sorted(glob.glob("pages/data/*.json")):
        d = json.load(open(f, encoding="utf-8"))
        d["i18n"] = {l: json.loads(prices.fill(json.dumps(t, ensure_ascii=False), l)) for l, t in d["i18n"].items()}
        if isinstance(d.get("price"), str):
            d["price"] = prices.PRICES[d["price"]]
        out.append(d)
    order = {"service": 0, "landing": 1, "case": 2}
    out.sort(key=lambda p: (order.get(p["kind"], 2), p.get("order", 9)))
    return out


def url(p, l):
    return BASE + news.prefix(l) + p["path"]


def inline(s):
    """Escapes text and turns [words](/path/) into links and **words** into bold."""
    s = re.sub(r"\[([^\]]+)\]\((/[^)\s]*|https?://[^)\s]+)\)", lambda m: f'<a href="{m.group(2)}"' + (' rel="noopener nofollow" target="_blank"' if m.group(2).startswith("http") and not re.match(r"https://(logna\.online|benzogames\.com)", m.group(2)) else ' target="_blank" rel="noopener"' if m.group(2).startswith("http") else "") + f">{m.group(1)}</a>", e(s))
    return re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)


def block(b, l):
    if "widget" in b:
        return widgets.WIDGETS[b["widget"]](l)
    if "h" in b:
        return f"<h2>{e(b['h'])}</h2>"
    if "h3" in b:
        return f"<h3>{e(b['h3'])}</h3>"
    if "ul" in b:
        return "<ul>" + "".join(f"<li>{inline(x)}</li>" for x in b["ul"]) + "</ul>"
    if "table" in b:   # first row = header
        head, *rows = b["table"]
        long = max(len(r[-1]) for r in rows) > 24
        kind = " list" if not head[0] or long else " stack" if len(head) == 4 else ""   # price lists turn into cards on phones
        return (f'<div class="tw"><table class="ptab{kind}"><tr>' + "".join(f"<th>{e(c)}</th>" for c in head) + "</tr>"
                + "".join("<tr>" + "".join(f'<td data-h="{e(h)}">{inline(c)}</td>' for h, c in zip(head, r)) + "</tr>" for r in rows) + "</table></div>")
    if "btn" in b:
        return f'<p><a class="btn" href="{b["href"]}">{e(b["btn"])} →</a></p>'
    return f"<p>{inline(b['p'])}</p>"


def build_all(langs):
    pages = load()
    entries = []
    for p in pages:
        have = [l for l in langs if l in p["i18n"]]
        alts = [(l, url(p, l)) for l in have]
        for l in have:
            t, u = p["i18n"][l], UI[l]
            blocks = "".join(block(b, l) for b in t["body"])
            img = f'<img class="hero-img" src="{p["image"]}" alt="{e(t["h1"])}" loading="lazy">' if p.get("image") else ""
            ext = f'<p><a class="btn" href="{e(p["link"])}" target="_blank" rel="noopener">{e(t.get("link_label", "Open"))} →</a></p>' if p.get("link") else ""
            faq = ""
            if t.get("faq"):
                faq = f'<h2>{e(u["faq"])}</h2><div class="faq">' + "".join(
                    f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"]) + "</div>"
            others = [o for o in pages if o is not p and l in o["i18n"] and not o.get("noindex") and o["kind"] != "extra"]
            rel = ('<h2>' + e(u["ours"]) + '</h2><nav class="rel">' + "".join(
                f'<a href="/{news.prefix(l)}{o["path"]}">{e(o["i18n"][l]["h1"])}<span>{e(u["more"])} →</span></a>' for o in others) + "</nav>") if others else ""
            switch = '<nav class="langs" aria-label="Language">' + "".join(
                f'<a href="/{news.prefix(o)}{p["path"]}" hreflang="{o}"{" aria-current=\"true\"" if o == l else ""}>{news.LANG_NAME[o]}</a>' for o in have) + "</nav>"
            section = radio.T[l][0] if p["id"] == "radio" else u["services"] if p["kind"] in ("service", "landing") else u["cases"]
            body = (f'<p class="crumbs"><a href="{news.home_url(l)}">{e(u["crumbs"])}</a> › {e(section)}</p>'
                    f'<h1 style="margin-top:14px">{e(t["h1"])}</h1><p class="lead">{e(t["lead"])}</p>{"" if p["kind"] == "extra" else news.contact_buttons(l)}{img}{ext}{blocks}{faq}'
                    f'{news.cta(l)}{rel}{switch}')
            canon = url(p, l)
            graph = [{"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": u["crumbs"], "item": news.home_url(l)},
                {"@type": "ListItem", "position": 2, "name": t["h1"], "item": canon}]}]
            if p["kind"] in ("service", "landing"):
                graph.append({"@type": "Service", "name": t["h1"], "description": t["desc"], "url": canon, "inLanguage": l,
                              "provider": {"@type": "Organization", "name": "VA Corporation", "url": BASE}, "areaServed": p.get("area", "Worldwide"),
                              **({"offers": {"@type": "Offer", "price": p["price"], "priceCurrency": "EUR"}} if p.get("price") else {})})
            elif p["kind"] == "case":
                graph.append({"@type": "CreativeWork", "name": t["h1"], "description": t["desc"], "url": canon, "inLanguage": l,
                              "creator": {"@type": "Organization", "name": "VA Corporation", "url": BASE}})
            if p["id"] == "radio":
                graph.append(radio.ld(l, BASE))
            if t.get("faq"):
                graph.append({"@type": "FAQPage", "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]})
            ld = {"@context": "https://schema.org", "@graph": graph}
            h = news.page(l, t["title"], t["desc"], canon, alts, body, ld)
            h = h.replace("</style>", EXTRA_CSS + "</style>", 1)
            if {"widget": "radio"} in t["body"]:
                h = h.replace("</style>", radio.CSS + radio.CARD_CSS + "</style>", 1).replace("</body>", radio.SCRIPT + "</body>", 1).replace("assets/og.jpg", "assets/radio/share.jpg")
            h = h.replace(f'<a href="{news.index_url(l)}" aria-current="page">', f'<a href="{news.index_url(l)}">', 1)
            if p.get("noindex"):
                h = h.replace('<link rel="canonical"', '<meta name="robots" content="noindex,follow">\n<link rel="canonical"', 1)
            out = news.prefix(l) + p["path"] + "index.html"
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "w", encoding="utf-8").write(h)
            if not p.get("noindex"):
                entries.append((canon, p.get("updated", "2026-11-22"), alts))
    return entries, pages


def web_links(pages, l):
    """Links from the home price list to the website pages (city, cost, shop …) in this language."""
    items = [p for p in pages if p["kind"] == "landing" and l in p["i18n"] and not p.get("noindex") and p["id"] != "free-website-check"]
    row = "".join(f'<a href="/{news.prefix(l)}{p["path"]}">{e(p["i18n"][l]["h1"])}</a>' for p in items)
    return f'<nav class="weblinks" aria-label="{e(UI[l]["ours"])}">{row}</nav>' if items else ""


def home_links(pages, l):
    """Links block for the home page services section."""
    u = UI[l]
    svc = [p for p in pages if p["kind"] == "service" and l in p["i18n"]]
    case = [p for p in pages if p["kind"] == "case" and l in p["i18n"]]
    def row(items):
        return "".join(f'<a href="/{news.prefix(l)}{p["path"]}">{e(p["i18n"][l]["h1"])}<span>{e(u["more"])} →</span></a>' for p in items)
    out = ""
    if svc:
        out += f'<nav class="svc-links" aria-label="{e(u["ours"])}">{row(svc)}</nav>'
    return out, (f'<nav class="svc-links" aria-label="{e(u["cases"])}">{row(case)}</nav>' if case else "")


def faq_ld(html_page, lang):
    """FAQPage JSON-LD from the <details> FAQ on a built home page."""
    import re
    m = re.search(r'<div class="faq">(.*?)</div>', html_page, flags=re.S)
    if not m:
        return ""
    qa = re.findall(r"<summary>(.*?)</summary><p>(.*?)</p>", m.group(1), flags=re.S)
    strip = lambda s: html.unescape(re.sub(r"<[^>]+>", "", s)).strip()
    items = [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in qa if strip(q)]
    if not items:
        return ""
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang, "mainEntity": items}, ensure_ascii=False) + "</script>"
