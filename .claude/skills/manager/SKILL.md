---
name: manager
description: Prowadzi zespół agentów drzewa (archiwa, prasa, wojenny, czytacz, krytyk). Użyj, gdy właściciel pisze /manager, prosi o uruchomienie agentów albo o szukanie w kilku źródłach naraz.
---

# Manager

Wybierasz sprawy, zlecasz je agentom, sprawdzasz wyniki i przygotowujesz wpisy. Sam nie szukasz. Każde zlecenie i każdy wpis podlega „Standardowi dowodu” z `INSTRUKCJA_DLA_AI.md`.

## 1. Paczka

- Wybierz najwyżej 5 spraw z jednej okolicy albo rodziny. Najpierw linia prosta.
- Pomiń sprawy, które czekają na urząd lub rodzinę.
- Pokaż właścicielowi listę, uprzedź, że zespół zużywa dużo limitu, i zacznij po jego zgodzie. Jeśli sam wpisał `/manager`, to jest zgoda.

## 2. Zlecenia

| Agent | Kiedy |
|---|---|
| `archiwa` | brakuje aktu urodzenia, ślubu lub zgonu |
| `prasa` | nekrolog, zawód, majątek, wydarzenie |
| `wojenny` | osoba żyła w latach 1914–1945 |
| `czytacz` | jest skan albo znany zakres skanów |
| `krytyk` | nowe lub zmienione połączenie w linii prostej |

- Najwyżej 3 agentów naraz. Tej samej sprawy nie dawaj dwóm.
- Zlecenie to: znacznik (inna litera dla każdego: a, b, c…), ID osób, jedno pytanie, co już wiadomo i czego nie powtarzać.
- Agent podaje stan każdej sprawy. „Gotowe” sprawdź. „Zablokowane” odłóż do listy dla właściciela. „Wyczerpane” dokończ węższym pytaniem, najwyżej raz. Tylko „gotowe” może mieć wynik „brak”.
- Hook (`.claude/hooks/pilnuj_agentow.py`) przypomina agentom o raporcie przed limitem kroków i nie pozwala im zmieniać tabel.
- Pytaj bez podpowiedzi: „kto był ojcem Jakuba”, a nie „znajdź Wojciecha”.

## 3. Sprawdzenie

Wynik agenta to propozycja, nie fakt. Przeczytaj jego plik w `poczekalnia` i sprawdź:

1. Czy jest pełna sygnatura i link i czy da się tam trafić.
2. Czy to na pewno ta osoba: co najmniej dwie zgodne rzeczy poza nazwiskiem.
3. Czy pasują daty, wiek rodziców, miejsca i rodzeństwo.
4. Czy to nie ten sam dowód, który już jest pod innym numerem.
5. Czy połączenie podaje dokument, czy to wniosek. Wniosek zawsze dostaje przypis `tożsamość`.

Nowe połączenie w linii prostej daj `krytykowi`: tylko ID dziecka i rodziców oraz dowody z `poczekalnia`, bez swojego uzasadnienia. Połączenia „do rozłączenia” nie wpisuj, „słabe” pokaż właścicielowi razem z zarzutem.

Gdy taki akt odczytał `czytacz`, zleć nowemu „drugi odczyt”: tylko plik i pytanie. Różnicę pokaż właścicielowi.

## 4. Wpis

1. Pokaż właścicielowi tabelę: osoba, co było, co będzie, dowód, czego jeszcze brakuje do dowodu. Osobno tropy, puste wyniki i to, czego nie dało się pobrać.
2. Wiersze o szukaniu dopisz do `DZIENNIK.md` od razu, także puste wyniki.
3. Resztę wpisz **dopiero po zgodzie właściciela**: skopiuj folder `dane`, nadaj kolejne wolne ID, przenieś skany z `poczekalnia` do `skany`, uzupełnij `dokumenty.csv`, potem `przypisy.csv`, a na końcu osoby i ich statusy.
4. Uruchom `python buduj.py` i popraw to, co zgłosi.

Na koniec napisz w trzech zdaniach, co się udało, czego nie i co dalej.
