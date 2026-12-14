# type-work — konstrukcja liter

Instrukcja dla modeli językowych: jak projektować i poprawiać litery i kroje pisma — konstrukcja znaków, korekty optyczne, odsadki, kerning, rodzina odmian, interpolacja, odmiana budowana z gotowego konturu, produkcja plików.

Instrukcja sama się uzupełnia: gdy w pracy pojawia się reguła, której tu nie ma, model dopisuje ją według procedury z `SKILL.md` („Pamięć i uzupełnianie instrukcji”) i zapisuje w `rejestr-regul.md`.

## Pliki

| Plik | Zawartość |
|---|---|
| `SKILL.md` | Wejście: zasada nadrzędna, pętla pracy, kontrole przed raportem, etapy, karta DNA, typowe błędy, warunki odbioru, uzupełnianie instrukcji |
| `geometria-liter.md` | Rodzaje pisma, proporcje, korekty optyczne, grupy liter, cyfry, polskie znaki, kontur, odtwarzanie wzoru, równowaga S |
| `diakrytyka.md` | Znaki diakrytyczne: kształt, kierunek, położenie, formy według języków, weryfikacja |
| `odsadki-kerning.md` | Odsadki, klasy boków, kerning, listy par, ciągi próby |
| `rodzina-interpolacja.md` | Osie, zgodność masterów, pogrubianie, progresja grubości, kursywa, rozmiar optyczny, przestrzeń wieloosiowa |
| `odmiana-z-konturu.md` | Nowy master liczony skryptem z istniejącej odmiany |
| `technika-produkcja.md` | Jednostki, kontury, metryki, nazewnictwo, funkcje, hinting, walidacja |
| `kalibracja.md` | Pomiary wzorców i wyniki ćwiczeń |
| `rejestr-regul.md` | Lista reguł dopisanych po poprawkach |
| `program-treningowy.md` | Ćwiczenia kalibracyjne |
| `narzedzia/` | Skrypty pomiarowe i próby — tabela niżej |
| `dist/type-work-komplet.md` | Wszystkie pliki złożone w jeden — dla modeli bez obsługi skilli |
| `dist/type-work.skill` | Paczka skilla z instrukcją i narzędziami — do wgrania w aplikacji |

## Narzędzia

Python 3. Instalacja zależności (najlepiej w środowisku wirtualnym):

```bash
python3 -m venv ~/.venv-type-work && ~/.venv-type-work/bin/pip install -r narzedzia/requirements.txt
```

| Skrypt | Co robi |
|---|---|
| `narzedzia/pomiar.py FONT [FONT…]` | Karta DNA: wysokości, overshoot, pnie, kreska pozioma, kontrast, szerokości i odsadki n o H O; `--ulamki`, `--os wght=300,700` |
| `narzedzia/proba.py FONT [--wzorzec F]` | Próba składu: ciągi kontrolne, słowa, tekst 24–9 px, rozmycie, negatyw; `--bez-kerningu` |
| `narzedzia/arkusze.py FONT [--wzorzec F] [--wezly] [--duze]` | Wszystkie znaki we wspólnej skali, kontur wzorca pod spodem, węzły i uchwyty |
| `narzedzia/kontrola_konturu.py FONT` | Jakość konturu: punkty skrajne, załamania, krzywizna, uchwyty, skosy, mikroodcinki, kierunek, nakładki, OTS |
| `narzedzia/kontrola_odmiany.py WYJŚCIOWA ODMIANA` | Odmiana pochodna wobec wyjściowej: wysokości, znaki złożone, grubość, proste, współliniowość, uchwyty, załamania, przegięcia |
| `narzedzia/rownowaga.py FONT [FONT…]` | Równowaga S s B 8 3 a g z obrazu |
| `narzedzia/odstepy.py FONT [--wzorzec F]` | Kolizje par, pary ciaśniejsze niż we wzorcu, lustra, odsadki znaków symetrycznych |
| `narzedzia/nakladka.py FONT WZÓR.png --tekst …` | Kontur na wzorze z grafiki: zgodność pola każdego znaku i obraz różnic |
| `narzedzia/diakrytyki.py FONT [--jezyki pl,cs]` | Diakrytyka według języków: kierunek, kąt, położenie, forma, pokrycie |
| `narzedzia/zbuduj.py` | Składa wersję jednoplikową i paczkę `.skill`, sprawdza nazwy i cytaty |

Każdy skrypt ma `--help`. Wspólny kod: `narzedzia/twlib.py`.

## Jak używać

**Claude Code (skill).** Sklonuj repozytorium jako folder skilla:

```bash
git clone https://github.com/ziebapp/type-work.git ~/.claude/skills/type-work
```

Aktualizacja: `git -C ~/.claude/skills/type-work pull`.

**Aplikacja Claude (czat).** Wgraj plik `dist/type-work.skill` w ustawieniach skilli (zawiera też narzędzia). Po każdej zmianie instrukcji wgraj nową wersję pliku.

**Inne modele i czaty bez skilli.** Wklej albo załącz `dist/type-work-komplet.md` na początku rozmowy z poleceniem: „Pracuj według tej instrukcji”.

## Aktualizacja

Po zmianie któregokolwiek pliku:

```bash
python3 narzedzia/zbuduj.py
```

Skrypt składa `dist/type-work-komplet.md`, pakuje `dist/type-work.skill` i sprawdza, czy w plikach nie ma odnośników ani cytatów. Lokalny plik `narzedzia/zakazane.txt` (poza repozytorium) może zawierać dodatkowe wyrażenia do wykluczenia — nazwy źródeł, krojów i projektów. Potem zatwierdź zmianę i wypchnij.
