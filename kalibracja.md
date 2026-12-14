# Kalibracja

Pomiary krojów referencyjnych i wyniki ćwiczeń z `program-treningowy.md`. Czytaj na początku pracy z krojem; liczby stąd mają pierwszeństwo przed zakresami startowymi z pozostałych plików.

## Reguły wyciągnięte z treningu

<!-- najwyżej dziesięć, aktualizowane po każdym treningu -->

## Pomiary wzorców

Pomiar wzorca: `narzedzia/pomiar.py WZORZEC.otf [WZORZEC2.otf …]` (z `--ulamki` jako ułamki wysokości x); równowaga S s: `narzedzia/rownowaga.py`. Wynik wpisz do tabeli niżej z opisem rodzaju pisma, bez nazwy kroju.

<!-- tabela: krój, rodzaj, wysokość x, wersalik, wydłużenia, pień minuskuły, pień wersalika, kreska pozioma, maksimum łuku, overshoot, szerokości n o H O, odsadki n o H O, kropka i, kontrast, kąt osi -->

### Rozmiar optyczny — kroje z osią rozmiaru optycznego

Antykwa A i antykwa B to dwa współczesne kroje szeryfowe z osią rozmiaru optycznego, grotesk C to krój bezszeryfowy z taką osią. Odmiana Regular, wartości przeliczone na UPM 1000. Pień mierzony w „n” na 35% wysokości x, kreska cienka jako najcieńsze miejsce „o”, kontrast jako ich stosunek, odsadki od skrajnego punktu znaku (w kroju szeryfowym od szeryfu).

| Krój, położenie osi | Wysokość x | Pień n | Pień ÷ x | Kreska cienka | Kontrast | Czerń n | Odsadki n (L/P) | Pole n | Odsadki o | Pole o |
|---|---|---|---|---|---|---|---|---|---|---|
| Antykwa A, rozmiar 12 | 489 | 96 | 0,197 | 51 | 1,9 : 1 | 569 | 32 / 24 | 626 | 50 | 597 |
| Antykwa A, rozmiar 24 | 486 | 95 | 0,196 | 46 | 2,1 : 1 | 561 | 31 / 23 | 615 | 49 | 591 |
| Antykwa A, rozmiar 72 | 475 | 93 | 0,196 | 29 | 3,2 : 1 | 534 | 26 / 19 | 580 | 44 | 572 |
| Antykwa B, rozmiar 8 | 508 | 96 | 0,189 | 60 | 1,6 : 1 | 612 | 40 / 28 | 680 | 48 | 608 |
| Antykwa B, rozmiar 12 | 497 | 93 | 0,186 | 55 | 1,7 : 1 | 589 | 38 / 29 | 655 | 47 | 588 |
| Antykwa B, rozmiar 24 | 473 | 84 | 0,177 | 43 | 2,0 : 1 | 538 | 34 / 30 | 601 | 45 | 544 |
| Antykwa B, rozmiar 60 | 452 | 68 | 0,150 | 21 | 3,2 : 1 | 500 | 31 / 27 | 558 | 44 | 501 |
| Grotesk C, rozmiar 17 | 526 | 85 | 0,161 | 75 | 1,1 : 1 | 430 | 79 / 74 | 584 | 53 | 591 |
| Grotesk C, rozmiar 28 i więcej | 508 | 85 | 0,167 | 75 | 1,1 : 1 | 419 | 55 / 53 | 527 | 30 | 531 |

Wnioski:
- Wspólne dla obu krojów szeryfowych: odmiana mała ma pień 0,19–0,20 wysokości x i kontrast 1,6–1,9 : 1; kontrast odmiany tytułowej (3,2 : 1) jest 1,7–2 razy większy.
- Różne podejścia do kreski grubej: antykwa A trzyma stały stosunek pnia do wysokości x na całej osi, antykwa B ma odmianę tytułową wyraźnie lżejszą (0,15).
- Wysokość x w odmianie małej jest większa o 3% (antykwa A, 12 wobec 72) do 12% (antykwa B, 8 wobec 60).
- Pole poszerza się głównie przez szerszy znak i większą wysokość x; odsadki liczone jako ułamek wysokości x zmieniają się od zera (antykwa B) do +20% (antykwa A). W kroju bezszeryfowym (grotesk C) odsadki rosną o 40–70%, a kreski się nie zmieniają.
- Master do bardzo dużych stopni (włosy rzędu 2–3 jednostek) nie nadaje się na punkt odniesienia. Oś rozmiaru, która zmienia przede wszystkim grubość, też nie.

## Wyniki ćwiczeń

<!-- data, ćwiczenie, wzorzec, wynik liczbowy, największe błędy, wniosek -->

### Równowaga S i s — trzy rodziny grotesków, od najcieńszej odmiany do grubej

Pomiar z obrazu, w procentach szerokości znaku (definicje: `geometria-liter.md`, punkt 12).

| Miara | Zakres | Typowo |
|---|---|---|
| Cofnięcie górnej części z lewej | 2,5–5% | 3,8% |
| Cofnięcie górnej części z prawej | 2–5% | 3,7% |
| Szerokość góry ÷ szerokość dołu | 0,91–0,95 | 0,93 |
| Środek pudełka góry względem dołu | ±1% | 0 |

### Zakończenie s ścięte poziomo — te same rodziny

Kąt krawędzi przy ścięciu względem pionu: zewnętrzna 5–12°, wewnętrzna 10–16° w odmianach cienkich i 12–25° w grubych. Różnica obu kątów: 2–7° w cienkich, 5–13° w grubych.

### Diakrytyka — sześć krojów tekstowych (trzy bezszeryfowe, trzy szeryfowe) i jeden szeroki grotesk

Pomiar skryptem `narzedzia/diakrytyki.py`, wartości w skali UPM 1000.

| Miara | Zakres |
|---|---|
| Kąt akutu do poziomu | 49–60° w krojach tekstowych; 45° w szerokim grotesku |
| Akut: szerokość górnego końca do dolnego | 1,2–1,35 bezszeryfowe; 1,8–2,4 szeryfowe |
| Dolny koniec akutu względem środka litery | od −17% do +5% szerokości litery (zwykle lekko na lewo) |
| Odstęp akcentu od minuskuły | 45–80 |
| Kąt podwójnego akutu | równy akutowi albo do 8° bardziej stromy |
| Ogonek | przyłączony, otwarty w prawo; nasada w 49–67% szerokości „ę” i 62–88% szerokości „ą”; głębokość 190–225 |
| Cedylla | przyłączona, otwarta w lewo; nasada w 52–75% szerokości litery |
| Przecinek pod literą | osobny, pod środkiem litery (47–51% szerokości) |
| Karon pionowy przy „ď” | wyższy niż szerszy (np. 95 × 217, 148 × 253) |
| Karon nad „D” i „R” | 7–14% szerokości litery na lewo od środka pudełka (oś optyczna, nie błąd) |

Żaden z tych krojów nie ma osobnej, stromszej kreski dla polskiego — wszystkie używają jednego znaku dla akutu i kreski.
