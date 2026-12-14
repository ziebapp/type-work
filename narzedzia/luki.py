"""Napięcie łuków i symetria: python3 luki.py FONT [FONT2 …] [--glify "once"] [--tylko napiecie,symetria,wezly] [--tabela]

Mierzy z konturów (OTF, TTF, UFO), niezależnie od liczby węzłów w łuku:
  napiecie   każdy łuk między punktem o stycznej pionowej a punktem o stycznej poziomej: prosta od środka cięciwy (M)
             do przecięcia stycznych (K); napięcie = miejsce, w którym krzywa przecina MK (0 = fazka, 0,41 = ćwiartka
             koła, 1 = ostry narożnik). Wskazuje: rozrzut napięcia między lustrzanymi łukami znaku (lewy/prawy),
             rozrzut w obrębie roli (zewnętrzne / wewnętrzne) i łuki wyraźnie odstające od mediany fontu.
  symetria   znaki symetryczne w pionie (o O H I A V W X T U M Y v w x 0 8 …): pole różnicy znaku i jego lustra
             względem osi pudełka, w % pola znaku.
  wezly      w tych samych znakach: węzły bez odpowiednika po lustrzanej stronie (odchyłka > 2 j.).
Z kilkoma fontami wypisuje wartości obok siebie (porównanie wersji albo odmian). Kod wyjścia 1, gdy są wskazania."""
import argparse, math, sys, os, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import twlib
from twlib import np

SYM = 'oOHIAVWXTUMYvwx08il:.!|=+-'
TESTS = ['napiecie', 'symetria', 'wezly']


def _polyline(c, n=24):
    """Punkty, styczne i flaga 'na prostej' wzdłuż konturu; lista narożników (indeksy)."""
    pts, tans, line = [], [], []
    for op, P in twlib.seg_list(c):
        if op == 'L':
            d = (P[1][0] - P[0][0], P[1][1] - P[0][1])
            if math.hypot(*d) < 1e-6:
                continue
            for t in (0.0, 1.0):
                pts.append((P[0][0] + d[0] * t, P[0][1] + d[1] * t)); tans.append(d); line.append(True)
        else:
            for i in range(n + 1):
                t = i / n
                d = twlib.cubic_d(*P, t)
                if math.hypot(*d) < 1e-6:
                    d = twlib.cubic_d(*P, min(max(t, 0.02), 0.98))
                pts.append(twlib.cubic_pt(*P, t)); tans.append(d); line.append(False)
    return pts, tans, line


def arcs(c, min_size=25):
    """Łuki konturu: (A, B, napięcie, dx, dy). A, B — końce łuku ze stycznymi pionową i poziomą."""
    pts, tans, line = _polyline(c)
    n = len(pts)
    if n < 8:
        return []
    ang = [math.degrees(math.atan2(t[1], t[0])) for t in tans]
    marks = []                                            # (indeks, rodzaj): 'V' styczna pionowa, 'H' pozioma, 'K' narożnik
    for i in range(n):
        j = (i + 1) % n
        a, b = ang[i], ang[j]
        turn = (b - a + 180) % 360 - 180
        same = math.hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]) < 1e-6
        if same and abs(turn) > 12:
            marks.append((j, 'K')); continue
        for k, kind in ((0, 'H'), (90, 'V'), (180, 'H'), (-90, 'V'), (-180, 'H')):
            da = (a - k + 180) % 360 - 180; db = (b - k + 180) % 360 - 180
            if abs(da) < 0.6:
                marks.append((i, kind)); break
            if da * db < 0 and abs(da) < 60 and abs(db) < 60 and not same:
                marks.append((i if abs(da) < abs(db) else j, kind)); break
    marks = sorted(set(marks))
    out = []
    for m in range(len(marks)):
        (i, ka), (j, kb) = marks[m], marks[(m + 1) % len(marks)]
        if {ka, kb} != {'H', 'V'}:
            continue
        idx = list(range(i, j + 1)) if j > i else list(range(i, n)) + list(range(0, j + 1))
        if len(idx) < 4 or any(line[k] for k in idx[1:-1]):
            continue
        A, B = pts[i], pts[j]
        dx, dy = abs(B[0] - A[0]), abs(B[1] - A[1])
        if dx < min_size or dy < min_size:
            continue
        K = (A[0], B[1]) if ka == 'V' else (B[0], A[1])
        M = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
        v = (K[0] - M[0], K[1] - M[1]); L2 = v[0] ** 2 + v[1] ** 2
        if L2 < 1:
            continue
        best = None
        for k in idx:                                      # punkt krzywej najbliżej prostej MK
            w = (pts[k][0] - M[0], pts[k][1] - M[1])
            t = (w[0] * v[0] + w[1] * v[1]) / L2
            off = abs(w[0] * v[1] - w[1] * v[0]) / math.sqrt(L2)
            if best is None or off < best[0]:
                best = (off, t)
        out.append((A, B, best[1], dx, dy))
    return out


def glyph_arcs(F, g):
    cs = F.contours(g)
    if not cs:
        return []
    b = twlib.bounds(cs); cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    try:
        roles = twlib.contour_roles(cs)
    except Exception:
        roles = [(False, 0, 0, None)] * len(cs)
    res = []
    for c, r in zip(cs, roles):
        for A, B, t, dx, dy in arcs(c):
            mx, my = (A[0] + B[0]) / 2, (A[1] + B[1]) / 2
            quad = ('g' if my > cy else 'd') + ('L' if mx < cx else 'P')
            res.append(dict(rola='wewn' if r[0] else 'zewn', cw=quad, t=t, dx=dx, dy=dy, x=mx, y=my))
    return res


def mirror_xor(F, g, s=0.5):
    cs = F.contours(g)
    if not cs:
        return None
    b = twlib.bounds(cs); W = int((b[2] - b[0]) * s) + 6; H = int((b[3] - b[1]) * s) + 6
    m = np.asarray(twlib.mask(cs, s, 3 - b[0] * s, 3 + b[3] * s, (W, H), ss=1)) > 127
    ink = int(m.sum())
    return None if not ink else 100.0 * int((m ^ m[:, ::-1]).sum()) / ink


def mirror_nodes(F, g, tol=2.0):
    cs = F.contours(g)
    if not cs:
        return []
    b = twlib.bounds(cs); ax = b[0] + b[2]
    nodes = [P[0] for c in cs for op, P in twlib.seg_list(c)]
    bad = []
    for x, y in nodes:
        d = min(math.hypot(ax - x - u, y - v) for u, v in nodes)
        if d > tol:
            bad.append((round(x), round(y), round(d, 1)))
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('fonts', nargs='+'); ap.add_argument('--glify', default='')
    ap.add_argument('--tylko', default=''); ap.add_argument('--tabela', action='store_true', help='wypisz wszystkie łuki')
    ap.add_argument('--prog', type=float, default=0.04, help='dopuszczalny rozrzut napięcia (domyślnie 0,04)')
    a = ap.parse_args()
    tests = a.tylko.split(',') if a.tylko else TESTS
    Fs = [twlib.Font(p) for p in a.fonts]
    flags = 0
    for F in Fs:
        print('font: %s' % F.name)
        gl = twlib.parse_glyphs(F, a.glify)
        if 'napiecie' in tests:
            allz, allw, per = [], [], {}
            for g in gl:
                A = glyph_arcs(F, g); per[g] = A
                allz += [x['t'] for x in A if x['rola'] == 'zewn']; allw += [x['t'] for x in A if x['rola'] == 'wewn']
            mz = statistics.median(allz) if allz else 0; mw = statistics.median(allw) if allw else 0
            print('== napiecie: mediana zewn %.3f (%d łuków), wewn %.3f (%d); koło 0,414' % (mz, len(allz), mw, len(allw)))
            for g in gl:
                A = per[g]
                if not A:
                    continue
                if a.tabela:
                    print('   %-12s %s' % (g, '  '.join('%s/%s %.2f (%dx%d)' % (x['rola'][0], x['cw'], x['t'], x['dx'], x['dy']) for x in A)))
                msgs = []
                for rola in ('zewn', 'wewn'):
                    R = [x for x in A if x['rola'] == rola]
                    for top in ('g', 'd'):
                        L = [x for x in R if x['cw'] == top + 'L']; P = [x for x in R if x['cw'] == top + 'P']
                        if len(L) == 1 and len(P) == 1 and abs(L[0]['dx'] - P[0]['dx']) < 0.25 * max(L[0]['dx'], P[0]['dx']):
                            d = L[0]['t'] - P[0]['t']
                            if abs(d) > a.prog:
                                msgs.append('%s %s: lewy %.2f / prawy %.2f' % (rola, 'góra' if top == 'g' else 'dół', L[0]['t'], P[0]['t']))
                    big = [x for x in R if min(x['dx'], x['dy']) > 60]
                    med = mz if rola == 'zewn' else mw
                    for x in big:
                        if abs(x['t'] - med) > 0.15:
                            msgs.append('%s %s %.2f wobec mediany %.2f' % (rola, x['cw'], x['t'], med))
                if msgs:
                    flags += len(msgs); print('   %-12s %s' % (g, ' · '.join(msgs[:6])))
        sym = [g for g in gl if any(F.glyph(ch) == g for ch in SYM)]
        if 'symetria' in tests:
            print('== symetria (pole różnicy z lustrem, % pola znaku; próg 1,5%)')
            for g in sym:
                v = mirror_xor(F, g)
                if v is not None and v > 1.5:
                    flags += 1; print('   %-12s %.1f%%' % (g, v))
        if 'wezly' in tests:
            print('== wezly (węzły bez lustrzanego odpowiednika, próg 2 j.)')
            for g in sym:
                bad = mirror_nodes(F, g)
                if bad:
                    flags += 1; print('   %-12s %d: %s' % (g, len(bad), ' '.join('(%d,%d)±%s' % b for b in bad[:6])))
    print('RAZEM wskazań: %d' % flags)
    sys.exit(1 if flags else 0)


if __name__ == '__main__':
    main()
