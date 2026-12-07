# konstrukcja-liter

Instrukcja dla modeli językowych: jak projektować i poprawiać litery i kroje pisma — konstrukcja znaków, korekty optyczne, odsadki, kerning, rodzina odmian, interpolacja, odmiana budowana z gotowego konturu, produkcja plików.

Instrukcja sama się uzupełnia: gdy w pracy pojawia się reguła, której tu nie ma, model dopisuje ją według procedury z `SKILL.md` („Pamięć i uzupełnianie instrukcji”) i zapisuje w `rejestr-regul.md`.

## Pliki

| Plik | Zawartość |
|---|---|
| `SKILL.md` | Wejście: zasada nadrzędna, pętla pracy, kontrole przed raportem, etapy, karta DNA, typowe błędy, warunki odbioru, uzupełnianie instrukcji |
| `geometria-liter.md` | Rodzaje pisma, proporcje, korekty optyczne, grupy liter, cyfry, polskie znaki, kontur, odtwarzanie wzoru, równowaga S |
| `odsadki-kerning.md` | Odsadki, klasy boków, kerning, listy par, ciągi próby |
| `rodzina-interpolacja.md` | Osie, zgodność masterów, pogrubianie, progresja grubości, kursywa, rozmiar optyczny, przestrzeń wieloosiowa |
| `odmiana-z-konturu.md` | Nowy master liczony skryptem z istniejącej odmiany |
| `technika-produkcja.md` | Jednostki, kontury, metryki, nazewnictwo, funkcje, hinting, walidacja |
| `kalibracja.md` | Pomiary wzorców i wyniki ćwiczeń |
| `rejestr-regul.md` | Lista reguł dopisanych po poprawkach |
| `program-treningowy.md` | Ćwiczenia kalibracyjne |
| `dist/konstrukcja-liter-komplet.md` | Wszystkie pliki złożone w jeden — dla modeli bez obsługi skilli |

## Jak używać

**Claude Code (skill).** Sklonuj repozytorium jako folder skilla:

```bash
git clone https://github.com/ziebapp/konstrukcja-liter.git ~/.claude/skills/konstrukcja-liter
```

Aktualizacja: `git -C ~/.claude/skills/konstrukcja-liter pull`.

**Aplikacja Claude (czat).** Wgraj plik `dist/konstrukcja-liter.skill` w ustawieniach skilli. Po każdej zmianie instrukcji wgraj nową wersję pliku.

**Inne modele i czaty bez skilli.** Wklej albo załącz `dist/konstrukcja-liter-komplet.md` na początku rozmowy z poleceniem: „Pracuj według tej instrukcji”.

## Aktualizacja

Po zmianie któregokolwiek pliku:

```bash
python3 narzedzia/zbuduj.py
```

Skrypt składa `dist/konstrukcja-liter-komplet.md`, pakuje `dist/konstrukcja-liter.skill` i sprawdza, czy w plikach nie ma odnośników ani cytatów. Lokalny plik `narzedzia/zakazane.txt` (poza repozytorium) może zawierać dodatkowe wyrażenia do wykluczenia — nazwy źródeł, krojów i projektów. Potem zatwierdź zmianę i wypchnij.
