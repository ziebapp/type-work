"""Składa instrukcję w jeden plik i pakuje skill: python3 narzedzia/zbuduj.py
- dist/type-work-komplet.md — wszystkie pliki po kolei, dla modeli bez obsługi skilli
- dist/type-work.skill — paczka do wgrania w aplikacji (archiwum zip z folderem skilla)
- kontrola: w plikach instrukcji nie może być nazw źródeł, krojów, projektów ani cytatów z rozmów"""
import os, re, sys, zipfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
ORDER = ['SKILL.md', 'geometria-liter.md', 'diakrytyka.md', 'odsadki-kerning.md', 'rodzina-interpolacja.md', 'odmiana-z-konturu.md',
         'technika-produkcja.md', 'kalibracja.md', 'rejestr-regul.md', 'program-treningowy.md']
# słowa, które nie powinny się pojawić w instrukcji bez metryki; listę uzupełniaj przy każdym nowym źródle
BANNED = [r'użytkownik: „', r'https?://']
extra = os.path.join(ROOT, 'narzedzia', 'zakazane.txt')
if os.path.exists(extra):
    BANNED += [l.strip() for l in open(extra, encoding='utf-8') if l.strip() and not l.startswith('#')]

import glob
TOOLS = sorted(os.path.relpath(f, ROOT) for f in glob.glob(os.path.join(ROOT, 'narzedzia', '*.py'))) + ['narzedzia/requirements.txt']
bad = []
parts = []
for name in ORDER:
    text = open(os.path.join(ROOT, name), encoding='utf-8').read()
    for pat in BANNED:
        for m in re.finditer(pat, text):        # wielkość liter ma znaczenie: nazwy własne piszemy wielką literą
            line = text.count('\n', 0, m.start()) + 1
            bad.append('%s:%d  %s' % (name, line, m.group(0)))
    if name == 'SKILL.md':                       # bez nagłówka YAML w wersji jednoplikowej
        text = re.sub(r'^---\n.*?\n---\n', '', text, count=1, flags=re.S)
    parts.append('<!-- plik: %s -->\n\n%s' % (name, text.strip()))

for name in [t for t in TOOLS if not t.endswith('zbuduj.py')] + ['README.md']:                  # skrypty i README też bez nazw i odnośników do źródeł
    text = open(os.path.join(ROOT, name), encoding='utf-8').read()
    for pat in BANNED[:1] + BANNED[2:]:                # adres repozytorium w README i w skryptach jest dozwolony
        for m in re.finditer(pat, text):
            bad.append('%s:%d  %s' % (name, text.count('\n', 0, m.start()) + 1, m.group(0)))
tools_md = ('## Narzędzia\n\nSkrypty pomiarowe i próby leżą w repozytorium w folderze `narzedzia/` '
            '(lista i zastosowanie: część „Narzędzia” na początku tego dokumentu). Bez dostępu do plików skilla '
            'poproś użytkownika o ich uruchomienie albo o folder `narzedzia/` z repozytorium.\n')
parts.append('<!-- plik: narzedzia -->\n\n' + tools_md)
os.makedirs(os.path.join(ROOT, 'dist'), exist_ok=True)
head = ('# Type work — konstrukcja liter, instrukcja w jednym pliku\n\n'
        'Złożone automatycznie z plików instrukcji. Odesłania w tekście (np. `geometria-liter.md`, punkt 10) '
        'wskazują części tego dokumentu oznaczone komentarzem „plik: …”.\n\n')
out = os.path.join(ROOT, 'dist', 'type-work-komplet.md')
open(out, 'w', encoding='utf-8').write(head + '\n\n---\n\n'.join(parts) + '\n')
skill = os.path.join(ROOT, 'dist', 'type-work.skill')
with zipfile.ZipFile(skill, 'w', zipfile.ZIP_DEFLATED) as z:
    for name in ORDER:
        z.write(os.path.join(ROOT, name), 'type-work/' + name)
    for name in TOOLS:
        z.write(os.path.join(ROOT, name), 'type-work/' + name)
    z.write(os.path.join(ROOT, 'README.md'), 'type-work/README.md')
print('zapisano', os.path.relpath(out, ROOT), os.path.getsize(out), 'B;', os.path.relpath(skill, ROOT), os.path.getsize(skill), 'B')
if bad:
    print('UWAGA — do usunięcia (nazwy, cytaty, odnośniki):'); print('\n'.join(bad)); sys.exit(1)
print('kontrola nazw i cytatów: czysto')
