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
