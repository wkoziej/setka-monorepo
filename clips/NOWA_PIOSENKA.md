# Nowa piosenka – instrukcja startowa

Ta instrukcja jest dla nowej sesji. Zaczynamy od czystej kartki.

## Zasady

- Nie zakładaj ślimaka, olbrzymów, gotowych światów, 3D ani 96 BPM. O tym decydują tekst i użytkownik.
- Robimy jeden film, a nie serię.
- Użytkownik wybiera pomysł i akceptuje klatki próbne. Przed tymi decyzjami nie buduj scen.
- Film ma wynikać z tekstu. Oddziel to, co tekst mówi, od tego, co dopisujesz.
- Full HD renderuj dopiero na prośbę użytkownika.

## Kolejność pracy

1. **Materiał.** Poproś o tekst, nagranie (może być robocze), jedno zdanie o źródle piosenki i listę rzeczy, których użytkownik nie chce zobaczyć. Wystarczy sam tekst, żeby zacząć.
2. **Analiza.** Napisz własną analizę. Zadaj Codexowi to samo pytanie bez swojej opinii. Porównaj wnioski, potem niech każda strona skrytykuje pomysły drugiej.
3. **Muzyka.** Z nagrania ustal tempo, budowę i miejsca wersów. Analizę dźwięku robi pakiet `beatrix`.
4. **Trzy pomysły.** Każdy ma jedno zdanie, jeden najważniejszy obraz, zakończenie i największą słabość. **Wybiera użytkownik.**
5. **Styl.** Technika, świat, postacie, kolor i światło. Wzorem mogą być obrazy od użytkownika.
6. **Klatki próbne.** 3–5 nieruchomych kadrów, zaczynając od finału. **Akceptuje użytkownik.**
7. **Szkic ruchu.** Cały film w prostych bryłach, zmontowany z nagraniem.
8. **Film.** Wersja próbna, ślepa recenzja Codexa, jedna runda poprawek.

## Czego nauczyły nas poprzednie filmy

- Cel bohatera ma być widoczny w pierwszych 10 sekundach, w szerokim kadrze.
- Regułę świata pokaż raz, w jednym ujęciu bez cięcia: przyczyna, potem skutek.
- Gest ma być czytelny jako sylwetka na miniaturze.
- W środku filmu musi wydarzyć się coś nowego. Trzecie powtórzenie tej samej próby nudzi.
- Puenta to jedna nowa informacja w jednym spokojnym kadrze. Zacznij projekt od niej.
- Światło może opowiadać: cień przed postacią, sylwetka, gasnące okno, wąski snop.
- Gdy zawodzi pomysł, kolejne poprawki ujęć nie pomagają. Wróć do scenariusza.
- Efekt (np. geometry nodes) musi coś opowiadać. Jeden dobry wystarczy.

## Technika

- Codex: `codex exec -m gpt-6.3-astra -s read-only --skip-git-repo-check --ephemeral --color never -C <katalog> -o odpowiedz.md - < pytanie.txt`
- Ślepa recenzja: Codex dostaje arkusze klatek z czasem, bez scenariusza.
- Karta graficzna ma 8 GB. Najwyżej dwa procesy Blendera naraz, razem z innymi sesjami.
- Narzędzia w `wytwornia/` (oś czasu, kamery, render z limitem czasu) są ogólne, ale zależą od biblioteki z filmów o ślimaku. Użyj ich tylko wtedy, gdy pasują do wybranego stylu.
- `wytwornia/test_rozklad.py` wymaga filmu od 100 do 120 s w każdym katalogu z `fabula.py`. Dla piosenki o innej długości ustal to z użytkownikiem.
- Commit i push: tylko własne pliki, zawsze ze ścieżkami. Inne sesje pracują na tej samej gałęzi i wspólnym indeksie. Zgoda na push bez pytania dotyczyła filmów o ślimaku, więc zapytaj o nią ponownie.
