"""Wspólna biblioteka narzędzi type-work: odczyt fontu (OTF, TTF, UFO), kontury jako segmenty, geometria, render.

Kontur = {'start': (x, y), 'segs': [('L', [p]), ('C', [c1, c2, p]), ...]}; krzywe kwadratowe zamieniane na sześcienne.
Wymaga: fontTools, numpy, Pillow. Opcjonalnie: skia-pathops (nakładki), uharfbuzz (skład z kerningiem), ufoLib2 (UFO)."""
import math, os, sys
from fontTools.pens.recordingPen import DecomposingRecordingPen, RecordingPen

try:
    import numpy as np
except ImportError:                                     # pragma: no cover
    sys.exit('Brak numpy: pip install numpy')


# ------------------------------------------------------------------ font
class Font:
    """Jednolity dostęp do OTF/TTF/UFO: nazwy znaków, kontury (rozłożone), szerokości, metryki, mapa znaków."""

    def __init__(self, path):
        self.path = path
        self.name = os.path.basename(path.rstrip('/'))
        self._cache = {}
        if path.rstrip('/').lower().endswith('.ufo'):
            import ufoLib2
            self.ufo = ufoLib2.Font.open(path)
            self.tt = None
            self.gs = self.ufo                      # glif UFO ma .draw(pen) i komponenty z glyphSet
            self.order = list(self.ufo.glyphOrder) or sorted(self.ufo.keys())
            self.upm = self.ufo.info.unitsPerEm or 1000
            self.cmap = {u: g.name for g in self.ufo for u in g.unicodes}
            info = self.ufo.info
            self.metrics = dict(x=info.xHeight, cap=info.capHeight, asc=info.ascender, desc=info.descender)
            self._adv = lambda g: self.ufo[g].width
        else:
            from fontTools.ttLib import TTFont
            self.ufo = None
            self.tt = TTFont(path, lazy=True)
            self.gs = self.tt.getGlyphSet()
            self.order = self.tt.getGlyphOrder()
            self.upm = self.tt['head'].unitsPerEm
            self.cmap = self.tt.getBestCmap() or {}
            os2 = self.tt['OS/2'] if 'OS/2' in self.tt else None
            self.metrics = dict(x=getattr(os2, 'sxHeight', None), cap=getattr(os2, 'sCapHeight', None),
                                asc=getattr(os2, 'sTypoAscender', None), desc=getattr(os2, 'sTypoDescender', None))
            self._adv = lambda g: self.tt['hmtx'][g][0]
        self.rev = {}
        for u, g in sorted(self.cmap.items()):
            self.rev.setdefault(g, u)

    def glyph(self, ch):
        """Nazwa znaku dla znaku tekstu albo nazwy (gdy podano nazwę istniejącą w foncie)."""
        if len(ch) == 1 and ord(ch) in self.cmap:
            return self.cmap[ord(ch)]
        return ch if ch in self.order else None

    def label(self, g):
        u = self.rev.get(g)
        return chr(u) if u and chr(u).isprintable() and not chr(u).isspace() else g

    def advance(self, g):
        return self._adv(g)

    def contours(self, g):
        if g not in self._cache:
            if g is None or g not in self.gs:
                self._cache[g] = []
            else:
                if self.ufo is not None:
                    rp = DecomposingRecordingPen(self.ufo)
                    self.ufo[g].draw(rp)
                else:
                    rp = DecomposingRecordingPen(self.gs)
                    self.gs[g].draw(rp)
                self._cache[g] = rec_to_contours(rp.value)
        return self._cache[g]

    def chars(self):
        """Znaki z mapą Unicode w kolejności fontu."""
        return [g for g in self.order if g in self.rev]


def rec_to_contours(rec):
    cs, cur = [], None
    for op, pts in rec:
        if op == 'moveTo':
            cur = {'start': tuple(pts[0]), 'segs': []}
        elif op == 'lineTo':
            cur['segs'].append(('L', [tuple(pts[0])]))
        elif op == 'curveTo':
            cur['segs'].append(('C', [tuple(p) for p in pts]))
        elif op == 'qCurveTo':
            p0 = cur['segs'][-1][1][-1] if cur['segs'] else cur['start']
            offs = [tuple(p) for p in pts[:-1]]
            end = tuple(pts[-1]) if pts[-1] is not None else offs[0]
            ons = [((offs[i][0] + offs[i + 1][0]) / 2, (offs[i][1] + offs[i + 1][1]) / 2) for i in range(len(offs) - 1)] + [end]
            for q, p in zip(offs, ons):
                c1 = (p0[0] + 2 / 3 * (q[0] - p0[0]), p0[1] + 2 / 3 * (q[1] - p0[1]))
                c2 = (p[0] + 2 / 3 * (q[0] - p[0]), p[1] + 2 / 3 * (q[1] - p[1]))
                cur['segs'].append(('C', [c1, c2, p]))
                p0 = p
        elif op in ('closePath', 'endPath'):
            if cur['segs'] and cur['segs'][-1][0] == 'L' and _same(cur['segs'][-1][1][0], cur['start']):
                cur['segs'].pop()
            cs.append(cur)
            cur = None
    return cs


def _same(a, b, eps=1e-6):
    return abs(a[0] - b[0]) < eps and abs(a[1] - b[1]) < eps


# --------------------------------------------------------------- geometria
def seg_list(c):
    """[(op, [p0, ...])] — segmenty z punktem początkowym, z odcinkiem zamykającym."""
    out, p0 = [], c['start']
    for op, pts in c['segs']:
        out.append((op, [p0] + list(pts)))
        p0 = pts[-1]
    if not _same(p0, c['start']):
        out.append(('L', [p0, c['start']]))
    return out


def cubic_pt(p0, p1, p2, p3, t):
    mt = 1 - t
    return (mt ** 3 * p0[0] + 3 * mt * mt * t * p1[0] + 3 * mt * t * t * p2[0] + t ** 3 * p3[0],
            mt ** 3 * p0[1] + 3 * mt * mt * t * p1[1] + 3 * mt * t * t * p2[1] + t ** 3 * p3[1])


def cubic_d(p0, p1, p2, p3, t):
    mt = 1 - t
    return (3 * mt * mt * (p1[0] - p0[0]) + 6 * mt * t * (p2[0] - p1[0]) + 3 * t * t * (p3[0] - p2[0]),
            3 * mt * mt * (p1[1] - p0[1]) + 6 * mt * t * (p2[1] - p1[1]) + 3 * t * t * (p3[1] - p2[1]))


def cubic_dd(p0, p1, p2, p3, t):
    mt = 1 - t
    return (6 * mt * (p2[0] - 2 * p1[0] + p0[0]) + 6 * t * (p3[0] - 2 * p2[0] + p1[0]),
            6 * mt * (p2[1] - 2 * p1[1] + p0[1]) + 6 * t * (p3[1] - 2 * p2[1] + p1[1]))


def curvature(P, t):
    d, dd = cubic_d(*P, t), cubic_dd(*P, t)
    n = math.hypot(*d)
    return 0.0 if n < 1e-9 else (d[0] * dd[1] - d[1] * dd[0]) / n ** 3


def flatten(c, n=32):
    pts, p0 = [c['start']], c['start']
    for op, ps in c['segs']:
        if op == 'L':
            pts.append(ps[0])
        else:
            for i in range(1, n + 1):
                pts.append(cubic_pt(p0, ps[0], ps[1], ps[2], i / n))
        p0 = ps[-1]
    return pts


def bounds(cs):
    P = [p for c in cs for p in flatten(c, 16)]
    if not P:
        return None
    xs, ys = [p[0] for p in P], [p[1] for p in P]
    return min(xs), min(ys), max(xs), max(ys)


def sarea(c):
    P = np.array(flatten(c, 24))
    x, y = P[:, 0], P[:, 1]
    return 0.5 * (x @ np.roll(y, -1) - y @ np.roll(x, -1))


def unit(v):
    n = math.hypot(*v)
    return (v[0] / n, v[1] / n) if n > 1e-12 else (0.0, 0.0)


def angle_between(u, v):
    u, v = unit(u), unit(v)
    return math.degrees(math.atan2(u[0] * v[1] - u[1] * v[0], u[0] * v[0] + u[1] * v[1]))


def structure(cs):
    return [[op for op, _ in c['segs']] for c in cs]


class Geo:
    """Pomiar grubości kreski: promień od punktu brzegu prostopadle w głąb czerni do najbliższego przecięcia konturu."""

    def __init__(self, cs, n=48):
        self.polys = [np.array(flatten(c, n)) for c in cs if c['segs']]
        if not self.polys:
            self.A = None
            return
        A = np.concatenate(self.polys)
        B = np.concatenate([np.roll(P, -1, axis=0) for P in self.polys])
        self.A, self.E = A, B - A

    def inside(self, x, y):
        k = 0
        for P in self.polys:
            Q = np.roll(P, -1, axis=0)
            c = ((P[:, 1] > y) != (Q[:, 1] > y))
            with np.errstate(divide='ignore', invalid='ignore'):
                xi = P[:, 0] + (y - P[:, 1]) * (Q[:, 0] - P[:, 0]) / (Q[:, 1] - P[:, 1])
            k += int(np.sum(c & (x < xi)))
        return k % 2 == 1

    def thick(self, p, tangent, max_angle=None):
        """Grubość w punkcie brzegu p o stycznej tangent; None, gdy promień nie trafia albo (max_angle) trafia
        w brzeg pod kątem większym niż max_angle od prostopadłej."""
        if self.A is None:
            return None
        n = (-tangent[1], tangent[0])
        n = unit(n)
        if not self.inside(p[0] + n[0] * 1.5, p[1] + n[1] * 1.5):
            n = (-n[0], -n[1])
            if not self.inside(p[0] + n[0] * 1.5, p[1] + n[1] * 1.5):
                return None
        A, E = self.A, self.E
        den = n[0] * E[:, 1] - n[1] * E[:, 0]
        w = A - np.array(p)
        with np.errstate(divide='ignore', invalid='ignore'):
            t = (w[:, 0] * E[:, 1] - w[:, 1] * E[:, 0]) / den
            s = (w[:, 0] * n[1] - w[:, 1] * n[0]) / den
        ok = (np.abs(den) > 1e-9) & (s >= 0) & (s <= 1) & (t > 2.0)
        if not ok.any():
            return None
        i = int(np.where(ok)[0][np.argmin(t[ok])])
        if max_angle is not None:                  # promień ma trafić w brzeg naprzeciwko, nie wzdłuż innej części znaku
            e = E[i] / (np.hypot(*E[i]) or 1)
            if abs(n[0] * e[0] + n[1] * e[1]) > math.sin(math.radians(max_angle)):
                return None
        return float(t[i])


def spans_at(cs, pos, horizontal=True, n=48):
    """Odcinki czerni na linii poziomej y=pos (albo pionowej x=pos), reguła nonzero: nakładki konturów i pętle
    samoprzecięć (narożniki otwarte) liczą się jako jedna czerń, nie jako przerwa."""
    xs = []
    for c in cs:
        P = np.array(flatten(c, n))
        Q = np.roll(P, -1, axis=0)
        a, b = (1, 0) if horizontal else (0, 1)
        for p, q in zip(P, Q):
            if (p[a] <= pos < q[a]) or (q[a] <= pos < p[a]):
                xs.append((p[b] + (pos - p[a]) * (q[b] - p[b]) / (q[a] - p[a]), 1 if q[a] > p[a] else -1))
    xs.sort()
    out = []; w = 0; start = None
    for x, d in xs:
        if w == 0:
            start = x
        w += d
        if w == 0 and start is not None:
            if out and abs(out[-1][1] - start) < 1e-6:
                out[-1] = (out[-1][0], x)
            elif x > start:
                out.append((start, x))
    return out


# ------------------------------------------------------------------ render
def _img():
    from PIL import Image, ImageDraw, ImageChops, ImageFont, ImageFilter
    return Image, ImageDraw, ImageChops, ImageFont, ImageFilter


def label_font(size):
    """Font podpisów: wbudowany font Pillow w zadanym rozmiarze (Pillow >= 10.1), inaczej domyślny bitmapowy."""
    _, _, _, ImageFont, _ = _img()
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def _raster(polys, size, rule='nonzero'):
    """Maska bool wielokątów, liczona liczbą nawinięć na środkach pikseli (skan wierszami).
    rule='nonzero': nawinięcie ≠ 0, jak rasteryzator TrueType i CFF — nakładki konturów i pętle samoprzecięć w jednym
    konturze zostają pełne. rule='evenodd': nawinięcie nieparzyste — nakładki i pętle widać jako dziury (do ich
    wykrywania, nie do oglądu kształtu)."""
    W, H = size
    diff = np.zeros((H, W + 1), dtype=np.int32)
    ys = np.arange(H) + 0.5
    for poly in polys:
        if len(poly) < 3:
            continue
        P = np.asarray(poly, dtype=float); Q = np.roll(P, -1, axis=0)
        for (x0, y0), (x1, y1) in zip(P, Q):
            if y0 == y1:
                continue
            lo, hi = (y0, y1) if y0 < y1 else (y1, y0)
            r0 = max(0, int(math.ceil(lo - 0.5))); r1 = min(H - 1, int(math.ceil(hi - 0.5)) - 1)
            if r1 < r0:
                continue
            rows = np.arange(r0, r1 + 1)
            xs = x0 + (ys[rows] - y0) * (x1 - x0) / (y1 - y0)
            cols = np.clip(np.ceil(xs - 0.5).astype(int), 0, W)
            np.add.at(diff, (rows, cols), 1 if y1 > y0 else -1)
    wind = np.cumsum(diff, axis=1)[:, :W]
    return (wind % 2 != 0) if rule == 'evenodd' else (wind != 0)


def fill(img, cs, tf, color, rule='nonzero'):
    """Wypełnienie konturów w obrazie RGB (domyślnie nonzero, patrz _raster); tf: punkt fontu -> piksel."""
    Image, _, _, _, _ = _img()
    polys = [[tf(p) for p in flatten(c, 24)] for c in cs]
    m = Image.fromarray(_raster(polys, img.size, rule).astype(np.uint8) * 255).convert('1')
    img.paste(color, (0, 0), m)


def outline(d, cs, tf, color, w=1):
    for c in cs:
        pts = [tf(p) for p in flatten(c, 24)]
        if len(pts) > 1:
            d.line(pts + [pts[0]], fill=color, width=w)


def nodes(d, cs, tf, r=3):
    for c in cs:
        for op, P in seg_list(c):
            if op == 'C':
                d.line([tf(P[0]), tf(P[1])], fill=(0, 120, 255), width=max(1, r // 2))
                d.line([tf(P[3]), tf(P[2])], fill=(0, 120, 255), width=max(1, r // 2))
                for h in (P[1], P[2]):
                    x, y = tf(h)
                    d.ellipse([x - r * .7, y - r * .7, x + r * .7, y + r * .7], outline=(0, 120, 255))
        for op, P in seg_list(c):
            x, y = tf(P[0])
            d.rectangle([x - r, y - r, x + r, y + r], fill=(255, 60, 0))


def mask(cs, scale, ox, oy, size, ss=2, rule='nonzero'):
    """Maska 'L' konturów: punkt (0,0) fontu w pikselu (ox, oy), oś y w górę; reguła wypełnienia jak w _raster."""
    Image, _, _, _, _ = _img()
    W, H = size
    polys = [[((ox + x * scale) * ss, (oy - y * scale) * ss) for x, y in flatten(c, 24)] for c in cs]
    m = Image.fromarray(_raster(polys, (W * ss, H * ss), rule).astype(np.uint8) * 255)
    return m.convert('L').resize((W, H), Image.LANCZOS)


class Setter:
    """Skład tekstu: z harfbuzz (kerning i funkcje z pliku), bez niego — szerokości i pary z tabeli kern/GPOS-format 1."""

    def __init__(self, font):
        self.f = font
        self.hb = None
        if font.tt is not None:
            try:
                import uharfbuzz as hb
                blob = hb.Blob.from_file_path(font.path)
                self.hb, self.hbfont = hb, hb.Font(hb.Face(blob))
            except ImportError:
                pass
        self.kern = None

    def _pairs(self):
        if self.kern is None:
            self.kern = {}
            if self.f.ufo is not None:
                self.kern = dict(self.f.ufo.kerning)            # klasy UFO pominięte — tylko pary jawne
        return self.kern

    def shape(self, text, kern=True):
        """[(glif, x, y)], szerokość — w jednostkach fontu."""
        if self.hb is not None:
            buf = self.hb.Buffer()
            buf.add_str(text)
            buf.guess_segment_properties()
            self.hb.shape(self.hbfont, buf, {'kern': kern, 'liga': True})
            out, x = [], 0
            for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
                out.append((self.f.order[info.codepoint], x + pos.x_offset, pos.y_offset))
                x += pos.x_advance
            return out, x
        out, x, prev = [], 0, None
        for ch in text:
            g = self.f.glyph(ch)
            if g is None:
                continue
            if kern and prev is not None:
                x += self._pairs().get((prev, g), 0)
            out.append((g, x, 0))
            x += self.f.advance(g)
            prev = g
        return out, x

    def draw(self, img, text, x, baseline, size, color=(0, 0, 0), kern=True):
        Image, ImageDraw, ImageChops, _, _ = _img()
        s = size / self.f.upm
        glyphs, adv = self.shape(text, kern)
        W, H = img.size
        layer = Image.new('L', (W, H), 0)
        for g, gx, gy in glyphs:
            cs = self.f.contours(g)
            if not cs:
                continue
            m = mask(cs, s, x + gx * s, baseline - gy * s, (W, H), ss=2 if size < 60 else 1)
            layer = ImageChops.lighter(layer, m)
        img.paste(Image.new('RGB', (W, H), color), (0, 0), layer)
        return adv * s


def parse_glyphs(font, spec):
    """Lista znaków z argumentu: „abc” (znaki), „a,b,uni0105” (nazwy lub znaki), pusty = wszystkie z mapą Unicode."""
    if not spec:
        return font.chars()
    items = spec.split(',') if ',' in spec else list(spec)
    out = []
    for it in items:
        g = font.glyph(it.strip())
        if g and g not in out:
            out.append(g)
    return out


# --------------------------------------------------------- nakładki i kierunek
def _region(c):
    import pathops
    p = pathops.Path(); pen = p.getPen()
    pen.moveTo(c['start'])
    for op, pts in c['segs']:
        (pen.lineTo if op == 'L' else pen.curveTo)(*pts)
    pen.closePath()
    p.simplify(fix_winding=True)
    return p


def contour_roles(cs):
    """Dla każdego konturu: (czy otwór, pole ze znakiem, głębokość, rodzic). Głębokość = w ilu większych konturach leży;
    otwór = głębokość nieparzysta; rodzic = najmniejszy kontur, w którym leży."""
    areas = [abs(sarea(c)) for c in cs]
    geos = [Geo([c]) for c in cs]
    roles = []
    for i, c in enumerate(cs):
        x, y = flatten(c, 8)[0]
        par = [j for j in range(len(cs)) if j != i and areas[j] > areas[i] and geos[j].inside(x, y)]
        parent = min(par, key=lambda j: areas[j]) if par else None
        roles.append((len(par) % 2 == 1, sarea(c), len(par), parent))
    return roles


def overlaps_and_direction(cs, min_area=20):
    """(nakładki, kierunek): bryły (kontur minus jego otwory), które się przecinają, oraz kontury, których kierunek
    nie pasuje do reszty (bryły jednym kierunkiem, otwory przeciwnym). Wymaga skia-pathops."""
    import pathops
    roles = contour_roles(cs)
    solids = [i for i, r in enumerate(roles) if not r[0]]
    reg = {}
    for i in solids:
        p = _region(cs[i])
        for j, r in enumerate(roles):
            if r[0] and r[3] == i:
                p = pathops.op(p, _region(cs[j]), pathops.PathOp.DIFFERENCE)
        reg[i] = p
    ov = []
    for a in range(len(solids)):
        for b in range(a + 1, len(solids)):
            i, j = solids[a], solids[b]
            inter = pathops.op(reg[i], reg[j], pathops.PathOp.INTERSECTION)
            if abs(inter.area) > min_area:
                ov.append((i, j, abs(inter.area)))
    ref = max(range(len(cs)), key=lambda i: abs(roles[i][1])) if cs else None
    bad = []
    if ref is not None:
        s0 = 1 if roles[ref][1] > 0 else -1
        for i, r in enumerate(roles):
            want = -s0 if r[0] else s0
            if r[1] * want < 0:
                bad.append(i)
    return ov, bad
