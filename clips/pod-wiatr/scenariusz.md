# „Pod wiatr” – scenariusz

Scenariusz napisał Codex (Astra). W ujęciach mogą być drobne zmiany: obowiązuje `sceny.py`.

## Pomiary i zmiany względem listy

- Pojazd ślimaka ma 10 m długości, 4,2 m szerokości i 8,2 m wysokości. Lista zakładała 5 m szerokości.
- Obrys Płyty: x od 11,1 do 26,9, y od 36,3 do 51,0. Przy y = 37 prawy krawężnik jest przy x = 12,2.
- Krawężniki przy y = 10: x = −7,2 i x = 9,3.
- Punkt F: (−4,2; 10) zamiast (−1; 10).
- W takcie 3.1 ślimak jest w (−2,2; −18), żeby ślad był pusty.
- Kamery są inne niż w liście. Ujęcie `ekspres_powrotny` prowadzi ślimaka panoramą.

# 8. Pod wiatr

## Krótka krytyka

Największe ryzyko to wrażenie, że ślimak ma zepsuty napęd. Pył musi uderzyć w niego chwilę przed każdym cofnięciem.

Drugie ryzyko to niewidoczna osłona Płyty. W jednym kadrze pokażę dwa rodzaje ruchu pyłu. Na drodze długie, poziome smugi. Przy skale drobiny unoszące się niemal pionowo.

Trzecie ryzyko to słaba puenta. Sam powrót nie wystarczy. Na początku pokażę charakterystyczny ślad ślimaka w czerwonym pyle. Na końcu pojazd idealnie w niego trafi.

**Pomysł reżyserski:** ślimak naprawdę rozwiązuje problem. Popełnia tylko jeden błąd. Uznaje, że rozpęd wystarczy również poza osłoną.

## 1. Historia

1. Ślimak rusza w stronę trąby i zostawia w czerwonym pyle wyraźny ślad.
2. Podmuch zatrzymuje go i spycha niemal do miejsca startu.
3. Ślimak zauważa, że przy Płycie pył unosi się spokojnie.
4. Skręca ku skale i po raz pierwszy przejeżdża przez silny podmuch bez cofnięcia.
5. Kolejny podmuch wdziera się w spokojny pas i spycha go niebezpiecznie blisko krawężnika.
6. Ślimak odzyskuje osłonę i rozpędza się, żeby przebić się przez wiatr za końcem skały.
7. Wypada zza Płyty, przejeżdża jeszcze kilkanaście metrów i triumfalnie podnosi głowę.
8. Potężny podmuch odsyła go przez całą drogę dokładnie we własny ślad.

## 2. Mapa sceny

Wszystkie współrzędne w metrach. Pozycja ślimaka oznacza środek pojazdu na poziomie drogi.

- **+Y** — kierunek podróży.
- **+X** — prawa strona drogi, strona Płyty.
- **–X** — strona kamery.
- Wiatr wieje od trąby, ku **–Y i –X**.
- Na bocznych planach ślimak jedzie w lewo. Wraca w prawo.

### Rozmieszczenie

| Element | XYZ | Funkcja |
|---|---|---|
| A — start | (−3, −30, 0) | Miejsce finału |
| B — pierwsza porażka | (−1.5, −15, 0) | Granica pierwszej próby |
| C — po cofnięciu | (−2.6, −26, 0) | Obserwacja pyłu |
| D — wejście w osłonę | (1.5, −17, 0) | Zmiana toru |
| E — bezpieczny pas | (3, 0, 0) | Pierwszy sukces |
| F — zagrożenie | (−1, 10, 0) | Zepchnięcie ku lewej stronie |
| G — odzyskanie osłony | (5, 18, 0) | Początek sprintu |
| H — koniec osłony | (7, 37, 0) | Granica spokojnego pyłu |
| I — triumf | (7, 54, 0) | Najdalszy punkt jazdy |
| J — cel widoczny w oddali | (18, 95, 0) | Dalszy odcinek szosy |
| Płyta | (19, 44, 0) | Skala 1, obrót korzenia 0° |
| Trąba | (84, 190, 0) | Źródło podmuchów |
| Czerwony osad | (−3, −30, 0.02) | Pole pyłu długości 14 m |
| Jasny kamień startowy | (−7, −32, 0.25) | Punkt rozpoznawczy finału |
| Spokojny pył | (3, 0, 1.5) | Cel spojrzenia |
| Smugi na jezdni | (−3, 0, 1.5) | Widoczna różnica |
| Jęzor podmuchu | (1, 10, 2) | Zagrożenie w środku |
| Fala finałowa | (12, 72, 4) | Nadciągający przeciwnik |

### Rzut z góry

```text
                     +Y ↑

                               TRĄBA
                                 ↙
                         J
                         │
                      I  │
                         │    ┌────────┐
                         │    │ PŁYTA  │
                      H  │    └────────┘
                        ╱      ↙
                      G ░
                 F ←   ░
                    │ ░
                    │ E
                    │░
                  B D
                   ╱
                 C
                 A  ● ślad

  KAMERY                              +X →
```

`░` oznacza pas spokojnego powietrza.

**Osłona.** To smuga zawietrzna biegnąca ukośnie od skały. Jej widoczną granicę wyznacza ruch pyłu. Przyjmuję szerokość spokojnego pasa około 7 m. Lokalnie zwęża się do 4 m.

**Gabaryty.** Płyta ma 15,81 × 14,71 × 16,23 m. Przy założeniu centralnego początku modelu jej obrys zajmuje X = 11,1–26,9 i Y = 36,6–51,4. Najbliższy tor środka ślimaka ma X = 7. Pozostaje około 4,1 m do obrysu skały.

Szerokości ślimaka, jezdni i położenia drzew nie podano. Do blokowania przyjmuję szerokość pojazdu 5 m. Zostaje około 1,6 m luzu przy skale. Wymaga to sprawdzenia na rzeczywistych bryłach. W filmie nie występuje drugi olbrzym.

**Oś.** Wszystkie kamery pozostają po zachodniej stronie toru jazdy. Plany wzdłuż drogi są lekko przesunięte ku −X. W szerokich planach Płyty kamera widzi jej wierzch.

## 3. Ostateczna lista ujęć

**20 ujęć · 41 taktów · 102,5 s · 2460 klatek**

Średnio 2,05 taktu na ujęcie. Żadne nie przekracza trzech taktów.

Zapis `7.3` oznacza trzecią ćwierćnutę siódmego taktu. Jeden takt to 60 klatek. Jedno uderzenie to 15 klatek.

Kamera podana jako `pozycja → cel / ogniskowa`. Współrzędne początkowe. Ogniskowe dla sensora 36 mm.

| Nr | nazwa_ujecia | Takty (liczba) | Akcja | Kamera |
|---:|---|---|---|---|
| 1 | `ruszamy` | 1–2 (2) | 1.1 Ślimak stoi na czerwonym osadzie. 1.3 Podnosi głowę ku drodze. 2.1 Rusza zdecydowanie. 2.4 Odsłania ślad. | (−18,−42,8) → (−3,−30,4) / 35 mm. Krótka panorama za pojazdem. |
| 2 | `wlasny_slad` | 3 (1) | 3.1 Pusty odcisk w czerwonym pyle. Obok jasny kamień. 3.3 Pierwsze smugi przelatują nad śladem. | (−10,−35,12) → (−3,−30,0) / 35 mm. Nieruchoma. |
| 3 | `droga_do_traby` | 4–6 (3) | 4.1 Cała droga, ślimak, Płyta i lej. 4.3 Ślimak jedzie w głąb. 5.2 Od trąby nadciąga front pyłu. 6.1 Uderza. 6.3 Ślimak staje w B. | (−31,−66,35) → (11,40,13) / 20 mm. Powolny najazd 5 m. |
| 4 | `odrzut` | 7–8 (2) | 7.1 Głowa pochyla się przeciw wiatrowi. 7.3 Pojazd rusza tyłem. 8.2 Hamuje w C. 8.4 Głowa obraca się ku Płycie. | (−20,−11,6) → (−1.5,−15,4) / 50 mm. Panorama za cofnięciem. |
| 5 | `dwa_powietrza` | 9–10 (2) | 9.1 Na jezdni pył pędzi poziomo. Obok drobiny płyną pionowo. 9.3 Mocniejsza fala odsłania wyraźną granicę. 10.2 Przy skale nadal spokój. | (−12,−22,12) → (1,2,2) / 50 mm. Lekki odjazd, odsłania początek pasa. |
| 6 | `decyzja` | 11 (1) | 11.1 Głowa wraca na wprost. 11.2 Krótkie zatrzymanie. 11.3 Obrót w prawo i zdecydowane pochylenie. 11.4 Skręca cały pojazd. | (−12,−17,7) → (−2,−23,5) / 70 mm. Statyczna. |
| 7 | `przeciecie_wiatru` | 12–13 (2) | 12.1 Ślimak jedzie ukośnie w głąb. 12.4 Smugi przesuwają się po jego przodzie. 13.2 Wjeżdża w D. 13.4 Pył przestaje go smagać. | (−25,−42,17) → (0,−18,3) / 35 mm. Panorama po skosie. |
| 8 | `pierwszy_test` | 14–15 (2) | 14.1 Nadciąga kolejny podmuch. 14.3 Głowa odruchowo opada. 15.1 Fala mija ślimaka bokiem. 15.3 Pojazd jedzie dalej. | (−14,−3,5) → (2,−11,4) / 50 mm. Jazda równoległa 6 m. |
| 9 | `za_zaslona` | 16–18 (3) | 16.1 Ślimak przyspiesza. 16.4 Mija E. 17.2 Podnosi głowę. 18.1 Widać, że spokojny pas przed nim gwałtownie się zwęża. | (−33,−17,26) → (5,15,4) / 24 mm. Wzniesienie o 5 m. |
| 10 | `wyłom` | 19 (1) | 19.1 Poziomy jęzor pyłu przecina pionowe drobiny. 19.3 Uderza w bok pojazdu. | (−16,16,5) → (3,8,3) / 70 mm. Bez ruchu. |
| 11 | `ku_krawedzi` | 20–21 (2) | 20.1 Ślimak zsuwa się w lewo. 20.4 Głowa obraca się ku jasnemu krawężnikowi. 21.2 Pojazd osiąga F. 21.4 Przód skręca ku skale. | (−17,−8,18) → (1,10,2) / 35 mm. Szybka panorama za znosem. |
| 12 | `ostatni_metr` | 22–23 (2) | 22.1 Krawężnik tuż przy boku. 22.2 Ślimak wyrywa się z podmuchu. 22.4 Odstęp rośnie. 23.3 Wraca między pionowe drobiny. | (−13,15,3) → (−2,10,1) / 70 mm. Obrót ku oddalającemu się pojazdowi. |
| 13 | `koniec_pasa` | 24–25 (2) | 24.1 Ślimak osiąga G. 24.3 Patrzy przed siebie. 25.1 W głębi spokojny pył urywa się przy narożniku Płyty. Dalej szaleją smugi. | (−14,−3,19) → (10,38,7) / 35 mm. Przeniesienie ostrości na narożnik. |
| 14 | `rozbieg` | 26–28 (3) | 26.1 Ślimak zwalnia. 26.3 Głowa mierzy odległość do końca pasa. 27.1 Opada nisko. 27.3 Start. 28.2 Pojazd nabiera prędkości. | (−13,28,8) → (5,19,4) / 50 mm. Odjazd przed pojazdem. |
| 15 | `sprint` | 29–30 (2) | 29.1 Ślimak pędzi wzdłuż granicy. 29.3 Pionowe drobiny zostają w tyle. 30.3 Przód przecina linię H. | (−27,14,24) → (10,39,7) / 24 mm. Szybka panorama ku Płycie. |
| 16 | `poza_oslona` | 31–33 (3) | 31.1 Cały ślimak poza pasem. 31.3 Pierwszy słabszy podmuch. 32.1 Nadal jedzie! 32.4 Mija Płytę. 33.3 Zwalnia przy I. | (−16,62,7) → (7,40,4) / 50 mm. Jazda wstecz 9 m. |
| 17 | `wygralem` | 34–35 (2) | 34.1 Pojazd prostuje się. 34.3 Głowa wysoko. 35.1 Krótkie spojrzenie wstecz na pokonaną skałę. 35.3 Powrót ku drodze. | (−7,59,8) → (7,54,5) / 70 mm. Delikatny najazd. |
| 18 | `sciana` | 36 (1) | 36.1 Za ślimakiem wyrasta ciemna fala pyłu. 36.3 Zasłania dalszą drogę. 36.4 Głowa gwałtownie opada. | (−13,27,10) → (12,70,6) / 24 mm. Nieruchoma. |
| 19 | `ekspres_powrotny` | 37–38 (2) | 37.1 Uderzenie. 37.2 Ślimak leci tyłem po odsłoniętej części szosy. 37.4 Mija Płytę. 38.2 Przelatuje przez miejsce pierwszej porażki. 38.4 Wpada na czerwony osad. | (−65,9,47) → (3,12,0) / 24 mm. Statyczny szeroki plan. Cała droga powrotna w kadrze. |
| 20 | `idealnie` | 39–41 (3) | 39.1 Ślimak osiada dokładnie w śladzie. 39.3 Pył opada. 40.1 Głowa patrzy na znajomy kamień. 40.4 Powoli opada. 41.2 Nad nieruchomym pojazdem przelatuje ostatnia smuga. Cięcie. | (−14,−38,19) → (−3,−30,2) / 35 mm. Nieruchoma. Kompozycja przypomina ujęcie 2. |

Nazwa techniczna ujęcia 10: `wylom`.

**Punkt kontrolny 25 s:** koniec ujęcia 5. Widz zna kierunek podróży, siłę przeciwnika i możliwe rozwiązanie.

## 4. Ścieżki ruchu

Pozycje interpolowane po krzywych. Bez przestrzałów na zatrzymaniach. Przy gwałtownych podmuchach krótkie odcinki liniowe.

### Ślimak — pozycja całego pojazdu

Wszystkie Z = 0. Litery zgodne z mapą.

| Takt.uderzenie | Pozycja XY |
|---|---|
| 1.1–2.1 | A |
| 3.1 | (−2.5,−23) |
| 6.3 | B |
| 7.3 | B |
| 8.2–11.3 | C |
| 13.2 | D |
| 15.3 | (2.5,−7) |
| 16.4 | E |
| 19.3 | (4,8) |
| 21.2 | F |
| 22.4 | (2,13) |
| 24.1 | G |
| 27.2 | (5.3,20) |
| 28.2 | (5.8,24) |
| 29.3 | (6.4,30) |
| 30.3 | H |
| 31.3 | (7,43) |
| 32.4 | (7,50) |
| 33.3–37.1 | I |
| 37.2 | (5,46) |
| 37.4 | (2,26) |
| 38.1 | (0,7) |
| 38.2 | (−1.5,−15) |
| 38.4 | (−3,−29) |
| 39.1–koniec | A |

Powrót biegnie odsłoniętą stroną drogi. Pojazd cały czas pozostaje przodem do trąby.

### Ślimak — obrót całego pojazdu

Kurs liczony od +Y. Plus oznacza skręt ku +X.

- 1.1 → +6°.
- 11.4 → +26°. 13.2 → +8°.
- 19.3 → +6°. 20.3 → −12°.
- 21.4 → +38°. 23.3 → +17°. 24.3 → +6°.
- 30.3 → 0°. 33.3 → +6°.
- 37.2 → +12°. 38.2 → +5°. 39.1 → +6°.

Przechył boczny całej bryły, dodatni ku +X.

- 19.3 → 0°. 20.1 → −5°. 21.2 → −3°.
- 22.2 → +4°. 23.3 → 0°.
- 37.2 → −4°. 38.2 → +3°. 39.1 → 0°.

### Głowa

Pary `(góra, bok)` w stopniach względem pojazdu. Plus oznacza uniesienie i spojrzenie w prawo.

| Klucz | Kąty |
|---|---|
| 1.1 → 1.3 | (0,0) → (+18,0) |
| 2.1 | (+4,0) |
| 6.1 → 7.1 | (+4,0) → (−28,0) |
| 8.2 → 8.4 | (−12,0) → (+10,+32) |
| 11.1 → 11.3 | (0,0) → (−15,+28) |
| 13.2 | (−5,0) |
| 14.3 → 15.3 | (−23,0) → (+8,0) |
| 17.2 | (+19,0) |
| 19.3 → 20.4 | (−15,0) → (−27,−58) |
| 21.4 → 23.3 | (−12,+42) → (0,0) |
| 24.3 → 26.3 | (+12,0) → (+8,+12) |
| 27.1–31.2 | (−30,0) |
| 31.3 → 32.1 | (−36,0) → (−14,0) |
| 34.3 | (+34,0) |
| 35.1 → 35.3 | (+20,+125) → (+30,0) |
| 36.4 | (−35,0) |
| 37.2 → 38.4 | (−25,+12) → (−32,−10) |
| 39.1 → 40.1 | (−8,0) → (−25,−110) |
| 40.4–koniec | (−38,0) |

Przy uderzeniu w 37.1 dwa krótkie drgnięcia głowy po 3°, co pięć klatek.

### Płyta i trąba

- `plyta_iglice` — bez ruchu.
- `plyta_krople` — bez ruchu.
- `plyta_korzenie` — bez ruchu.
- `swiat_traba_lej` — obrót Z, 1.1 → 0°, 42.1 → 410°. Liniowo.

Nieruchoma Płyta daje stałe odniesienie dla siły wiatru.

### Pył

Trzy oddzielne układy cząstek. Prędkości w m/s.

| Warstwa | Klucze |
|---|---|
| Odsłonięta droga | Kierunek (−0.3,−1,0). 1.1 → 2. 5.2 → 12. 6.1 → 22. 8.2 → 7. 9.3 → 18. 11.1 → 8. 14.1 → 22. 16.1 → 10. 31.3 → 12. 33.3 → 3. |
| Zawietrzna | Stałe unoszenie +Z 0,6. Ruch poziomy najwyżej 0,3. Drobiny jasne na tle ciemnej skały. |
| Jęzor boczny | 19.1 → pojawia się przy (7,10,2). 19.3 → (4,8,2). 20.4 → (−3,8,2). 22.2 → zanika. |
| Fala finałowa | 36.1 → (12,72,4). 37.1 → (7,54,4). 37.4 → (2,26,4). 38.2 → (−1.5,−15,4). 39.1 → (−3,−36,4). 39.3 → rozproszenie. |

Ślad startowy pozostaje nieruchomy. To ciemniejsza, zbita powierzchnia pod luźnym osadem. Podmuchy mogą usuwać pył ponad nią.

## 5. Trzy największe ryzyka

| Ryzyko | Test na animatiku |
|---|---|
| **Widz nie rozpoznaje osłony.** | Pokazać pierwsze 25 s bez dźwięku. Zatrzymać na końcu ujęcia 5. Zapytać, którędy powinien pojechać ślimak. Jeśli widz nie wskaże pasa przy skale, zwiększyć kontrast kierunków pyłu. |
| **Geografia i zagrożenie są niewiarygodne.** | Nałożyć obrysy ślimaka, Płyty, krawężników i drzew. Sprawdzić również kamery. W ujęciu 12 pozostawić około 0,5 m do krawężnika. W razie potrzeby przesunąć F według rzeczywistej szerokości drogi. |
| **Powrót jest za szybki do odczytania albo puenta za słaba.** | Pokazać ujęcia 16–20 bez muzyki. Widz powinien przez chwilę uwierzyć w zwycięstwo, rozpoznać drogę powrotną i sam powiedzieć, że ślimak trafił dokładnie tam, skąd ruszył. |

**Ostatni obraz:** głowa zwisa. Jasny kamień jest na swoim miejscu. Kolejna smuga pyłu przelatuje nad ślimakiem. Tym razem nawet nie próbuje ruszyć.
