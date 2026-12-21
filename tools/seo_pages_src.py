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

if __name__ == "__main__":
    for p in P:
        p.setdefault("updated", "2026-12-21")
        json.dump(p, open(f"pages/data/{p['id']}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", len(P), "pages")
