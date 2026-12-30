<p align="center">
  <img src="podglad/baner.jpg" alt="Drzewo genealogiczne w przeglądarce: wachlarz pięciu pokoleń przodków" width="100%">
</p>

<p align="center"><b>Polski</b> · <a href="README.md">English</a></p>

<p align="center">
  <img src="https://img.shields.io/badge/wersja-1.9-a8ccf0" alt="wersja 1.9">
  <img src="https://img.shields.io/badge/licencja-MIT-2f8f74" alt="licencja MIT">
  <img src="https://img.shields.io/badge/dzia%C5%82a-bez_internetu-d9a05b" alt="działa bez internetu">
  <img src="https://img.shields.io/badge/robisz_je-razem_z_AI-c0504d" alt="robisz je razem z AI">
</p>

<p align="center">
  <b><a href="https://puchatek11.github.io/drzewo-genealogiczne-szablon/Drzewo.html">▶ Zobacz demo</a></b>
  &nbsp;·&nbsp; <b><a href="https://github.com/puchatek11/drzewo-genealogiczne-szablon/archive/refs/heads/main.zip">⬇ Pobierz szablon (ZIP)</a></b>
  &nbsp;·&nbsp; <a href="#jak-zrobić-z-tego-swoje-drzewo">Jak zacząć</a>
  &nbsp;·&nbsp; <a href="#zobacz-jak-to-wygląda">Zrzuty ekranu</a>
  &nbsp;·&nbsp; <a href="#jak-to-działa">Jak to działa</a>
  &nbsp;·&nbsp; <a href="ZMIANY.md">Co nowego</a>
</p>

**Drzewo genealogiczne, które robisz razem z AI, ale które nie wierzy AI na słowo.** Fakty mają źródła, wątpliwości są widoczne, a znaleziska agentów czekają na Twoją zgodę.

Opowiadasz AI, co wiesz, i dajesz mu skany. Ono wypełnia tabele, a z nich powstaje strona: drzewo, mapa wędrówek, oś czasu i archiwum dokumentów. Pliki leżą na Twoim komputerze, a gotowa strona działa bez internetu.

**Wypróbuj od razu:** [otwórz demo w przeglądarce](https://puchatek11.github.io/drzewo-genealogiczne-szablon/Drzewo.html) albo pobierz ZIP, rozpakuj i otwórz `Drzewo.html`. Zobaczysz przykładową rodzinę Brzozowskich: 140 osób, 8 pokoleń, 25 miejscowości. Osoby, dokumenty i zdjęcia są zmyślone, potem zastąpisz je swoimi. Język strony (polski albo angielski) wybierasz w Ustawieniach.

## Zobacz, jak to wygląda

### Mapa, na której zmieniają się granice

![Mapa z granicami od 1800 do 2020 roku i miejscami rodziny](podglad/mapa.gif)

Wędrówki rodziny na tle granic z każdej epoki od 1770 roku, z zaborami i okupacją. Trzy style: polityczny, fizyczny i sztabowy. Czwarty, „Dawna”, to skany map z epoki, które pobierzesz dla swoich okolic.

### Rzeka pokoleń

![Życie każdego przodka jako wstęga na osi czasu](podglad/rzeka.jpg)

Kto żył w tym samym czasie i ile miał wtedy lat.

### Skany z odczytem

![Skan aktu ślubu z zaznaczonym wpisem i odczytem obok](podglad/skan.jpg)

Zaznaczony wpis, odczyt obok i osoby, których dotyczy.

### I jeszcze

| Gwiazdozbiór 3D | Widok klasyczny |
|---|---|
| ![Wszystkie osoby jako gwiazdy, im niżej, tym dawniej urodzone](podglad/gwiazdozbior.jpg) | ![Klasyczne drzewo z portretami](podglad/klasyczne.jpg) |
| **Kronika rodziny** | **Karta osoby** |
| ![Dokumenty ułożone rok po roku](podglad/kronika.jpg) | ![Rodzina, oś życia i źródła jednej osoby](podglad/osoba.jpg) |
| **Archiwum** | **Statystyki** |
| ![Skany i zdjęcia ułożone według epok](podglad/archiwum.jpg) | ![Ile osób z każdej rodziny żyło w danym roku](podglad/statystyki.jpg) |

## Jak to działa

AI pisze płynnie także wtedy, gdy się myli. Dlatego szablon to nie tylko strona, ale też instrukcja i zespół agentów, w którym jedni szukają, a inni sprawdzają.

```mermaid
flowchart TB
    A["Agenci szukają<br>i czytają skany"] --> B["Poczekalnia"]
    B --> C["Manager i krytyk<br>sprawdzają"]
    C --> D{"Twoja zgoda"}
    D -->|tak| E["Tabele CSV"]
    D -->|nie| F["Trop na później"]
    E --> G["Strona"]
```

| Typowy błąd AI | Co ma go złapać |
|---|---|
| Łączy prawdziwy akt z niewłaściwą osobą | **krytyk** próbuje obalić pokrewieństwo. Dostaje same dowody, bez uzasadnienia, i nie może niczego zmienić |
| Czyta w akcie to, czego się spodziewa | przy ważnych aktach nowy **czytacz** robi drugi odczyt i nie zna pierwszego |
| Zgaduje, gdy czegoś nie wie | puste pole zostaje puste, a wniosek jest na stronie oznaczony jako wniosek |
| Szuka pod tezę | pyta „kto był ojcem Jakuba”, a nie „znajdź Wojciecha, ojca Jakuba” |
| Pisze „nie ma”, choć nie sprawdził | **dziennik** odróżnia „brak” od „nie sprawdzono” i zapisuje też puste wyniki |
| Sam zmienia dane | agenci piszą tylko do poczekalni. W Claude Code dodatkowo pilnuje tego mały program |

Program pilnujący blokuje zwykły zapis do tabel, ale nie każdy możliwy sposób. To zabezpieczenie, nie gwarancja, więc ważne akty obejrzyj też sam.

**Zespół do Claude Code** (folder `.claude`): `archiwa`, `prasa` i `wojenny` szukają, każdy w swoich źródłach, `czytacz` odczytuje i tłumaczy, `krytyk` podważa, a `manager` rozdziela sprawy i pyta Cię o zgodę.

**Instrukcja dla AI** (`INSTRUKCJA_DLA_AI.md`) opiera się na Genealogical Proof Standard, pięciu warunkach dowiedzionego wniosku. Mówi, ile wart jest który dowód, gdzie szukać w Polsce i jak przenieść drzewo z GEDCOM. Możesz ją dać także innemu AI niż Claude.

**Architektura** jest celowo prosta. Jedyną bazą są tabele CSV, które otworzysz w Excelu, a jeden skrypt robi z nich stronę. Możesz zmienić AI albo wygląd strony i nie stracić danych.

## Na czym pracujemy i co to dało

Szablon wyrósł z prawdziwego, prywatnego drzewa. Prowadzimy je w Claude Code na subskrypcji Max, głównie na Opusie 5.6. Szukanie w indeksach i prasie robi przeważnie tańszy Sonnet.

| Od 22 do 30 grudnia 2026 | |
|---|---|
| Nowe tokeny | ok. 344 mln, w tym budowa strony i narzędzi |
| Czas pracy AI | ok. 94 godziny na zegarze |
| Osoby w drzewie | 493 → 1482 |
| Pełne daty urodzenia | 188 → 613 |
| Status osób | 578 potwierdzonych, 672 prawdopodobne, 232 niepotwierdzone |
| Wpisy w dzienniku poszukiwań | 4930, z tego 1152 „znaleziono” i 1370 „brak” |

Do zwykłego drzewa nie trzeba tyle. Zacznij od rozmowy i samego krytyka.

**Celem nie zawsze jest szukanie w głąb.** Kolejne pokolenie wstecz bywa najdroższe i najmniej pewne. Często więcej daje:

- **przejrzenie tego, co już masz.** U nas 42 metryki z własnego archiwum dały 132 nowe przypisy za ok. 250 tys. tokenów, a dwie porcje starej księgi sądowej kosztowały ok. 470 tys. i nie dały nic,
- **szukanie wszerz:** rodzeństwo, świadkowie i chrzestni często prowadzą do brakującego aktu,
- **historia jednego człowieka** zamiast dziesięciu nowych nazwisk.

## Co potrafi strona

- **Drzewo:** wachlarz przodków, widok klasyczny, rzeka pokoleń, gwiazdozbiór 3D, lista i inne. Pokrewieństwo liczy się względem dowolnej osoby.
- **Czas:** paski życia, siatka życia i łańcuch żyć, czyli jak niewielu przodków dzieli Cię od dawnych czasów.
- **Mapa:** granice z każdej epoki, trasa życia każdej osoby i skany dawnych map Twoich okolic.
- **Karta osoby:** źródła przy faktach, dłuższa historia, wojsko i odznaczenia, zapis do PDF.
- **Archiwum:** metryki, prasa, nagrobki i portrety z odczytami i wyszukiwarką.
- **Braki i sprzeczności:** czego jeszcze szukać i co się nie zgadza.
- **Telefon i duże drzewa:** strona dopasowuje się do małego ekranu i nie puchnie od setek skanów.

## Jak zrobić z tego swoje drzewo

1. Pobierz i rozpakuj cały folder.
2. Jeśli masz drzewo w MyHeritage, wyeksportuj je (niżej). Jeśli nie, wystarczy to, co pamiętasz.
3. Daj folder swojemu AI. Najwygodniej takiemu, które pracuje na plikach na Twoim komputerze, na przykład Claude Code. W zwykłym czacie wgraj cały ZIP.
4. Wklej to polecenie:

> Przeczytaj INSTRUKCJA_DLA_AI.md i zrób z tego szablonu moje drzewo genealogiczne. Zacznij od pytań do mnie. Niczego nie zmyślaj: czego nie wiemy, zostaw puste.

Dalej rozmawiasz normalnie: „babcia Zofia urodziła się w 1931 w Lublinie”, „dodaj ten skan aktu”, „co się nie zgadza?”.

### Gdy chcesz użyć agentów

Zacznij od samego krytyka:

> Niech krytyk sprawdzi, czy mój pradziadek na pewno jest synem osób, które mam w drzewie.

Cały zespół uruchamia polecenie `/manager`. Zużywa dużo limitu, więc zostaw go na większe szukanie. W innym AI poproś, żeby przeczytało plik roli, na przykład `.claude/agents/krytyk.md`, i tak pracowało.

## Eksport z MyHeritage

1. Na stronie MyHeritage wejdź w **Drzewo → Zarządzaj drzewami → Eksport do GEDCOM** przy swoim drzewie.
2. Zaznacz dołączenie zdjęć i rozpocznij eksport.
3. Pobrany plik `.ged` (jeśli przyszedł w ZIP-ie, najpierw go rozpakuj) wrzuć do tego folderu i powiedz o nim swojemu AI. Ono przeniesie dane do tabel.

W pliku `.ged` nie ma samych zdjęć, są tylko linki do nich. Ważne zdjęcia pobierz osobno i wrzuć do folderu `zdjecia`.
Inne serwisy i programy też eksportują GEDCOM, dalej postępujesz tak samo.

## Co jest w folderze

| Plik lub folder | Do czego służy |
|---|---|
| `Drzewo.html` | gotowa strona; powstaje z tabel, więc nie poprawiaj jej ręcznie. Działa razem z tym folderem |
| `miniatury` | zmniejszone skany dla strony, robi je `buduj.py` |
| `INSTRUKCJA_DLA_AI.md` | opis tabel i zasady pracy dla AI |
| `CLAUDE.md`, `AGENTS.md` | odsyłają AI do tej instrukcji |
| `.claude` | role agentów i program, który ich pilnuje; na Macu ten folder jest ukryty |
| `ustawienia.txt` | tytuł strony, osoba na środku, nazwy rodzin |
| `dane` | tabele: osoby, związki, dokumenty, miejsca, źródła i inne |
| `historie` | dłuższe opowieści o osobach, po jednym pliku na osobę |
| `skany`, `zdjecia` | oryginały; strona otwiera je po kliknięciu miniatury |
| `wnioski` | pisma do archiwów i urzędów |
| `buduj.py` | robi stronę z tabel |
| `dawne_mapy.py` | pobiera skany dawnych map okolic, w których żyła rodzina (nieobowiązkowe) |
| `silnik` | wygląd strony i mapa z dawnymi granicami |
| `podglad` | obrazki do tego pliku, można skasować |
| `ZMIANY.md` | co doszło w kolejnych wersjach i jak przejść na nowszą |

## Gdy chcesz zbudować stronę bez AI

Potrzebny jest [Python](https://www.python.org/downloads/). Raz zainstaluj bibliotekę do zdjęć, a potem po każdej zmianie w tabelach uruchom drugie polecenie w tym folderze:

```
python -m pip install pillow
python buduj.py
```

Na Macu wpisz `python3` zamiast `python`. Dawne mapy pobiera osobne polecenie, `python dawne_mapy.py`.

## Prywatność

`Drzewo.html` zawiera wszystkie dane, także osób żyjących. Nie wrzucaj go do internetu.
Jeśli trzymasz swoje drzewo na GitHubie, ustaw repozytorium jako **prywatne**. Fork publicznego repozytorium jest zawsze publiczny, więc zamiast forka pobierz ZIP.
Do wysłania rodzinie ustaw w `ustawienia.txt` `wersja_bez_zyjacych = tak`. Powstanie `Drzewo_bez_zyjacych.html`, jeden plik z miniaturami w środku, bez nazwisk i danych osób żyjących. Mimo to przejrzyj go przed wysłaniem.
AI w chmurze widzi to, co mu dasz, więc sam zdecyduj, czy pokazywać mu dane osób żyjących.

## Licencja

Szablon jest na licencji MIT (plik `LICENSE`): możesz go używać, przerabiać i przekazywać dalej.
Wyjątkami są mapa i czcionka. Dane mapy (`silnik/mapa.json`): © OpenStreetMap (licencja ODbL), OpenHistoricalMap, Natural Earth (domena publiczna) i rzeźba terenu z Mapzen Terrain Tiles. Zostaw ten podpis na mapie.
Skany pobierane przez `dawne_mapy.py` są z serwisu „Mapy z przeszłości” (Instytut Historii PAN), na licencji CC BY-NC 4.0, czyli tylko do użytku niekomercyjnego.
Czcionka Hanken Grotesk, wbudowana w stronę, jest na licencji SIL Open Font License 1.1 (plik `silnik/OFL.txt`).
