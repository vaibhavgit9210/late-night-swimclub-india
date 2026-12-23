# Makes the two Hindi pixel fonts and puts them into index.html.
#
#   python3 tools/hindi-fonts.py Mukta-Regular.ttf Khand-SemiBold.ttf
#
# Get the two files from github.com/google/fonts (ofl/mukta, ofl/khand). Needs: pip install fonttools brotli pillow numpy
#
# How: FreeType draws every glyph in black and white at a small size, hinted, so that stems and the top line land on whole
# pixels. The pixels are traced back into squares. The rules that join Hindi letters (GSUB) are kept as they are, and the
# places where marks attach (GPOS) move to the nearest pixel.
import base64, copy, io, re, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from fontTools import subset
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

HINDI = [0x20, 0xA0, 0x200C, 0x200D, 0x25CC] + list(range(0x900, 0x980))
RULES = 'akhn rphf rkrf blwf half pstf vatu cjct nukt pres abvs blws psts haln calt ccmp liga clig kern dist abvm blwm mark mkmk'.split()
# The hinter only treats a glyph as Hindi when it sits on a Hindi code point, so glyphs are drawn a few at a time through
# borrowed code points. HOLD are the letters it measures the font by: those stay where they are.
HOLD = set(map(ord, 'एऐओऔईिीोौकमअआथधभशनउछटठडवुृपरल'))
SPARE = [c for c in [*range(0x904, 0x940), *range(0x958, 0x962), *range(0x966, 0x980)] if c not in HOLD | {0x93A, 0x93C}]
SPARE_MARKS = [0x900, 0x901, 0x902, 0x93A, 0x942, 0x944, 0x945, 0x946, 0x947, 0x948, 0x94D, 0x953, 0x954, 0x955, 0x956, 0x957, 0x962, 0x963]


def draw(f, ppem):
    """every glyph as (pixels, x of the origin, y of the baseline)"""
    out, r, kinds = {}, int(ppem * 3) + 8, f['GDEF'].table.GlyphClassDef.classDefs
    marks = [g for g in f.getGlyphOrder() if kinds.get(g) == 3]
    for names, spare in ([g for g in f.getGlyphOrder() if kinds.get(g) != 3], SPARE), (marks, SPARE_MARKS):
        for i in range(0, len(names), len(spare)):
            part, t = names[i:i + len(spare)], copy.deepcopy(f)
            for k in 'GSUB', 'GPOS', 'GDEF':
                del t[k]
            for x in t['cmap'].tables:
                if x.isUnicode():
                    x.cmap = {**f.getBestCmap(), **dict(zip(spare, part))}
            b = io.BytesIO()
            t.save(b, reorderTables=None)
            ft = ImageFont.truetype(io.BytesIO(b.getvalue()), ppem, layout_engine=ImageFont.Layout.BASIC)
            for c, g in zip(spare, part):
                im = Image.new('1', (r * 2, r * 2))
                d = ImageDraw.Draw(im)
                d.fontmode = '1'
                d.text((r // 2, r), chr(c), font=ft, fill=1, anchor='ls')
                out[g] = np.array(im), r // 2, r
    return out


def trace(a, ox, oy):
    """pixels to closed outlines, in pixels, y up"""
    h, w = a.shape
    on = lambda x, y: 0 <= x < w and 0 <= y < h and a[y, x]
    ways, loops = {}, []
    for y, x in zip(*np.nonzero(a)):
        for open_, p, q in ((not on(x, y - 1), (x, y), (x + 1, y)), (not on(x + 1, y), (x + 1, y), (x + 1, y + 1)),
                            (not on(x, y + 1), (x + 1, y + 1), (x, y + 1)), (not on(x - 1, y), (x, y + 1), (x, y))):
            if open_:
                ways.setdefault(p, []).append(q)
    while ways:
        p = start = next(iter(ways))
        path, d = [start], None
        while True:
            c = ways[p]
            if len(c) > 1 and d:
                c.sort(key=lambda q: -(d[0] * (q[1] - p[1]) - d[1] * (q[0] - p[0])))
            q = c.pop(0)
            if not c:
                del ways[p]
            d, p = (q[0] - p[0], q[1] - p[1]), q
            if p == start:
                break
            path.append(p)
        corners = [v for u, v, n in zip([path[-1]] + path, path, path[1:] + path[:1])
                   if (v[0] - u[0]) * (n[1] - v[1]) != (v[1] - u[1]) * (n[0] - v[0])]
        loops.append([(int(x - ox), int(oy - y)) for x, y in corners])
    return loops


def snap(o, fit, seen):
    """every distance inside GPOS goes to the grid"""
    if o is None or id(o) in seen:
        return
    seen.add(id(o))
    if isinstance(o, (list, tuple, dict)):
        for x in o.values() if isinstance(o, dict) else o:
            snap(x, fit, seen)
    elif hasattr(o, 'XCoordinate'):
        o.Format, o.XCoordinate, o.YCoordinate = 1, fit(o.XCoordinate), fit(o.YCoordinate)
        for k in 'AnchorPoint', 'XDeviceTable', 'YDeviceTable':
            o.__dict__.pop(k, None)
    elif hasattr(o, '__dict__'):
        for k in 'XPlacement', 'YPlacement', 'XAdvance', 'YAdvance':
            if k in o.__dict__:
                setattr(o, k, fit(getattr(o, k)))
        for x in list(o.__dict__.values()):
            snap(x, fit, seen)


def make(src, ppem, px, upm, name, up_px, down_px, weight):
    """ppem: size to draw at. px: font units per pixel. up_px, down_px: room above and below the baseline."""
    f = TTFont(src)
    o = subset.Options()
    o.layout_features, o.hinting, o.notdef_outline, o.glyph_names, o.name_IDs = RULES, False, True, True, ['*']
    s = subset.Subsetter(o)
    s.populate(unicodes=HINDI)
    s.subset(f)
    was, cm, glyf, hmtx = f['head'].unitsPerEm, f.getBestCmap(), f['glyf'], f['hmtx']
    wide = {g: 0 if hmtx[g][0] == 0 else max(1, round(hmtx[g][0] * ppem / was)) for g in f.getGlyphOrder()}
    pics = draw(f, ppem)
    ma, _, base = pics[cm[ord('म')]]                                  # its fullest rows are the top line that joins the letters
    full = ma.sum(1).max()
    top = base - int(np.nonzero(ma.sum(1) >= full)[0].min())
    line = [top - 1 - i for i in range(3) if ma[base - top + i].sum() >= full - 1]
    for g in f.getGlyphOrder():
        a, x0, y0 = pics[g]
        adv, reach = wide[g], glyf[g].xMax if glyf[g].numberOfContours else 0
        for y in line if adv and a.any() else ():                     # close a one pixel gap to the next letter
            xs = np.nonzero(a[y0 - 1 - y])[0] - x0
            if len(xs) and reach >= hmtx[g][0] - 2 and adv - 3 <= xs.max() < adv - 1:
                a[y0 - 1 - y, x0 + xs.max():x0 + adv] = True
        pen = TTGlyphPen(None)
        for loop in trace(a, x0, y0):                                 # the top line reaches a little into the next letter, so no hairline shows
            joins = adv and any(y in (l, l + 1) for _, y in loop for l in line)
            pts = [(x * px + (px // 5 if joins and x >= adv and any(y in (l, l + 1) for l in line) else 0), y * px) for x, y in loop]
            pen.moveTo(pts[0])
            for p in pts[1:]:
                pen.lineTo(p)
            pen.closePath()
        glyf[g] = pen.glyph()
        glyf[g].recalcBounds(glyf)
        hmtx[g] = adv * px, getattr(glyf[g], 'xMin', 0) if glyf[g].numberOfContours else 0
    hmtx[cm[0x20]] = hmtx[cm[0xA0]] = 5 * px, 0
    snap(f['GPOS'].table, lambda v: int(round(v * ppem / was)) * px, set())
    f['GDEF'].table.LigCaretList = None
    for t in 'fpgm', 'prep', 'cvt ', 'gasp', 'hdmx', 'kern':
        if t in f:
            del f[t]
    up, down, h, w = up_px * px, down_px * px, f['hhea'], f['OS/2']
    f['head'].unitsPerEm = upm
    h.ascent, h.descent, h.lineGap = w.sTypoAscender, w.sTypoDescender, w.sTypoLineGap = up, -down, 0
    w.usWinAscent, w.usWinDescent, w.usWeightClass, w.sxHeight, w.sCapHeight = up, down, weight, top * px, top * px
    f['post'].underlinePosition, f['post'].underlineThickness = -2 * px, px
    owner = f['name'].getDebugName(0)
    f['name'].names = []
    for i, v in {0: owner + ' Pixel version made for Late Night Swimclub India.', 1: name, 2: 'Regular', 3: name + ' 1.0', 4: name, 5: 'Version 1.0', 6: name,
                 13: 'This Font Software is licensed under the SIL Open Font License, Version 1.1.', 14: 'https://openfontlicense.org'}.items():
        f['name'].setName(v, i, 3, 1, 0x409)
    f.flavor = 'woff2'
    b = io.BytesIO()
    f.save(b)
    return b.getvalue()


if __name__ == '__main__':
    page = Path(__file__).parent.parent / 'index.html'
    html = page.read_text()
    for name, font in (('NiteText', make(sys.argv[1], 15.7, 100, 1700, 'NiteText', 15, 4, 400)),      # reading text: one pixel is 1px at 17px
                       ('NiteBig', make(sys.argv[2], 18, 75, 1400, 'NiteBig', 16, 4, 600))):          # headings and buttons: one pixel is 1px at 18.667px
        html, n = re.subn(r'(font-family:' + name + r';src:url\(data:font/woff2;base64,)[^)]*', lambda m: m[1] + base64.b64encode(font).decode(), html)
        assert n == 1, name + ' is not in index.html'
        print(name, len(font), 'bytes')
    page.write_text(html)
