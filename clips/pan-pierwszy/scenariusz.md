# „Pan pierwszy” – scenariusz

Scenariusz napisał Codex (Astra). W ujęciach mogą być drobne zmiany: obowiązuje `sceny.py`.

**Katalog:** `pan-pierwszy`
**Gatunek:** komedia pomyłek, niemal film burleskowy
**Pora:** godzina jedenasta, pogodny dzień
**Trudność:** ★☆☆

### Historia

Pędziwiatr chce przejechać wąskim przejazdem między dwiema budowlami. Z przeciwka nadjeżdża Muchomor i za każdym razem ustępuje mu dokładnie w tę samą stronę. Po kilku coraz bardziej absurdalnych próbach Pędziwiatr postanawia zaparkować bokiem i zupełnie znieruchomieć. Muchomor przejeżdża, odsłaniając za sobą jeszcze jednego, identycznego Muchomora.

**Zdanie widza:** „O nie, znowu będą sobie ustępować!”

### Obsada

| Obiekt | Rola |
|---|---|
| `muchomor` | przesadnie uprzejmy kierowca, dwie instancje |
| `miotlarz` | nieruchomy świadek z ruchomą czapką |
| `nosiciel` | drugi świadek, który próbuje zrozumieć sytuację |
| `plyta` | lewa krawędź przejazdu |
| `kubel` | prawa krawędź przejazdu |
| `krag` | charakterystyczny znak na końcu alei |

**Światy:** `aleja`, `sciana`.

### Ujęcia

| Nazwa | Takty | Świat | Obiekty | Zdarzenie, uderzenia i części | Kamera | Światło |
|---|---:|---|---|---|---|---|
| `aleja` | 5 | aleja | P, krag, plyta, kubel | P zbliża się do przewężenia. 1.1 wyjazd zza krawędzi Płyty, 2.1 wjazd na oś drogi, 3.1 przyspieszenie, 4.1 zwolnienie, 5.1 zatrzymanie przed przejazdem. | Niska, za pojazdem, spokojny najazd | Mleczne słońce, błękitna dal |
| `naprzeciw` | 5 | sciana | P, muchomor, plyta, kubel | Muchomor pojawia się z przeciwka. 1.1 kopuła wychodzi zza Kubła, 2.1–3.4 dojazd, 4.1 hamowanie, 5.1 wysunięcie `muchomor_skrzynka`. | Symetryczny plan ogólny pod kątem 3/4 | Krótkie, wyraźne cienie |
| `lewo` | 6 | sciana | P, muchomor | Obaj wybierają tę samą stronę. 1.1–2.4 równoległy zjazd ku lewej krawędzi obrazu, 3.1 stop, 4.1 niewielki przechył `muchomor_kopula`, 5.1–6.4 wspólny powrót na środek. | Wysoka, nieruchoma, droga pionowo w kadrze | Jasna posadzka |
| `prawo` | 6 | sciana | P, muchomor, miotlarz | Powtórka w drugą stronę. 1.1–2.4 obaj zjeżdżają w prawo, 3.1 hamują, 4.1–5.4 wykonują krótszą poprawkę, 6.1 `miotlarz_czapka` przechyla się pod tym samym kątem. | Identyczna jak poprzednio | Bez zmian |
| `taniec` | 7 | sciana | P, muchomor, nosiciel | Mijanka zamienia się w taniec. 1.1, 2.1, 3.1 trzy coraz krótsze uskoki, 4.1, 4.3, 5.1, 5.3 cztery szybkie poprawki, 6.1 obaj stają nos w nos, 7.1 `nosiciel_jezdziec` wychyla się nad nimi. | Z góry, stopniowe zacieśnianie | Ciepły bok na sylwetkach |
| `parking` | 7 | sciana | P, muchomor, plyta | P podejmuje decyzję. 1.1 cofa o pół długości, 2.1–4.4 skręca szerokim łukiem, 5.1 ustawia się równolegle do Płyty, 6.1 dosuwa się do niej, 7.1 staje. | Powrót do planu 3/4, P w centrum | Jasna obwódka pojazdu |
| `prosze` | 6 | sciana | P, muchomor, miotlarz, kubel | Muchomor wreszcie przejeżdża. 1.1 chowa `muchomor_skrzynka`, 2.1 rusza, 3.1–5.4 mija P, 6.1 `muchomor_kopula` wykonuje jeden grzeczny ukłon. Cztery `muchomor_kolo_0–3` obracają się podczas jazdy. | Nieruchoma, profil obu pojazdów | Jasny prześwit między nimi |
| `nastepny` | 6 | aleja | P, muchomor ×2, krag, plyta, kubel | Pierwszy Muchomor odsłania następnego. 1.1–2.4 wyjazd pierwszego, 3.1 ukazuje się druga kopuła, 4.1 wysuwa się `muchomor_skrzynka`, 5.1–6.4 kamera wraca za P, a Płyta zasłania drugiego kierowcę. | Łuk do kompozycji otwierającej | Powrót do mlecznego słońca |
| **Suma** | **48** | | | | | |

### Paleta

| Kolor | HEX | Zastosowanie |
|---|---|---|
| Wapienne mleko | `#E9DBB8` | droga |
| Morela | `#D89043` | korony drzew |
| Pomidorowa rdza | `#AD522E` | kopuła Muchomora |
| Turkus | `#468F91` | oczy i detale |
| Błękit powietrza | `#91BDCB` | dal |
| Ciemny brąz | `#49382F` | kontury |

### Trzy kluczowe kadry

1. **`lewo`, takt 3.** Widok z góry. Dwa pojazdy stoją dokładnie naprzeciw siebie przy jednej krawędzi. Druga połowa drogi jest demonstracyjnie pusta.
2. **`parking`, takt 7.** Pędziwiatr zaparkowany zupełnie bokiem. Przed Muchomorem otwiera się ogromna wolna przestrzeń.
3. **`nastepny`, takt 4.** Pierwsza pomarańczowa kopuła znika z kadru, a za nią pojawia się druga, identyczna.

### Pętla

Pierwsza klatka pokazuje Pędziwiatra zza Płyty, jeszcze przed odsłonięciem przejazdu. Ostatnie ujęcie kończy się w tej samej kompozycji. W trakcie zasłonięcia można podmienić instancje Muchomora oraz przywrócić początkową pozycję P.

### Ryzyka techniczne

| Ryzyko | Rozwiązanie |
|---|---|
| Nieczytelne kierunki podczas mijanki | W ujęciach 3–5 zachować tę samą stronę świata po lewej stronie ekranu. |
| Pojazdy wyglądają, jakby ślizgały się bokiem | Każdy uskok poprowadzić po płytkim łuku z obrotem całego pojazdu. |
| Różne rozmiary budowli utrudniają kompozycję | Ustawić Płytę i Kubeł jako nieruchome kulisy. Zostawić przejazd szeroki na około półtora pojazdu. |
| Powtórzenie żartu trwa za długo | Zmniejszać amplitudę kolejnych pomyłek i skracać odstępy między nimi. |

**Dlaczego pierwszy:** właściwie cały film opiera się na dwóch torach jazdy i trzech ustawieniach kamery.
