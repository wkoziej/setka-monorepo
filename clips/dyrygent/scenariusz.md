# „Dyrygent” – scenariusz

Scenariusz napisał Codex (Astra). W ujęciach mogą być drobne zmiany: obowiązuje `sceny.py`.

## Krótka krytyka

Największy problem to wysokość lamp. Blaszak ma 36 m. Najwyższa nieruchoma kula wisi na wysokości 20,5 m. Zwykłe kołysanie nie zagrozi jego głowie.

Dlatego dwie zewnętrzne lampy wykonują na początku wyjątkowo szerokie zamachy. Blaszak pochyla się ku nim. Widz najpierw widzi niebezpieczeństwo, potem próbę jego opanowania.

Drugie ryzyko to nieczytelna puenta. Jeżeli Blaszak i lampy po prostu zatańczą razem, widz uzna to za wspólną zabawę. Dlatego wcześniej pokażę pierwszy mimowolny ruch głowy. W finale Blaszak świadomie przestanie dyrygować. Lampy ruszą pierwsze. On spróbuje się zatrzymać i przegra.

**Motyw przewodni filmu — na początku Blaszak odchyla się przed lampami. Na końcu odchyla się za nimi.**

# 1. Historia

1. Blaszak pochyla się ku świecącym lampom i dwukrotnie o włos unika uderzenia w głowę.
2. Dostrzega, że dwie mniejsze lampy przez chwilę kołyszą się zgodnie i bezpiecznie mijają.
3. Podejmuje ich rytm prawą dłonią, a potem podporządkowuje mu kolejne dwie lampy.
4. Zajęty dyrygowaniem zbyt późno zauważa powrót dwóch największych wahadeł i ledwo unika kolejnych uderzeń.
5. Rozdziela zadania między obie ręce i wreszcie synchronizuje wszystkie sześć lamp.
6. W czasie dyrygowania jego głowa zaczyna samodzielnie powtarzać ruch wahadeł.
7. Dumny Blaszak zatrzymuje cały zespół i opuszcza ręce.
8. Lampy podejmują rytm bez jego pozwolenia, a po krótkim oporze cały Blaszak zaczyna się im podporządkowywać.

# 2. Mapa sceny

## Układ świata

- `+X` — prawa strona obrazu w planie frontalnym.
- `+Y` — w głąb gaju.
- `+Z` — góra.
- Droga na `Z = 0`.
- Blaszak stoi za lampami. Patrzy w stronę `−Y`.
- Kamera pozostaje po stronie drogi, przed Blaszakiem.

Ślimak i ognik nie uczestniczą w tej historii. Ich ruch odciągałby uwagę od zależności między bohaterem a lampami.

## Blaszak

Skala modelu wynosi `36/7 = 5,142857`.

| Element | Pozycja XYZ [m] | Uwagi |
|---|---|---|
| `blaszak` | `(7.5, 43, 0)` | Stała pozycja przez cały film |
| Tułów, punkt obrotu | `(7.5, 43, 13.11)` | Wynika z modelu |
| Biodra, wysokość | `z = 15.17` | Pozycja wyprostowana |
| Kolana, wysokość | `z = 11.06` | Pozycja wyprostowana |
| Kostki, wysokość | `z = 1.85` | Stopy pozostają na ziemi |
| Środek głowy H | `(7.5, 43, 33)` | Orientacyjny cel kamery |
| Głowa pochylona HP | `(7.5, 35.5, 31.5)` | Orientacyjna pozycja zagrożenia |
| Głowa cofnięta HC | `(7.5, 44.5, 33)` | Pozycja po uniku |
| Pole gestów prawej dłoni | `(-4, 33, 22)` | Lewa strona kadru |
| Pole gestów lewej dłoni | `(19, 34, 22)` | Prawa strona kadru |

Koryguję początkowy obrót tułowia modelu o `+28°`, aby uzyskać frontalną pozycję neutralną.

Pozycje głowy i dłoni są celami inscenizacyjnymi. Dokładne środki tych części wymagają dopasowania na modelu. Dostarczony fragment nie zawiera ich punktów obrotu.

## Lampy

Zachowuję wszystkie pozycje spoczynkowe ze świata.

| ID | Kolor | Kula XYZ [m] | Przybliżone zawieszenie XYZ [m] | Funkcja |
|---|---|---|---|---|
| L0 | Bursztyn | `(-9,21,8.5)` | `(-9,21,31)` | Pierwsza para |
| L1 | Zieleń | `(8,21,20.5)` | `(8,21,32.5)` | Pierwsza para |
| L2 | Zieleń | `(-16,32,13.5)` | `(-16,32,39)` | Zagrożenie z lewej |
| L3 | Róża | `(-1,38,18)` | `(-1,38,39)` | Druga para |
| L4 | Bursztyn | `(15.5,27,14.5)` | `(15.5,27,35)` | Druga para |
| L5 | Bursztyn | `(22,31,14)` | `(22,31,32)` | Zagrożenie z prawej |

Zawieszenia oszacowałem z przebiegu konarów. W Blenderze obowiązują rzeczywiste początki obiektów `wahadlo`.

### Punkty zagrożenia

| Zdarzenie | Środek kuli XYZ [m] |
|---|---|
| L2 przy dodatnim wychyleniu 77° | `(8.85,32,33.26)` |
| L5 przy ujemnym wychyleniu 86° | `(4.04,31,30.74)` |

Obie kule wchodzą w przestrzeń przed pochyloną głową. Blaszak musi cofnąć tułów w głąb kadru.

Docelowy prześwit między szkłem a blachą wynosi **30–50 cm**. Trzeba go sprawdzić na właściwej geometrii.

## Rzut z góry

```text
                       +Y
                        ↑

 y=43                    BLASZAK
                        (7.5,43)

 y=38             L3

 y=32     L2  ────────────→
 y=31                  ←──────── L5

 y=27                       L4

 y=21          L0       L1

 y=0    ─────────── DROGA ───────────

           kamera L     kamera P
                  kamera F

                        −Y
```

## Strony kamery

| Strona | Zakres | Zastosowanie |
|---|---|---|
| F — frontalna | `x = −3…10` | Geografia, dyrygowanie, finał |
| L — lewa | `x = −30…−10` | Głębokość uniku, prawa dłoń |
| P — prawa | `x = 20…35` | Druga ręka, powrót zagrożenia |

Oś główna biegnie wzdłuż ruchu wahadeł, równolegle do X. Wszystkie kamery pozostają po stronie `−Y` względem bohatera. L2 zachowuje lewą stronę, L5 prawą.

# 3. Ostateczna lista ujęć

**48 taktów · 120 sekund · 2880 klatek · 19 ujęć**

Zapis `3.2` oznacza drugi puls trzeciego taktu.

- Jedno uderzenie trwa 15 klatek.
- Jeden takt trwa 60 klatek.
- Pierwsza klatka filmu ma numer 1.
- Ogniskowe zakładają sensor 36 mm i obraz 16:9.
- W kolumnie kamery zapisuję miejsce `K` oraz cel `C` w metrach.

## I. Dlaczego trzeba zaprowadzić porządek

| Nr | nazwa_ujecia | Takty | Akcja | Kamera |
|---:|---|---|---|---|
| 01 | `gaj_i_dwa_uniki` | 1–3 (3) | 1.1 Blaszak pochyla się ku światłu. 1.4 L2 przelatuje przed puszką. Gwałtowne cofnięcie. 2.3 Ostrożny powrót. 3.2 L5 nadlatuje z przeciwnej strony. Drugi unik. 3.4 Bezruch. | Plan totalny. F. K `(0,-62,15)` C `(3,28,19)`. 35 mm. Statyczna. Cały łuk, sześć lamp i sylwetka. **Dokładnie ten kadr wróci w finale.** |
| 02 | `co_tu_sie_dzieje` | 4–5 (2) | 4.1 Głowa wciąż cofnięta. 4.3 Obrót za L5. 5.1 Szybki zwrot za L2. 5.3 Głowa opada ku dwóm bliższym lampom. | Zbliżenie głowy. L. K `(-14,8,31)` C `(7.5,41,32)`. 85 mm. Bez ruchu. |
| 03 | `przypadkowa_para` | 6–7 (2) | 6.1 L0 i L1 poruszają się przeciwnie. 6.4 Obie zmieniają kierunek niemal jednocześnie. 7.2 Przez chwilę płyną zgodnie. 7.4 Znów się rozchodzą. | Plan dwóch lamp. F. K `(-3,-8,13)` C `(-1,21,15)`. 35 mm. Delikatny najazd o 2 m. |
| 04 | `mam_pomysl` | 8 (1) | 8.1 Głowa powtarza kierunek lamp. 8.2 Zatrzymanie. 8.3 Krótki zdecydowany skłon. 8.4 Prawa dłoń wchodzi od dołu w kadr. | Półzbliżenie. P. K `(22,9,29)` C `(5,40,29)`. 70 mm. Statyczna. |
| 05 | `pierwszy_gest` | 9–10 (2) | 9.1 Prawa ręka wznosi się. 9.3 Dłoń wyznacza skraj ruchu. 10.1 Zmienia kierunek. 10.2 L0 odpowiada. 10.4 L1 dołącza. Pozostałe cztery nadal kołyszą się osobno. | Plan ogólny. L. K `(-23,-24,14)` C `(0,29,18)`. 35 mm. Powolny najazd do `(-21,-21,14)`. |

**Po 25 sekundach** widz zna zagrożenie, przedmiot zainteresowania, decyzję i pierwszy skutek działania.

## II. Dyrygent nabiera pewności

| Nr | nazwa_ujecia | Takty | Akcja | Kamera |
|---:|---|---|---|---|
| 06 | `dwie_sluchaja` | 11–13 (3) | 11.1 Pierwszy wspólny skraj L0 i L1. 12.1 Obie przechodzą przez pion. 12.3 Dłoń zwiększa gest. 13.1 Lampy wspólnie zawracają. | Plan średni dwóch kul i dłoni za nimi. F. K `(0,-12,14)` C `(0,24,15)`. 40 mm. Statyczna. |
| 07 | `jeszcze_dwie` | 14–15 (2) | 14.1 Głowa śledzi zgodną parę. 14.3 Różowa L3 przecina jej rytm w głębi. 15.1 Blaszak obraca głowę ku L4. 15.3 Unosi drugą rękę. | Półzbliżenie z warstwami głębi. P. K `(32,6,24)` C `(8,35,25)`. 50 mm. Krótka panorama za głową. |
| 08 | `cztery_glosy` | 16–18 (3) | 16.1 Lewa ręka przejmuje L4. 16.3 Prawa wskazuje L3. 17.1 Cztery lampy zgodnie zawracają. 18.1 Przechodzą przez pion. Na obrzeżach L2 i L5 nadal żyją własnym rytmem. | Szeroki plan z dołu. F. K `(5,-12,3)` C `(4,31,19)`. 24 mm. Jazda w głąb do `(5,-8,4)`. |
| 09 | `za_plecami_gestu` | 19–20 (2) | 19.1 Blaszak pochyla się, skupiony na dłoniach. 19.3 L2 zaczyna niebezpieczny powrót. 20.1 Widać narastający zamach L5. 20.4 Głowa wreszcie obraca się ku L2. | Plan średni boczny. L. K `(-29,13,28)` C `(3,35,27)`. 45 mm. Bez ruchu. Kula rośnie na pierwszym planie. |

## III. Konkretna groźba

| Nr | nazwa_ujecia | Takty | Akcja | Kamera |
|---:|---|---|---|---|
| 10 | `miedzy_dwiema_kulami` | 21–22 (2) | 21.1 Głowa znajduje się na torze L2. 21.2 Gwałtowny unik w głąb. 21.4 Próba powrotu. 22.1 L5 zamyka drogę. 22.2 Drugi, krótszy unik. 22.4 Obie ręce nieruchomieją w różnych pozycjach. | Bliski plan zagrożenia. P. K `(27,12,32)` C `(7,35,32)`. 70 mm. Statyczna. Oba minięcia w jednym ujęciu. |
| 11 | `utracony_rytm` | 23–24 (2) | 23.1 Cztery podporządkowane lampy zaczynają się rozchodzić. 23.3 Blaszak pozostaje odchylony. 24.1 Patrzy na prawą dłoń. 24.3 Na lewą. 24.4 Rozstawia ręce szeroko. | Plan ogólny. F. K `(8,-29,19)` C `(4,30,18)`. 35 mm. Powolny odjazd o 3 m. |
| 12 | `prawa_bierze_zielona` | 25–27 (3) | 25.1 Prawa dłoń zatrzymuje się przed L2. 25.3 Lampie pozostaje jeszcze własny rozpęd. 26.1 Dłoń prowadzi ją przez pion. 27.1 L2 zawraca razem z pierwszą parą. | Plan średni. L. K `(-26,5,16)` C `(-9,32,17)`. 50 mm. Panorama razem z L2. |
| 13 | `lewa_bierze_bursztyn` | 28–30 (3) | 28.1 Blaszak utrzymuje prawą ręką pięć lamp. 28.3 Lewa dłoń przecina drogę L5. 29.1 Ostatnia lampa zawraca zgodnie z pozostałymi. 30.1 Wszystkie przechodzą przez pion. | Plan szeroki z prawej. P. K `(34,-10,12)` C `(6,30,18)`. 24 mm. Łuk do `(29,-14,13)`. |

## IV. Kto prowadzi

| Nr | nazwa_ujecia | Takty | Akcja | Kamera |
|---:|---|---|---|---|
| 14 | `glowa_powtarza` | 31–33 (3) | 31.1 Lampy osiągają lewy skraj. 31.3 Głowa wykonuje mały przechył w tę samą stronę. 32.1 Dłonie prowadzą dalej. 32.3 Głowa przechodzi przez pion. 33.3 Znów odpowiada lampom. | Zbliżenie głowy. F. K `(6,12,30)` C `(7.5,42,32)`. 85 mm. Bez ruchu. Na pierwszym planie przesuwają się zawieszenia lamp. **Zapowiedź puenty.** |
| 15 | `przylapany` | 34–36 (3) | 34.1 Głowa zaczyna kolejny przechył. 34.3 Blaszak gwałtownie ją prostuje. 35.1 Usztywnia tułów. 35.3 Rozbudowuje gest dłoni. 36.1 Sześć lamp odpowiada bezbłędnie. | Plan amerykański. L. K `(-19,-8,22)` C `(7,37,22)`. 35 mm. Łagodny najazd o 3 m. |
| 16 | `wielki_koncert` | 37–39 (3) | 37.1 Obie ręce szeroko wyznaczają skraj. 38.1 Wszystkie kule przechodzą przez pion. 39.1 Idealna wspólna zmiana kierunku. 39.3 Blaszak unosi głowę. | Plan totalny, niski. F. K `(-3,-23,2)` C `(4,30,20)`. 24 mm. Powolne podniesienie kamery do `z=7`. |
| 17 | `ostatni_znak` | 40–41 (2) | 40.1 Dłonie zmniejszają gest. 40.3 Wędrują ku środkowi. 41.1 Ostatnie niewielkie wychylenie lamp. 41.3 Obie dłonie obracają się stanowczo do wewnątrz. | Detal dłoni i rękawa. P. K `(23,8,23)` C `(8,34,22)`. 70 mm. Krótka panorama ku środkowi. |
| 18 | `triumf` | 42–44 (3) | 42.1 Lampy dochodzą do pionu. 42.2 Zatrzymują się. 42.4 Blaszak opuszcza ręce. 43.2 Prostuje tułów. 43.4 Unosi głowę. Cały takt 44 trwa w dumnym bezruchu. | Plan pełny. F. K `(7,-35,16)` C `(7,36,18)`. 35 mm. Statyczna. |
| 19 | `teraz_one` | 45–48 (4) | 45.1 Wszystkie lampy ruszają w prawo. Blaszak stoi. 45.3 Głowa nieznacznie ustępuje. 46.1 Lampy zawracają. 46.2 Blaszak próbuje się wyprostować. 46.3 Tułów podąża za nimi. 47.1 Dłonie zwisają bezwładnie. 48.1 Cały Blaszak osiąga lewy skraj razem z lampami. 48.3 Rozpoczyna następny powrót. Cięcie w ruchu. | **Identyczna kamera jak w 01.** K `(0,-62,15)` C `(3,28,19)`. 35 mm. Całkowity bezruch kamery. |

### Kontrola metrażu

| Część | Ujęcia | Takty | Sekundy |
|---|---|---:|---:|
| Motywacja | 01–05 | 10 | 25 |
| Rosnąca pewność | 06–09 | 10 | 25 |
| Zagrożenie i rozwiązanie | 10–13 | 10 | 25 |
| Odwrócenie ról | 14–19 | 18 | 45 |
| **Razem** | **19** | **48** | **120** |

Jedno ujęcie jednotaktowe. Jedno czterotaktowe. Pozostałe mają po dwa lub trzy takty.

# 4. Ścieżki ruchu

## Konwencje animacji

Wszystkie kąty podaję w stopniach względem pozycji neutralnej.

| Symbol | Znaczenie |
|---|---|
| `P` | Pochylenie do przodu, ku `−Y` |
| `R` | Przechylenie górnej części w stronę `+X` |
| `Y` | Obrót spojrzenia ku `+X` |
| `A` | Uniesienie ramienia od pozycji zwisającej |
| `B` | Odchylenie ramienia od środka sylwetki |
| `D` | Obrót dłoni w kierunku prowadzenia gestu |
| `W` | Kąt wahadła, dodatni ku `+X` |

Są to kierunki anatomiczne i sceniczne. Znaki lokalnych osi należy przeliczyć według orientacji konkretnego przegubu.

Numer klatki:

```text
klatka = 1 + (takt − 1) × 60 + (uderzenie − 1) × 15
```

Klucz `49.1` oznacza granicę filmu, klatkę 2881. Pozwala zachować ruch do ostatniej renderowanej klatki.

### Interpolacja

- Zamachy lamp — płynne łuki z łagodnymi skrajami.
- Przejście wahadła przez pion — największa prędkość.
- Uniki — szybkie przyspieszenie i krótkie hamowanie.
- Zatrzymania — powtórzenie tej samej wartości na końcu pauzy.
- Wszystkie wartości niewymienione między kluczami wynikają z interpolacji.
- Wszystkie nieużywane kanały pozostają w pozycji neutralnej.

## 4.1. Sześć wahadeł

Nazwy obiektów odpowiadają `swiat_gaj_lampa_<n>_wahadlo`.

Obracam całe wahadła wokół zawieszenia. Nie przesuwam samych kul.

### L0 — pierwszy bursztyn

```text
1.1 → −18°     3.1 → +22°     5.1 → −15°
6.1 →  +5°     6.4 → +13°     7.2 →  +7°
7.4 →  −2°     9.1 → −17°    10.1 →   0°
11.1 → +14°
```

Od `11.1` wspólny rytm.

### L1 — pierwsza zieleń

```text
1.1 → +24°     2.3 → −20°     4.2 → +19°
6.1 → +16°     6.4 → +17°     7.2 →  +9°
7.4 →  +5°     8.3 → −16°    10.1 →  −6°
11.1 → +14°
```

Od `11.1` wspólny rytm.

### L2 — duża zielona groźba

```text
1.1 → +38°     1.4 → +77°     3.1 →   0°
4.3 → −42°     6.1 →   0°     7.3 → +36°
9.1 →   0°    10.3 → −31°    12.1 →   0°
13.3 → +29°   15.1 →   0°    17.1 → −32°
18.2 → −16°   19.1 → −23°    19.3 → −28°
20.2 →   0°   21.2 → +77°    22.2 →   0°
23.2 → −32°   24.2 →   0°    25.1 → +23°
26.1 →   0°   27.1 → −14°
```

Od `27.1` wspólny rytm.

Drugi wysoki zamach ma być gwałtowniejszy od pierwszego. Widz dostaje mniej czasu na przewidzenie minięcia.

### L3 — róża

```text
1.1 → +11°     3.3 → −14°     5.3 → +13°
7.3 → −12°     9.3 → +10°    11.3 → −13°
13.3 → +12°   14.3 →   0°    15.2 → −11°
16.2 →   0°   17.1 → +14°
```

Od `17.1` wspólny rytm.

### L4 — drugi bursztyn

```text
1.1 → −24°     3.1 → +21°     5.1 → −19°
7.1 → +23°     9.1 → −20°    11.1 → +18°
13.1 → −16°   14.3 → +15°    15.3 →  −9°
16.1 →   0°   17.1 → +14°
```

Od `17.1` wspólny rytm.

### L5 — duża bursztynowa groźba

```text
1.1 → +32°     2.1 →   0°     3.2 → −86°
4.4 →   0°     6.1 → +38°     7.3 →   0°
9.1 → −34°    10.3 →   0°    12.1 → +29°
13.3 →   0°   15.1 → −27°    16.3 →   0°
18.1 → +22°   19.1 →  +8°    20.1 → +30°
21.1 →   0°   22.2 → −86°    23.2 →   0°
24.2 → +32°   25.3 →   0°    27.1 → −23°
28.1 →   0°   29.1 → +14°
```

Od `29.1` wspólny rytm.

### Wspólny rytm wszystkich przejętych lamp

Każda lampa rozpoczyna tę ścieżkę od wskazanego wcześniej taktu.

| Takt | W | Takt | W |
|---|---:|---|---:|
| 11.1 | +14° | 27.1 | −14° |
| 12.1 | 0° | 28.1 | 0° |
| 13.1 | −14° | 29.1 | +14° |
| 14.1 | 0° | 30.1 | 0° |
| 15.1 | +14° | 31.1 | −14° |
| 16.1 | 0° | 32.1 | 0° |
| 17.1 | +14° | 33.1 | +14° |
| 18.1 | 0° | 34.1 | 0° |
| 19.1 | −14° | 35.1 | −14° |
| 20.1 | 0° | 36.1 | 0° |
| 21.1 | +14° | 37.1 | +14° |
| 22.1 | 0° | 38.1 | 0° |
| 23.1 | −14° | 39.1 | −14° |
| 24.1 | 0° | 40.1 | 0° |
| 25.1 | +14° | 41.1 | +7° |
| 26.1 | 0° | 42.1 | 0° |

W takcie 15 potrzebna jest dodatkowa zmiana fazy przed przejęciem drugiej pary. Dla L0 i L1 dokładam `16.3 → +10°`. Dzięki temu w `17.1` spotykają się z L3 i L4.

### Chwilowa utrata synchronizacji

W ujęciu 11 zastępuję wspólne klucze czterech lamp następującymi wartościami.

| Lampa | 23.1 | 23.3 | 24.1 | 25.1 |
|---|---:|---:|---:|---:|
| L0 | −14° | −10° | 0° | +14° |
| L1 | −10° | −5° | +5° | +14° |
| L3 | −16° | −14° | −6° | +14° |
| L4 | −8° | 0° | +9° | +14° |

Różnica ma być widoczna w jednym spojrzeniu. Po odzyskaniu kontroli znika.

### Samodzielny finał lamp

Identyczny przebieg dla sześciu wahadeł.

```text
42.1 →   0°
42.2 →   0°
44.4 →   0°
45.1 →   0°
45.3 →  +8°
46.1 → +16°
47.1 →   0°
48.1 → −16°
49.1 →   0°
```

Pierwszy ruch w takcie 45 należy wyłącznie do lamp.

## 4.2. `blaszak_tulow`

Wartości w kolejności `(P, R)`.

```text
1.1  → ( 16,  0)
1.3  → ( 22,  0)
1.4  → ( −5, +3)
2.2  → ( −5, +3)
2.4  → ( 17,  0)
3.1  → ( 20,  0)
3.2  → ( −7, −4)
3.4  → ( −7, −4)
5.1  → (  0,  0)
6.1  → (  8,  0)
8.2  → (  8,  0)
8.4  → (  3,  0)
10.1 → (  5,  0)
13.1 → (  5,  0)
15.3 → (  8,  0)
17.1 → (  6,  0)
19.1 → ( 12,  0)
20.3 → ( 21,  0)
21.1 → ( 22,  0)
21.2 → ( −7, +4)
21.4 → ( 14,  0)
22.1 → ( 18,  0)
22.2 → ( −9, −5)
23.3 → ( −9, −5)
24.3 → (  0,  0)
25.1 → (  5,  0)
27.1 → (  3,  0)
29.1 → (  2,  0)
34.3 → (  0,  0)
39.3 → ( −3,  0)
42.2 → (  0,  0)
43.2 → ( −4,  0)
45.3 → ( −4,  0)
46.1 → ( −2, +3)
46.2 → (  0,  0)
46.3 → (  0, +7)
47.1 → (  0, +2)
47.3 → (  0, −5)
48.1 → (  0,−11)
49.1 → (  0,  0)
```

Przy unikach punkt obrotu pozostaje na tułowiu. Blaszak nie odjeżdża po ziemi.

## 4.3. `blaszak_glowa`

Wartości lokalne `(Y, P, R)`. Dochodzą do ruchu tułowia.

```text
1.1  → (−18, 12,  0)
1.3  → (−30,  3,  0)
1.4  → (−12, −8, +8)
2.3  → (+20,  5,  0)
3.1  → (+31,  0,  0)
3.2  → (+10,−10, −9)
3.4  → (+10,−10, −9)

4.1  → (+10,−10, −9)
4.3  → (+38,  3,  0)
5.1  → (−38,  3,  0)
5.3  → (−16, 28,  0)
6.1  → (−23, 30,  0)
7.2  → ( +4, 22,  0)
8.1  → (−12, 24,  0)
8.2  → (−12, 24,  0)
8.3  → (−12, 34,  0)
8.4  → (−12, 17,  0)

10.1 → (−18, 25,  0)
11.1 → ( +5, 20,  0)
13.1 → (−21, 24,  0)
14.3 → (−32, 15,  0)
15.1 → (+25, 19,  0)
16.3 → (−12, 15,  0)
17.1 → (  0, 20,  0)
19.1 → (  0, 29,  0)
20.3 → (  0, 29,  0)
20.4 → (−40,  0,  0)

21.2 → (−16,−12,+10)
21.4 → ( +8,  6,  0)
22.1 → (+36,  0,  0)
22.2 → (+12,−14,−11)
23.3 → (+12,−14,−11)
24.1 → (−30, 22,  0)
24.3 → (+30, 22,  0)
25.1 → (−33, 14,  0)
27.1 → (−12, 17,  0)
28.3 → (+34, 17,  0)
29.1 → (  0, 18,  0)

31.1 → (  0, 18,  0)
31.3 → (  0, 18, −6)
32.3 → (  0, 18,  0)
33.3 → (  0, 18, +6)
34.1 → (  0, 18, +4)
34.3 → (  0, 12,  0)
35.1 → (  0, 12,  0)
39.3 → (  0, −6,  0)
41.3 → (  0, 15,  0)
42.2 → (  0, 15,  0)
43.4 → (  0,−10,  0)
45.1 → (  0,−10,  0)
45.3 → (  0, −6, +5)
46.1 → (  0,  0, +8)
46.2 → (  0,  0,  0)
46.3 → (  0,  0, +5)
47.1 → (  0,  0,  0)
48.1 → (  0,  0, −7)
49.1 → (  0,  0,  0)
```

W ujęciu 14 głowa spóźnia się o dwa uderzenia. W finale traci to opóźnienie.

## 4.4. Ramiona

`blaszak_ramie_p` jest po lewej stronie frontalnego obrazu. `blaszak_ramie_l` po prawej.

Wartości `(A, B)`.

| Klucz | Prawe ramię | Lewe ramię |
|---|---|---|
| 1.1 | `(12,8)` | `(10,8)` |
| 1.4 | `(30,18)` | `(24,15)` |
| 2.4 | `(15,8)` | `(12,8)` |
| 3.2 | `(33,22)` | `(36,20)` |
| 5.1 | `(8,6)` | `(8,6)` |
| 8.3 | `(8,6)` | `(8,6)` |
| 8.4 | `(43,12)` | `(8,6)` |
| 9.1 | `(70,20)` | `(8,6)` |
| 9.3 | `(82,28)` | `(8,6)` |
| 10.1 | `(64,18)` | `(8,6)` |
| 11.1 | `(73,22)` | `(8,6)` |
| 13.1 | `(76,30)` | `(8,6)` |
| 15.1 | `(70,22)` | `(12,8)` |
| 15.3 | `(70,22)` | `(55,18)` |
| 16.1 | `(68,22)` | `(74,28)` |
| 17.1 | `(75,25)` | `(75,25)` |
| 19.1 | `(68,20)` | `(68,20)` |
| 21.1 | `(72,15)` | `(70,15)` |
| 21.2 | `(95,35)` | `(48,22)` |
| 21.4 | `(73,22)` | `(55,18)` |
| 22.2 | `(45,30)` | `(98,38)` |
| 23.3 | `(45,30)` | `(98,38)` |
| 24.4 | `(78,43)` | `(78,43)` |
| 25.1 | `(90,45)` | `(65,26)` |
| 26.1 | `(72,30)` | `(65,26)` |
| 27.1 | `(68,24)` | `(70,27)` |
| 28.3 | `(68,24)` | `(92,45)` |
| 29.1 | `(75,28)` | `(75,28)` |
| 34.3 | `(75,28)` | `(75,28)` |
| 35.3 | `(86,36)` | `(86,36)` |
| 37.1 | `(91,42)` | `(91,42)` |
| 39.1 | `(91,42)` | `(91,42)` |
| 40.1 | `(72,26)` | `(72,26)` |
| 41.1 | `(65,15)` | `(65,15)` |
| 41.3 | `(62,8)` | `(62,8)` |
| 42.2 | `(62,8)` | `(62,8)` |
| 42.4 | `(12,5)` | `(12,5)` |
| 43.2 | `(5,5)` | `(5,5)` |
| 46.2 | `(5,5)` | `(5,5)` |
| 47.1 | `(0,3)` | `(0,3)` |
| 49.1 | `(0,3)` | `(0,3)` |

### Rytmiczne prowadzenie ramion

Do powyższych pozycji dodaję niewielki ruch boczny podczas dyrygowania.

| Przedział | Prawe | Lewe |
|---|---:|---:|
| 11.1–15.2 | ±8° | 0° |
| 16.1–21.1 | ±8° | ±8° |
| 21.2–24.4 | 0° | 0° |
| 25.1–28.4 | ±10° | ±6° |
| 29.1–34.4 | ±9° | ±9° |
| 35.1–39.4 | ±15° | ±15° |
| 40.1–41.3 | ±5° | ±5° |
| Od 42.1 | 0° | 0° |

Oba ramiona prowadzą kule w tym samym kierunku świata. Gest wyprzedza odpowiedź lamp o jedno uderzenie.

## 4.5. Dłonie

`blaszak_dlon_p` i `blaszak_dlon_l`.

Dłonie są głównym narzędziem dyrygowania. Nie animuję palców.

| Klucz | Prawa D | Lewa D |
|---|---:|---:|
| 1.1 | 0° | 0° |
| 1.4 | +18° | −12° |
| 3.2 | −20° | +18° |
| 5.1 | 0° | 0° |
| 8.4 | −18° | 0° |
| 9.3 | +32° | 0° |
| 10.1 | −24° | 0° |
| 10.4 | +28° | 0° |
| 15.3 | +20° | −25° |
| 16.4 | +26° | +26° |
| 21.2 | +38° | −32° |
| 22.2 | −40° | +35° |
| 23.3 | −40° | +35° |
| 24.4 | −25° | +25° |
| 25.1 | +35° | +15° |
| 27.1 | −26° | −18° |
| 28.3 | +15° | +38° |
| 29.1 | +25° | +25° |
| 35.3 | −32° | −32° |
| 39.1 | −32° | −32° |
| 40.3 | +12° | +12° |
| 41.3 | +42° | −42° |
| 42.2 | +42° | −42° |
| 42.4 | 0° | 0° |
| 46.2 | 0° | 0° |
| 46.4 | −8° | −8° |
| 47.3 | +6° | +6° |
| 48.3 | +10° | +10° |
| 49.1 | +3° | +3° |

W regularnych cyklach między zapisanymi pozami obowiązują dodatkowe klucze.

```text
takt przed prawym skrajem, uderzenie 4 → +26°
takt przed przejściem przez pion, uderzenie 4 → 0°
takt przed lewym skrajem, uderzenie 4 → −26°
```

Od `35.3` amplituda wzrasta do `32°`.

W finale dłonie spóźniają się względem tułowia. Widz ma widzieć ciężar opuszczonych rąk.

## 4.6. `blaszak_rekaw` i `blaszak_linka`

Rękaw i linka podkreślają bezwładność. Nie otrzymują własnej inicjatywy.

Wartości oznaczają dodatkowe odchylenie boczne względem pozycji wynikającej z hierarchii modelu.

| Klucz | Rękaw | Linka |
|---|---:|---:|
| 1.1 | 0° | 0° |
| 1.4 | −5° | −12° |
| 2.1 | −8° | −24° |
| 2.3 | +3° | +10° |
| 3.2 | +6° | +15° |
| 3.3 | +9° | +27° |
| 4.2 | 0° | 0° |
| 8.4 | −4° | −12° |
| 9.2 | +4° | +18° |
| 10.2 | −3° | −15° |
| 21.2 | −8° | −22° |
| 21.3 | −10° | −34° |
| 22.2 | +9° | +25° |
| 22.3 | +12° | +36° |
| 23.3 | 0° | 0° |
| 24.4 | −6° | −20° |
| 25.3 | +3° | +12° |
| 41.3 | 0° | −15° |
| 42.2 | 0° | +8° |
| 42.4 | −5° | −18° |
| 43.2 | +2° | +8° |
| 43.4 | 0° | 0° |
| 45.3 | 0° | 0° |
| 46.3 | −5° | −15° |
| 47.2 | 0° | −5° |
| 48.2 | +6° | +19° |
| 49.1 | +2° | +7° |

Podczas regularnego dyrygowania rękaw powtarza około 15% wychylenia prawej dłoni. Linka powtarza 50% z opóźnieniem jednego uderzenia.

## 4.7. Nogi

Blaszak pozostaje na swoim miejscu. Nie wykonuje kroku.

Przyjmuję symetryczne, niewielkie ugięcia podczas uników. Dzięki temu stopy zachowują kontakt z drogą.

Wartości oznaczają obniżenie bioder w metrach świata.

| Klucz | Obie nogi — obniżenie |
|---|---:|
| 1.1 | 0.00 m |
| 1.4 | 0.65 m |
| 2.3 | 0.00 m |
| 3.2 | 0.85 m |
| 4.3 | 0.85 m |
| 5.3 | 0.00 m |
| 19.1 | 0.00 m |
| 21.2 | 1.10 m |
| 21.4 | 0.20 m |
| 22.2 | 1.40 m |
| 23.3 | 1.40 m |
| 24.4 | 0.00 m |
| 42.4 | 0.00 m |
| 46.2 | 0.20 m |
| 47.1 | 0.00 m |
| 48.1 | 0.35 m |
| 49.1 | 0.00 m |

Rozwiązanie dla obu stron `q = l, p`:

- `blaszak_biodro_q` — obrót uda wynikający z obniżenia.
- `blaszak_golen_q` — zgięcie kolana.
- `blaszak_kostka_q` — przeciwobrót utrzymujący płaską stopę.

Długości segmentów po przeskalowaniu wynoszą `4.114 m` i `9.206 m`.

Dla obniżenia `d` i pionowo ustawionej nogi można wyliczyć kąty w płaszczyźnie przód–tył.

```text
a = 4.114
b = 9.206
h = a + b − d

biodro = acos((a² + h² − b²) / (2ah))
kolano = −acos((h² − a² − b²) / (2ab))
kostka = −(biodro + kolano)
```

Przy zastosowaniu istniejącego solvera nóg należy utrzymać cele obu kostek w pozycji spoczynkowej świata. Obniżenie miednicy trzeba uwzględnić w translacji zespołu tułowia i bioder.

Maksymalne obniżenie wynosi 1,40 m, czyli 0,272 jednostki modelu. Mieści się w podanym zakresie 0,6.

## 4.8. Pozostałe elementy

| Element | Ścieżka |
|---|---|
| `swiat_gaj_ognik` | `1.1 → poza zastana`, `49.1 → poza zastana`. Bez dodatkowej animacji. |
| `blaszak` | Stałe X, Y i orientacja. Ewentualna kompensacja pionowa wyłącznie dla rozwiązania nóg. |
| Konary i roślinność | Nieruchome. |
| Ślimak | Nieobecny w kadrze. |

# 5. Trzy największe ryzyka

## 1. Lampy nie wyglądają na rzeczywiste zagrożenie

Wysokość głowy i położenie zawieszeń są tutaj krytyczne. Przy dużych kątach istnieje też ryzyko przecięcia konarów, tułowia lub drugiego wahadła.

**Test animatiku**

- Wykonać bryłowy podgląd taktów 1–3 oraz 19–23.
- Obejrzeć równocześnie rzut boczny, górny i kamerę filmową.
- Zmierzyć najmniejszy prześwit między kulą a głową.
- Sprawdzić cały odcinek zawieszenia, również w połowie zamachu.
- Na próbę wyłączyć unik Blaszaka. Kula powinna wtedy przeciąć jego głowę.

Jeżeli tor pozostaje niebezpieczny wyłącznie w projekcji kamery, skorygować pochylenie bohatera i płaszczyznę zamachu.

## 2. Widz nie rozpoznaje stopniowego przejmowania kontroli

Sześć ruchomych źródeł światła może stworzyć wizualny chaos. Szczególnie przy szerokim planie.

**Test animatiku**

Pokazać film bez dźwięku osobie nieznającej historii. Zatrzymać go trzykrotnie.

| Moment | Oczekiwana odpowiedź widza |
|---|---|
| 25 s | Blaszak chce uspokoić lampy, bo mogą go uderzyć. |
| 45 s | Cztery już go słuchają. Dwie nadal przeszkadzają. |
| 75 s | Wszystkie sześć wykonuje jego gesty. |

Jeżeli widz nie dostrzega kolejnych par, zwiększyć różnicę faz lamp nieprzejętych. Wzmocnić też wyprzedzenie gestu dłoni.

## 3. Finał wygląda jak dobrowolny taniec

To najważniejsze ryzyko dramaturgiczne.

**Test animatiku**

Porównać ujęcia 14, 18 i 19 bez pozostałej części filmu.

Muszą być czytelne cztery kolejne zdarzenia:

1. Blaszak mimowolnie powtarza ruch i sam się poprawia.
2. Blaszak kończy dyrygowanie.
3. Lampy podejmują ruch przy opuszczonych rękach.
4. Blaszak próbuje się zatrzymać i ulega.

Jeżeli widz odpowie, że bohater postanowił zatańczyć, wydłużyć opór w takcie 46 kosztem pierwszego przechyłu. Zachować nieruchomą kamerę i długość filmu.

**Ostatni obraz pozostawiłbym w ruchu.** Sześć szklanych wahadeł i jedno blaszane.
