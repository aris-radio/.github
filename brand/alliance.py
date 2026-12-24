"""Draws the logos of the ARIS Alliance from the ones of ARIS Radio. In this folder: python3 alliance.py . ."""
import math, re, sys
BRAND, OUT = sys.argv[1], sys.argv[2]
MARK = re.search(r'<path[^>]*?\sd="([^"]+)"', open(BRAND + '/mark.svg').read()).group(1)
ARIS = re.findall(r'<path[^>]*?\bd="([^"]+)"', open(BRAND + '/logo-light.svg').read())[1]
# Letters in a box 100 high, as one line of constant width: x is multiplied by k, so that they can be narrower without thinner lines
L = {
 'A': (150, 'M11 100L62 9H88L139 100'), 'L': (102, 'M9 0V78Q9 91 22 91H102'), 'I': (18, 'M9 0V100'),
 'N': (118, 'M9 100V9H16L102 91H109V0'), 'C': (110, 'M110 9H22Q9 9 9 22V78Q9 91 22 91H110'),
 'E': (110, 'M110 9H22Q9 9 9 22V78Q9 91 22 91H110M9 50H102'), 'F': (106, 'M9 100V22Q9 9 22 9H106M9 53H98'),
 'T': (120, 'M0 9H120M60 9V100'), 'R': (120, 'M0 9H98Q111 9 111 22V40Q111 53 98 53H50L108 100'),
 'S': (115, 'M112 9H22Q9 9 9 22V37Q9 50 22 50H93Q106 50 106 63V78Q106 91 93 91H3'),
 'D': (115, 'M0 9H93Q106 9 106 22V78Q106 91 93 91H9V34'), ' ': (62, '')}
def glyph(c, k):
    w, d = L[c]; out = ''
    for op, a in re.findall(r'([MLHVQ])([^MLHVQ]*)', d):
        v = [float(x) for x in a.split()]
        if op != 'V': v = [x if op != 'H' and i % 2 else x * k if w > 20 else x for i, x in enumerate(v)]
        out += op + ' '.join(f'{x:g}' for x in (round(x, 2) for x in v))
    return (w * k if w > 20 else w), out
def width(t, k, gap): return sum(glyph(c, k)[0] for c in t) + gap * (len(t) - 1)
def line(t, x, y, s, k=1, gap=42, stroke=18):
    o = f'<g fill="none" stroke="currentColor" stroke-width="{stroke}" stroke-linejoin="round" transform="translate({x:g} {y:g}) scale({s:.4f})">'; p = 0
    for c in t:
        w, d = glyph(c, k)
        if d: o += f'<path transform="translate({p:.2f} 0)" d="{d}"/>'
        p += w + gap
    return o + '</g>'
def around(t, r, s, k, gap, top, stroke):                      # r: radius of the middle of the letters
    o = f'<g fill="none" stroke="currentColor" stroke-width="{stroke}" stroke-linejoin="round">'; p = -width(t, k, gap) / 2
    for c in t:
        w, d = glyph(c, k); a = math.degrees((p + w / 2) * s / r) * (1 if top else -1)
        if d: o += f'<path transform="translate(100 100) rotate({a:.2f}) translate(0 {-r if top else r}) scale({s}) translate({-w / 2:.2f} -50)" d="{d}"/>'
        p += w + gap
    return o + '</g>'
def mark(cx, cy, w): k = w / 125.49; return f'<path fill="currentColor" fill-rule="evenodd" transform="translate({cx - w / 2:.2f} {cy - 50 * k:.2f}) scale({k:.4f})" d="{MARK}"/>'
def save(name, box, body, color, label): open(f'{OUT}/{name}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" color="{color}" role="img" aria-label="{label}">{body}</svg>\n')
seal = ('<g fill="none" stroke="currentColor"><circle cx="100" cy="100" r="97" stroke-width="4"/><circle cx="100" cy="100" r="64" stroke-width="3"/></g>'
        + around('ARIS ALLIANCE', 80.5, .165, .74, 34, True, 19) + around('CERTIFIED', 80.5, .165, .74, 34, False, 19) + mark(101, 100, 94))
S = 312 / width('ALLIANCE', 1, 46)
name = mark(64, 52, 125.49) + '<path d="M150 6V98" stroke="currentColor" stroke-width="2.5"/>' + f'<path fill="currentColor" fill-rule="evenodd" transform="translate(172 5) scale(.48)" d="{ARIS}"/>' + line('ALLIANCE', 172, 97 - 100 * S, S, 1, 46, 19)
save('alliance-seal', '0 0 200 200', seal, '#1c2b2a', 'ARIS Alliance Certified')
save('alliance-seal-dark', '0 0 200 200', seal, '#f3f2ec', 'ARIS Alliance Certified')
save('alliance-name-light', '0 0 486 104', name, '#1c2b2a', 'ARIS Alliance')
save('alliance-name-dark', '0 0 486 104', name, '#f3f2ec', 'ARIS Alliance')
