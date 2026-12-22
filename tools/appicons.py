"""App icons and the loading (splash) logo: gold planet with a bold VA and one orbit, same mark as in the site header.
Run: python3 tools/appicons.py  ->  assets/app/logo2-*.png, assets/logo.png
New look = new file names (bump N), otherwise phones keep showing the old icon from their cache."""
import asyncio, base64, os
from playwright.async_api import async_playwright

N = 2
FONT = base64.b64encode(open("assets/fonts/montserrat-var.woff", "rb").read()).decode()


def svg(scale, bg, word=False):
    """scale: planet radius as a share of the canvas; bg: full navy background or transparent."""
    r = 512 * scale; cy = 256 - (46 if word else 0); k = r / 150
    back = '<rect width="512" height="512" fill="#070A22"/><circle cx="256" cy="%s" r="%s" fill="url(#halo)"/>' % (cy, r * 1.62) if bg else ""
    orbit = lambda half: f'<path d="M {256-218*k} {cy} A {218*k} {80*k} 0 0 {half} {256+218*k} {cy}" transform="rotate(-18 256 {cy})" fill="none" stroke="url(#ring)" stroke-width="{11*k}" stroke-linecap="round"/>'
    text = (f'<text x="256" y="{cy+r+92*k+20}" font-family="M" font-weight="800" font-size="46" text-anchor="middle" fill="#fff">VA Corporation</text>'
            f'<text x="256" y="{cy+r+92*k+60}" font-family="M" font-weight="700" font-size="22" letter-spacing="2" text-anchor="middle" fill="#FFC83D">AI · GAMES · WEB</text>') if word else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512"><defs>
<radialGradient id="g" cx=".36" cy=".28" r=".85"><stop offset="0" stop-color="#FFF8E1"/><stop offset=".34" stop-color="#FFD873"/><stop offset=".68" stop-color="#FFA526"/><stop offset="1" stop-color="#E0660B"/></radialGradient>
<radialGradient id="halo"><stop offset=".45" stop-color="#FFA526" stop-opacity=".55"/><stop offset=".7" stop-color="#7C3AED" stop-opacity=".22"/><stop offset="1" stop-color="#070A22" stop-opacity="0"/></radialGradient>
<linearGradient id="ring" x1="0" x2="1"><stop offset="0" stop-color="#22D3EE"/><stop offset=".5" stop-color="#E8EDF7"/><stop offset="1" stop-color="#FFD873"/></linearGradient><clipPath id="ball"><circle cx="256" cy="{cy}" r="{r}"/></clipPath></defs>
{back}{orbit(1)}
<circle cx="256" cy="{cy}" r="{r}" fill="url(#g)"/>
<text x="256" y="{cy+20*k}" font-family="M" font-weight="900" font-size="{116*k}" letter-spacing="{-5*k}" text-anchor="middle" fill="#3A1A00">VA</text>
<path d="M {256-218*k} {cy} A {218*k} {80*k} 0 0 0 {256+218*k} {cy}" transform="rotate(-18 256 {cy})" fill="none" stroke="#7A3300" stroke-opacity=".35" stroke-width="{17*k}" clip-path="url(#ball)"/>{orbit(0)}<circle cx="{256+207*k}" cy="{cy-67*k}" r="{19*k}" fill="#22D3EE" stroke="#070A22" stroke-width="{5*k}"/>{text}</svg>'''


JOBS = [("assets/app/logo%d-512.png" % N, 512, svg(.33, False), True), ("assets/app/logo%d-192.png" % N, 192, svg(.33, False), True),
        ("assets/app/logo%d-maskable-512.png" % N, 512, svg(.27, True), False), ("assets/app/logo%d-maskable-192.png" % N, 192, svg(.27, True), False),
        ("assets/app/logo%d-apple-180.png" % N, 180, svg(.29, True), False), ("assets/logo.png", 512, svg(.24, True, True), False)]


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for out, size, s, clear in JOBS:
            pg = await b.new_page(viewport={"width": size, "height": size})
            await pg.set_content(f'<style>@font-face{{font-family:M;src:url(data:font/woff;base64,{FONT});font-weight:100 900}}*{{margin:0}}svg{{display:block;width:{size}px;height:{size}px}}</style>{s}')
            await pg.evaluate("document.fonts.load('900 40px M').then(()=>document.fonts.ready)"); await pg.wait_for_timeout(150)
            await pg.screenshot(path=out, omit_background=clear); await pg.close()
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())
