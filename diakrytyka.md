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
