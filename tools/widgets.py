"""Small interactive blocks for service pages: {"widget": "calc"} (price calculator), {"widget": "check"} (free website check), {"widget": "radio"} (golden heart, Radio VA), {"widget": "djs"} (its four DJs)."""
import json, radio
from prices import PRICES, fmt

WA = "https://wa.me/34641387122"


def calc(l):
    T = {
     "ru": ("Какой сайт нужен?", "Добавить", ["Лендинг", "Сайт-визитка", "Сайт компании до 5 страниц", "Многоязычный сайт с SEO (3 языка)", "Интернет-магазин до 20 товаров", "Бизнес-дашборд"], ["Telegram-бот", "ИИ-агент для ответов клиентам"], "от", "Итого: ", "Отправить в WhatsApp →", "Здравствуйте! Хочу сайт: ", "Цена зависит от объёма. Точную сумму + НДС назовём до начала работы."),
     "de": ("Welche Website brauchen Sie?", "Dazu", ["Landingpage", "Visitenkarten-Website", "Firmenwebsite bis 5 Seiten", "Mehrsprachige Website mit SEO (3 Sprachen)", "Online-Shop bis 20 Produkte", "Business-Dashboard"], ["Telegram-Bot", "KI-Agent für Kundenanfragen"], "ab", "Gesamt: ", "Per WhatsApp senden →", "Hallo! Ich möchte eine Website: ", "Der Preis hängt vom Umfang ab. Den genauen Betrag zzgl. MwSt. nennen wir vor Projektstart."),
     "en": ("Which website do you need?", "Add", ["Landing page", "Business card website", "Company website, up to 5 pages", "Multilingual website with SEO (3 languages)", "Online shop, up to 20 products", "Business dashboard"], ["Telegram bot", "AI agent that answers customers"], "from", "Total: ", "Send via WhatsApp →", "Hello! I would like a website: ", "The price depends on the scope. We name the exact amount plus VAT before work starts."),
    }[l]
    q, add, types, extras, frm, total, send, hello, note = T
    tp = [PRICES[k] for k in ("landing", "landing", "site5", "multi", "shop", "dashboard")]
    row = lambda kind, n, v, on="": (f'<label><input type="{kind}" name="{"t" if kind == "radio" else "x"}" value="{v}" data-n="{n}"{on}><span>{n}</span><span>{frm} {fmt(v, l)} €</span></label>')
    r = "".join(row("radio", n, v, " checked" if i == 0 else "") for i, (n, v) in enumerate(zip(types, tp)))
    x = "".join(row("checkbox", n, v) for n, v in zip(extras, (190, 490)))
    sep = {"de": ".", "en": ","}.get(l, " ")
    js = ('<script>(function(){var f=document.getElementById("calc"),L=' + json.dumps([frm, total, hello, sep], ensure_ascii=False) + ',o=f.querySelector(".sum"),a=f.querySelector("a.btn");'
          'function u(){var s=0,n=[];f.querySelectorAll("input:checked").forEach(function(i){s+=+i.value;n.push(i.dataset.n)});'
          'var t=L[0]+" "+String(s).replace(/(\\d)(?=(\\d{3})+$)/g,"$1"+L[3])+" €";o.textContent=L[1]+t;a.href="' + WA + '?text="+encodeURIComponent(L[2]+n.join(", ")+" ("+t+")")}'
          'f.addEventListener("change",u);u()})()</script>')
    return (f'<div class="calc" id="calc"><fieldset><legend>{q}</legend>{r}</fieldset><fieldset><legend>{add}</legend>{x}</fieldset>'
            f'<div class="sum" aria-live="polite"></div><a class="btn" target="_blank" rel="noopener" href="{WA}">{send}</a><p style="margin:14px 0 0;color:var(--muted);font-size:14px">{note}</p></div>{js}')


def check(l):
    a, b, hello, ph = {"ru": ("Адрес вашего сайта", "Отправить в WhatsApp →", "Здравствуйте! Проверьте, пожалуйста, мой сайт: ", "например, mein-salon.at"),
                   "de": ("Adresse Ihrer Website", "Per WhatsApp senden →", "Hallo! Bitte prüfen Sie meine Website: ", "z. B. mein-salon.at"),
                   "en": ("Your website address", "Send via WhatsApp →", "Hello! Please check my website: ", "e.g. mein-salon.at")}[l]
    return (f'<form class="calc" id="chk"><label for="u" style="display:block;padding:0;min-height:0;font-weight:700">{a}</label><input id="u" type="text" inputmode="url" autocapitalize="off" required placeholder="{ph}">'
            f'<button class="btn" type="submit">{b}</button></form><script>document.getElementById("chk").addEventListener("submit",function(ev){{ev.preventDefault();'
            f'window.gtag&&gtag("event","generate_lead",{{method:"site_check"}});window.open("https://wa.me/34641387122?text="+encodeURIComponent({json.dumps(hello, ensure_ascii=False)}+document.getElementById("u").value.trim()),"_blank","noopener")}})</script>')


WIDGETS = {"calc": calc, "check": check, "radio": radio.card, "djs": radio.djs}
