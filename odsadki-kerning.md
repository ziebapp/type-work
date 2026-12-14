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
