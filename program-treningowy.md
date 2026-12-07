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
