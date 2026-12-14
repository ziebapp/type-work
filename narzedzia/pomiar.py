"""Pomiar kroju do karty DNA i do kalibracji (SKILL.md „Karta DNA”, kalibracja.md): python3 pomiar.py FONT [FONT ...]
        [--os opsz=8,12,24,72] [--ulamki]

Mierzy z konturów: UPM, wysokość x, wersalik, wydłużenia, overshoot (o wobec x, O wobec H), pień n i H, kreskę
poziomą (poprzeczka H, góra i dół o), najcieńsze miejsce o, kontrast, szerokości i odsadki n o H O.
Z --ulamki: wymiary jako ułamek wysokości x (do rozmiaru optycznego: rodzina-interpolacja.md, punkt 10).
Z --os: font zmienny mierzony w podanych położeniach osi (fontTools.varLib.instancer), np. --os wght=300,700."""
import argparse, os, tempfile
from twlib import Font, bounds, spans_at, Geo, flatten, unit, sarea


def m(F):
    def cs(ch):
        g = F.glyph(ch)
        return (F.contours(g), g) if g else ([], None)
    r = {'UPM': F.upm}
    for key, ch in (('x', 'x'), ('wersalik', 'H'), ('wydł.górne', 'd'), ('wydł.dolne', 'p')):
        c, _ = cs(ch)
        if c:
            b = bounds(c)
            r[key] = round(b[1] if key == 'wydł.dolne' else b[3])
    for key, ch, ref in (('overshoot o', 'o', 'x'), ('overshoot O', 'O', 'wersalik')):
        c, _ = cs(ch)
        if c and ref in r:
            b = bounds(c)
            r[key] = '%+d / %+d' % (b[3] - r[ref], -b[1])
    c, g = cs('n')
    if c:
        b = bounds(c)
        sp = spans_at(c, b[1] + (b[3] - b[1]) * 0.35)
        r['pień n'] = round(min(e - s for s, e in sp)) if sp else None
    c, g = cs('H')
    if c:
        b = bounds(c)
        sp = spans_at(c, b[1] + (b[3] - b[1]) * 0.25)
        r['pień H'] = round(min(e - s for s, e in sp)) if sp else None
        sp = spans_at(c, (b[0] + b[2]) / 2, horizontal=False)
        r['poprzeczka H'] = round(min(e - s for s, e in sp)) if sp else None
    c, g = cs('o')
    if c:
        b = bounds(c)
        v = spans_at(c, (b[0] + b[2]) / 2, horizontal=False)
        h = spans_at(c, (b[1] + b[3]) / 2)
        if len(v) >= 2:
            r['o góra/dół'] = '%d / %d' % (v[-1][1] - v[-1][0], v[0][1] - v[0][0])
        if len(h) >= 2:
            r['o bok'] = round(max(e - s for s, e in h))
        G = Geo(c)
        outer = max(c, key=lambda q: abs(sarea(q)))
        P = flatten(outer, 60)
        ts = [t for t in (G.thick(P[i], unit((P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1])), 25) for i in range(len(P) - 1)) if t]
        if ts:
            r['o min/max'] = '%d / %d' % (min(ts), max(ts))
            r['kontrast o'] = round(max(ts) / min(ts), 2)
    for ch in 'noHO':
        c, g = cs(ch)
        if c:
            b = bounds(c)
            r['%s szer./L/P' % ch] = '%d / %d / %d' % (F.advance(g), b[0], F.advance(g) - b[2])
    return r


def instances(path, spec):
    if not spec:
        yield path, ''
        return
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer
    ax, vals = spec.split('=')
    for v in vals.split(','):
        f = instancer.instantiateVariableFont(TTFont(path), {ax: float(v)})
        tmp = os.path.join(tempfile.gettempdir(), 'pomiar-%s-%s.%s' % (ax, v, 'otf' if 'CFF2' in f else 'ttf'))
        f.save(tmp)
        yield tmp, '%s=%s' % (ax, v)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('fonty', nargs='+'); ap.add_argument('--os', default=''); ap.add_argument('--ulamki', action='store_true')
    a = ap.parse_args()
    cols, rows = [], []
    for p in a.fonty:
        for path, tag in instances(p, a.os):
            F = Font(path)
            r = m(F)
            if a.ulamki and r.get('x'):
                x = r['x']
                for k in list(r):
                    if isinstance(r[k], (int, float)) and k not in ('UPM', 'x', 'kontrast o'):
                        r[k] = round(r[k] / x, 3)
                    elif isinstance(r[k], str) and '/' in r[k]:
                        r[k] = ' / '.join('%.3f' % (float(v) / x) for v in r[k].split('/'))
            cols.append(((tag + ' ' if tag else '') + os.path.basename(p), r))
    keys = []
    for _, r in cols:
        keys += [k for k in r if k not in keys]
    w = max(len(k) for k in keys) + 2
    print(''.ljust(w) + ''.join(n[:22].ljust(24) for n, _ in cols))
    for k in keys:
        print(k.ljust(w) + ''.join(str(r.get(k, '—')).ljust(24) for _, r in cols))
    if a.ulamki:
        print('\n(wymiary oprócz UPM, x i kontrastu jako ułamek wysokości x)')


if __name__ == '__main__':
    main()
