"""Równowaga znaków dwukondygnacyjnych z obrazu (geometria-liter.md, punkt 12): python3 rownowaga.py FONT [FONT ...]
                                                                                [--znaki SsB83ag]

Renderuje znak z pliku fontu i dzieli go na górę (42% wysokości) i dół (od 58%). W procentach szerokości znaku:
  L%     o ile lewy skraj góry jest cofnięty względem lewego skraju dołu (S s: 2,5–5%, zwykle ok. 3,8%)
  P%     o ile prawy skraj góry jest cofnięty względem prawego skraju dołu (S s: 2–5%)
  g/d    szerokość góry do szerokości dołu (S s: 0,91–0,95)
  pud%   środek pudełka góry względem środka dołu (S s: ±1%)
  śc%    środek ciężkości góry względem dołu; oś° — nachylenie osi między środkami ciężkości
Zakresy dotyczą grotesków; dla innych rodzajów pisma zmierz kroje wzorcowe tego samego rodzaju i porównaj.
Podaj kilka fontów naraz, żeby porównać projekt z wzorcami albo odmiany rodziny między sobą."""
import argparse, math
import numpy as np
from PIL import Image
from twlib import Font, bounds, mask


def analyse(F, ch, size=1000):
    g = F.glyph(ch)
    cs = F.contours(g) if g else []
    if not cs:
        return None
    b = bounds(cs)
    s = size / F.upm
    W, H = int((b[2] - b[0]) * s) + 20, int((b[3] - b[1]) * s) + 20
    m = np.array(mask(cs, s, 10 - b[0] * s, 10 + b[3] * s, (W, H), ss=1)) > 127
    ys, xs = np.where(m)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    h, w = y1 - y0 + 1, x1 - x0 + 1
    m = m[y0:y1 + 1, x0:x1 + 1]
    top, bot = m[: int(h * 0.42)], m[int(h * 0.58):]
    ext = lambda q: (np.where(q.any(0))[0].min(), np.where(q.any(0))[0].max())
    cen = lambda q: (np.where(q)[1].mean(), np.where(q)[0].mean())
    lt, rt = ext(top); lb, rb = ext(bot)
    (cxt, cyt), (cxb, cyb) = cen(top), cen(bot)
    cyb += int(h * 0.58)
    return dict(L=(lt - lb) / w * 100, P=(rb - rt) / w * 100, gd=(rt - lt) / max(1, rb - lb),
                pud=((lt + rt) / 2 - (lb + rb) / 2) / w * 100, sc=(cxt - cxb) / w * 100,
                os=math.degrees(math.atan2(cxt - cxb, cyb - cyt)))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('fonty', nargs='+'); ap.add_argument('--znaki', default='SsB83ag')
    a = ap.parse_args()
    print('%-30s zn     L%%     P%%    g/d    pud%%    śc%%    oś°' % 'font')
    for p in a.fonty:
        F = Font(p)
        for ch in a.znaki:
            r = analyse(F, ch)
            if r:
                warn = ''
                if ch in 'Ss' and not (2.0 <= r['L'] <= 5.5):
                    warn = '  <- L poza zakresem grotesku (2,5–5%)' + ('; ucieka górą w lewo' if r['L'] < 2.0 else '')
                print('%-30s %s  %+6.1f %+6.1f  %5.3f  %+6.1f  %+6.1f  %+5.1f%s' % (
                    F.name[:30], ch, r['L'], r['P'], r['gd'], r['pud'], r['sc'], r['os'], warn))


if __name__ == '__main__':
    main()
