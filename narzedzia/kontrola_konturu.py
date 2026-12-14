"""Kontrola jakości konturu jednego fontu (bez wzorca): python3 kontrola_konturu.py FONT [--glify ...] [--tylko ...] [--obrys]

Testy (nazwy do --tylko):
  ekstrema      krzywa przechodzi przez punkt skrajny (poziomy albo pionowy) bez węzła
  zalamania     węzeł gładki (uchwyty prawie w linii) z załamaniem 0,5–8°: „łokieć” w łuku
  krzywizna     skok krzywizny w węźle gładkim między dwoma łukami (harmonizacja): promienie po obu stronach różnią się ponad 3 razy
  uchwyty       uchwyty skrzyżowane albo wychodzące poza przecięcie stycznych; uchwyt zwinięty przy krzywej
  prawie        odcinek prawie pionowy albo prawie poziomy (odchyłka 0,5–2 j.): przypadkowy skos
  mikro         odcinki krótsze niż 4 j. i zbędne węzły na prostej
  wezly         łuk z więcej niż 3 węzłami między punktami skrajnymi (z --obrys: kontur obrysowany, 2–3 węzły na łuk)
  calkowite     współrzędne niecałkowite
  kierunek      kontury zewnętrzne i wewnętrzne w przeciwnych kierunkach; kierunek zgodny z formatem pliku
  nakladki      nakładki i samoprzecięcia (wymaga skia-pathops)
  ots           walidacja pliku przez OTS (wymaga opentype-sanitizer), tylko OTF/TTF/WOFF

Wskazanie to miejsce do obejrzenia z węzłami (arkusze.py --wezly), nie wyrok. Kod wyjścia 1, gdy są wskazania."""
import sys, math, argparse, os
from twlib import Font, seg_list, sarea, flatten, cubic_pt, curvature, angle_between, parse_glyphs

TESTS = ['ekstrema', 'zalamania', 'krzywizna', 'uchwyty', 'prawie', 'mikro', 'wezly', 'calkowite', 'kierunek', 'nakladki', 'ots']


def extreme_ts(P, margin=0.04):
    ts = []
    for k in (0, 1):
        a = -P[0][k] + 3 * P[1][k] - 3 * P[2][k] + P[3][k]
        b = 2 * (P[0][k] - 2 * P[1][k] + P[2][k])
        c = P[1][k] - P[0][k]
        if abs(a) < 1e-9:
            r = [-c / b] if abs(b) > 1e-9 else []
        else:
            d = b * b - 4 * a * c
            r = [] if d < 0 else [(-b + math.sqrt(d)) / (2 * a), (-b - math.sqrt(d)) / (2 * a)]
        ts += [(t, k) for t in r if margin < t < 1 - margin]
    return ts


def seg_cross(a, b, c, d):
    o = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return o(a, b, c) * o(a, b, d) < 0 and o(c, d, a) * o(c, d, b) < 0


def tangent_cross(P):
    """Przecięcie stycznych krzywej (punkt K); None, gdy styczne równoległe."""
    a, b = P[0], P[3]
    ta, tb = (P[1][0] - a[0], P[1][1] - a[1]), (P[2][0] - b[0], P[2][1] - b[1])
    den = ta[0] * tb[1] - ta[1] * tb[0]
    if abs(den) < 1e-9:
        return None
    t = ((b[0] - a[0]) * tb[1] - (b[1] - a[1]) * tb[0]) / den
    return (a[0] + ta[0] * t, a[1] + ta[1] * t)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('font'); ap.add_argument('--glify', default=''); ap.add_argument('--tylko', default='')
    ap.add_argument('--obrys', action='store_true', help='kontur obrysowany ze wzoru: ostrzej pilnuj liczby węzłów')
    ap.add_argument('--limit', type=int, default=30)
    a = ap.parse_args()
    F = Font(a.font)
    tests = a.tylko.split(',') if a.tylko else TESTS
    res = {t: [] for t in TESTS}
    cff = F.tt is not None and ('CFF ' in F.tt or 'CFF2' in F.tt)
    for g in parse_glyphs(F, a.glify):
        cs = F.contours(g)
        if not cs:
            continue
        L = F.label(g)
        for ci, c in enumerate(cs):
            S = seg_list(c)
            n = len(S)
            for si, (op, P) in enumerate(S):
                ln = math.dist(P[0], P[-1])
                if any(abs(v - round(v)) > 1e-6 for p in P for v in p):
                    res['calkowite'].append((0, L, 'c%d s%d' % (ci, si)))
                if op == 'L':
                    dx, dy = abs(P[1][0] - P[0][0]), abs(P[1][1] - P[0][1])
                    if ln > 30 and (0.5 <= dx <= 2 or 0.5 <= dy <= 2) and min(dx, dy) <= 2:
                        res['prawie'].append((min(dx, dy), L, 'c%d s%d prawie %s (odchyłka %.1f j.)' % (ci, si, 'pion' if dx <= 2 else 'poziom', min(dx, dy))))
                else:
                    for t, k in extreme_ts(P):
                        q = cubic_pt(*P, t)
                        over = max(q[k] - max(P[0][k], P[3][k]), min(P[0][k], P[3][k]) - q[k])   # wybrzuszenie poza węzły
                        if over > 1.0 and min(math.dist(q, P[0]), math.dist(q, P[3])) > 8:
                            res['ekstrema'].append((over, L, 'c%d s%d krzywa wychodzi %.1f j. poza węzły: brak punktu skrajnego %s (%d, %d)' % (ci, si, over, 'x' if k == 0 else 'y', q[0], q[1])))
                            break
                    if seg_cross(P[0], P[1], P[2], P[3]):
                        res['uchwyty'].append((2, L, 'c%d s%d uchwyty skrzyżowane' % (ci, si)))
                    else:
                        K = tangent_cross(P)
                        if K and (math.dist(P[0], P[1]) > math.dist(P[0], K) * 1.02 + 2 or math.dist(P[3], P[2]) > math.dist(P[3], K) * 1.02 + 2):
                            res['uchwyty'].append((1, L, 'c%d s%d uchwyt poza przecięciem stycznych' % (ci, si)))
                    if ln > 20 and (math.dist(P[0], P[1]) < 0.5 or math.dist(P[3], P[2]) < 0.5):
                        res['uchwyty'].append((0, L, 'c%d s%d uchwyt zwinięty' % (ci, si)))
                if 0 < ln < 4:
                    res['mikro'].append((0, L, 'c%d s%d odcinek %.1f j.' % (ci, si, ln)))
            # węzły: gładkość, krzywizna, zbędne węzły na prostej
            for si in range(n):
                (o1, P1), (o2, P2) = S[si], S[(si + 1) % n]
                tin = (P1[-1][0] - P1[-2][0], P1[-1][1] - P1[-2][1])
                tout = (P2[1][0] - P2[0][0], P2[1][1] - P2[0][1])
                if math.hypot(*tin) < 0.5 or math.hypot(*tout) < 0.5:
                    continue
                k = abs(angle_between(tin, tout))
                node = 'c%d n%d (%d, %d)' % (ci, (si + 1) % n, P2[0][0], P2[0][1])
                if o1 == o2 == 'L' and k < 0.5:
                    res['mikro'].append((0, L, node + ' zbędny węzeł na prostej'))
                elif 'C' in (o1, o2) and 0.5 < k < 8:
                    res['zalamania'].append((k, L, node + ' załamanie %.1f°' % k))
                elif o1 == o2 == 'C' and k <= 0.5:
                    k1, k2 = abs(curvature(P1, 1.0)), abs(curvature(P2, 0.0))
                    if min(k1, k2) > 1 / (0.6 * F.upm) and max(k1, k2) / min(k1, k2) > 3.0 and min(math.dist(P1[0], P1[3]), math.dist(P2[0], P2[3])) > 40:
                        res['krzywizna'].append((max(k1, k2) / min(k1, k2), L, node + ' skok krzywizny x%.1f' % (max(k1, k2) / min(k1, k2))))
            # liczba węzłów na łuk: ciąg krzywych bez punktu skrajnego w środku
            run = 0
            lim = 2 if a.obrys else 3
            for op, P in S + S[:1]:
                if op == 'C':
                    run += 1
                    tin = (P[3][0] - P[2][0], P[3][1] - P[2][1])
                    if abs(tin[0]) < 0.5 or abs(tin[1]) < 0.5:     # kończy się w punkcie skrajnym
                        if run > lim:
                            res['wezly'].append((run, L, 'c%d łuk z %d krzywych między punktami skrajnymi' % (ci, run)))
                        run = 0
                else:
                    run = 0
        if 'kierunek' in tests and len(cs) > 1:
            ar = [sarea(c) for c in cs]
            outer = max(range(len(cs)), key=lambda i: abs(ar[i]))
            want = (-1 if cff else 1)                          # CFF: zewnętrzny przeciwnie do zegara; TrueType: zgodnie
            if F.tt is not None and ar[outer] * want > 0:
                res['kierunek'].append((0, L, 'kontur zewnętrzny w kierunku niezgodnym z formatem %s' % ('CFF' if cff else 'TrueType')))
        if 'nakladki' in tests:
            try:
                import pathops
                pth = pathops.Path(); pen = pth.getPen()
                for c in cs:
                    pen.moveTo(c['start'])
                    for op, pts in c['segs']:
                        (pen.lineTo if op == 'L' else pen.curveTo)(*pts)
                    pen.closePath()
                raw = abs(sum(sarea(c) for c in cs))
                pth.simplify(fix_winding=True)
                if abs(abs(pth.area) - raw) > 0.004 * raw + 30:
                    res['nakladki'].append((0, L, 'pole %d, po usunięciu nakładek %d' % (raw, abs(pth.area))))
            except ImportError:
                if 'nakladki' in tests:
                    tests.remove('nakladki'); print('nakladki: brak skia-pathops — test pominięty')
    if 'ots' in tests and F.tt is not None:
        try:
            import ots
            r = ots.sanitize(a.font, os.devnull, capture_output=True)
            if r.returncode != 0:
                res['ots'].append((0, '-', (r.stderr or r.stdout or b'').decode().strip()[:500]))
        except ImportError:
            print('ots: brak opentype-sanitizer (pip install opentype-sanitizer) — test pominięty')
    total = 0
    print('font: %s (%s)' % (F.name, 'CFF' if cff else ('UFO' if F.ufo is not None else 'TrueType')))
    for t in tests:
        Lst = sorted(res[t], key=lambda x: -x[0])
        total += len(Lst)
        print('\n== %s: %d' % (t, len(Lst)))
        for _, g, msg in Lst[:a.limit]:
            print('   %-10s %s' % (g, msg))
        if len(Lst) > a.limit:
            print('   … i %d więcej' % (len(Lst) - a.limit))
    print('\nRAZEM wskazań: %d' % total)
    sys.exit(1 if total else 0)


if __name__ == '__main__':
    main()
