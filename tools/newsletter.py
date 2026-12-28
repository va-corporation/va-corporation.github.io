"""Newsletter sign-up (en, de, ru): the block above the footer of the home page, service pages, cases and news,
and its section of the privacy policy (legal.py takes PRIVACY from here).

The address goes straight to Brevo: form "VA Corporation newsletter", list #5, account benzogamesltd@gmail.com.
Brevo sends a confirmation e-mail and adds the address only after the click (double opt-in); the site stores nothing.
The form is sent by /assets/nl.js. Other languages have no form: the e-mails are written in these three.
"""
import html

URL = "https://2ec1bb75.sibforms.com/serve/MUIFAIfSJY0UJ8GB5AVpRIm2ag-iXm8ncS4zDeBgeAPywQ9VyCR7xtvsAqAwGtxaqY1_1eQ4T3mcAPJKaRnXQXJ6wYa06Ba7LJlg-PopOu-z1dnfHlrtMHydht3V2UnBL38U11Z5rvtRMWRAIFpGdpwo7_VA7jnllofOGimnRElUDveWNI3TZeaOww3zh3WKFLuilWjsY4XrAfZFdA=="
T = {
 "en": dict(h="One tip a month for more customers", p="Short and concrete: how a website gets found through Google and AI search.",
   c="By signing up I agree that VA Corporation sends me e-mails about websites, AI and its offers once a month. I can unsubscribe at any time with one click.",
   m="E-mail address", b="Sign up", pr=("/privacy/", "Privacy policy"),
   ok="Almost done: please click the button in the e-mail we have just sent you. Nothing there? Check your spam folder.",
   bad="Please check the address.", err="That did not work. Please try again in a minute."),
 "de": dict(h="Jeden Monat ein Tipp für mehr Kunden", p="Kurz und konkret: wie eine Website über Google und die KI-Suche gefunden wird.",
   c="Mit der Anmeldung stimme ich zu, dass VA Corporation mir einmal im Monat E-Mails zu Websites, KI und eigenen Angeboten schickt. Abmelden geht jederzeit mit einem Klick.",
   m="E-Mail-Adresse", b="Anmelden", pr=("/de/privacy/", "Datenschutzerklärung"),
   ok="Fast geschafft: bitte auf den Knopf in der E-Mail klicken, die gerade unterwegs ist. Nichts da? Ein Blick in den Spam-Ordner hilft.",
   bad="Bitte die Adresse prüfen.", err="Das hat nicht geklappt. Bitte in einer Minute noch einmal versuchen."),
 "ru": dict(h="Один совет в месяц для вашего сайта", p="Коротко и по делу: как сайт находят через Google и ИИ-поиск.",
   c="Нажимая кнопку, я соглашаюсь раз в месяц получать от VA Corporation письма о сайтах, ИИ и предложениях студии. Отписаться можно в любой момент одним нажатием.",
   m="Адрес почты", b="Подписаться", pr=("/ru/privacy/", "Политика конфиденциальности"),
   ok="Почти готово: нажмите кнопку в письме, которое мы только что отправили. Письма нет? Загляните в «Спам».",
   bad="Проверьте адрес почты.", err="Не получилось. Попробуйте ещё раз через минуту."),
}
PRIVACY = {
 "en": ("3a. Newsletter", ["Only if you sign up: we store your e-mail address, the page language and the time of your sign-up and confirmation, and send you one e-mail a month about websites, AI and our offers. The form sends the data straight to Brevo (Sendinblue SAS, 17 rue Salneuve, 75017 Paris, France), which sends the e-mails on our behalf and shows us whether an e-mail was opened and which link was clicked. Legal basis: your consent (Art. 6(1)(a) GDPR, § 174 TKG 2021). You can unsubscribe with the link in every e-mail. After that the address stays only on the do-not-mail list; on request we delete it completely."]),
 "de": ("3a. Newsletter", ["Nur wenn Sie sich anmelden: Wir speichern Ihre E-Mail-Adresse, die Sprache der Seite und den Zeitpunkt von Anmeldung und Bestätigung und schicken Ihnen einmal im Monat eine E-Mail zu Websites, KI und unseren Angeboten. Das Formular sendet die Daten direkt an Brevo (Sendinblue SAS, 17 rue Salneuve, 75017 Paris, Frankreich). Brevo verschickt die E-Mails in unserem Auftrag und zeigt uns, ob eine E-Mail geöffnet und welcher Link angeklickt wurde. Rechtsgrundlage: Ihre Einwilligung (Art. 6 Abs. 1 lit. a DSGVO, § 174 TKG 2021). Abmelden können Sie sich über den Link in jeder E-Mail. Danach bleibt die Adresse nur auf der Sperrliste, auf Wunsch löschen wir sie ganz."]),
 "ru": ("3a. Рассылка", ["Только если вы подписались: мы храним адрес почты, язык страницы и время подписки и подтверждения и раз в месяц присылаем письмо о сайтах, ИИ и наших предложениях. Форма отправляет данные сразу в сервис Brevo (Sendinblue SAS, 17 rue Salneuve, 75017 Paris, Франция): он рассылает письма по нашему поручению и показывает нам, открыто ли письмо и какая ссылка нажата. Основание: ваше согласие (ст. 6(1)(a) GDPR, § 174 TKG 2021). Отписаться можно по ссылке в каждом письме. После этого адрес остаётся только в списке «не писать», по вашей просьбе удалим его совсем."]),
}
CSS = """section.nl{padding:56px 0 72px;position:relative}.nl .wrap{position:relative;z-index:1}.nl-b{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:20px 44px;align-items:start;text-align:left;padding:34px 36px;border:1px solid var(--line);border-radius:26px;background:rgba(16,24,72,.72)}.nl h2{font-size:clamp(23px,2.4vw,31px);line-height:1.2;margin:0;text-wrap:balance}.nl .nl-p{margin:10px 0 0;font-size:17px;line-height:1.55;color:var(--muted)}
.nl form{position:relative;display:flex;flex-wrap:wrap;gap:10px 12px;align-items:flex-end}.nl label{flex:1 1 230px;display:flex;flex-direction:column;gap:7px;font:700 14px Inter,sans-serif;color:#E9EEFF}.nl input[type=email]{width:100%;min-height:52px;padding:0 16px;border:1px solid var(--line);border-radius:14px;background:rgba(7,10,34,.6);color:#fff;font:500 16px Inter,sans-serif}.nl button{flex:0 1 auto;min-height:52px;padding:0 26px;border:0;border-radius:999px;background:linear-gradient(90deg,var(--gold),var(--amber));color:#0B1033;font:800 16px Inter,sans-serif;cursor:pointer}.nl button:hover{filter:brightness(1.08)}.nl button:disabled{opacity:.6;cursor:default}
.nl .nl-c{flex:1 1 100%;margin:4px 0 0;font-size:13.5px;line-height:1.5;color:var(--muted)}.nl .nl-c a{text-decoration:underline}.nl .nl-s{flex:1 1 100%;margin:4px 0 0;font-size:16.5px;line-height:1.5;font-weight:600;color:var(--gold)}.nl .nl-s:empty{display:none}.nl .nl-s:not([data-k=ok]){color:#FFB199}.nl [data-done] label,.nl [data-done] button,.nl [data-done] .nl-c{display:none}.nl .nl-x{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}
@media(max-width:820px){.nl-b{grid-template-columns:1fr;padding:26px 22px}.nl button{flex:1 1 100%}}"""
SCRIPT = '<script src="/assets/nl.js?v=1" defer></script>'


def block(l):
    """The sign-up block for a page in language l; empty for languages without e-mails."""
    if l not in T:
        return ""
    t, e = T[l], lambda x: html.escape(x, quote=True)
    return (f'<section class="nl" id="newsletter"><div class="wrap"><div class="nl-b"><div><h2>{e(t["h"])}</h2><p class="nl-p">{e(t["p"])}</p></div>'
            f'<form method="post" action="{URL}" target="_blank" data-nl data-ok="{e(t["ok"])}" data-bad="{e(t["bad"])}" data-err="{e(t["err"])}">'
            f'<label>{e(t["m"])}<input type="email" name="EMAIL" required autocomplete="email" inputmode="email" maxlength="120"></label>'
            f'<input type="hidden" name="LANG" value="{l}"><input type="hidden" name="locale" value="{l}"><input class="nl-x" type="text" name="email_address_check" tabindex="-1" autocomplete="off" aria-hidden="true">'
            f'<button type="submit">{e(t["b"])}</button><p class="nl-c">{e(t["c"])} <a href="{t["pr"][0]}">{e(t["pr"][1])}</a></p><p class="nl-s" data-nl-s role="status"></p></form></div></div></section>\n')
