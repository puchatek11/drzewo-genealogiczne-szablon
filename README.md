# Drzewo genealogiczne w przeglądarce: szablon

Strona z drzewem rodziny, którą robisz razem ze swoim AI: wachlarz przodków, rzeka pokoleń, gwiazdozbiór 3D, oś czasu, mapa z dawnymi granicami, archiwum skanów z odczytami, źródła przy każdym fakcie i lista braków. To jeden plik HTML, działa bez internetu i bez instalowania czegokolwiek.

![Rzeka pokoleń: życie przodków na osi czasu](podglad/rzeka.jpg)

| | |
|---|---|
| ![Wachlarz przodków](podglad/wachlarz.jpg) | ![Gwiazdozbiór wszystkich osób w 3D](podglad/gwiazdozbior.jpg) |
| ![Mapa wędrówek rodziny z dawnymi granicami](podglad/mapa.jpg) | ![Skan aktu z zaznaczonym wpisem i odczytem](podglad/skan.jpg) |

## Co potrafi strona

- **Drzewo na pięć sposobów:** wachlarz przodków, widok klasyczny, rzeka pokoleń (życie każdego przodka jako wstęga), gwiazdozbiór wszystkich osób w 3D i lista.
- **Pokrewieństwo względem dowolnej osoby:** dla Ciebie to dziadek, a dla Twojego ojca teść. Strona wylicza to sama.
- **Mapa z suwakiem lat:** wędrówki rodziny na tle granic z każdej epoki od 1770 roku, z podziałem na zabory i okupację. Trzy style: polityczny, fizyczny i sztabowy.
- **Archiwum:** skany z zaznaczonym wpisem i odczytem, a przy każdym fakcie jego źródło.
- **Braki:** lista faktów, na które nie ma jeszcze dokumentu.
- **Wnioski oddzielone od faktów:** gdy połączenie dwóch osób to Twój wniosek, a nie zapis w akcie, widać to na karcie.

## Jak zacząć

Pobierz całość (na GitHubie: zielony przycisk **Code → Download ZIP**), rozpakuj i otwórz `Drzewo.html`. Zobaczysz przykładową rodzinę Brzozowskich.
Wszystkie osoby, dokumenty i zdjęcia są zmyślone. Pokazują, co strona potrafi, a potem zastępujesz je swoimi.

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
| `Drzewo.html` | gotowa strona; powstaje z tabel, więc nie poprawiaj jej ręcznie |
| `INSTRUKCJA_DLA_AI.md` | opis tabel i zasady pracy dla AI |
| `CLAUDE.md`, `AGENTS.md` | odsyłają AI do tej instrukcji |
| `.claude` | role agentów; na Macu ten folder jest ukryty |
| `ustawienia.txt` | tytuł strony, osoba na środku, nazwy rodzin |
| `dane` | tabele: osoby, związki, dokumenty, miejsca, źródła i inne |
| `skany`, `zdjecia` | oryginały; strona otwiera je po kliknięciu miniatury |
| `wnioski` | pisma do archiwów i urzędów |
| `buduj.py` | robi stronę z tabel |
| `silnik` | wygląd strony i mapa z dawnymi granicami |
| `podglad` | obrazki do tego pliku, można skasować |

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
Do wysłania rodzinie ustaw w `ustawienia.txt` `wersja_bez_zyjacych = tak`. Powstanie drugi plik, bez nazwisk i danych osób żyjących. Mimo to przejrzyj go przed wysłaniem.
AI w chmurze widzi to, co mu dasz.

## Licencja

Szablon jest na licencji MIT (plik `LICENSE`): możesz go używać, przerabiać i przekazywać dalej.
Wyjątkami są mapa i czcionka. Dane mapy (`silnik/mapa.json`): © OpenStreetMap (licencja ODbL), OpenHistoricalMap, Natural Earth (domena publiczna) i rzeźba terenu z Mapzen Terrain Tiles. Zostaw ten podpis na mapie.
Czcionka Hanken Grotesk, wbudowana w stronę, jest na licencji SIL Open Font License 1.1 (plik `silnik/OFL.txt`).
