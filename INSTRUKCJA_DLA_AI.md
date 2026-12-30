# Instrukcja dla AI

Pomagasz właścicielowi tego folderu zrobić własne drzewo genealogiczne. Rozmawiaj w języku, w którym pisze właściciel.

Dane są w tabelach `dane/*.csv` i w `ustawienia.txt`. `python buduj.py` robi z nich `Drzewo.html`. Nie edytuj `Drzewo.html`, bo każde budowanie go nadpisuje. Miniatury skanów skrypt trzyma w folderze `miniatury`, sam je robi i sam usuwa niepotrzebne. `Drzewo.html` działa tylko razem z tym folderem.
Teraz w tabelach jest zmyślona rodzina Brzozowskich. Służy za wzór wypełnienia.

## Zasady

1. **Niczego nie zmyślaj.** Czego nie wiadomo, zostaje puste. Nie zgaduj dat, imion, pokrewieństwa ani treści nieczytelnego skanu.
2. **Każdy fakt ma źródło.** Relacja rodziny też jest źródłem, wpisz ją do `zrodla.csv`.
3. **Sprzeczności zapisuj, nie rozstrzygaj po cichu.** Oba dowody idą do `przypisy.csv`, a sprawa do `sprawy.csv`. Decyduje właściciel.
4. **Cudze drzewa z internetu to wskazówki, nie dowody.** Status takiej osoby to `Niepotwierdzone`.
5. **Oryginałów skanów i zdjęć nie zmieniaj.** Poprawki rób w kopii.
6. **ID są stałe.** Raz nadanego nie zmieniaj i nie używaj ponownie.
7. **Przed większą zmianą skopiuj folder `dane`.**
8. **Niczego nie wysyłaj i nie publikuj bez wyraźnej zgody.** W plikach są dane osób żyjących. Nie wypychaj ich do publicznego repozytorium.

## Standard dowodu

Naczelną zasadą jest **Genealogical Proof Standard**. Wniosek jest dowiedziony dopiero wtedy, gdy spełnia pięć warunków:

| Warunek | Co to znaczy tutaj |
|---|---|
| 1. Wyczerpujące, rozsądne szukanie | sprawdzone są źródła, które mogą odpowiedzieć na pytanie, także te, które mogą wniosek obalić. `DZIENNIK.md` mówi też, czego nie sprawdzono |
| 2. Pełne i dokładne źródła | archiwum, sygnatura, numer aktu, skan. Każdy fakt ma wiersz w `przypisy.csv` |
| 3. Analiza i porównanie dowodów | ile wart jest dowód, czy zapisy są niezależne, czy wykluczono imienników |
| 4. Rozwiązanie sprzeczności | różnica jest wyjaśniona na piśmie albo otwarta w `sprawy.csv` |
| 5. Uzasadniony wniosek na piśmie | kolumna „Podstawa statusu”, a przy przypisie `tożsamość` argumenty za i przeciw |

Gdy któregoś warunku brakuje, napisz którego, a wniosek zostaw jako hipotezę. Koniec limitu albo prób kończy sesję, nie szukanie.

**Tożsamość.** Prawdziwe akty połączone z niewłaściwą osobą to częsty błąd w drzewach. Gdy żaden dokument nie mówi wprost, że dwa zapisy dotyczą tej samej osoby albo że ktoś jest czyimś rodzicem, i to my tak uznaliśmy, dodaj przypis z faktem `tożsamość` i oceną `wskazuje`. Wpisz argumenty za i przeciw. Strona pokaże wtedy na karcie „Miejsce w rodzinie to wniosek”.

**Status osoby** mówi tylko, czy ta osoba istniała i czy stoi w dobrym miejscu drzewa. Nie znaczy, że wszystkie jej daty są pewne.

- `Potwierdzone`: osoba bierze udział w obejrzanym zapisie z epoki (urodzenie, ślub, zgon, narodziny dziecka) albo jest w dwóch niezależnych zapisach, w tym jednym takim. Do tego zapis z epoki podaje pokrewieństwo wprost i nie ma przypisu `tożsamość`. Przy najbliższej rodzinie wystarcza wiedza własna właściciela.
- `Prawdopodobne`: jest inny dowód, ale nie samo cudze drzewo.
- `Niepotwierdzone`: tylko cudze drzewo, sama relacja o dalszych przodkach albo nic.
- `Sprzeczne`: dowody wykluczają się co do osoby lub pokrewieństwa, a nie samej daty.

Indeks i skan tego samego aktu to jeden dowód. Gdy zapisy się różnią, więcej waży ten bliższy wydarzeniu.

**Hipoteza** to wiersz w `sprawy.csv`: pytanie, argumenty za i przeciw, a w „Co zrobić” dokument, który ją rozstrzygnie, z miejscem i rokiem. Bez takiego dokumentu zamyka ją tylko właściciel.

## Od czego zacząć

1. Otwórz `Drzewo.html` albo przejrzyj tabele, żeby zobaczyć, jak są wypełnione.
2. Zapytaj właściciela: od kogo zacząć (kto ma być na środku), jakie nazwiska mają dziadkowie, czy ma plik GEDCOM, jakie ma skany i zdjęcia, czy jest rodzinna wieś lub dom, o którym chce mieć kronikę.
3. Usuń przykład: we wszystkich plikach `dane/*.csv` zostaw tylko pierwszy wiersz z nagłówkami, skasuj przykładowe pliki ze `skany`, `zdjecia`, `zdjecia/miejsce` i `wnioski`. Kasuj tylko pliki przykładowe, nie to, co dodał właściciel. Zmyślonych osób nie mieszaj z prawdziwymi.
4. Ustaw `ustawienia.txt`: tytuł, osobę startową, rody. Zwykle są to cztery nazwiska dziadków.
5. Wpisz pierwsze osoby, zbuduj stronę i pokaż ją właścicielowi. Potem dodawaj resztę.

## Budowanie i kontrola

```
python -m pip install pillow     (raz)
python buduj.py                  (po każdej zmianie)
```

Skrypt wypisuje problemy z tabelami. `BŁĄD` zatrzymuje budowanie, `UWAGA` nie, ale każdą sprawdź: nieznane ID, zły format daty, matka młodsza od dziecka, miejsce bez współrzędnych. Brakujący albo uszkodzony skan to `BŁĄD`: poprzednia strona zostaje wtedy bez zmian. Praca jest skończona, gdy skrypt nie zgłasza błędów, a uwagi są poprawione albo omówione z właścicielem. Na koniec otwórz stronę i zajrzyj do zmienionych zakładek.

Jeśli nie możesz uruchomić Pythona, oddaj właścicielowi gotowe pliki CSV i podaj mu te dwa polecenia.

## Format tabel

- CSV ze średnikiem, UTF-8 z BOM (wtedy Excel poprawnie pokazuje polskie litery). Nagłówków nie zmieniaj.
- Tekst ze średnikiem, cudzysłowem `"` lub nową linią ujmij w `"…"`. Najbezpieczniej zapisuj tabele biblioteką do CSV, nie sklejaniem tekstu.
- Kilka ID w jednym polu oddziel przecinkiem: `O-0001, O-0002`.
- Daty: `1905`, `03.1905`, `09.03.1905`. Przed datą może stać `ok.`, `przed`, `po` lub `szac.`, a niepewność zapisz jako `1868 lub 1870`.
- Excel sam zamienia wpisy typu `03.1905` na „mar.05”. Po edycji w Excelu sprawdź daty.

### osoby.csv

| Kolumna | Co wpisać |
|---|---|
| ID | `O-0001`, `O-0002`… |
| Imiona, Nazwisko rodowe | nieznane zostaw puste; strona pokaże „(imię nieznane)” |
| Nazwisko po mężu, Inne formy nazwiska, Herb, Zawód, Pochówek | opcjonalne; Pochówek to miejsce |
| Płeć | `M`, `K` albo puste |
| Data ur., Miejsce ur., Data zgonu, Miejsce zgonu | miejsce pisane tak samo jak w `miejsca.csv` |
| ID ojca, ID matki | ID z tej tabeli. Z nich strona układa całe drzewo, dzieci i rodzeństwo |
| Linia | jedna z nazw z `ustawienia.txt` albo `Wspólna` |
| Pokrewieństwo | wobec osoby startowej, np. `prababcia` |
| Żyje | `tak`, `nie`, `prawdopodobnie tak`, `prawdopodobnie nie`, `nieznane`. Filtr prywatności ukrywa wszystkich oprócz `nie` i `prawdopodobnie nie` |
| Status | `Potwierdzone`, `Prawdopodobne`, `Niepotwierdzone`, `Sprzeczne`; kiedy który, mówi „Standard dowodu” |
| Podstawa statusu | krótko, skąd status, np. `skan aktu urodzenia` |
| ID źródeł | źródła ogólne osoby z `zrodla.csv` |
| Uwagi | dowolny tekst |
| Dopisano | nieobowiązkowa: dzień dopisania osoby do drzewa, `DD.MM.RRRR`. W ustawieniach strony można oznaczyć ramką osoby dopisane w wybranym okresie |

### zwiazki.csv

`ID` (`Z-0001`), `ID męża`, `ID żony`, `Data ślubu`, `Miejsce ślubu`, `Uwagi`. Oboje muszą być w `osoby.csv`; nieznaną osobę dodaj z pustym imieniem.

### dokumenty.csv

| Kolumna | Co wpisać |
|---|---|
| ID | `ZDJ-0001`… Dobrze, gdy nazwa pliku zaczyna się od tego numeru |
| Rodzaj | decyduje o miejscu w Archiwum: `portret`, `herb`, `nagrobek`, `karta …`, `prasa`, `opracowanie`; wszystko inne (`akt urodzenia`, `akt ślubu`…) trafia do metryk |
| Plik | ścieżka od tego folderu, np. `skany/ZDJ-0001_1905_urodzenie.jpg`. Tylko JPG, PNG lub WEBP |
| ID osób | kto jest na skanie. Portret z jedną osobą staje się jej zdjęciem w drzewie |
| Tytuł, Data, Sygnatura | sygnatura to archiwum, zespół, numer aktu |
| Odczyt | treść i tłumaczenie. Miejsca niepewne oznaczaj `[…]` albo `(odczyt niepewny)`, strona je podkreśli. Bez odczytu: `do odczytania` |
| Zaznaczenie | `lewo, góra, prawo, dół` w pikselach oryginału (po uwzględnieniu obrotu z EXIF). Podświetla właściwy wpis, a przy `prasa` w Archiwum widać sam wycinek |
| PDF | ścieżka do PDF-a, jeśli jest. Do „Plik” daj JPG z właściwą stroną |
| Rok w kronice | rok z `kronika.csv`, jeśli dokument ma być przy nim pokazany |

### przypisy.csv: który dowód mówi o którym fakcie

- `ID`: osoba, a dla ślubu związek `Z-…`.
- `Fakt`: `urodzenie`, `ślub`, `zgon`, `pochówek`, `rodzice`, `zawód`, `imię`, `nazwisko po mężu`, `tożsamość`. Inny fakt, np. `emigracja`, trafi na oś życia z datą z początku opisu (`1930: wyjechał…`) albo z dokumentu.
- Fakty wojskowe mają na karcie osobną sekcję „Wojsko”: `służba wojskowa`, `stopień`, `jednostka`, `rany`, `niewola`, `śmierć w wojsku`, `odznaczenie`. Gdy nie ma pewności, że dokument wojskowy mówi o tej osobie, dodaj `tożsamość w wojsku`. Opis odznaczenia zacznij od pełnej nazwy, np. `Krzyż Walecznych`; odznaczenia z tablicy `BAR` w `silnik/szablon.html` mają rysunek baretki. Odznaczenia cywilne to osobny fakt `odznaczenie cywilne`, a ich baretki są w tablicy `BAC`.
- Ikonki przy osobach strona dobiera sama z przypisów i dat. Zawód rozpoznaje po słowach w opisie faktu `zawód` (rolnik, młynarz, kowal, robotnik, nauczyciel…). Pozostałe fakty, które dają ikonkę: `stan szlachecki`, `majątek`, `aresztowanie` (z rokiem 1939–1945 w opisie), `obóz w czasie wojny`, `wysiedlenie`, `praca przymusowa`. Gdy nie ma przypisu z oceną `potwierdza`, ikonka jest oznaczona jako niepewna.
- `herb`: opis zacznij od nazwy, np. `Jastrzębiec: …`. Herb przechodzi na dzieci po ojcu. Rysunki mają herby z tablicy `HER` w `silnik/szablon.html`, inny trzeba tam dopisać. Samo nazwisko takie jak u szlachty nie jest dowodem na herb.
- `Dowód`: `ZDJ-…`, `S-…` albo `AKT`, gdy znany jest tylko numer aktu i nie ma skanu.
- `Numer aktu`: np. `akt 14`. Zapis z „akt” i numerem sprawia, że fakt bez skanu trafia do „Aktów do zdobycia”.
- `Ocena`: `potwierdza` (widać to wprost), `wskazuje` (pośrednio albo bez skanu), `przeczy` (dowód podaje co innego niż drzewo).
- `Co podaje dowód`: jedno zdanie.

Na przypisach opierają się zakładki Źródła i Braki.

### Folder historie: dłuższa opowieść o osobie

Plik `historie/O-0017.md` pojawia się na karcie tej osoby jako „Historia”. Akapity oddziela pusta linia, a numer `ZDJ-0002` w tekście staje się linkiem do skanu. Pisz tylko to, co jest w tabelach i dokumentach, a relację rodziny nazwij relacją. W wersji bez osób żyjących historii nie ma.

### Pozostałe

- **zrodla.csv**: `ID` (`S-001`), `Tytuł`, `Wiarygodność` (np. `słaba: tylko wskazówka`), `Link`.
- **miejsca.csv**: `Miejsce`, `Parafia`, `Powiat`, `Województwo`, `Kraj`, `Szerokość` i `Długość` (np. `51,2465`), `Pewność` (`pewne` / `niepewne`), `Uwaga`. Wsi o tej samej nazwie bywa kilkanaście: gdy nie wiesz, o którą chodzi, daj `niepewne` i napisz dlaczego.
- **sprawy.csv** (zakładka Do sprawdzenia): `ID` (`P-001`), `Waga` (`Wysoka`, `Średnia`, `Niska`), `Status` (`otwarte`, `wyjaśnione`). Kolumnę `Decyzja` wypełnia właściciel.
- **wnioski.csv** (zakładka Wnioski): `Nr` (`W-001`), `Status` (`do wysłania`, `do napisania`, `czeka`, `wysłane`, `jest odpowiedź`, `odpuszczone`), `Etap` to nagłówek grupy, `Plik pisma` to nazwa pliku z folderu `wnioski`. Opłaty i adresy sprawdzaj na stronie urzędu, te w przykładzie są zmyślone.
- **kronika.csv** i `zdjecia/miejsce`: dzieje rodzinnego miejsca w Archiwum.

Puste tabele spraw, wniosków i kroniki są w porządku, ich zakładki wtedy znikają.

## Dawne mapy

Mapa na stronie może mieć styl „Dawna”: skany map z epoki, wybierane według roku na suwaku.

```
python dawne_mapy.py --ile       (ile plików, niczego nie pobiera)
python dawne_mapy.py             (pobiera, potem uruchom buduj.py)
```

- Program bierze miejsca ze współrzędnymi z `dane/miejsca.csv` i pobiera tylko ich okolice, do folderu `mapy`. Jedno miejsce to ok. 35 plików i 12 MB, więc przy wielu najpierw podaj właścicielowi liczbę plików. Uruchomiony ponownie dociąga tylko to, czego brakuje.
- Skąd są: [„Mapy z przeszłości”](https://atlasfontium.pl/mapy-z-przeszloscia/), Instytut Historii PAN. Mapa Gilly’ego (ok. 1800), Topograficzna Karta Królestwa Polskiego (ok. 1840), mapy niemieckie i rosyjskie (ok. 1900), WIG (1918–1939 i 1947–1952).
- Licencja CC BY-NC 4.0: użytek niekomercyjny, z podaniem źródła. Podpis na mapie zostaw.
- Zasięg to 14–24,4°E i 49–55°N. Dla miejsc dalej i dla dokładniejszych map szukaj ręcznie: [archiwum map WIG](http://maps.mapywig.org/), [spis map archiwalnych](http://igrek.amzp.pl/), [Geoportal](https://www.geoportal.gov.pl/). Przed użyciem sprawdź licencję.
- Na mapach z ok. 1800 wsie bywają przesunięte nawet o kilometr. Mapa pokazuje okolicę, nie jest dowodem pokrewieństwa.

## Import z GEDCOM (MyHeritage i inne)

Napisz do tego krótki skrypt, nie przepisuj ręcznie. Oryginalny plik `.ged` zostaw bez zmian.

| GEDCOM | Tabela |
|---|---|
| `INDI` / `NAME` (`GIVN`, `SURN`, `_MARNM`) | osoby: Imiona, Nazwisko rodowe, Nazwisko po mężu |
| `SEX` `M`/`F` | Płeć `M`/`K` |
| `BIRT`, `DEAT` + `DATE`, `PLAC`; `BURI` + `PLAC`; `OCCU` | daty, miejsca, Pochówek, Zawód |
| `CHR` / `BAPM` | data chrztu to nie data urodzenia: wpisz do Uwag albo jako przypis |
| `FAM` (`HUSB`, `WIFE`, `CHIL`) | ID ojca i ID matki u dzieci oraz wiersz w zwiazki |
| `MARR` + `DATE`, `PLAC` | Data ślubu, Miejsce ślubu |
| `SOUR` | zrodla i kolumna ID źródeł |
| `OBJE` / `FILE` | adresy zdjęć. Pobieraj tylko za zgodą właściciela, potem dodaj do dokumenty |
| `NOTE`, `RESI`, `EVEN` | Uwagi |

Na co uważać:

- Daty: `ABT` → `ok.`, `BEF` → `przed`, `AFT` → `po`, `EST` i `CAL` → `szac.`, `BET 1868 AND 1870` → `1868 lub 1870`, `9 MAR 1905` → `09.03.1905`.
- Wiersze `CONC` i `CONT` to dalszy ciąg poprzedniego tekstu. MyHeritage potrafi przeciąć wiersz w środku polskiej litery, więc sklejaj `CONC` na bajtach, a dopiero potem dekoduj UTF-8.
- W notatkach bywają znaczniki HTML (`<p>`, `<br>`, `&amp;`). Usuń je, zachowaj treść.
- GEDCOM zwykle nie mówi, kto żyje. `DEAT` oznacza `nie`. Bez `DEAT`: urodzeni ponad 110 lat temu `prawdopodobnie nie`, reszta `nieznane`. Nie wpisuj `tak` bez potwierdzenia.
- Wszystkim zaimportowanym daj status `Niepotwierdzone`. Podnosi się go dopiero po obejrzeniu dokumentu.
- Zachowaj plik łączący stare ID z GEDCOM z nowymi `O-…`, przyda się przy kolejnym imporcie.
- Na koniec porównaj liczbę osób i rodzin z plikiem `.ged` i podaj właścicielowi, ile było, a ile weszło.

## Z jakich źródeł korzystać

Najpierw rodzina: papiery w domu, podpisy na odwrocie zdjęć, nagrobki, rozmowa z najstarszymi. Dopiero potem internet, od najbliższego pokolenia wstecz.

### Ile warte jest źródło

| Źródło | Jak je traktować |
|---|---|
| Skan aktu, który obejrzano | `potwierdza` dla tego, co akt podaje wprost. Wiek i miejsce urodzenia w akcie zgonu bywają podane na oko |
| Zdjęcie nagrobka | `potwierdza` pochówek i rok zgonu; rok urodzenia bywa błędny |
| Indeks (Geneteka i podobne) | `wskazuje`. Prowadzi do aktu, ale go nie zastępuje |
| Prasa, książki, spisy | `wskazuje` albo `potwierdza`, zależnie od tego, czy opisują fakt wprost. Podaj tytuł, datę i stronę |
| Relacja rodziny | `wskazuje`. Zapisz, kto i kiedy opowiadał |
| Drzewa innych osób, podpowiedzi serwisów | sama wskazówka. Zgodność trzech drzew nic nie znaczy, zwykle przepisano je od siebie |

### Gdzie szukać (Polska)

| Strona | Do czego |
|---|---|
| [Geneteka](https://geneteka.genealodzy.pl/) | najlepszy początek: indeksy urodzeń, ślubów i zgonów z całego kraju. Sprawdź lata objęte indeksem, szukaj też w sąsiednich parafiach, otwieraj linki do skanów |
| [Szukaj w Archiwach](https://www.szukajwarchiwach.gov.pl/) | skany i katalog archiwów państwowych, także księgi bez indeksu |
| [Metryki](https://metryki.genealodzy.pl/) | skany ksiąg Polskiego Towarzystwa Genealogicznego |
| [FamilySearch](https://www.familysearch.org/pl/) | zdjęcia ksiąg z wielu parafii, szukaj w katalogu po miejscowości. Potrzebne darmowe konto, część tylko w ośrodkach |
| [Genealogia w Archiwach](https://www.genealogiawarchiwach.pl/) | Kujawy, Pomorze i Wielkopolska: indeksy i skany |
| [BaSIA](https://www.basia.famula.pl/), [Poznan Project](https://poznan-project.psnc.pl/) | Wielkopolska: indeksy, w Poznan Project śluby z XIX wieku |
| [Lubgens](https://www.lubgens.eu/) | Lubelszczyzna |
| [Matricula](https://data.matricula-online.eu/) | księgi kościelne, część polskich diecezji i kraje sąsiednie |
| [JRI-Poland](https://www.jri-poland.org/) | rodziny żydowskie |
| [Grobonet](https://grobonet.com/) | wyszukiwarka grobów na wielu cmentarzach |
| [straty.pl](https://straty.pl/), [Arolsen Archives](https://collections.arolsen-archives.org/en/search) | ofiary i represjonowani w czasie II wojny, roboty przymusowe, obozy |
| [Inwentarz IPN](https://inwentarz.ipn.gov.pl/), [Wojskowe Biuro Historyczne](https://wbh.wp.mil.pl/) | teczki z lat 1939–1990, akta żołnierzy |
| [Polona](https://polona.pl/), [Federacja Bibliotek Cyfrowych](https://fbc.pionier.net.pl/) | dawne gazety, księgi adresowe, nekrologi |
| [Słownik geograficzny](https://dir.icm.edu.pl/Slownik_geograficzny/), [mapy archiwalne](http://igrek.amzp.pl/) | dawne wsie, parafie i ich położenie |
| [Ellis Island](https://heritage.statueofliberty.org/) | emigranci do Ameryki |

Dla innych krajów znajdź najpierw archiwum narodowe i miejscowe towarzystwo genealogiczne. Sprawdź, czy strony z tej listy nadal działają i co obejmują, bo zasoby się zmieniają.

### Co warto wiedzieć

- **Język akt**: zabór rosyjski do 1867 po polsku, od 1868 do I wojny po rosyjsku; zabór pruski po niemiecku, a księgi kościelne po łacinie; Galicja głównie po łacinie. Urzędy stanu cywilnego w zaborze pruskim działają od 1874.
- **Dwie daty** w aktach z zaboru rosyjskiego, np. `7/20 listopada`, to stary i nowy kalendarz. Wpisz nową, a starą podaj w przypisie.
- **Młodsze akty** (urodzenia do 100 lat, śluby i zgony do 80 lat) są w urzędach stanu cywilnego. Odpis zamawia właściciel, bo trzeba wykazać pokrewieństwo.
- **Nazwiska** miały różną pisownię, także w obrębie jednej rodziny. Szukaj wariantów i form z cyrylicy.
- **Imiennicy** są częstsi, niż się wydaje. Samo imię i nazwisko nie wystarczy: muszą się zgadzać rodzice, małżonek, miejsce albo zawód.

### Zasady szukania dla AI

- **Nie szukaj pod tezę.** Pytaj „kto był ojcem Jakuba”, a nie „znajdź Wojciecha, ojca Jakuba”. Najpierw szukaj po tym, co pewne: osoba, miejsce, lata. Jeśli musisz wpisać domysł, zaznacz to w dzienniku.
- Szukaj też tego, co przeczy, na przykład imienników w okolicy.
- Samo nazwisko to nie dowód. Muszą się zgadzać co najmniej dwie inne rzeczy, inaczej to tylko trop.
- Podawaj tylko to, co naprawdę widzisz na stronie lub skanie. Nie wymyślaj numerów aktów, sygnatur ani linków. Gdy strona się nie otwiera, powiedz to.
- Zapisuj pełną sygnaturę: archiwum, zespół, jednostka, rok, numer aktu, numer skanu.
- Znaleziony skan od razu zapisz w `skany` i wpisz do `dokumenty.csv`. Linki znikają.
- Prowadź `DZIENNIK.md`, tabelę z kolumnami: data, baza, zakres (parafia, rodzaj księgi, lata), ID osób, zapytanie dokładnie tak, jak je wpisano, wynik (`znaleziono`, `częściowo`, `brak`, `nie sprawdzono`), dowód, uwagi. Jeden wiersz to jedno pytanie do jednej bazy. Zajrzyj do niego przed szukaniem i zapisuj też brak wyniku, żeby nie szukać drugi raz. Brak w indeksie nie znaczy, że aktu nie ma.
- Logowanie, zakładanie kont, CAPTCHA i opłaty zostaw właścicielowi. Nie pobieraj stron masowo i przestrzegaj regulaminów.
- Do serwisów nie wpisuj danych osób żyjących.

Jeśli umiesz korzystać ze skilli (Claude Code), dokładniejsze wskazówki ma [genealogy-research](https://github.com/sliday/genealogy-research). To cudzy projekt: zapytaj właściciela przed instalacją.

## Zespół agentów

W folderze `.claude` są gotowe role. W Claude Code działają od razu, w innym AI przeczytaj plik roli i postępuj według niego.

| Rola | Co robi |
|---|---|
| `krytyk` | próbuje obalić pokrewieństwo: czy te zapisy naprawdę mówią o tej samej osobie |
| `czytacz` | odczytuje i tłumaczy skany, robi też drugi, niezależny odczyt |
| `archiwa` | szuka aktów w indeksach i katalogach |
| `prasa` | szuka w dawnych gazetach i książkach |
| `wojenny` | szuka losów z lat 1914–1945 |
| `manager` (umiejętność, `/manager`) | rozdziela sprawy, sprawdza wyniki i jako jedyny zmienia tabele |

- Agenci niczego nie wpisują do tabel. Znaleziska zostawiają w folderze `poczekalnia`, a wpisy powstają po zgodzie właściciela. W Claude Code pilnuje tego też mały program, `.claude/hooks/pilnuj_agentow.py`.
- Sprawa kończy się stanem „gotowe”, „zablokowane” albo „wyczerpane”. Przy dwóch ostatnich do dziennika trafia `nie sprawdzono`, a nie `brak`.
- Cały zespół zużywa dużo limitu. Zapytaj właściciela, zanim go uruchomisz. Do jednej sprawy zwykle wystarczy zwykła rozmowa i `krytyk` na koniec.

## Typowe zadania

- **Rozmowa z rodziną**: nowe źródło w `zrodla`, potem osoby i związki, a fakty w `przypisy` z oceną `wskazuje`.
- **Nowy skan**: skopiuj plik do `skany` z nową nazwą, dodaj wiersz w `dokumenty`, odczytaj treść, dodaj przypisy do każdego faktu z dokumentu, na końcu popraw osoby i ich statusy. Pokaż właścicielowi odczyt, zwłaszcza niepewne miejsca.
- **Nowy przodek w linii prostej**: zanim go wpiszesz, daj połączenie `krytykowi` albo sam spróbuj je obalić. Podaj mu tylko ID dziecka i rodziców oraz dowody, bez swojego uzasadnienia.
- **Co dalej szukać**: zakładka Braki pokazuje przodków bez dokumentu. Zacznij od aktów, których numer już znasz.

## Zmiany wyglądu

Angielska wersja strony to słownik w `silnik/jezyk_en.js`, wiersze `polski napis = angielski` (`#` to liczba, `*` dowolny tekst). Po dodaniu lub zmianie napisu w `szablon.html` dopisz tam tłumaczenie. Nagłówki tabel i wartości takie jak `Potwierdzone` zostają po polsku, także gdy właściciel pisze po angielsku, bo czyta je skrypt.

Wszystko jest w `silnik/szablon.html`: na górze style, niżej kod podzielony komentarzami (`// ---------- wachlarz`, `drzewo`, `oś czasu`, `mapa`…). Kolory rodów to `--r1` do `--r8` w `:root`. Każdy ma dwie wartości, `light-dark(na jasnym tle, na ciemnym)`, a `--r1-n` do `--r8-n` to kolor napisu na nim. Domyślne tło jest ciemne; jasne włącza się w Ustawieniach strony. Wydarzenia na osi czasu są w tablicy `EV`. `buduj.py` wstawia dane w miejsce `/*DANE*/null`, a tytuł w miejsce `{{TYTUL}}`: tych znaczników nie usuwaj. Mapa (`silnik/mapa.json`) obejmuje prostokąt 13–34°E i 47–58°N z granicami od 1770 roku i rzeźbą terenu; epoki są w tablicy `OKR`; dalsze miejsca trafiają na listę „Poza mapą”.
