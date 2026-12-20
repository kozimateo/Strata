"""Deepcore marks for the desktop app: a stack of model layers, one lit. Outlined wordmark (Geist Medium, OFL)."""
import sys, io
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
FONT, OUT = sys.argv[1], sys.argv[2]
f = TTFont(FONT); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f['head'].unitsPerEm
def word(text, x, base, size):
    s = size / upm; pen_x = 0; parts = []
    for ch in text:
        g = cmap[ord(ch)]; p = SVGPathPen(gs); gs[g].draw(p)
        parts.append(f'<path transform="translate({pen_x} 0)" d="{p.getCommands()}"/>'); pen_x += gs[g].width
    return f'<g transform="translate({x} {base}) scale({s:.6f} {-s:.6f})">{"".join(parts)}</g>', pen_x * s
def bars(ink, lit, ox=0):
    # three layers narrowing downward, the middle one lit (the layer being served)
    return (f'<rect x="{ox+5}" y="9" width="38" height="7" rx="1.5" fill="{ink}"/>'
            f'<rect x="{ox+9}" y="20.5" width="30" height="7" rx="1.5" fill="{lit}"/>'
            f'<rect x="{ox+13}" y="32" width="22" height="7" rx="1.5" fill="{ink}"/>')
for theme, ink, lit in (('dark', '#efefee', '#ff7855'), ('light', '#16171a', '#e0502c')):
    w, width = word('Deepcore', 56, 34, 26)
    assert 56 + width <= 180, width
    open(f'{OUT}/strata-lockup-{theme}.svg', 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="182" height="48" viewBox="0 0 182 48" role="img"><title>Deepcore</title>\n{bars(ink, lit)}\n<g fill="{ink}">{w}</g>\n</svg>\n')
    open(f'{OUT}/strata-mark-{theme}.svg', 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48" role="img"><title>Deepcore</title>\n{bars(ink, lit)}\n</svg>\n')
print('ok', round(width, 1))
