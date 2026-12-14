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
