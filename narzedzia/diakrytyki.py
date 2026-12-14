"""Weryfikacja znaków diakrytycznych w gotowym foncie: python3 diakrytyki.py FONT.otf [--jezyki pl,cs,...] [--wszystko]

Mierzy z konturów: kierunek i kąt akcentów, położenie względem litery, odstęp od litery, czy znak jest przyłączony
czy osobny, w którą stronę otwiera się ogonek i cedylla, formę karonu przy d t l L, kropki i/İ/ı, pokrycie znaków
dla języków. Wypisuje pomiary i uwagi; uwaga to wskazanie do obejrzenia, nie wyrok — reguły i zakresy: diakrytyka.md.
Wymaga fontTools."""
import sys, math, unicodedata
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.basePen import decomposeQuadraticSegment

LANG = {
    'pl': ('polski', 'ąćęłńóśźżĄĆĘŁŃÓŚŹŻ'),
    'cs': ('czeski', 'áčďéěíňóřšťúůýžÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ'),
    'sk': ('słowacki', 'áäčďéíĺľňóôŕšťúýžÁÄČĎÉÍĹĽŇÓÔŔŠŤÚÝŽ'),
    'hu': ('węgierski', 'áéíóöőúüűÁÉÍÓÖŐÚÜŰ'),
    'ro': ('rumuński', 'ăâîșțĂÂÎȘȚ'),
    'tr': ('turecki', 'çğıİöşüÇĞÖŞÜ'),
    'de': ('niemiecki', 'äöüßÄÖÜẞ'),
    'fr': ('francuski', 'àâæçéèêëîïôœùûüÿÀÂÆÇÉÈÊËÎÏÔŒÙÛÜŸ'),
    'es': ('hiszpański', 'áéíñóúü¡¿ÁÉÍÑÓÚÜ'),
    'pt': ('portugalski', 'áâãàçéêíóôõúÁÂÃÀÇÉÊÍÓÔÕÚ'),
    'ca': ('kataloński', 'àçèéíïŀòóúüÀÇÈÉÍÏĿÒÓÚÜ'),
    'it': ('włoski', 'àèéìòùÀÈÉÌÒÙ'),
    'nl': ('niderlandzki', 'áéëíĳóöúüÁÉËÍĲÓÖÚÜ'),
    'da': ('duński i norweski', 'æøåÆØÅ'),
    'sv': ('szwedzki i fiński', 'åäöÅÄÖ'),
    'is': ('islandzki', 'áðéíóúýþæöÁÐÉÍÓÚÝÞÆÖ'),
    'lt': ('litewski', 'ąčęėįšųūžĄČĘĖĮŠŲŪŽ'),
    'lv': ('łotewski', 'āčēģīķļņšūžĀČĒĢĪĶĻŅŠŪŽ'),
    'et': ('estoński', 'äöõüšžÄÖÕÜŠŽ'),
    'hr': ('chorwacki, bośniacki, serbski łaciński', 'čćđšžČĆĐŠŽ'),
    'sl': ('słoweński', 'čšžČŠŽ'),
    'mt': ('maltański', 'ċġħżĊĠĦŻ'),
    'eo': ('esperanto', 'ĉĝĥĵŝŭĈĜĤĴŜŬ'),
    'cy': ('walijski', 'âêîôûŵŷÂÊÎÔÛŴŶ'),
}
ABOVE = {0x0300: 'grawis', 0x0301: 'akut', 0x0302: 'cyrkumfleks', 0x0303: 'tylda', 0x0304: 'makron', 0x0306: 'brewis',
         0x0307: 'kropka', 0x0308: 'diereza', 0x030A: 'kółko', 0x030B: 'podwójny akut', 0x030C: 'karon'}
BELOW = {0x0327: 'cedylla', 0x0328: 'ogonek', 0x0326: 'przecinek pod'}
COMMA_BELOW = set('șțȘȚģķļņŗĢĶĻŅŖ')          # mają mieć przecinek pod literą (osobny), nie cedyllę
VERT_CARON = set('ďťľĽ')                     # karon w formie pionowej, przy literze


def contours(gs, name):
    pen = DecomposingRecordingPen(gs); gs[name].draw(pen)
    out, cur, p0 = [], None, None
    def cubic(a, b, c, d, n=12):
        return [((1-t)**3*a[0]+3*(1-t)**2*t*b[0]+3*(1-t)*t*t*c[0]+t**3*d[0], (1-t)**3*a[1]+3*(1-t)**2*t*b[1]+3*(1-t)*t*t*c[1]+t**3*d[1]) for t in [i/n for i in range(1, n+1)]]
    def quad(a, b, c, n=8):
        return [((1-t)**2*a[0]+2*(1-t)*t*b[0]+t*t*c[0], (1-t)**2*a[1]+2*(1-t)*t*b[1]+t*t*c[1]) for t in [i/n for i in range(1, n+1)]]
    for op, args in pen.value:
        if op == 'moveTo': cur = [args[0]]; p0 = args[0]
        elif op == 'lineTo': cur.append(args[0]); p0 = args[0]
        elif op == 'curveTo': cur += cubic(p0, *args); p0 = args[-1]
        elif op == 'qCurveTo':
            pts = list(args)
            if pts[-1] is None:                       # kontur bez punktu na krzywej
                pts[-1] = ((pts[0][0] + pts[-2][0]) / 2, (pts[0][1] + pts[-2][1]) / 2); p0 = pts[-1]; cur = [p0]
            for c1, p1 in decomposeQuadraticSegment(pts): cur += quad(p0, c1, p1); p0 = p1
        elif op in ('closePath', 'endPath'):
            if cur and len(cur) > 2: out.append(cur)
            cur = None
    return out


def bbox(pts):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


def area(c):
    return abs(sum(c[i][0] * c[(i+1) % len(c)][1] - c[(i+1) % len(c)][0] * c[i][1] for i in range(len(c)))) / 2


def axis(c):
    """Kąt osi kreski akcentu względem poziomu, w stopniach, ze znakiem: + gdy górny koniec leży na prawo od dolnego.
    Oś łączy środki atramentu na 20% i 80% wysokości konturu (dla równoległoboku to oś kreski, nie przekątna)."""
    b = bbox(c); h = b[3] - b[1]
    def mid(y):
        w, xs = width_at(c, y)
        return (xs[0] + xs[-1]) / 2 if xs else None
    x1, x2 = mid(b[1] + 0.2 * h), mid(b[1] + 0.8 * h)
    if x1 is None or x2 is None or h == 0: return 0.0
    ang = math.degrees(math.atan2(0.6 * h, x2 - x1))        # 0..180, 90 = pion
    return ang if ang <= 90 else ang - 180                   # + w prawo do góry, - w lewo do góry


def inside(c, p):
    x, y = p; n = 0
    for i in range(len(c)):
        a, b = c[i], c[(i+1) % len(c)]
        if (a[1] <= y < b[1]) or (b[1] <= y < a[1]):
            if a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1]) > x: n += 1
    return n % 2 == 1


def width_at(c, y):
    """Suma szerokości atramentu konturu c na wysokości y."""
    xs = []
    for i in range(len(c)):
        a, b = c[i], c[(i+1) % len(c)]
        if (a[1] <= y < b[1]) or (b[1] <= y < a[1]):
            xs.append(a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1]))
    xs.sort()
    return sum(xs[i+1] - xs[i] for i in range(0, len(xs) - 1, 2)), xs


def main():
    args = sys.argv[1:]
    if not args or args[0] in ('-h', '--help'): print(__doc__); return
    path = args[0]; langs = None; verbose = '--wszystko' in args
    if '--jezyki' in args: langs = args[args.index('--jezyki') + 1].split(',')
    font = TTFont(path, fontNumber=0); gs = font.getGlyphSet(); cmap = font.getBestCmap()
    upm = font['head'].unitsPerEm; k = 1000.0 / upm
    win = font['OS/2'].usWinAscent if 'OS/2' in font else None
    notes, rows = [], []
    def note(ch, msg): notes.append('  %s  U+%04X  %s' % (ch, ord(ch), msg))
    G = lambda ch: contours(gs, cmap[ord(ch)]) if ord(ch) in cmap else None

    # grubość pnia z „l” lub „I” (do progów względnych)
    stem = None
    for ch in 'lI':
        c = G(ch)
        if c:
            b = bbox(c[0]); w, _ = width_at(c[0], (b[1] + b[3]) / 2); stem = w * k; break
    stem = stem or 80.0

    acute = {}
    chars = sorted({c for code, (nm, s) in LANG.items() if (langs is None or code in langs) for c in s})
    missing = {}
    for code, (nm, s) in LANG.items():
        if langs is not None and code not in langs: continue
        m = [c for c in s if ord(c) not in cmap]
        if m: missing[nm] = ''.join(m)
    for ch in chars:
        if ord(ch) not in cmap: continue
        dec = unicodedata.decomposition(ch).split()
        if len(dec) != 2 or dec[0].startswith('<'): continue
        base, mark = chr(int(dec[0], 16)), int(dec[1], 16)
        cb, cc = G(base), G(ch)
        if not cb or not cc: continue
        bb = bbox([p for c in cb for p in c]); bw = bb[2] - bb[0]
        # osadzenie litery podstawowej w znaku złożonym: przesunięcie w poziomie z najlepiej pasującego konturu
        dx = 0.0
        big = max(cb, key=area); bbig = bbox(big)
        cand = [c for c in cc if abs((bbox(c)[3] - bbox(c)[1]) - (bbig[3] - bbig[1])) < 0.12 * (bbig[3] - bbig[1]) + 8 / k]
        if cand: dx = bbox(min(cand, key=lambda c: abs(area(c) - area(big))))[0] - bbig[0]
        cx = (bb[0] + bb[2]) / 2 + dx
        if mark in ABOVE:
            top = bb[3]
            if base in 'ij': top = max(bbox(c)[3] for c in G('ı')) if G('ı') else bb[1] + 0.72 * (bb[3] - bb[1])
            if ch in VERT_CARON:
                # kontury znaku, których nie ma w literze podstawowej, leżące w górnej połowie
                def same(c, o):
                    a_, b_ = bbox(c), bbox(o)
                    return abs(a_[0] - dx - b_[0]) < 3 and abs(a_[1] - b_[1]) < 3 and abs(a_[2] - dx - b_[2]) < 3 and abs(a_[3] - b_[3]) < 3
                mk = [c for c in cc if not any(same(c, o) for o in cb) and bbox(c)[1] > bb[1] + 0.45 * (bb[3] - bb[1]) and area(c) < 0.5 * area(big)]
                if not mk:
                    note(ch, 'nie znaleziono karonu: brak osobnego konturu poza literą podstawową (znak bez akcentu albo akcent zlany z literą) — obejrzyj'); continue
                mb = bbox([p for c in mk for p in c]); w, h = mb[2] - mb[0], mb[3] - mb[1]
                above_center = abs((mb[0] + mb[2]) / 2 - cx) < 0.2 * bw and mb[1] > top - 5
                rows.append((ch, 'karon pionowy', 'szer. %.0f wys. %.0f' % (w * k, h * k)))
                if above_center and w > h: note(ch, 'karon w formie daszka nad literą — przy d t l L ma być pionowy znak przy literze')
                elif w > 1.1 * h: note(ch, 'karon szerszy niż wyższy (%.0f × %.0f) — forma pionowa jest wyższa niż szersza' % (w * k, h * k))
                continue
            mk = [c for c in cc if bbox(c)[1] > top - 0.06 * (bb[3] - bb[1])]
            if base in 'ij': mk = [c for c in cc if bbox(c)[1] > top - 2]
            if not mk:
                if ABOVE[mark] == 'kółko':
                    rows.append((ch, 'kółko', 'zlane z literą')); continue
                note(ch, '%s nie jest osobnym konturem nad literą — obejrzyj znak' % ABOVE[mark]); continue
            mb = bbox([p for c in mk for p in c]); mcx = (mb[0] + mb[2]) / 2
            gap = (mb[1] - top) * k; off = (mcx - cx) / bw * 100
            info = 'odstęp %.0f, środek %+.0f%% szer.' % (gap, off)
            nm = ABOVE[mark]
            if nm in ('akut', 'grawis', 'podwójny akut'):
                angs = []
                for c in mk:
                    a = axis(c); angs.append(a)
                ang = sum(angs) / len(angs)
                # grubszy koniec: szerokość w górnej i dolnej ćwiartce
                c0 = max(mk, key=area); b0 = bbox(c0)
                wt, _ = width_at(c0, b0[1] + 0.78 * (b0[3] - b0[1])); wb, _ = width_at(c0, b0[1] + 0.22 * (b0[3] - b0[1]))
                # dolny koniec akcentu względem osi litery
                low = [p for c in mk for p in c if p[1] < mb[1] + 0.2 * (mb[3] - mb[1])]
                lowx = sum(p[0] for p in low) / len(low); lowoff = (lowx - cx) / bw * 100
                info = 'kąt %+.0f°, odstęp %.0f, dolny koniec %+.0f%% szer., góra/dół %.2f' % (ang, gap, lowoff, wt / wb if wb else 0)
                want = 1 if nm in ('akut', 'podwójny akut') else -1
                if ang * want < 0: note(ch, '%s pochylony w złą stronę (kąt %+.0f°)' % (nm, ang))
                elif abs(ang) < 30: note(ch, '%s bardzo płaski (%.0f° do poziomu)' % (nm, abs(ang)))
                elif abs(ang) > 80: note(ch, '%s prawie pionowy (%.0f°) — czyta się jak apostrof' % (nm, abs(ang)))
                if wb and wt / wb < 0.85: note(ch, '%s grubszy u dołu niż u góry (%.2f) — cięższy koniec ma być na górze' % (nm, wt / wb))
                if nm == 'akut': acute[ch] = (abs(ang), lowoff)
                if nm == 'podwójny akut' and len(mk) != 2: note(ch, 'podwójny akut ma %d kontury zamiast 2' % len(mk))
            else:
                # akcent stoi w osi optycznej litery, która w znakach niesymetrycznych (D R c G L) nie jest środkiem pudełka
                lim = 9 if base in 'AHIMNOTUVWXYZaimnouvwxz' else 16
                if abs(off) > lim and base not in 'ij': note(ch, '%s przesunięty o %+.0f%% szerokości litery od środka jej pudełka' % (nm, off))
                if nm == 'diereza' and len(mk) != 2: note(ch, 'diereza ma %d kontury zamiast 2' % len(mk))
            if gap < 0.15 * stem and nm != 'kółko': note(ch, '%s za blisko litery (odstęp %.0f przy pniu %.0f)' % (nm, gap, stem))
            if win and mb[3] > win: note(ch, 'akcent wychodzi ponad obszar obcinania (%.0f > %.0f)' % (mb[3] * k, win * k))
            rows.append((ch, nm, info))
        elif mark in BELOW or ch in COMMA_BELOW:
            nm = BELOW.get(mark, 'przecinek pod')
            base_low = bb[1]
            sep = [c for c in cc if bbox(c)[3] < min(0, base_low) + 0.04 * (bb[3] - bb[1]) and area(c) < 0.5 * area(big)]
            below_pts = [p for c in cc for p in c if p[1] < base_low - 0.03 * (bb[3] - bb[1])]
            if not below_pts:
                if ch == 'ģ':
                    up = [c for c in cc if bbox(c)[1] > bb[1] + 0.6 * (bb[3] - bb[1]) and area(c) < 0.3 * area(big)]
                    rows.append((ch, 'przecinek nad', 'odwrócony przecinek nad literą' if up else 'brak znaku'))
                    if not up: note(ch, 'ģ nie ma ani przecinka pod, ani odwróconego przecinka nad literą')
                else:
                    note(ch, 'brak elementu pod literą')
                continue
            pb = bbox(below_pts); depth = (base_low - pb[1]) * k
            # osobny kontur nie znaczy „odłączony”: w fontach z nakładkami ogonek bywa osobnym konturem zachodzącym na literę
            attached = not sep
            if sep:
                others = [c for c in cc if c not in sep]
                attached = any(inside(o, p) for c in sep for p in c for o in others)
            # w którą stronę otwiera się znak: środek atramentu na 35% i 50% głębokości względem środka pudełka
            sides = []
            for f in (0.35, 0.5):
                ymid = pb[3] - f * (pb[3] - pb[1]); ink = []
                for c in cc:
                    w, xs = width_at(c, ymid)
                    for i in range(0, len(xs) - 1, 2): ink.append((xs[i], xs[i+1]))
                if ink:
                    tot = sum(b - a for a, b in ink); cen = sum((a + b) / 2 * (b - a) for a, b in ink) / tot
                    sides.append((cen - (pb[0] + pb[2]) / 2) / max(pb[2] - pb[0], 1))
            side = sum(sides) / len(sides) if sides else None
            opens = None if side is None or abs(side) < 0.06 else ('w prawo' if side < 0 else 'w lewo')
            info = '%s, głębokość %.0f, %s' % ('przyłączony' if attached else 'osobny', depth, 'otwarty ' + opens if opens else 'bez wyraźnego otwarcia')
            # położenie styku względem litery: środek górnej krawędzi elementu
            topband = [p for p in below_pts if p[1] >= pb[3] - 0.25 * (pb[3] - pb[1])] or below_pts
            rootx = (sum(p[0] for p in topband) / len(topband) - (bb[0] + dx)) / bw * 100
            info += ', nasada %.0f%% szer.' % rootx
            if ch in COMMA_BELOW:
                if attached: note(ch, 'pod literą jest znak przyłączony (cedylla) — w tym języku ma być osobny przecinek pod literą')
            elif nm == 'ogonek':
                if not attached: note(ch, 'ogonek odłączony od litery — ma z niej wychodzić')
                if opens == 'w lewo': note(ch, 'ogonek otwarty w lewo — to kształt cedylli; ogonek otwiera się w prawo')
                if rootx < 35 and base not in 'iI': note(ch, 'nasada ogonka z lewej strony litery (%.0f%% szerokości) — w polskim i litewskim ogonek wychodzi z prawej części znaku' % rootx)
            elif nm == 'cedylla':
                if opens == 'w prawo': note(ch, 'cedylla otwarta w prawo — to kształt ogonka; cedylla otwiera się w lewo')
            if font['hhea'].descent and pb[1] < font['hhea'].descent - 5: note(ch, 'element schodzi poniżej dolnej linii metryki (%.0f) — ryzyko obcięcia' % (pb[1] * k))
            rows.append((ch, nm, info))

    # ---- pary i zestawienia
    print('Font: %s   UPM %d   pień ok. %.0f (w skali 1000)' % (path.split('/')[-1], upm, stem))
    if verbose or True:
        print('\nPomiary:')
        for ch, nm, info in rows: print('  %s  %-14s %s' % (ch, nm, info))
    # kąt akcentu ostrego: polskie litery wobec pozostałych
    pl = [acute[c][0] for c in 'ćńóśź' if c in acute]; other = [acute[c][0] for c in 'áéíúý' if c in acute]
    if pl and other:
        print('\nKąt akutu: polskie ć ń ó ś ź śr. %.0f°, pozostałe á é í ú ý śr. %.0f°' % (sum(pl) / len(pl), sum(other) / len(other)))
    if acute:
        a = [v[0] for v in acute.values()]
        if max(a) - min(a) > 6: notes.append('  akut: rozrzut kąta między literami %.0f°–%.0f° — w obrębie jednej wysokości liter kąt ma być jeden' % (min(a), max(a)))
    # turecki
    if ord('ı') in cmap and ord('i') in cmap:
        ci, cd = G('i'), G('ı')
        if len(cd) >= len(ci): notes.append('  ı  U+0131  ma tyle samo konturów co „i” — powinno być bez kropki')
    if ord('İ') in cmap and ord('I') in cmap:
        if len(G('İ')) <= len(G('I')): notes.append('  İ  U+0130  nie ma kropki nad literą')
    # diereza wobec kropki nad i
    print('\nBrakujące znaki według języków:' if missing else '\nPokrycie: komplet dla sprawdzanych języków.')
    for nm, s in missing.items(): print('  %-38s %s' % (nm, ' '.join(s)))
    print('\nUwagi (%d):' % len(notes) if notes else '\nUwagi: brak.')
    for n in notes: print(n)


if __name__ == '__main__':
    main()
