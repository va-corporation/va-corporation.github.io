"""Draws the frozen-window corner (snowflake crystals growing from the corner, fading outwards).
Run: python3 tools/frost.py -> assets/site/frost-tl.svg, frost-br.svg (used by the holiday theme in src/site.html)."""
import math, random

def flake(cx, cy, r, rot, style):
    """Six-armed snowflake: arms with paired side needles; returns an SVG path string."""
    d = []
    for k in range(6):
        a = math.radians(rot + 60 * k); ux, uy = math.cos(a), math.sin(a)
        d.append(f"M{cx:.1f} {cy:.1f}l{ux*r:.1f} {uy*r:.1f}")
        needles = [(.34, .20), (.54, .30), (.74, .20)] if style == 0 else [(.45, .34), (.70, .24)] if style == 1 else [(.62, .32)]
        for pos, ln in needles:
            px, py = cx + ux * r * pos, cy + uy * r * pos
            for s in (-60, 60):
                b = a + math.radians(s)
                d.append(f"M{px:.1f} {py:.1f}l{math.cos(b)*r*ln:.1f} {math.sin(b)*r*ln:.1f}")
    if style < 2:   # small hexagon in the middle
        h = [(cx + math.cos(math.radians(rot + 60*k)) * r * .2, cy + math.sin(math.radians(rot + 60*k)) * r * .2) for k in range(6)]
        d.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in h) + "z")
    return "".join(d)

def corner(seed):
    random.seed(seed); S = 240; out = []; placed = []
    want = [(30, 26, 44, 0), (96, 22, 27, 1), (24, 98, 28, 1)]
    tries = 0
    while len(want) < 34 and tries < 6000:
        tries += 1
        # crystals hug the two edges: far along an edge is fine, far from both is not
        x, y = random.uniform(0, S), random.uniform(0, S)
        edge, along = min(x, y), max(x, y)
        if edge > 62 * (1 - along / S) ** .8 + 6: continue
        r = max(4.5, random.uniform(.55, 1) * 22 * (1 - along / (S * 1.15)))
        if any(math.hypot(x - a, y - b) < (r + c) * .86 for a, b, c, _ in want): continue
        want.append((x, y, r, 2 if r < 9 else random.choice((0, 1))))
    for x, y, r, st in want:
        fade = max(.16, 1 - math.hypot(x, y) / S)
        out.append(f'<path d="{flake(x, y, r, random.uniform(0, 60), st)}" stroke-width="{max(.7, r/22):.2f}" opacity="{fade:.2f}"/>')
    return "".join(out), S

for name, seed, tr in (("tl", 7, ""), ("br", 21, ' transform="rotate(180 120 120)"')):
    body, S = corner(seed)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}"><defs><radialGradient id="g" cx="0" cy="0" r="1">'
           '<stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset=".3" stop-color="#dff1ff" stop-opacity=".2"/><stop offset=".62" stop-color="#cfe9ff" stop-opacity="0"/></radialGradient></defs>'
           f'<g{tr}><rect width="{S}" height="{S}" fill="url(#g)"/><g fill="none" stroke="#F3FAFF" stroke-linecap="round" stroke-linejoin="round">{body}</g></g></svg>')
    open(f"assets/site/frost-{name}.svg", "w").write(svg); print(name, len(svg) // 1024, "KB")
