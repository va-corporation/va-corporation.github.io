# Source texts for keyword and city landing pages (owner's SEO plan, 21.12.2026).
# Run: python3 tools/seo_pages_src.py  -> writes pages/data/<id>.json, then python3 tools/build.py
import json

COMMON_FAQ = {
    "ru": [["Цены с НДС?", "Цены указаны без НДС. Точную сумму вы получаете до начала работы, после бесплатной консультации."],
           ["Кому принадлежит сайт?", "Вам: сайт, домен и все тексты. Никаких обязательных ежемесячных платежей конструкторам."]],
    "de": [["Sind die Preise inkl. MwSt.?", "Die Preise verstehen sich zzgl. MwSt. Den genauen Betrag erhalten Sie vor Projektstart, nach der kostenlosen Beratung."],
           ["Wem gehört die Website?", "Ihnen: Website, Domain und alle Texte. Keine Pflicht-Abos bei Baukasten-Anbietern."]],
    "en": [["Do prices include VAT?", "Prices are plus VAT. You get the exact amount before work starts, after the free consultation."],
           ["Who owns the website?", "You do: the site, the domain and all texts. No mandatory monthly fees to website builders."]],
}

P = []

P.append({"id": "landing-page", "path": "landing-page/", "kind": "landing", "order": 1, "price": 390, "i18n": {
 "ru": {"title": "Лендинг под ключ от 390 € — заказать лендинг за 5–7 дней | VA Corporation",
        "desc": "Создание лендинга под ключ: дизайн, тексты, форма заявки, WhatsApp и Telegram, адаптация под телефон и SEO. От 390 €, готово за 5–7 дней.",
        "h1": "Лендинг под ключ — от 390 €",
        "lead": "Одна продающая страница под услугу, товар или акцию. Мы делаем лендинг под ключ: структура, тексты, дизайн, форма заявки и кнопки мессенджеров. Через 5–7 дней страница готова принимать клиентов.",
        "body": [{"h": "Что входит в лендинг"}, {"p": "Первый экран с понятным предложением и кнопкой заявки, блоки с выгодами, ценами, этапами работы, вопросами и ответами, контакты. Кнопки WhatsApp и Telegram в один клик, форма заявки, подключение Google Analytics и Search Console."},
                 {"h": "Для кого подходит"}, {"p": "Для мастеров и частных специалистов, салонов, клиник, ремесленников, онлайн-школ, запуска нового товара или рекламной кампании в Google, Instagram и TikTok. Лендинг — самый быстрый способ начать получать заявки из рекламы."},
                 {"h": "Сколько стоит и сколько делается"}, {"p": "Лендинг — от 390 €. Срок — 5–7 дней. Перевод на другие языки, ИИ-чат для ответов посетителям и онлайн-запись — по желанию."},
                 {"h": "Лендинг или полноценный сайт?"}, {"p": "Если у вас одна главная услуга, начните с лендинга: это дешевле и быстрее. Когда услуг станет больше, лендинг можно вырастить в сайт компании без потери позиций в Google."}],
        "faq": [["Сколько стоит лендинг?", "От 390 € + НДС. Точная цена зависит от количества блоков и языков."], ["Как быстро будет готов лендинг?", "Обычно за 5–7 дней. Первый вариант дизайна — через несколько дней."], ["Нужны ли мне свои тексты и фото?", "Нет. Мы можем подготовить тексты и подобрать или создать изображения."]] + COMMON_FAQ["ru"],
        "link_label": "Заказать лендинг"},
 "de": {"title": "Landingpage erstellen lassen ab 390 € — fertig in 5–7 Tagen | VA Corporation",
        "desc": "Landingpage erstellen lassen: Design, Texte, Anfrageformular, WhatsApp & Telegram, mobil optimiert und SEO-ready. Ab 390 €, fertig in 5–7 Tagen.",
        "h1": "Landingpage erstellen lassen — ab 390 €",
        "lead": "Eine Seite, ein Angebot, ein klares Ziel: Anfragen. Wir erstellen Ihre Landingpage schlüsselfertig mit Struktur, Texten, Design, Anfrageformular und Messenger-Buttons. In 5–7 Tagen ist sie online.",
        "body": [{"h": "Das ist enthalten"}, {"p": "Ein starker erster Bildschirm mit Angebot und Button, Vorteile, Preise, Ablauf, FAQ und Kontakt. WhatsApp- und Telegram-Buttons mit einem Klick, Anfrageformular, Google Analytics und Search Console."},
                 {"h": "Für wen?"}, {"p": "Für Handwerker, Selbstständige, Salons, Praxen, Online-Kurse, Produktlaunches und Werbekampagnen in Google, Instagram oder TikTok. Eine Landingpage ist der schnellste Weg von der Anzeige zur Anfrage."},
                 {"h": "Preis und Dauer"}, {"p": "Landingpage ab 390 €, Umsetzung in 5–7 Tagen. Optional: weitere Sprachen, KI-Chat für Besucherfragen und Online-Terminbuchung."},
                 {"h": "Landingpage oder komplette Website?"}, {"p": "Mit einer Hauptleistung starten Sie am besten mit einer Landingpage. Später wächst sie zur Firmenwebsite, ohne Google-Rankings zu verlieren."}],
        "faq": [["Was kostet eine Landingpage?", "Ab 390 € zzgl. MwSt., abhängig von Umfang und Sprachen."], ["Wie schnell ist sie fertig?", "Meist in 5–7 Tagen, der erste Entwurf kommt nach wenigen Tagen."], ["Brauche ich eigene Texte und Fotos?", "Nein. Wir schreiben die Texte und wählen oder erstellen passende Bilder."]] + COMMON_FAQ["de"],
        "link_label": "Landingpage anfragen"},
 "en": {"title": "Landing Page Development from €390 — Ready in 5–7 Days | VA Corporation",
        "desc": "Turnkey landing page: design, copy, lead form, WhatsApp & Telegram buttons, mobile-first and SEO-ready. From €390, ready in 5–7 days.",
        "h1": "Landing page development — from €390",
        "lead": "One page, one offer, one goal: leads. We build your landing page end to end — structure, copy, design, lead form and messenger buttons. It goes live in 5–7 days.",
        "body": [{"h": "What's included"}, {"p": "A clear hero section with your offer and a call to action, benefits, prices, process, FAQ and contacts. One-tap WhatsApp and Telegram buttons, a lead form, Google Analytics and Search Console."},
                 {"h": "Who it's for"}, {"p": "Tradespeople, freelancers, salons, clinics, online courses, product launches and ad campaigns on Google, Instagram or TikTok. A landing page is the fastest way from an ad to an enquiry."},
                 {"h": "Price and timeline"}, {"p": "From €390, delivered in 5–7 days. Optional: more languages, an AI chat that answers visitors and online booking."},
                 {"h": "Landing page or full website?"}, {"p": "With one main service, start with a landing page. Later it can grow into a full company website without losing Google rankings."}],
        "faq": [["How much does a landing page cost?", "From €390 plus VAT, depending on sections and languages."], ["How fast is it ready?", "Usually 5–7 days; you see the first design after a few days."], ["Do I need my own copy and photos?", "No. We write the copy and choose or create the images."]] + COMMON_FAQ["en"],
        "link_label": "Order a landing page"}}})

P.append({"id": "online-shop", "path": "online-shop/", "kind": "landing", "order": 2, "i18n": {
 "ru": {"title": "Интернет-магазин под ключ — создать интернет-магазин с оплатой картой | VA Corporation",
        "desc": "Создание интернет-магазина под ключ: каталог, корзина, оплата картой через Stripe, доставка, многоязычность и SEO. Цена после бесплатной консультации.",
        "h1": "Интернет-магазин под ключ",
        "lead": "Каталог товаров, корзина, оплата картой и уведомления о заказах — мы создаём интернет-магазин, которым удобно пользоваться с телефона и который находят в Google.",
        "body": [{"h": "Что вы получаете"}, {"p": "Каталог с фильтрами и поиском, карточки товаров с фото и вариантами, корзину, оформление заказа, оплату картой через Stripe, письма покупателю и уведомления вам в Telegram или на почту."},
                 {"h": "Магазин на нескольких языках"}, {"p": "Продаёте в Австрии, Германии и других странах? Магазин может работать на русском, немецком, английском и любых других языках, с правильной разметкой для Google в каждой стране."},
                 {"h": "Цена и сроки"}, {"p": "Цена зависит от количества товаров, способов оплаты и доставки, поэтому мы называем фиксированную сумму после бесплатной консультации. Срок — от 3 недель."},
                 {"h": "Дополнительно"}, {"p": "ИИ-консультант, который отвечает покупателям 24/7, Telegram-бот для заказов, импорт товаров из таблицы, учёт заказов в простом дашборде."}],
        "faq": [["Сколько стоит интернет-магазин?", "Фиксированная цена после бесплатной консультации: она зависит от числа товаров, оплаты и доставки."], ["Какие способы оплаты можно подключить?", "Оплату картой, Apple Pay и Google Pay через Stripe и другие сервисы по согласованию."], ["Сколько времени занимает создание?", "От 3 недель в зависимости от объёма."]] + COMMON_FAQ["ru"],
        "link_label": "Обсудить магазин"},
 "de": {"title": "Online-Shop erstellen lassen — mit Kartenzahlung & SEO | VA Corporation",
        "desc": "Online-Shop erstellen lassen: Katalog, Warenkorb, Kartenzahlung über Stripe, Versand, mehrsprachig und SEO-optimiert. Festpreis nach kostenloser Beratung.",
        "h1": "Online-Shop erstellen lassen",
        "lead": "Produktkatalog, Warenkorb, Kartenzahlung und Bestellbenachrichtigungen: Wir bauen Ihren Online-Shop mobil optimiert und so, dass er bei Google gefunden wird.",
        "body": [{"h": "Das bekommen Sie"}, {"p": "Katalog mit Filter und Suche, Produktseiten mit Fotos und Varianten, Warenkorb, Checkout, Kartenzahlung über Stripe, Bestätigungs-E-Mails und Benachrichtigungen per Telegram oder E-Mail."},
                 {"h": "Mehrsprachiger Shop"}, {"p": "Sie verkaufen in Österreich, Deutschland und darüber hinaus? Ihr Shop kann auf Deutsch, Englisch, Russisch und weiteren Sprachen laufen, mit sauberer Google-Struktur pro Sprache."},
                 {"h": "Preis und Dauer"}, {"p": "Der Preis hängt von Sortiment, Zahlungs- und Versandarten ab. Sie erhalten einen Festpreis nach der kostenlosen Beratung. Umsetzung ab 3 Wochen."},
                 {"h": "Optional"}, {"p": "KI-Berater, der Kundenfragen rund um die Uhr beantwortet, Telegram-Bot für Bestellungen, Produktimport aus Tabellen und ein einfaches Bestell-Dashboard."}],
        "faq": [["Was kostet ein Online-Shop?", "Festpreis nach kostenloser Beratung, abhängig von Sortiment, Zahlung und Versand."], ["Welche Zahlungsarten sind möglich?", "Kartenzahlung, Apple Pay und Google Pay über Stripe sowie weitere Anbieter nach Absprache."], ["Wie lange dauert es?", "Ab 3 Wochen, je nach Umfang."]] + COMMON_FAQ["de"],
        "link_label": "Shop besprechen"},
 "en": {"title": "Online Shop Development — Card Payments, Multilingual & SEO | VA Corporation",
        "desc": "Turnkey online shop: catalogue, cart, card payments via Stripe, shipping, multilingual and SEO-ready. Fixed price after a free consultation.",
        "h1": "Online shop development",
        "lead": "Product catalogue, cart, card payments and order notifications: we build your online shop mobile-first and ready to be found on Google.",
        "body": [{"h": "What you get"}, {"p": "Catalogue with filters and search, product pages with photos and variants, cart, checkout, card payments via Stripe, confirmation emails and order alerts by Telegram or email."},
                 {"h": "Sell in several languages"}, {"p": "Selling across Europe? Your shop can run in English, German, Russian and more, with a clean Google setup for each language."},
                 {"h": "Price and timeline"}, {"p": "The price depends on your range, payment and shipping options, so you get a fixed quote after the free consultation. Delivery from 3 weeks."},
                 {"h": "Optional extras"}, {"p": "An AI assistant that answers shoppers 24/7, a Telegram ordering bot, product import from spreadsheets and a simple orders dashboard."}],
        "faq": [["How much does an online shop cost?", "A fixed quote after the free consultation, based on products, payments and shipping."], ["Which payment methods can I offer?", "Cards, Apple Pay and Google Pay via Stripe, and other providers on request."], ["How long does it take?", "From 3 weeks, depending on scope."]] + COMMON_FAQ["en"],
        "link_label": "Discuss your shop"}}})

P.append({"id": "business-card-website", "path": "business-card-website/", "kind": "landing", "order": 3, "price": 390, "i18n": {
 "ru": {"title": "Сайт-визитка под ключ от 390 € — создать сайт-визитку | VA Corporation",
        "desc": "Сайт-визитка для специалиста или небольшой компании: услуги, цены, контакты, карта, WhatsApp и Telegram. От 390 €, готово за 5–7 дней.",
        "h1": "Сайт-визитка под ключ — от 390 €",
        "lead": "Аккуратный сайт, где клиент за минуту узнаёт, кто вы, что делаете, сколько это стоит и как с вами связаться. Идеальный старт для мастера, специалиста или небольшой компании.",
        "body": [{"h": "Что будет на сайте-визитке"}, {"p": "О вас или компании, услуги и цены, примеры работ, отзывы (только реальные), адрес и карта, кнопки WhatsApp, Telegram и звонка. Всё на одной или нескольких страницах."},
                 {"h": "Почему не профиль в соцсети"}, {"p": "Соцсеть не находится в Google по запросу «услуга + город», а сайт находится. Свой сайт и домен вызывают больше доверия и принадлежат только вам."},
                 {"h": "Цена и сроки"}, {"p": "От 390 €, готово за 5–7 дней. Версия на втором языке и ИИ-чат — по желанию."}],
        "faq": [["Чем сайт-визитка отличается от лендинга?", "Лендинг продаёт одну услугу, визитка рассказывает о вас и всех услугах. Цена одинаковая — от 390 €."], ["Можно ли потом расширить сайт?", "Да, визитку легко превратить в полноценный сайт компании."]] + COMMON_FAQ["ru"],
        "link_label": "Заказать визитку"},
 "de": {"title": "Visitenkarten-Website erstellen lassen ab 390 € | VA Corporation",
        "desc": "Visitenkarten-Website für Selbstständige und kleine Firmen: Leistungen, Preise, Kontakt, Karte, WhatsApp & Telegram. Ab 390 €, fertig in 5–7 Tagen.",
        "h1": "Visitenkarten-Website — ab 390 €",
        "lead": "Eine klare Website, auf der Kunden in einer Minute sehen, wer Sie sind, was Sie anbieten, was es kostet und wie sie Sie erreichen. Der ideale Start für Selbstständige und kleine Betriebe.",
        "body": [{"h": "Inhalte"}, {"p": "Über Sie, Leistungen und Preise, Referenzen, echte Bewertungen, Adresse mit Karte, WhatsApp-, Telegram- und Anruf-Button — auf einer oder wenigen Seiten."},
                 {"h": "Warum nicht nur Social Media?"}, {"p": "Ein Social-Media-Profil erscheint bei Google kaum für „Leistung + Stadt“, eine Website schon. Eigene Website und Domain wirken seriöser und gehören Ihnen."},
                 {"h": "Preis und Dauer"}, {"p": "Ab 390 €, fertig in 5–7 Tagen. Zweite Sprache und KI-Chat optional."}],
        "faq": [["Was ist der Unterschied zur Landingpage?", "Eine Landingpage verkauft ein Angebot, die Visitenkarte stellt Sie und alle Leistungen vor. Beide ab 390 €."], ["Kann die Website später wachsen?", "Ja, sie lässt sich jederzeit zur Firmenwebsite ausbauen."]] + COMMON_FAQ["de"],
        "link_label": "Website anfragen"},
 "en": {"title": "Business Card Website from €390 — Simple Small Business Site | VA Corporation",
        "desc": "A simple business card website for freelancers and small businesses: services, prices, contact, map, WhatsApp & Telegram. From €390, ready in 5–7 days.",
        "h1": "Business card website — from €390",
        "lead": "A clean site where customers see in one minute who you are, what you offer, what it costs and how to reach you. The ideal start for freelancers and small businesses.",
        "body": [{"h": "What's on it"}, {"p": "About you, services and prices, portfolio, real reviews, address and map, WhatsApp, Telegram and call buttons — on one or a few pages."},
                 {"h": "Why not just social media?"}, {"p": "A social profile rarely shows up on Google for “service + city”; a website does. Your own site and domain build trust and belong to you."},
                 {"h": "Price and timeline"}, {"p": "From €390, ready in 5–7 days. A second language and an AI chat are optional."}],
        "faq": [["How is it different from a landing page?", "A landing page sells one offer; a business card site presents you and all services. Both start at €390."], ["Can it grow later?", "Yes, it can become a full company website at any time."]] + COMMON_FAQ["en"],
        "link_label": "Order your website"}}})

P.append({"id": "multilingual-website", "path": "multilingual-website/", "kind": "landing", "order": 4, "price": 990, "i18n": {
 "ru": {"title": "Многоязычный сайт с SEO от 990 € — сайт на нескольких языках | VA Corporation",
        "desc": "Создание многоязычного сайта: русский, немецкий, английский и другие языки, отдельные адреса для Google, hreflang, SEO под каждую страну. От 990 €.",
        "h1": "Многоязычный сайт с SEO — от 990 €",
        "lead": "Сайт, который говорит с клиентом на его языке и находится в Google в каждой стране. Мы делаем многоязычные сайты правильно: отдельная страница на каждом языке, а не автоматический переводчик поверх.",
        "body": [{"h": "Как устроен наш многоязычный сайт"}, {"p": "У каждого языка свой адрес (например, /de/, /ru/), свои заголовки и описания для Google, разметка hreflang и общая карта сайта. Так Google показывает немцу немецкую версию, а русскоязычному клиенту — русскую."},
                 {"h": "Опыт на своём сайте"}, {"p": "Наш собственный сайт работает на 29 языках — мы знаем, как поддерживать переводы в порядке и не терять позиции при обновлениях."},
                 {"h": "Цена и сроки"}, {"p": "От 990 € за сайт на трёх языках с базовым SEO. Каждый дополнительный язык — по запросу. Срок — 2–4 недели."}],
        "faq": [["Какие языки можно добавить?", "Любые: немецкий, английский, русский, украинский, испанский и другие."], ["Переводы делает машина?", "Мы используем ИИ для скорости, а затем вычитываем тексты, особенно заголовки и ключевые фразы для Google."], ["Как Google поймёт, какую версию показать?", "Для этого настраиваются hreflang-разметка, отдельные адреса и карта сайта."]] + COMMON_FAQ["ru"],
        "link_label": "Обсудить сайт"},
 "de": {"title": "Mehrsprachige Website erstellen lassen ab 990 € — mit SEO | VA Corporation",
        "desc": "Mehrsprachige Website: Deutsch, Englisch, Russisch und mehr, eigene URLs pro Sprache, hreflang und SEO für jedes Land. Ab 990 €.",
        "h1": "Mehrsprachige Website mit SEO — ab 990 €",
        "lead": "Eine Website, die Kunden in ihrer Sprache anspricht und in jedem Land bei Google gefunden wird — mit echten Sprachversionen statt eines Übersetzungs-Plugins.",
        "body": [{"h": "So ist sie aufgebaut"}, {"p": "Jede Sprache hat eigene URLs (z. B. /de/, /en/), eigene Titel und Beschreibungen, hreflang-Auszeichnung und eine gemeinsame Sitemap. So zeigt Google jedem Nutzer die passende Version."},
                 {"h": "Erfahrung aus eigener Praxis"}, {"p": "Unsere eigene Website läuft in 29 Sprachen. Wir wissen, wie man Übersetzungen pflegt, ohne Rankings zu verlieren."},
                 {"h": "Preis und Dauer"}, {"p": "Ab 990 € für drei Sprachen mit Basis-SEO, weitere Sprachen auf Anfrage. Umsetzung in 2–4 Wochen."}],
        "faq": [["Welche Sprachen sind möglich?", "Alle: Deutsch, Englisch, Russisch, Ukrainisch, Spanisch und weitere."], ["Übersetzt das eine Maschine?", "Wir nutzen KI für Tempo und prüfen die Texte danach, vor allem Titel und Suchbegriffe."], ["Woher weiß Google, welche Version es zeigen soll?", "Über hreflang, eigene URLs je Sprache und die Sitemap."]] + COMMON_FAQ["de"],
        "link_label": "Projekt besprechen"},
 "en": {"title": "Multilingual Website Development with SEO from €990 | VA Corporation",
        "desc": "Multilingual website: English, German, Russian and more, separate URLs per language, hreflang and SEO for each country. From €990.",
        "h1": "Multilingual website with SEO — from €990",
        "lead": "A website that speaks to customers in their language and ranks on Google in every country — built with real language versions, not a translation widget.",
        "body": [{"h": "How it's built"}, {"p": "Each language gets its own URLs (e.g. /de/, /ru/), titles and descriptions, hreflang tags and a shared sitemap, so Google shows every visitor the right version."},
                 {"h": "We run one ourselves"}, {"p": "Our own website runs in 29 languages, so we know how to keep translations tidy without losing rankings."},
                 {"h": "Price and timeline"}, {"p": "From €990 for three languages with basic SEO; more languages on request. Delivered in 2–4 weeks."}],
        "faq": [["Which languages can I add?", "Any: German, English, Russian, Ukrainian, Spanish and more."], ["Is it machine-translated?", "We use AI for speed, then review the texts, especially titles and search phrases."], ["How does Google know which version to show?", "Through hreflang, separate URLs per language and the sitemap."]] + COMMON_FAQ["en"],
        "link_label": "Discuss your site"}}})


def city(pid, path, area, order, ru, de, en):
    P.append({"id": pid, "path": path, "kind": "landing", "order": order, "area": area, "price": 390, "i18n": {"ru": ru, "de": de, "en": en}})


def city_text(lang, place_in, place, country_note):
    if lang == "ru":
        return {"title": f"Создать сайт {place_in} под ключ — от 390 € | VA Corporation",
                "desc": f"Создание сайтов {place_in}: лендинг от 390 €, сайт компании, интернет-магазин, многоязычный сайт с SEO от 990 €. На русском, немецком и английском.",
                "h1": f"Создать сайт {place_in} — под ключ",
                "lead": f"Делаем сайты для бизнеса {place_in}: от лендинга до многоязычного сайта компании. Общаемся на русском, немецком и английском, работаем онлайн — встречи по видеосвязи, без лишних поездок.",
                "body": [{"h": f"Сайты для бизнеса {place_in}"}, {"p": f"Лендинги, сайты-визитки, сайты компаний, интернет-магазины и веб-приложения. {country_note}"},
                         {"h": "Цены"}, {"p": "Лендинг и сайт-визитка — от 390 €, бизнес-дашборд — от 590 €, многоязычный сайт с SEO — от 990 €, интернет-магазин — после бесплатной консультации. Цены + НДС."},
                         {"h": "Чтобы вас находили местные клиенты"}, {"p": f"Настраиваем SEO под запросы с названием города, разметку для Google, Search Console и помогаем оформить карточку компании в Google Maps, чтобы вас находили по запросам «услуга + {place}»."},
                         {"h": "Как начать"}, {"p": "Напишите в WhatsApp или Telegram — бесплатная консультация, затем структура и дизайн на согласование, разработка и запуск."}],
                "faq": [[f"Вы работаете с клиентами {place_in}?", "Да, онлайн: консультации и согласования проходят по видеосвязи и в мессенджерах."], ["Можно ли сделать сайт на немецком и русском?", "Да, это наша специализация — многоязычные сайты с отдельной версией для каждого языка."]] + COMMON_FAQ["ru"],
                "link_label": "Бесплатная консультация"}
    if lang == "de":
        return {"title": f"Website erstellen lassen {place} — ab 390 € | VA Corporation",
                "desc": f"Website erstellen lassen in {place}: Landingpage ab 390 €, Firmenwebsite, Online-Shop, mehrsprachige Website mit SEO ab 990 €. Deutsch, Englisch, Russisch.",
                "h1": f"Website erstellen lassen in {place}",
                "lead": f"Wir erstellen Websites für Unternehmen in {place}: von der Landingpage bis zur mehrsprachigen Firmenwebsite. Beratung auf Deutsch, Englisch oder Russisch — online per Videocall, ohne Anfahrt.",
                "body": [{"h": f"Websites für Unternehmen in {place}"}, {"p": f"Landingpages, Visitenkarten-Websites, Firmenwebsites, Online-Shops und Web-Apps. {country_note}"},
                         {"h": "Preise"}, {"p": "Landingpage und Visitenkarten-Website ab 390 €, Business-Dashboard ab 590 €, mehrsprachige Website mit SEO ab 990 €, Online-Shop nach kostenloser Beratung. Preise zzgl. MwSt."},
                         {"h": "Lokal gefunden werden"}, {"p": f"Wir optimieren für Suchanfragen mit Ortsbezug, richten Google-Strukturdaten und die Search Console ein und unterstützen beim Google-Unternehmensprofil — damit Sie bei „Leistung + {place}“ erscheinen."},
                         {"h": "So starten wir"}, {"p": "Schreiben Sie uns per WhatsApp oder Telegram: kostenlose Beratung, dann Struktur und Design zur Freigabe, Umsetzung und Launch."}],
                "faq": [[f"Arbeiten Sie mit Kunden in {place}?", "Ja, online: Beratung und Abstimmung laufen per Videocall und Messenger."], ["Geht die Website auf Deutsch und Englisch?", "Ja, mehrsprachige Websites mit eigener Version pro Sprache sind unsere Spezialität."]] + COMMON_FAQ["de"],
                "link_label": "Kostenlose Beratung"}
    return {"title": f"Web Design {place} — Website Development from €390 | VA Corporation",
            "desc": f"Website development for businesses in {place}: landing page from €390, company website, online shop, multilingual site with SEO from €990. English, German, Russian.",
            "h1": f"Website development in {place}",
            "lead": f"We build websites for businesses in {place}, from landing pages to multilingual company sites. Consultations in English, German or Russian — online by video call.",
            "body": [{"h": f"Websites for businesses in {place}"}, {"p": f"Landing pages, business card sites, company websites, online shops and web apps. {country_note}"},
                     {"h": "Prices"}, {"p": "Landing page and business card site from €390, business dashboard from €590, multilingual website with SEO from €990, online shop after a free consultation. Prices plus VAT."},
                     {"h": "Get found locally"}, {"p": f"We optimise for searches with your city name, set up Google structured data and Search Console, and help with your Google Business Profile so you appear for “service + {place}”."},
                     {"h": "How we start"}, {"p": "Message us on WhatsApp or Telegram: free consultation, then structure and design for approval, development and launch."}],
            "faq": [[f"Do you work with clients in {place}?", "Yes, online: consultations and approvals happen by video call and messenger."], ["Can the site be in German and English?", "Yes, multilingual websites with a separate version per language are our speciality."]] + COMMON_FAQ["en"],
            "link_label": "Free consultation"}


city("website-vienna", "website-vienna/", "Vienna", 5,
     city_text("ru", "в Вене", "Вена", "Знаем требования австрийского рынка: импрессум, защита данных (DSGVO), немецкий язык."),
     city_text("de", "x", "Wien", "Wir kennen die Anforderungen in Österreich: Impressum, DSGVO und österreichisches Deutsch."),
     city_text("en", "x", "Vienna", "We know Austrian requirements: imprint (Impressum), GDPR and German-language content."))
city("website-berlin", "website-berlin/", "Berlin", 6,
     city_text("ru", "в Берлине", "Берлин", "Учитываем требования Германии: импрессум, защита данных (DSGVO), тексты на немецком."),
     city_text("de", "x", "Berlin", "Wir berücksichtigen die Anforderungen in Deutschland: Impressum, DSGVO und deutschsprachige Inhalte."),
     city_text("en", "x", "Berlin", "We cover German requirements: imprint (Impressum), GDPR and German-language content."))
city("website-germany", "website-germany/", "Germany", 7,
     city_text("ru", "в Германии", "Германия", "Работаем с клиентами по всей Германии и учитываем местные требования: импрессум, DSGVO, тексты на немецком."),
     city_text("de", "x", "Deutschland", "Wir arbeiten mit Kunden in ganz Deutschland und berücksichtigen Impressum, DSGVO und deutschsprachige Inhalte."),
     city_text("en", "x", "Germany", "We work with clients across Germany and cover the imprint (Impressum), GDPR and German-language content."))

# fix Russian titles for the Germany page wording
for p in P:
    if p["id"] == "website-germany":
        r = p["i18n"]["ru"]
        r["title"] = "Сайт под ключ в Германии — создать сайт от 390 € | VA Corporation"
        r["h1"] = "Сайт под ключ в Германии"

# Berlin and Germany repeat most of the Vienna text: online, but kept out of Google until they have content of their own.
for p in P:
    if p["id"] in ("website-berlin", "website-germany"):
        p["noindex"] = True

VIE = next(p for p in P if p["id"] == "website-vienna")["i18n"]
VIE["de"].update({
 "title": "Website erstellen lassen Wien — ab 390 € | VA Corporation",
 "lead": "Restaurant, Salon, Praxis oder Handwerksbetrieb: In Wien suchen Kunden zuerst am Handy. Wir bauen Websites, auf denen sie sofort Preis, Adresse und einen Button zum Schreiben finden.",
 "body": [
  {"h": "Was Wiener Kunden auf einer Website suchen"},
  {"p": "Meist sind es vier Dinge: Was kostet es, wo ist es, wann ist offen und wie erreiche ich jemanden. Diese Antworten gehören auf den ersten Bildschirm und nicht in ein PDF. Dazu kommt ein Button für WhatsApp, Anruf oder Terminbuchung."},
  {"h": "Mehrere Sprachen, eine Stadt"},
  {"p": "In Wien leben und arbeiten Menschen aus der ganzen Welt, dazu kommen Gäste. Je nach Branche lohnt sich neben Deutsch auch Englisch, Russisch, Ukrainisch oder eine andere Sprache. Jede Sprache bekommt bei uns eine eigene Seite, damit Google sie einzeln finden kann."},
  {"h": "Österreichische Pflichten, an die wir denken"},
  {"p": "Impressum mit Ihren Firmendaten, Datenschutzerklärung und ein Cookie-Hinweis, bei dem Ablehnen genauso leicht ist wie Akzeptieren. Für Online-Shops kann seit Juni 2025 auch das Barrierefreiheitsgesetz gelten. Wir bereiten die Seiten technisch vor; die rechtliche Prüfung macht Ihr Anwalt oder Ihre Kammer."},
  {"h": "In Google Maps gefunden werden"},
  {"p": "Für „Friseur 1060“ oder „Installateur Wien“ zählt das Google-Unternehmensprofil oft mehr als die Website. Wir stimmen beides aufeinander ab: gleiche Adresse, gleiche Telefonnummer, passende Leistungen, Fotos und ein Link für Bewertungen."},
  {"h": "Preise"},
  {"p": "Landingpage oder Visitenkarten-Website ab 390 €, mehrsprachige Website mit SEO ab 990 €, Online-Shop nach kostenloser Beratung. Alle Preise zzgl. MwSt."},
  {"html": '<p><a class="btn" href="/de/website-cost-vienna/">Preis berechnen →</a></p>'}],
 "faq": [["Muss ich zu einem Termin kommen?", "Nein. Besprechung, Entwürfe und Freigaben laufen per Videocall, WhatsApp oder Telegram."],
         ["Was brauchen Sie von mir für den Start?", "Name, Leistungen, Preise, Adresse und ein paar Fotos. Fehlen Texte oder Bilder, bereiten wir sie vor."],
         ["Wie schnell ist die Seite online?", "Eine Landingpage meist in 5–7 Tagen, eine mehrsprachige Website in 2–4 Wochen."]] + COMMON_FAQ["de"]})
VIE["ru"].update({
 "title": "Создать сайт в Вене — от 390 €, на русском и немецком | VA Corporation",
 "lead": "Ресторан, салон, практика или мастерская: в Вене клиент сначала ищет в телефоне. Мы делаем сайты, где он сразу видит цену, адрес и кнопку, чтобы написать вам.",
 "body": [
  {"h": "Что венские клиенты ищут на сайте"},
  {"p": "Обычно четыре вещи: сколько стоит, где находится, когда открыто и как связаться. Эти ответы должны быть на первом экране, а не в PDF. Рядом — кнопка WhatsApp, звонка или записи."},
  {"h": "Вы говорите по-русски, клиенты — по-немецки"},
  {"p": "Объясняете задачу на русском, а сайт получаете на немецком, английском и любом другом языке. У каждого языка своя страница, поэтому Google находит их отдельно: немецкую — для местных, русскую — для русскоязычных жителей Вены."},
  {"h": "Австрийские требования, о которых легко забыть"},
  {"p": "Импрессум с данными фирмы, политика конфиденциальности и окно cookie, где отказаться так же легко, как согласиться. Для интернет-магазинов с июня 2025 года может действовать и закон о доступности (Barrierefreiheitsgesetz). Мы готовим страницы технически, а юридическую проверку делает ваш юрист или палата."},
  {"h": "Чтобы вас находили на Google Картах"},
  {"p": "По запросам вроде «Friseur 1060» или «Installateur Wien» карточка компании в Google часто важнее самого сайта. Мы согласуем их между собой: один адрес, один телефон, те же услуги, фото и ссылка для отзывов."},
  {"h": "Цены"},
  {"p": "Лендинг или сайт-визитка — от 390 €, многоязычный сайт с SEO — от 990 €, интернет-магазин — после бесплатной консультации. Все цены + НДС."},
  {"html": '<p><a class="btn" href="/ru/website-cost-vienna/">Рассчитать цену →</a></p>'}],
 "faq": [["Нужно ли приезжать на встречу?", "Нет. Обсуждение, макеты и согласование проходят по видеосвязи, в WhatsApp или Telegram."],
         ["Что нужно от меня для старта?", "Название, услуги, цены, адрес и несколько фото. Если текстов или картинок нет, подготовим их сами."],
         ["Я плохо говорю по-немецки. Кто напишет тексты?", "Мы. Вы проверяете смысл на русском, на сайт идёт немецкая версия."],
         ["Как быстро сайт заработает?", "Лендинг обычно за 5–7 дней, многоязычный сайт за 2–4 недели."]] + COMMON_FAQ["ru"]})
VIE["en"].update({
 "title": "Website Development in Vienna from €390 | VA Corporation",
 "lead": "Restaurant, salon, practice or workshop: in Vienna, customers look you up on their phone first. We build websites that show your price, address and a button to message you right away.",
 "body": [
  {"h": "What customers in Vienna look for"},
  {"p": "Usually four things: what it costs, where it is, when it is open and how to get in touch. Those answers belong on the first screen, not in a PDF, next to a button for WhatsApp, a call or a booking."},
  {"h": "You brief us in English, your customers read German"},
  {"p": "Explain your business in English and get a website in German, English and any other language you need. Every language has its own page, so Google can find each one separately."},
  {"h": "Austrian requirements that are easy to miss"},
  {"p": "An imprint (Impressum) with your company details, a privacy policy and a cookie notice where declining is as easy as accepting. Since June 2025 the accessibility act (Barrierefreiheitsgesetz) can also apply to online shops. We prepare the pages technically; the legal check is done by your lawyer or chamber."},
  {"h": "Getting found on Google Maps"},
  {"p": "For searches like “Friseur 1060” or “Installateur Wien”, the Google Business Profile often matters more than the website. We keep the two in step: same address, same phone number, same services, photos and a link for reviews."},
  {"h": "Prices"},
  {"p": "Landing page or business card site from €390, multilingual website with SEO from €990, online shop after a free consultation. All prices plus VAT."},
  {"html": '<p><a class="btn" href="/website-cost-vienna/">Calculate the price →</a></p>'}],
 "faq": [["Do I need to come to a meeting?", "No. We discuss, show drafts and get your approval by video call, WhatsApp or Telegram."],
         ["What do you need from me to start?", "Your name, services, prices, address and a few photos. If texts or pictures are missing, we prepare them."],
         ["How soon is the site online?", "A landing page usually in 5–7 days, a multilingual website in 2–4 weeks."]] + COMMON_FAQ["en"]})


def calc(l):
    T = {
     "ru": ("Какой сайт нужен?", "Добавить", [("Лендинг", 390), ("Сайт-визитка", 390), ("Бизнес-дашборд", 590), ("Многоязычный сайт с SEO (3 языка)", 990), ("Интернет-магазин", 0)], [("Telegram-бот", 190), ("ИИ-агент для ответов клиентам", 490)], "от", "после консультации", "Итого: ", "Отправить в WhatsApp →", "Здравствуйте! Хочу сайт: ", "Цена зависит от объёма. Точную сумму + НДС назовём до начала работы."),
     "de": ("Welche Website brauchen Sie?", "Dazu", [("Landingpage", 390), ("Visitenkarten-Website", 390), ("Business-Dashboard", 590), ("Mehrsprachige Website mit SEO (3 Sprachen)", 990), ("Online-Shop", 0)], [("Telegram-Bot", 190), ("KI-Agent für Kundenanfragen", 490)], "ab", "nach Beratung", "Gesamt: ", "Per WhatsApp senden →", "Hallo! Ich möchte eine Website: ", "Der Preis hängt vom Umfang ab. Den genauen Betrag zzgl. MwSt. nennen wir vor Projektstart."),
     "en": ("Which website do you need?", "Add", [("Landing page", 390), ("Business card website", 390), ("Business dashboard", 590), ("Multilingual website with SEO (3 languages)", 990), ("Online shop", 0)], [("Telegram bot", 190), ("AI agent that answers customers", 490)], "from", "after a consultation", "Total: ", "Send via WhatsApp →", "Hello! I would like a website: ", "The price depends on the scope. We name the exact amount plus VAT before work starts."),
    }[l]
    q, add, types, extras, frm, ask, total, send, hello, note = T
    pr = lambda v: f"{frm} {v} €" if v else ask
    r = "".join(f'<label><input type="radio" name="t" value="{v}" data-n="{n}"{" checked" if i == 0 else ""}><span>{n}</span><span>{pr(v)}</span></label>' for i, (n, v) in enumerate(types))
    x = "".join(f'<label><input type="checkbox" value="{v}" data-n="{n}"><span>{n}</span><span>{pr(v)}</span></label>' for n, v in extras)
    js = ('<script>(function(){var f=document.getElementById("calc"),L=' + json.dumps([frm, ask, total, hello], ensure_ascii=False) + ',o=f.querySelector(".sum"),a=f.querySelector("a.btn");'
          'function u(){var s=0,n=[],q=false;f.querySelectorAll("input:checked").forEach(function(i){var v=+i.value;s+=v;if(!v)q=true;n.push(i.dataset.n)});'
          'var t=q?(s?L[1]+" + "+L[0]+" "+s+" €":L[1]):L[0]+" "+s+" €";o.textContent=L[2]+t;a.href="https://wa.me/34641387122?text="+encodeURIComponent(L[3]+n.join(", ")+" ("+t+")")}'
          'f.addEventListener("change",u);u()})()</script>')
    return (f'<div class="calc" id="calc"><fieldset><legend>{q}</legend>{r}</fieldset><fieldset><legend>{add}</legend>{x}</fieldset>'
            f'<div class="sum" aria-live="polite"></div><a class="btn" target="_blank" rel="noopener" href="https://wa.me/34641387122">{send}</a><p style="margin:14px 0 0;color:var(--muted);font-size:14px">{note}</p></div>{js}')


def market(l):
    T = {
     "ru": ("Что", "Агентство, ориентир", "У нас", "Одна страница", "Сайт на 5 страниц", "Мы называем цену после консультации", "Ориентиры рынка: ", "немецкое агентство, опубликованный прайс"),
     "de": ("Was", "Agentur, Richtwert", "Bei uns", "Eine Seite", "Website mit 5 Seiten", "Preis nach Beratung", "Richtwerte: ", "veröffentlichte Preise einer deutschen Agentur"),
     "en": ("What", "Agency, guide price", "With us", "One page", "5-page website", "Quote after a consultation", "Guide prices: ", "published price list of a German agency"),
    }[l]
    frm = {"ru": "от 390 €", "de": "ab 390 €", "en": "from €390"}[l]
    return (f'<table class="ptab"><tr><th>{T[0]}</th><th>{T[1]}</th><th>{T[2]}</th></tr><tr><td>{T[3]}</td><td>1.000–2.500 €</td><td>{frm}</td></tr>'
            f'<tr><td>{T[4]}</td><td>2.500–5.000 €</td><td style="white-space:normal">{T[5]}</td></tr></table>'
            f'<p style="font-size:14px;color:var(--muted)">{T[6]}<a href="https://kopfundstift.de/webdesign-kostet/" rel="noopener nofollow" target="_blank">{T[7]}</a>.</p>')


P.append({"id": "website-cost-vienna", "path": "website-cost-vienna/", "kind": "landing", "order": 0, "area": "Vienna", "price": 390, "i18n": {
 "ru": {"title": "Сколько стоит сайт в Вене — калькулятор цены | VA Corporation",
        "desc": "Сколько стоит создать сайт в Вене: калькулятор за 10 секунд, сравнение с ценами агентств и список расходов после запуска. Лендинг от 390 €.",
        "h1": "Сколько стоит сайт в Вене", "lead": "Выберите, что вам нужно, и сразу увидите стартовую цену. Ниже — сравнение с агентствами и расходы, о которых часто забывают.",
        "body": [{"html": calc("ru")}, {"h": "Сравнение с агентствами"}, {"html": market("ru")},
                 {"h": "От чего зависит цена"}, {"p": "Количество страниц и языков, кто пишет тексты, нужны ли оплата, запись или личный кабинет. Дизайн с нуля стоит дороже готовой структуры, а чужие системы (касса, бронирование) требуют отдельной настройки."},
                 {"h": "Расходы после запуска"}, {"p": "Домен, почта и хостинг. Хостинг большинства небольших сайтов бесплатный или стоит несколько евро в месяц. Поддержка — по желанию, её цену согласуем заранее."},
                 {"h": "Как не переплатить"}, {"p": "Попросите фиксированную цену письменно, спросите, кому принадлежат сайт и домен, и сколько стоят правки после запуска. Начните с одной страницы: её можно расширить, когда пойдут заявки."}],
        "faq": [["Почему у вас дешевле?", "Рутинную работу у нас делают ИИ-инструменты, а решения и проверка остаются за человеком. На это уходит меньше часов."], ["Нужна ли предоплата?", "Да: 50 % перед началом и 50 % перед запуском."]] + COMMON_FAQ["ru"]},
 "de": {"title": "Was kostet eine Website in Wien? Preisrechner | VA Corporation",
        "desc": "Was kostet eine Website in Wien? Preisrechner in 10 Sekunden, Vergleich mit Agenturpreisen und laufende Kosten nach dem Start. Landingpage ab 390 €.",
        "h1": "Was kostet eine Website in Wien?", "lead": "Wählen Sie aus, was Sie brauchen, und sehen Sie sofort den Einstiegspreis. Darunter: Vergleich mit Agenturen und Kosten, die oft vergessen werden.",
        "body": [{"html": calc("de")}, {"h": "Vergleich mit Agenturen"}, {"html": market("de")},
                 {"h": "Wovon der Preis abhängt"}, {"p": "Zahl der Seiten und Sprachen, wer die Texte schreibt, ob Zahlung, Terminbuchung oder Kundenbereich nötig sind. Ein Design von Grund auf kostet mehr als eine fertige Struktur, und fremde Systeme wie Kassa oder Reservierung müssen eigens angebunden werden."},
                 {"h": "Kosten nach dem Start"}, {"p": "Domain, E-Mail und Hosting. Das Hosting kleiner Websites ist meist kostenlos oder kostet wenige Euro im Monat. Betreuung ist optional, den Preis vereinbaren wir vorher."},
                 {"h": "So zahlen Sie nicht zu viel"}, {"p": "Lassen Sie sich einen Festpreis schriftlich geben. Fragen Sie, wem Website und Domain gehören und was Änderungen nach dem Start kosten. Beginnen Sie mit einer Seite: Sie lässt sich erweitern, sobald Anfragen kommen."}],
        "faq": [["Warum sind Sie günstiger?", "Routinearbeit erledigen bei uns KI-Werkzeuge, Entscheidungen und Prüfung bleiben beim Menschen. Das spart Stunden."], ["Gibt es eine Anzahlung?", "Ja: 50 % vor Beginn und 50 % vor dem Launch."]] + COMMON_FAQ["de"]},
 "en": {"title": "How Much Does a Website Cost in Vienna? Calculator | VA Corporation",
        "desc": "How much does a website cost in Vienna? A 10-second calculator, a comparison with agency prices and the running costs after launch. Landing page from €390.",
        "h1": "How much does a website cost in Vienna?", "lead": "Pick what you need and see the starting price right away. Below: how agencies compare and the costs people often forget.",
        "body": [{"html": calc("en")}, {"h": "Compared with agencies"}, {"html": market("en")},
                 {"h": "What the price depends on"}, {"p": "The number of pages and languages, who writes the texts, and whether you need payments, booking or a customer area. A design from scratch costs more than a ready structure, and outside systems such as a till or reservations need to be connected separately."},
                 {"h": "Costs after launch"}, {"p": "Domain, email and hosting. Hosting for most small sites is free or costs a few euros a month. Support is optional, and we agree the price in advance."},
                 {"h": "How not to overpay"}, {"p": "Get a fixed price in writing. Ask who owns the site and the domain, and what changes cost after launch. Start with one page: it can grow once enquiries come in."}],
        "faq": [["Why are you cheaper?", "AI tools do our routine work, while people make the decisions and check the result. That saves hours."], ["Is there a deposit?", "Yes: 50% before work starts and 50% before launch."]] + COMMON_FAQ["en"]}}})


def check(l):
    a, b, hello, ph = {"ru": ("Адрес вашего сайта", "Отправить в WhatsApp →", "Здравствуйте! Проверьте, пожалуйста, мой сайт: ", "например, mein-salon.at"),
                   "de": ("Adresse Ihrer Website", "Per WhatsApp senden →", "Hallo! Bitte prüfen Sie meine Website: ", "z. B. mein-salon.at"),
                   "en": ("Your website address", "Send via WhatsApp →", "Hello! Please check my website: ", "e.g. mein-salon.at")}[l]
    return (f'<form class="calc" id="chk"><label for="u" style="display:block;padding:0;min-height:0;font-weight:700">{a}</label><input id="u" type="text" inputmode="url" autocapitalize="off" required placeholder="{ph}">'
            f'<button class="btn" type="submit">{b}</button></form><script>document.getElementById("chk").addEventListener("submit",function(ev){{ev.preventDefault();'
            f'window.gtag&&gtag("event","generate_lead",{{method:"site_check"}});window.open("https://wa.me/34641387122?text="+encodeURIComponent({json.dumps(hello, ensure_ascii=False)}+document.getElementById("u").value.trim()),"_blank","noopener")}})</script>')


P.append({"id": "free-website-check", "path": "free-website-check/", "kind": "landing", "order": 0, "i18n": {
 "ru": {"title": "Бесплатная проверка сайта — 3–5 советов в WhatsApp | VA Corporation", "desc": "Пришлите адрес сайта и получите 3–5 конкретных советов: телефон, скорость, Google и заявки. Бесплатно и без обязательств.",
        "h1": "Бесплатная проверка сайта", "lead": "Пришлите адрес, и мы напишем 3–5 вещей, которые мешают вашему сайту приводить клиентов. Бесплатно и без обязательств.",
        "body": [{"html": check("ru")}, {"h": "Что мы смотрим"}, {"p": "Удобно ли на телефоне. Понятно ли за пять секунд, что вы предлагаете. Легко ли вам написать. Видит ли сайт Google. Есть ли импрессум и правильное окно cookie. Не слишком ли долго всё загружается."},
                 {"h": "Что вы получите"}, {"p": "Короткое сообщение простыми словами: что исправить в первую очередь и зачем. Советы можно передать любому разработчику, заказывать у нас необязательно."}],
        "faq": [["Это правда бесплатно?", "Да. Если захотите, чтобы исправили мы, назовём цену отдельно."], ["Нужны ли вам пароли?", "Нет, никогда. Для проверки достаточно адреса сайта."], ["У меня нет сайта.", "Тогда напишите, чем занимаетесь: подскажем, какой сайт подойдёт и сколько он стоит."]]},
 "de": {"title": "Kostenloser Website-Check — 3–5 Tipps per WhatsApp | VA Corporation", "desc": "Schicken Sie uns Ihre Website-Adresse und erhalten Sie 3–5 konkrete Tipps zu Handy, Tempo, Google und Anfragen. Kostenlos und unverbindlich.",
        "h1": "Kostenloser Website-Check", "lead": "Schicken Sie uns die Adresse, und wir nennen Ihnen 3–5 Punkte, die Ihre Website Kunden kosten. Kostenlos und unverbindlich.",
        "body": [{"html": check("de")}, {"h": "Was wir ansehen"}, {"p": "Ob die Seite am Handy bequem ist. Ob in fünf Sekunden klar wird, was Sie anbieten. Ob man Ihnen leicht schreiben kann. Ob Google die Seite sieht. Ob Impressum und Cookie-Hinweis da sind. Und ob alles schnell genug lädt."},
                 {"h": "Was Sie bekommen"}, {"p": "Eine kurze Nachricht in einfachen Worten: was Sie zuerst verbessern sollten und warum. Die Tipps können Sie jedem Entwickler geben, ein Auftrag an uns ist keine Bedingung."}],
        "faq": [["Ist das wirklich kostenlos?", "Ja. Wenn wir die Punkte umsetzen sollen, nennen wir dafür einen eigenen Preis."], ["Brauchen Sie Passwörter?", "Nein, nie. Die Adresse der Website genügt."], ["Ich habe noch keine Website.", "Schreiben Sie uns, was Sie machen: Wir sagen Ihnen, welche Website passt und was sie kostet."]]},
 "en": {"title": "Free Website Check — 3–5 Tips on WhatsApp | VA Corporation", "desc": "Send us your website address and get 3–5 concrete tips on mobile, speed, Google and enquiries. Free, with no obligation.",
        "h1": "Free website check", "lead": "Send us the address and we will name 3–5 things that cost your website customers. Free, with no obligation.",
        "body": [{"html": check("en")}, {"h": "What we look at"}, {"p": "Whether the site is comfortable on a phone. Whether it is clear within five seconds what you offer. Whether it is easy to message you. Whether Google can see it. Whether the imprint and cookie notice are there. And whether it loads fast enough."},
                 {"h": "What you get"}, {"p": "A short message in plain words: what to fix first and why. You can hand the tips to any developer; ordering from us is not a condition."}],
        "faq": [["Is it really free?", "Yes. If you want us to make the changes, we quote that separately."], ["Do you need passwords?", "No, never. The website address is enough."], ["I don't have a website yet.", "Tell us what you do, and we will suggest a suitable site and what it costs."]]}}})

if __name__ == "__main__":
    for p in P:
        p.setdefault("updated", "2026-12-21")
        json.dump(p, open(f"pages/data/{p['id']}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", len(P), "pages")
