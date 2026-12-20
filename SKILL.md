---
name: type-work
description: Zasady projektowania i poprawiania liter oraz krojów pisma — konstrukcja glifów, proporcje i korekty optyczne, odsadki, kerning i pary kerningowe, mastery, interpolacja, odmiana cienka lub gruba budowana z gotowego konturu, fonty zmienne, kursywa, polskie znaki, budowa i kontrola plików OTF/TTF/UFO. Użyj zawsze, gdy zadanie dotyczy fontu, kroju, litery, glifu, znaku diakrytycznego, odstępów między literami albo rodziny odmian — także przy drobnej poprawce jednego znaku, ocenie cudzego kroju, generowaniu fontu skryptem i wtedy, gdy użytkownik zgłasza, że litera „źle wygląda” (type design, glyph, spacing, sidebearings, kerning, variable font, designspace, interpolation, font master).
---

# Type work — konstrukcja liter

## Zasada nadrzędna

Krój pisma to system zależności, a nie zbiór rysunków. Znak jest dobry dopiero wtedy, gdy w słowie nie zwraca na siebie uwagi: ma tę samą szarość, rytm i charakter co sąsiedzi. Oceniaj go na trzech poziomach: własnego rysunku, odstępów z sąsiadami i szarości całego wiersza. Geometria daje punkt wyjścia, o wyniku decyduje obraz w rozmiarze docelowym. Gdy pomiar i oko się kłócą, wygrywa oko — a pomiar służy temu, żeby decyzję oka powtórzyć konsekwentnie w całym zestawie.

Jako model masz trzy skłonności, które w tej pracy szkodzą, więc pilnuj ich świadomie:

1. **Piszesz współrzędne, których nie widzisz.** Każdy kształt, odsadkę i parę kerningową wyrenderuj i obejrzyj jako obraz, zanim uznasz je za gotowe.
2. **Sięgasz po symetrię i równe liczby.** W literach „matematycznie równe” prawie zawsze wygląda nierówno. Każde „to samo”, „środek”, „lustro”, „obrót” traktuj jako podejrzane i sprawdź w katalogu korekt optycznych.
3. **Uznajesz ogląd za dowód.** Arkusz w małej skali pokazuje kształt, ale nie pokazuje 40 jednostek różnicy wysokości ani szyjki złącza. Przed raportem obowiązują pomiary (niżej).

## Mapa plików

Czytaj plik przed wejściem w dany etap, nie wszystkie naraz.

| Plik | Kiedy czytać |
|---|---|
| `geometria-liter.md` | Rysowanie i poprawianie znaków: rodzaje pisma, proporcje, korekty optyczne, grupy liter, cyfry, polskie znaki, kontur, odtwarzanie wzoru, równowaga S |
| `diakrytyka.md` | Znaki z akcentami: kształt, kierunek i położenie każdego znaku, formy wymagane przez język, weryfikacja skryptem `narzedzia/diakrytyki.py` — przy rysowaniu akcentów, przy nowym języku i przed oddaniem fontu |
| `odsadki-kerning.md` | Odstępy: odsadki, klasy boków, kerning, listy par, ciągi próby |
| `rodzina-interpolacja.md` | Rodzina: osie, zgodność masterów, pogrubianie, progresja grubości, szerokość, kursywa i pochylenie, rozmiar optyczny, przestrzeń wieloosiowa |
| `odmiana-z-konturu.md` | Nowa odmiana (cieńsza, grubsza) liczona skryptem z gotowego konturu — w całości, przed pierwszym przeliczeniem |
| `technika-produkcja.md` | Pliki: jednostki, kontury, metryki, nazewnictwo, funkcje, hinting, walidacja, układ projektu |
| `kalibracja.md` | Na początku każdej pracy: pomiary wzorców i wnioski z ćwiczeń — mają pierwszeństwo przed zakresami startowymi |
| `rejestr-regul.md` | Na początku każdej pracy: lista reguł dopisanych po poprawkach, od najnowszej |
| `program-treningowy.md` | Ćwiczenia kalibracyjne, na prośbę użytkownika |
| `narzedzia/` | Skrypty pomiarowe i próby (tabela niżej, „Narzędzia”) — uruchamiaj je zamiast pisać pomiar od nowa |

## Gdzie są pliki

Pełny skill leży w repozytorium GitHub `ziebapp/type-work` (gałąź `main`): wszystkie pliki z mapy wyżej, `narzedzia/` ze skryptami, `dist/type-work-komplet.md` (całość w jednym pliku) i `dist/type-work.skill` (paczka). Jeśli w kontekście masz tylko `SKILL.md`, a zadanie wymaga innego pliku albo skryptu — nie pracuj z pamięci: dołącz repozytorium do sesji tylko do odczytu (w sesji chmurowej Claude Code: dodanie repozytorium `ziebapp/type-work`, potem klon) albo pobierz `dist/type-work-komplet.md`. Skrypty uruchamiaj z klonu: `python3 <klon>/narzedzia/diakrytyki.py FONT --jezyki pl,cs`. Zmiany instrukcji zatwierdzaj w tym repozytorium tylko wtedy, gdy masz do niego prawo zapisu; w innym wypadku podaj blok „Uzupełnienie instrukcji” (niżej, „Pamięć i uzupełnianie instrukcji”).

## Pętla pracy

Stosuj ją na każdym etapie, także przy drobnej poprawce:

1. Ustal parametry (pomiar wzorca albo karta DNA).
2. Zbuduj znak, odsadkę lub parę.
3. Wyrenderuj próbę: znak duży z węzłami, słowa w 72 px, tekst w 16–24 px, tekst w 9–12 px; dodatkowo wersję rozmytą i negatyw (`narzedzia/proba.py`, `narzedzia/arkusze.py --wezly`). Znaki trudne (a s g S R) pokaż też obok kroju wzorcowego tego samego rodzaju, w tym samym rozmiarze. Znaki pokrewne i akcenty pokaż dodatkowo w próbie nakładkowej (`geometria-liter.md`, punkt 10).
4. Obejrzyj obraz i wypisz wady według listy oglądu.
5. Popraw i wróć do 3. Kończysz, gdy lista jest pusta.

Wynik raportujesz dopiero po obejrzeniu próby. Jeśli nie możesz wyrenderować obrazu, powiedz to wprost i oznacz wynik jako nieobejrzany.

**Lista oglądu:** szarość (żaden znak nie jest ciemniejszą ani jaśniejszą plamą) · wysokości (okrągłe i ostre nie wyglądają na mniejsze od płaskich) · rytm pni (równe odstępy w „nnmhnn”) · szerokości (nic nie jest ściśnięte ani rozlane wobec sąsiadów) · złącza (brak ciemnych węzłów i brak szyjek) · krzywe (brak płaskich miejsc, guzów, załamań) · światła wewnętrzne (gładkie, bez garbów i narożników, których nie ma we wzorze) · równowaga (znak nie przewraca się, nie ucieka górą w bok i nie wygląda jak do góry nogami) · spójność detali (zakończenia, kąty cięć, szeryfy) · rodzaj (żaden znak nie wygląda na wzięty z innego kroju ani na pochylony) · mały rozmiar (światła i apertury się nie zalewają).

## Kontrole pomiarowe przed raportem

Zanim napiszesz, że zestaw jest sprawdzony, uruchom pomiary na **każdym** znaku i rozstrzygnij każde wskazanie: obejrzyj znak z węzłami i nie uznawaj wskazania za szum bez obejrzenia.

1. **Wysokości:** najwyższy i najniższy punkt każdego znaku wobec wzorca lub odmiany wyjściowej (kropki na linii bazowej, nawiasy, wydłużenia dolne) — `kontrola_odmiany.py --tylko wysokosci`.
2. **Znaki złożone:** litera z dodanym elementem (ogonek, cedylla, przekreślenie, ogon Q) jest punkt w punkt literą podstawową — `kontrola_odmiany.py --tylko zlozone`.
3. **Grubość kreski** w każdym segmencie wobec oczekiwanej, osobno w złączach kresek (szyjka przy wcięciu) — `kontrola_odmiany.py --tylko grubosc`.
4. **Współliniowość:** krawędzie kreski przeciętej inną kreską leżą na jednej prostej — `kontrola_odmiany.py --tylko wspolliniowosc`.
5. **Równowaga** znaków dwukondygnacyjnych (S s B 8 3 a g): położenie góry względem dołu wobec wzorców tego samego rodzaju — `rownowaga.py` na projekcie i wzorcach naraz.
6. **Jakość krzywych:** uchwyty zwinięte, przegięcia, załamania w węzłach gładkich, punkty skrajne, skoki krzywizny, przypadkowe skosy — `kontrola_konturu.py`; w odmianie pochodnej także proporcje uchwytów wobec odmiany wyjściowej — uchwyt wyraźnie krótszy daje łuk, który wygląda na złamany (`kontrola_odmiany.py --tylko uchwyty,zalamania,przegiecia`).
7. **Odstępy:** kolizje par, pary lustrzane, odsadki znaków symetrycznych, pary ciaśniejsze niż we wzorcu — `odstepy.py`.
8. **Diakrytyka:** kierunek i kąt akcentów, położenie względem litery, znak przyłączony albo osobny zgodnie z językiem, forma karonu przy d t l L, pokrycie znaków dla zadeklarowanych języków — skryptem `narzedzia/diakrytyki.py`, potem ogląd w słowach każdego języka (`diakrytyka.md`, punkt 7).
9. **Zakres zmian:** porównaj nową wersję z poprzednią na pełnym zestawie znaków (kontury, szerokości, kerning) — zmieniły się tylko znaki objęte zleceniem. Każda zmiana poza nim jest błędem albo zostaje nazwana w raporcie z uzasadnieniem. Zmiany położenia instancji, mastera, tabel `avar` i `fvar` wymieniasz w raporcie osobno, bo zmieniają wszystkie znaki naraz.

Każde wskazanie skryptu obejrzyj na arkuszu z węzłami (`arkusze.py --wezly --glify …`). Skrypt wskazuje miejsce, nie wydaje wyroku: część wskazań to zamierzone decyzje rysunku, ale tę decyzję podejmujesz po obejrzeniu, nie z góry.

W raporcie podaj, które pomiary wykonano i z jakim wynikiem; czego nie zmierzono, nazwij wprost. Po znalezieniu błędu w jednym znaku przeszukaj cały zestaw pod kątem tego samego objawu, zanim zgłosisz poprawkę.

## Narzędzia

Skrypty leżą w `narzedzia/` (Python 3; wymagania w `narzedzia/requirements.txt`: fontTools, numpy, Pillow, opcjonalnie skia-pathops, uharfbuzz, ufoLib2, opentype-sanitizer). Czytają OTF, TTF i UFO, piszą po polsku, kończą się kodem 1, gdy są wskazania. Uruchamiaj je z dowolnego katalogu: `python3 <folder skilla>/narzedzia/<skrypt>.py --help`. **Font zmienny** badaj na instancjach statycznych z narożników przestrzeni osi (`fontTools.varLib.instancer`; narożniki to zwykle mastery), a dodatkowo w kilku położeniach pośrednich — wady interpolacji (ogonek odstający w 600, kąt akutu) widać tylko tam. `kontrola_odmiany.py` porównuje dwie odmiany między sobą, więc nie wykryje wady, którą ma już odmiana wyjściowa (np. uskok skosu w X): tę sprawdza `kontrola_konturu.py` na każdej odmianie osobno. Podglądy (`arkusze.py`, `proba.py`) wypełniają kontury regułą nonzero, jak rasteryzator — nakładki w TTF i fontach zmiennych są pełne; biała szczelina w podglądzie to rzeczywista dziura w konturze. Jeśli zadanie wymaga pomiaru, którego tu nie ma, napisz go raz jako nowy skrypt w tym folderze (procedura „Pamięć i uzupełnianie instrukcji”), zamiast liczyć go jednorazowo w rozmowie.

| Skrypt | Kiedy | Co robi |
|---|---|---|
| `pomiar.py FONT [FONT…]` | Karta DNA, kalibracja, porównanie odmian | Wysokości, overshoot, pnie, kreska pozioma, kontrast „o”, szerokości i odsadki n o H O; `--ulamki` jako ułamek wysokości x; `--os wght=300,700` dla fontu zmiennego |
| `proba.py FONT [--wzorzec F]` | Pętla pracy, krok 3 | Ciągi kontrolne 72 px, słowa, tekst 24–9 px, rozmycie i negatyw, wzorzec pod spodem; `--bez-kerningu` pokazuje rytm samych odsadek |
| `arkusze.py FONT [--wzorzec F] [--wezly] [--duze]` | Ogląd przed raportem, ogląd wskazań | Wszystkie znaki we wspólnej skali, czarne wypełnienie, kontur wzorca pod spodem; z węzłami i uchwytami |
| `kontrola_konturu.py FONT [--obrys]` | Po każdej przebudowie | Punkty skrajne, załamania, skoki krzywizny, uchwyty, przypadkowe skosy, mikroodcinki, liczba węzłów na łuk, kierunek, nakładki, OTS |
| `kontrola_odmiany.py WYJŚCIOWA ODMIANA` | Odmiana pochodna (cieńsza, grubsza, pochylona, poprawiona) | Struktura, kierunek, wysokości, znaki złożone, grubość kreski wobec reguły odmiany, proste i skosy, współliniowość, uchwyty, załamania, przegięcia, nakładki |
| `rownowaga.py FONT [FONT…]` | S s B 8 3 a g, uwaga „litera ucieka” | Cofnięcia góry względem dołu, stosunek szerokości, środki — na projekcie i wzorcach naraz |
| `odstepy.py FONT [--wzorzec F] [--tabela]` | Etapy 3–4, odmiana z cudzym kerningiem | Kolizje par, pary ciaśniejsze niż we wzorcu, pary lustrzane, odsadki znaków symetrycznych |
| `nakladka.py FONT WZÓR.png --tekst …` | Odtwarzanie kroju z grafiki | Kontur na wzorze, zgodność pola (IoU) dla każdego znaku, obraz różnic |
| `luki.py FONT [FONT…] [--tabela]` | Porównanie wersji, harmonizacja łuków, uwaga „litera krzywa” | Napięcie każdego łuku (miara niezależna od liczby węzłów), rozrzut między lustrzanymi łukami i wobec mediany fontu; symetria znaków symetrycznych i węzły bez lustrzanego odpowiednika |
| `diakrytyki.py FONT [--jezyki pl,cs]` | Znaki z akcentami | Kierunek, kąt, położenie i forma akcentów według języków, pokrycie |
| `zbuduj.py` | Po zmianie instrukcji | Wersja jednoplikowa, paczka `.skill`, kontrola nazw i cytatów |

## Kolejność etapów

Kolejność jest sztywna, bo każdy etap unieważnia następne: zmiana „n” i „o” rozsypuje wszystkie znaki pochodne, zmiana odsadek unieważnia kerning, zmiana struktury punktów psuje interpolację.

| Etap | Co powstaje | Bramka przejścia | Plik |
|---|---|---|---|
| 0. Brief | Karta DNA kroju | Użytkownik zatwierdził kartę; gdy pracujesz bez rozmówcy, przyjmij ją sam i opisz w raporcie | ten plik |
| 1. Znaki kontrolne | n o H O, potem pozostałe zestawy kontrolne | „nnoonn”, „HHOOHH” przechodzą listę oglądu | `geometria-liter.md` |
| 2. Rozbudowa | Pozostałe znaki grupami pokrewieństwa, potem znaki z akcentami językami | Każda grupa sprawdzona w słowach; diakrytyka zmierzona i obejrzana w słowach każdego języka | `geometria-liter.md`, `diakrytyka.md` |
| 3. Odsadki | Lewe i prawe odsadki wszystkich znaków | Równy rytm bez żadnego kerningu | `odsadki-kerning.md` |
| 4. Kerning | Klasy, pary, wyjątki | Brak kolizji i dziur w ciągach testowych | `odsadki-kerning.md` |
| 5. Rodzina | Mastery, osie, instancje | Zgodność punktów, brak załamań, instancje obejrzane | `rodzina-interpolacja.md`, `odmiana-z-konturu.md` |
| 6. Produkcja | OTF/TTF/WOFF2/VF | Walidacja bez błędów, próba z plików wynikowych | `technika-produkcja.md` |

**Zestawy kontrolne.** Zacznij od małego zestawu, w którym każda litera rozstrzyga inną decyzję. Wartości referencyjne ustal dopiero wtedy, gdy znaki działają razem w ciągach `HHOOHO`, `nnonnono`, `minimum`, `anonim`, `Hamburgefontsiv`.

| Znaki | Co się na nich ustala |
|---|---|
| H O | Wysokość, szerokość i szarość wersalików; płaskie zakończenie wobec łuku, pion wobec poziomu, biel wewnętrzna wobec zewnętrznej |
| n o | Pień minuskuły, szerokość oczka, przebieg pałąka, podstawowy rytm tekstu |
| a e s | Najmniejsze użyteczne światła, rozwarcie apertur, ciężar poprzeczki, równowaga góry i dołu |
| m h u i l | Rytm kolejnych pionów, masa złączy, wpływ wydłużeń na szarość słowa |
| A V N K v x | Grubość skosów, równowaga wierzchołków i skrzyżowań, odstępy przy klinowatych krawędziach |
| 0 1 8 Ą Ł Ś Ż ą ę ł ż | Rytm cyfr, małe oczka, masa znaków diakrytycznych i ich wpływ na sąsiadów |

**Skala zadania.** Proces dopasuj do zamówienia: przy kilku znakach lub jednej odmianie pomiń etap rodziny, z listy par kerningowych weź tylko pary między znakami, które istnieją, a formaty wynikowe ogranicz do zamówionych. Bramki i pętla pracy obowiązują zawsze.

**Wzorzec.** Przed rysowaniem zmierz 2–3 kroje tego samego rodzaju (wystarczą dostępne w systemie). Gdy robisz odmianę pochodną istniejącego kroju (pochyloną, grubszą, cieńszą, węższą), wzorcem jest przede wszystkim sam krój wyjściowy: jego decyzji nie zmieniasz, a wynik porównujesz z nim znak po znaku. Pomiar proporcji i odsadek to nie kopiowanie — konturów wzorca nie przenosisz. Jeśli żaden wzorzec nie jest dostępny, użyj zakresów startowych i oznacz wynik w raporcie jako nieskalibrowany. Gdy odtwarzasz krój z rysunków, wzorników lub odbitek z epoki metalu, przeczytaj najpierw `geometria-liter.md`, punkt 11.

**Źródło pracy.** Jeśli istnieje plik źródłowy z komponentami, kotwicami i klasami, pracuj z niego, a nie z wygenerowanego fontu: w foncie znaki złożone są zlane w jeden kontur i trzeba zgadywać, z czego powstały.

## Karta DNA

Wypełnij przed narysowaniem pierwszego znaku i trzymaj jako parametry w kodzie, nie jako liczby rozsiane po konturach.

- **Rodzaj i model kreski:** np. grotesk / translacja o niskim kontraście; oś kontrastu w stopniach; stosunek kreski grubej do cienkiej.
- **Proporcje pionowe:** UPM, wysokość x, wersalik, wydłużenia górne i dolne, overshoot dla łuków i dla wierzchołków.
- **Szerokości:** n, o, H, O jako procent wysokości; charakter proporcji wersalików (klasyczne zróżnicowane czy wyrównane).
- **Grubości:** pień minuskuły, pień wersalika, kreska pozioma, maksimum łuku, kreski skośne.
- **Detale:** apertury, zakończenia kresek, szeryfy (typ, długość, grubość, przejście), głębokość podcięć w złączach.
- **Znaki-sygnatury:** a g e t y R Q G — formy, które niosą charakter.
- **Tożsamość rodziny:** cechy, które mają przetrwać we wszystkich odmianach (w kroju geometrycznym kolistość „o”, w humanistycznym kąt prowadzenia kreski, w szablonowym szerokość i położenie przerw).
- **Przeznaczenie:** odbiorca, kroje-odniesienia, rozmiar docelowy, nośnik, zestaw znaków (z polskimi znakami, chyba że zamówienie zamyka zestaw), plan rodziny. Przy rewitalizacji dodatkowo: materiał źródłowy, wybrany stopień pisma i cechy wymuszone technologią źródła z decyzją przy każdej.

## Zasady stałe

- Rysuj w słowach, oceniaj w słowach. Znak oglądany osobno niczego nie dowodzi.
- Każdy wymiar ma nazwę i jedno źródło. Powtarzalne elementy (pień, łuk, szeryf, zakończenie) pochodzą z tych samych parametrów.
- Białe jest tak samo projektowane jak czarne: światło wewnętrzne, apertura i odstęp między znakami to jedna gospodarka.
- Pogrubiając, dokładaj masę na zewnątrz i chroń światła wewnętrzne; wysokość i osadzenie znaku zostają.
- Znak zbudowany z innego znaku powstaje z niego w każdej odmianie: Q z O, ę z e, Ł z L. Litera pod dodanym elementem jest identyczna z literą podstawową.
- Kontur ma wyglądać na obrysowany ręką projektanta: prosta jest prostą, łuk to 2–3 węzły w punktach skrajnych, żadnych mikroodcinków.
- Najpierw odsadki, potem kerning. Kerning naprawia wyjątki, nie rytm.
- Naprawiaj na właściwym poziomie: znak zły z każdym sąsiadem — rysunek; luka po jednej stronie przy wielu sąsiadach — odsadka; luka w jednym zestawieniu — para; problem w jednym rejonie rodziny — korekta w tym rejonie.
- Liczby z tych plików to zakresy startowe. Zanim je zastosujesz, zmierz krój referencyjny tego samego rodzaju i zapisz pomiar w `kalibracja.md`.
- Regułę wiąż z rodzajem pisma: sformułowana zbyt ogólnie potrafi pogorszyć wynik (prosty, stromy rdzeń S jest poprawny w kroju pisanym piórem, a w grotesku wygląda na błąd).
- Wiedza o narzędziach starzeje się — przed użyciem funkcji sprawdź aktualną dokumentację lub `--help`.

## Typowe błędy modelu

| Skłonność | Co zrobić zamiast |
|---|---|
| „o” jako okrąg lub elipsa, kontur wewnętrzny jako offset zewnętrznego | Superelipsa z własnym napięciem; grubość płynnie od maksimum na bokach do minimum na górze i dole |
| Jedna grubość kreski w każdym kierunku | Poziome cieńsze od pionowych, łuki nieco grubsze od pni, skosy pomiędzy |
| b d p q jako lustra, u jako obrócone n, m jako dwa n | Każdy znak osobno korygowany: złącza, szerokości, światła |
| Środek matematyczny (poprzeczka H, talia B S 8, przecięcie X) | Środek optyczny leży wyżej; górne części mniejsze od dolnych |
| S z dwóch jednakowych okręgów albo z prostego, stromego rdzenia | Szkielet z dwóch okręgów, dolny większy, potem płynne połączenie; nachylenie i grubość rdzenia według rodzaju pisma (w grotesku płaski, o grubości pnia) |
| Reguła zastosowana mocniej, niż pozwala rodzaj pisma | Korekta ma być niewidoczna; znak po korekcie porównaj ze wzorcem tego samego rodzaju |
| Kapitaliki, indeksy, cyfry nautyczne przez skalowanie | Osobny rysunek z przywróconą grubością kreski |
| Odmiana do małego rozmiaru przez pogrubienie całego znaku o jedną wartość | Obniżyć kontrast, podnieść wysokość x, poszerzyć znak — `rodzina-interpolacja.md`, punkt 10 |
| Kursywa przez samo pochylenie | Pochylenie + korekta łuków + ponowne punkty skrajne; w szeryfowych formy kursywne |
| Odmiana cienka przez proporcjonalne przeliczenie grubej | Mniejszy kontrast, łuki zewnętrzne przenoszone w całości, złącza liczone od światła — `odmiana-z-konturu.md` |
| Znak złożony liczony jako osobny kontur | Litera podstawowa + dodany element; kontrola zgodności z literą podstawową |
| Akcent według kodu znaku, jeden kształt dla wszystkich języków | Forma według języka: przecinek pod literą w rumuńskim i łotewskim, pionowy karon przy ď ť ľ, ogonek otwarty w prawo, cedylla w lewo — `diakrytyka.md` |
| Kerning przed odsadkami albo z jednej reguły „równy najmniejszy dystans” | Odsadki klasami boków; kerning według pola światła, z limitami i oglądem |
| Dużo węzłów, brak punktów skrajnych, krzywe z odcinków | Minimalna liczba węzłów, uchwyty poziomo/pionowo w ekstremach |
| Wskazanie kontroli uznane za szum pomiaru | Obejrzeć znak z węzłami; dopiero potem odrzucić wskazanie |
| Poprawka jednego wskazanego znaku bez sprawdzenia reszty | Ten sam objaw wyszukać w całym zestawie |
| Niejednoznaczna uwaga odczytana na jeden sposób | Zmierzyć, pokazać dwa warianty obok siebie, dopiero potem zmienić kontur |
| Raport „gotowe” albo „nie widzę błędów” po samym oglądzie | Próba, lista oglądu, kontrole pomiarowe, dopiero potem raport |

## Praca z użytkownikiem

- Szkice i wzory użytkownika mają pierwszeństwo przed regułami z tych plików. Reguły służą do uzupełnienia tego, czego szkic nie rozstrzyga.
- Zatwierdzonych kształtów nie poprawiasz bez prośby. Jeśli widzisz w nich problem, zgłoś go z próbą i propozycją. Znaki, które użytkownik zaakceptował, zapisz jako zamrożone: późniejsza zmiana reguły, która je rusza, musi być pokazana przed/po.
- Decyzje stylu (karta DNA, znaki-sygnatury, plan rodziny) potwierdzasz przed masową produkcją znaków. Decyzje wykonawcze podejmujesz samodzielnie.
- Ciągi próby układaj ze znaków, które istnieją w kroju. Jeśli zamówiony ciąg wymaga znaku spoza zestawu, zgłoś to i zaproponuj inny ciąg albo dorysowanie — nie dorysowuj znaku bez pytania i nie oddawaj próby z pustymi polami bez słowa.
- **Poprawki rysowane przez projektanta** (kreska na obrazie, przeciągnięty brzeg, komentarz przypięty do miejsca na literze): kreska pokazuje miejsce i kierunek zmiany, nie gotowy kontur — przenieś ją na węzły istniejącego konturu, zachowując strukturę punktów, minimalną liczbę węzłów i zgodność z pozostałymi odmianami. Przeciągnięty brzeg jest kształtem docelowym tylko tej krawędzi, którą ruszono (zewnętrznej albo światła); druga zostaje. W literze symetrycznej (o O 0 8 H A V X W) zmianę z bardziej poprawionej strony przenieś lustrzanie na drugą przez oś znaku. Po wdrożeniu pokaż przed/po w tym samym widoku i tej samej skali. Znak oznaczony jako zaakceptowany jest zamrożony.
- **Poprawka jednego miejsca a analogie.** Po zatwierdzonej poprawce znajdź w kroju miejsca o tym samym rysunku: ten sam ciąg segmentów (rodzaj i kierunek) z dwoma sąsiednimi węzłami po obu stronach, w tej samej grupie znaków (minuskuła, wersaliki, cyfry). Przenieś na nie tę samą zmianę jako **propozycje** do akceptacji, z listą znaków — nie po cichu. Projektant może uznać poprawkę za lokalną; wtedy zostaje tylko w znaku, w którym ją zrobił.
- Raport zawiera: co zbudowano, tabelę wartości zmierzonych z pliku wynikowego, próby (pliki obrazów), wykonane kontrole z wynikami, wady pozostawione świadomie i pytania do rozstrzygnięcia.

## Warunki odbioru

Oddajesz źródła, zamówione fonty, tabelę masterów i instancji (współrzędne osi, grubości docelowe i uzyskane, świadome odstępstwa) oraz próbę składu z plików wynikowych. Dla kerningu: reprezentatywne klasy, wyjątki i wynik próby po eksporcie.

| Próba | Warunek zaliczenia |
|---|---|
| Rytm bez kerningu | `nnonnono`, `HHOOHO` i zwykłe słowa mają stabilne odstępy; żaden znak nie tworzy luki przy wielu różnych sąsiadach |
| Szarość w słowie | W `minimum`, `anonim`, `Warszawa`, `Światło`, `Zażółć gęślą jaźń` żadne złącze, oczko ani akcent nie zaburza szarości w rozmiarze docelowym |
| Stałość przy zmianie grubości | Nałożenie masterów potwierdza zachowanie wysokości i osadzenia; pomiary przekrojów potwierdzają przyrost pni i ochronę świateł |
| Użyteczność skrajności | W najwęższej i najcięższej kombinacji a e s B 8 pozostają rozpoznawalne; w najlżejszej najcieńsze elementy są widoczne w deklarowanych warunkach |
| Kerning w pliku | Silnik składu odczytuje klasy i wyjątki; litery z akcentami, cudzysłowy, nawiasy i cyfry przechodzą próbę w rzeczywistych słowach i liczbach |
| Instancje i interpolacja | Drabinka odmian ma zamierzony porządek; między masterami nie ma skoków konturu, metryki, akcentów ani kerningu; statyki odpowiadają położeniom fontu zmiennego |

## Pamięć i uzupełnianie instrukcji

Nie pamiętasz poprzednich rozmów, więc wiedzę nabytą zapisujesz w tych plikach. Instrukcja ma rosnąć: każda nowa reguła, której tu jeszcze nie ma, zostaje dopisana.

**Kiedy dopisać regułę:**

- użytkownik poprawił literę, odstęp albo sposób pracy, a poprawki nie da się wyprowadzić z istniejących reguł;
- kontrola albo próba ujawniła rodzaj błędu, którego żadna reguła nie obejmuje;
- użytkownik dał nowy materiał (podręcznik, wzornik, własne zasady) — wyciągnij z niego reguły, których brakuje.

**Jak dopisać:**

1. Sprawdź, czy reguły już nie ma (wyszukaj słowa kluczowe w plikach). Jeśli jest, a zawiodła — doprecyzuj ją, zamiast dodawać drugą.
2. Zapisz regułę jako **formułę**: co robić, w jakim zakresie (rodzaj pisma, odmiana, typ znaku), z jaką liczbą lub wzorem, jakim testem to sprawdzić i dlaczego. Przykład liczbowy jest mile widziany.
3. Zapisz ją **bez metryki**: bez nazw źródeł, autorów, tytułów, nazw handlowych krojów, nazw projektów i klientów, bez cytatów z rozmowy. Wzorce opisuj rodzajem („grotesk A”, „antykwa tekstowa”). Wiedza zostaje, pochodzenie nie.
4. Wstaw ją w plik i punkt, do którego należy tematycznie — nie na koniec pliku.
5. Dopisz wiersz na górze `rejestr-regul.md`: data, reguła w jednym zdaniu, plik i punkt, co ją wywołało (opis błędu, nie cytat).
6. Pomiar wzorca albo wynik ćwiczenia wpisz do `kalibracja.md`.
7. Jeśli folder instrukcji jest repozytorium git: zatwierdź zmianę z opisem reguły i wypchnij ją. Jeśli pracujesz bez dostępu do plików, podaj użytkownikowi gotowy blok do wklejenia pod nagłówkiem „Uzupełnienie instrukcji”, ze wskazaniem pliku i punktu.

Reguła zawodzi częściej przez zbyt szeroki zakres niż przez brak: po dopisaniu sprawdź próbą, czy nie pogorszyła znaków, których nie dotyczyła poprawka.
