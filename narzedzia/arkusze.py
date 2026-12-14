"""Arkusze znaków we wspólnej skali: python3 arkusze.py FONT [--wzorzec FONT2] [--glify ...] [--wezly] [--duze]
                                   [--pole 300] [--kolumny 8] [--wiersze 5] [--wyjscie KATALOG]

Każdy znak czarnym wypełnieniem w tej samej skali dla wszystkich pól (pion od zejścia do najwyższego akcentu),
linie bazowa, x i wersalikowa. Z --wzorzec: cienki czerwony kontur znaku wzorca (odmiany wyjściowej) pod spodem.
Z --wezly: szare wypełnienie, kontur, węzły (kwadraty) i uchwyty (niebieskie) — do oglądu wskazań kontroli.
Z --duze: pole 520 px, 3 kolumny — ogląd w dużym powiększeniu. Wynik: KATALOG/<font>-NN.png (domyślnie ./arkusze)."""
import os, math, argparse, glob
from PIL import Image, ImageDraw
from twlib import Font, bounds, fill, outline, nodes, label_font, parse_glyphs

SS = 2


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('font'); ap.add_argument('--wzorzec'); ap.add_argument('--glify', default='')
    ap.add_argument('--wezly', action='store_true'); ap.add_argument('--duze', action='store_true')
    ap.add_argument('--pole', type=int, default=300); ap.add_argument('--kolumny', type=int, default=8)
    ap.add_argument('--wiersze', type=int, default=5); ap.add_argument('--wyjscie', default='arkusze')
    ap.add_argument('--wyrownaj', choices=['srodek', 'poczatek'], default='srodek',
                    help='kontur wzorca: środkiem pudełka do znaku (odmiana grubsza/cieńsza) albo w tym samym początku układu')
    a = ap.parse_args()
    if a.duze:
        a.pole, a.kolumny, a.wiersze = 520, 3, 3
    F = Font(a.font)
    W = Font(a.wzorzec) if a.wzorzec else None
    names = [g for g in parse_glyphs(F, a.glify) if F.contours(g)]
    # wspólny pion: od najniższego do najwyższego punktu w zestawie (z wzorcem)
    lo, hi = 0, F.upm * 0.7
    for g in names:
        for cs in (F.contours(g), W.contours(g) if W and g in W.gs else []):
            b = bounds(cs) if cs else None
            if b:
                lo, hi = min(lo, b[1]), max(hi, b[3])
    lo, hi = lo - 20, hi + 20
    cell = a.pole
    s = (cell - 26) / (hi - lo)
    items = []
    for g in names:
        N = F.contours(g)
        B = W.contours(g) if W and g in W.gs else []
        if B and a.wyrownaj == 'srodek':
            bn, bw = bounds(N), bounds(B)
            dx = (bn[0] + bn[2]) / 2 - (bw[0] + bw[2]) / 2
            B = [{'start': (c['start'][0] + dx, c['start'][1]), 'segs': [(op, [(p[0] + dx, p[1]) for p in pts]) for op, pts in c['segs']]} for c in B]
        bb = [bounds(x) for x in (N, B) if x]
        x0, x1 = min(b[0] for b in bb) - 10, max(b[2] for b in bb) + 10
        x0 = min(x0, 0); x1 = max(x1, F.advance(g))
        k = max(1, math.ceil(((x1 - x0) * s + 16) / cell))
        items.append((g, N, B, x0, x1, min(k, a.kolumny)))
    pages, cur, col, row = [], [], 0, 0
    for it in items:
        k = it[5]
        if col + k > a.kolumny:
            col, row = 0, row + 1
        if row == a.wiersze:
            pages.append(cur); cur, col, row = [], 0, 0
        cur.append((it, col, row)); col += k
    if cur:
        pages.append(cur)
    os.makedirs(a.wyjscie, exist_ok=True)
    base = os.path.splitext(F.name)[0] + ('-wezly' if a.wezly else '')
    for old in glob.glob(os.path.join(a.wyjscie, base + '-[0-9][0-9].png')):
        os.remove(old)
    lab = label_font(11 * SS)
    M = F.metrics
    for pi, page in enumerate(pages):
        nr = max(r for _, _, r in page) + 1
        nc = max(c + it[5] for it, c, _ in page) if nr == 1 else a.kolumny
        img = Image.new('RGB', (nc * cell * SS, nr * cell * SS), 'white')
        d = ImageDraw.Draw(img)
        for (g, N, B, x0, x1, k), c, r in page:
            cx, cy, w = c * cell * SS, r * cell * SS, k * cell * SS
            ox = cx + (w - (x1 - x0) * s * SS) / 2 - x0 * s * SS
            oy = cy + cell * SS - 6 * SS + lo * s * SS
            tf = lambda p, ox=ox, oy=oy: (ox + p[0] * s * SS, oy - p[1] * s * SS)
            for yl in [0] + [v for v in (M.get('x'), M.get('cap')) if v]:
                d.line([tf((x0, yl)), tf((x1, yl))], fill=(222, 222, 222), width=1)
            for xl in (0, F.advance(g)):
                d.line([tf((xl, lo + 15)), tf((xl, hi - 15))], fill=(235, 235, 235), width=1)
            fill(img, N, tf, (185, 185, 185) if a.wezly else (0, 0, 0))
            if B:
                outline(d, B, tf, (235, 90, 90), max(1, SS // 2))
            if a.wezly:
                outline(d, N, tf, (0, 0, 0), SS)
                nodes(d, N, tf, r=2 * SS)
            d.text((cx + 5 * SS, cy + 3 * SS), '%s  %s' % (F.label(g), g if F.label(g) != g else ''), fill=(90, 90, 90), font=lab)
            d.rectangle([cx, cy, cx + w - 1, cy + cell * SS - 1], outline=(205, 205, 205))
        out = os.path.join(a.wyjscie, '%s-%02d.png' % (base, pi + 1))
        img.resize((img.width // SS, img.height // SS), Image.LANCZOS).save(out)
        print(out, len(page), 'znaków')


if __name__ == '__main__':
    main()
