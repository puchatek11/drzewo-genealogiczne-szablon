# Zmiany

Od 1.1 numer wersji jest też znacznikiem (tag) na GitHubie. Jak przejść na nowszą wersję, mówi koniec tego pliku.

## 1.9 (30.12.2026)

- **Strona po polsku i po angielsku.** Język wybiera się w Ustawieniach, a adres z `?lang=en` otwiera od razu wersję angielską. Tłumaczone są napisy strony, daty i pokrewieństwa. Notatki, odczyty i tytuły dokumentów zostają w języku, w którym je wpisano.
- **Opis projektu na GitHubie jest po angielsku**, polski to `README.pl.md`.
- **Poprawka:** wycinki skanów na początku kroniki czasem się nie wczytywały i zostawało puste pole.

## 1.8 (30.12.2026)

- **Dawne mapy Twoich okolic.** Nowy program `dawne_mapy.py` pobiera skany map z lat od ok. 1800 do 1952 wokół miejscowości z `dane/miejsca.csv`. Na mapie pojawia się wtedy styl „Dawna”. Skąd są i na jakiej licencji, mówi `INSTRUKCJA_DLA_AI.md`.
- **Wachlarz:** rozpiętość od 180° do pełnego koła, odstępy między rodzinami do wyłączenia, a przy wszystkich pokoleniach równiejsze pola. Napisy w dolnej połowie nie stoją do góry nogami.
- **Drzewo klasyczne:** rodzeństwo stoi według wieku, a mąż na lewo od żony. W pełnym widoku linię powiązania wyłącza przycisk albo Esc.
- **Ikonki:** jedno pole w Ustawieniach ukrywa wszystkie.
- **Nowy opis projektu**, także po angielsku.

## 1.7 (29.12.2026)

- **Agenci nie zmienią tabel.** W Claude Code pilnuje tego program `.claude/hooks/pilnuj_agentow.py`, a nie samo zdanie w instrukcji. Główna rozmowa działa jak dotąd.
- **Przypomnienie o raporcie** na 10 i 3 kroki przed limitem, żeby wyniki agenta nie przepadały.
- **Stan każdej sprawy:** gotowe, zablokowane albo wyczerpane. Dzięki temu „nie udało się sprawdzić” nie trafia do dziennika jako „brak”.

## 1.6 (29.12.2026)

- **Ikonki przy osobach:** wojsko, odznaczenia, okupacja, zawód, bliźnięta, dożyli 90 lat i inne. Strona dobiera je sama z przypisów i dat, a w Ustawieniach można je wyłączyć.
- **Wyróżnij:** wybierasz grupę, na przykład rzemieślników, a reszta drzewa przygasa. Działa w wachlarzu, widoku klasycznym, słojach i gwiazdozbiorze.
- **Historia osoby:** dłuższa opowieść na karcie, z pliku w nowym folderze `historie`.
- **Zapisz PDF:** karta osoby jako jedna strona A4.
- **Herby** po ojcu, z rysunkiem tarczy, i odznaczenia cywilne z baretkami.
- Szybszy gwiazdozbiór i szybsze długie listy.

Nowe nazwy faktów są w `INSTRUKCJA_DLA_AI.md`.

## 1.5 (28.12.2026)

- **Telefon i tablet:** menu pod przyciskiem, układ na wąski ekran, powiększanie skanów i gwiazdozbioru dwoma palcami.
- **Siatka życia:** każde życie to ukośna kreska, w poziomie rok, w pionie wiek.
- **Łańcuch żyć:** jak najmniej przodków, których życia zachodzą na siebie, od osoby w centrum wstecz.
- **Rzeka pokoleń:** kliknięcie przodka pokazuje też jego rodzeństwo.
- **Wojsko** na karcie osoby: służba, stopień, jednostka, niewola i odznaczenia z baretkami. Nazwy faktów są w `INSTRUKCJA_DLA_AI.md`.

## 1.4 (27.12.2026)

- **Linia rodu** w drzewie klasycznym: od osoby w centrum przez wybranego pradziadka w górę, po ojcach. Obok stoi drugi rodzic, a pod kartą pokrewieństwo. Można też wybrać linię po kądzieli, czyli same matki.
- Na węższym ekranie przyciski widoków przechodzą do drugiego wiersza.

## 1.3 (27.12.2026)

- **Pełny widok** w drzewie klasycznym: wszystkie osoby naraz, pokolenie pod pokoleniem. Mąż stoi na lewo od żony, a jego rodzina na lewo od jej rodziny, o ile rody nie są spokrewnione z obu stron.
- **Linia powiązania:** droga od osoby w centrum do dowolnej innej osoby.
- Jeden pasek u góry: przełącznik widoku i pole „w centrum”. Reszta opcji jest w Ustawieniach.

## 1.2 (25.12.2026)

- Przykładowa rodzina ma 140 osób zamiast 40 i mieszka w całej Polsce, więc lepiej widać, co strona potrafi.
- Nowa animacja mapy z całym krajem, nowe zrzuty ekranu.
- Wachlarz: przy nieznanym imieniu lub nazwisku jest znak „?”, a nie ucięty napis.

## 1.1 (25.12.2026)

- **Szybsza strona przy dużej liczbie skanów.** Miniatury leżą teraz w folderze `miniatury`, a nie w środku `Drzewo.html`. Strona wczytuje tylko te, które właśnie pokazuje.
- **Szybsze budowanie.** `buduj.py` robi miniatury tylko z nowych i zmienionych plików.
- **Bezpieczniejsze budowanie.** Gdy brakuje skanu albo plik jest uszkodzony, skrypt staje i mówi, którego. Poprzednia strona zostaje bez zmian.
- Kronika nie skacze przy przewijaniu, bo miejsce na zdjęcia jest zarezerwowane od razu.
- Nowy opis, nowe zrzuty ekranu i ten rejestr zmian.

**Uwaga:** `Drzewo.html` działa teraz razem z folderem, w którym leży. Do wysłania komuś jednego pliku służy `Drzewo_bez_zyjacych.html`, który nadal ma miniatury w środku.

## 1.0 (25.12.2026)

- Pokrewieństwo liczone zawsze względem osoby w centrum.
- Standard dowodu (Genealogical Proof Standard) w instrukcji dla AI i zespół agentów.
- Nowa mapa z granicami od 1770 roku i trzema stylami, oznaczanie nowych osób.

## Wcześniej (23.12.2026)

- Grafitowy wygląd, rzeka pokoleń, gwiazdozbiór 3D, strona główna, kronika i mapa z suwakiem lat.
- Pierwsza wersja szablonu z przykładową rodziną Brzozowskich.

## Jak przejść na nowszą wersję

1. Zrób kopię całego folderu ze swoim drzewem.
2. Pobierz nową wersję i skopiuj z niej do swojego folderu `buduj.py` i `dawne_mapy.py`, foldery `silnik` i `.claude` oraz `INSTRUKCJA_DLA_AI.md`. Tabele, historie, skany i zdjęcia zostają Twoje.
3. Uruchom `python buduj.py`.
