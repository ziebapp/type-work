"""Kontrola odstępów (SKILL.md, kontrola 7; odsadki-kerning.md 11): python3 odstepy.py FONT [--wzorzec FONT2]
                         [--znaki "ABC…"] [--prog 0.22] [--tabela]

  kolizje     pary, w których kontury sąsiadów się stykają albo zbliżają poniżej progu (ułamek pnia + 8 j.)
  ciasniej    z --wzorzec: pary wyraźnie ciaśniejsze niż we wzorcu (odmianie wyjściowej) — o ponad 6 j.
  lustra      pary lustrzane (AV/VA, (H/H), «/») z różną wartością kerningu
  akcenty     para liter podstawowych ma kerning, a ta sama para ze znakiem z akcentem (ć ł, Ś ó…) inny albo żaden —
              znak z akcentem wypadł z klasy kerningowej
  symetria    znaki symetryczne (o O H I x v A V W X 0 8 …) z różnymi odsadkami lewą i prawą (ponad 5% szer.)
  --tabela    odsadki lewa/prawa i szerokość pola znaków kontrolnych (n o H O i grupy)

Skład przez harfbuzz z kerningiem i funkcjami z pliku. Wskazania do obejrzenia w ciągach próby (proba.py)."""
import argparse, sys
import numpy as np
from twlib import Font, Setter, flatten, bounds, spans_at

ZNAKI = list("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyząćęłńóśźżĄĆĘŁŃÓŚŹŻ0123456789") + list("()[]{}\"'“”‘’„/.,:;!?-«»*&")
LUSTRA = [('(', ')'), ('[', ']'), ('{', '}'), ('«', '»'), ('‹', '›'), ('/', '\\'), ('“', '”'), ('‘', '’')]
SYM = 'oOHIxXvVwWAMTUYY0812l!:=+-|*'


def stem(F):
    for ch in 'nlH':
        g = F.glyph(ch)
        cs = F.contours(g) if g else []
        if cs:
            b = bounds(cs)
            sp = spans_at(cs, b[1] + (b[3] - b[1]) * 0.4)
            if sp:
                return min(e - s for s, e in sp)
    return F.upm * 0.08


def pts(F, g, dx):
    cs = F.contours(g)
    if not cs:
        return None
    P = np.array([p for c in cs for p in flatten(c, 12)], dtype=float)
    P[:, 0] += dx
    return P


def gap(F, st, a, b):
    gl, _ = st.shape(a + b)
    if len(gl) < 2:
        return None
    (g1, x1, _), (g2, x2, _) = gl[:2]
    A, B = pts(F, g1, x1), pts(F, g2, x2)
    if A is None or B is None:
        return None
    w = F.upm * 0.45
    A = A[A[:, 0] > A[:, 0].max() - w]
    B = B[B[:, 0] < B[:, 0].min() + w]
    return float(np.sqrt(((A[:, None, :] - B[None, :, :]) ** 2).sum(-1)).min())


def kern_value(st, a, b):
    gk, wk = st.shape(a + b, True)
    g0, w0 = st.shape(a + b, False)
    return wk - w0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('font'); ap.add_argument('--wzorzec'); ap.add_argument('--znaki', default='')
    ap.add_argument('--prog', type=float, default=0.22); ap.add_argument('--tabela', action='store_true')
    ap.add_argument('--limit', type=int, default=60)
    a = ap.parse_args()
    F = Font(a.font); st = Setter(F)
    W = Font(a.wzorzec) if a.wzorzec else None
    sw = Setter(W) if W else None
    ch = [c for c in (list(a.znaki) if a.znaki else ZNAKI) if F.glyph(c)]
    S = stem(F)
    thr = a.prog * S + 8
    col, tight = [], []
    for x in ch:
        for y in ch:
            g = gap(F, st, x, y)
            if g is None:
                continue
            if g < thr:
                col.append((g, x + y))
            if W:
                gw = gap(W, sw, x, y)
                if gw is not None and g < gw - 6 and g < 1.5 * thr:
                    tight.append((g - gw, x + y, g, gw))
    col.sort(); tight.sort()
    print('font: %s   pień %d j., próg kolizji %d j., znaków %d (%d par)' % (F.name, S, thr, len(ch), len(ch) ** 2))
    print('\n== kolizje: %d' % len(col))
    print('   ' + '  '.join('%s:%d' % (t, g) for g, t in col[:a.limit]))
    if W:
        print('\n== ciasniej niż we wzorcu: %d' % len(tight))
        print('   ' + '  '.join('%s:%d(%d)' % (t, g, gw) for _, t, g, gw in tight[:a.limit]))
    mir = []
    for l, r in LUSTRA:
        if F.glyph(l) and F.glyph(r):
            for c in 'AHOVTYnox1':
                if F.glyph(c):
                    k1, k2 = kern_value(st, l, c), kern_value(st, c, r)
                    if k1 != k2:
                        mir.append('%s%s %d / %s%s %d' % (l, c, k1, c, r, k2))
    print('\n== lustra: %d' % len(mir))
    for m in mir[:a.limit]:
        print('   ' + m)
    import unicodedata
    base = {}
    for c in ch:
        b = unicodedata.normalize('NFD', c)[0]
        if b != c and F.glyph(b):
            base.setdefault(b, []).append(c)
    base.update({'l': base.get('l', []) + ['ł'] if F.glyph('ł') else base.get('l', []),
                 'L': base.get('L', []) + ['Ł'] if F.glyph('Ł') else base.get('L', [])})
    acc = []
    letters = [c for c in ch if c.isalpha()]
    for x in letters:
        for y in letters:
            if unicodedata.normalize('NFD', x)[0] != x or unicodedata.normalize('NFD', y)[0] != y:
                continue
            k0 = kern_value(st, x, y)
            for x2 in [x] + base.get(x, []):
                for y2 in [y] + base.get(y, []):
                    if (x2, y2) == (x, y):
                        continue
                    k = kern_value(st, x2, y2)
                    if k != k0:
                        acc.append((abs(k - k0), '%s%s %d / %s%s %d' % (x, y, k0, x2, y2, k)))
    acc.sort(reverse=True)
    print('\n== akcenty (kerning pary podstawowej wobec pary ze znakiem z akcentem): %d' % len(acc))
    print('   ' + '   '.join(m for _, m in acc[:a.limit]))
    sym = []
    for c in SYM:
        g = F.glyph(c)
        cs = F.contours(g) if g else []
        if cs:
            b = bounds(cs)
            lsb, rsb = b[0], F.advance(g) - b[2]
            if abs(lsb - rsb) > 0.05 * (b[2] - b[0]) + 3:
                sym.append('%s  lewa %d, prawa %d' % (c, lsb, rsb))
    print('\n== symetria (znaki symetryczne z różnymi odsadkami — sprawdź, czy celowo): %d' % len(sym))
    for m in sym:
        print('   ' + m)
    if a.tabela:
        print('\n== odsadki: znak  lewa  prawa  pole')
        for c in 'nmhuoebdpqcHIEFLOQDCGBPRSaxvwyzsk0158':
            g = F.glyph(c)
            cs = F.contours(g) if g else []
            if cs:
                b = bounds(cs)
                print('   %s  %5d %5d %5d' % (c, b[0], F.advance(g) - b[2], F.advance(g)))
    sys.exit(1 if col or (W and tight) else 0)


if __name__ == '__main__':
    main()
