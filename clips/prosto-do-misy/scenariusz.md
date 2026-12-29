# „Prosto do misy” – scenariusz

Scenariusz napisał Codex (Astra). W ujęciach mogą być drobne zmiany: obowiązuje `sceny.py`.

**Katalog:** `prosto-do-misy`
**Gatunek:** cyrk mechaniczny, absurd sportowy
**Pora:** granatowa godzina po zachodzie słońca
**Trudność:** ★★★

### Historia

Na końcu mokrej szosy Kocioł wystrzeliwuje okrągłe kamienie w kierunku wielkiej Misy, lecz każdy spada tuż przed jej brzegiem. Pędziwiatr chce pomóc trafić do celu, ale nawet najbardziej naprężona korba Kotła nie wystarcza do pokonania odległości. Postanawia ustawić swój wypukły kask dokładnie pod opadającym kamieniem. Kamień odbija się od kasku, wpada na górny pokład Misy, a zachwycony Kocioł przygotowuje następny, kilka razy większy.

**Zdanie widza:** „Trafił głową! Ale tego następnego chyba nie powinien próbować…”

### Obsada — 7 obiektów

| Obiekt | Rola |
|---|---|
| `kociol` | Nieudolna mechaniczna wyrzutnia |
| `misa` | Monumentalny cel |
| `kamienie` | Zapas pocisków i kolejne próby |
| `muchomor` | Wózek z zapasem kamieni |
| `nosiciel` | Sędzia zawodów |
| `petla` | Nieruchoma dekoracja areny |
| `zyrandol` | Wiszące tarcze ponad stanowiskiem sędziego |

### Inscenizacja

Kocioł stoi po lewej stronie szosy, Misa po prawej, kilkanaście metrów dalej. Pędziwiatr nadjeżdża wzdłuż drogi, w głąb kadru.

Sam lot kamienia odbywa się w jednej pionowej płaszczyźnie. Z bocznego ustawienia kamery otrzymujemy bardzo prosty układ graficzny.

```text
                                      ●
                                  .       .
                ●              .             .
             .     .        .                  .
          .           .  .                   ┌───────┐
       .                ○                    │ MISA  │
    KOCIOŁ          PĘDZIWIATR               └───┬───┘
  ───────────────────────────────────────────────┴────
```

Widok wzdłuż drogi daje mokra Szosa. Z przeciwnego kierunku za Misą widać ostatnie pomarańcze zachodu na Grzbiecie. Oba krajobrazy należą do jednego skrzyżowania na granicy dwóch krain.

Kamienie pochodzą z `kamienie.py`. Do rzutów wybieramy możliwie okrągłe egzemplarze z istniejących `kamienie_i`. Każdy lot jest osobną, zaplanowaną krzywą.

### Ujęcia

| Nazwa | Takty | Świat | Obiekty | Zdarzenie, uderzenia i części | Kamera | Światło |
|---|---:|---|---|---|---|---|
| `korba` | 5 | szosa | kociol, kamienie, muchomor | Odkrywamy wyrzutnię. 1–2 odjazd od nieruchomego środka pokrętła, 3.1 obrót `kociol_korba`, 4.1 załadowany kamień pojawia się ponad kominkiem, 5.1 `kociol_komin` odchyla się ku celowi. | Od makro do półprofilu Kotła | Granat i miedziana krawędź |
| `za_krotko` | 6 | grzbiet | kociol, kamienie, misa, nosiciel | Pierwszy nieudany strzał. 1.1 wyrzut, 2–3 wznoszenie, 4.1 szczyt paraboli, 5.1 kamień mija ostrogę poniżej brzegu, 6.1–6.4 spada przed podstawę Misy. | Nieruchomy szeroki profil całego toru | Pomarańczowa dal, ciemne sylwetki |
| `mocniej` | 6 | szosa | P, kociol, muchomor, kamienie | Kocioł przygotowuje najmocniejszą próbę. 1–2 P dojeżdża do stanowiska, 3.1–4.4 `kociol_pokretlo` wykonuje duży obrót, 5.1 `kociol_korba` dochodzi do skrajnej pozycji, 6.1 `kociol_komin` ustawia się wyżej. | Niska, P oraz korba w jednym planie | Stalowy błękit asfaltu |
| `prawie` | 6 | grzbiet | kociol, kamienie, misa, nosiciel, petla | Druga próba kończy się tuż pod krawędzią. 1.1 wyrzut, 2–3 wyższy łuk, 4.1 kamień zbliża się do obrzeża, 4.3 odbija się od zewnętrznej strony, 5.1–6.4 opada, a `nosiciel_reka_l` wykonuje szeroki gest niepowodzenia. | Dokładnie ten sam profil co w `za_krotko` | Jasny rant Misy na błękitnym niebie |
| `pod_lukiem` | 7 | szosa | P, misa, kamienie, kociol | P wybiera miejsce do odbicia. 1–2 rusza w stronę miejsca upadku, 3.1 zwalnia przy pierwszym kamieniu, 4–5 wykonuje łuk między dwoma śladami prób wyznaczonymi przez leżące kamienie, 6.1 dosuwa się pod tor lotu, 7.1 ustawia kask na środku obrazu. | Powolny najazd wzdłuż drogi, kończy półprofilem | Jasna obwódka kasku |
| `glowka` | 7 | grzbiet | P, kociol, kamienie, misa | P przedłuża lot kamienia. 1.1 wyrzut, 2–3 znana parabola, 4.1 opadanie nad kaskiem, **4.3 kontakt**, 4.4 krótki przechył całego `frame`, 5–6 drugi łuk, 7.1 kamień przekracza brzeg Misy. | Stały profil, kontakt w centrum, Misa po prawej | Ciemny kamień na jasnym pasie nieba |
| `w_srodku` | 5 | grzbiet | misa, kamienie, nosiciel, zyrandol | Kamień trafia do celu. 1.1–2.4 lądowanie na górnym pokładzie, 3.1 krótki podskok, 4.1 zatrzymanie między masztami, 5.1 obie `nosiciel_reka_l` i `nosiciel_reka_p` idą szeroko w górę. | Lekko z góry, środek Misy dobrze widoczny | Ostatni złoty pas na pokładzie |
| `wiekszy` | 6 | szosa | P, kociol, muchomor, kamienie | Kocioł nabiera zbyt wielkiej ochoty na zabawę. 1–2 Muchomor podjeżdża z obrotem `muchomor_kolo_0–3`, 3.1 zza jego kopuły wyłania się wielki kamień, 4.1 P cofa się o połowę długości, 5–6 kamera wjeżdża w środek pokrętła Kotła. | Z planu dwóch postaci do makro | Granat i miedź jak na początku |
| **Suma** | **48** | | | | | |

### Paleta

| Kolor | HEX | Zastosowanie |
|---|---|---|
| Nocny granat | `#172B46` | Niebo i woda |
| Mokra stal | `#496D80` | Szosa |
| Lodowy błękit | `#92C6D4` | Horyzont i kontury |
| Ciemna rdza | `#803E2A` | Kocioł i Misa |
| Szafran | `#E39D35` | Linie drogi i zachód |
| Jasny cynk | `#CED1C2` | Kask i krawędzie pokładów |

### Trzy kluczowe kadry

1. **`prawie`, 4.3.** Kamień dotyka zewnętrznego brzegu Misy. Do sukcesu brakuje dosłownie jego własnej średnicy.
2. **`glowka`, 4.3.** Idealny profil. Kamień spoczywa przez moment na najwyższym punkcie kasku. Po jednej stronie mały Kocioł, po drugiej ogromna Misa.
3. **`wiekszy`, 4.1.** Spod kolejnego kamienia niemal nie widać Muchomora. Pędziwiatr właśnie zaczyna się wycofywać.

### Ryzyka techniczne

| Ryzyko | Rozwiązanie |
|---|---|
| Misa ma pokłady, więc kamień nie może wpaść do pustego wnętrza | Sukces oznacza przekroczenie obrzeża i lądowanie na górnym pokładzie. Pokazać to z podwyższonej kamery. |
| Kocioł nie ma prawdziwego mechanizmu wyrzutni | Wystrzał zaczynać tuż za sylwetką kominka. Kamień wychodzi zza niego podczas krótkiego odchylenia `kociol_komin`. |
| Odbicie jest trudne do zsynchronizowania | Zbudować dwie parabole ze wspólnym punktem na kasku. Kontakt w lokalnej klatce 211 ujęcia `glowka`, licząc od 1. |
| Kamień po odbiciu osiąga niewiarygodną wysokość | Zmniejszyć Misę do około 0,65–0,75 rozmiaru katalogowego. Pierwszy łuk powinien mieć wyższy wierzchołek niż drugi, a kask zmieniać głównie kierunek lotu. |
| Kamienie giną na tle krajobrazu | Ustawić ich stałą skalę tak, by średnica zwykłego pocisku stanowiła około jednej czwartej wysokości P. Prowadzić lot na tle czystego nieba. |
| Puenta wymaga załadunku wielkiego głazu | Wielki głaz od początku spoczywa na Muchomorze. Wystarczy wspólne przesunięcie obu modeli po jednym torze. |

**Najważniejsze reżysersko:** pierwsze dwa rzuty fotografować z dokładnie tego samego miejsca. Przy trzecim widz powinien już wiedzieć, gdzie spadnie kamień, i dostrzec, że Pędziwiatr sam się tam ustawił.
