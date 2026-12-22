"""Website prices in ONE place. Change a number here, run `python3 tools/build.py`, and every page, title,
calculator and Google structured-data block in all languages follows.

Texts use tokens: {p:landing} -> 440 (formatted for the page language: 1.350 / 1 350 / 1,350), {n:landing} -> bare number.
Owner's rule (22.12.2026): 10 % below the lowest price of a studio based in Vienna (net prices, checked 22.12.2026):
  landing 490 -> 440, site5 799 -> 720, shop 1 499 -> 1 350. The multilingual site keeps its price.
"""
import re

PRICES = {
    "landing": 440,       # one page: landing page or business card website
    "site5": 720,         # company website, up to 5 pages, one language
    "multi": 990,         # multilingual website, 3 languages, SEO
    "shop": 1350,         # online shop, up to 20 products, card payment, shipping
    "dashboard": 590,
}
SEP = {"de": ".", "en": ","}


def fmt(n, lang):
    return f"{n:,}".replace(",", SEP.get(lang, "\u00a0"))


def fill(text, lang="ru"):
    text = re.sub(r"\{n:(\w+)\}", lambda m: str(PRICES[m.group(1)]), text)
    return re.sub(r"\{p:(\w+)\}", lambda m: fmt(PRICES[m.group(1)], lang), text)
