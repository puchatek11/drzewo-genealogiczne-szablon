"""Buduje Drzewo.html z tabel w folderze „dane”.

Uruchomienie:  python buduj.py
Wymaga Pythona 3.9 lub nowszego, a gdy w drzewie są zdjęcia, także biblioteki Pillow:  pip install pillow

Tabele i oryginały zdjęć są tylko czytane. Zapisywane są:
  Drzewo.html                  pełne drzewo; działa razem z tym folderem
  miniatury/                   zmniejszone skany dla strony. Powstają tylko dla nowych i zmienionych plików, niepotrzebne znikają same
  Drzewo_bez_zyjacych.html     tylko gdy w ustawienia.txt jest: wersja_bez_zyjacych = tak; jeden plik z miniaturami w środku
Na końcu skrypt wypisuje, co w tabelach wymaga poprawy. BŁĄD zatrzymuje budowanie, UWAGA nie.
"""
import base64, csv, hashlib, html, io, json, os, re, sys
from datetime import date
from pathlib import Path

import dawne_mapy

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
TU = Path(__file__).resolve().parent
bledy, uwagi = [], []

# ---------- tabele ----------
KOLUMNY = {
    'osoby': 'ID;Imiona;Nazwisko rodowe;Nazwisko po mężu;Inne formy nazwiska;Herb;Płeć;Data ur.;Miejsce ur.;Data zgonu;Miejsce zgonu;Pochówek;'
             'Zawód;ID ojca;ID matki;Linia;Pokrewieństwo;Żyje;Status;Podstawa statusu;ID źródeł;Uwagi',
    'zwiazki': 'ID;ID męża;ID żony;Data ślubu;Miejsce ślubu;Uwagi',
    'dokumenty': 'ID;Rodzaj;Plik;ID osób;Tytuł;Data;Sygnatura;Odczyt;Zaznaczenie;PDF;Rok w kronice',
    'zrodla': 'ID;Tytuł;Wiarygodność;Link',
    'przypisy': 'ID;Fakt;Dowód;Numer aktu;Ocena;Co podaje dowód',
    'miejsca': 'Miejsce;Parafia;Powiat;Województwo;Kraj;Szerokość;Długość;Pewność;Uwaga',
    'sprawy': 'ID;Waga;Rodzaj;ID osób;Co się nie zgadza;Dlaczego;Co zrobić;Status;Decyzja',
    'wnioski': 'Nr;Etap;Status;Do kogo;Kontakt;ID osób;Czego szukam;Po co;Koszt;Szczegóły kosztu;Szacunek zł;Jak wysłać;Co dołączyć;'
               'Czas odpowiedzi;Plik pisma;Sprawy;Wysłano dnia;Odpowiedź i uwagi',
    'kronika': 'Rok;Wydarzenie;Komentarz;Źródło',
}
DOZWOLONE = {
    ('osoby', 'Płeć'): ('M', 'K', ''),
    ('osoby', 'Żyje'): ('tak', 'nie', 'prawdopodobnie tak', 'prawdopodobnie nie', 'nieznane'),
    ('osoby', 'Status'): ('Potwierdzone', 'Prawdopodobne', 'Niepotwierdzone', 'Sprzeczne'),
    ('przypisy', 'Ocena'): ('potwierdza', 'wskazuje', 'przeczy'),
    ('miejsca', 'Pewność'): ('pewne', 'niepewne', ''),
    ('sprawy', 'Waga'): ('Wysoka', 'Średnia', 'Niska'),
    ('sprawy', 'Status'): ('otwarte', 'wyjaśnione'),
    ('wnioski', 'Status'): ('do wysłania', 'do napisania', 'czeka', 'wysłane', 'jest odpowiedź', 'odpuszczone'),
}


def tabela(nazwa):
    p = TU / 'dane' / f'{nazwa}.csv'
    if not p.is_file():
        (bledy if nazwa == 'osoby' else uwagi).append(f'brak pliku dane/{p.name}')
        return []
    surowe = p.read_bytes()
    try:
        tekst = surowe.decode('utf-8-sig')
    except UnicodeDecodeError:  # Excel potrafi zapisać CSV po staremu
        tekst = surowe.decode('cp1250')
        uwagi.append(f'{p.name}: plik nie jest w UTF-8, odczytano go jako Windows-1250. Sprawdź polskie litery')
    czyt = csv.DictReader(io.StringIO(tekst, newline=''), delimiter=';')
    brak = [k for k in KOLUMNY[nazwa].split(';') if k not in (czyt.fieldnames or [])]
    if brak:
        bledy.append(f"{p.name}: brak kolumn: {', '.join(brak)}")
        return []
    wynik, klucz = [], czyt.fieldnames[0]
    for r in czyt:
        if None in r:
            bledy.append(f'{p.name}, wiersz {czyt.line_num}: za dużo pól. Tekst ze średnikiem trzeba ująć w cudzysłów')
            continue
        r = {k: (v or '').strip() for k, v in r.items()}
        if not any(r.values()):
            continue
        if not r[klucz]:
            uwagi.append(f'{p.name}, wiersz {czyt.line_num}: pusta kolumna „{klucz}”, wiersz pominięto')
            continue
        for (t, k), wart in DOZWOLONE.items():
            if t == nazwa and r[k] not in wart:
                uwagi.append(f"{p.name}, {r[klucz]}: „{k}” ma wartość „{r[k]}”, dozwolone: {', '.join(w for w in wart if w)}")
        wynik.append(r)
    if nazwa not in ('przypisy', 'kronika'):
        widziane = set()
        for r in wynik:
            if r[klucz] in widziane:
                bledy.append(f'{p.name}: „{r[klucz]}” występuje dwa razy')
            widziane.add(r[klucz])
    return wynik


def ids(s):
    return re.findall(r'[A-Z]+-\d+', s or '')


def rok(s):
    m = re.search(r'\d{4}', s or '')
    return m[0] if m else ''


def data_ok(s):
    """RRRR, MM.RRRR albo DD.MM.RRRR, z „ok.”, „przed”, „po”, „szac.” na początku lub z „lub” w środku."""
    for x in re.sub(r'^(ok\.|przed|po|szac\.) ', '', s).split(' lub '):
        m = re.fullmatch(r'(?:(?:(\d\d)\.)?(\d\d)\.)?(\d{4})', x)
        if not m or m[2] and not 1 <= int(m[2]) <= 12 or m[1] and not 1 <= int(m[1]) <= 31:
            return False
    return True


def ustawienia():
    p, u = TU / 'ustawienia.txt', {}
    for li in p.read_text(encoding='utf-8-sig').splitlines() if p.is_file() else []:
        if '=' in li and not li.lstrip().startswith('#'):
            k, v = li.split('=', 1)
            u[k.strip().lower()] = v.strip()
    return u


# ---------- obrazy ----------
MINI = TU / 'miniatury'
uzyte_mini, nowe_mini = set(), []


def pillow():
    try:
        from PIL import Image, ImageOps
    except ImportError:
        sys.exit('Do zdjęć potrzebna jest biblioteka Pillow. Zainstaluj ją poleceniem:  python -m pip install pillow')
    return Image, ImageOps


def rozmiar(p):
    """Wymiary po uwzględnieniu obrotu z EXIF; czyta tylko nagłówek pliku."""
    with pillow()[0].open(p) as im:
        w, h = im.size
        if im.getexif().get(274, 1) >= 5:
            w, h = h, w
    return dict(r=round(w / h, 3), W=w, H=h, full=1)


def miniatura(p, nazwa, bok, jakosc, wytnij=None):
    """Ścieżka do miniatury. Jej nazwa zależy od treści oryginału, więc gotowej nie robi się drugi raz."""
    surowe = p.read_bytes()
    skrot = hashlib.sha1(surowe + repr((bok, jakosc, wytnij)).encode()).hexdigest()[:10]
    cel = MINI / f"{re.sub(r'[^A-Za-z0-9-]', '-', nazwa)}_{skrot}.jpg"
    if not cel.is_file():
        Image, ImageOps = pillow()
        with Image.open(io.BytesIO(surowe)) as im:
            im = ImageOps.exif_transpose(im).convert('RGB')
        if wytnij:
            im = im.crop(wytnij)
        im.thumbnail((bok, bok))
        MINI.mkdir(exist_ok=True)
        tmp = cel.with_suffix('.tmp')
        im.save(tmp, 'JPEG', quality=jakosc, optimize=True)
        os.replace(tmp, cel)
        nowe_mini.append(cel.name)
    uzyte_mini.add(cel.name)
    return 'miniatury/' + cel.name


def wklej(x):
    """Miniatury w środku strony, dla wersji do wysłania: tam nie będzie folderu obok."""
    return dict(x, **{k: 'data:image/jpeg;base64,' + base64.b64encode((TU / x[k]).read_bytes()).decode() for k in ('img', 'wy') if x.get(k)})


# ---------- dane ----------
UST = ustawienia()
T = {n: tabela(n) for n in KOLUMNY}
LINIE = [x.strip() for x in UST.get('linie', '').split(',') if x.strip()]
if len(LINIE) > 8:
    uwagi.append('ustawienia.txt: więcej niż 8 linii, kolory zaczną się powtarzać')

osoby = []
for r in T['osoby']:
    if not re.fullmatch(r'O-\d+', r['ID']):
        bledy.append(f"osoby.csv: ID „{r['ID']}” powinno wyglądać jak O-0001")
    for k in ('Data ur.', 'Data zgonu'):
        if r[k] and not data_ok(r[k]):
            uwagi.append(f"osoby.csv, {r['ID']}: data „{r[k]}” ma zły format w kolumnie „{k}”")
    linia = r['Linia'] or 'Wspólna'
    if linia not in LINIE + ['Wspólna']:
        uwagi.append(f"osoby.csv, {r['ID']}: linii „{linia}” nie ma w ustawienia.txt, pokazuję jako Wspólna")
        linia = 'Wspólna'
    osoby.append(dict(
        id=r['ID'], n=f"{r['Imiona'] or '(imię nieznane)'} {r['Nazwisko rodowe'] or '(nazwisko nieznane)'}", v=r['Inne formy nazwiska'], h=r['Herb'],
        m=r['Nazwisko po mężu'], s=r['Płeć'], b=r['Data ur.'], by=rok(r['Data ur.']), bp=r['Miejsce ur.'], d=r['Data zgonu'], dy=rok(r['Data zgonu']),
        dp=r['Miejsce zgonu'], g=r['Pochówek'], j=r['Zawód'], f=r['ID ojca'], mo=r['ID matki'], l=linia, k=r['Pokrewieństwo'], a=r['Żyje'] or 'nieznane',
        st=r['Status'], sb=r['Podstawa statusu'], src=ids(r['ID źródeł']), u=r['Uwagi'],
        **({'dd': r['Dopisano']} if re.fullmatch(r'\d\d\.\d\d\.\d{4}', r.get('Dopisano', '')) else {})))  # kolumna nieobowiązkowa
OS = {o['id']: o for o in osoby}
for p in sorted((TU / 'historie').glob('*.md')):  # dłuższa historia osoby, np. historie/O-0017.md; akapity oddziela pusta linia
    if p.stem in OS:
        OS[p.stem]['hi'] = [' '.join(a.split()) for a in re.split(r'\n\s*\n', p.read_text(encoding='utf-8-sig')) if a.strip()]
    else:
        uwagi.append(f'historie/{p.name}: nazwa pliku to ID osoby z osoby.csv, np. O-0001.md')
if not osoby and not bledy:
    bledy.append('osoby.csv jest puste: dodaj przynajmniej jedną osobę')
START = UST.get('osoba_startowa') or (osoby[0]['id'] if osoby else '')
if osoby and START not in OS:
    bledy.append(f'ustawienia.txt: osoby startowej {START} nie ma w osoby.csv')


def sprawdz_osoby(skad, lista):
    for i in lista:
        if i not in OS:
            uwagi.append(f'{skad}: nie ma osoby {i}')
    return [i for i in lista if i in OS]


for o in osoby:
    b, d = int(o['by'] or 0), int(o['dy'] or 0)
    if b and d and d < b:
        uwagi.append(f"{o['id']} {o['n']}: zgon ({d}) przed urodzeniem ({b})")
    if d and o['a'] not in ('nie', 'prawdopodobnie nie'):
        uwagi.append(f"{o['id']} {o['n']}: jest data zgonu, a „Żyje” = {o['a']}")
    for pole, plec, kto in (('f', 'K', 'ojciec'), ('mo', 'M', 'matka')):
        if not (i := o[pole]):
            continue
        if i not in OS:
            uwagi.append(f"{o['id']} {o['n']}: {kto} {i} nie istnieje w osoby.csv")
            o[pole] = ''
            continue
        r = OS[i]
        if r['s'] == plec:
            uwagi.append(f"{o['id']} {o['n']}: {kto} {i} ma płeć {plec}")
        w = b - int(r['by'] or 0)
        if b and r['by'] and not 14 <= w <= (55 if kto == 'matka' else 80):
            uwagi.append(f"{o['id']} {o['n']}: {kto} ({r['n']}) miałby/miałaby {w} lat przy narodzinach")
    for i in o['src']:
        if i not in {z['ID'] for z in T['zrodla']}:
            uwagi.append(f"osoby.csv, {o['id']}: nie ma źródła {i}")


def petla(i, droga=()):
    """Czy ktoś jest własnym przodkiem."""
    if i in droga:
        bledy.append('pętla w rodzicach: ' + ' > '.join(droga[droga.index(i):] + (i,)))
        return True
    return any(petla(j, droga + (i,)) for j in (OS[i]['f'], OS[i]['mo']) if j)


any(petla(i) for i in OS)

zwiazki = []
for r in T['zwiazki']:
    para = sprawdz_osoby(f"zwiazki.csv, {r['ID']}", [i for i in (r['ID męża'], r['ID żony']) if i])
    if r['Data ślubu'] and not data_ok(r['Data ślubu']):
        uwagi.append(f"zwiazki.csv, {r['ID']}: data „{r['Data ślubu']}” ma zły format")
    if len(para) == 2:
        zwiazki.append(dict(id=r['ID'], h=para[0], w=para[1], d=r['Data ślubu'], p=r['Miejsce ślubu'], u=r['Uwagi']))
    else:
        uwagi.append(f"zwiazki.csv, {r['ID']}: potrzebne są dwie osoby, związek pominięto")

dok = []
for r in T['dokumenty']:
    t = r['Rodzaj'].lower()
    p = TU / r['Plik']
    d = dict(id=r['ID'], t=t, o=sprawdz_osoby(f"dokumenty.csv, {r['ID']}", ids(r['ID osób'])), n=r['Tytuł'], d=r['Data'], sy=r['Sygnatura'], od=r['Odczyt'],
             pl=r['Plik'].replace('\\', '/'), img='', r=1)
    if r['Rok w kronice']:
        d['gr'] = r['Rok w kronice']
    if r['PDF']:
        if (TU / r['PDF']).is_file():
            d['pdf'] = r['PDF'].replace('\\', '/')
        else:
            uwagi.append(f"{r['ID']}: nie ma pliku {r['PDF']}")
    if not r['Plik']:
        uwagi.append(f"{r['ID']}: pusta kolumna „Plik”")
    elif not p.is_file():
        bledy.append(f"{r['ID']}: nie ma pliku {r['Plik']}")
    elif p.suffix.lower() not in ('.jpg', '.jpeg', '.png', '.webp'):
        uwagi.append(f"{r['ID']}: {p.name} nie pokaże się w przeglądarce. Zrób kopię JPG do kolumny „Plik”, a PDF wpisz w kolumnie „PDF”")
    else:
        try:
            d.update(rozmiar(p), img=miniatura(p, r['ID'], *((640, 80) if 'portret' in t else (480, 80) if 'herb' in t else (1500, 70))))
        except OSError as e:
            bledy.append(f"{r['ID']}: nie można otworzyć {p.name} ({e})")
        else:
            if r['Zaznaczenie']:
                f = [int(x) for x in re.findall(r'\d+', r['Zaznaczenie'])]
                if len(f) == 4 and f[0] < f[2] <= d['W'] and f[1] < f[3] <= d['H']:
                    d['fr'] = [round(v, 5) for v in (f[0] / d['W'], f[1] / d['H'], f[2] / d['W'], f[3] / d['H'])]
                    if 'prasa' in t:  # gazeta: w Archiwum widać sam wycinek, po kliknięciu całą stronę
                        d['wy'] = miniatura(p, r['ID'] + '-wycinek', 900, 82, tuple(f))
                        d['wr'] = round((f[2] - f[0]) / (f[3] - f[1]), 3)
                else:
                    uwagi.append(f"{r['ID']}: „Zaznaczenie” to lewo, góra, prawo, dół w pikselach obrazu {d['W']} × {d['H']}")
    dok.append(d)

zrodla = {r['ID']: [r['Tytuł'], r['Wiarygodność'], r['Link']] for r in T['zrodla']}
dowody = {d['id'] for d in dok} | set(zrodla) | {'AKT'}
znane = set(OS) | {z['id'] for z in zwiazki}
przypisy = []
for r in T['przypisy']:
    zle = [x for x, ok in ((f"nie ma osoby ani związku {r['ID']}", r['ID'] in znane), (f"nie ma dowodu {r['Dowód']}", r['Dowód'] in dowody),
                           ('pusty „Fakt”', r['Fakt']), ('zła „Ocena”', r['Ocena'] in DOZWOLONE['przypisy', 'Ocena'])) if not ok]
    if zle:
        uwagi.append(f"przypisy.csv, {r['ID']}: {', '.join(zle)}. Przypis pominięto")
    else:
        przypisy.append(dict(k=r['ID'], f=r['Fakt'][0].lower() + r['Fakt'][1:], d=r['Dowód'], sy=r['Numer aktu'], o=r['Ocena'], t=r['Co podaje dowód']))

miejsca = []
for r in T['miejsca']:
    m = dict(n=r['Miejsce'], pa=r['Parafia'], po=r['Powiat'], w=r['Województwo'], k=r['Kraj'], uw=r['Uwaga'])
    if r['Szerokość'] and r['Długość']:
        try:
            m.update(la=float(r['Szerokość'].replace(',', '.')), lo=float(r['Długość'].replace(',', '.')), q=int(r['Pewność'] == 'pewne'))
        except ValueError:
            uwagi.append(f"miejsca.csv, {r['Miejsce']}: współrzędne mają być liczbami, np. 51,2465")
    miejsca.append(m)
uzyte = {x for o in osoby for x in (o['bp'], o['dp']) if x} | {z['p'] for z in zwiazki if z['p']}
for x in sorted(uzyte - {m['n'] for m in miejsca}):
    uwagi.append(f'miejsca.csv: brakuje miejsca „{x}”, więc nie będzie go na mapie')

wnioski = []
for r in T['wnioski']:
    pisma = [p.strip() for p in r['Plik pisma'].split(',') if p.strip()]
    uwagi += [f"{r['Nr']}: nie ma pliku wnioski/{p}" for p in pisma if not (TU / 'wnioski' / p).is_file()]
    wnioski.append(dict(id=r['Nr'], e=r['Etap'], st=r['Status'], k=r['Do kogo'], ko=r['Kontakt'], o=sprawdz_osoby(f"wnioski.csv, {r['Nr']}", ids(r['ID osób'])),
                        co=r['Czego szukam'], po=r['Po co'], c=r['Koszt'], cs=r['Szczegóły kosztu'], zl=r['Szacunek zł'], j=r['Jak wysłać'], z=r['Co dołączyć'],
                        cz=r['Czas odpowiedzi'], pl=['wnioski/' + p for p in pisma], sp=ids(r['Sprawy']), wy=r['Wysłano dnia'], u=r['Odpowiedź i uwagi'], sk=''))
sprawy = [dict(id=r['ID'], w=r['Waga'], t=r['Rodzaj'], o=sprawdz_osoby(f"sprawy.csv, {r['ID']}", ids(r['ID osób'])), n='', co=r['Co się nie zgadza'],
               dl=r['Dlaczego'], z=r['Co zrobić'], st=r['Status'], de=r['Decyzja']) for r in T['sprawy']]

mfoto = []
for p in sorted((TU / 'zdjecia' / 'miejsce').glob('*')):
    if p.suffix.lower() in ('.jpg', '.jpeg', '.png', '.webp'):
        try:
            mfoto.append(dict(n=p.name, pl=p.relative_to(TU).as_posix(), img=miniatura(p, 'miejsce', 1000, 75), **rozmiar(p)))
        except OSError as e:
            bledy.append(f'zdjecia/miejsce: nie można otworzyć {p.name} ({e})')

if bledy:
    for b in bledy:
        print('BŁĄD:', b)
    sys.exit('Drzewa nie zbudowano, poprzednia strona została bez zmian. Popraw błędy i uruchom skrypt jeszcze raz.')

TYTUL = UST.get('tytul') or 'Drzewo rodzinne'
pelne = dict(stan=date.today().strftime('%d.%m.%Y'), start=START, linie=LINIE, miejsce=UST.get('miejsce_rodzinne') or 'Rodzinne miejsce',
             osoby=osoby, zwiazki=zwiazki, dok=dok, sprawy=sprawy, wnioski=wnioski, miejsca=miejsca, zrodla=zrodla, przypisy=przypisy,
             kronika=[dict(r=r['Rok'], w=r['Wydarzenie'], k=r['Komentarz'], z=r['Źródło']) for r in T['kronika']], mfoto=mfoto,
             mapa=json.loads((TU / 'silnik' / 'mapa.json').read_text(encoding='utf-8')),
             dawne=[dict(m, p='mapy/') for m in dawne_mapy.spis()])  # skany dawnych map; pobiera je dawne_mapy.py


def bez_zyjacych(p):
    """Osoby żyjące (także te, o których nic nie wiadomo) zostają w drzewie bez nazwiska i danych. Uwagi, historie, sprawy i wnioski znikają.
    Tytuł źródła zostaje tylko przy źródłach z linkiem, bo „Rozmowa z babcią Zofią” też zdradza osobę żyjącą."""
    zyje = {o['id'] for o in p['osoby'] if o['a'] not in ('nie', 'prawdopodobnie nie')}
    zz = {z['id'] for z in p['zwiazki'] if {z['h'], z['w']} & zyje}
    os2 = [dict(id=o['id'], n='Osoba żyjąca', s='', f=o['f'], mo=o['mo'], l=o['l'], a='tak', x=1) if o['id'] in zyje
           else {k: v for k, v in o.items() if k not in ('u', 'src', 'sb', 'k', 'hi')} for o in p['osoby']]
    zw2 = [dict(z, d='', p='', u='') if z['id'] in zz else dict(z, u='') for z in p['zwiazki']]
    pr2 = [e for e in p['przypisy'] if e['k'] not in zyje | zz]
    uz = {e['d'] for e in pr2}
    do2 = [dict({k: v for k, v in d.items() if k != 'pdf'}, od='', pl='', full=0) for d in p['dok'] if d['o'] and not set(d['o']) & zyje]
    zostaje = {x for o in os2 for x in (o.get('bp'), o.get('dp')) if x} | {z['p'] for z in zw2 if z['p']}
    return dict(p, dawne=[], osoby=os2, zwiazki=zw2, dok=[wklej(d) for d in do2], przypisy=[e for e in pr2 if e['d'] == 'AKT' or e['d'] in zrodla or e['d'] in {d['id'] for d in do2}],
                sprawy=[], wnioski=[], zrodla={k: [v[0] if v[2] else 'Źródło opisane w pełnej wersji', '', ''] for k, v in p['zrodla'].items() if k in uz},
                miejsca=[m for m in p['miejsca'] if m['n'] in zostaje], kronika=[dict(k, k='') for k in p['kronika']],
                mfoto=[wklej(dict(g, pl='', full=0)) for g in p['mfoto']])


szablon = (TU / 'silnik' / 'szablon.html').read_text(encoding='utf-8').replace('{{TYTUL}}', html.escape(TYTUL))
szablon = szablon.replace('<!--JEZYK-->', '<script>' + (TU / 'silnik' / 'jezyk_en.js').read_text(encoding='utf-8') + '</script>')  # wybór języka w Ustawieniach
wersje = [('Drzewo.html', pelne)]
if UST.get('wersja_bez_zyjacych', '').lower() == 'tak':
    wersje.append(('Drzewo_bez_zyjacych.html', bez_zyjacych(pelne)))
for nazwa, dane in wersje:
    js = json.dumps(dane, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    tmp = TU / (nazwa + '.tmp')  # przerwana budowa nie psuje poprzedniej strony
    tmp.write_text(szablon.replace('/*DANE*/null', js), encoding='utf-8')
    os.replace(tmp, TU / nazwa)
    print(f'Gotowe: {nazwa} ({(TU / nazwa).stat().st_size / 1e6:.1f} MB)')
for p in MINI.glob('*.jpg'):  # w tym folderze są tylko pliki zrobione przez ten skrypt
    if p.name not in uzyte_mini:
        p.unlink()
print(f'Miniatury: {len(uzyte_mini)}, nowe: {len(nowe_mini)}')
print(f'Osoby: {len(osoby)} | związki: {len(zwiazki)} | dokumenty i zdjęcia: {len(dok)} | przypisy: {len(przypisy)}')
for u in uwagi:
    print('UWAGA:', u)
if not uwagi:
    print('Tabele bez uwag.')
