# Technika i produkcja plików

Interfejsy narzędzi się zmieniają. Przed użyciem funkcji lub opcji sprawdź aktualną dokumentację albo `--help`; nie polegaj na zapamiętanych sygnaturach.

## 1. Jednostki i siatka

- UPM 1000 dla konturów sześciennych (CFF/OTF); dla TrueType 1000 lub 2048. Jedna wartość w całej rodzinie.
- Współrzędne węzłów, szerokości i kerning w liczbach całkowitych.
- Wymiary powtarzalne (pień, overshoot, wysokości) dokładnie równe we wszystkich znakach — to warunek dobrego hintingu i równego renderu.

## 2. Kontury

- Kierunek: w źródłach (UFO, konwencja PostScript) kontur zewnętrzny przeciwnie do ruchu wskazówek zegara, wewnętrzny zgodnie; kompilator odwraca kierunek dla TrueType. Ważna jest spójność — otwory mają kierunek przeciwny do konturu, w którym leżą. Kierunek sprawdź skryptem na **każdym** znaku w każdym masterze (`kontrola_konturu.py --tylko kierunek`), nie na próbce. Po pogrubianiu przesunięciem z narożnikiem ostrym (mitrą) sprawdź w najgrubszym masterze pętle samoprzecięć w złączach ostrych kątów (Z z N V W): narożnik przesunięty dalej niż sąsiednie brzegi zawija kontur.
- Kontury zamknięte, bez samoprzecięć, bez zdublowanych węzłów, bez konturów o zerowej powierzchni.
- Statyki: nakładki usunięte. Źródła fontu zmiennego: nakładki zachowane.
- **Narożnik otwarty** (kontury łuku i prostej przechodzą przez siebie w narożniku zamiast spotkać się w jednym punkcie; po usunięciu nakładek daje ostry narożnik) ułatwia interpolację ostrych złączy. Jeśli otwierasz narożnik w jednym masterze, wszystkie mastery dostają tę samą strukturę punktów — w pozostałych narożnik może być otwarty minimalnie. Zamknięty ostry narożnik to jeden punkt dokładnie na przecięciu łuku z prostą. Otwarcie nie zmienia wysokości ani skrajnych punktów znaku; statyki dostają narożnik zamknięty przez usunięcie nakładek.
- TrueType wymaga krzywych kwadratowych — konwersję zostaw kompilatorowi i sprawdź, że wszystkie mastery skonwertowały się zgodnie.
- Znaki akcentowane jako komponenty z kotwicami; komponentów nie skaluje się ani nie odbija, jeśli można tego uniknąć.

## 3. Metryki pionowe

Trzy zestawy muszą dawać tę samą interlinię na wszystkich systemach:

- `hhea` ascender / descender / lineGap — macOS, iOS.
- `OS/2` sTypoAscender / sTypoDescender / sTypoLineGap — z ustawionym bitem USE_TYPO_METRICS (fsSelection, bit 7).
- `OS/2` usWinAscent / usWinDescent — obszar obcinania w Windows; muszą obejmować najwyższy i najniższy znak z akcentami (Ż, Ś, Ć, Ą, Ę), inaczej akcenty będą obcinane. Obcinanie dotyczy też znaków bez akcentów: wydłużenia dolne (p q g j y), nawiasy, ukośnik i znaki matematyczne sprawdź w odmianie najcieńszej i najgrubszej, bo w każdej mogą sięgać najniżej.

Reguły: wartości identyczne we wszystkich odmianach rodziny; suma hhea równa sumie typo; xHeight i capHeight wpisane w OS/2. Najwyższe polskie wersaliki z kreską sprawdź na próbie z ciasną interlinią.

## 4. Nazewnictwo

- Pola `name`: 1 rodzina, 2 odmiana (tylko Regular, Italic, Bold, Bold Italic), 4 pełna nazwa, 6 nazwa PostScript (bez spacji, ASCII); 16 i 17 — rodzina i odmiana typograficzna dla rodzin większych niż cztery odmiany.
- `usWeightClass` zgodny z osią `wght`; `usWidthClass` z szerokością; bity fsSelection i macStyle zgodne z odmianą; powiązanie stylów Regular–Bold–Italic ustawione.
- Odmiana pochylona lub kursywa: `post.italicAngle` (ujemny dla pochylenia w prawo) i ten sam kąt w słowniku CFF, `hhea.caretSlopeRise/Run`, bit ITALIC w `fsSelection` i w `head.macStyle`, dla odmiany pochylonej dodatkowo bit OBLIQUE (wymaga tabeli OS/2 w wersji 4 lub wyższej), nazwy stylu w polach 2 i 17 oraz nazwa PostScript.
- Font zmienny: `fvar` z instancjami nazwanymi, `STAT` opisujący każdą oś i wartość, `avar` dla mapowania osi. Nazwy instancji zgodne z nazwami statyków.

## 5. Zestaw znaków

- Minimum: łacina podstawowa, polskie znaki, cyfry, interpunkcja z polskimi cudzysłowami („ ” » «), myślniki (- – —), spacja i spacja nierozdzielająca, `.notdef`.
- Nazwy glifów według konwencji produkcyjnej (np. `aogonek`, `uni0105`), każdy glif z kodem Unicode lub dostępny przez funkcję.
- Przed rozbudową ustal docelowe pokrycie języków i sprawdź je narzędziem na pliku wynikowym.

## 6. Funkcje OpenType

| Funkcja | Zastosowanie |
|---|---|
| `kern` (GPOS) | Kerning klasowy z wyjątkami |
| `mark`, `mkmk` | Pozycjonowanie akcentów kotwicami |
| `ccmp` | Składanie i rozkładanie znaków z akcentami |
| `liga` | Ligatury techniczne rozwiązujące kolizje (fi, fl, ff…) — tylko jeśli kolizja istnieje. Ligatury językowe (æ, œ) to osobne litery z własnym kodem, nie funkcja; ozdobne (st, ct) idą do `dlig` |
| `locl` | Warianty językowe (np. formy kreski dla polskiego, jeśli domyślne akcenty są inne) |
| `case`, `cpsp` | Interpunkcja do wersalików, światło składu wersalikowego |
| `lnum` `onum` `tnum` `pnum` | Zestawy cyfr |
| `frac`, `sups`, `subs` | Ułamki i indeksy |
| `ss01`…`ss20` | Warianty stylistyczne, z nazwami; typowo alternatywne formy a, g, y, Q (glify z przyrostkiem `.ss01`) — także sposób, by nie rozstrzygać na siłę między formą jedno- i dwupiętrową |
| `rvrn` | Podmiany zależne od położenia na osi w foncie zmiennym |

Kod funkcji generuj z danych (klasy, pary, listy podmian), nie pisz go ręcznie znak po znaku.

## 7. Hinting

- Kontury przygotowane pod hinting: równe grubości pni, równe wysokości, overshoot w stałych strefach.
- OTF: strefy wyrównania (linie + overshoot) i standardowe grubości pni wpisane w parametry fontu (w UFO: `postscriptBlueValues`, `postscriptOtherBlues`, `postscriptStemSnapH`, `postscriptStemSnapV`), autohinting.
- TTF: autohinting; dla fontów zmiennych i krojów tytułowych często wystarcza brak hintingu z poprawnymi ustawieniami `gasp`.
- Efekt sprawdź renderem w małych rozmiarach, nie tylko obecnością tabel.
- Odmiana pochodna budowana skryptem z gotowego pliku traci jego hinty przy przerysowaniu konturów: sprawdź, czy plik źródłowy je ma (operatory `hstem`/`vstem` w CharStrings), i odtwórz je w wyniku. W odmianie pochylonej stosuje się tylko hinty poziome (kreski poziome, góry i doły łuków) ze strefami wyrównania bez zmian.

## 8. Walidacja przed oddaniem

1. Kompilacja bez ostrzeżeń dotyczących konturów i funkcji.
2. Zgodność masterów (`fonttools varLib.interpolatable`) bez błędów.
3. Test jakości (FontBakery lub odpowiednik) — każde ostrzeżenie przeczytane i rozstrzygnięte.
4. Sanityzacja (OTS) — plik przechodzi, inaczej przeglądarki go odrzucą.
5. Pokrycie znaków i języków zgodne z planem.
6. Próba wyrenderowana **z plików wynikowych** (nie ze źródeł): OTF, TTF, WOFF2, font zmienny w kilku położeniach osi.
7. Kontrola kolizji kerningu i załamań w instancjach.
8. Porównanie statyków z instancjami fontu zmiennego — te same kształty i szerokości.
   Font zmienny dodatkowo: najwyższy i najniższy punkt wszystkich znaków **we wszystkich narożnikach przestrzeni osi** (nie tylko w masterze domyślnym) mieści się w `usWinAscent`/`usWinDescent` i w `hhea`; tabela `STAT` ma wartości osi dla każdej instancji nazwanej; tabela `gasp` jest obecna. Akcent nad wersalikiem w odmianie najgrubszej i najszerszej przekracza metryki najczęściej.
9. Pomiar kontrolny: wymiary z karty DNA (pień, kreska pozioma, wysokości, overshoot) i odsadki znaków kontrolnych zmierzone z pliku wynikowego osobnym kodem, innym niż ten, który buduje znaki. Rozjazd z parametrami większy niż 1 jednostka to błąd do wyjaśnienia. Raport podaje osobno, co zbudowano i co sprawdzono pomiarem.

Skrypty z `narzedzia/` pokrywają punkty 4 (`kontrola_konturu.py`, test `ots`), 6 (`proba.py` na pliku wynikowym), 7 (`odstepy.py`, `kontrola_odmiany.py` na instancjach) i 9 (`pomiar.py` — kod niezależny od budującego znaki). Statyk z instancją fontu zmiennego porównasz `kontrola_odmiany.py STATYK.otf INSTANCJA.otf` (instancję zapisz `fonttools varLib.instancer`): różnice poza nakładkami to błąd.

Błąd narzędzia traktuj jako informację o pliku, nie o narzędziu: najpierw szukaj przyczyny w źródłach. Jeśli narzędzie walidacji jest niedostępne, nie pomijaj kroku po cichu — wypisz w raporcie, czego nie sprawdzono.

## 9. Układ projektu

Jeden przebieg odtwarza wszystko od parametrów do paczki:

```
src/params      karta DNA i tabela masterów
src/glyphs      konstrukcja znaków (funkcje parametrów)
src/geom        operacje na konturach, czyszczenie
src/spacing     odsadki: klasy boków, pola, wyjątki
src/features    klasy kerningowe, pary, wyjątki, kod funkcji
src/build       kompilacja masterów, font zmienny, statyki
src/proof       próby: węzły, słowa, tekst, schody odmian, kerning
src/check       walidacja, kolizje, załamania, pomiary
preview/        obrazy prób
dist/           pliki wynikowe i README z tabelami odmian
```

Poprawki ręczne (odsadka konkretnego znaku, wyjątek kerningowy) zapisuj jako dane z komentarzem, żeby przebudowa ich nie gubiła. Po każdej zmianie w `params` lub `glyphs` przebuduj całość i przejrzyj próby — zmiana jednego parametru dotyka całego kroju.
