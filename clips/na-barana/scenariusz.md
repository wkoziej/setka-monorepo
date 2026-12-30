# „Na barana” – scenariusz

Scenariusz napisał Codex (Astra). W ujęciach mogą być drobne zmiany: obowiązuje `sceny.py`.

# 5. Na barana

**Czas:** 120 sekund. 48 taktów. 2880 klatek. 19 ujęć.

## Krótka krytyka

Największym zagrożeniem jest nieczytelność intencji Piechura. Widz może uznać, że olbrzym świadomie ignoruje jeźdźca. Dlatego na początku Piechur patrzy przed siebie. Dopiero pod koniec marszu zauważa ruch za swoim barkiem.

Drugie zagrożenie to powtarzanie machania. Pierwsza próba będzie skromna. Druga wymaga współpracy całego Nosiciela. Pomiędzy nimi pojawi się konkretna przeszkoda.

Trzecie zagrożenie to zbyt szybka puenta. Sam powrót Piechura daje już satysfakcję. Pozostawiam czas na tę radość. Dopiero potem Piechur podejmuje dodatkowy wysiłek.

**Ślimaka w tym odcinku nie ma.** Cała uwaga należy do dwóch olbrzymów i jednego małego jeźdźca.

---

# 1. Historia

1. Jeździec Nosiciela dostrzega nadchodzącego Piechura i podnosi rękę na powitanie.
2. Piechur maszeruje z uniesioną czapą i nie zauważa maleńkiego gestu.
3. Jeździec spogląda na nogi swojego Nosiciela i wpada na pomysł.
4. Nosiciel przysiada, lecz ogromna noga mijającego ich Piechura na chwilę zasłania drogę przed nimi.
5. Gdy noga znika, Nosiciel prostuje się do pełnej wysokości, a jeździec wychyla się i macha obiema rękami.
6. Piechur odchodzi, ale dostrzega ruch za swoim barkiem i gwałtownie hamuje.
7. Ogromna stopa wraca w kadr, a jeździec triumfalnie podnosi obie ręce.
8. Piechur przysiada najniżej, jak potrafi, i odpowiada jednym maleńkim ruchem krótkiego ramienia.

---

# 2. Mapa sceny

## Układ świata

Akcja rozgrywa się na płaskim odcinku Szosy. Wykorzystuję mokry asfalt, żółte linie i początek alei drzew.

- `+Y` — kierunek marszu Piechura.
- `+X` — prawa strona drogi, patrząc w kierunku marszu.
- `+Z` — góra.
- Wszystkie współrzędne w metrach.
- Pozycje postaci oznaczają środek podstawy na ziemi.
- Cele kamery oznaczają punkty w przestrzeni świata.

Na tym odcinku środek drogi opisuje funkcja:

`M(y) = 0.625 − 0.125y`

### Rozmieszczenie

| Element | Pozycja `(x, y, z)` | Funkcja |
|---|---|---|
| Nosiciel | `(-6, -15, 0)` | Stoi przez cały film |
| Jeździec w pozycji zwykłej | `(-6, -15, 33)` | Główny bohater |
| Jeździec podczas przysiadu | `(-6, -15, 27)` | Najniższa pozycja |
| Jeździec po wyprostowaniu | `(-6, -15, 34)` | Najwyższa pozycja |
| Piechur na początku | `(15.25, -57, 0)` | Nadchodzi |
| Piechur podczas mijania | `(10, -15, 0)` | Najbliżej Nosiciela |
| Piechur przed hamowaniem | `(5.13, 24, 0)` | Oddala się |
| Piechur po zahamowaniu | `(4.94, 25.5, 0)` | Zatrzymanie |
| Piechur po powrocie | `(7.56, 4.5, 0)` | Miejsce odpowiedzi |
| Czapa Piechura w marszu | `≈(10, -15, 44)` | Cel spojrzenia jeźdźca |
| Czapa Piechura w przysiadzie | `≈(7.56, 4.5, 35)` | Obniżenie sylwetki |
| Żółta linia przy Nosicielu | `(2.5, -15, 0.03)` | Punkt odniesienia dla stopy |
| Żółta linia przy hamowaniu | `(-2.56, 25.5, 0.03)` | Pomiar zatrzymania |
| Pierwsze drzewo | `(-15.63, 26, 0)` | Punkt odniesienia w głębi |
| Drugie drzewo | `(-16.88, 44, 0)` | Dalszy plan |

Położenie drzew zakładam po stronie `−X`, zgodnie z podanymi odległościami od środka drogi. Ich faktyczną stronę trzeba potwierdzić przy składaniu sceny.

Tor Piechura:

`P(y) = (M(y) + 7.5, y, 0)`

Nosiciel stoi po przeciwnej stronie szosy. Piechur mija go w odległości 16 m między osiami postaci.

### Widok z góry

```text
                      +Y
                       ↑
       drzewo          │
          ●            │
                       │   P  hamowanie
                       │   ↑       y = 25.5
                       │   │
                       │   ↓
                       │    P  powrót
                       │           y = 4.5
                       │
           N           │      P   mijanie
        y = -15        │           y = -15
                       │      ↑
                       │      │
                       │       \
                       │        P  początek
                       │           y = -57

   −X                  │                    +X
                       │
                                  KAMERY
                              strona wschodnia
```

## Oś i kierunki ekranowe

Kamery pozostają po stronie `+X` względem osi marszu. W ujęciach spotkania stoją po południowo-wschodniej stronie linii łączącej postacie.

- Piechur nadchodzi z lewej strony ekranu.
- Mija Nosiciela i odchodzi w prawo.
- Wraca z prawej strony.
- Nosiciel pozostaje wizualnym punktem odniesienia.
- Kilka kamer patrzy niemal wzdłuż drogi. Marsz zmienia wtedy wielkość sylwetki.

Przyjmuję matrycę 36 mm i obraz 16:9.

**Założenia techniczne:** model Nosiciela nie został opisany w `PARTS`. Używam wyłącznie wymienionych w historii możliwości. Są to przysiad, wyprost nóg, wychylenie jeźdźca i ruch obu jego rąk. Wysokości jego pozycji są celami inscenizacyjnymi. Trzeba je dopasować do rzeczywistych przegubów.

---

# 3. Ostateczna lista ujęć

Zapis `12.3` oznacza takt 12, uderzenie 3.

W kolumnie kamery obowiązuje kolejność `miejsce → cel / ogniskowa / ruch`.

## Akt I — Chce się przywitać

**Takty 1–11. Czas 27,5 s.**

| Nr | nazwa_ujecia | Takty od–do (liczba) | Co się dzieje | Kamera |
|---:|---|---|---|---|
| 01 | `dwa_olbrzymy` | 1–3 (3) | **1.1** Nosiciel stoi przy linii. W głębi maszeruje Piechur. **2.1** Jeździec odchyla się ku niemu. **3.1** Kolejna stopa Piechura ląduje. Widać całą geografię. | `(55,-76,22) → (4,-30,21)` / 18 mm / powolny najazd do `(51,-72,22)` |
| 02 | `pierwsze_czesc` | 4–5 (2) | **4.1** Jeździec wychyla się w stronę nadchodzącego. **4.3** Podnosi jedną rękę. **5.1–5.3** Dwa niewielkie wychylenia ręki. Zastyga w oczekiwaniu. | `(2,-23,34) → (-6,-15,33)` / 85 mm / statyczna |
| 03 | `krotkie_ramie` | 6–7 (2) | **6.1** Widzimy krótko zakończone ramię Piechura na tle nieba. **6.3** Cały korpus przesuwa się nad nim. **7.1** Czapa pozostaje ustawiona w kierunku marszu. Ramię nie odpowiada. | `(32,-43,32) → (13,-40,35)` / 50 mm / jazda równoległa o 6 m w `+Y` |
| 04 | `ponad_nim` | 8–9 (2) | **8.1** Obie sylwetki w jednym obrazie. Ręka jeźdźca nadal wysoko. **8.3** Czapa Piechura przechodzi optycznie ponad jeźdźcem. **9.3** Mała ręka opada. Marsz trwa. | `(65,-45,27) → (3,-24,24)` / 24 mm / statyczna |
| 05 | `pomysl` | 10–11 (2) | **10.1** Jeździec jeszcze chwilę śledzi Piechura. **10.3** Zatrzymuje się. **11.1** Gwałtownie pochyla się ku dołowi. Patrzy wzdłuż Nosiciela na jego nogi. | `(3,-21,37) → (-6,-15,33)` / 85 mm / lekki skłon kamery za jeźdźcem |

Po dziewięciu taktach mija 22,5 s. Widz zna bohatera, jego zamiar i przeszkodę.

Ujęcie 03 przygotowuje finał. Widz musi zapamiętać, jak małe jest ramię Piechura.

## Akt II — Jeszcze wyżej

**Takty 12–25. Czas 35 s.**

| Nr | nazwa_ujecia | Takty od–do (liczba) | Co się dzieje | Kamera |
|---:|---|---|---|---|
| 06 | `nogi_nosiciela` | 12–13 (2) | **12.1** Spojrzenie w dół na nogi Nosiciela. **12.3** W głębi między nimi przesuwa się stopa Piechura. **13.2** Nogi Nosiciela są nadal lekko ugięte. Jest zapas wyprostu. | `(1,-19,35) → (-5,-15,8)` / 35 mm / powolne skierowanie w dół |
| 07 | `jeszcze_raz` | 14–15 (2) | **14.1** Jeździec podnosi się z pochylenia. **14.3** Patrzy ku Piechurowi. **15.1** Zdecydowanie pochyla całe ciało. **15.3** Nosiciel zaczyna przysiad. | `(5,-25,32) → (-6,-15,33)` / 70 mm / kamera schodzi o 1 m |
| 08 | `wielki_przysiad` | 16–18 (3) | **16.1** Piechur mija Nosiciela. **16.3** Nosiciel ugina nogi. **17.3** Jeździec schodzi o kilka metrów. **18.3** Nosiciel osiąga dół. Obie ręce jeźdźca są przygotowane do ruchu. | `(43,-40,13) → (0,-12,20)` / 18 mm / najazd do `(39,-36,11)` |
| 09 | `noga_jak_sciana` | 19–20 (2) | **19.1** Uniesiona stopa Piechura wchodzi blisko przed obiektyw. **19.3** Goleń całkowicie zasłania Nosiciela. **20.1** Stopa ląduje. **20.3** W szczelinie za nogą ponownie pojawia się nieruchomy jeździec. | `(23,5,4) → (-6,-15,17)` / 35 mm / statyczna, noga przecina pierwszy plan |
| 10 | `do_samej_gory` | 21–23 (3) | **21.1** Nosiciel zaczyna wyprost. **21.3** Przyspiesza. **22.2** Jeździec wychyla się ku odchodzącemu Piechurowi. **22.4** Wyrzuca obie ręce w górę. **23.2** Pełna wysokość. Krótkie zatrzymanie. | `(29,-39,8) → (-6,-15,17)` / 24 mm / obrót celu do `(-6,-15,25)` |
| 11 | `zobacz_mnie` | 24–25 (2) | **24.1** Obie ręce zataczają szerokie łuki. **24.3** Jeździec wychyla się dalej. **25.1–25.3** Druga para szybkich machnięć. **25.4** Zastyga z rękami w górze. | `(4,-24,35) → (-6,-15,34)` / 85 mm / delikatny najazd o 1,5 m |

Groźbą w środku filmu jest mijająca noga. Przez chwilę wygląda, jakby miała przygnieść małą sylwetkę. To efekt perspektywy. Stopa pozostaje na swoim torze.

Przysiad ma też koszt. Jeździec na chwilę znika jeszcze niżej, choć chce zostać zauważony.

## Akt III — Za późno?

**Takty 26–38. Czas 32,5 s.**

| Nr | nazwa_ujecia | Takty od–do (liczba) | Co się dzieje | Kamera |
|---:|---|---|---|---|
| 12 | `odchodzi` | 26–28 (3) | **26.1** Piechur oddala się w głąb drogi. Jeździec ma wciąż obie ręce w górze. **26.3** Ręce zaczynają opadać. **27.2** Czapa Piechura odchyla się ku tyłowi. **27.4** Ruch czapy ustaje. **28.1** Noga nadal niesie olbrzyma naprzód. | `(24,-54,29) → (2,1,25)` / 24 mm / bez ruchu |
| 13 | `hamowanie` | 29–30 (2) | **29.1** Wielka stopa gwałtownie osiada na asfalcie. **29.2** Kostka przejmuje ciężar. **29.3** Korpus wychodzi przed podporę. **30.1** Druga stopa dostawia się. **30.3** Całość zamiera. | `(23,34,2) → (5,26,4)` / 50 mm / krótka panorama za stopą, nagłe zatrzymanie |
| 14 | `czy_to_do_mnie` | 31–33 (3) | **31.1** Piechur stoi pochylony po hamowaniu. **31.3** Prostuje się. **32.1** Obraca czapę i tułów ku Nosicielowi. **32.3** W głębi widać małego, pochylonego jeźdźca. **33.3** Piechur przenosi ciężar do pierwszego kroku wstecz. | `(25,39,43) → (3,16,36)` / 35 mm / powolne przesunięcie celu do `(-3,-8,33)` |
| 15 | `pusta_szosa` | 34–36 (3) | **34.1** Jeździec opuścił ręce. Puste miejsce obok Nosiciela. **35.1** Piechur cofa się poza kadrem. **36.1** Ogromna stopa nagle wraca z prawej strony obrazu. **36.3** Ląduje przy żółtej linii. | `(29,-15,3) → (5,4,5)` / 35 mm / nieruchoma, ciasny kadr na asfalt i podstawę Nosiciela |
| 16 | `wrocil` | 37–38 (2) | **37.1** Jeździec gwałtownie się prostuje. **37.3** Piechur wykonuje ostatni krok wstecz. **38.1** Obie stopy stoją. **38.3** Jeździec unosi obie ręce w triumfie. | `(46,-42,25) → (1,-5,24)` / 18 mm / krótki odjazd o 3 m |

W ujęciu 15 przez prawie pięć sekund czekamy na stopę. Obraz musi mieć wyraźnie wolną prawą część. Widz sam zaczyna wypatrywać powrotu.

## Akt IV — Odpowiedź

**Takty 39–48. Czas 25 s.**

| Nr | nazwa_ujecia | Takty od–do (liczba) | Co się dzieje | Kamera |
|---:|---|---|---|---|
| 17 | `udalo_sie` | 39–41 (3) | **39.1** Jeździec trzyma ręce wysoko. **39.3** Nosiciel pozostaje maksymalnie wyprostowany. **40.1** Jeździec powoli opuszcza ręce. **41.1** Wychyla się ku Piechurowi. Czeka. | `(7,-25,35) → (-6,-15,34)` / 85 mm / bardzo powolny najazd |
| 18 | `teraz_ja` | 42–44 (3) | **42.1** Piechur zaczyna zginać obie nogi. **42.3** Czapa pochyla się ku jeźdźcowi. **43.3** Ogromny korpus schodzi coraz niżej. **44.2** Piechur osiąga bezpieczne minimum. **44.4** Trwa w niewygodnej pozycji. | `(46,-31,17) → (1,-4,23)` / 18 mm / statyczna, widoczne stopy i obie sylwetki |
| 19 | `male_czesc` | 45–48 (4) | **45.1** W pierwszym planie krótkie ramię Piechura. W głębi jeździec. **45.3** Chwila bezruchu. **46.1** Ramię unosi się o 12°. **46.3** Wraca o 8°. **47.1** Zatrzymuje się. **47.3** Jeździec odpowiada lekkim pochyleniem całego ciała. **48.1–48.4** Oboje pozostają w tej pozycji. Koniec. | `(22,13,34) → (1,-4,33)` / 70 mm / statyczna, głęboka ostrość |

**Bilans:** 11 + 14 + 13 + 10 = **48 taktów**.

Jedyny czterotaktowy plan należy do odpowiedzi Piechura.

W ostatnim ujęciu nie ma kolejnego dużego machania. Film kończy się, kiedy obaj wiedzą już, że się zobaczyli.

---

# 4. Ścieżki ruchu

## 4.1. Czas i interpolacja

Jedno uderzenie trwa 15 klatek. Jeden takt trwa 60 klatek.

Dla numeracji Blendera od klatki 1:

```text
klatka = 1 + (takt - 1) × 60 + (uderzenie - 1) × 15
```

| Klucz | Klatka |
|---|---:|
| 1.1 | 1 |
| 10.1 | 541 |
| 16.1 | 901 |
| 21.1 | 1201 |
| 29.1 | 1681 |
| 36.1 | 2101 |
| 42.1 | 2461 |
| 46.1 | 2701 |
| 48.4 | 2866 |
| Koniec | 2880 |

Marsz ma liniowe przesunięcie w poziomie. Pozostałe ruchy wykorzystują krzywe Béziera z ograniczonymi uchwytami. Stopy podczas podparcia pozostają nieruchome w świecie.

Kąty podaję jako odchylenia od pozycji spoczynkowej modelu.

## 4.2. Nosiciel

### Cała postać

```text
1.1 → (-6, -15, 0)
48.4 → (-6, -15, 0)
```

Przód zwrócony ukośnie ku torowi Piechura. Nosiciel przez cały film nie przestawia stóp.

### Nogi Nosiciela

Wspólny parametr wyprostu `E`.

- `0` — najniższy bezpieczny przysiad.
- `0.86` — zwykła pozycja.
- `1` — pełny wyprost.

| Klucz | E | Docelowa wysokość jeźdźca |
|---|---:|---:|
| 1.1 | 0.86 | 33 m |
| 15.1 | 0.86 | 33 m |
| 15.3 | 0.82 | 32,7 m |
| 16.3 | 0.55 | 30,9 m |
| 17.3 | 0.18 | 28,3 m |
| 18.3 | 0 | 27 m |
| 20.4 | 0 | 27 m |
| 21.1 | 0.04 | 27,3 m |
| 21.3 | 0.32 | 29,2 m |
| 22.2 | 0.78 | 32,5 m |
| 23.2 | 1 | 34 m |
| 48.4 | 1 | 34 m |

Nosiciel pozostaje wyprostowany do końca. Piechur widzi, ile wysiłku kosztuje małego pasażera spotkanie.

## 4.3. Jeździec Nosiciela

### Wychylenie całego jeźdźca

Dodatni kąt oznacza wychylenie ku Piechurowi. Pochylenie w dół odbywa się tym samym przegubem.

```text
 1.1 →   0°
 2.1 →   8°
 4.1 →  14°
 5.4 →  14°
 9.3 →   4°
10.3 →   0°
11.1 →  32°    spojrzenie w dół
13.4 →  32°
14.1 →   5°
14.3 →  12°
15.1 →  24°    decyzja
16.1 →  10°
18.3 →   6°
20.4 →   6°
22.2 →  18°
23.2 →  22°
24.3 →  28°
25.4 →  28°
26.3 →  18°
28.1 →   6°
30.3 →  20°    rezygnacja, pochylenie w dół
36.1 →  20°
37.1 →   0°    nagłe wyprostowanie
38.3 →   5°
40.1 →   5°
41.1 →  16°
46.4 →  16°
47.3 →  25°    odpowiedź
48.1 →  18°
48.4 →  18°
```

Nie dodaję ruchu głowy ani oczu. Kierunek uwagi wynika z ustawienia całej sylwetki.

### Obie ręce

Kąt `0°` oznacza rękę opuszczoną. `90°` oznacza poziom. `160°` oznacza rękę niemal pionowo w górę.

| Klucz | Lewa | Prawa | Znaczenie |
|---|---:|---:|---|
| 1.1 | 0° | 0° | Spoczynek |
| 4.1 | 0° | 0° | Zauważenie |
| 4.3 | 0° | 135° | Pierwsze powitanie |
| 5.1 | 0° | 155° | Machnięcie |
| 5.2 | 0° | 120° | Powrót |
| 5.3 | 0° | 150° | Ponowienie |
| 8.3 | 0° | 150° | Oczekiwanie |
| 9.3 | 0° | 0° | Brak odpowiedzi |
| 18.3 | 20° | 20° | Przygotowanie |
| 20.4 | 20° | 20° | Bezruch |
| 22.2 | 60° | 60° | Początek gestu |
| 22.4 | 155° | 155° | Wyrzut obu rąk |
| 23.2 | 165° | 165° | Pełny wyprost |
| 24.1 | 100° | 110° | Szerokie machnięcie |
| 24.2 | 160° | 150° | Góra |
| 24.3 | 95° | 105° | Dół |
| 24.4 | 160° | 165° | Góra |
| 25.1 | 100° | 95° | Dół |
| 25.2 | 165° | 160° | Góra |
| 25.3 | 105° | 110° | Dół |
| 25.4 | 155° | 155° | Ostatnia próba |
| 26.3 | 120° | 125° | Rezygnacja |
| 27.3 | 55° | 65° | Opadanie |
| 28.3 | 0° | 0° | Koniec próby |
| 37.1 | 0° | 0° | Zaskoczenie |
| 37.3 | 70° | 70° | Rozpoznanie |
| 38.3 | 165° | 165° | Triumf |
| 39.4 | 165° | 165° | Radość |
| 40.3 | 35° | 35° | Uspokojenie |
| 41.1 | 0° | 0° | Oczekiwanie |
| 48.4 | 0° | 0° | Spokój |

---

## 4.4. Piechur — skala i przemieszczanie

Skala modelu:

`46 / 7.02 = 6.553`

Zakresy stóp po przeskalowaniu:

| Kierunek | Maksimum modelu | Maksimum w scenie |
|---|---:|---:|
| Do przodu | 1,3 | 8,52 m |
| Do tyłu | 0,9 | 5,90 m |
| W górę | 1,4 | 9,17 m |

Przyjmuję krok o długości 3 m przesunięcia tułowia na takt. Każda stopa pokonuje 6 m podczas własnego wykroku.

### `piechur` — położenie całej postaci

| Klucz | Y | X | Stan |
|---|---:|---:|---|
| 1.1 | −57 | 15,25 | Marsz |
| 6.1 | −42 | 13,38 | Marsz |
| 10.1 | −30 | 11,88 | Marsz |
| 13.1 | −21 | 10,75 | Zbliżenie |
| 15.1 | −15 | 10 | Mijanie |
| 16.1 | −12 | 9,63 | Mijanie |
| 19.1 | −3 | 8,50 | Odchodzenie |
| 21.1 | 3 | 7,75 | Marsz |
| 24.1 | 12 | 6,63 | Marsz |
| 26.1 | 18 | 5,88 | Marsz |
| 27.1 | 21 | 5,50 | Zauważenie |
| 28.1 | 24 | 5,13 | Bezwładność |
| 29.1 | 25,5 | 4,94 | Hamowanie |
| 30.1 | 25,5 | 4,94 | Stop |
| 33.3 | 25,5 | 4,94 | Decyzja o powrocie |
| 34.1 | 24 | 5,13 | Cofanie |
| 35.1 | 19,5 | 5,69 | Cofanie |
| 36.1 | 15 | 6,25 | Powrót stopy |
| 37.1 | 9 | 7 | Cofanie |
| 38.1 | 4,5 | 7,56 | Stop |
| 48.4 | 4,5 | 7,56 | Spotkanie |

`Z = 0` przez cały film. Zmiany wysokości wynikają z pracy nóg.

Piechur nie wykonuje pełnego obrotu. Wraca tyłem, z tułowiem skierowanym ukośnie ku jeźdźcowi. Ten ruch nadaje powrotowi pośpiech.

### Orientacja całej postaci

Przód modelu ustawiony wzdłuż odcinka szosy. Kierunek marszu w świecie wynosi około `(-0.124, 0.992, 0)`.

```text
 1.1–30.3 → kierunek marszu
31.1       → początek zwrotu ku Nosicielowi
33.3       → 25° w stronę −X względem marszu
38.1       → 40° w stronę −X względem marszu
48.4       → bez zmian
```

Zwrot podstawy trzeba wykonać podczas przestawiania stóp. Nie wolno obracać całego modelu na przyklejonych podeszwach.

---

## 4.5. Piechur — nogi, golenie i kostki

Dotyczy wszystkich sześciu części:

```text
piechur_noga_l       piechur_noga_p
piechur_golen_l      piechur_golen_p
piechur_kostka_l     piechur_kostka_p
```

Używam rozwiązywania przegubów na podstawie celu stopy. Nie animuję niezależnie kąta kolana i położenia stopy.

### Marsz, takty 1–28

W taktach nieparzystych wykrok wykonuje lewa noga. W parzystych prawa.

Poniższy cykl powtarza się co takt. `S` oznacza przesunięcie stopy wzdłuż toru względem bieżącej podstawy Piechura. `H` oznacza podniesienie podeszwy.

| Uderzenie | S nogi wykrocznej | H | Pochylenie podeszwy |
|---|---:|---:|---:|
| `t.1` | −1,50 m | 0 m | 0° |
| `t.2` | −0,75 m | 1,6 m | −8° |
| `t.3` | 0 m | 3,2 m | −3° |
| `t.4` | +0,75 m | 1,5 m | +6° |
| `(t+1).1` | +1,50 m | 0 m | 0° |

Stopa podporowa zachowuje stałą pozycję świata. Jej względne przesunięcie maleje od `+1,50` do `−1,50 m`.

W takcie 19 podnoszę stopę wykroczną do 4,5 m. To stopa z ujęcia `noga_jak_sciana`.

### Hamowanie

| Klucz | Noga wykroczna | Noga podporowa |
|---|---|---|
| 28.1 | Początek skróconego kroku | Pełne podparcie |
| 28.3 | `H = 2,8 m` | Stoi |
| 28.4 | `H = 1,2 m`, podeszwa `+10°` | Stoi |
| 29.1 | Twardy kontakt, `H = 0` | Stoi |
| 29.2 | Kostka wraca do `0°` | Początek dostawienia |
| 29.3 | Przejmuje ciężar | `H = 1,0 m` |
| 30.1 | Stoi | Kontakt z ziemią |
| 30.3 | Stoi | Stoi |

Nie ma poślizgu po asfalcie. Efekt hamowania powstaje przez dalszy ruch ciężkiego tułowia nad zatrzymaną stopą.

### Powrót

W powrocie stopy pracują naprzemiennie. Kroki stają się krótsze czasowo.

| Klucz kontaktu | Stopa | Docelowe Y kontaktu* |
|---|---|---:|
| 34.1 | Lewa | 22,5 |
| 34.3 | Prawa | 20,5 |
| 35.1 | Lewa | 18 |
| 35.3 | Prawa | 16 |
| 36.1 | Lewa | 13 |
| 36.3 | Prawa | 10,5 |
| 37.1 | Lewa | 7,5 |
| 37.3 | Prawa | 4,5 |
| 38.1 | Lewa | 4,5 |

\* Wartości dla toru stopy przed dodaniem bocznego rozstawu nóg modelu.

W połowie każdego kroku `H = 1,8 m`. Przy powrocie stopy do kadru w takcie 36 wysokość rośnie do `2,5 m`.

Kostka odchyla się o `5°` w stronę ruchu. Przy każdym kontakcie wraca do poziomu.

### Przysiad finałowy

Obie podeszwy pozostają na ziemi. Obniżenie wykonują nogi i golenie.

| Klucz | Obniżenie korpusu |
|---|---:|
| 41.4 | 0 m |
| 42.1 | 0,3 m |
| 42.3 | 1,8 m |
| 43.1 | 4,0 m |
| 43.3 | 6,5 m |
| 44.2 | 8,5 m |
| 44.4 | 8,5 m |
| 48.4 | 8,5 m |

Docelowe 8,5 m odpowiada około 1,30 jednostki modelu. Jest to założenie do sprawdzenia na przegubach. Podany zakres unoszenia stopy nie gwarantuje identycznego zakresu przysiadu.

Jeżeli pojawi się kolizja, ograniczyć przysiad do najniższej poprawnej pozycji.

---

## 4.6. `piechur_tulow`

Dwa kanały. Pochylenie do przodu i skręt ku Nosicielowi.

| Klucz | Pochylenie | Skręt |
|---|---:|---:|
| 1.1 | 0° | 0° |
| 26.3 | 0° | 0° |
| 27.4 | 0° | 5° |
| 28.3 | 3° | 5° |
| 29.1 | 6° | 5° |
| 29.3 | 12° | 5° |
| 30.1 | 8° | 5° |
| 30.3 | 8° | 5° |
| 31.3 | 0° | 8° |
| 32.3 | 0° | 24° |
| 33.3 | 2° | 30° |
| 38.1 | 0° | 35° |
| 41.4 | 0° | 35° |
| 42.3 | 4° | 35° |
| 43.3 | 9° | 35° |
| 44.2 | 12° | 35° |
| 48.4 | 12° | 35° |

Podczas zwykłego marszu dochodzi niewielkie kołysanie tułowia. Odchylenie boczne wynosi maksymalnie `1,5°`. Kierunek zmienia się przy każdej zmianie nogi podporowej.

Kołysanie zanika całkowicie w takcie 30.

## 4.7. `piechur_czapa`

Czapa pełni funkcję spojrzenia. Nie dokładam oczu ani ruchomej twarzy.

Dodatni skręt oznacza zwrot ku Nosicielowi. Dodatnie pochylenie oznacza skierowanie czapy w dół.

| Klucz | Skręt względem tułowia | Pochylenie |
|---|---:|---:|
| 1.1 | 0° | −4° |
| 26.3 | 0° | −4° |
| 27.2 | 15° | 0° |
| 27.4 | 35° | 8° |
| 29.1 | 35° | 8° |
| 29.3 | 30° | 13° |
| 31.1 | 30° | 8° |
| 32.1 | 45° | 12° |
| 32.3 | 55° | 16° |
| 33.3 | 55° | 16° |
| 38.1 | 45° | 12° |
| 41.4 | 45° | 12° |
| 42.3 | 45° | 16° |
| 44.2 | 45° | 9° |
| 48.4 | 45° | 9° |

Zakładam możliwość skrętu czapy w przegubie. Dokładne osie i ograniczenia nie zostały podane. Jeśli czapa pozwala tylko na pochylenie, skręt przejmuje tułów podczas zwrotu całej postaci.

## 4.8. `piechur_ramie_l`

Ramię po stronie Nosiciela. To najważniejsza część finału.

```text
 1.1 →  0°
45.3 →  0°
46.1 → 12°
46.3 →  4°
47.1 →  4°
48.4 →  4°
```

Jedno uniesienie i częściowy powrót. Bez dodatkowego obrotu dłoni.

Ramię przez pierwszych 112 sekund pozostaje bierne względem tułowia. Dzięki temu nawet niewielki ruch staje się wydarzeniem.

## 4.9. `piechur_ramie_p`

```text
 1.1 → 0°
48.4 → 0°
```

Pozostaje w ustawieniu spoczynkowym.

## 4.10. `piechur_plecy`

Plecy z organami podążają za korpusem. Dopuszczam małe opóźnienie podczas hamowania.

```text
 1.1 →  0°
29.1 →  0°
29.3 → +3°
30.1 → −1°
30.3 →  0°
48.4 →  0°
```

Jeżeli połączenie pleców z tułowiem jest sztywne, cały kanał pozostaje na `0°`.

Nie animuję osobno rur, przewodów ani frędzli.

---

# 5. Trzy największe ryzyka

## 1. Widz nie rozumie pomysłu jeźdźca

Może uznać, że Nosiciel przypadkowo kuca. Może też odczytać pierwszy gest jako próbę zatrzymania Piechura.

**Test animatiku**

Pokazać pierwsze siedem ujęć bez dźwięku osobie nieznającej historii. Zatrzymać obraz po ujęciu 07.

Zapytać:

- Czego chce mała postać?
- Dlaczego jej się nie udaje?
- Co zamierza zrobić?

Oczekiwana odpowiedź: chce się przywitać i próbuje znaleźć się wyżej.

Jeżeli widz nie rozumie decyzji, poprawić kierunek wychylenia w ujęciu 05 i widoczność ugiętych nóg w ujęciu 06.

## 2. Skala olbrzymów powoduje kolizje albo gubi groźbę

Piechur po przeskalowaniu ma około 36,6 m całkowitej szerokości. Odległość 16 m między osiami postaci wymaga sprawdzenia. Szczególnie ważne są wystające elementy i rozstaw nóg.

**Test animatiku**

Wykonać trzy dodatkowe podglądy techniczne.

- Widok ortograficzny z góry.
- Widok z boku z zaznaczonymi punktami podparcia.
- Widok przez kamerę ujęcia 09.

Sprawdzić cały odcinek od taktu 12 do 23. Stopy muszą trafiać na drogę. Bryły nie mogą się przecinać.

W ujęciu 09 noga powinna zasłonić jeźdźca na około 8–15 klatek.

Jeżeli potrzebna jest większa separacja, rozsunąć tory postaci i ponownie ustawić kamerę 09. Zachować pozorne zagrożenie przez perspektywę.

## 3. Widz uznaje powrót za puentę i przeocza odpowiedź

Największy ruch filmu następuje podczas hamowania. Najważniejszy ruch jest jednocześnie najmniejszy.

**Test animatiku**

Przygotować finał w rozdzielczości 640 × 360. Obejrzeć bez muzyki i bez zatrzymywania.

Sprawdzić trzy rzeczy:

- Czy powrót stopy można rozpoznać natychmiast?
- Czy przysiad Piechura wygląda na dobrowolny wysiłek?
- Czy widz zauważa ruch krótkiego ramienia i rozumie, komu odpowiada?

W ostatnim ujęciu koniec ramienia powinien przemieścić się o co najmniej 12 pikseli przy szerokości obrazu 640 pikseli. Za ramieniem potrzebne jest spokojne tło.

Jeżeli gest ginie, najpierw zmienić pozycję kamery i wielkość planu. Zachować małą amplitudę odpowiedzi.

---

**Najważniejsza decyzja reżyserska:** Nosiciel zużywa całą swoją siłę, żeby podnieść jeźdźca o kilka metrów. Piechur na końcu dobrowolnie oddaje kilka metrów własnej wysokości.

Właśnie w tej wzajemności jest dobroć tego filmu.
