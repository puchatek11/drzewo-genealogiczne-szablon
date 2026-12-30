"""Pobiera skany dawnych map okolic, w których żyła rodzina. Na stronie pojawia się wtedy styl mapy „Dawna”.

Uruchomienie:  python dawne_mapy.py --ile    (tylko liczy pliki do pobrania)
               python dawne_mapy.py          (pobiera to, czego brakuje, np. po dopisaniu miejsca do dane/miejsca.csv)
Potem:         python buduj.py
Wymaga biblioteki Pillow:  python -m pip install pillow

Źródło: „Mapy z przeszłości”, Instytut Historii PAN, https://atlasfontium.pl/mapy-z-przeszloscia/ (usługa WMS, mapy są już spasowane).
Licencja map: CC BY-NC 4.0, czyli użytek niekomercyjny z podaniem źródła. Nie obejmuje ich licencja MIT tego szablonu.
Zakres: miejsca między 14 a 24,4°E i 49 a 55°N. Pozostałe skrypt pomija.
Do serwera idą tylko współrzędne okolic, bez nazwisk. Położenie wsi na mapie nie jest dowodem w sprawach rodzinnych.
Pliki: mapy/<mapa>/<poziom>_<kolumna>_<wiersz>.webp; poziom 0 to cały kraj, 1 okolica, 2 zbliżenie. Plik .brak: mapa tam nie sięga.
"""
import csv, io, json, math, os, re, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
TU = Path(__file__).resolve().parent
CEL = TU / 'mapy'
WMS = 'https://pastmaps.cenagis.edu.pl/geoserver/ihpan/wms'
R = 6378137
JAKOSC = 60

# od: od którego roku suwak wybiera tę mapę; zew: warstwy poza Królestwem Polskim, wew: w jego granicach (ostatnia leży na wierzchu);
# z2: bok kafelka zbliżenia w metrach odwzorowania i w pikselach, dobrany do rozdzielczości skanu
# Pominięte, bo w próbie były przesunięte o ok. 4 km: reymann_3857, chrzanowski_3857.
MAPY = [
    dict(k='1800', od=0, n='ok. 1800', zew='textor_3857,gilly_3857,gaul_3857', wew='textor_3857,gilly_3857,gaul_3857', z2=(28000, 1400),
         t='Mapa Gilly’ego, 1802–1803; w Wielkopolsce mapa Gaula, 1807–1812; na północnym wschodzie mapa Textora i Sotzmanna, 1806–1808'),
    dict(k='1840', od=1815, n='ok. 1840', zew='textor_3857,gilly_3857,gaul_3857', wew='textor_3857,gilly_3857,gaul_3857,TKKP_126k_3857', z2=(14000, 1024),
         t='Królestwo Polskie: Topograficzna Karta Królestwa Polskiego, 1839–1843; poza nim mapy starsze, z ok. 1800'),
    dict(k='1900', od=1871, n='ok. 1900', zew='kdwr_3857,kdr_3857', wew='kdr_3857,kdwr_3857', z2=(14000, 1024),
         t='Zabór pruski: Karte des Deutschen Reiches, ok. 1900; zabór rosyjski: Karte des Westlichen Russlands, 1914–1921'),
    dict(k='1930', od=1918, n='II RP', zew='wig100k_3857', wew='wig100k_3857', z2=(14000, 1024),
         t='Mapa taktyczna Wojskowego Instytutu Geograficznego, 1918–1939'),
    dict(k='1950', od=1945, n='po wojnie', zew='wig_1947_1952_3857', wew='wig_1947_1952_3857', z2=(14000, 1024),
         t='Mapa 1:100 000 Wojskowego Instytutu Geograficznego, 1947–1952'),
]
merc = lambda lo, la: (R * math.radians(lo), R * math.asinh(math.tan(math.radians(la))))
X0, Y0 = merc(14, 49)
X1, Y1 = merc(24.4, 55)


def miejsca():
    with open(TU / 'dane' / 'miejsca.csv', encoding='utf-8-sig', newline='') as f:
        p = [merc(float(r['Długość'].replace(',', '.')), float(r['Szerokość'].replace(',', '.'))) for r in csv.DictReader(f, delimiter=';') if r['Szerokość'] and r['Długość']]
    return [(x, y) for x, y in p if X0 < x < X1 and Y0 < y < Y1]


def kafelki(m, P):
    """{(poziom, kolumna, wiersz): (x0, y0, x1, y1, szerokość w pikselach)}"""
    o = {(0, 0, 0): (X0, Y0, X1, Y1, 3000)}
    for poz, (T, px), zapas in ((1, (56000, 1024), 20000), (2, m['z2'], 5000)):
        for x, y in P:
            for i in range(math.floor((x - zapas) / T), math.floor((x + zapas) / T) + 1):
                for j in range(math.floor((y - zapas) / T), math.floor((y + zapas) / T) + 1):
                    o[poz, i, j] = (i * T, j * T, (i + 1) * T, (j + 1) * T, px)
    return o


def krolestwo():
    """Granica Królestwa Polskiego z mapa.json, przeliczona na metry odwzorowania."""
    C0, s = math.cos(math.radians(52)) * 100, math.pi * R / 180
    y52 = merc(0, 52)[1] / s
    d = json.loads((TU / 'silnik' / 'mapa.json').read_text(encoding='utf-8'))['kp']
    o = []
    for cz in d.split('M')[1:]:
        n = [float(v) for v in re.findall(r'-?\d+\.?\d*', cz)]
        o.append([((x / C0 + 19) * s, (y52 - y / C0) * s) for x, y in zip(n[::2], n[1::2])])
    return o


def maska(b, w, h):
    im = Image.new('L', (w, h))
    dr = ImageDraw.Draw(im)
    for wiel in KP:
        dr.polygon([((x - b[0]) / (b[2] - b[0]) * w, (b[3] - y) / (b[3] - b[1]) * h) for x, y in wiel], fill=255)
    return im


def pobierz(warstwy, b, w, h):
    q = urllib.parse.urlencode(dict(service='WMS', version='1.1.1', request='GetMap', layers=warstwy, styles='', srs='EPSG:3857',
                                    bbox=','.join(f'{v:.2f}' for v in b[:4]), width=w, height=h, format='image/jpeg'))
    for proba in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(f'{WMS}?{q}', headers={'User-Agent': 'Mozilla/5.0'}), timeout=60) as o:
                return Image.open(io.BytesIO(o.read())).convert('RGB')
        except OSError as e:  # także obrazek, którego nie da się odczytać (serwer odpowiedział komunikatem)
            blad = e
            time.sleep(2 + 4 * proba)
    raise blad


def zrob(a):
    m, (poz, i, j), b, plik = a
    w = b[4]
    h = round(w * (b[3] - b[1]) / (b[2] - b[0]))
    try:
        if m['zew'] == m['wew']:
            im = pobierz(m['zew'], b, w, h)
        else:
            ma = maska(b, w, h)
            lo, hi = ma.getextrema()
            im = pobierz(m['wew'] if hi else m['zew'], b, w, h)
            if lo != hi:
                im = Image.composite(im, pobierz(m['zew'], b, w, h), ma)
        puste = all(lo > 250 for lo, _ in im.resize((64, 64)).getextrema())  # tu mapa nie sięga
        tmp = plik.with_suffix('.tmp')
        if puste:
            plik.with_suffix('.brak').write_text('Ta mapa nie obejmuje tego miejsca.', encoding='utf-8')
        else:
            im.save(tmp, 'WEBP', quality=JAKOSC, method=5)
            os.replace(tmp, plik)
    except OSError as e:
        return f"{m['k']} {plik.name}: {e}"


def spis():
    """Opis map i lista kafelków dla strony; czyta to buduj.py. Pusta lista, gdy map nie pobrano."""
    o = []
    for m in MAPY:
        l = ['', '', '']
        for p in sorted((CEL / m['k']).glob('[012]_*.webp')):
            poz, i, j = p.stem.split('_')
            l[int(poz)] += f' {i}_{j}'
        if l[0]:
            o.append(dict(k=m['k'], od=m['od'], n=m['n'], t=m['t'], b=[X0, Y0, X1, Y1], z=[56000, m['z2'][0]], f=[x.split() for x in l[1:]], x=[]))
    return o


if __name__ == '__main__':
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        sys.exit('Potrzebna jest biblioteka Pillow. Zainstaluj ją poleceniem:  python -m pip install pillow')
    KP = krolestwo()
    P = miejsca()
    if not P:
        sys.exit('W dane/miejsca.csv nie ma miejsca ze współrzędnymi w zasięgu tych map.')
    prace = []
    for m in MAPY:
        for k, b in kafelki(m, P).items():
            plik = CEL / m['k'] / '{}_{}_{}.webp'.format(*k)
            if not plik.exists() and not plik.with_suffix('.brak').exists():
                prace.append((m, k, b, plik))
    prace.sort(key=lambda a: a[1][0])
    print('Pliki do pobrania:', len(prace), flush=True)
    if '--ile' in sys.argv:
        sys.exit()
    for m in MAPY:
        (CEL / m['k']).mkdir(parents=True, exist_ok=True)
    bledy = []
    with ThreadPoolExecutor(3) as ex:  # najwyżej trzy pytania naraz, żeby nie obciążać serwera instytutu
        for n, e in enumerate(ex.map(zrob, prace), 1):
            if e:
                bledy.append(e)
            if n % 100 == 0:
                print(n, flush=True)
    rozm = sum(p.stat().st_size for p in CEL.rglob('*.webp'))
    print(f'Gotowe. Mapy zajmują {rozm / 1e6:.0f} MB. Nieudane: {len(bledy)}', *bledy[:10], sep='\n')
    sys.exit(bool(bledy))
