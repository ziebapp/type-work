"""Kontrola odmiany pochodnej wobec odmiany wyjściowej, znak po znaku (pomiary z SKILL.md, „Kontrole pomiarowe”).

  python3 kontrola_odmiany.py WYJSCIOWA.otf ODMIANA.otf [--glify "aęQ" | "a,b,uni0105"] [--tylko wysokosci,zlozone]
                              [--potega 0.3] [--tol-wys 3] [--tol-grub 0.18]

Odmiana pochodna (cieńsza, grubsza, pochylona, poprawiona) ma tę samą strukturę punktów co wyjściowa — wtedy
segmenty da się porównać jeden do jednego. Znaki o innej strukturze są wypisane i pominięte w testach segmentowych.

Testy (nazwy do --tylko):
  struktura       liczba konturów i rodzaj segmentów jak w wyjściowej
  kierunek        kierunek konturów jak w wyjściowej
  wysokosci       najwyższy i najniższy punkt znaku jak w wyjściowej (kropki na linii, nawiasy, wydłużenia)
  zlozone         znak złożony (ogonek, cedylla, przekreślenie, ogon Q) jest punkt w punkt literą podstawową
  grubosc         grubość kreski w środku każdego segmentu wobec oczekiwanej (reguła odmiany: --potega)
  proste          piony i poziomy zostały pionami i poziomami; skosy obrócone wyraźniej niż w reszcie znaku
  wspolliniowosc  krawędzie kreski przeciętej inną kreską leżą dalej na jednej prostej
  uchwyty         uchwyt krzywej wyraźnie krótszy niż w wyjściowej (łuk wygląda na złamany)
  zalamania       węzeł gładki w wyjściowej ma załamanie w odmianie
  przegiecia      krzywa ma przegięcie, którego nie ma w wyjściowej
  zwiniete        odcinek zwinięty do punktu
  nakladki        nowe nakładki i samoprzecięcia konturu (wymaga skia-pathops)

Wskazanie to miejsce do obejrzenia z węzłami, nie wyrok. Kod wyjścia 1, gdy są wskazania."""
import sys, math, argparse
import numpy as np
from twlib import Font, seg_list, structure, sarea, bounds, flatten, cubic_pt, cubic_d, Geo, spans_at, unit, angle_between, parse_glyphs

TESTS = ['struktura', 'kierunek', 'wysokosci', 'zlozone', 'grubosc', 'proste', 'wspolliniowosc', 'uchwyty',
         'zalamania', 'przegiecia', 'zwiniete', 'nakladki']


def stem(font):
    """Grubość pnia minuskuły (n, l, i) albo wersalika (H, I) — najczęstsza szerokość czerni w połowie wysokości."""
    for ch in 'nlHiI':
        g = font.glyph(ch)
        cs = font.contours(g) if g else []
        if not cs:
            continue
        b = bounds(cs)
        sp = spans_at(cs, b[1] + (b[3] - b[1]) * (0.35 if ch == 'n' else 0.5))
        if sp:
            return min(e - s for s, e in sp)
    return None


def hstroke(font):
    """Grubość kreski poziomej: poprzeczka H (albo góra o) — najmniejszy pionowy odcinek czerni w środku znaku."""
    for ch in 'Hoe':
        g = font.glyph(ch)
        cs = font.contours(g) if g else []
        if not cs:
            continue
        b = bounds(cs)
        sp = spans_at(cs, (b[0] + b[2]) / 2, horizontal=False)
        if sp:
            return min(e - s for s, e in sp)
    return None


def inflections(P):
    k = []
    for i in range(1, 20):
        t = i / 20
        d = cubic_d(*P, t)
        from twlib import cubic_dd
        dd = cubic_dd(*P, t)
        k.append(d[0] * dd[1] - d[1] * dd[0])
    big = max(abs(v) for v in k) or 1
    s = [np.sign(v) for v in k if abs(v) > 0.02 * big]
    return sum(1 for a, b in zip(s, s[1:]) if a != b)


def dline(p, a, b):
    d = (b[0] - a[0], b[1] - a[1])
    L = math.hypot(*d) or 1
    return ((p[0] - a[0]) * d[1] - (p[1] - a[1]) * d[0]) / L


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('wyjsciowa'); ap.add_argument('odmiana')
    ap.add_argument('--glify', default='')
    ap.add_argument('--tylko', default='')
    ap.add_argument('--potega', type=float, default=None,
                    help='reguła grubości dla elementów cieńszych od pnia: 1 = proporcjonalnie; domyślnie 0,3 w odmianie cieńszej, 1 w grubszej')
    ap.add_argument('--tol-wys', type=float, default=3.0)
    ap.add_argument('--tol-grub', type=float, default=0.18, help='dopuszczalna odchyłka grubości (ułamek)')
    ap.add_argument('--limit', type=int, default=40, help='ile wskazań wypisać na test')
    a = ap.parse_args()
    R, V = Font(a.wyjsciowa), Font(a.odmiana)
    tests = a.tylko.split(',') if a.tylko else TESTS
    names = [g for g in parse_glyphs(R, a.glify) if g in V.gs and R.contours(g)]
    res = {t: [] for t in TESTS}
    ok_struct = []
    for g in names:
        r, v = R.contours(g), V.contours(g)
        if structure(r) != structure(v):
            res['struktura'].append((0, g, 'kontury %d -> %d, segmenty %d -> %d' % (len(r), len(v), sum(len(c['segs']) for c in r), sum(len(c['segs']) for c in v))))
        else:
            ok_struct.append(g)
        br, bv = bounds(r), bounds(v)
        dlo, dhi = bv[1] - br[1], bv[3] - br[3]
        if max(abs(dlo), abs(dhi)) > a.tol_wys:
            res['wysokosci'].append((max(abs(dlo), abs(dhi)), g, 'dół %d -> %d, góra %d -> %d' % (br[1], bv[1], br[3], bv[3])))

    Sr, Sv = stem(R), stem(V)
    Hr, Hv = hstroke(R), hstroke(V)
    Hr, Hv = (Hr, Hv) if (Hr and Hv) else (Sr, Sv)
    p = a.potega if a.potega is not None else (0.3 if (Sr and Sv and Sv < Sr) else 1.0)
    if 'grubosc' in tests:
        print('pień: wyjściowa %s, odmiana %s; kreska pozioma: %s -> %s; elementy cieńsze od kreski nominalnej: potęga %.2f' % (
            round(Sr) if Sr else '?', round(Sv) if Sv else '?', round(Hr) if Hr else '?', round(Hv) if Hv else '?', p))

    for g in ok_struct:
        r, v = R.contours(g), V.contours(g)
        if 'kierunek' in tests and any(sarea(x) * sarea(y) < 0 for x, y in zip(r, v)):
            res['kierunek'].append((0, g, 'odwrócony kierunek konturu'))
        Sr_ = [seg_list(c) for c in r]
        Sv_ = [seg_list(c) for c in v]
        rot = []
        for ci, (cr, cv) in enumerate(zip(Sr_, Sv_)):
            for si, ((op, P), (_, Q)) in enumerate(zip(cr, cv)):
                if math.dist(Q[0], Q[-1]) < 0.5 and math.dist(P[0], P[-1]) >= 0.5:
                    res['zwiniete'].append((0, g, 'c%d s%d' % (ci, si)))
                if op == 'L' and math.dist(*P) > 20 and math.dist(*Q) > 5:
                    ang = angle_between((P[1][0] - P[0][0], P[1][1] - P[0][1]), (Q[1][0] - Q[0][0], Q[1][1] - Q[0][1]))
                    dx, dy = abs(P[1][0] - P[0][0]), abs(P[1][1] - P[0][1])
                    if (dx < 0.5 or dy < 0.5) and abs(ang) > 0.5:
                        res['proste'].append((abs(ang), g, 'c%d s%d %s przestał być %s (%.1f°)' % (ci, si, 'pion' if dx < 0.5 else 'poziom', 'pionem' if dx < 0.5 else 'poziomem', ang)))
                    elif dx >= 0.5 and dy >= 0.5:
                        rot.append((abs(ang), ci, si, ang))
                if op == 'C':
                    cbd, cvd = math.dist(P[0], P[3]), math.dist(Q[0], Q[3])
                    if cbd >= 80 and cvd >= 40:
                        for e, (i0, i1) in enumerate(((0, 1), (3, 2))):
                            rb, rv = math.dist(P[i0], P[i1]) / cbd, math.dist(Q[i0], Q[i1]) / cvd
                            if rb > 0.2 and rv < 0.70 * rb:
                                res['uchwyty'].append((rb / rv, g, 'c%d s%d %s: uchwyt/cięciwa %.2f -> %.2f' % (ci, si, 'początek' if e == 0 else 'koniec', rb, rv)))
                    if inflections(Q) > inflections(P):
                        res['przegiecia'].append((0, g, 'c%d s%d' % (ci, si)))
            # węzły gładkie
            n = len(cr)
            for si in range(n):
                (op1, P1), (op2, P2) = cr[si], cr[(si + 1) % n]
                (_, Q1), (_, Q2) = cv[si], cv[(si + 1) % n]
                tin = (P1[-1][0] - P1[-2][0], P1[-1][1] - P1[-2][1])
                tout = (P2[1][0] - P2[0][0], P2[1][1] - P2[0][1])
                if math.hypot(*tin) < 1 or math.hypot(*tout) < 1 or 'C' not in (op1, op2):
                    continue
                if abs(angle_between(tin, tout)) < 1.0:
                    qin = (Q1[-1][0] - Q1[-2][0], Q1[-1][1] - Q1[-2][1])
                    qout = (Q2[1][0] - Q2[0][0], Q2[1][1] - Q2[0][1])
                    if math.hypot(*qin) > 0.5 and math.hypot(*qout) > 0.5:
                        k = abs(angle_between(qin, qout))
                        if k > 2.0:
                            res['zalamania'].append((k, g, 'węzeł c%d n%d: załamanie %.1f°' % (ci, (si + 1) % n, k)))
        if rot:
            med = float(np.median([x[0] for x in rot]))
            for x, ci, si, ang in rot:
                if x > max(3.0, 2.5 * med):
                    res['proste'].append((x, g, 'c%d s%d skos obrócony o %.1f° (mediana znaku %.1f°)' % (ci, si, ang, med)))
        # współliniowość
        if 'wspolliniowosc' in tests:
            segs = [(ci, si, P) for ci, c in enumerate(Sr_) for si, (op, P) in enumerate(c) if op == 'L' and math.dist(*P) > 25]
            worst, w = 0, None
            for i in range(len(segs)):
                for j in range(i + 1, len(segs)):
                    A, B = segs[i][2], segs[j][2]
                    if max(abs(dline(B[0], *A)), abs(dline(B[1], *A))) > 1.5:
                        continue
                    da, db = (A[1][0] - A[0][0], A[1][1] - A[0][1]), (B[1][0] - B[0][0], B[1][1] - B[0][1])
                    if abs(da[0] * db[1] - da[1] * db[0]) / (math.hypot(*da) * math.hypot(*db)) > 0.01:
                        continue
                    if abs(da[0]) < 2 or abs(da[1]) < 2:
                        continue
                    la, lb = Sv_[segs[i][0]][segs[i][1]][1], Sv_[segs[j][0]][segs[j][1]][1]
                    lo, sh = (la, lb) if math.dist(*la) >= math.dist(*lb) else (lb, la)
                    dev = max(abs(dline(sh[0], *lo)), abs(dline(sh[1], *lo)))
                    if dev > worst:
                        worst, w = dev, (segs[i][:2], segs[j][:2])
            if worst > 1.5:
                res['wspolliniowosc'].append((worst, g, 'odcinki %s i %s rozjechane o %.1f j.' % (w[0], w[1], worst)))
        # grubość
        if 'grubosc' in tests and Sr and Sv:
            Gr, Gv = Geo(r), Geo(v)
            bad = []
            for ci, (cr, cv) in enumerate(zip(Sr_, Sv_)):
                for si, ((op, P), (_, Q)) in enumerate(zip(cr, cv)):
                    if math.dist(P[0], P[-1]) < 30:
                        continue
                    rs = []
                    for t in (.3, .5, .7):
                        if op == 'C':
                            pr, tr, pv, tv = cubic_pt(*P, t), cubic_d(*P, t), cubic_pt(*Q, t), cubic_d(*Q, t)
                        else:
                            pr = (P[0][0] + (P[1][0] - P[0][0]) * t, P[0][1] + (P[1][1] - P[0][1]) * t)
                            pv = (Q[0][0] + (Q[1][0] - Q[0][0]) * t, Q[0][1] + (Q[1][1] - Q[0][1]) * t)
                            tr, tv = (P[1][0] - P[0][0], P[1][1] - P[0][1]), (Q[1][0] - Q[0][0], Q[1][1] - Q[0][1])
                        a_, b_ = Gr.thick(pr, unit(tr), 25), Gv.thick(pv, unit(tv), 25)
                        if not a_ or not b_ or a_ > 1.5 * Sr:      # promień wzdłuż kreski albo przez złącze — to nie grubość
                            continue
                        poz = abs(tr[0]) > abs(tr[1])               # brzeg poziomy = kreska pozioma: osobny mnożnik
                        n0, n1 = (Hr, Hv) if poz else (Sr, Sv)
                        x = a_ / n0
                        exp = n1 * (x ** p if x < 1 else x)
                        if b_ > 1.5 * max(exp, Sv):                # w odmianie promień wszedł w złącze
                            continue
                        rs.append((b_ / exp - 1, a_, b_, exp))
                    if len(rs) >= 2:
                        rs.sort()
                        dev, a_, b_, exp = rs[len(rs) // 2]           # mediana z trzech miejsc segmentu
                        same = all(r_[0] > a.tol_grub for r_ in rs) or all(r_[0] < -a.tol_grub for r_ in rs)
                        if same and abs(b_ - exp) > 6:
                            bad.append((abs(dev), ci, si, a_, b_, exp))
            if bad:
                bad.sort(reverse=True)
                x = bad[0]
                res['grubosc'].append((x[0], g, '%d segm.; najgorszy c%d s%d: %d -> %d, oczekiwane %d' % (len(bad), x[1], x[2], x[3], x[4], x[5])))

    # znaki złożone
    if 'zlozone' in tests:
        key = {g: {(op, tuple((round(q[0], 2), round(q[1], 2)) for q in P)): (ci, si)
                   for ci, c in enumerate(R.contours(g)) for si, (op, P) in enumerate(seg_list(c))} for g in ok_struct}
        for g in ok_struct:
            for b in ok_struct:
                if g == b or len(key[b]) > len(key[g]):
                    continue
                common = [k for k in key[b] if k in key[g]]
                if len(common) < 3 or len(common) < 0.4 * len(key[b]) or len(common) == len(key[g]):
                    continue
                Vg = [seg_list(c) for c in V.contours(g)]
                Vb = [seg_list(c) for c in V.contours(b)]
                worst = 0.0
                for k in common:
                    (ci, si), (cj, sj) = key[g][k], key[b][k]
                    worst = max(worst, max(math.dist(p_, q_) for p_, q_ in zip(Vg[ci][si][1], Vb[cj][sj][1])))
                if worst > 1.0:
                    res['zlozone'].append((worst, g, 'wspólne segmenty z „%s” rozjechane o %.1f j.' % (R.label(b), worst)))

    if 'nakladki' in tests:
        try:
            import pathops
            from fontTools.pens.basePen import BasePen

            def area_after(cs):
                pth = pathops.Path(); pen = pth.getPen()
                for c in cs:
                    pen.moveTo(c['start'])
                    for op, pts in c['segs']:
                        (pen.lineTo if op == 'L' else pen.curveTo)(*pts)
                    pen.closePath()
                raw = abs(sum(sarea(c) for c in cs))
                pth.simplify(fix_winding=True)
                return raw, abs(pth.area)
            for g in ok_struct:
                rr, pr_ = area_after(R.contours(g)); rv, pv_ = area_after(V.contours(g))
                if abs(pv_ - rv) > 0.004 * rv + 30 and not abs(pr_ - rr) > 0.004 * rr + 30:
                    res['nakladki'].append((abs(pv_ - rv), g, 'pole %d, po usunięciu nakładek %d' % (rv, pv_)))
        except ImportError:
            print('nakladki: brak skia-pathops (pip install skia-pathops) — test pominięty')

    total = 0
    print('wyjściowa: %s   odmiana: %s   znaków: %d (zgodna struktura: %d)' % (R.name, V.name, len(names), len(ok_struct)))
    for t in tests:
        L = sorted(res.get(t, []), key=lambda x: -x[0])
        total += len(L)
        print('\n== %s: %d' % (t, len(L)))
        for _, g, msg in L[:a.limit]:
            print('   %-12s %s' % (R.label(g), msg))
        if len(L) > a.limit:
            print('   … i %d więcej' % (len(L) - a.limit))
    print('\nRAZEM wskazań: %d — każde obejrzyj z węzłami (arkusze.py --wezly) przed odrzuceniem.' % total)
    sys.exit(1 if total else 0)


if __name__ == '__main__':
    main()
