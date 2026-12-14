"""Próba składu z pliku fontu (pętla pracy z SKILL.md, krok 3): python3 proba.py FONT [--wzorzec FONT2] [--tekst ...]
                                                          [--bez-kerningu] [--wyjscie proba.png]

Jeden obraz: ciągi kontrolne w 72 px, słowa w 40 px, tekst w 24, 16, 12 i 9 px, ten sam blok rozmyty (szarość)
i w negatywie. Z --wzorzec: każdy wiersz powtórzony krojem wzorca (ten sam rodzaj albo odmiana wyjściowa) pod spodem.
Z --bez-kerningu: rytm samych odsadek. Znaki, których brak w foncie, są wypisane — nie ma cichych dziur.
Kerning i funkcje z pliku czyta harfbuzz (uharfbuzz); bez niego tylko pary jawne z UFO."""
import argparse
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from twlib import Font, Setter, label_font

KONTROLNE = ['nnonnono HHOOHO', 'minimum anonim', 'Hamburgefontsiv', 'Zażółć gęślą jaźń', 'ŚWIATŁO Warszawa 0123456789']
SLOWA = 'Typografia jest gospodarką bieli: rytm, szarość, światło. Dąb, ćma, łoś, żółw — Kraków 1987.'
TEKST = ('Krój pisma to system zależności, a nie zbiór rysunków. Znak jest dobry dopiero wtedy, gdy w słowie nie '
         'zwraca na siebie uwagi: ma tę samą szarość, rytm i charakter co sąsiedzi. Źle dobrana odsadka, za ciężkie '
         'złącze albo przesunięty akcent widać dopiero w tekście, w rozmiarze docelowym.')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('font'); ap.add_argument('--wzorzec'); ap.add_argument('--tekst', action='append')
    ap.add_argument('--bez-kerningu', action='store_true'); ap.add_argument('--wyjscie', default='proba.png')
    ap.add_argument('--szerokosc', type=int, default=1800)
    a = ap.parse_args()
    fonts = [Font(a.font)] + ([Font(a.wzorzec)] if a.wzorzec else [])
    setters = [Setter(f) for f in fonts]
    kern = not a.bez_kerningu
    lines = [(t, 72) for t in (a.tekst or KONTROLNE)] + [(SLOWA, 40)] + [(TEKST, z) for z in (24, 16, 12, 9)]
    missing = sorted({ch for t, _ in lines for ch in t if not ch.isspace() and fonts[0].glyph(ch) is None})
    W = a.szerokosc
    lab = label_font(12)
    rows = []
    for t, z in lines:
        for k, (f, st) in enumerate(zip(fonts, setters)):
            words, cur, out = t.split(' '), '', []
            for w in words:                                    # łamanie na szerokość
                cand = (cur + ' ' + w).strip()
                if st.shape(cand, kern)[1] * z / f.upm > W - 80 and cur:
                    out.append(cur); cur = w
                else:
                    cur = cand
            out.append(cur)
            rows.append((out, z, k, f, st))
    H = sum(int(len(o) * z * 1.35) + 22 for o, z, *_ in rows) + 40
    img = Image.new('RGB', (W, H), 'white')
    d = ImageDraw.Draw(img)
    y = 20
    block_top = None
    for out, z, k, f, st in rows:
        if z == 24 and k == 0 and block_top is None:
            block_top = y
        d.text((20, y), '%d px%s%s' % (z, '  wzorzec' if k else '', '' if kern else '  bez kerningu'), fill=(170, 60, 60) if k else (150, 150, 150), font=lab)
        y += 16
        for ln in out:
            st.draw(img, ln, 40, y + z * 0.95, z, (90, 90, 90) if k else (0, 0, 0), kern)
            y += int(z * 1.35)
        y += 6
    if missing:
        d.text((20, H - 22), 'Brak w foncie: ' + ' '.join(missing), fill=(200, 0, 0), font=lab)
    # szarość i negatyw bloku tekstowego
    blk = img.crop((0, block_top or 0, W, H))
    blur = blk.filter(ImageFilter.GaussianBlur(4))
    neg = ImageOps.invert(blk)
    full = Image.new('RGB', (W, H + 2 * blk.height + 40), 'white')
    full.paste(img, (0, 0)); full.paste(blur, (0, H + 20)); full.paste(neg, (0, H + 40 + blk.height))
    full.save(a.wyjscie)
    print(a.wyjscie, full.size, ('brak znaków: ' + ''.join(missing)) if missing else 'wszystkie znaki próby są w foncie',
          '' if setters[0].hb else '(bez harfbuzz: kerning tylko z par jawnych UFO)')


if __name__ == '__main__':
    main()
