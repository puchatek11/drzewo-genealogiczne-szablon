<p align="center">
  <img src="podglad/baner.jpg" alt="Drzewo genealogiczne w przeglądarce: wachlarz pięciu pokoleń przodków" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/wersja-1.8-a8ccf0" alt="wersja 1.8">
  <img src="https://img.shields.io/badge/licencja-MIT-2f8f74" alt="licencja MIT">
  <img src="https://img.shields.io/badge/dzia%C5%82a-bez_internetu-d9a05b" alt="działa bez internetu">
  <img src="https://img.shields.io/badge/robisz_je-razem_z_AI-c0504d" alt="robisz je razem z AI">
</p>

<p align="center">
  <b><a href="https://github.com/puchatek11/drzewo-genealogiczne-szablon/archive/refs/heads/main.zip">⬇ Pobierz szablon (ZIP)</a></b>
  &nbsp;·&nbsp; <a href="#jak-zrobić-z-tego-swoje-drzewo">Jak zacząć</a>
  &nbsp;·&nbsp; <a href="#zobacz-jak-to-wygląda">Zrzuty ekranu</a>
  &nbsp;·&nbsp; <a href="ZMIANY.md">Co nowego</a>
</p>

Twoja rodzina na jednej stronie: drzewo, mapa wędrówek, oś czasu i skany aktów, a przy każdym fakcie jego źródło.
Opowiadasz swojemu AI, co wiesz, ono wypełnia tabele, a strona buduje się z nich sama. Wszystko zostaje na Twoim komputerze, a gotową stronę otwierasz bez internetu i bez instalowania czegokolwiek.

**Wypróbuj w minutę:** pobierz ZIP, rozpakuj i otwórz `Drzewo.html`. Zobaczysz przykładową rodzinę Brzozowskich: 140 osób, 8 pokoleń, 25 miejscowości. Osoby, dokumenty i zdjęcia są zmyślone, potem zastąpisz je swoimi.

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

## Co potrafi strona

- **Drzewo na pięć sposobów:** wachlarz przodków, widok klasyczny, rzeka pokoleń, gwiazdozbiór wszystkich osób w 3D i lista.
- **Pokrewieństwo względem dowolnej osoby:** dla Ciebie to dziadek, a dla Twojego ojca teść. Strona wylicza to sama.
- **Czas:** paski życia, siatka życia (rok i wiek na jednym rysunku) i łańcuch żyć, czyli jak niewielu przodków dzieli Cię od dawnych czasów.
- **Ikonki i „Wyróżnij”:** zawód, wojsko, okupacja, herb, bliźnięta i inne znaki przy osobach. Jednym wyborem podświetlisz na przykład wszystkich rzemieślników.
- **Historia i PDF:** dłuższa opowieść na karcie osoby, a cała karta zapisuje się jako jedna strona A4.
- **Telefon:** strona dopasowuje się do małego ekranu i dotyku.
- **Archiwum:** metryki, prasa, nagrobki i portrety z odczytami i wyszukiwarką.
- **Braki:** lista faktów, na które nie ma jeszcze dokumentu.
- **Wnioski oddzielone od faktów:** gdy połączenie dwóch osób to Twój wniosek, a nie zapis w akcie, widać to na karcie.
- **Duże drzewa:** miniatury skanów leżą w osobnych plikach, więc strona nie puchnie od setek dokumentów.

## Jak zrobić z tego swoje drzewo

1. Pobierz i rozpakuj cały folder.
2. Jeśli masz drzewo w MyHeritage, wyeksportuj je (niżej). Jeśli nie, wystarczy to, co pamiętasz.
3. Daj folder swojemu AI. Najwygodniej takiemu, które pracuje na plikach na Twoim komputerze, na przykład Claude Code. W zwykłym czacie wgraj cały ZIP.
4. Wklej to polecenie:

> Przeczytaj INSTRUKCJA_DLA_AI.md i zrób z tego szablonu moje drzewo genealogiczne. Zacznij od pytań do mnie. Niczego nie zmyślaj: czego nie wiemy, zostaw puste.

Dalej rozmawiasz normalnie: „babcia Zofia urodziła się w 1931 w Lublinie”, „dodaj ten skan aktu”, „co się nie zgadza?”.

## Jak pilnować, żeby drzewo było prawdziwe

Najłatwiej pomylić się nie w samym akcie, tylko w połączeniu: akt jest prawdziwy, ale mówi o kimś innym o tym samym nazwisku. Dlatego instrukcja dla AI opiera się na Genealogical Proof Standard, pięciu warunkach, które musi spełnić dowiedziony wniosek.

W folderze `.claude` jest też zespół agentów do Claude Code:

- **krytyk** próbuje obalić pokrewieństwo, zamiast je potwierdzać,
- **czytacz** odczytuje i tłumaczy skany,
- **archiwa**, **prasa** i **wojenny** szukają, każdy w swoich źródłach,
- **manager** rozdziela sprawy, sprawdza wyniki i pyta Cię o zgodę, zanim coś wpisze.

W Claude Code tabel pilnuje dodatkowo mały program (`.claude/hooks`): agent ich nie zmieni, a przed końcem pracy dostaje przypomnienie o raporcie.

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

Na Macu wpisz `python3` zamiast `python`.

## Prywatność

`Drzewo.html` zawiera wszystkie dane, także osób żyjących. Nie wrzucaj go do internetu.
Jeśli trzymasz swoje drzewo na GitHubie, ustaw repozytorium jako **prywatne**. Fork publicznego repozytorium jest zawsze publiczny, więc zamiast forka pobierz ZIP.
Do wysłania rodzinie ustaw w `ustawienia.txt` `wersja_bez_zyjacych = tak`. Powstanie `Drzewo_bez_zyjacych.html`, jeden plik z miniaturami w środku, bez nazwisk i danych osób żyjących. Mimo to przejrzyj go przed wysłaniem.
AI w chmurze widzi to, co mu dasz.

## Licencja

Szablon jest na licencji MIT (plik `LICENSE`): możesz go używać, przerabiać i przekazywać dalej.
Wyjątkami są mapa i czcionka. Dane mapy (`silnik/mapa.json`): © OpenStreetMap (licencja ODbL), OpenHistoricalMap, Natural Earth (domena publiczna) i rzeźba terenu z Mapzen Terrain Tiles. Zostaw ten podpis na mapie.
Skany pobierane przez `dawne_mapy.py` są z serwisu „Mapy z przeszłości” (Instytut Historii PAN), na licencji CC BY-NC 4.0, czyli tylko do użytku niekomercyjnego.
Czcionka Hanken Grotesk, wbudowana w stronę, jest na licencji SIL Open Font License 1.1 (plik `silnik/OFL.txt`).
