# „Do widzenia” – scenariusz

Scenariusz napisał Codex (Astra). W ujęciach mogą być drobne zmiany: obowiązuje `sceny.py`.

# 13. Do widzenia

## Krótka krytyka

Największe ryzyko: widz uzna, że Ślimak wycofuje się, bo nie znalazł przejazdu. Dlatego wróci dokładnie tam, gdzie wcześniej spotkał spojrzenie Czaszki. Po pożegnaniu ponownie wjedzie do tej samej wnęki.

Drugie ryzyko to przypadkowa zbieżność ruchów. Już przy Bramie pokażemy, że Ślimak potrafi odpowiedzieć na cudze spojrzenie. Przy Czaszce powtórzy ten gest świadomie.

Groźbą będzie utrata kontaktu. Kamienny występ zasłoni oko. Kiedy Ślimak wróci, Czaszka będzie już patrzyła gdzie indziej.

**Bohaterem filmu jest Ślimak. Czaszka dostaje najdłuższą chwilę samotności.**

## 1. Historia

1. Ślimak pędzi przez znajomy las, a oko Bramy śledzi jego przejazd.
2. Ślimak ogląda się za Bramą i krótko pochyla głowę na pożegnanie.
3. Dostrzega ogromne oko Czaszki, które również prowadzi go wzrokiem.
4. Zanim zdąży odpowiedzieć, kamienna szczęka zasłania oko i Ślimak znika w ciemności.
5. Czaszka czeka, lecz droga pozostaje pusta, więc powoli przenosi spojrzenie na Bramę.
6. Ślimak zatrzymuje się we wnęce, ogląda za siebie i wycofuje na światło.
7. Odnajduje spojrzenie Czaszki i wykonuje ten sam ukłon, który wcześniej podarował Bramie.
8. Dopiero teraz odwraca głowę i spokojnie znika, a Czaszka patrzy za nim do końca.

## 2. Mapa sceny

Współrzędne w metrach. Kolejność `(x, y, z)`. Pozycje pojazdu oznaczają środek podstawy. Kąty obrotu modeli wokół Z liczę od ich fabrycznego ustawienia.

### Rozstawienie

| Element | Pozycja | Ustawienie |
|---|---|---|
| Ślimak na początku | (11,−66,0) | Przodem wzdłuż drogi ku +Y |
| Brama | (4,−22,0) | Skala 6,5. Przód ku −Y. Obrót Z około 7° |
| Oko Bramy B | (3,−31,32) | Przybliżony środek widocznego otworu |
| Czaszka | (−46,100,10) | Skala 10,76923. Przód ku −Y |
| Lewe oko L | (−65,8;63;82,8) | Główne oko filmu |
| Prawe oko P | (−29,3;63;82,8) | Ruch podporządkowany lewemu |
| Pierwszy kontakt A | (2,46,3) | Jasny zakręt |
| Miejsce pożegnania M | (7,59,5,5) | Ostatni odsłonięty fragment drogi |
| Próg cienia W | (8,72,8) | Koniec jasnych kamieni |
| Postój we wnęce D | (6,83,10) | Cały Ślimak w cieniu |
| Boczne obrzeże wnęki | (19,83,10) | Nieruchoma skała, około 12 × 22 × 27 m |
| Jasny kamień K | (11,59,5,5) | Istniejący kamień drogi. Znacznik powrotu |

Wartości dziesiętne w dalszych tabelach zapisuję kropką.

```text
                    +Y
                     ↑

       CZASZKA       │
       (−46,100)     │
            szczęka  D ▓ skała
                     W ▓
         L       P   │
                     M • K
                     A
                    /
                   /
              BRAMA
                  │
                  │
                START

 −X  ←──────────────────────────→ +X
                                    kamery
```

### Skala i prześwity

- **Czaszka** ma 153,8 × 112,6 × 140 m. Jej wysokość pozostaje zgodna z „Źrenicą”.
- **Brama** ma 70,6 × 35,4 × 71,7 m. Łuk z podanego obrysu osiąga około 11,5 m wysokości przy standardowej szerokości tunelu. Nad Ślimakiem zostaje około 3,5 m.
- Między obwiedniami Bramy i Czaszki wzdłuż Y pozostaje około 48 m.
- Przy Y = 83 zewnętrzna krawędź podstawy szczęki wypada orientacyjnie przy X = −1. Ślimak jedzie przy X = 6. Wnęka powstaje obok szczęki, między nią a skałą.
- Przyjmuję roboczą szerokość Ślimaka 6 m. Korytarz wymaga minimum 8 m prześwitu na całej wysokości pojazdu.
- Drzewa usuwam z obwiedni Bramy i Czaszki z zapasem 3 m. Zachowuję nagie pnie na obrzeżach kadru.
- Odsłonięte podstawy Bramy wymagają podparcia mchem lub skałą. Grzbiet jest za wąski dla jej pełnej szerokości.

**Światło.** Droga jest jasnokremowa. Wnęka prawie czarna. Na progu W cień przecina najpierw głowę, potem jeźdźca, na końcu tył pojazdu. Przy cofaniu kolejność się odwraca.

**Oś.** Kamery pozostają po stronie +X względem drogi. Jazda w prawo i w głąb. Cofanie w lewo i ku widzowi. Ujęcia spojrzeń biegną prawie wzdłuż linii M–L.

Położenie powierzchni oczu, szerokość pojazdu, rozmieszczenie drzew i faktyczny profil wnęki wymagają sprawdzenia na modelach. Podane fragmenty kodu nie określają ich dokładnie.

## 3. Ostateczna lista ujęć

**21 ujęć · 42 takty · 105 sekund · 2520 klatek**

Średnio 2 takty na ujęcie. Jeden takt ma 60 klatek. Uderzenie ma 15 klatek.

Zapis `8.3` oznacza takt 8, uderzenie 3. W kolumnie kamery podaję pozycję → cel. `S` oznacza aktualną pozycję Ślimaka podniesioną o 4 m. `H` oznacza środek jego głowy.

| Nr | nazwa_ujecia | Takty (ile) | Akcja | Kamera |
|---:|---|---|---|---|
| 1 | znajomy_las | 1–2 (2) | 1.1 Ślimak już jedzie. 1.3 wyłania się zza pnia. 2.2 przed nim otwiera się łuk. | (22,−87,9) → (4,−22,12), 35 mm. Krótki najazd 5 m. |
| 2 | oko_bramy | 3 (1) | 3.1 oko wychwytuje ruch. 3.3 obraca się gwałtownie w dół. | (17,−59,35) → B, 85 mm. Statyczna. |
| 3 | cala_droga | 4–5 (2) | 4.1 widać Bramę, Ślimaka, zakręt, Czaszkę i czarną wnękę. 4.3 Ślimak wpada pod łuk. 5.4 wypada na światło. | (89,−107,73) → (−18,30,44), 18 mm. Statyczna. |
| 4 | spojrzenie_wstecz | 6 (1) | 6.1 głowa Ślimaka obraca się za Bramą. 6.3 zatrzymuje się wysoko. | (20,−4,12) → H, 70 mm. Obrót za głową. |
| 5 | pierwszy_uklon | 7 (1) | 7.1 Ślimak pochyla głowę. 7.3 podnosi ją. W głębi pozostaje Brama. | (25,25,15) → (3,−13,17), 35 mm. Lekka panorama. |
| 6 | ktos_jeszcze_patrzy | 8–9 (2) | 8.1 głowa wraca do przodu. 8.3 nad drogą pojawia się lewe oko. 9.2 źrenica przesuwa się za Ślimakiem. | (31,−5,12) → (−34,64,43), 20 mm. Przechylenie w górę o 12°. |
| 7 | rozpoznanie | 10 (1) | 10.1 Ślimak podnosi głowę ku oku. 10.3 zaczyna pochylenie, ale na głowę pada cień szczęki. | (20,37,11) → H, 85 mm. Krótkie prowadzenie. |
| 8 | ostatni_jasny_kamien | 11–12 (2) | 11.1 Ślimak mija K. 11.3 ogląda się ku górze. 12.2 brzeg szczęki zaczyna przecinać linię spojrzenia. | (32,35,13) → (−20,67,34), 24 mm. Jazda do (30,46,13). |
| 9 | odciete_oko | 13 (1) | 13.1 źrenica jeszcze widoczna ponad kamieniem. 13.3 znika za jego krawędzią. Głowa zamiera. | (13,61,9) → L, 70 mm. Przejazd do (12,70,10). Perspektywa Ślimaka. |
| 10 | polkniety | 14–15 (2) | 14.1 głowa ginie w czerni. 14.3 znika jeździec. 15.1 znika tył. Przez trzy uderzenia droga świeci pustką. | (34,52,16) → (7,76,13), 50 mm. Statyczna. |
| 11 | urwany_ruch | 16 (1) | 16.1 źrenica dochodzi do końca widocznej drogi. 16.2 zatrzymuje się nagle. | (−25,22,82) → L, 100 mm. Statyczna. |
| 12 | czekanie | 17–19 (3) | 17.1 wielka nieruchoma twarz nad pustą drogą. 18.2 źrenica szuka odrobinę niżej. 19.3 wraca do progu. | (65,−14,46) → (−28,72,48), 35 mm. Bardzo wolny najazd 4 m. |
| 13 | nikogo | 20–21 (2) | 20.1 jasny kamień K, za nim czarna wnęka. 21.2 nadal nic. Widz ma czas poszukać Ślimaka. | (26,35,18) → (8,67,9), 70 mm. Statyczna. |
| 14 | odpuszcza | 22–24 (3) | 22.1 źrenica odrywa się od progu. 23.1 przyspiesza ku Bramie. 24.2 zatrzymuje się na niej. | (−9,−8,91) → L, 85 mm. Powolna panorama o 6° za źrenicą. |
| 15 | decyzja_w_cieniu | 25–26 (2) | 25.1 we wnęce zarys zatrzymanego Ślimaka. 25.3 głowa obraca się ku jasnemu wyjściu. 26.1 widzimy w nim K. 26.3 głowa sztywnieje. 26.4 pojazd rusza tyłem. | (11,90,15) → (7,70,9), 35 mm. Z ciemności ku światłu. |
| 16 | wraca | 27–28 (2) | 27.1 z czerni wysuwa się tył. 27.3 jeździec wraca na światło. 28.3 widać cały pojazd. Głowa nadal skręcona. | (32,48,13) → (7,72,12), 70 mm. Cofnięcie kamery o 3 m. |
| 17 | za_pozno | 29–30 (2) | 29.1 Ślimak hamuje przy K. 29.3 podnosi głowę. 30.1 widać, że źrenica jest zwrócona ku Bramie. Ślimak czeka. | (39,24,16) → (−25,64,43), 20 mm. Statyczna. |
| 18 | znalazla_go | 31–33 (3) | 31.1 źrenica rusza z powrotem. 31.3 przyspiesza. 32.2 trafia na Ślimaka. 32.3 drobna korekta. Do końca 33 trwa kontakt. | (−12,17,68) → L, 100 mm. Delikatny najazd 2 m. |
| 19 | do_widzenia | 34–35 (2) | 34.1 Ślimak unosi głowę jeszcze odrobinę. 34.3 wykonuje wyraźny ukłon. 35.1 pozostaje pochylony. 35.3 znów patrzy w górę. | (24,46,12) → H, 70 mm. Statyczna. |
| 20 | odpowiedz | 36–38 (3) | 36.1 źrenica opuszcza się za ukłonem. 36.4 wraca. 37.2 Ślimak odwraca głowę ku wnęce. 38.1 rusza bez pośpiechu. | (49,10,26) → (−27,67,43), 24 mm. Powolna panorama ku drodze. |
| 21 | ostatnie_spojrzenie | 39–42 (4) | 39.1 Ślimak jest maleńki pod Czaszką. 40.2 wjeżdża w cień. 41.1 znika całkowicie. Źrenica zostaje przy wejściu. Do 42.4 nic się nie porusza. Cięcie do czerni. | (86,−48,61) → (−30,71,58), 24 mm. Absolutny bezruch. |

**Pierwsze 25 sekund:** przejazd, odpowiedź Bramie, drugie spojrzenie i początek przeszkody. Widz zna już gest pożegnania.

**Triumf:** od 32.3 do końca 33. Ślimak odzyskał spojrzenie. Dopiero potem wykonuje ukłon.

## 4. Ścieżki ruchu

Położenie Ślimaka interpolować po `road(y)`. Wartości X i Z poniżej są zaokrąglonymi punktami kontrolnymi. Przód pojazdu pozostaje zgodny ze styczną drogi ku +Y również podczas cofania.

### Ślimak — cały pojazd

| Klucz | (x, y, z) | Ruch |
|---|---|---|
| 1.1 | (11,−66,0) | Już w ruchu |
| 3.1 | (9,−43,0) | Przyspieszenie |
| 4.3 | (4,−27,0) | Wjazd pod łuk |
| 5.4 | (2,−12,0) | Wyjazd |
| 7.1 | (0,3,0) | Utrzymanie tempa |
| 9.1 | (−3,26,0.6) | Zakręt |
| 10.1 | (0,39,2) | Początek zwalniania |
| 11.1 | (5,54,4.5) | Dojazd do K |
| 11.3 | (7,59,5.5) | Pierwsze minięcie M |
| 13.3 | (8,68,7) | Utrata widoku oka |
| 14.1 | (8,72,8) | Próg cienia |
| 15.2 | (6,81,9.5) | Hamowanie |
| 15.4–26.3 | (5,83,10) | Pełny postój |
| 26.4 | (5,82.5,10) | Początek cofania |
| 27.3 | (7,76,8.5) | Tyłem na światło |
| 28.3 | (9,65,6.7) | Hamowanie |
| 29.1–37.4 | (7,59,5.5) | Postój przy K |
| 38.1 | (7,59.5,5.6) | Łagodny start |
| 39.1 | (9,64,6.5) | Spokojna jazda |
| 40.2 | (8,72,8) | Powrót do cienia |
| 41.2–42.4 | (5,83,10) | Koniec ruchu |

Pierwszy przejazd energiczny. Cofanie zdecydowane. Ostatni przejazd prawie dwukrotnie spokojniejszy. Bez kołysania jeźdźca.

### Ślimak — głowa

Zapis `(bok, góra)` w stopniach. Zero oznacza kierunek jazdy. Dodatni bok oznacza obrót ku −X względem lokalnego przodu.

| Klucz | Kąty | Znaczenie |
|---|---|---|
| 1.1–5.4 | (0,0) | Jazda |
| 6.1 → 6.3 | (0,0) → (148,37) | Spojrzenie za Bramą |
| 7.1 → 7.2 → 7.4 | (148,37) → (148,12) → (148,37) | Pierwszy ukłon |
| 8.2 | (0,4) | Powrót do drogi |
| 9.2 → 10.1 | (35,18) → (75,40) | Dostrzega Czaszkę |
| 10.3 → 11.3 | (78,32) → (90,40) | Przerwany ukłon |
| 12.3 → 13.3 | (94,40) → (105,40) | Próbuje utrzymać kontakt |
| 14.1 → 15.4 | (45,14) → (0,0) | Patrzy w ciemność |
| 25.3 → 26.1 | (0,0) → (145,−8) | Szuka wyjścia |
| 26.3–28.1 | (145,−8) | Decyzja i cofanie |
| 28.3 → 29.3 | (125,12) → (90,40) | Szuka oka |
| 30.1–33.4 | (90,37) | Czeka |
| 34.1 | (90,40) | Rozpoznanie |
| 34.3 → 35.1 | (90,15) | Pełny ukłon |
| 35.3–37.1 | (90,40) | Ostatnie spojrzenie |
| 37.2 → 37.4 | (90,40) → (0,0) | Koniec pożegnania |

Ukłony mają tę samą amplitudę 25°. Drugi trwa dłużej. Maksymalne uniesienie głowy wynosi 40°. Przy Czaszce kierunek sugeruje kontakt, choć geometryczny kąt do środka oka jest nieco większy.

### Brama — `brama_oko`

Obrót względem pozycji spoczynkowej. Wartości robocze do dopasowania do osi przegubu.

- 1.1 → `(0°,−8°)`.
- 3.1 → `(8°,−22°)`.
- 3.3 → `(7°,−38°)`.
- 4.3 → `(0°,−55°)`.
- 5.4 → `(−8°,−65°)`.
- 7.4 → zatrzymanie.
- 9.1 → powolny powrót do `(0°,−8°)`.

Jeżeli oko jest płaskim ornamentem obracanym tylko wokół własnej osi, kierunek spojrzenia musi wyznaczać widoczny koniec sprężyny. Wtedy powyższe kierunki należy odwzorować obrotem ornamentu w jego płaszczyźnie.

### Czaszka — `czaszka_zrenica_l`, `czaszka_zrenica_p`

Obie źrenice prowadzić na wspólny cel. Każda obraca się wokół własnego punktu położonego 12,38 m za przodem oka. Gałki pozostają nieruchome.

| Klucz | Cel spojrzenia |
|---|---|
| 1.1–7.4 | B |
| 8.3 | S |
| 9.2–14.4 | Śledzenie S |
| 15.1–18.1 | W + (0,0,4) |
| 18.2 | W |
| 19.3–21.4 | W + (0,0,4) |
| 22.1 → 24.2 | Przeniesienie z W na B |
| 24.2–30.4 | B |
| 31.1 → 32.2 | Szybki powrót z B na H |
| 32.3 | Korekta na H |
| 33.1–35.4 | M + (0,0,7) |
| 36.1 → 36.2 | M + (0,0,1) |
| 36.4 | M + (0,0,7) |
| 38.1–41.1 | Śledzenie S |
| 41.1–42.4 | W + (0,0,4) |

Ruch źrenic ograniczyć do widocznego pola opraw. Zachować różnicę kierunków Brama–wnęka. Bez wychodzenia źrenicy poza oko.

**Pozostałe części:** `brama_piszczalki`, `brama_beben`, obie gałki Bramy, `czaszka_galezie`, `czaszka_oko_l` i `czaszka_oko_p` pozostają nieruchome.

## 5. Trzy największe ryzyka

| Ryzyko | Próba na animatiku | Kryterium zaliczenia |
|---|---|---|
| **Cofanie wygląda jak rezygnacja z podróży.** | Pokazać film bez tytułu i dźwięku. Zapytać, po co Ślimak wrócił i dlaczego ponownie wjechał w ciemność. | Widz sam mówi o pożegnaniu. Rozpoznaje gest wykonany wcześniej przy Bramie. |
| **Nie widać, dokąd patrzy Czaszka.** | Zestawić klatki 16.2, 24.2 i 32.3. Potem pokazać ujęcia 17–20 bez reszty filmu. | Widz odróżnia spojrzenie ku Bramie od spojrzenia ku Ślimakowi. Wskazuje moment odzyskania kontaktu. |
| **Skala i geometria niszczą inscenizację.** | W szarym podglądzie sprawdzić pełną obwiednię Ślimaka pod łukiem, linię H–L w taktach 11–14, prześwit wnęki, kamery oraz mgłę. | Ślimak przejeżdża bez kolizji. Oko znika za kamieniem. Wnęka mieści cały pojazd. W ujęciach 3 i 21 Czaszka zachowuje monumentalną skalę. |

**Ostatnia decyzja reżyserska:** po zniknięciu Ślimaka Czaszka już nie odwraca wzroku. Wcześniej czekała, bo nie wiedziała, co się stało. Teraz wie, że się pożegnali.
