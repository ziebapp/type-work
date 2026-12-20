# Type work — konstrukcja liter, instrukcja w jednym pliku

Złożone automatycznie z plików instrukcji. Odesłania w tekście (np. `geometria-liter.md`, punkt 10) wskazują części tego dokumentu oznaczone komentarzem „plik: …”.

<!-- plik: SKILL.md -->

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

---

<!-- plik: geometria-liter.md -->

# Geometria liter: rodzaj, styl, konstrukcja, korekty optyczne

Wszystkie liczby dotyczą UPM 1000 i odmiany Regular, o ile nie zaznaczono inaczej. Są to zakresy startowe — skalibruj je pomiarem kroju referencyjnego tego samego rodzaju.

## 1. Model kreski

Zanim narysujesz kontur, ustal, jakie narzędzie go „napisało”. Model kreski rozstrzyga, gdzie kreska jest gruba, gdzie cienka i jak wyglądają złącza i zakończenia.

| Model | Narzędzie | Skutek |
|---|---|---|
| Translacja | Pióro szerokie pod stałym kątem (ok. 20–35°) | Oś kontrastu nachylona, przejścia płynne, zakończenia skośne, górne szeryfy skośne |
| Ekspansja | Pióro ostre, grubość z nacisku | Oś pionowa, cienkie włosy, gwałtowne przejścia, grube tylko kreski ciągnięte w dół |
| Monolinia | Rapidograf, pędzel okrągły | Kontrast tylko optyczny (korekcyjny), zakończenia proste lub okrągłe |
| Moduł | Siatka, szablon, wycinanka | Kształty z powtarzalnych elementów; korekty optyczne nadal obowiązują |

## 2. Rodzaje pisma

| Rodzaj | Oś i kontrast | Szeryfy i zakończenia | Proporcje i detale |
|---|---|---|---|
| Renesansowa (humanistyczna, garaldowa) | Oś nachylona w lewo, kontrast niski–umiarkowany | Szeryfy z łukowym przejściem, górne skośne | Wersaliki o klasycznych, zróżnicowanych szerokościach; małe oczko „e”; wydłużenia górne wyższe od wersalików; apertury otwarte |
| Barokowa / przejściowa | Oś prawie pionowa, kontrast większy | Szeryfy bardziej płaskie i ostrzejsze | Szerokości bardziej wyrównane, wyższa minuskuła |
| Klasycystyczna (didone) | Oś pionowa, kontrast skrajny | Szeryfy włosowe bez przejścia, zakończenia kropelkowe | Szerokości ujednolicone, apertury zamknięte, rytm pionowy |
| Egipcjanka (slab) | Kontrast niski | Szeryfy blokowe o grubości bliskiej kresce; odmiana clarendon z przejściem łukowym | Szeroka, stabilna, duża wysokość x |
| Grotesk | Kontrast niewielki, lekkie nieregularności | Zakończenia skośne lub poziome | Apertury raczej zamknięte, „g” często dwupiętrowe, „R” z prostą nogą |
| Neogrotesk | Kontrast minimalny | Zakończenia poziome | Szerokości wyrównane, wysoka minuskuła, apertury zamknięte, spokojna szarość |
| Geometryczna | Kontrast tylko korekcyjny | Zakończenia proste, wierzchołki ostre | „o” bliskie koła (skorygowanego), często jednopiętrowe „a”, wersaliki o proporcjach klasycznych, niższa minuskuła |
| Humanistyczna bezszeryfowa | Kontrast odczuwalny, oś lekko nachylona | Zakończenia cięte skośnie | Szkielet renesansowy, apertury otwarte, dwupiętrowe „a”, prawdziwa kursywa |
| Monospace | Zależnie od stylu | „i l r” z szeryfami wypełniającymi pole | Jedna szerokość: wąskie znaki poszerzane szeryfami, „m w” ściskane; bez kerningu |
| Display / modułowa | Dowolnie | Dowolnie | Reguła modułu jest stylem; czytelność i równa szarość nadal obowiązują |

Nie mieszaj cech rodzajów przypadkiem. Jeśli łączysz (np. grotesk z otwartymi aperturami), zapisz to jako decyzję w karcie DNA.

## 3. Proporcje i grubości — zakresy startowe

| Wymiar | Zakres | Uwagi |
|---|---|---|
| Wysokość x | 430–480 szeryfowe tekstowe, 480–540 bezszeryfowe tekstowe, 420–460 geometryczne klasyczne | Im mniejszy rozmiar docelowy, tym wyższa |
| Wysokość x względem wersalika | 60–75% | Niżej: krój delikatny; wyżej: masywny i czytelny w małym rozmiarze, kosztem miejsca na wydłużenia |
| Wersalik | 660–730 | |
| Wydłużenia górne | 700–780 | W renesansowych wyższe od wersalika o 20–50 |
| Wydłużenia dolne | −180 do −250 | |
| Overshoot łuków | 10–16 (ok. 2–3% wysokości znaku, w krojach tytułowych i geometrycznych do 5%) | Ten sam na górze i przy linii bazowej; rośnie z grubością odmiany |
| Overshoot wierzchołków ostrych | 1,5–2× overshoot łuków | Wierzchołek ścięty potrzebuje mniej |
| Pień minuskuły | 75–95 bezszeryfowe, 65–90 szeryfowe | |
| Pień wersalika | pień minuskuły + 5–12% | Większy znak z tą samą kreską wygląda chudo |
| Stosunek pnia do wysokości x | Regular 1:5–1:6, Bold 1:3–1:4, Light 1:6,5–1:9 | Szybki test, czy odmiana jest tym, czym się nazywa |
| Kreska pozioma w „monolinii” | 82–92% pionowej | Pozioma tej samej grubości wygląda grubiej |
| Maksimum łuku | pień + 2–8% | Łuk osiąga pełną grubość tylko w jednym punkcie |
| Kropka nad i | średnica 1,1–1,3 pnia | Odstęp od pnia rzędu 1–1,5 grubości pnia |
| Znaki diakrytyczne | 80–90% grubości znaku bazowego | |
| Szerokość „o” | zbliżona do wysokości x | „n” nieco węższe od „o” |

## 4. Katalog korekt optycznych

| Zjawisko | Korekta |
|---|---|
| Kształty okrągłe i ostre wyglądają na mniejsze od płaskich | Overshoot poza linię bazową, wysokość x i wersalika |
| Kreska pozioma wygląda grubiej od pionowej | Poziome cieńsze; skosy pośrednio, mierzone prostopadle do kreski |
| Łuk wygląda cieniej niż pień tej samej grubości | Maksimum łuku nieco grubsze od pnia |
| Środek matematyczny wygląda na opadnięty | Poprzeczki H E F, talie B S 8 3, przecięcie X K — powyżej środka; górne części węższe i niższe od dolnych |
| W złączach zbiera się czerń | Kreska dochodząca zwęża się przed złączem (n m h r b d p q a u), w grubych odmianach podcięcia; w ostrych kątach (v w A M N) wcięcie lub pułapka na farbę |
| Przecinające się skosy wyglądają na przesunięte | W X cieńsze ramiona rozsunąć względem siebie, żeby optycznie tworzyły jedną linię |
| Przejście prostej w łuk kołowy wygląda na wybrzuszenie („efekt kości”) | Przejście o narastającej krzywiźnie: uchwyt od strony prostej dłuższy, łuk zaczyna się łagodnie |
| Znak o tej samej szerokości wygląda różnie zależnie od kształtu | Okrągłe szersze od prostokątnych, trójkątne najszersze, otwarte (c e) węższe od zamkniętego o |
| Wiele pni obok siebie zagęszcza znak | m: łuki węższe niż w n; w: węższe niż dwa v; E: ramię środkowe krótsze, dolne najdłuższe |
| Małe elementy giną | Kropki, przecinki, akcenty masywniejsze, niż wynikałoby z grubości pnia |
| Duże i małe znaki obok siebie | Kapitaliki, cyfry, indeksy z kreską dogrubioną do szarości tekstu |
| Symetria wygląda martwo lub krzywo | Dół szerszy od góry (s S z Z x X 2 3 5 8), dolny łuk „e c” wysunięty nieco dalej niż górny |
| Pochylenie zniekształca łuki | Patrz `rodzina-interpolacja.md`, kursywa |

Po każdej korekcie sprawdź efekt w rozmiarze tekstowym. Korekta, którą widać jako korektę, jest za duża.

**Próby do korekt.** Każdą grupę korekt oceniaj w ciągu, który ją ujawnia:

| Element | Co ustalić | Ciągi próby |
|---|---|---|
| Pnie i łuki | Pion mierz na prostym odcinku, z dala od złącza i szeryfa; ciężar boku łuku dobierz osobno | `HOH` `non` `ono` `bod` |
| Poziomy i poprzeczki | Osobno poprzeczka H, krótkie ramię E i poprzeczka e zamknięta między światłami | `HEH` `née` `eae` |
| Skosy | Kreskę mierz prostopadle do jej biegu; ciężar każdego ramienia według kąta; miejsce spotkania kresek w X K N osobno | `AVAVA` `NKN` `vex` |
| Złącza | Zwęź kreskę dochodzącą, zmień przebieg krzywej albo pogłęb wcięcie; poza złączem kontur zostaje płynny | `minimum` `hamburn` `MWM` |
| Wysokość optyczna | Płaskie, okrągłe i ostre zakończenia obok siebie; szeroki płaski łuk i ostry wierzchołek oceniaj osobno | `HOAH` `xovx` `SOSA` |
| Środek optyczny | Masa góry i dołu w B S 8 E H; wysokość poprzeczki i wielkość obu świateł | `B8B` `SOS` `HEH` |
| Akcenty i interpunkcja | Ciężar, wielkość i odległość od litery; akcent względem optycznego środka litery | `Światło` `Łódź` `więź` `„Żółć”` |

Podobna szarość oznacza podobny odbierany ciężar liter o porównywalnej funkcji, nie jednakowy procent czarnej powierzchni: „i”, „m” i „o” mają różne konstrukcje i wyrównanie ich pola zniekształca alfabet. W „minimum” nagromadzenie pionów jest naturalne, ale złącza „m” nie mogą tworzyć czarnych węzłów.

Zabiegi optyczne mają zachować język form kroju. Krój o odwróconym kontraście może mieć ciężkie poziomy, krój szablonowy celowe przerwy — oceniaj konsekwencję tych decyzji w całym zestawie.

## 5. Minuskuła — grupy pokrewieństwa

Rysuj grupami, w tej kolejności. Znak wyjściowy grupy przenosi parametry, ale każdy znak pochodny dostaje własne korekty.

**n → h m u r.** „n” ustala pień, łuk, złącze i szerokość światła. Pałąk odchodzi od pnia zwężony (w Regular do ok. 50–70% grubości, w grubych odmianach głębiej), osiąga pełną grubość po prawej stronie i schodzi w prosty pień. Najwyższy punkt łuku leży na prawo od środka światła. „h” to n z wydłużeniem. „m” ma dwa węższe światła, każde ok. 85–90% światła n. „u” zaczyna się od n obróconego o 180°, co daje spójny łuk, ale na tym się nie kończy: jest nieco węższe, a złącze, zakończenie i ewentualne szeryfy rysuje się od nowa. „r” to pień i początek pałąka; długość ramienia dobierz razem z odsadką, bo prawa strona r zostawia dziurę.

**o → c e.** „o” ustala napięcie krzywych, overshoot i maksimum łuku. Kontur zewnętrzny i wewnętrzny mają różne napięcia; grubość zmienia się płynnie. „c” jest węższe od o, zakończenia wyważone tak, by znak nie przewracał się w prawo; sprawdź parę „cl”, która źle rozstawiona czyta się jak „d”. „e” jest węższe od o, ale szersze od c. Poprzeczka „e” leży nieco powyżej połowy wysokości x, oczko górne mniejsze od dolnego światła, dolne zakończenie sięga odrobinę dalej niż krawędź oczka.

**o + n → b d p q.** Brzuszek nie jest połową o przyklejoną do pnia: jest węższy, a przy pniu kreska chudnie na górze i dole. b d p q różnią się między sobą w krojach pisanych piórem (inne złącza u góry i u dołu); w geometrycznych są bliższe, ale złącza nadal koryguje się osobno.

**i j l.** Proste pnie; „l” ma pień nieco cieńszy niż „I”, a w krojach tekstowych warto je też odróżnić formą (wysokość, ogonek, szeryf). Kropka według tabeli. „j” ma hak, który nie może kolidować z poprzednim znakiem.

**v w y x k z.** Skosy zbiegają się w ostrym kącie — zwężaj ku złączu i podcinaj. Wierzchołki dostają overshoot poniżej linii bazowej. „v” ma szerokość zbliżoną do o. Skosy x i z są cieńsze niż w wersalikach, bo znak jest ciaśniejszy. „w” jest węższe niż dwa v; środkowy wierzchołek bywa niższy lub ścięty. „y” to v z ogonem, w którym dominuje gruby skos. „x”: przecięcie powyżej środka, góra węższa od dołu, cienkie ramiona rozsunięte. „k”: ramię i noga spotykają się przy pniu z zachowaniem światła; noga dłuższa od ramienia. „z”: skos gruby, poziome cieńsze, dół szerszy.

**a s g.** Znaki najtrudniejsze, niosą charakter kroju. „a” jest wąskie i gęste, więc łatwo ciemnieje. Dwupiętrowe „a”: brzuszek zajmuje nieco ponad połowę wysokości, górny łuk jest węższy od brzuszka, pień lekko wystaje poza brzuszek u dołu. „s”: szkielet startowy to dwa okręgi jeden nad drugim, dolny większy; z niego wyprowadza się dwa łuki o przeciwnych kierunkach płynnie połączone rdzeniem; szerokość bywa zbliżona do r; górny łuk mniejszy i węższy od dolnego, oba z overshootem; zakończenia zgodne z „c” i „a”. Kształt rdzenia zależy od rodzaju pisma. W groteskach, neogroteskach i krojach geometrycznych rdzeń jest płaski: w środku biegnie pod małym kątem (bliżej poziomu niż przekątnej), przechodzi w łuki bez prostego odcinka, a jego grubość jest bliska pniowi, najwyżej o kilka procent większa. W krojach pisanych piórem (renesansowe, humanistyczne) rdzeń jest wyraźniej skośny i niesie kontrast. Prosty, stromy, pogrubiony rdzeń w grotesku daje znak, który wygląda na pochylony i wzięty z innego kroju. Zanim zatwierdzisz s i S, pokaż je w próbie obok wzorca tego samego rodzaju. „g”: forma jednopiętrowa wynika z q; dwupiętrowa ma górne oczko z pomniejszonego o (rząd 40–80% jego wielkości), łącznik, pętlę dolną szerszą od oczka i minimalnie grubszą oraz uszko wzięte z zakończenia r, c lub a — krótkie, żeby nie psuło odsadki.

**f t.** Poprzeczki obu leżą na wysokości x lub tuż pod nią i mają grubość kreski poziomej. Poprzeczki f i t leżą na tej samej wysokości. „f” jest ciężkie u góry — równoważy je poprzeczka wysunięta nieco w prawo. Hak „f” i stopka „t” mają pokrewną krzywiznę, ale nie są swoim odbiciem. Hak f to stały problem kolizji — ustal jego wysięg razem z odsadkami i ligaturami.

## 6. Wersaliki

Ustal charakter proporcji: **klasyczne** (O C D G Q szerokie, bliskie kwadratu; E F L B P R S wąskie, ok. połowy kwadratu; M W szerokie) albo **wyrównane** (szerokości zbliżone optycznie, typowe dla grotesków i didone).

- **H → I E F L T.** H ustala pień, światło i szerokość odniesienia; poprzeczka powyżej środka. E jest węższe od H, bo ma otwartą prawą stronę; długości ramion: dolne > górne > środkowe (rząd 200 : 190 : 180), środkowe na wysokości poprzeczki H. F: poprzeczka nieco niżej niż w E, ramiona minimalnie krótsze, żeby znak nie przewracał się w prawo. L: stopa krótsza niż dolne ramię E. T: daszek na tyle szeroki, by znak stał w tej samej przestrzeni co E i H, ale nie szerszy, niż trzeba.
- **O → C G Q D.** O ustala krzywe i overshoot; nawet w kroju geometrycznym nie jest idealnym kołem. C jest węższe od O, a jego górne zakończenie zwykle jest spokrewnione z zakończeniami E. G powstaje z C i bywa minimalnie szersze, bo poprzeczka zagęszcza wnętrze; poprzeczka lub ostroga ma jednoznacznie odróżniać G od C. Q to O z ogonem: krótki ogon oznacza mniej kolizji, długi wymaga kerningu. D jest węższe od O — jego światło ma mieścić podobną ilość bieli; łuk przechodzi w poziome płynnie, cienko przy pniu.
- **B P R.** B ma szerokość zbliżoną do E lub nieco większą; górny brzuszek mniejszy i węższy od dolnego (jednakowe dają wrażenie litery do góry nogami), światła pokrewne światłu D. Brzuszek P ma wielkość pośrednią między małym a dużym brzuszkiem B, bo pod nim jest pustka. R: brzuszek niższy niż w P, żeby zmieścić nogę; noga wychodzi tak, by nie tworzyć ciemnego węzła, i wyznacza później formę K.
- **A V W X Y K M N Z.** Rozkład grubości w skosach — patrz niżej; także w kroju bezszeryfowym skosy koryguje się zgodnie z logiką pióra (w A lewy minimalnie cieńszy, prawy grubszy). Wierzchołki z overshootem, złącza podcięte. A jest szersze od H; poprzeczka nisko, tak by światło trójkąta i światło dolne się równoważyły, w logice spójnej z poprzeczkami E F H. V jest punktem wyjścia dla W, Y, M i dla szerokości U. W: nie dwa V — białe trójkąty mają być czytelne, dolny może być większy. Y: szerokość bliska O, pień ⅓–½ wysokości wersalika. M: nieco szersze od O; żeby nie ciemniało, poszerz lub podnieś środkowe V, pocień pnie albo je rozchyl. N: nieco węższe od O; skos przesunięty tak, by dolny trójkąt bieli był większy od górnego; w kontrastowych krojach skos gruby, pnie cienkie. K: szerokość jak R, dół większy od góry; noga może wychodzić z ramienia, a nie z pnia. X: przecięcie na wysokości poprzeczki H, dół szerszy, cieńsze ramię rozsunięte. Z: podstawa szersza od daszka.
- **S U J.** S: szkielet z dwóch okręgów, dolny większy; nie jest powiększonym s. U: szerokość i wysokość ramion od V, dolny łuk od O; w kontrastowych krojach lewa kreska gruba, prawa cienka. J: pień od I, zakończenie spokrewnione z C; ogon nad linią bazową nie może odpychać poprzedniej litery, a schodzący poniżej nie może być długi.

**Rozkład grubości w skosach (kroje z kontrastem):** grube są kreski biegnące z lewej góry w prawy dół (\\), cienkie biegnące z lewego dołu w prawą górę (/). A: lewa cienka, prawa gruba. V: lewa gruba, prawa cienka. W: gruba–cienka–gruba–cienka. M: pień lewy cienki, skos gruby, skos cienki, pień prawy gruby. N: pnie cienkie, skos gruby. X Y K: gruba kreska \\. Wyjątek: Z i z mają skos gruby, poziome cienkie.

## 7. Cyfry, interpunkcja, znaki

Cyfry i znaki mają szarość minuskuły i nie wybijają się z tekstu. Każdy wywodzi się z liter już narysowanych.

- **Cyfry.** 0: węższe i lżejsze od O, o minimalnie innej wysokości; przekreślenie lub kropka w środku koliduje z Ø. 1: od l, z chorągiewką i ewentualnie stopką, żeby nie myliło się z l. 2: haczyk od górnego łuku S, szyja cieńsza (jak skos Z), podstawa szersza od góry. 3: dwa brzuszki, dolny większy, albo forma z płaskim daszkiem i skosem. 4: od 1; forma otwarta zmniejsza ciemną plamę. 5: brzuszek od 3, daszek połączony cieńszą kreską pionową lub lekko skośną. 6: brzuszek z pomniejszonego o; 9 to obrócona 6 po korekcie, żeby nie była ciężka u góry. 7: nie ma podstawy — stabilizuje ją skos lekko grubiejący ku dołowi. 8: dwa okręgi, dolny szerszy i wyższy, z podcięciem w talii; w szeryfowych wyprowadzana z S. Cyfry wersalikowe bywają nieco niższe od wersalika; nautyczne mają własny rysunek, nie skalę.
- **Tabelaryczne i proporcjonalne.** Tabelaryczne: wszystkie tej samej szerokości (ok. 550–620), znak wyśrodkowany optycznie, „1” ze stopką wypełniającą pole. Proporcjonalne: szerokości własne, kerning dozwolony.
- **Kropka i przecinek.** Kropka to kropka znad i, nieco powiększona. Przecinek to kropka z ogonkiem w lewo, wysoki na ok. dwie kropki. W dwukropku i średniku górna kropka stoi w okolicy wysokości x.
- **Apostrof i cudzysłowy.** Apostrof wywodzi się z przecinka, jest nieco mniejszy i stoi przy linii wersalika. Cudzysłowy pojedyncze i podwójne powstają z niego (kształty 6 i 9). Polskie: „ ” oraz » «.
- **Wykrzyknik i pytajnik.** Wykrzyknik: kreska zwężająca się ku kropce, odstęp równy mniej więcej wysokości kropki, sięga linii wersalika; kropka może być minimalnie mniejsza od zwykłej. Pytajnik: haczyk wyprowadzony z 2; kropka pod końcem haczyka albo w osi optycznej znaku.
- **Łącznik i pauzy.** Łącznik: szerokość bliska „i”, w optycznym środku wysokości x. Półpauza ma mniej więcej szerokość H, pauza dwie półpauzy; obie na wysokości łącznika. Pauzy często dostają zerowe odsadki, żeby kilka z rzędu łączyło się w linię.
- **Nawiasy.** Sięgają od linii wydłużeń górnych (lub tuż ponad) do linii wydłużeń dolnych, są nieco lżejsze od liter i wąskie. W klamrach górna połowa jest minimalnie krótsza od dolnej.
- **@ & #.** @ buduje się z jednopiętrowego a (dwupiętrowe zalewa się w grubych odmianach); obieg zaczyna się u dołu pnia i idzie przeciwnie do ruchu wskazówek; znak może sięgać od linii wersalika do wydłużeń dolnych. & ma grubość minuskuły i cyfr. # stoi przy cyfrach i przy słowach bez odstępu — sprawdź obie sytuacje.
- **Znaki działań (+ − × ÷ =).** Mają wspólną szerokość pola i wspólną oś poziomą i pionową; projektuj je nałożone w jednym polu. Minus to pozioma kreska plusa. Kreski znaku równości leżą symetrycznie nad i pod osią poziomą. Kropki dzielenia stoją na osi pionowej plusa i mieszczą się w jego wysokości. Mnożenie ma ten sam środek co plus; długość jego ramion dobierz w próbie tak, żeby znak wyglądał na równy plusowi. Oś pozioma leży w połowie wysokości cyfr wersalikowych; przy cyfrach tabelarycznych pole znaków działań ma szerokość cyfry.
- Warianty interpunkcji do wersalików udostępnij funkcją `case`.

## 8. Polskie znaki

Pełne reguły diakrytyki — wszystkie znaki, formy wymagane przez poszczególne języki i weryfikacja — są w `diakrytyka.md`. Poniżej skrót dla polszczyzny i najczęstszych akcentów.

- **Kreska (ć ń ó ś ź)** jest bardziej stroma niż akcent ostry w krojach zachodnich i stoi nieco na prawo od osi optycznej znaku. W wersalikach bywa bardziej płaska, żeby zmieścić się w interlinii — nie może jednak wyglądać jak inny znak.
- **Ogonek (ą ę)** jest częścią litery, nie doklejonym przecinkiem: wychodzi płynnie z kształtu. W „ą” z prawej stopy pnia, w „ę” z dolnego łuku przy jego prawym końcu, w Ą z prawej nogi, w Ę z końca dolnego ramienia. Nie wysuwa się wyraźnie poza prawą krawędź znaku i nie schodzi poniżej wydłużeń dolnych.
- **Ł ł:** ukośnik przecina pień powyżej połowy wysokości znaku (w „ł” w okolicach górnej części wysokości x, w „Ł” w połowie lub tuż nad nią), jest dłuższy po prawej stronie; jego grubość zbliżona do kreski poziomej. Zmierz położenie w kroju referencyjnym. Wymaga kerningu.
- **ż Ż:** kropka tej samej wielkości co nad i; nad wersalikiem może być spłaszczona.
- Akcenty buduj z komponentów i kotwic (`top`, `bottom`, `ogonek`), żeby ich położenie było spójne i dziedziczyło się w masterach.

**Pozostałe akcenty (łacina rozszerzona).**

- Akcenty nad wersalikami to osobny rysunek: zwykle bardziej płaskie, z własnym położeniem i odstępem. Nie mogą jednak różnić się od minuskułowych tak, by wyglądały na inny znak.
- Akcenty górne projektuj w jednej strefie o stałych granicach, wspólnej dla wszystkich liter tej samej wysokości. Nie wypełniają jej jednakowo: daszek i karon sięgają górnej granicy, tylda kończy się niżej, kropki dierezy najniżej — w kroju szeryfowym tekstowym wierzchołek dierezy leży niżej od wierzchołka daszka o rząd 5–6% wysokości korpusu. Wysokości trzymaj jako parametry, nie ustawiaj ich okiem znak po znaku.
- Nad wąską literą (i, I) akcent szerszy od litery dostaje węższy wariant jako osobny komponent; pole znaku zostaje takie jak litery bazowej (odsadki: `odsadki-kerning.md`, punkt 2).
- Akut i grawis: dolny koniec nie stoi nad osią litery — akut jest przesunięty w prawo, grawis w lewo. Cyrkumfleks i karon stoją w osi; karon to odwrócony cyrkumfleks z poprawionym światłem wewnętrznym.
- Przy ď ť ľ Ľ karon ma formę pionowego znaku podobnego do apostrofu: mniejszy, cieńszy i przysunięty do litery tak blisko, by nie czytał się jako apostrof.
- Brewis: dolna połowa spłaszczonego okręgu, o wadze cyrkumfleksu. Diereza: dwie kropki z odstępem rzędu grubości pnia „i”, na stałej wysokości we wszystkich minuskułach. Tylda: wąskie, leżące S, krótsze niż szerokość n, w osi.
- Cedylla: haczyk wyprowadzony z dolnej części 5, połączony z literą; wariant w formie przecinka pozostaje odłączony. Cedylla idzie w lewo, ogonek w prawo i zawsze jest przyłączony.

## 9. Kontur Béziera

- Węzły w punktach skrajnych w poziomie i pionie; uchwyty w tych węzłach dokładnie poziome lub pionowe.
- Minimalna liczba węzłów: ćwiartka łuku to jeden segment. Segment nie zawiera przegięcia — w miejscu przegięcia (rdzeń S) stoi węzeł gładki z uchwytami współliniowymi.
- Uchwyty nie krzyżują się i nie wychodzą poza punkt przecięcia stycznych. Napięcie (długość uchwytu / odległość węzła od przecięcia stycznych): koło 0,552; łuki humanistyczne 0,55–0,58; grotesk 0,58–0,66; formy kwadratowe 0,75–0,85. W całym kroju jedno napięcie dla konturów zewnętrznych pokrewnych łuków i jedno, osobno dobrane w próbie, dla wewnętrznych.
- **Napięcie łuku jako pomiar porównawczy.** Poprowadź prostą od środka cięciwy łuku (M) do przecięcia stycznych w jego końcach (K) i zmierz, w którym miejscu tej prostej przechodzi krzywa: 0 = cięciwa (fazka), ok. 0,41 = ćwiartka koła, 1 = ostry narożnik w K. Ta miara nie zależy od liczby węzłów w łuku i pozwala porównać łuki o różnej budowie. Łuki tej samej roli (np. górne zewnętrzne łuki n h m u, łuki wewnętrzne oczek) mają w kroju zbliżone napięcie; rozrzut większy niż kilka setnych w obrębie roli to kandydat do harmonizacji.
- **Harmonizacja po poprawce:** (1) wyrównaj krzywiznę po obu stronach węzła gładkiego między dwoma łukami, (2) wyrównaj napięcie łuków tej samej roli, (3) dopasuj uchwyty tak, by kształt został jak najbliżej poprawki projektanta. Harmonizacja nie przesuwa węzłów w punktach skrajnych ani wysokości; jej siłę można zmniejszyć, gdy zmienia rysunek bardziej, niż chce projektant. Kontrola: `narzedzia/kontrola_konturu.py --tylko krzywizna,zalamania`.
- Proste są prostymi: bez uchwytów, dokładnie pionowe i poziome tam, gdzie mają takie być.
- **Ciągłość krawędzi przez linie stref.** Krawędź pnia lub boku, która przechodzi przez linię bazową, wysokość x albo wysokość wersalika (węzeł stoi tuż przy linii, ±2% wysokości x), biegnie dalej bez uskoku. Test: przesunięcie poziome krawędzi powyżej i poniżej takiego węzła ≤ 3 j. (UPM 1000); większe to schodek widoczny w dużym rozmiarze, zwykle po przesunięciu jednego węzła przy dopasowaniu wysokości.
- Węzły gładkie mają uchwyty współliniowe; narożniki są narożnikami świadomie.
- Współrzędne całkowite, bez punktów zdublowanych, bez uchwytów zerowej długości, bez mikroodcinków po operacjach boolowskich — po każdym łączeniu kształtów uruchom czyszczenie i obejrzyj podgląd węzłów.
- Punkt startowy konturu w powtarzalnym miejscu (np. lewy dolny węzeł) — to warunek interpolacji.
- Wszystkie kontury zamknięte. Żadnych zabłąkanych punktów ani resztek poza znakiem (objaw: nienaturalnie szeroka odsadka) i żadnych mikrokonturów po usuwaniu nakładek (objaw: biała szczelina w znaku) — wykrywaj je progiem pola powierzchni.

## 10. Konstrukcja w kodzie

- Każdy znak to funkcja parametrów z karty DNA. Ta sama funkcja wywołana z parametrami Light i Black daje mastery zgodne punktowo z samej konstrukcji.
- Dwie metody: kontur bezpośredni (węzły liczone z parametrów) dla znaków prostych i modułowych; szkielet z modelem kreski (oś + funkcja grubości zależna od kierunku) dla znaków pisanych. Po ekspansji szkieletu sprowadź wynik do konturu z węzłami w ekstremach.
- Elementy powtarzalne (szeryf, zakończenie, łuk, złącze) to wspólne funkcje, nie kopie.
- Podgląd węzłów (znak z naniesionymi węzłami i uchwytami) generuj automatycznie po każdej przebudowie.
- Próba nakładkowa: znaki, które dzielą część kształtu, wyrenderuj nałożone na siebie w jednym obrazie, każdy innym kolorem — n na r i na h, I na pniu H, licznik na mianowniku i wszystkie cyfry ułamków razem, cudzysłów otwierający na zamykającym, wszystkie akcenty górne nad literą bazową. Części wspólne mają się pokrywać dokładnie, a każda różnica ma być zamierzona i nazwana (r nie jest obciętym n: złącze pałąka leży w nim gdzie indziej).
- Przy odtwarzaniu wzoru z grafiki nakładaj kontur na wzór i licz zgodność, ale ostateczny kontur ma być obrysowany, nie wektoryzowany automatycznie: gdzie we wzorze jest prosta, w konturze jest prosta, a łuk to krzywa regularna z dwóch, najwyżej trzech węzłów.
- Znak dorabiany do istniejącego zestawu (brakujący we wzorze) bierze detale z liter już narysowanych: zakończenia skosów, kształt szeryfów, grubości, napięcie łuków. Litera, która ma własne, „obce” zakończenia, wygląda na wziętą z innego kroju — porównaj ją w próbie nakładkowej z najbliższą krewną (Z z N i K, J z U, G z C).
- Po narysowaniu lub poprawieniu krzywych wyrównaj krzywiznę w węzłach gładkich (harmonizacja): po obu stronach węzła krzywizna ma być jednakowa, inaczej w łuku widać „łokieć”, choć uchwyty są współliniowe.

## 11. Odtwarzanie kroju z materiałów archiwalnych

Dotyczy rewitalizacji krojów z epoki metalu: z rysunków produkcyjnych, wzorników i odbitek.

- Rysunek produkcyjny pokazuje kształt przed przyrostem farby, odbitka typograficzna — po nim, wyraźnie grubszy. Kontur bierz z rysunków, a grubość docelową i szarość z odbitek: zdigitalizuj rysunek bez zmian, potem dokładaj grubość małymi krokami i porównuj próbę w rozmiarze tekstowym z odbitką, aż szarość się zgodzi; dopiero wtedy dopracuj kontury. Z powiększonej odbitki małego pisma nie odtwarzaj detali.
- Każdy stopień pisma był osobnym rysunkiem. Jeden master powstaje z rysunków jednego stopnia: nie składaj go ze znaków różnych stopni i nie uśredniaj konturów. Gdy rozmiar docelowy leży między dwoma stopniami, są dwie drogi do rozstrzygnięcia z użytkownikiem: jeden master ze stopnia bliższego albo dwa mastery i oś rozmiaru optycznego.
- Nieregularności wzoru (część szeryfów zakończona okrągło, część prosto; pojedyncze grubsze szeryfy; narożniki raz z przejściem, raz bez) to decyzje projektanta. Zapisz je jako nazwane wyjątki, nie sprowadzaj do jednego parametru.
- Wypisz cechy wymuszone przez technologię źródła i przy każdej ustal z użytkownikiem, czy zostaje. W krojach z maszyn odlewających całe wiersze są to: kursywa albo odmiana gruba o szerokościach antykwy (dwie odmiany odlewane z jednej matrycy), „f” z krótkim hakiem i znaki bez nawisów (maszyna nie pozwalała na podcięcia), skrócone wydłużenia dolne, pułapki farbowe w małych stopniach.
- Rysunki bywają wykonane w odbiciu lustrzanym — sprawdź orientację przed pomiarem.

## 12. Równowaga S i s (pomiar z obrazu)

S wygląda na krzywe — „ucieka górą w bok” — gdy górna część jest przesunięta względem dolnej. Zmierz na wyrenderowanym znaku, w procentach szerokości znaku:

1. o ile lewy skraj górnej części jest cofnięty względem lewego skraju dolnej (dolna lewa końcówka ma wystawać),
2. o ile prawy skraj górnej części jest cofnięty względem prawego skraju dolnego brzuszka,
3. stosunek szerokości górnej części do dolnej.

Wartości z pomiaru trzech rodzin grotesków, od najcieńszej odmiany do grubej: cofnięcie z lewej 2,5–5% (zwykle ok. 3,8%), z prawej 2–5%, szerokość góry 0,91–0,95 dołu, środek pudełka góry w granicach ±1% od środka dołu.

Gdy cofnięcie z lewej jest bliskie zera przy normalnym cofnięciu z prawej (np. 0,4% i 3,8%), litera ucieka górą w lewo. Poprawka: cofnij lewy bok górnego brzuszka — węzły boku razem z uchwytami, zanikająco do osi znaku i do połowy wysokości — a dołu nie ruszaj. Przesuwanie samej dolnej końcówki do środka pogarsza sprawę: góra zaczyna wystawać jeszcze mocniej.

Przesuwasz cały bok brzuszka, nie sam obrys: węzeł zewnętrzny i węzeł brzegu światła na tej samej wysokości dostają to samo przesunięcie, a zanik do osi znaku zaczyna się dopiero za brzegiem światła. W cienkiej odmianie oba węzły leżą blisko siebie i wychodzi to samo; w grubej kreska zajmuje dużą część drogi do osi i przy zaniku liczonym od zewnętrznego skraju brzeg światła dostaje mniej — bok chudnie (przykład: o 10 j. przy kresce 250). Po korekcie porównaj przesunięcia obu węzłów w każdej odmianie.

Wdrożenie w rodzinie: poprawkę zapisz jako regułę z wartością docelową (np. cofnięcie z lewej 3,6% szerokości), nie jako przesunięcie o stałą liczbę jednostek — reguła sama wylicza przesunięcie dla każdego znaku i odmiany (przykład: przy tym samym celu „s” 28 j., „S” 10 j.) i nie robi nic tam, gdzie cel jest już spełniony. Po wdrożeniu zmierz jeszcze raz z obrazu pliku wynikowego i podaj projektantowi, które odmiany rodziny mają nadal starą równowagę: odmiana wyjściowa jest jego rysunkiem i zmienia się ją tylko za zgodą.

Ogólniej: uwagę o położeniu jednego elementu w znaku dwukondygnacyjnym (S s B 8 3 a g) najpierw sprawdź pomiarem równowagi całego znaku. Jeśli da się ją odczytać na dwa sposoby, pokaż oba warianty obok siebie, zanim zmienisz kontur.

---

<!-- plik: diakrytyka.md -->

# Diakrytyka: kształt, kierunek, położenie i formy właściwe dla języka

Znak diakrytyczny jest w swoim języku pełnoprawną literą. Czytelnik tego języka rozpoznaje błąd natychmiast: ogonek doklejony jak przecinek, cedylla tam, gdzie ma być przecinek, daszek nad „ľ”, kropka zjedzona przez ligaturę. Kod Unicode nie rozstrzyga formy — rozstrzyga język. Dlatego diakrytykę projektuje się i sprawdza językami, nie tabelą znaków.

Czytaj ten plik, gdy rysujesz albo poprawiasz znaki z akcentami, gdy rozszerzasz zestaw o nowy język i przed oddaniem każdego fontu, który ma obsługiwać coś więcej niż podstawową łacinę.

## Spis treści

1. Zasady ogólne
2. Znaki nad literą
3. Znaki pod literą i przyłączone
4. Przekreślenia i litery szczególne
5. Języki: co jest naturalne, czego wymaga język
6. Funkcje językowe w foncie
7. Weryfikacja

## 1. Zasady ogólne

- **Forma według języka.** Ten sam kod bywa rysowany różnie (ş z cedyllą w tureckim, ș z przecinkiem w rumuńskim; karon nad „č”, pionowy znak przy „ď”). Ustal listę języków w karcie DNA i dla każdego przejdź punkt 5.
- **Akcent należy do litery.** Stoi w jej osi optycznej, nie w środku pudełka: nad „D” i „R” oś leży na lewo od środka, nad „c” lekko na prawo. Ma jej szarość (kreska akcentu 80–90% kreski litery) i jej język form (zakończenia cięte tak jak w literach).
- **Jeden kąt, jedna strefa.** Akcenty tego samego rodzaju mają ten sam kąt nad wszystkimi literami tej samej wysokości i stoją w jednej strefie o stałych granicach. Rozrzut kąta akutu większy niż kilka stopni to błąd. **Kąt jest stały także w osiach rodziny:** akut, grawis, podwójny akut i każdy akcent skośny mają w najcieńszej i najgrubszej instancji (i w narożnikach osi szerokości) ten sam kąt ±3°. Różne kąty w masterach dają w instancjach pośrednich akcent, który obraca się razem z grubością (przykład: 53° → 43°). Test: `diakrytyki.py` na instancjach z narożników osi, porównanie kątów.
- **Wersaliki mają własne akcenty**: bardziej płaskie, bliżej litery, żeby zmieścić się w interlinii — ale nie tak inne, żeby wyglądały na inny znak. Sprawdź najwyższy znak z akcentem (wersalik z kółkiem, akutem, podwójnym akutem; „ĺ”) wobec obszaru obcinania w metrykach: akcent wystający ponad ten obszar jest ucinany w części programów.
- **Odstęp od litery** jest stały w obrębie rodzaju akcentu i nie mniejszy niż ok. jedna szósta grubości pnia; w zmierzonych krojach tekstowych minuskuła ma 45–80 jednostek (UPM 1000). **Odstęp nie rośnie z grubością:** w odmianie najgrubszej jest równy albo mniejszy niż w najcieńszej, bo akcent i litera pogrubiają się na zewnątrz i biel między nimi optycznie rośnie. Akcent pogrubiaj w górę i na boki, nie w stronę litery. Test: odległość dołu akcentu od góry litery w najcieńszej i najgrubszej instancji dla każdego rodzaju akcentu; wartość w grubej większa niż w cienkiej to błąd.
- **Buduj z komponentów i kotwic**, a formę przyłączoną (ogonek, cedylla) rysuj dla konkretnej litery: połączenie z „a” jest inne niż z „e”.
- **Oceniaj w słowach danego języka**, w rozmiarze tekstowym i przy ciasnej interlinii. Ciągi próby są w punkcie 7.

## 2. Znaki nad literą

| Znak | Kształt i kierunek | Położenie | Proporcje i pułapki |
|---|---|---|---|
| Akut (á é í ó ú ý) | Kreska wznosząca się w prawo; cięższy koniec u góry, lżejszy u dołu | Dolny koniec nad osią litery albo tuż na lewo od niej; całość lekko na prawo | Kąt 45–60° do poziomu w krojach tekstowych; w kroju bezszeryfowym góra grubsza od dołu o 10–35%, w szeryfowym nawet dwukrotnie. Poniżej 30° wygląda jak makron, powyżej 80° jak apostrof |
| Kreska polska (ć ń ó ś ź) | Jak akut, ale bardziej stroma i bliżej litery | Dolny koniec nad osią litery, całość nieco na prawo | Jeśli krój ma jeden znak dla akutu i kreski, weź kąt z górnej części zakresu; jeśli dwa — kreska stromsza o 10–20°. W wersalikach może być bardziej płaska |
| Grawis (à è ì ò ù) | Lustro akutu: wznosi się w lewo, cięższy koniec u góry | Dolny koniec nad osią albo tuż na prawo | Ten sam kąt co akut, odbity |
| Podwójny akut (ő ű) | Dwa równoległe akuty | Para w osi litery | Kąt i wysokość jak w akucie tego kroju, kreski nieco cieńsze i ciaśniej niż dwa osobne akuty; nie może się mylić z dierezą |
| Cyrkumfleks (â ê î ô û) | Daszek, wierzchołek u góry | W osi | W kroju z kontrastem lewe ramię cieńsze, prawe grubsze |
| Karon (č š ž ř ě ň) | Odwrócony daszek, wierzchołek u dołu | W osi optycznej litery | Nie jest obróconym cyrkumfleksem: światło wewnętrzne poprawione, w kroju z kontrastem grubsze lewe ramię; zwykle nieco bardziej płaski i szerszy |
| Karon pionowy (ď ť ľ Ľ) | Krótki pionowy lub lekko skośny znak przy literze, podobny do apostrofu | Po prawej stronie wydłużenia, na wysokości jego górnej części | Mniejszy, cieńszy i bliżej litery niż apostrof, wyższy niż szerszy. Daszek nad „ď ť ľ” to błąd; Ď i Ť mają zwykły karon nad literą, Ľ — pionowy |
| Brewis (ă ğ ŭ) | Dolna połowa spłaszczonego okręgu, otwarta u góry | W osi | Waga cyrkumfleksu; nie może być spiczasty (mylony z karonem) |
| Kółko (å ů) | Mały pierścień | W osi; nad wersalikiem może dotykać wierzchołka litery | Kreska lżejsza od litery, światło otwarte w małym rozmiarze |
| Kropka (ż ė ċ ġ, i j) | Kropka z „i” | W osi | Ta sama wielkość co nad „i”; nad wersalikiem może być spłaszczona |
| Diereza i umlaut (ä ë ï ö ü) | Dwie kropki | W osi, na stałej wysokości | Odstęp między kropkami rzędu grubości pnia; kropki nie większe niż nad „i”. Nad „i” węższy wariant zamiast poszerzania pola |
| Tylda (ã õ ñ) | Leżące „S”, dwa wyraźne zakręty | W osi | Węższa niż litera (60–75% szerokości „n”); płaska kreska zamiast fali to błąd |
| Makron (ā ē ī ū) | Pozioma kreska | W osi | Grubość kreski poziomej kroju, szerokość ok. dwóch trzecich litery |

## 3. Znaki pod literą i przyłączone

| Znak | Kształt i kierunek | Położenie | Pułapki |
|---|---|---|---|
| Ogonek (ą ę į ų) | Przyłączony; wychodzi płynnie z litery, schodzi w lewo w dół i **otwiera się w prawo** (koniec skierowany w prawo) | W „ą” z prawej stopy pnia; w „ę” z dolnego łuku przy jego prawej części; w „Ą” z prawej nogi; w „Ę” z końca dolnego ramienia. Nasada w 50–70% szerokości „ę” i 60–90% szerokości „ą” | Nie jest odbitą cedyllą ani doklejonym przecinkiem. Nie wysuwa się wyraźnie poza prawą krawędź znaku i nie schodzi poniżej wydłużeń dolnych. Litera pod ogonkiem jest identyczna z literą bez ogonka |
| Cedylla (ç ş) | Przyłączona; krótka szyjka w dół i haczyk **otwarty w lewo** (jak dół cyfry 5) | Pod środkiem litery albo lekko na prawo od niego | Kierunek przeciwny niż w ogonku. Wariant odłączony w formie przecinka jest dopuszczalny tylko tam, gdzie język go oczekuje |
| Przecinek pod literą (ș ț, ģ ķ ļ ņ) | **Osobny** znak w kształcie małego przecinka | Pod środkiem litery; pod „ț” pod pniem i łukiem stopy | Nie może być przyłączony ani mieć kształtu cedylli. Ma **budowę przecinka interpunkcyjnego tego kroju** (główka i zwężający się ogon), zmniejszoną; krótka kreska w kształcie akutu to błąd. Test: `ȘșȚț ķļņ` obok przecinka w tekście, w najcieńszej i najgrubszej odmianie. Małe „ģ” ma przecinek obrócony o 180° **nad** literą, bo dół zajmuje wydłużenie |
| Kropka pod literą | Kropka z „i” | W osi | Odstęp od litery jak nad „i” |

**Ogonek w odmianach grubych przylega do nogi.** W odmianach od półgrubej wzwyż prawy górny punkt nasady ogonka leży na prawej krawędzi nogi lub pnia na linii bazowej (ą ų Ą Ų; w „ę” na krawędzi łuku), tak że ogonek licuje się z literą i nie wystaje w bok. Test: różnica x między prawym górnym punktem nasady a prawą krawędzią nogi w każdym masterze 0 ±1 j.; potem w instancjach pośrednich (np. 600 i 700 przy masterach 400 i 800), bo różne położenie nasady w masterach daje w nich wystającą albo cofniętą krawędź — wtedy wyrównaj nasadę w obu masterach albo dodaj master pośredni.

W językach rdzennych Ameryki Północnej ogonek stoi pod **środkiem** litery; w polskim i litewskim wychodzi z prawej części znaku. Jeden krój może potrzebować obu form.

## 4. Przekreślenia i litery szczególne

- **Ł ł:** ukośnik wznoszący się w prawo, przecina pień powyżej połowy wysokości (w „ł” w górnej części wysokości x), dłuższy po prawej stronie, o grubości kreski poziomej. Za płaski czyta się jak przekreślenie „t”, za stromy ginie w pniu.
- **Ø ø:** kreska od lewego dołu do prawej góry przez środek litery, lekko wystająca poza kontur z obu stron, cieńsza od kreski litery; w grubych odmianach bywa przerwana w świetle.
- **Đ đ, Ð:** w „đ” krótka poprzeczka przecina wydłużenie między wysokością x a jego górą, dłuższa po prawej; w „Đ” krótka poprzeczka przez lewy pień w połowie wysokości.
- **Ħ ħ:** w „ħ” poprzeczka przez wydłużenie powyżej wysokości x; w „Ħ” przez oba pnie powyżej poprzeczki litery.
- **ß ẞ:** małe ma wysokość wydłużenia górnego i nie schodzi pod linię bazową (chyba że w kursywie); wielkie jest osobnym rysunkiem o szerokości większej niż „B”.
- **ð þ:** „ð” to oczko „o” z łukowatym wydłużeniem pochylonym w lewo i krótką poprzeczką; „þ” ma pień z wydłużeniem górnym i dolnym oraz brzuszek na wysokości x.
- **ı İ:** litera bez kropki i wersalik z kropką — para dla języków, w których kropka rozróżnia głoski.
- **Æ æ, Œ œ:** litery, nie ligatury ozdobne; wspólna kreska środkowa, szarość jak sąsiednie litery.
- **Punkt między l·l:** kropka na połowie wysokości x (w wersalikach na połowie wersalika), wyśrodkowana między literami bez dodatkowego odstępu.

## 5. Języki: co jest naturalne, czego wymaga język

| Język | Znaki | Na co patrzy czytelnik |
|---|---|---|
| Polski | ą ć ę ł ń ó ś ź ż | Kreska stroma i blisko litery; ogonek wyrastający z litery, otwarty w prawo; ukośnik „ł” czytelny w małym rozmiarze; kropka „ż” jak nad „i” |
| Czeski | á č ď é ě í ň ó ř š ť ú ů ý ž | Karon w osi optycznej; pionowa forma przy „ď ť”; kółko nad „ů” otwarte; akut dłuższy i wyraźny (znak długości) |
| Słowacki | á ä č ď é í ĺ ľ ň ó ô ŕ š ť ú ý ž | Jak czeski, do tego pionowy karon przy „ľ Ľ”, akut nad „ĺ ŕ” (nad „ĺ” wysoko — sprawdź obcinanie), cyrkumfleks „ô” |
| Węgierski | á é í ó ö ő ú ü ű | „ő ű” wyraźnie różne od „ö ü” w małym rozmiarze; podwójny akut równoległy do akutu |
| Rumuński | ă â î ș ț | Przecinek pod „ș ț”, osobny; cedylla w tym miejscu jest błędem; brewis okrągły |
| Turecki, azerski | ç ğ ı İ ö ş ü | Cedylla przy „ç ş” przyłączona; „ı” bez kropki, „İ” z kropką; ligatura „fi” nie może zjadać kropki |
| Niemiecki | ä ö ü ß ẞ | Kropki umlautu blisko litery i blisko siebie; „Ä Ö Ü” mieszczą się w interlinii; „ß” nie myli się z „B” |
| Francuski | à â æ ç é è ê ë î ï ô œ ù û ü ÿ | Akut i grawis jako para lustrzana o tym samym kącie; akcenty nad wersalikami obecne; cedylla pod środkiem „c”; „œ” jako litera |
| Hiszpański | á é í ñ ó ú ü ¡ ¿ | Tylda „ñ” falista; „¡ ¿” opuszczone pod linię bazową, z wariantem do wersalików |
| Portugalski | á â ã à ç é ê í ó ô õ ú | Tylda nad „ã õ” w osi; cedylla przyłączona |
| Kataloński | à ç è é í ï ŀ ò ó ú ü | Punkt w „l·l” bez dziury w słowie |
| Włoski | à è é ì ò ù | Grawis i akut rozróżnialne nad „e” |
| Niderlandzki | á é ë í ĳ ó ö ú ü | „ij” jako para; w akcentowanym „íj́” akut nad obiema literami, „j” bez kropki |
| Duński, norweski | æ ø å | Kreska „ø” przez środek; kółko „å” nie zlewa się z literą w minuskule |
| Szwedzki, fiński | å ä ö | Kropki i kółko na jednej wysokości wizualnej |
| Islandzki | á ð é í ó ú ý þ æ ö | Formy „ð” i „þ” zgodne z punktem 4 |
| Litewski | ą č ę ė į š ų ū ž | Ogonek jak w polskim; kropka „ė” jak nad „i”; makron „ū” |
| Łotewski | ā č ē ģ ī ķ ļ ņ š ū ž | Przecinek pod literą (nie cedylla); „ģ” z odwróconym przecinkiem nad literą; makrony równej szerokości |
| Estoński | ä ö õ ü š ž | Tylda „õ” falista |
| Chorwacki, bośniacki, serbski łaciński | č ć đ š ž | „ć” i „č” wyraźnie różne; poprzeczka „đ” |
| Maltański | ċ ġ ħ ż | Kropka nad „ċ ġ ż”; poprzeczka „ħ Ħ” |
| Esperanto | ĉ ĝ ĥ ĵ ŝ ŭ | Cyrkumfleks nad wydłużeniem „ĥ”, „ĵ” bez kropki, brewis „ŭ” |
| Walijski | â ê î ô û ŵ ŷ | Cyrkumfleks nad szerokim „ŵ” w osi |

Języki ze znakami piętrowymi (wietnamski) i z diakrytyką spoza tej tabeli wymagają osobnego opracowania: zanim zaczniesz, zmierz dwa kroje zaprojektowane dla tego języka i dopisz reguły tutaj.

## 6. Funkcje językowe w foncie

Forma zależna od języka przy tym samym kodzie znaku wymaga podmiany w funkcji lokalizacji (`locl`):

- rumuński i mołdawski: starsze kody „ş ţ” z cedyllą podmieniane na formy z przecinkiem;
- turecki, azerski, krymskotatarski: „i” zachowuje kropkę w kapitalikach i w wersalikach daje „İ”; ligatury z „i” wyłączone albo z kropką;
- polski: wariant kreski, jeśli krój ma osobny akut zachodni;
- niderlandzki: akut nad „ij”;
- kataloński: „l·l” z punktem bez odstępu.

Sprawdź w pliku wynikowym, że podmiana działa: złóż próbę z ustawionym językiem i bez niego.

## 7. Weryfikacja

**Pomiar.** Uruchom na pliku wynikowym:

```
python3 narzedzia/diakrytyki.py FONT.otf --jezyki pl,cs,sk,hu,ro,tr
```

Bez `--jezyki` skrypt sprawdza wszystkie języki z punktu 5. Mierzy z konturów:

| Kontrola | Co wykrywa |
|---|---|
| Kąt i kierunek akutu, grawisu, podwójnego akutu | akcent pochylony w złą stronę, za płaski, prawie pionowy, rozrzut kąta między literami |
| Grubszy koniec akcentu | akut narysowany odwrotnie (ciężki u dołu) |
| Położenie akcentu względem litery | akcent poza osią, akut cofnięty na lewo |
| Odstęp akcentu od litery, wysokość wobec metryk | akcent przyklejony, akcent obcinany |
| Element pod literą: przyłączony czy osobny, w którą stronę otwarty, gdzie nasada | cedylla zamiast przecinka, ogonek w kształcie cedylli, ogonek odłączony, nasada po złej stronie |
| Forma karonu przy d t l L | daszek zamiast znaku pionowego |
| ı oraz İ | brak kropki albo kropka tam, gdzie jej nie ma być |
| Pokrycie | brakujące znaki dla każdego języka |

**Pomiar w całej rodzinie.** Uruchom skrypt na każdym masterze i na pliku wynikowym każdej odmiany, nie tylko na odmianie wyjściowej. Zmiana grubości przesuwa akcenty: w odmianie grubej akcent rośnie w górę, a cedylla i ogonek w dół, więc znak, który w odmianie wyjściowej mieści się w obszarze obcinania co do jednostki, w grubej go przekracza (przykład: kółko nad wersalikiem 950 → 959, akut nad „ĺ” 950 → 971 przy granicy 950). Akcent dociśnięty do granicy dociskaj ponownie po zmianie grubości, w każdej odmianie osobno.

**Naprawa akcentu obcinanego.** W kroju, który jest już w użyciu, popraw znak, nie metryki: podniesienie obszaru obcinania zmienia interlinię w istniejących składach, więc jest osobną decyzją projektanta. Sposoby, od najmniej widocznego:

1. Spłaszcz akcent w pionie od jego dolnej krawędzi — odstęp od litery i oś zostają, góra trafia w granicę. Wystarcza przy nadmiarze do kilkunastu procent wysokości akcentu (kółko, kropka, diereza nad wersalikiem).
2. Nad literą z wydłużeniem („ĺ”) użyj akcentu wersalikowego (płaskiego) zamiast minuskułowego, z górą na granicy.
3. Dopiero gdy akcent po spłaszczeniu przestaje być czytelny — zaproponuj zmianę metryk i pokaż skutek dla interlinii.

**Dodanie brakującego karonu pionowego.** Jeśli krój ma już „ď” albo „ť”, weź z nich rysunek, wysokość i odstęp znaku od pnia; szerokość pola „ľ” = pole „l” + tyle, o ile „ď” jest szersze od „d”. W „Ľ” znak stoi w świetle nad poziomą kreską, w tym samym odstępie od pnia, a pole zostaje jak w „L”. Po zbudowaniu odmian zmierz odstęp znaku od pnia w każdej: ma być taki sam jak w „ď ť” tej odmiany.

Uwaga skryptu to wskazanie do obejrzenia: znak obejrzyj w powiększeniu i w słowie, zanim uznasz wynik. Skrypt nie ocenia urody połączenia ogonka z literą, kształtu tyldy ani przekreśleń — te sprawdzasz okiem według punktów 2–4.

**Ogląd w słowach** — po jednym wierszu na język, w rozmiarze tekstowym i przy ciasnej interlinii:

```
pl  Zażółć gęślą jaźń · źdźbło · WĄŻ ŚNIĄCĄ GĘŚ · Łódź
cs  Příliš žluťoučký kůň úpěl ďábelské ódy · loďka · šťáva
sk  ľalia · ťava · kôň · dĺžka · vŕba · Ľubica · mäso
hu  árvíztűrő tükörfúrógép · ŐSZ · hűtő · öt őz
ro  știință · țară · înțelegere · ȘTIINȚĂ
tr  şişli · ığdır · İstanbul · çağ · fikir · DİYARBAKIR
de  Größe · Füße · Ärger · Übung · STRAẞE
fr  élève · garçon · cœur · où · naïf · À BIENTÔT · Noël
es  ñandú · ¿qué? · ¡olé! · pingüino
pt  ação · pão · coração · avô
ca  col·lecció · il·lusió · plaça
nl  ĳsvrĳ · IJsselmeer
da  blåbærsyltetøj · Ærø · Århus
sv  smörgås · Åland · hääyö
is  Þingvellir · það · Ísland
lt  ąžuolas · ėjo · įžūlus · ČIŪŽĖ
lv  ģimene · ķirbis · ļoti · ņem · mājā · Ģērbonis
hr  đak · čaša · ćup · Đurđevac
mt  ħobż · għajn · ċavetta · żiemel
```

**Lista oglądu diakrytyki:** kierunek każdego znaku zgodny z tabelą · jeden kąt i jedna wysokość w obrębie rodzaju · akcent w osi optycznej litery · szarość akcentu równa szarości litery · znaki przyłączone wyrastają z litery, osobne są wyraźnie osobne · litera pod znakiem identyczna z literą podstawową · pary łatwe do pomylenia rozróżnialne w małym rozmiarze (ö ő, ć č, ş ș, ı i) · brak kolizji z sąsiadami (ď ť ľ przed wydłużeniem i cudzysłowem, akcent wersalika z wierszem powyżej) · żaden znak nie wychodzi poza obszar obcinania.

W raporcie podaj listę sprawdzonych języków, wynik pomiaru i znaki pozostawione do decyzji projektanta.

---

<!-- plik: odsadki-kerning.md -->

# Odsadki i kerning

Liczby dla UPM 1000, odmiana Regular, krój tekstowy. Zakresy startowe — kalibruj pomiarem wzorca.

## 1. Zasada rytmu

Tekst czyta się jako naprzemienny rytm czerni i bieli. Światło między znakami ma optycznie równoważyć światła wewnątrz znaków: odstęp między dwoma pniami w „nn” ma wyglądać jak odstęp między pniami wewnątrz „n”. Ponieważ światło wewnętrzne jest zamknięte łukiem, a zewnętrzne otwarte, zewnętrzne ustawia się nieco węższe, niż wynikałoby z pomiaru.

O równowadze decyduje pole bieli, nie odległość. Dwa proste pnie stoją najdalej od siebie, prosty z okrągłym bliżej, dwa okrągłe jeszcze bliżej, skosy najbliżej — tak, by pola bieli wyglądały jednakowo.

## 2. Procedura odsadek

1. **Minuskuła kontrolna.** Ustaw „n” tak, by „nnnn” miało równy rytm pni. Prawa odsadka n bywa nieco mniejsza od lewej, bo pałąk zaokrągla róg — wyraźnie w krojach szeryfowych i humanistycznych, w groteskach zwykle obie są równe. Rozstrzyga pomiar wzorca i próba. Ustaw „o” tak, by „nnonn”, „nnonon”, „oonoo” były równe; odsadka o to zwykle 50–60% odsadki n.
2. **Wersaliki kontrolne.** To samo dla H i O: „HHHH”, „HHOHH”, „OOHOO”. Sprawdź wersalik z minuskułą: „Hnnn”, „Onnn”.
3. **Klasy boków.** Każdej stronie każdego znaku przypisz klasę kształtu i nadaj wartość klasy. Znaki o kształcie nietypowym ustaw okiem między sąsiadami.
4. **Próba każdego znaku** w ciągach „nnXnn ooXoo” (minuskuła) i „HHXHH OOXOO” (wersaliki), potem w słowach. Dla znaku o różnych bokach użyj czterech zestawień — `nnXnn`, `ooXoo`, `nnXoo`, `ooXnn` — żeby rozpoznać, po której stronie powstaje luka. Próbę rób z wyłączonym kerningiem i zerowym trackingiem.
5. **Zamrożenie.** Dopiero po zatwierdzeniu odsadek zaczyna się kerning. Późniejsza zmiana odsadki oznacza powtórkę kerningu klasy, do której znak należy.

**Gdzie naprawiać.** Znak wygląda źle z każdym sąsiadem — popraw rysunek. Luka powtarza się po tej samej stronie znaku przy wielu różnych sąsiadach — popraw odsadkę (albo kontur). Luka występuje tylko w jednym zestawieniu — popraw parę. Problem pojawia się tylko w jednym rejonie rodziny (np. wąska gruba odmiana) — popraw tam i sprawdź sąsiednie instancje.

Oceniaj kształt bieli na całej wysokości sąsiedztwa: `HH`, `HO` i `OO` mają różną najmniejszą odległość konturów, a mimo to równy rytm. Szerokość spacji ustal na kilku wierszach naturalnego tekstu.

**Klasy boków — minuskuła** (P = prosty jak lewy bok n; Ł = prosty zakończony łukiem jak prawy bok n, tyle co P lub nieco mniej; O = okrągły jak o; min = minimum, bliskie zera; oko = ustaw wzrokowo)

| Znak | Lewa | Prawa | | Znak | Lewa | Prawa |
|---|---|---|---|---|---|---|
| n m | P | Ł | | o | O | O |
| h | P (lub +2–5%) | Ł | | c e | O | nieco mniej niż O |
| u | Ł | P | | b | P (lub +2–5%) | O |
| i l | P (lub +2–5%) | P | | p | P | O |
| j | P | P | | d q | O | P |
| r | P | min | | v w y x | min | min |
| k | P (lub +2–5%) | min | | a f g s t z | oko | oko |

**Klasy boków — wersaliki**

| Znak | Lewa | Prawa | | Znak | Lewa | Prawa |
|---|---|---|---|---|---|---|
| H I | P | P | | O Q | O | O |
| B E F P R | P | oko (E F ok. połowy P) | | D | P | O |
| L | P | min | | C G | O | oko, mniej niż P |
| K | P | min | | A V W X Y T | min | min |
| N M U | P lub nieco mniej | P lub nieco mniej | | S Z J | oko | oko |

Znaki akcentowane dziedziczą odsadki znaku bazowego. Wyjątki (ł, ogonki wystające, szerokie akcenty nad wąskim i) ustaw osobno.

**Akcent szerszy od litery (ì í î ï, Ì Í Î Ï).** Znak z akcentem zachowuje szerokość pola litery bazowej. Akcent może zająć część odsadki po stronie, na którą wystaje, ale ma jej zostać co najmniej ok. 55–60% (punkt startowy z kroju szeryfowego: I z odsadką 5 jednostek, Î i Ï z odsadką 3). Jeśli to nie wystarcza, narysuj węższy wariant akcentu dla i — dierezę o mniejszym rozstawie, węższy daszek — zamiast poszerzać pole. Gdy wąski wariant psuje rysunek akcentu, akcent wystaje poza pole, a kolizje rozwiązują wyjątki kerningowe (punkt 9).

## 3. Wsparcie obliczeniowe

Oko rozstrzyga, ale obliczenie daje spójny punkt startu i wykrywa odstępstwa.

- **Strefa pomiaru:** dla minuskuły od linii bazowej do wysokości x, dla wersalików do wysokości wersalika.
- **Profil boku:** co 5–10 jednostek wysokości zmierz odległość od linii odsadki do konturu, ograniczoną głębokością (rząd 15–20% wysokości strefy: wysokości x dla minuskuły, wersalika dla wersalików). Ograniczenie sprawia, że otwarte kształty (c, r, T, L) nie liczą bieli bez dna.
- **Pole boku:** suma profilu. Wartość docelowa jest jedna dla strefy (jedna dla minuskuły, jedna dla wersalików): średnia z pól n i o ustawionych okiem. Jeśli pola n i o różnią się o więcej niż ok. 10%, wróć do ustawienia okiem, zanim policzysz resztę. Pozostałym znakom dobierz odsadkę tak, by pole boku było równe docelowemu.
- Wynik porównaj z klasami boków. Rozjazd między obliczeniem a klasą to sygnał do obejrzenia znaku, nie do automatycznej poprawki.

## 4. Zależność od odmiany i rozmiaru

- Im grubsza odmiana, tym mniejsze światła wewnętrzne, więc i ciaśniejsze odsadki; Light jest luźniejszy.
- Im mniejszy rozmiar docelowy, tym luźniej; krój tytułowy jest ciaśniejszy. W odmianach rozmiaru optycznego odsadki liczone jako ułamek wysokości x zmieniają się niewiele: w cyfrowych krojach szeryfowych od zera do +20% między odmianą małą a tytułową, w bezszeryfowych o 40–70%; w jednostkach rosną razem z wysokością x. Dwukrotnie większe odsadki to praktyka gorącego metalu w 6 pt (wybór wartości i kolejność liczenia: `rodzina-interpolacja.md`, rozmiar optyczny).
- W małych rozmiarach pierwsza reguła słabnie, a bywa, że się odwraca: gruba i wąska odmiana potrzebuje więcej oddechu, żeby wiersz nie zlał się w smugę, a lekka — ciaśniejszego ustawienia, żeby słowa nie rozpadły się na litery. Rozstrzyga próba w rozmiarze docelowym: akapit oglądany z daleka lub przez zmrużone oczy ma być równą szarością.
- Kroje wąskie ciaśniej, szerokie luźniej — proporcjonalnie do świateł wewnętrznych.
- Wersaliki składane samodzielnie wymagają luźniejszego ustawienia niż w zdaniu; rozstrzygnij, do czego mają być zoptymalizowane (zwykle do składu z minuskułą), a skład wersalikowy obsłuż funkcją `cpsp` lub zaleceniem trackingu.

## 5. Spacja, cyfry, interpunkcja

- Spacja: 200–280; inna miara to 70–90% szerokości „i” razem z odsadkami. Rozstrzyga akapit próbny — słowa nie mogą się ani zlewać, ani rozpadać. Spacja nierozdzielająca ma tę samą szerokość.
- Cyfry tabelaryczne: jedna szerokość, znak wyśrodkowany optycznie w polu; bez kerningu. Proporcjonalne: jak litery.
- Interpunkcja tabelaryczna bierze szerokość z cyfr: kropka, przecinek, dwukropek, średnik i pojedynczy cudzysłów stoją na środku pola o połowie szerokości cyfry; podwójny cudzysłów ma ok. dwóch takich pól; wykrzyknik nieco więcej niż jedno, pytajnik ok. dwóch.
- Pytajnik, wykrzyknik i średnik można przesunąć minimalnie w prawo, jeśli zlewają się z poprzedzającą literą.
- Pauza i półpauza: często zerowe odsadki, żeby znaki pisane po sobie tworzyły ciągłą linię.
- Kropka i przecinek: odsadki zbliżone do O lub nieco większe; dwukropek, średnik, wykrzyknik, pytajnik z większą lewą odsadką.
- Nawiasy i cudzysłowy: odsadka od strony wewnętrznej mała, zewnętrzna większa.

## 6. Kerning — zasady

- Kerning poprawia tylko te pary, których nie da się naprawić odsadkami. Jeśli znak wymaga kerningu z większością sąsiadów, ma złe odsadki.
- Kerning robi się na samym końcu, w jednym skupionym przebiegu; wcześniej wolno go tylko szkicować, żeby ocenić szarość kroju.
- Im większy rozmiar, tym wyraźniej widać luki: krój tytułowy wymaga dokładniejszego i mocniejszego kerningu niż tekstowy. Oceniaj pary w rozmiarze docelowym.
- Pary, które nie występują w polszczyźnie, występują w innych językach — lista par wynika z zestawu znaków, nie z jednego języka.
- Pary prosty–prosty (HH, nn, Hn, ll) mają kerning zero; pary z okrągłymi rozstrzygają odsadki.
- Cel: światło w parze wygląda jak światło w rytmie wzorcowym. Porównuj zawsze w otoczeniu: „HHAVHH”, „nnavnn”, „HOHTOHO”, „nnTonn”.
- Znaki nie mogą się stykać ani zlewać w małym rozmiarze. Kerning ujemny kończy się tam, gdzie para zaczyna wyglądać jak jeden znak.
- Wartości mniejsze niż ok. 4–5 jednostek pomiń — to szum, który tylko powiększa tabelę.
- Pary lustrzane w kształcie mają te same wartości (AV i VA, AT i TA, ov i vo), o ile kształty są symetryczne.

## 7. Klasy kerningowe

- Klasy tworzy kształt **boku**, nie cały znak. Każdy znak należy do jednej klasy jako pierwszy w parze (liczy się jego prawy bok) i do jednej jako drugi (liczy się lewy bok). „D” jako pierwszy idzie z O, jako drugi z H.
- W UFO: `public.kern1.*` to klasy znaku pierwszego, `public.kern2.*` drugiego.
- Znaki akcentowane wchodzą do klasy znaku bazowego. Szerokie akcenty i ogonki dostają **wyjątki** (para znak–klasa lub znak–znak nadpisująca wartość klasy).
- **Kontrola przynależności akcentów.** Po eksporcie porównaj każdą parę liter podstawowych z tą samą parą, w której jedna litera ma akcent (To/Tó, AV/ĄV, Ya/Yą, Ts/Tś, cł/ćł, LT/ŁT): wartość ma być ta sama albo różnić się świadomym wyjątkiem. Zero przy niezerowej parze podstawowej znaczy zwykle, że znak z akcentem nie trafił do klasy — w kroju z gęstym kerningiem daje to dziury w co drugim polskim słowie. Pomiar: `narzedzia/odstepy.py FONT` (test „akcenty”), potem ogląd par w składzie. Litery z kreską (ł Ł) mają inny bok niż l L — dla nich różnica bywa zamierzona, ale też ją obejrzyj.
- Kolejność zapisu: klasa–klasa jako reguła, potem wyjątki. Ogólne najpierw, szczególne na końcu.
- Klasy są takie same we wszystkich masterach. Buduj je z identycznych profili boków w odmianie podstawowej, a wyjątek dodawaj tam, gdzie w którejkolwiek odmianie wartość pary różni się od wartości klasy o więcej niż próg (rząd 8 jednostek).
- Cztery poziomy korekty: klasa–klasa, znak–klasa, klasa–znak, znak–znak. Dla każdej potwierdzonej korekty wybierz najniższy poziom, który ją obejmuje.
- Wyjątek może być ujemny, dodatni albo zerowy. „To” wymaga zbliżenia, a „Tö” — mniej ujemnej wartości albo zera, bo kropki zderzają się z daszkiem. Wyjątek zerowy trzeba zapisać wprost, inaczej znak dziedziczy wartość klasy.

## 8. Kolejność pracy i lista par

Pracuj blokami, od największych dziur. Po każdym bloku próba.

1. **Wersalik–wersalik:** AV AW AY AT AO AC AG AQ AU · VA WA YA TA OA · LT LV LW LY LO · PA FA · TO OT VO OV YO OY WO · KO KC KG · RT RV RY RW · DA DV DY DT · ST SY · XO XC · ŁT ŁY ŁW ŁV
2. **Wersalik–minuskuła:** Ta Te To Tr Tu Ty Tw Ts Tc · Va Ve Vo Vu Vy · Wa We Wo Wu · Ya Ye Yo Yu Yp · Fa Fe Fo Fr · Pa Pe Po · Ka Ke Ko Ku · Ra Re Ro · Av Aw Ay At · Lv Lw Ly Lt
3. **Minuskuła:** av aw ay · va wa ya · ov ow oy ox · vo wo yo xo · ev ew ey · ve we ye · ky ke ko kc · ry rv rw ra ro re rc rd rg rq · ty tt · fa fe fo ff · zy · cy
4. **Interpunkcja dolna:** każdy z V W Y T P F r v w y f po obu stronach kropki i przecinka: „V.” „P,” „r.” „y,” oraz „.V” „,T” (często do pominięcia)
5. **Cudzysłowy i apostrof:** „A” A’ L” L’ ”A ’A · cudzysłów przy o c e a d · polskie: „A „T „V „W „Y „j (dodatni, kolizja z hakiem) · »A T«
6. **Myślniki:** T- -T V- -V Y- -Y W- A- -A L- o- -o x-
7. **Nawiasy i ukośniki:** (j (g (y — dodatnie · (A A) (O (T T) (V · /A A/ //
8. **Kolizje wymagające kerningu dodatniego:** f) f] f} f” f’ f? f! f* · „j · ”” · gj · ą, ę, ą; ę; ą) ę) (ogonek z przecinkiem i nawiasem)
9. **Cyfry proporcjonalne:** 17 71 74 47 11 · 7. 7, 1. · cyfra z ułamkiem i stopniem
10. **Polskie:** Tą Tę Tó Tś Tź Tż · Wą Wę · Vą Vę · Yą Yę · Pą Pę · ły ła ło łk łt łł · Ły Ła · ść źć · „Ż „Ś „Ź · ąj ęj

**Orientacyjne rzędy wielkości** (bezszeryfowy Regular): AV, AW, AY −50 do −90 · To, Ta, Te −70 do −110 · LT, LY −70 do −110 · Vo, Yo −30 do −80 · r. r, −40 do −70 · av, vo −5 do −25 · f) +20 do +60. Jeśli twoje wartości odbiegają od tych rzędów kilkukrotnie, sprawdź odsadki.

## 9. Trójki i wyjątki

- Kerning działa parami, a oko widzi ciągi. Sprawdź trójki, w których dwie pary się sumują: T.T, L’A, V.V, „Y., f.”, r.”, A”A.
- Akcenty poszerzające znak: Tï Tî Vì fï fì — wartość klasy trzeba osłabić lub wyzerować wyjątkiem.
- Kapitaliki, cyfry nautyczne i warianty stylistyczne mają własne klasy.
- Spacji zasadniczo się nie kernuje.

## 10. Wsparcie obliczeniowe kerningu

1. Dla każdej pary policz pole bieli między prawym profilem pierwszego znaku i lewym profilem drugiego we wspólnej strefie wysokości, z ograniczeniem głębokości.
2. Pole docelowe weź z par wzorcowych (nn dla minuskuły, HH dla wersalików, Hn dla mieszanych).
3. Kerning wstępny = przesunięcie wyrównujące pole do docelowego.
4. Nałóż limity: minimalna odległość między konturami (nie mniej niż ok. 1/3–1/2 grubości pnia), maksymalny kerning ujemny jako część szerokości węższego znaku, zaokrąglenie do pełnych jednostek, odrzucenie wartości poniżej progu.
5. Obejrzyj wynik w ciągach testowych i popraw ręcznie. Poprawki ręczne zapisz jako wyjątki z komentarzem, żeby przebudowa ich nie nadpisała.

**Znane ograniczenie metody.** Głębokość dobrana do odsadek (15–20% wysokości strefy) jest za płytka dla par z nawisem: T V W Y P F przed minuskułą oraz L przed T V Y. Biel pod daszkiem lub obok skosu zostaje obcięta i kerning wychodzi kilkukrotnie za mały. Dla tych par licz pole z głębokością sięgającą osi pnia lub skosu albo traktuj wynik jako dolną granicę i ustaw wartość okiem. Pary z S i s metoda potrafi zawyżać — rozstrzyga próba.

## 11. Kontrola

Skrypt: `narzedzia/odstepy.py FONT [--wzorzec F]` — kolizje, pary ciaśniejsze niż we wzorcu, lustra, akcenty w klasach, odsadki znaków symetrycznych.

- **Kolizje:** dla wszystkich par z kerningiem i dla par z listy kolizji policz najmniejszą odległość konturów — zero lub ujemna to błąd. **Za blisko to też kolizja:** odległość poniżej ok. 0,22 grubości pnia + 8 j. (UPM 1000) czyta się w druku i na ekranie jak styk, choć kontury się nie nakładają. Kontrola, która liczy tylko nachodzenie konturów, przepuszcza pary odległe o 0–2 j. Sprawdzaj we wszystkich narożnikach przestrzeni osi — najwięcej takich par daje odmiana najgrubsza i najwęższa.
- **Wartości poza skalą:** kerning (dodatni albo ujemny) większy niż połowa szerokości węższego znaku pary to błąd automatu — zwykle rozsuwania kolizji bez limitu (przykład: +577 i +309 j. w parach z „j”), nie korekta optyczna. Test: lista par z |k| > 0,5 × min(szerokość) po każdym przeliczeniu kerningu; każdą obejrzyj.
- **Symetria:** pary lustrzane mają zgodne wartości.
- **Pokrycie:** każda para z listy w punkcie 8 została obejrzana (ma wartość albo świadome zero).
- **Pary klasyczne po kerningu automatycznym:** po każdym przeliczeniu kerningu (metodą pola, z narzędzia, z klas) sprawdź stałą listę: `P. P, T. T, V. Y. W. F.` `AV AW AY AT VA WA YA LT LY` `Wa Wo Va Vo Ya Yo Ta To Te Fo Fa Pa Po`. Zero w tej grupie to błąd, nie świadoma decyzja — metoda pola gubi te pary (punkt 10, nawis). Pary podobne mają wartości tego samego rzędu (AV, AW, AY różnią się najwyżej o połowę). Próba w 72 px w najcieńszej i najgrubszej odmianie.
- **Rozkład:** histogram wartości; pojedyncze skrajne wartości obejrzyj osobno.
- **Tekst:** akapit polski, akapit angielski, lista nazw własnych, wersaliki, liczby z jednostkami — w rozmiarze tekstowym i tytułowym.
- **Kerning w pliku wynikowym:** kerning jest częścią eksportowanego fontu, nie ustawieniem programu. Złóż próbę silnikiem tekstowym z funkcją kerningu włączoną i wyłączoną, przy wyłączonym kerningu optycznym aplikacji, i porównaj. Osobno sprawdź parę klasową i jej wyjątek — tak wykrywa się pominięcie wyjątku albo podwójne naliczenie korekty. W foncie zmiennym wartości mają się zmieniać między masterami; statyk dostaje wartości swojej instancji.

## 12. Ciągi testowe i dokument próby

Wzorce ciągów (X = badany znak, także z akcentami):

- odsadki minuskuły: `nnXnnooXoo`; wersalików: `HHXHHOOXOO` lub `HHXHXOXOO`; cyfr: `00X0088X88`
- macierz kerningu: każdy znak między wszystkimi pozostałymi, np. `AAABACADAE…`, osobno wersaliki, minuskuła, wersalik + minuskuła
- pułapki czytelności: „cl” obok „d” (clash / dash), „rn” obok „m”, „Il1”, „O0”

Dokument próby ma stały układ, żeby kolejne wersje dało się porównywać: przegląd wszystkich znaków → ciągi odsadek → macierz kerningu → listy słów → jednowierszowe pangramy w kilku językach w malejących rozmiarach → akapity w 10, 12, 14 i 18 pt → kilka słów w bardzo dużym rozmiarze (minuskuła, wersaliki, mieszane).

```
nnonn nnonon oonoo nnmnnhnnunn  HHOHH OOHOO HHIHH
Hamburgefonstiv adhesion  minimum millimetre illuminate
AVATAR WAVY TOYOTA LYTTA  Tokyo Type Yo-yo Vow Wax
L'Aquila "Away" (jazz) f) f? r. y, T. P.O. 7/11 1,47
Zażółć gęślą jaźń. Pchnąć w tę łódź jeża lub ośm skrzyń fig.
Łódź, Wąchock, Tężnia, „Żółw”, łyżwy, wąż, Yą, Tę, kąt, pięć
```

---

<!-- plik: rodzina-interpolacja.md -->

# Rodzina kroju i interpolacja

## 1. Plan rodziny

Zanim narysujesz drugi master, zapisz tabelę: osie, zakresy, mastery (położenie na osiach + parametry kreski) i instancje (nazwa, położenie, klasa wagi). Tabela jest źródłem dla pliku designspace i dla nazewnictwa.

Kolejność pracy: Regular ustala charakter → skrajne mastery (Light, Black) ustalają strukturę punktów → Regular jest ponownie uzyskiwany z interpolacji albo zostaje masterem pośrednim, jeśli interpolacja liniowa go nie oddaje.

Strukturę konturów projektuj pod najgrubszą odmianę. W Black brakuje miejsca, więc to tam wychodzą potrzebne podcięcia, dodatkowe węzły i uproszczenia; Light musi mieć te same węzły, nawet jeśli ich nie potrzebuje.

## 2. Osie

| Oś | Tag | Skala | Uwagi |
|---|---|---|---|
| Grubość | `wght` | 1–1000; 400 Regular, 700 Bold | Wartości zgodne z `usWeightClass` |
| Szerokość | `wdth` | procent szerokości normalnej, 100 = normalna | |
| Pochylenie | `slnt` | stopnie; pochylenie w prawo ma wartość ujemną | |
| Kursywa | `ital` | 0–1 | Zwykle osobny plik, nie oś ciągła |
| Rozmiar optyczny | `opsz` | punkty | |
| Własne | cztery wielkie litery, np. `FADE` | dowolna | Opisz w tabeli STAT |

## 3. Zgodność masterów

Interpolować można tylko glify zgodne. W każdym masterze muszą być identyczne:

- zestaw glifów, nazwy i kody Unicode,
- liczba i kolejność konturów, kierunek konturów,
- liczba, kolejność i typ węzłów (krzywa/prosta, gładki/narożnik),
- punkt startowy każdego konturu,
- komponenty (te same, w tej samej kolejności) i kotwice (te same nazwy),
- klasy kerningowe.

Punkty skrajne muszą pozostać skrajnymi w całym zakresie — jeśli w Light węzeł jest ekstremum, a w Black nie, krzywa po drodze się zdeformuje. Nakładające się kontury w źródłach fontu zmiennego zostają nakładające się (usunięcie nakładek niszczy zgodność); statyki dostają usunięcie nakładek po wygenerowaniu instancji.

Zgodność sprawdzaj narzędziem (`fonttools varLib.interpolatable`), a nie tylko liczeniem punktów — narzędzie wykrywa także zamienioną kolejność konturów i przesunięty punkt startowy.

## 4. Co się zmienia z grubością

Pogrubienie nie jest offsetem konturu.

- Masa rośnie głównie na zewnątrz i w poziomie; światła wewnętrzne są chronione tak długo, jak się da. Znaki się poszerzają.
- Kreski poziome grubieją wolniej niż pionowe (wysokość jest stała), więc kontrast rośnie — Black ma wyraźny kontrast nawet w kroju „monolinijnym”.
- Złącza dostają głębsze podcięcia, apertury się zamykają, zakończenia skracają.
- Znaki wielopoziomowe (a e s g B E S 8 3) tracą miejsce pierwsze: poprzeczki chudną, czasem zmienia się konstrukcja.
- Kropki i akcenty rosną i spłaszczają się; odstęp od znaku bazowego maleje.
- Overshoot lekko rośnie. Wysokość x bywa w grubych odmianach minimalnie wyższa.
- Odsadki maleją razem ze światłami. Kerning zmienia się nieliniowo — każdy master ma własne wartości.
- Metryki pionowe (linie, interlinia) są wspólne dla całej rodziny.

**Jak pogrubiać, żeby chronić światła.**

1. **Zablokuj odniesienia.** Linia bazowa, wysokość x, wersalik, wydłużenia i skrajne pozycje pionowe każdego znaku zostają. Wybierz punkt albo oś rejestracji rysunku i porównuj mastery nałożone względem niego; automatyczne centrowanie każdego obrysu we własnej ramce ukrywa dryf.
2. **Poszerzaj selektywnie.** W „O” boczne krawędzie oczka zostają, a boczne krawędzie obrysu odsuwają się na zewnątrz. Przemnożenie wszystkich współrzędnych X poszerza też oczko; skalowanie poziome daje najwyżej szkic, po którym trzeba odtworzyć światła, kontrast i przebieg łuków. Wzór dla przekroju środkowego: nowa szerokość = oczko + 2 × nowy bok. Przykład: szerokość 440, oczko 280, bok 80 → bok 110 daje szerokość 500; góra i dół zostają na swoich wysokościach, a przejścia do łuków dopracowuje się osobno.
3. **W literach wielotrzonowych rozsuń konstrukcję.** Środkowy pień „m” potrzebuje miejsca po obu stronach: rozsuń sąsiednie światła, zachowując ich użytkową szerokość, i poszerz znak. Zamrożenie współrzędnych obu świateł uniemożliwia pogrubienie środkowego pnia.
4. **Chroń miejsca decydujące o rozpoznaniu znaku.** W „e” sprawdzaj osobno oczko nad poprzeczką i wyjście pod zakończeniem; w „a”, „B”, „8” i dwupiętrowym „g” każde światło osobno. Pomiar całkowitej białej powierzchni ukrywa zamykanie się jednego z nich.
5. **Konflikty rozstrzygaj lokalnie.** Przy stałej wysokości „O” nie da się jednocześnie pogrubić górnego łuku i zostawić obu jego krawędzi na miejscu. Najpierw sprawdź, czy wystarczy mniejszy przyrost poziomu niż pionu; jeśli poprzeczka nadal wygląda za lekko, dopuść najmniejszą potrzebną korektę krawędzi wewnętrznej i sprawdź światło w rozmiarze docelowym.
6. **Po zmianie obrysu ustaw metrykę.** Szerokość czarnego rysunku i szerokość pola to dwie osobne decyzje: policz odsadki ponownie i sprawdź słowa. W odmianie o stałej szerokości (monospace) wyznacz największą grubość, przy której mieszczą się pnie, czytelne światła i potrzebne odstępy.

**Kroje modułowe** (znak z powtarzalnych elementów: pasków, klocków, punktów). Elementy modułu nie mogą się zetknąć w najgrubszej odmianie — najmniejszy odstęp między nimi jest parametrem i wyznacza górną granicę osi grubości. Grubość elementów skaluje się tak samo we wszystkich masterach szerokości. Liczba i podział elementów muszą być te same w całym zakresie osi: strukturę bierze się z mastera, w którym podział jest najdrobniejszy.

**Odmiana budowana skryptem z gotowego konturu** (cieńsza albo grubsza z istniejącej): osobny plik `odmiana-z-konturu.md` — przeczytaj go w całości przed taką pracą.

## 5. Progresja grubości

Równe przyrosty grubości pnia nie wyglądają równo: między cienkimi odmianami różnica 20 jednostek jest ogromna, między grubymi niewidoczna. Odmiany rozmieszcza się w postępie geometrycznym.

Dla n odmian między pniem `min` i `max`:

```
pień_i = min · (max / min) ^ (i / (n − 1)),   i = 0 … n−1
```

Odmiana środkowa między dwiema sąsiednimi: `b = √(a · c)`.

Przykład, 7 odmian od 40 do 200: 40 · 52 · 68 · 89 · 117 · 153 · 200.

Traktuj to jako punkt startu; grube odmiany często rozsuwa się nieco bardziej, a Regular i Bold ustawia pod konwencję (Bold wyraźnie odróżnialny w tekście). Położenia instancji na osi `wght` (100, 200 … 900) mapuj na rzeczywiste grubości tabelą `avar`, zamiast przesuwać mastery.

**Najpierw grubości o wyraźnej funkcji.** Regular projektuj w podstawowym zastosowaniu rodziny. Bold dobierz w tym samym akapicie tak, żeby wyróżnienie było czytelne i zachowało pokrewieństwo z Regularem. Dolny koniec zakresu wyznacza widoczność najcieńszych elementów, górny — znaki a e m s B 8, w których miejsce kończy się wcześniej niż w H. Master dodawaj tam, gdzie zmienia się sposób budowy liter albo interpolacja gubi ich charakter.

**Położenie instancji z pomiaru.** Jeśli interpolacja zmienia pień liniowo od `S₀` do `S₁`, grubość docelowa `S` wypada na ułamku drogi `(S − S₀) / (S₁ − S₀)`. Przykład: Regular 80, Bold 128, Medium z postępu geometrycznego 94 → 29% drogi; tę pozycję przypisuje się publicznej wartości 500.

**Drabinka.** Złóż ten sam akapit we wszystkich odmianach: kolejne stopnie mają być rozróżnialne, żaden skok nie może dominować, a porządek ma się zgadzać także w minuskule. Jeśli odmiana pośrednia ma dobry pień H, ale za ciemne „m”, popraw „m” albo jego złącza. Przesunięcie całej instancji zmienia także litery, które już działają.

## 6. Załamania (kinks)

Gładki węzeł może w instancji pośredniej przestać być gładki, mimo że w obu masterach uchwyty są współliniowe. Załamanie nie powstaje, jeśli spełniony jest jeden z warunków:

- kąt uchwytów jest w obu masterach taki sam (np. zawsze poziome — dlatego węzły w ekstremach są bezpieczne), albo
- stosunek długości obu uchwytów jest w obu masterach taki sam.

Węzły gładkie o skośnych uchwytach (rdzeń S, przejścia w a, g, ogonki) sprawdzaj w instancjach pośrednich programowo: policz kąt między uchwytami w instancjach co 10% osi i zgłoś odchylenie od 180° większe niż ok. 1–2°. Naprawa: wyrównanie kątów lub proporcji uchwytów w masterach albo przeniesienie węzła do ekstremum.

## 7. Mastery pośrednie i podmiany

- **Master pośredni dla glifu** (warstwa pośrednia): gdy znak w połowie osi wygląda źle mimo dobrych skrajności — typowo a e s g w grubych odmianach, znaki z poprzeczkami, &, @, $.
- **Podmiana konstrukcji:** gdy w grubej odmianie potrzebny jest inny rysunek (np. $ z kreską przechodzącą na wskroś zastąpiony kreskami u góry i u dołu, uproszczone ¢, Ø). Realizowana regułą w designspace i funkcją `rvrn`; statyki dostają właściwy wariant na stałe.
- Ekstrapolacja poza mastery jest ryzykowna — kontury wywracają się szybko. Jeśli potrzebna jest odmiana poza zakresem, narysuj master.

## 8. Oś szerokości

- Wąska odmiana to nie ścisk w poziomie: skalowanie pocienia pnie i zostawia poziome bez zmian, więc grubości trzeba przywrócić. Łuki prostują się po bokach (forma stadionu), złącza są głębsze, odsadki ciaśniejsze.
- To samo dotyczy pojedynczego znaku dopasowywanego do węższej proporcji (cyfra wzięta z innej wersji, znak przeniesiony z innej szerokości): skalowanie w poziomie ×s pocienia piony ×s, a poziome zostawia. Zwęż szkielet, a grubość odtwórz przesunięciem brzegów osobno w poziomie i w pionie. Test: grubość łuku mierzona promieniowo co 15° wobec znaku pokrewnego (5 wobec 3, 2 wobec 3, b wobec d) zgodna w ±3%, bok pionowy łuku nie cieńszy od poziomego. Przykład: cyfra zwężona ×0,785 miała bok 80 przy dole 94; po przesunięciu brzegów 91 przy 80, jak w pokrewnej cyfrze.
- Szeroka odmiana: łuki zostają okrągłe i spłaszczają się u góry i dołu, kreski poziome mogą być nieco grubsze, odsadki luźniejsze.
- W krojach modułowych czyste rozciągnięcie bywa decyzją stylu — wtedy zapisz ją w karcie DNA i mimo to chroń grubości pni.

## 9. Kursywa i pochylenie

**Pojęcia.** Kursywę tworzą dwie niezależne cechy: pochylenie i ekonomia kreski, czyli formy pisane mniejszą liczbą oderwań narzędzia. Stąd cztery przypadki, które trzeba rozróżnić w karcie DNA:

| Odmiana | Pochylenie | Formy |
|---|---|---|
| Pochylona (slanted, oblique) | tak | te same co w antykwie |
| Kursywa prawdziwa | tak | pisane, częściowo inna konstrukcja |
| Kursywa prosta (upright italic) | nie | pisane |
| Pismo (script) | zwykle tak | pisane i łączone między znakami |

**Kąt.** Zwykle 4–14° (pochylone bezszeryfowe 9–12°). Większe kąty są możliwe w krojach tytułowych, ale wymagają dużo więcej korekt. Kąt wpisuje się w metryki fontu (kąt kursywy, nachylenie kursora); od tej chwili odsadki liczy się wzdłuż pochylenia, a nie w pionie. Oś ścinania ustaw na połowie wysokości x (w kroju wersalikowym na połowie wersalika): znak nie ucieka wtedy w bok, a odsadki i kerning antykwy pozostają ważne. Zapisz tę wysokość w parametrach, bo zależy od niej przesunięcie kursora.

**Kierunek i kąt w polu o skośnych końcach.** Napis wpisany w równoległobok, ramię emblematu albo ściętą belkę pochyla się w tę samą stronę co końce pola i o ten sam kąt: pnie mają być równoległe do końców (test: kąt pnia minus kąt końca pola = 0°). Końce „/” → pochylenie w przód; końce „\” → pochylenie wsteczne. Jeśli ma zostać pochylenie w przód, odbij pole, nie litery. Obrót napisu o 180° nic nie daje, bo nie zmienia kierunku pochylenia. Przy dużym kącie (np. 30° w polu zbudowanym na trójkącie równobocznym) licz litery z odmiany prostej, nie z pochylonej, i przywróć grubości: przesunięcie krawędzi na zewnątrz = ½ · T(n) · (1 − 1/f), gdzie T(n) to grubość kreski w odmianie prostej dla normalnej n, a f = √(nx² + (ny − k·nx)²), k = tan kąta ze znakiem. W M i N daj około połowy tej korekty i poszerz znak o 6–8% przed ścięciem, inaczej wcięcia się zatykają. Odstęp liter od linii pola: nie mniej niż odstęp między literami.

**Co psuje samo ścinanie i jak to naprawić.** Ścinanie (shear) jest przekształceniem matematycznym, które każdą część znaku zniekształca inaczej. Cel korekty: grubości i kontrast jak w antykwie, przy zachowanym kącie.

| Element | Skutek ścinania | Korekta |
|---|---|---|
| Pnie pionowe | chudną mierzone prostopadle, tym mocniej, im większy kąt | albo przywróć grubość, albo pocień kreski poziome od strony światła (bez ruszania wysokości i overshootu), żeby zachować kontrast; druga droga jest częstsza — odmiana pochylona wychodzi wtedy minimalnie lżejsza i węższa, co jest pożądane |
| Skosy | pochylone do przodu (/) chudną, zbliżające się do pionu (\\) grubieją | przenoś masę z powrotem, aż wróci pierwotna równowaga obu ramion |
| Łuki | grubieją w prawym górnym i lewym dolnym rogu (rząd 10% i więcej), chudną po drugiej przekątnej; znak okrągły wygląda na mocniej pochylony niż prosty | przywróć grubości po przekątnych; w formach okrągłych i eliptycznych dodatkowo obróć kształt wstecz albo daj łukom mniejszy kąt niż pniom (np. 9° przy 12°); w szerokich formach o płaskich bokach (superelipsa, stadion) zostaw pełny kąt — mniejszy sprawia, że łuki wyglądają na mniej pochylone od pni |
| Rdzeń S i s | wyraźnie grubieje (rząd 20–25% przy 15°) | przywróć grubość z antykwy |
| Narożniki zaokrąglone | jedne robią się za ostre, drugie za miękkie | odtwórz zaokrąglenia po ścinaniu, tym samym promieniem (promień mierz na antykwie jako odległość od przecięcia stycznych do początku łuku); dotyczy narożników między odcinkami prostymi — łuków bez prostych odcinków nie ruszaj |
| Węzły | uchwyty zostają przechylone | wstaw węzły w ekstremach przez podział istniejącej krzywej w punkcie skrajnym — kształt nie może się przy tym zmienić (odchyłka od konturu sprzed operacji do 1 jednostki); stary węzeł leżący tuż obok nowego usuń, jeśli jeden segment odtwarza kształt w tej tolerancji, w przeciwnym razie zostaw. Pierwszeństwo reguł: wierność kształtu, potem węzły w ekstremach, na końcu mała liczba węzłów. Ścinanie nie zmienia stycznych poziomych, więc węzły górne i dolne zostają tam, gdzie są — nowych wymagają tylko boki. Ekstremum wystające mniej niż ok. 1,5 j. poza sąsiedni węzeł o tej samej stycznej nie dostaje węzła (powstałby płaski odcinek). Usuwać wolno tylko stary węzeł, który w antykwie był skrajny i sąsiaduje z nowym; dopuszczalna odchyłka zależy od odległości między nimi (para bliska, do ok. 40 j.: do 3 j.; para odległa: 1,5 j.). Koniec odcinka prostego i węzły, które w antykwie nie były skrajne (rdzeń S, złącza), zostają |
| Kształty złożone (&, a, d, 3, 8) | każda kreska zniekształca się inaczej | rozdziel znak na kreski i przekształcaj je osobno, każdą wokół własnego środka i z własnym kątem; rozłącz wspólne węzły; płaskie zakończenia otwórz przed przekształceniem, żeby miały stały punkt końcowy. Na gotowych konturach wystarcza korekta lokalna: każdy węzeł przesuwasz wzdłuż normalnej o tyle, ile brakuje do grubości z antykwy |

**Miara wyniku.** Po korekcie grubość każdej kreski ma być taka jak w antykwie albo jednolicie mniejsza o ten sam ułamek (np. × cos kąta, czyli ok. 2% przy 12°). Różnica grubości łuku między dwiema przekątnymi nie może być większa niż w antykwie o więcej niż 2–3%. Wysokości i overshoot pozostają bez zmian. Pole znaku nie jest miarą grubości: ścinanie zachowuje pole, a korekta zmienia długość skosów, więc przy tej samej grubości kresek N wychodzi o kilka procent „lżejsze”, a Z, 7 i / „cięższe” — oceniaj grubość kreski i obraz w słowie (HHNHH).

**Dwie metody startowe.** Obie dają lepszy punkt wyjścia niż samo ścinanie i obie wymagają potem ręcznej korekty:

- **A — pół ścinania, pół obrotu.** Zetnij znak o połowę kąta, potem obróć o drugą połowę (dla 12°: 6° i 6°), na koniec przeskaluj do pierwotnej wysokości. Obrót od razu usuwa większość zniekształceń łuków.
- **B — ścinanie pionowe i poziome.** Zetnij znak pionowo o połowę kąta, potem poziomo o pełny kąt. Zniekształcenie pionowe, które trzeba skompensować, jest zwykle mniejsze niż przy obrocie.
- Obie metody można stosować tylko do łuków, zostawiając kreski poziome na miejscu.
- Metody A i B sprawdzają się w formach okrągłych. W kroju szerokim, o płaskich bokach, potrafią dać znak wyglądający jak z innego kroju. Zanim wybierzesz, wyrenderuj O, o, S, a w trzech wariantach (ścinanie z korektą grubości, A, B) obok antykwy.
- Narzędzia automatyczne dają podstawę, nie wynik końcowy.

**Kursywa prawdziwa — typowe zmiany minuskuły.** Część znaków zachowuje pokrewieństwa z antykwy (n h m u), część zyskuje nowe (a g d; u y).

- i j l x v w y: płaskie szeryfy stają się skośnymi wejściami i wyjściami kreski.
- r n m h u: pałąk wychodzi z pnia nisko, przy linii bazowej.
- d b p q: brzuszek łączy się z pniem przy linii bazowej albo przy wysokości x.
- a: konstrukcja jednopiętrowa, pokrewna d. g: bywa jednopiętrowe, pokrewne d.
- e: poprzeczka płynnie przechodzi w górny łuk.
- f: traci szeryfy i wydłuża się do linii wydłużeń dolnych.
- k: górne ramię staje się pętlą lub kroplą. v w: skosy się zaokrąglają. x: cienkie ramię dostaje krople na końcach. y: konstrukcja pokrewna u. z: poziome falują, skos chudnie.
- Znaki węższe o ok. 5–15% i nieco lżejsze niż w antykwie.

**Powiązanie z antykwą.** Kursywy nie projektuje się od zera: szukaj w antykwie detali do przeniesienia (zakończenie „a” jako wzór wyjść kresek, kropla „j” jako wzór dla f, g, y). Wersaliki zwykle są tylko pochylone, cyfry zachowują konstrukcję; wersaliki o formach pisanych to ozdobniki. W kroju szeryfowym szeryfy E F L T Z oraz a c s z mogą pozostać pionowe, gdy reszta kształtu jest pochylona — poprawia to równowagę, ale zmienia odsadki i kerning względem antykwy.

**Kąty optyczne.** W pochylonym kroju bezszeryfowym pnie i, n, l są równoległe. W szeryfowej kursywie asymetryczne szeryfy zaburzają równowagę i poszczególne litery dostają różne kąty (przy nominalnych 20° od ok. 13° do 21°). Procedura: ustal kąt na znaku symetrycznym (H), potem każdy znak dopasuj optycznie między dwoma H (HiH, HlH, HtH, HfH), na koniec sprawdź pary znaków symetrycznych z asymetrycznymi. Typowe poprawki: wyjście kreski w n i m cofnąć w stronę światła; f i t odchylić wstecz, żeby nie padały do przodu; nogi R i K wysunąć w prawo.

**Font zmienny.** Formy pochylone i formy kursywne mogą współistnieć w jednym pliku: wzdłuż osi znaki pochylone są podmieniane na kursywne. Żeby to interpolowało, każda forma kursywna potrzebuje swojej wersji pionowej. Warianty kursywne (kilka form g, y, v, w) udostępnia się jako alternatywy.

**Odmiany pochodne.** Pochylenie wsteczne powstaje tymi samymi przekształceniami z przeciwnym znakiem, czasem przez ekstrapolację z pary masterów pionowy–pochylony. Krój obracany (bez ścinania) nie ma zniekształceń, ale zmienia metryki pionowe.

**Znaki, których się nie pochyla.** Strzałki (pochylona strzałka w górę wskazuje w bok), piktogramy i figury geometryczne zostają pionowe; litery, cyfry, interpunkcja, waluty i znaki działań pochyla się jak tekst. Listę wyjątków trzymaj w parametrach i pokaż ją w raporcie.

**Kontrola zwrotna.** Odmiana pochodna nie zmienia decyzji projektowych antykwy. Zetnij wynik z powrotem o ten sam kąt i nałóż na antykwę: różnice mają być małe i gładkie. Garb, wklęśnięcie albo ostry narożnik w świetle, którego nie ma w antykwie, to błąd przekształcenia, nie korekta optyczna — wróć do konturu sprzed operacji, która go wprowadziła.

**Odsadki, kerning, próby.** Kotwice akcentów przesuwają się zgodnie z kątem. W odmianie pochylonej odsadki i kerning antykwy zostają; sprawdza się tylko pary z nawisami, które pochylenie zbliżyło (f, j, T, V, nawiasy, cudzysłowy). W kursywie prawdziwej kerning robi się od zera, bo formy są inne. Kursywę oceniaj w prawdziwym tekście, wiersz w wiersz z antykwą — ma mieć tę samą szarość i wysokość, a wyróżniać się formą.

## 10. Rozmiar optyczny

| | Mały (tekst, podpisy) | Duży (tytuły) |
|---|---|---|
| Kontrast | niższy | wyższy |
| Odsadki | luźniejsze | ciaśniejsze |
| Wysokość x i szerokość | większe | mniejsze |
| Detale | mocniejsze szeryfy, głębsze podcięcia, otwarte apertury | cienkie włosy, ostre narożniki |

Zmiana rozmiaru optycznego to przede wszystkim zmiana kontrastu. Schodząc do małego rozmiaru, dogrubiaj kreski cienkie, szeryfy i włosy kilkakrotnie mocniej niż kreskę grubą; odmiana do małego rozmiaru nie powstaje przez pogrubienie całego znaku o jedną wartość.

Kolejność liczenia: najpierw ustal nową wysokość x. Każdy pozostały wymiar przelicz na ułamek wysokości x (wymiar ÷ wysokość x), zmień ten ułamek o podany procent i pomnóż przez nową wysokość x. Wszystkie wymiary liczysz tą samą drogą — nie mieszaj zmian względem wysokości x ze zmianami wartości bezwzględnych.

Punkty odniesienia dla antykwy tekstowej z kontrastem: o ile odmiana mała różni się od dużej. Poza wysokością x każdy wymiar to ułamek wysokości x; kontrast to pień „n” do najcieńszego miejsca „o”. Antykwa A i B to dwa współczesne kroje cyfrowe z osią rozmiaru optycznego; pomiary są w `kalibracja.md`.

| Wymiar | Antykwa A, 12 wobec 72 pt | Antykwa B, 8 wobec 24 pt | Antykwa B, 8 wobec 60 pt | Skład gorący, 6 wobec 24 pt |
|---|---|---|---|---|
| Wysokość x względem korpusu | +3% | +7% | +12% | +15–20% |
| Pień ÷ wysokość x w odmianie małej | 0,20 | 0,19 | 0,19 | 0,20 |
| Kontrast, odmiana duża → mała | 3,2 → 1,9 (÷ 1,7) | 2,0 → 1,6 (÷ 1,2) | 3,2 → 1,6 (÷ 2,0) | ok. 5 → 3 (÷ 1,7) |
| Szerokość samego znaku | +4% | +6% | +9% | ok. +5% |
| Odsadki | +10–20% | bez zmian | bez zmian | ok. dwukrotnie większe |

Jak z tego korzystać (odmiana Regular):

1. **Wysokość x.** Odmiana tekstowa 10–12 pt: większa o 3%. Odmiana do 6–8 pt na ekran i do offsetu: większa o 7–12% — bliżej 7%, gdy odmiana duża jest do ok. 24 pt, bliżej 12%, gdy do 60 pt i więcej. Większa o 15–20% tylko w druku typograficznym i gazetowym w 6 pt.
2. **Kreska gruba.** Doprowadź pień do 0,19–0,20 wysokości x. Jeśli odmiana duża już ma ten stosunek, zostaje on bez zmian; jeśli jest lżejsza (odmiany tytułowe bywają: 0,15 w 60 pt), pień rośnie.
3. **Kreska cienka** wynika z kontrastu. Kontrast odmiany małej = kontrast odmiany dużej ÷ 1,7–2, gdy duża jest odmianą tytułową o ostrych włosach; ÷ 1,2, gdy „duża” to tylko odmiana 24 pt kroju tekstowego. Nie schodź poniżej 1,6 : 1. Kreska cienka = pień ÷ kontrast; szeryfy i włosy grubieją razem z nią.
4. **Szerokość samego znaku:** większa o 4–9%, więcej przy większej zmianie wysokości x.
5. **Odsadki** jako ułamek wysokości x: od zera do +20%; w jednostkach rosną razem z wysokością x. Pole poszerza się głównie przez szerszy znak i większą wysokość x, nie przez odsadki. Dwukrotnie większe odsadki to praktyka gorącego metalu w 6 pt.

Wynik oznacz w raporcie jako nieskalibrowany, dopóki nie obejrzysz próby w rozmiarze docelowym. Liczby dotyczą antykw tekstowych o umiarkowanym kontraście; dla krojów klasycystycznych i egipcjanek zmierz wzorzec tego rodzaju. W krojach bezszeryfowych o niskim kontraście grubości kresek się nie zmieniają; pracują odsadki i wysokość x (pomiar grotesku z osią rozmiaru, 17 pt wobec 28 pt: wysokość x większa o 4%, kreski bez zmian, odsadki n większe o 37%, odsadki o o 68%, pole n szersze o 11%).

Kontrola: przyrost kreski cienkiej jest kilkakrotnie większy niż grubej; pień odmiany małej Regular ma 0,19–0,20 wysokości x; obie odmiany, wyrenderowane każda w swoim rozmiarze, mają tę samą szarość.

## 11. Kapitaliki, cyfry, indeksy

Nie powstają przez skalowanie. Kapitaliki: wysokość nieco powyżej wysokości x, grubość kreski między minuskułą a wersalikiem, szerokość i odsadki luźniejsze niż w zmniejszonym wersaliku. Indeksy i ułamki: grubość dobrana do szarości tekstu, formy uproszczone.

## 12. Kontrola rodziny

- Każdą instancję wyrenderuj i przejdź listę oglądu — nie tylko mastery.
- Próba „schodów”: to samo słowo we wszystkich odmianach jedno pod drugim; przyrosty mają wyglądać równo, szerokość ma rosnąć płynnie.
- Próba mieszana: Regular z Bold i z kursywą w jednym wierszu — wysokości, linia bazowa i szarość kursywy względem antykwy.
- Statyki generuj z fontu zmiennego (instancer), nie osobną ścieżką — wtedy plik zmienny i statyczny dają ten sam kształt.
- Kerning sprawdź w instancjach pośrednich: para, która w jednym masterze ma wartość, a w drugim nie, interpoluje się do połowy — upewnij się, że to zamierzone.

## 13. Korekta według odmiany

Co sprawdzić w pierwszej kolejności, zależnie od miejsca w rodzinie.

| Odmiana lub właściwość | Pierwsza korekta |
|---|---|
| Najcieńsze | Ciągłość cienkich łuków, skosów, szeryfów i akcentów przy docelowym renderowaniu. Kropka i przecinek potrzebują proporcjonalnie więcej masy niż długi pień. |
| Regular, tekstowe | Wzorcowa szarość akapitu, relacja spacji do odstępu między literami, czytelność a e s. Ten skład jest miarą dla pozostałych odmian. |
| Pośrednie grube | Złącza n m r, oko e, talia s. Jeśli wada powstaje dopiero w środku zakresu — lokalna warstwa pośrednia. |
| Najgrubsze | Poszerz znaki wielotrzonowe, pilnuj szczelin i apertur, odciąż skrzyżowania. Po ponownym ustawieniu odsadek obejrzyj „rn”, „ri”, „cl” i pary z akcentami. |
| Wąskie i szerokie | W wąskiej rozdziel szerokość między pnie i miejsce potrzebne do rozpoznania liter. W szerokiej pilnuj długich poziomów, spłaszczenia łuków i wielkości bieli w n o m. Ciężar oceń także po zmianie samej szerokości. |
| Pochylone i kursywa | Kierunek i ciężar kresek po pochyleniu, nawisy f j, optyczne położenie akcentów, asymetria odsadek. |
| Rozmiary optyczne | W małym: otwarcie apertur, odporność cienkich elementów, zapas odstępów. W dużym: krzywizny, zakończenia i kerning w skali docelowej. |
| Szeryfowe, kontrastowe, pisanki, dekoracyjne | Szeryfowe: odstęp między pniami i między końcami szeryfów. Kontrastowe: włosy i kierunek naprężenia łuków. Pisanki: wejścia, wyjścia i ciągłość połączeń. Dekoracyjne: charakterystyczny detal zachowany w całym zakresie. |

Korektę dobieraj do rozmiaru użytkowego: wcięcie odciążające złącze wyrównuje szarość w drobnym druku, a w wielkim tytule staje się widocznym detalem.

## 14. Przestrzeń wieloosiowa

- **Każda oś ma mierzalny cel.** Grubość steruje grubością, szerokość szerokością, rozmiar optyczny dostosowaniem do stopnia pisma. Dla osi własnej zapisz, które elementy wolno jej zmieniać, które mają zostać stabilne i jaki zestaw znaków ujawni błędy. Naturalne poszerzenie znaków przy pogrubianiu nie zastępuje osi szerokości.
- **Testuj przecięcia osi.** Poza minimum, wartością domyślną i maksimum każdej osi sprawdź narożniki, środki odcinków i kombinacje wysokiego ryzyka: najgrubsza × najwęższa, najgrubsza × najmniejszy rozmiar optyczny, gruba × pochylona. Przesuwaj położenie płynnie i obserwuj naraz a e s m B 8, znaki z akcentami i kilka par kerningowych.
- **Naprawiaj na właściwym poziomie.** Ciemnieje jedno złącze — lokalna korekta znaku. Problem obejmuje całą rodzinę w konkretnej kombinacji osi — dodatkowy master w tym miejscu. Rysunki są dobre, ale nazwane odmiany wypadają w złych grubościach — położenia instancji albo mapowanie osi.
- **Zgodność eksportów.** Zakresy i nazwane instancje, opis stylów, nazwy i klasy grubości opisują tę samą rodzinę. Porównaj statyk z fontem zmiennym ustawionym na tych samych współrzędnych wszystkich osi: rysunek, szerokości, odsadki i kerning.

---

<!-- plik: odmiana-z-konturu.md -->

# Odmiana z gotowego konturu

Jak zbudować skryptem nowy master (cieńszy albo grubszy) z istniejącej odmiany, tak żeby był z nią zgodny punktowo i wyglądał na narysowany, a nie przeliczony. Czytaj przed każdą taką pracą w całości: większość reguł powstała z błędów, których nie widać w liczbach, tylko w obrazie.

Liczby w przykładach pochodzą z jednego przypadku — szeroki grotesk, pień 170 jednostek w odmianie wyjściowej, 70 w cienkiej, 250 w grubej, UPM 1000 — i pokazują rząd wielkości, nie normę.

## Spis treści

1. Zasada i kolejność pracy
2. Mapa pochodzenia znaków
3. Pomiar grubości i przesunięcie brzegu
4. Wysokości i strefy
5. Łuki
6. Złącza i wcięcia
7. Zakończenia kresek
8. Kreski proste, zbieżne i przecinające się
9. Znaki złożone: ogonek, cedylla, kreska przecinająca literę
10. Akcenty, kropki, małe znaki
11. Jakość krzywych
12. Odsadki i kerning nowego mastera
13. Kontrole przed oddaniem

## 1. Zasada i kolejność pracy

Sam offset konturu nie daje odmiany. Każdy punkt brzegu przesuwa się wzdłuż normalnej o ułamek **lokalnej** grubości kreski, a potem kolejne reguły poprawiają miejsca, w których taki przepis zawodzi: łuki, złącza, zakończenia, znaki złożone.

Kolejność:

1. Mapa pochodzenia znaków (punkt 2) — zanim przeliczysz pierwszy kontur.
2. Litery podstawowe: pomiar, przesunięcie, łuki, złącza, zakończenia.
3. Znaki złożone z liter podstawowych.
4. Akcenty, kropki, symbole.
5. Kontrole pomiarowe na każdym znaku (punkt 13), ogląd w dużej wspólnej skali, dopiero potem raport.

**Błąd w odmianie wyjściowej.** Wadę znalezioną w konturach wyjściowych (brak akcentu, zła forma znaku, element poza metrykami) popraw w osobnej warstwie poprawek: tabeli „znak → nowy kontur, nowa szerokość pola”, nakładanej na kontury wyjściowe przed budową wszystkich odmian. Plik wyjściowy zostaje nietknięty, poprawka trafia do każdej odmiany naraz, a porównanie przed/po ma wykazać zmianę wyłącznie w znakach z tabeli — w każdej odmianie. Poprawioną odmianę wyjściową oddaj jako kopię pliku z podmienionymi tylko tymi znakami i sprawdź, że pozostałe kontury, szerokości i tabele są identyczne. Poprawki tego rodzaju wymagają zgody projektanta — to zmiana w wydanym rysunku.

Po każdej zmianie reguły przebuduj **obie** skrajne odmiany i porównaj z poprzednim wynikiem: poprawka dla cienkiej potrafi zepsuć grubą. Odmiana już zaakceptowana ma po zmianie reguł zostać identyczna co do punktu; jeśli się zmieniła, pokaż różnicę przed/po.

## 2. Mapa pochodzenia znaków

Wypisz, z czego każdy znak jest zbudowany: Q = O + skośna kreska, ę = e + ogonek, ş = s + cedylla, Ł = L + przekreślenie, $ = S + kreska, litera z akcentem = litera + akcent. W gotowym pliku te znaki są zwykle zlane w jeden kontur i wyglądają jak osobne rysunki, ale powstały z litery podstawowej i tak mają powstawać w każdej odmianie: najpierw litera podstawowa, potem dodany element, którego krawędzie kończą się na jej konturze.

Dlaczego: znak liczony jako osobny kontur rozjeżdża się z literą. Promienie pomiaru trafiają w dodany element, więc litera wychodzi inna niż bez niego (przykład: brzuszek Q odbiegał od O o 28 j., dół ę od e o 13 j., ş od s o 77 j.). Oko widzi to natychmiast, bo te znaki stoją w tekście obok siebie.

- Mapę wyprowadź automatycznie: znaki, które w odmianie wyjściowej mają wspólne segmenty konturu co do punktu.
- Tą samą mapą sprawdź wynik: segmenty wspólne mają być identyczne, a segmenty ucięte przez dodany element mają leżeć na konturze litery podstawowej.
- Jeśli masz źródło z komponentami, bierz mapę z niego, nie z wygenerowanego pliku.

## 3. Pomiar grubości i przesunięcie brzegu

- Grubość lokalną mierz promieniem przez czerń, prostopadle do brzegu. Stosuj osobny mnożnik dla kresek pionowych i poziomych — złącza i cienkie poprzeczki zmieniają się wtedy proporcjonalnie, nie o stałą wartość.
- **Odmiana cieńsza ma mniejszy kontrast.** Wszystko, co w odmianie wyjściowej jest cieńsze od kreski nominalnej (góry e i s, poprzeczka e, gałęzie łuków przy pniu, akcenty), zbliża się do niej: stosunek do grubości nominalnej podnieś do potęgi ok. 0,3 zamiast skalować proporcjonalnie. Przykład: pień 170, góra e 123, poprzeczka 95 → pień 70, kreska pozioma 66, góra e 62, poprzeczka 56. Skalowanie proporcjonalne dało 54 i 42 — cienkie elementy krzywych były wyraźnie za cienkie. Przy pogrubianiu zmieniaj proporcjonalnie.
- Znaki zbudowane z tej samej kreski (= ÷ ≤ ≥ ± − + oraz kreski w € £ ¥) dostają ten sam przyrost grubości: poziomy ÷ i ≤ mają w każdej odmianie grubość poziomów =. Sprawdź je obok siebie w jednej próbie.
- Tam, gdzie promień wchodzi w drugą kreskę (złącze, ogonek, cedylla), grubość weź z najbliższych miejsc zmierzonych na czystej kresce i przelicz z własną styczną punktu. Pomiar przez złącze zostawia garb w świetle.
- Promień trafiający pod kątem ponad 25° w prostą innej części znaku nie jest pomiarem kreski. Koniec kreski wchodzący w inną część znaku (skos dwójki w podstawę) odmierzaj za ostatnim miejscem zmierzonym do przedłużenia drugiego brzegu po prostej.
- Brzeg światła odmierzaj od **gotowego**, już dopasowanego konturu zewnętrznego, w drugim przebiegu. Wzór liczony z własnej stycznej punktu gubi do 10 j. na narożnikach łuków, bo styczne obu brzegów się różnią.
- Pogrubiając, pilnuj świateł lokalnie: dwa równoległe brzegi rozdzielone bielą dzielą się zapasem ponad światło minimalne. Kliny między zbieżnymi kreskami (V, A, K) pomiń — zwężają się do zera z natury.
- Kontur, którego kreska w odmianie wyjściowej jest już cieńsza niż kreska nowej odmiany (litera w znaku zastrzeżenia), zostaje bez zmian.

## 4. Wysokości i strefy

- Brzeg w strefie wyrównania stoi, całą zmianę bierze brzeg przeciwny.
- **Skrajne wysokości każdego znaku zostają.** Najwyższy i najniższy punkt litery, cyfry, nawiasu czy całki traktuj jak strefę wyrównania, nawet jeśli nie leży na żadnej nazwanej linii kroju (dół nawiasu, ogon g, podstawa narysowana kilka jednostek nad linią). Bez tego zmiana grubości idzie po połowie w obie strony i znak robi się niższy (przykład: nawiasy krótsze o 66 j., ogony g i y o 31 j.).
- Gdy oba brzegi kreski wypadają w strefach (dolne ramię nawiasu: spód na dole znaku, wierzch na linii bazowej), zostaje brzeg wyznaczający wysokość znaku.
- Wyjątek: symbole środkowane (pauzy, znaki działań, strzałki, nieskończoność) cienieją symetrycznie wokół własnej osi i zachowują długość.
- Blokadę przypisuj **całemu łukowi**, którego wierzchołek leży w strefie — także jego ramionom, gdzie styczna jest skośna — a nie pojedynczym punktom według ich wysokości. Blokada punktowa wciąga narożniki łuku do środka i z superelipsy robi owal o nierównej kresce.
- Łuk kończy się na narożniku konturu i na odcinku prostym, nawet gdy łączy się z nim gładko. W znaku w kształcie S (całka) jeden ciąg normalnych biegnie od górnego haka przez skos do dolnego i blokada górnego wierzchołka przenosi się na dolny hak.
- Koniec ścięcia leżący na łuku zablokowanym w pionie zostaje na tym łuku. Przesunięcie ścięcia wzdłuż kreski po prostej wynosi je ponad wierzchołek łuku.

## 5. Łuki

- Zewnętrzny łuk z wierzchołkiem w strefie **przenoś w całości**: punkty kontrolne z odmiany wyjściowej ściśnij w poziomie od wierzchołka do nowego położenia boku (albo narożnika: ścięcia, wcięcia). Proporcje uchwytów zostają, więc zostaje charakter łuku. Światło odmierzaj potem od tego łuku o grubość docelową — w cienkiej odmianie światło przejmuje kształt zewnętrznego łuku, zamiast zostawać „kwadratowe” jak w grubej.
- Nie przesuwaj punktów zewnętrznego łuku po normalnych i nie skracaj jego uchwytów „aż grubość się wyrówna”: jedno i drugie ścina narożnik (przykład: kreska w narożniku u spadła do 55 przy 70 na boku — łuk wyglądał na przycięty).
- Kontrola: grubość wzdłuż ćwiartki łuku ma przechodzić jednostajnie od wartości boku do wartości wierzchołka. Bok brzuszka nie może wyglądać na wklęsły: przy cienkiej kresce płaski bok obok okrąglejszego światła daje takie złudzenie.

## 6. Złącza i wcięcia

**Złącze łuku z pniem** (n, m, h, r, u, brzuszki a d g q b p). W grubej odmianie gałąź jest długim, płaskim skosem, bo gruba kreska inaczej nie mieści się nad narożnikiem światła. Przeniesienie tego skosu do cienkiej odmiany daje złe wyniki w obie strony: przedłużony po stycznej robi głębokie wcięcie i chudą gałąź; rozciągnięty w poziomie z wcięciem na wysokości z odmiany grubej — ciężkie, płaskie wejście łuku w pień.

- Pierwszeństwo ma światło: narożnik światła pod gałęzią dostaje rysunek z odmiany wyjściowej przeniesiony na nowe końce, a zewnętrzny brzeg gałęzi to ten narożnik odsunięty o grubość docelową.
- Wcięcie wypada tam, gdzie odsunięty brzeg przecina pień albo ramię sąsiedniego łuku (środek m) — w cienkiej odmianie niżej i stromiej (przykład: n 450 → 439, m 418 → 414, środek m 424 → 400).
- W złączu ma zostać masa: gałąź przy pniu nie może być cieńsza niż w n tej samej odmiany.
- W grubej odmianie wierzchołek wcięcia między dwiema kreskami (y, g) nie może się cofać — zostaje przy przedłużeniu pnia i lekko się pogłębia, inaczej biel się zalewa.

**Wcięcie między dwiema kreskami** (noga R, brzuszki B i 3, ramię 5 przy pniu, skos 2 przy podstawie). Nie przesuwaj go po stycznych obu brzegów: przy ostrym wcięciu przecięcie stycznych ucieka o kilkadziesiąt jednostek (przykład: w R o 106 j., noga wisiała na szyjce 30 j.).

- Brzeg dochodzący do wcięcia licz jako odsunięcie **przeciwległego** brzegu tej samej kreski (światła albo zewnętrznego łuku) o grubość docelową. Wcięcie leży na przecięciu obu odsuniętych brzegów.
- Grubość mierz w poprzek kreski — promieniem prostopadłym do przeciwległego brzegu — nie do najbliższego punktu. Przy wcięciu najbliższym punktem bywa samo wcięcie, choć naprzeciw leży jeszcze brzeg kreski (159 j. do wcięcia, 180 j. w poprzek); odsunięty brzeg startuje wtedy w głębi kreski i łuk zaraz za pionem łamie się do środka.
- Dopiero tam, gdzie promień mija koniec brzegu, bierz najmniejszą odległość od wcięcia (szyjka). Punkty przeciwległego brzegu leżące przed pierwszym pomiarem w poprzek (prosta część nogi) pomiń.
- Metodę stosuj do jawnej listy znaków i każdy oglądaj przed/po: w brzuszkach przy pniu myli brzeg brzuszka z pniem, a ósemkę psuje.

**Inne złącza.**

- Węzeł na styku prostej i krzywej leży na przesuniętej prostej, w przecięciu z przedłużeniem stycznej krzywej: klin między skosem a podstawą (2, y, 3) przesuwa się wzdłuż prostej i nie zostawia zgrubienia. Różnicę wzdłuż stycznej potraktuj jako przedłużenie krzywej po prostej; rozciąganie całej krzywej pogrubia łuk w zakręcie.
- Wierzchołek wcięcia sunący po prostej zatrzymaj tam, gdzie część znaku za narożnikiem — jeśli w odmianie wyjściowej jest kreską — ma grubość docelową.
- Wąskie złącze dwóch prostych kresek (pierwiastek, w): wcięcie pogłębia się o połowę zmiany grubości podzieloną przez sinus połowy kąta i potrafi przebić przeciwległy brzeg. Masa złącza skaluje się jak kreska; wierzchołek nie schodzi poniżej ok. 60% tej wartości.
- Odcinki szczątkowe w źródle (1–6 j. między krzywą a prostą): narożnik licz tak, jakby ich nie było, a oba końce odcinka postaw w tym samym miejscu z odstępem z odmiany wyjściowej. Krótki odcinek między dwiema krzywymi (dno wcięcia klamry) bywa prawdziwym brzegiem i zostaje krawędzią.

## 7. Zakończenia kresek

- Poziome zakończenia nie zmieniają wysokości; pionowe przesuwają się tak jak zewnętrzny brzeg pnia (T, E, L zwężają się razem z H i n). Znaki działań, pauzy i strzałki zachowują długość.
- Ścięcie końca kreski rozpoznawaj z geometrii — krótki odcinek, od którego obu końców kontur odchodzi w tę samą stronę — nie z pomiaru. Promień ze ścięcia przechodzi przez krótki łuk i wygląda jak pomiar boku kreski; zakończenia s, e, g, c odjeżdżają wtedy o 20–50 j. i zmienia się apertura. Bok kreski rozpoznasz po tym, że większość punktów odcinka ma naprzeciw równoległy brzeg.
- Ścięcie między dwiema krzywymi zwęża się wokół własnego środka do grubości kreski (oś kreski zostaje). Gdy jeden brzeg jest zablokowany w strefie (ramię r, hak f), zostaje ten koniec. Ścięcie skośne z końcem na linii (ogon &) przesuwa się wzdłuż kreski tak, żeby dalej dotykało linii.
- **Kierunek uchwytu przy ścięciu zmienia się między odmianami.** W grubej odmianie wewnętrzny brzeg dochodzi do ścięcia skosem (rząd 30° do zewnętrznego), bo światło jest ciasne; przy cienkiej kresce biegnie prawie równolegle do zewnętrznego. Kąt między brzegami zmniejsz o stosunek długości ścięcia, a potem jeszcze o stosunek głębokości światła i drugi raz o stosunek długości ścięcia (33° → ok. 3°). Nie przedłużaj krzywej po prostej do węzła.
- Objawy błędu: spiczaste zakończenie z prostym skosem (kierunek z grubej odmiany bez zmian) albo wewnętrzna krawędź idąca długim skosem i narożnik o 10 j. grubszy od reszty kreski (kąt zmniejszony za mało).
- Krawędzie końcówki w cienkiej odmianie są prawie równoległe: różnica kątów rzędu 2–7°.

## 8. Kreski proste, zbieżne i przecinające się

- Kreski zbieżne (V, W, nogi A, skosy o brzegach odchylonych o 1–3°): odległość do przeciwległego brzegu mierz wzdłuż normalnej w punkcie pomiaru, nie do końca tamtej prostej, i daj odcinkowi osobne przesunięcie na każdym końcu (lekki obrót) — zbieżność maleje wtedy razem z grubością. Samo przesunięcie zostawia zbieżność w jednostkach (przykład: W 166–197 → po przesunięciu 62–98, po obrocie 66–81). Dokładny pion i poziom nie obracają się nigdy.
- **Korekta grubości przesuwa prostą równolegle.** Każda poprawka koloru lub grubości (także ręczna, w znaku już gotowym) przesuwa oba węzły odcinka prostego o ten sam wektor wzdłuż jego normalnej, a uchwyty sąsiednich krzywych jadą razem ze swoimi węzłami. Piony zostają pionami, poziomy poziomami, skosy zachowują kąt. Test: porównaj kąty wszystkich odcinków dłuższych niż ok. 8% UPM przed i po poprawce — odcinek, który był dokładnym pionem lub poziomem (odchylenie ≤ 0,15°), a po poprawce ma 0,15–20°, to błąd (`kontrola_odmiany.py --tylko proste`).
- Odcinki, które w odmianie wyjściowej leżą na jednej prostej (brzeg kreski przeciętej inną: ogon Q, przekreślenia), po zmianie grubości sprawdź: każdy fragment dostaje własne przesunięcie i krawędź się łamie (o kilka jednostek, widocznie). Krótszy fragment sprowadź na prostą dłuższego, przesuwając jego końce po sąsiednich krawędziach.
- Odcinek skurczony do zera psuje zgodność masterów (zapis konturów sześciennych usuwa odcinki zerowe i skleja współliniowe): zostaw mu 1 jednostkę, a mastery do interpolacji zapisuj w formacie źródłowym albo bez optymalizacji.

## 9. Znaki złożone: ogonek, cedylla, kreska przecinająca literę

Wspólna zasada: litera jest punkt w punkt literą podstawową (segmenty wspólne bierzesz z jej gotowej odmiany, fragmenty łuku przy styku wycinasz z jej krzywej), a dodany element kończy się na jej konturze.

Poprawkę nakładaną na gotową literę (np. korektę równowagi) nałóż na każdy znak, który tę literę zawiera — z akcentem, z cedyllą, w ligaturze — licząc przesunięcie raz, z litery podstawowej. Znak, który bierze literę z gotowego znaku podstawowego, ma ją już po poprawce: nałożona drugi raz przesuwa kontur podwójnie. Kontrola znaków złożonych (punkt 13) wykrywa oba błędy — brak poprawki w znaku pochodnym i podwójne nałożenie — dlatego uruchamiaj ją po każdej takiej zmianie.

**Ogonek.**

1. Nasada na konturze litery. Przy pniu i skosie węzeł idzie z krawędzią na tej samej wysokości. Na płaskim spodzie (ę, Ę, Ų) szerokość nasady idzie za grubością szyjki, nie za pniem, bo szyjka biegnie skosem.
2. Węzły ogonka (bok, ścięcie) zwężają się wokół osi kreski; dół ogonka to najniższy punkt znaku i zostaje na głębokości z odmiany wyjściowej.
3. Krzywe to rysunek odmiany wyjściowej przeniesiony na nowe węzły.
4. Zmierz szyjkę — najwęższe przejście między nasadą a światłem ogonka — i opuszczaj wewnętrzny węzeł boku, aż ma grubość przeliczoną jak każda kreska. W cienkiej odmianie światło ogonka robi się klinem. Bez tego kroku szyjka wychodzi o połowę cieńsza od reszty (29–32 przy kresce 60), a lewy dolny narożnik za gruby.

**Cedylla zlana z literą:** jak ogonek — litera z litery podstawowej, punkty styku na jej konturze; kształt samej cedylli z reguły ogólnej.

**Kreska przecinająca literę** (ogon Q): litera podstawowa bez zmian, kreska zachowuje swoje proste, a jej krawędzie kończą się tam, gdzie przecinają kontur litery.

## 10. Akcenty, kropki, małe znaki

- Strefy wyrównania litery nie dotyczą akcentów: górna krawędź tyldy nad małą literą trafia w wysokość wersalika i akcent spłaszcza się od dołu.
- Akut, grawis, podwójny akut i przecinek pod literą to równoległoboki — kreska biegnie po skosie, poziome boki są jej ścięciami. Zostaje wysokość i oś, szerokość skaluje się jak kreska, jednym mnożnikiem dla obu ścięć (klin zachowuje zbieżność). Pomiar ogólny bierze wysokość akcentu za grubość kreski i skraca akcent zamiast go pocieniać.
- Akcent, który w odmianie wyjściowej sięga granicy obszaru obcinania, sprawdź po zmianie grubości: w odmianie grubej rośnie w górę i granicę przekracza. Spłaszcz go wtedy w pionie od dolnej krawędzi tak, żeby góra wróciła na granicę (zasady: `diakrytyka.md` 7).
- Kropki skaluj wokół środka, nie przesuwaj brzegów (offset niszczy mały zaokrąglony kształt).
- Kropki interpunkcji zmniejszaj od linii, na której stoją: kropka, wykrzyknik, pytajnik i dolna kropka dwukropka trzymają dół; odwrócony wykrzyknik i pytajnik oraz górna kropka dwukropka i średnika — górę. Skalowane wokół środka wiszą nad linią bazową (przykład: 43 j.).
- Znaki w kółku, znaki alternatywne o nietypowej konstrukcji i najciaśniejsze znaki wielopoziomowe wymagają oka projektanta — oznacz je w raporcie.

## 11. Jakość krzywych

- Kierunki uchwytów w węzłach gładkich zostaw takie same jak w odmianie wyjściowej: zgodność kątów we wszystkich masterach wyklucza załamania w odmianach pośrednich. W narożnikach (ścięcia, wcięcia) kierunek może i powinien się zmieniać.
- Krzywe dopasowuj do przesuniętego brzegu według odległości geometrycznej (próbki rzutowane na krzywą, kilka poprawek), nie według parametru krzywej wyjściowej — inaczej dopasowanie ścina narożnik światła i łuk grubieje o kilkanaście jednostek.
- **Łuk nie może się „przełamać”.** Krzywa, w której uchwyt przy jednym końcu wyszedł wyraźnie krótszy niż w odmianie wyjściowej (długość uchwytu do cięciwy poniżej ok. 0,7 wartości wyjściowej), ma przy tym końcu ciasne zagięcie, a dalej biegnie prawie prosto. Oko czyta to jako złamanie, choć węzeł jest formalnie gładki.
  - Krzywa, której oba końce przesunęły się o ten sam wektor, jedzie w całości z rysunkiem odmiany wyjściowej — nie dopasowuj jej do próbek.
  - Krzywa z uchwytem zwiniętym prawie do zera (krótkie krzywe przy ścięciach: hak f, końce całki, cedylla) dostaje rysunek odmiany wyjściowej przeniesiony na nowe końce.
  - Po dopasowaniu krzywej sprawdź nie tylko grubość, ale i długości uchwytów: uchwyty o połowę krótsze względem cięciwy to znak, że krzywa obchodzi złe punkty.
- Po znalezieniu błędu w jednym znaku od razu przeszukaj cały zestaw pod kątem tego samego objawu.

## 12. Odsadki i kerning nowego mastera

Kerning odmiany wyjściowej przeniesiony bez zmian do odmiany grubszej robi pary ciaśniejsze (znaki rosną na zewnątrz), a do cieńszej — luźniejsze. Porównaj odmianę z wyjściową: `narzedzia/odstepy.py ODMIANA --wzorzec WYJŚCIOWA` i przelicz pary, które zmieniły odległość konturów o więcej niż kilka jednostek.

Nie zgaduj mnożników. Zmierz odstępy par w nowym masterze i w wyjściowym i dobierz mnożnik z mediany; pary, które zrobiły się za ciasne (T z minuskułą w odmianie grubej), popraw osobno. Po zmianie skrajnych wysokości znaków (nawiasy, klamry) przelicz ich pary od nowa.

## 13. Kontrole przed oddaniem

Ogląd: każdy znak w dużym powiększeniu, czarnym wypełnieniem, **we wspólnej skali** dla wszystkich znaków, z konturem odmiany wyjściowej w tle. Próba słów w 70 px nie pokazuje zdeformowanych złączy, a podgląd skalowany do pola każdego znaku fałszuje grubość kreski.

Pomiary na każdym znaku, każdy osobnym skryptem:

| Kontrola | Co wykrywa |
|---|---|
| Grubość kreski w każdym segmencie wobec oczekiwanej | elementy za cienkie lub za grube, zbieżność skosów, akcenty bez pocienienia |
| Najwyższy i najniższy punkt wobec odmiany wyjściowej | znaki skrócone, kropki nad linią bazową |
| Znak złożony wobec litery podstawowej (segmenty wspólne i ucięte) | litera zmieniona przez dodany element |
| Współliniowość odcinków leżących na jednej prostej | złamana krawędź kreski przecinającej |
| Proporcje uchwytów (uchwyt do cięciwy) wobec odmiany wyjściowej | łuki przełamane, uchwyty zwinięte |
| Kierunek odcinków prostych, załamania, odcinki zwinięte | obrócone ścięcia, kolizje konturu |
| Zgodność masterów, załamania w odmianach pośrednich, sanityzacja pliku | błędy interpolacji i produkcji |

Wszystkie te pomiary robi `narzedzia/kontrola_odmiany.py WYJŚCIOWA.otf ODMIANA.otf` (oczekiwana grubość z reguły punktu 3: osobne mnożniki dla pionów i poziomów, elementy cieńsze od kreski nominalnej w odmianie cieńszej z potęgą 0,3); ogląd we wspólnej skali z konturem wyjściowym pod spodem: `narzedzia/arkusze.py ODMIANA.otf --wzorzec WYJŚCIOWA.otf --duze`. Każde wskazanie obejrzyj z węzłami, zanim uznasz je za szum pomiaru. W raporcie podaj, które kontrole wykonano, z jakim wynikiem i co zostało do ręcznej oceny.

---

<!-- plik: technika-produkcja.md -->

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

---

<!-- plik: kalibracja.md -->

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

---

<!-- plik: rejestr-regul.md -->

# Rejestr reguł

Reguły dopisane do instrukcji po poprawkach i błędach, od najnowszej. Każdy wiersz: data, reguła w jednym zdaniu, gdzie jest zapisana, co ją wywołało. Pełna treść reguły jest we wskazanym pliku — rejestr służy do szybkiego przypomnienia i do sprawdzenia, czy podobny przypadek już wystąpił.

Zapis nowej pozycji: wiersz na górze tabeli. Bez nazw źródeł, krojów, projektów i bez cytatów (zasady: `SKILL.md`, „Pamięć i uzupełnianie instrukcji”).

| Data | Reguła | Gdzie | Co ją wywołało |
|---|---|---|---|
| 2026-12-20 | Napis w polu o skośnych końcach pochyla się w tę samą stronę i o ten sam kąt co końce pola; przy końcach „\” daje się pochylenie wsteczne albo odbija pole | `rodzina-interpolacja.md` 9 | Litery pochylone w przód w ramionach emblematu ściętych w drugą stronę wyglądały na odwrócone |
| 2026-12-14 | Napięcie łuków i symetrię węzłów mierzy `luki.py`; przy porównaniu wersji podaj medianę napięcia zewnętrznego i wewnętrznego obu wersji oraz głębokość wcięć w złączach | `SKILL.md` narzędzia, `narzedzia/luki.py` | Przebudowana wersja kroju miała wszystkie łuki zewnętrzne okrąglejsze (0,59 → 0,53) przy niezmienionych wewnętrznych, a ogląd arkusza tego nie pokazał |
| 2026-12-14 | Kolizją jest też zbliżenie poniżej ok. 0,22 pnia + 8 j., nie tylko nachodzenie konturów; sprawdzane we wszystkich narożnikach osi | `odsadki-kerning.md` 11 | Kontrola „0 styków” przepuściła kilkadziesiąt par oddalonych o 0–2 j. w odmianach skrajnych |
| 2026-12-14 | Kerning większy niż połowa szerokości węższego znaku pary to błąd automatu | `odsadki-kerning.md` 11 | Automat rozsuwający kolizje dał +577 i +309 j. w parach z „j” |
| 2026-12-14 | Kąt akcentów skośnych stały w osiach rodziny ±3° | `diakrytyka.md` 1 | Kąt akutu zmieniał się w osi grubości z 53° do 43° |
| 2026-12-14 | Obcinanie przez metryki sprawdzane też dla znaków bez akcentów (wydłużenia dolne, nawiasy) w odmianie najcieńszej i najgrubszej | `technika-produkcja.md` 3 | p, q i nawiasy wychodziły poniżej obszaru obcinania już w odmianie najcieńszej |
| 2026-12-14 | Kierunek konturów sprawdzany na każdym znaku w każdym masterze; po pogrubianiu mitrą kontrola pętli w ostrych złączach | `technika-produkcja.md` 2 | Niespójny kierunek konturów w części znaków |
| 2026-12-14 | Font zmienny badany na narożnikach osi i położeniach pośrednich; `kontrola_odmiany` nie wykrywa wad odmiany wyjściowej; podglądy wypełniane regułą nonzero | `SKILL.md` narzędzia, `narzedzia/twlib.py` | Podgląd parzysto-nieparzysty pokazywał fałszywe dziury w nakładkach TTF; wady wspólne obu odmian uchodziły porównaniu |
| 2026-12-14 | Porównaj wersje na pełnym zestawie: zmieniają się tylko znaki ze zlecenia, zmiany `avar`/`fvar`/masterów nazwane osobno | `SKILL.md` kontrole pomiarowe 9 | Poprawka kilku znaków zmieniła po cichu położenie instancji i kształt znaków spoza zlecenia |
| 2026-12-14 | Ogonek w odmianach grubych: prawy górny punkt nasady na prawej krawędzi nogi, 0 ±1 j., sprawdzony też w instancjach pośrednich | `diakrytyka.md` 3 | Ogonek wystawał w bok od nogi w odmianie najgrubszej, a w instancjach pośrednich rozjeżdżał się o 10–35 j. |
| 2026-12-14 | Przecinek pod literą ma budowę przecinka interpunkcyjnego kroju, nie kreski akutu | `diakrytyka.md` 3 | Przecinek pod ș ț ķ narysowany jako krótka kreska skośna |
| 2026-12-14 | Odstęp akcentu od litery nie rośnie z grubością; akcent pogrubiany w górę i na boki | `diakrytyka.md` 1 | Akcenty w odmianie najgrubszej odsunięte od litery dalej niż w najcieńszej |
| 2026-12-14 | Znak dopasowany do węższej proporcji nie jest skalowany w poziomie; grubość odtwarzana przesunięciem brzegów, test promieniowy wobec znaku pokrewnego ±3% | `rodzina-interpolacja.md` 8 | Cyfra zwężona skalowaniem miała boki łuku cieńsze od dołu i wyglądała na nierówną optycznie |
| 2026-12-14 | Korekta grubości przesuwa prostą równolegle; pion i poziom nie mogą stać się skosem | `odmiana-z-konturu.md` 8 | Po korekcie koloru piony i poziomy kilku znaków przechyliły się o 0,5–6° |
| 2026-12-14 | Krawędź przechodząca przez linię strefy biegnie bez uskoku większego niż 3 j. | `geometria-liter.md` 9 | Schodki na pniach przy wysokości x po dopasowaniu wysokości |
| 2026-12-14 | Po kerningu automatycznym stała lista par klasycznych; zero w niej to błąd | `odsadki-kerning.md` 11 | Kerning liczony metodą pola zostawił zera w P. T. Y. i Wa |
| 2026-12-14 | Font zmienny: metryki pionowe sprawdzane we wszystkich narożnikach osi, `STAT` z wartościami, `gasp` obecny | `technika-produkcja.md` 8 | Akcenty wersalików w odmianie najgrubszej przekraczały metryki; brak wartości `STAT` i tabeli `gasp` |
| 2026-12-14 | Każdą parę liter podstawowych porównaj z tą samą parą ze znakiem z akcentem; zero przy niezerowej parze podstawowej to znak poza klasą | `odsadki-kerning.md` 7 i 11 | W kroju z gęstym kerningiem około 200 par z polskimi akcentami miało 0 zamiast −80 do −160 (To/Tó, AV/ĄV, cł/ćł) |
| 2026-12-14 | Kerning przeniesiony do odmiany grubszej porównaj z wyjściową: znaki rosną na zewnątrz i pary się zacieśniają | `odmiana-z-konturu.md` 12 | W odmianie najgrubszej z kerningiem odmiany wyjściowej kilkaset par było ciaśniejszych o 25–30 j. |
| 2026-12-14 | Znaki z tą samą kreską (= ÷ ≤ ≥ ± −) dostają w odmianie ten sam przyrost grubości poziomej | `odmiana-z-konturu.md` 3 | W odmianie najgrubszej poprzeczki ÷ i ≤ zostały prawie w grubości wyjściowej, a = przybrało |
| 2026-12-14 | Kontrole pomiarowe mają gotowe skrypty w `narzedzia/`; pomiaru, którego brakuje, nie liczy się jednorazowo w rozmowie, tylko dopisuje jako skrypt | `SKILL.md` narzędzia i kontrole | Pomiary z wcześniejszych prac istniały tylko w kodzie poszczególnych projektów, a skill odsyłał do nich bez narzędzi |
| 2026-12-14 | Poprawkę rysowaną przez projektanta przenoś na węzły istniejącego konturu; ruszona tylko poprawiana krawędź; w literze symetrycznej przenieś lustrzanie; zaakceptowany znak zamrożony | `SKILL.md` praca z użytkownikiem | Przegląd i akceptacja znaków na stronie z rysowaniem, przeciąganiem brzegu i komentarzami |
| 2026-12-14 | Zatwierdzoną poprawkę jednego miejsca proponuj w miejscach o tym samym ciągu segmentów w tej samej grupie znaków; projektant może zostawić ją lokalnie | `SKILL.md` praca z użytkownikiem | Wspólne poprawki punktów w kroju grubym, przenoszone na analogiczne łuki i narożniki |
| 2026-12-14 | Napięcie łuku mierzone na prostej od środka cięciwy do przecięcia stycznych (0 fazka, ok. 0,41 koło, 1 narożnik); harmonizacja: krzywizna w węźle gładkim, napięcie łuków tej samej roli, potem uchwyty | `geometria-liter.md` 9 | Harmonizacja łuków po ręcznych poprawkach punktów |
| 2026-12-14 | Narożnik otwarty dostaje tę samą strukturę punktów we wszystkich masterach; ostry narożnik zamknięty to jeden punkt na przecięciu łuku z prostą | `technika-produkcja.md` 2 | Otwieranie narożników w masterze grubym przy zachowaniu interpolacji |
| 2026-12-08 | Przy cofaniu boku brzuszka brzeg zewnętrzny i brzeg światła przesuwają się o tyle samo; zanik zaczyna się za brzegiem światła | `geometria-liter.md` 12 | W grubych odmianach brzeg światła dostał mniejsze przesunięcie i bok brzuszka schudł o 5–10 j. |
| 2026-12-08 | Korektę równowagi wdrażaj jako regułę z wartością docelową, nie stałym przesunięciem; po wdrożeniu zmierz z obrazu i wskaż odmiany ze starą równowagą | `geometria-liter.md` 12 | Wybrany wariant korekty S i s wymagał innego przesunięcia w każdej literze |
| 2026-12-08 | Poprawkę gotowej litery nakładaj na wszystkie znaki z tą literą, licząc ją raz z litery podstawowej; znak budowany z gotowego znaku podstawowego ma ją już nałożoną | `odmiana-z-konturu.md` 9 | Znaki z cedyllą dostały korektę dwa razy — wykryła to kontrola znaków złożonych |
| 2026-12-07 | Obcinanie akcentów mierz w każdej odmianie, nie tylko w wyjściowej; akcent dociśnięty do granicy dociskaj ponownie po zmianie grubości | `diakrytyka.md` 7, `odmiana-z-konturu.md` 10 | Kółko i akut poprawione w odmianie wyjściowej do granicy 950 w odmianie grubej wyszły na 959 i 971 |
| 2026-12-07 | Akcent obcinany w kroju będącym w użyciu poprawia się w znaku (spłaszczenie od dolnej krawędzi, akcent wersalikowy nad wydłużeniem), nie metrykami | `diakrytyka.md` 7 | Podniesienie obszaru obcinania zmieniłoby interlinię w istniejących składach |
| 2026-12-07 | Brakujący karon pionowy bierz z „ď ť” tego samego kroju: rysunek, wysokość, odstęp od pnia i przyrost pola | `diakrytyka.md` 7 | „Ľ” bez znaku i „ľ” z daszkiem nad literą |
| 2026-12-07 | Błąd w konturach wyjściowych poprawiaj w warstwie poprawek nakładanej przed budową wszystkich odmian; plik wyjściowy zostaje, różnica tylko w znakach z tabeli | `odmiana-z-konturu.md` 1 | Wady diakrytyki odmiany wyjściowej dziedziczyły wszystkie odmiany |
| 2026-12-07 | Diakrytykę projektuje się i sprawdza językami: kierunek, kąt i położenie każdego znaku, forma przyłączona albo osobna według języka, pomiar skryptem i ogląd w słowach | `diakrytyka.md`, `SKILL.md` kontrole | Wymaganie: instrukcja ma weryfikować kształty, kierunek, ułożenie i proporcje znaków diakrytycznych naturalne w danym języku |
| 2026-12-07 | Krzywa, której oba końce przesunęły się o ten sam wektor, zachowuje rysunek odmiany wyjściowej; krzywa z uchwytem zwiniętym do zera dostaje ten rysunek przeniesiony na nowe końce | `odmiana-z-konturu.md` 11 | Zewnętrzny łuk kolana w dwójce wyglądał na złamany: uchwyt przy pionie skrócił się o jedną piątą |
| 2026-12-07 | Po znalezieniu błędu w jednym znaku przeszukaj cały zestaw pod kątem tego samego objawu | `SKILL.md` kontrole, `odmiana-z-konturu.md` 11 | Ten sam rodzaj błędu (łuk złamany) został wskazany dwa razy z rzędu w kolejnych znakach |
| 2026-12-07 | Grubość w złączu mierz w poprzek kreski, nie do najbliższego punktu; po dopasowaniu krzywej sprawdź długości uchwytów | `odmiana-z-konturu.md` 6 | Zewnętrzny łuk nogi R łamał się przy pionie: odsunięty brzeg startował 8 j. w głębi kreski |
| 2026-12-07 | Znak zbudowany z innego znaku powstaje z niego w każdej odmianie; przed budową odmiany wypisz mapę pochodzenia znaków | `odmiana-z-konturu.md` 2 i 9, `SKILL.md` zasady stałe | Brzuszek Q odbiegał od O o 28 j.; wcześniej dół ę od e, ş od s |
| 2026-12-07 | Równowagę S i s mierz z obrazu: dolna lewa końcówka wystaje poza górną część o 2,5–5% szerokości; poprawia się górny brzuszek, nie końcówkę | `geometria-liter.md` 12, `kalibracja.md` | Litera uciekała górą w lewo; przesunięcie samej końcówki pogorszyło sprawę |
| 2026-12-07 | Niejednoznaczną uwagę o położeniu elementu najpierw zmierz i pokaż w dwóch wariantach | `SKILL.md` typowe błędy, `geometria-liter.md` 12 | Uwaga o końcówce s została odczytana na jeden sposób i trafiła źle |
| 2026-12-07 | Wcięcie między dwiema kreskami licz jako przecięcie odsunięć przeciwległych brzegów, nie po stycznych | `odmiana-z-konturu.md` 6 | Noga R wisiała na szyjce 30 j.; ramię 5 przy pniu za grube; skos 2 nierówny |
| 2026-12-07 | Skrajne wysokości każdego znaku zostają we wszystkich odmianach; kropki interpunkcji zmniejszają się od linii, na której stoją | `odmiana-z-konturu.md` 4 i 10 | Kropka 43 j. nad linią bazową, nawiasy krótsze o 66 j., ogony g i y o 31 j. |
| 2026-12-07 | Odcinki leżące na jednej prostej zostają współliniowe po zmianie grubości | `odmiana-z-konturu.md` 8 | Krawędź ogona Q złamana o 6 j. na przejściu przez brzuszek |
| 2026-12-07 | Raportu „sprawdzone” nie wolno opierać na samym oglądzie arkuszy: obowiązują pomiary wysokości, znaków złożonych, złączy, współliniowości i uchwytów | `SKILL.md` kontrole pomiarowe, `odmiana-z-konturu.md` 13 | Po przeglądzie arkuszy użytkownik wskazał sześć błędnych znaków, a pomiar wykazał kolejne |
| 2026-12-07 | Wskazania kontroli nie uznawaj za szum bez obejrzenia znaku z węzłami | `SKILL.md` typowe błędy | Krótkie uchwyty w ogonkach uznane za szum okazały się realnym błędem |
| 2026-12-07 | Ogonek i cedyllę buduj osobno od litery; szyjka ogonka ma grubość przeliczoną jak kreska; ogonek sięga tak głęboko jak w odmianie wyjściowej | `odmiana-z-konturu.md` 9 | Ogonek zmieniał grubość dołu litery; szyjka o połowę cieńsza od reszty |
| 2026-12-07 | Kąt między brzegami przy ścięciu maleje z długością ścięcia i z głębokością światła; krawędzie końcówki w cienkiej odmianie są prawie równoległe | `odmiana-z-konturu.md` 7, `kalibracja.md` | Wewnętrzna krawędź końcówki s szła długim skosem, narożnik za gruby |
| 2026-12-06 | W złączu łuku z pniem pierwszeństwo ma światło; zewnętrzny brzeg gałęzi to narożnik światła odsunięty o grubość docelową | `odmiana-z-konturu.md` 6 | Łuki m zalane i płaskie, wcięcie za wysoko |
| 2026-12-06 | Zewnętrzny łuk z wierzchołkiem w strefie przenoś w całości; nie przesuwaj go po normalnych | `odmiana-z-konturu.md` 5 | Łuk w u i y wyglądał na przycięty: kreska w narożniku cieńsza niż na boku |
| 2026-12-06 | Kontrola kształtu znak po znaku wobec odmiany wyjściowej jest obowiązkowa; akcenty-równoległoboki skaluj w poprzek skosu; kreski zbieżne obracaj | `odmiana-z-konturu.md` 8, 10 i 13 | Akcenty skracały się zamiast pocieniać, skosy A V W miały przesadzoną zbieżność |
| 2026-12-06 | Odmiana cieńsza ma mniejszy kontrast: elementy cieńsze od kreski nominalnej zbliżają się do niej (potęga ok. 0,3) | `odmiana-z-konturu.md` 3 | Cienkie elementy krzywych za cienkie po proporcjonalnym przeliczeniu |
| 2026-12-06 | Ścięcie końca kreski rozpoznawaj z geometrii, nie z pomiaru; zwężaj je wokół własnego środka | `odmiana-z-konturu.md` 7 | Zakończenia s, e, g odjeżdżały o 20–50 j. |
| 2026-12-05 | W grubej odmianie wierzchołek wcięcia między dwiema kreskami nie cofa się, tylko lekko pogłębia | `odmiana-z-konturu.md` 6 | Wcięcie w y zalało się przy pogrubianiu |
| 2026-12-05 | Bok brzuszka nie może wyglądać na wklęsły; w złączu z pniem ma zostać masa jak w n | `odmiana-z-konturu.md` 5 i 6 | Lewa strona a wyglądała na wklęsłą, złącza za chude |
| 2026-12-05 | Odmianę ze skryptu oglądaj w dużym powiększeniu, czarnym wypełnieniem, we wspólnej skali dla wszystkich znaków | `odmiana-z-konturu.md` 13 | Cienka odmiana oddana jako spójna miała zdeformowane złącza i znaki |
| 2026-12-05 | Materiał archiwalny: kontur z rysunków, grubość i szarość z odbitek; jeden master z jednego stopnia pisma; cechy wymuszone technologią do decyzji | `geometria-liter.md` 11 | Analiza rysunków produkcyjnych z epoki metalu |
| 2026-12-05 | Rozmiar optyczny to przede wszystkim zmiana kontrastu; wymiary liczone jako ułamek wysokości x | `rodzina-interpolacja.md` 10, `kalibracja.md` | Pomiar krojów z osią rozmiaru optycznego |
| 2026-12-05 | Pochylenie: po ścinaniu przywróć grubości łuków i rdzenia S, wstaw węzły w ekstremach bez zmiany kształtu; strzałek i piktogramów nie pochylaj | `rodzina-interpolacja.md` 9 | Odmiana pochylona szerokiego grotesku po dwóch rundach poprawek |
| 2026-12-04 | Rdzeń S zależy od rodzaju pisma: w grotesku płaski, o grubości pnia; regułę wiąż z rodzajem pisma | `geometria-liter.md` 5, `SKILL.md` zasady stałe | Test instrukcji: zbyt ogólna reguła o S pogorszyła wynik w grotesku |
| 2026-12-04 | Budowa cyfr, interpunkcji, akcentów łaciny rozszerzonej, szerokości wersalików, metody startowe kursywy | `geometria-liter.md` 6–8, `rodzina-interpolacja.md` 9 | Uzupełnienie z podręcznika projektowania krojów |
| 2026-12-02 | Znak dorabiany do zestawu bierze detale z liter już narysowanych; krzywe po narysowaniu harmonizuj | `geometria-liter.md` 10 | Dorobiona litera Z miała zakończenia niepasujące do reszty kroju |
| 2026-12-02 | Kontur odtwarzany ze wzoru jest obrysowany, nie wektoryzowany: prosta to prosta, łuk to 2–3 węzły | `geometria-liter.md` 9 i 10 | Odtwarzanie alfabetu z grafiki |
| 2026-11-27 | Pogrubianie na zewnątrz z ochroną świateł; odsadki przed kerningiem; klasy z wyjątkami; warunki odbioru | `rodzina-interpolacja.md` 4, `odsadki-kerning.md`, `SKILL.md` warunki odbioru | Instrukcja balansu optycznego podana przez użytkownika |
| 2026-11-27 | Krój modułowy: elementy nie stykają się w najgrubszej odmianie; skalowanie grubości jednakowe we wszystkich szerokościach | `rodzina-interpolacja.md` 4 | Krój z poziomych pasków jako font zmienny |

---

<!-- plik: program-treningowy.md -->

# Program treningowy

Cel: zastąpić liczby zapamiętane pomiarem i sprawdzić własne oko o wzorzec. Każde ćwiczenie kończy się wpisem do `kalibracja.md`: wynik liczbowy, największe błędy, wniosek sformułowany jako reguła na przyszłość.

Wzorce to dobrze wykonane kroje na otwartej licencji albo kroje wskazane przez użytkownika — po jednym z każdego rodzaju: neogrotesk, grotesk, humanistyczny bezszeryfowy, geometryczny, renesansowy, przejściowy, klasycystyczny, egipcjanka, monospace. Pobranie plików wymaga zgody użytkownika; w pierwszej kolejności użyj krojów już dostępnych na dysku. Wzorce służą do pomiaru i porównania — konturów się nie kopiuje. W zapisie pomiarów oznaczaj wzorce rodzajem i literą (grotesk A, antykwa B), nie nazwą handlową.

## Ćwiczenie 1 — Pomiar wzorców

Dla co najmniej sześciu krojów z różnych rodzajów zmierz i zestaw w tabeli: wysokość x, wersalik, wydłużenia; grubość pnia minuskuły i wersalika, kreski poziomej, maksimum łuku; overshoot łuków i wierzchołków; szerokość n, o, H, O; odsadki n, o, H, O; średnicę kropki nad i; stosunek grubej kreski do cienkiej; kąt osi kontrastu.

**Zaliczenie:** tabela kompletna i pięć zapisanych prawidłowości (np. stosunek odsadki o do n w każdym rodzaju), które zastępują zakresy z `geometria-liter.md`.

## Ćwiczenie 2 — Widzenie korekt

Dla każdej pozycji z katalogu korekt optycznych wygeneruj parę: wersja matematyczna i wersja skorygowana (poprzeczka H w środku i podniesiona; o bez overshootu i z nim; kreski równej grubości i zróżnicowane; X ze skosami prostymi i rozsuniętymi; S symetryczne i z mniejszą górą). Wyrenderuj obie w rozmiarze tekstowym i dużym, obejrzyj, opisz różnicę.

**Zaliczenie:** dla każdej korekty zapisana wielkość, przy której wersja skorygowana wygląda równo, i wielkość, przy której korekta zaczyna być widoczna jako błąd.

## Ćwiczenie 3 — Znaki kontrolne w pięciu rodzajach

Narysuj n, o, H, O z parametrów w pięciu rodzajach (np. renesansowy, klasycystyczny, grotesk, geometryczny, egipcjanka). Każdy komplet przejdź pętlą pracy.

**Zaliczenie:** ciągi „nnoonn HHOOHH” przechodzą listę oglądu w 16 px i 72 px; proporcje (szerokość do wysokości, kontrast, overshoot) mieszczą się w 5% od wzorca tego rodzaju albo odstępstwo jest zapisane jako decyzja.

## Ćwiczenie 4 — Ślepa próba odsadek

Weź wzorzec, zapisz jego odsadki i usuń je z kopii roboczej. Ustaw odsadki od zera według `odsadki-kerning.md`, nie zaglądając do oryginału. Porównaj.

**Zaliczenie:** mediana błędu bezwzględnego do 8 jednostek (UPM 1000), brak znaku z błędem powyżej 25, zgodny porządek klas (proste > okrągłe > skośne). Przeanalizuj pięć największych rozbieżności: czy to twój błąd, czy decyzja projektanta wynikająca z kształtu.

## Ćwiczenie 5 — Ślepy kerning

Z kopii wzorca usuń kerning, zachowując odsadki. Ustaw 60 par z listy w `odsadki-kerning.md` (po dziesięć z bloków 1–6). Porównaj z oryginalną tabelą.

**Zaliczenie:** zgodny znak (ujemny, zero, dodatni) w co najmniej 90% par, mediana błędu do 10 jednostek. Zapisz, w których typach par systematycznie przesadzasz lub niedociągasz.

## Ćwiczenie 6 — Interpolacja

Narysuj a e s g n o H O R S w masterach Light i Black oraz niezależnie Regular. Sprawdź zgodność, wygeneruj instancję środkową, porównaj z własnym Regular, przeszukaj instancje pod kątem załamań.

**Zaliczenie:** zgodność bez błędów; zero załamań powyżej 2°; instancja środkowa przechodzi listę oglądu albo wskazano znaki wymagające mastera pośredniego z uzasadnieniem; siedem odmian w próbie „schodów” wygląda na równe stopnie.

## Ćwiczenie 7 — Polskie znaki

Do dwóch kompletów z ćwiczenia 3 (jeden szeryfowy, jeden bezszeryfowy) dorysuj ą ć ę ł ń ó ś ź ż i wersaliki. Porównaj kąt kreski, formę i przyłączenie ogonka oraz położenie ukośnika ł ze wzorcem zaprojektowanym przez polskiego projektanta lub z krojem uznanym za poprawny w polszczyźnie.

**Zaliczenie:** próba „Zażółć gęślą jaźń / ŻÓŁĆ ŚNIĄCĄ GĘŚ” bez kolizji i obcięć przy ciasnej interlinii; ogonki wyglądają na część litery; pary z listy polskiej w kerningu obejrzane.

## Ćwiczenie 8 — Kursywa

Dla n o a e s H O V z bezszeryfowego kompletu wygeneruj trzy wersje przy 12°: samo ścinanie, metodę A i metodę B z `rodzina-interpolacja.md`. W każdej zmierz pień, kreskę poziomą, grubość łuku po obu przekątnych, rdzeń s i oba ramiona V; zestaw z antykwą. Potem skoryguj najlepszą wersję ręcznie. Dla kompletu szeryfowego narysuj formy kursywne a e f n i dopasuj ich kąty między dwoma H.

**Zaliczenie:** po korekcie grubości łuków, rdzenia s i ramion V mieszczą się w 3% wartości z antykwy (pnie mogą być świadomie do 3% cieńsze); o nie wygląda na bardziej pochylone od n; węzły ponownie w ekstremach; w wierszu mieszanym kursywa ma szarość antykwy. Zapisz, która metoda startowa dała mniej pracy ręcznej.

## Ćwiczenie 9 — Mały krój od początku do końca

Znaki słów „adhesion” i „HAMBURG” plus polskie znaki, kropka, przecinek, spacja. Pełna ścieżka: karta DNA → znaki → odsadki → kerning → dwa mastery → font zmienny i statyki → walidacja → próby z plików wynikowych → raport.

**Zaliczenie:** wszystkie bramki z `SKILL.md` przeszły, walidacja bez błędów, raport w formacie z sekcji „Praca z użytkownikiem”.

## Po treningu

Przejrzyj `kalibracja.md` i wypisz na jej początku najwyżej dziesięć reguł, które najbardziej zmieniły twoje wyniki. To one, razem z `rejestr-regul.md`, są czytane na początku następnej pracy.

---

<!-- plik: narzedzia -->

## Narzędzia

Skrypty pomiarowe i próby leżą w repozytorium w folderze `narzedzia/` (lista i zastosowanie: część „Narzędzia” na początku tego dokumentu). Bez dostępu do plików skilla poproś użytkownika o ich uruchomienie albo o folder `narzedzia/` z repozytorium.

