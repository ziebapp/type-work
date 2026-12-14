"""Nakładka konturów na wzór z obrazu (odtwarzanie kroju, geometria-liter.md 9–10):
  python3 nakladka.py FONT WZOR.png --tekst "NAPIS" [--obszar x0,y0,x1,y1] [--negatyw] [--wyjscie nakladka.png]

Wzór: jeden wiersz napisu (ciemne litery na jasnym tle; z --negatyw jasne na ciemnym). Skala: wysokość czerni napisu
we wzorze = wysokość czerni tego samego napisu złożonego fontem. Każdy znak jest dosuwany do najlepszego położenia
w okolicy (litery wzoru mogą mieć inne odstępy) i dostaje IoU — zgodność pola (1 = identyczne).
Obraz: szare = zgodne, różowe = tylko wzór (brakuje w konturze), niebieskie = tylko kontur (za dużo).
IoU mówi o masie, nie o rysunku: krzywe, węzły i zakończenia oglądaj osobno (arkusze.py --wezly)."""
import argparse
import numpy as np
from PIL import Image, ImageDraw
from twlib import Font, Setter, bounds, mask, label_font


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('font'); ap.add_argument('wzor'); ap.add_argument('--tekst', required=True)
    ap.add_argument('--obszar'); ap.add_argument('--negatyw', action='store_true'); ap.add_argument('--wyjscie', default='nakladka.png')
    a = ap.parse_args()
    F = Font(a.font); st = Setter(F)
    im = Image.open(a.wzor).convert('L')
    if a.obszar:
        im = im.crop(tuple(int(v) for v in a.obszar.split(',')))
    R = np.asarray(im).astype(float) / 255
    if not a.negatyw:
        R = 1 - R
    ys, xs = np.where(R > 0.5)
    top, base = ys.min(), ys.max()
    gl, _ = st.shape(a.tekst, False)
    bbs = [bounds(F.contours(g)) for g, _, _ in gl if F.contours(g)]
    fhi, flo = max(b[3] for b in bbs), min(b[1] for b in bbs)
    scale = (base - top + 1) / (fhi - flo)
    baseline = base + flo * scale                      # położenie linii bazowej we wzorze
    H, W = R.shape
    ours = np.zeros_like(R)
    cursor, scores = xs.min(), []
    for g, gx, _ in gl:
        cs = F.contours(g)
        ch = F.label(g)
        if not cs:
            cursor += int(F.advance(g) * scale)
            continue
        b = bounds(cs)
        gw = int((b[2] - b[0]) * scale) + 3
        m = np.asarray(mask(cs, scale, -b[0] * scale + 1, baseline, (gw, H), ss=2)).astype(float) / 255
        best, bx = -1e18, cursor
        if gw >= W:
            continue
        hi = min(W - gw, cursor + int(0.6 * gw) + 10)
        lo = min(max(0, cursor - int(0.4 * gw) - 10), hi)
        for X in list(range(lo, hi + 1, 2)):
            sc = (m * (2 * R[:, X:X + gw] - 1)).sum()
            if sc > best:
                best, bx = sc, X
        m0, by = m, 0
        for X in (bx - 1, bx, bx + 1):                      # dokładnie co piksel wokół najlepszego, także w pionie
            for dy in range(-3, 4):
                if 0 <= X <= W - gw:
                    mm = np.roll(m0, dy, axis=0)
                    sc = (mm * (2 * R[:, X:X + gw] - 1)).sum()
                    if sc > best:
                        best, bx, by = sc, X, dy
        m = np.roll(m0, by, axis=0)
        win = R[:, bx:bx + gw]
        mb, wb = m > 0.5, win > 0.5
        inter, union = (mb & wb).sum(), (mb | wb).sum()
        scores.append((ch, inter / union if union else 0))
        ours[:, bx:bx + gw] = np.maximum(ours[:, bx:bx + gw], m)
        cursor = bx + gw
    A, B = R > 0.5, ours > 0.5
    rgb = np.full((H, W, 3), 255, np.uint8)
    rgb[A & ~B] = (255, 140, 150)
    rgb[~A & B] = (90, 140, 255)
    rgb[A & B] = (60, 60, 64)
    out = Image.fromarray(rgb)
    lab = label_font(16)
    line = '  '.join('%s:%.2f' % (c, v) for c, v in scores)
    sheet = Image.new('RGB', (W, H + 28), 'white')
    sheet.paste(out, (0, 28))
    ImageDraw.Draw(sheet).text((6, 5), line, fill=(80, 80, 80), font=lab)
    sheet.save(a.wyjscie)
    print(line)
    print('średnie IoU %.3f; najsłabsze: %s' % (np.mean([v for _, v in scores]), ', '.join('%s %.2f' % x for x in sorted(scores, key=lambda x: x[1])[:5])))
    print(a.wyjscie)


if __name__ == '__main__':
    main()
